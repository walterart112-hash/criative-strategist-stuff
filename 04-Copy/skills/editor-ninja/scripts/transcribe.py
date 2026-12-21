"""Transcreve o vídeo bruto com tempo por palavra.

python transcribe.py BRUTO.mp4 --out PASTA [--lang pt] [--modelo medium] [--vocab "displasia, copy, lead"]
Gera: PASTA/palavras.json  [{"i":0,"w":"Então","s":0.12,"e":0.40}, ...]
      PASTA/transcricao.txt  (texto com marcação de tempo por frase, pra leitura)
"""
import argparse
import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import log, need, save_json  # noqa: E402


def liberar_dlls_cuda():
    """Windows: o pip instala cuBLAS/cuDNN em site-packages/nvidia/*/bin, fora do PATH.
    Sem isso o ctranslate2 falha com 'cublas64_12.dll is not found' e cai pra CPU (8x mais lento)."""
    import os
    import site
    if os.name != "nt":
        return
    bases = list(site.getsitepackages()) + [site.getusersitepackages()]
    for b in bases:
        nv = Path(b) / "nvidia"
        if not nv.is_dir():
            continue
        for binp in nv.glob("*/bin"):
            try:
                os.add_dll_directory(str(binp))
            except OSError:
                pass
            os.environ["PATH"] = str(binp) + os.pathsep + os.environ.get("PATH", "")


def carregar_modelo(modelo, forcar_cpu=False):
    liberar_dlls_cuda()
    from faster_whisper import WhisperModel
    try:
        import ctranslate2
        if not forcar_cpu and ctranslate2.get_cuda_device_count() > 0:
            m = WhisperModel(modelo, device="cuda", compute_type="float16")
            log(f"Whisper {modelo} na GPU")
            return m
    except Exception as e:  # noqa: BLE001
        log(f"GPU não rolou ({str(e)[:120]}). Indo de CPU.")
    # medium na CPU: ~1–2 min por minuto de Reels e erra bem menos que o small (termos técnicos, "oi" -> "ano")
    cpu_modelo = modelo if modelo in ("tiny", "base", "small", "medium") else "medium"
    try:  # 03/12: PC com pouca memória (< 6 GB) travava com o medium. Lá vai o small, avisando.
        from maquina import maquina
        ram = maquina().get("ram_gb")
        if ram and ram < 6 and cpu_modelo == "medium":
            cpu_modelo = "small"
            log("pouca memória (<6 GB): usando o Whisper small. Confira com atenção as palavras do CONFERIR.")
    except Exception:  # noqa: BLE001
        pass
    log(f"Whisper {cpu_modelo} na CPU (int8, {os.cpu_count()} threads). Sem placa NVIDIA: ~1,5–3 min por minuto de vídeo.")
    return WhisperModel(cpu_modelo, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)


def ler_audio(video):
    """Decodifica o áudio com ffmpeg (16 kHz mono float32). Evita depender da versão do PyAV."""
    import subprocess

    import numpy as np
    need("ffmpeg")
    r = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(video), "-vn", "-ac", "1",
                        "-ar", "16000", "-f", "f32le", "-"], capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"ffmpeg não conseguiu ler o áudio: {r.stderr.decode(errors='replace')[-500:]}")
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", required=True)
    ap.add_argument("--lang", default=None, help="pt, en, es... (vazio = detecta)")
    ap.add_argument("--modelo", default="medium")
    ap.add_argument("--vocab", default="", help="termos do nicho separados por vírgula")
    a = ap.parse_args()

    audio = ler_audio(a.video)
    kw = dict(language=a.lang, word_timestamps=True, vad_filter=True,
              vad_parameters={"min_silence_duration_ms": 250}, condition_on_previous_text=False)
    if a.vocab:
        # termos técnicos do nicho: ajuda o Whisper a não errar (displasia, copy, lead...)
        # SÓ o initial_prompt. initial_prompt + hotwords juntos fazem o faster-whisper DESCARTAR janelas
        # inteiras de fala (medido 27/11: 08_youtube perdeu os primeiros 30 s, 161 -> 53 palavras).
        kw["initial_prompt"] = "Vocabulário: " + a.vocab

    def rodar(forcar_cpu):
        m = carregar_modelo(a.modelo, forcar_cpu)
        segs, info = m.transcribe(audio, **kw)
        return list(segs), info  # list() força a GPU a rodar AQUI (o erro do cublas aparece aqui)

    try:
        segs, info = rodar(False)
    except Exception as e:  # noqa: BLE001  (ex: cublas64_12.dll ausente)
        log(f"GPU falhou no meio ({str(e)[:120]}). Refazendo na CPU.")
        segs, info = rodar(True)

    palavras, linhas = [], []
    for s in segs:
        linhas.append(f"[{s.start:6.2f} - {s.end:6.2f}] {s.text.strip()}")
        ws = [w for w in (s.words or []) if w.word.strip()]
        for k, w in enumerate(ws):
            palavras.append({"i": len(palavras), "w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3),
                             "p": round(getattr(w, "probability", 1.0), 2),
                             "fim_frase": k == len(ws) - 1})  # legenda quebra aqui mesmo com fala rápida
    out = Path(a.out)
    save_json(palavras, out / "palavras.json")
    (out / "transcricao.txt").write_text(f"idioma: {info.language}\n" + "\n".join(linhas), encoding="utf-8")
    # alarme de fala perdida: trecho longo sem palavra mas com som de voz
    import numpy as np
    dur = len(audio) / 16000
    marcos = [0.0] + [x for w in palavras for x in (w["s"], w["e"])] + [dur]

    def db_de(a, b):
        t = audio[int(a * 16000):int(b * 16000)]
        return 20 * np.log10(np.sqrt(np.mean(t ** 2)) + 1e-9) if len(t) else -99.0

    # 03/12: limiar relativo à fala. O chiado do fim de take do Veo (-33..-40 dB) dava alarme falso em todo
    # vídeo de avatar. Agora só avisa se ~1/4 do trecho tem energia de VOZ (até 10 dB abaixo da fala).
    fala = float(np.median([db_de(w["s"], w["e"]) for w in palavras])) if palavras else -20.0
    for k in range(0, len(marcos) - 1, 2):
        ini, fim = marcos[k], marcos[k + 1]
        if fim - ini > 2.5:
            janelas = [db_de(t, t + 0.05) for t in np.arange(ini, fim - 0.05, 0.05)]
            voz = float(np.mean([j > fala - 10 for j in janelas])) if janelas else 0.0
            db = db_de(ini, fim)
            if voz > 0.25:
                log(f"ATENÇÃO: {ini:.1f}s–{fim:.1f}s tem som ({db:.0f} dB) e nenhuma palavra. Pode ter fala perdida: "
                    f"rode de novo sem --vocab e compare.")
    baixa = [w["w"] for w in palavras if w["p"] < 0.5]
    if baixa:
        log(f"CONFERIR (baixa confiança): {', '.join(baixa[:30])}")
    log(f"{len(palavras)} palavras | idioma {info.language} | {out/'transcricao.txt'}")


if __name__ == "__main__":
    main()
