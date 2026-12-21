"""Confere o vídeo pronto: folha de frames + frames nos momentos-chave + loudness + duração.
O Claude DEVE abrir as imagens geradas (Read) e olhar antes de entregar.

python qa.py FINAL.mp4 --out PASTA [--tempos 1.2 5.0 9.8]
Gera: PASTA/qa_folha.jpg, PASTA/qa_t*.jpg, imprime LUFS/duração/resolução.
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import log, need, probe, run  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tempos", nargs="*", type=float, default=[])
    ap.add_argument("--render", help="pasta _render da edição (lê a checagem voz x música)")
    a = ap.parse_args()
    need("ffmpeg")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    info = probe(a.video)
    vertical = info["h"] > info["w"]
    passo = max(0.5, info["dur"] / 30)
    tile = "6x5"
    largura = 200 if vertical else 320
    run(["ffmpeg", "-i", a.video, "-vf", f"fps=1/{passo:.3f},scale={largura}:-2,tile={tile}",
         "-frames:v", "1", str(out / "qa_folha.jpg")])
    for t in a.tempos:
        run(["ffmpeg", "-ss", f"{t:.3f}", "-i", a.video, "-frames:v", "1", "-vf", "scale=720:-2",
             str(out / f"qa_t{t:06.2f}.jpg")])
    import subprocess
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.video, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", p.stderr)
    lufs = m[-1] if m else "?"
    log(f"{info['w']}x{info['h']} | {info['dur']:.2f}s | {lufs} LUFS (alvo -14) | folha: {out/'qa_folha.jpg'}")

    # 1) música x voz: o render.py mede os stems e grava _render/audio_check.json (mínimo 12 dB)
    ok = True
    for chk in ((Path(a.render) / "audio_check.json") if a.render else Path("/nada"), Path(a.video).parent / "_render" / "audio_check.json", Path(a.video).parent.parent / "_render" / "audio_check.json"):
        if chk.exists():
            import json
            d = json.loads(chk.read_text(encoding="utf-8"))
            ok = d["diferenca_db"] >= 12
            log(f"voz x música: {d['diferenca_db']} dB -> {'OK' if ok else 'REPROVADO (música alta)'}")
            break

    # 2) tamanho do arquivo
    mb = Path(a.video).stat().st_size / 1e6
    mbs = mb / max(0.1, info["dur"])
    log(f"arquivo {mb:.0f} MB ({mbs:.2f} MB/s) -> {'OK' if mbs <= 1.6 else 'GRANDE DEMAIS: confira crf/maxrate/grão'}")
    # 3) piscada / corte no meio do nada (28/11: "o vídeo fica piscando"):
    #    - quadro preto numa metade da tela; - flash = duas trocas de imagem a <= 3 frames uma da outra;
    #    - troca de imagem fora das bordas planejadas (cena/jump cut) = corte DENTRO do take (B-roll emendada).
    import json
    rd = Path(a.render) if a.render else Path(a.video).parent / "_render"
    bordas = []
    if (rd / "timeline_final.json").exists():
        for sg in json.loads((rd / "timeline_final.json").read_text(encoding="utf-8")):
            bordas += [sg["ini"], sg["fim"]]
    if (rd.parent / "cortes.json").exists():
        bordas += json.loads((rd.parent / "cortes.json").read_text(encoding="utf-8")).get("cortes", [])
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.video, "-an", "-vf",
                        "scale=180:-2,select='gt(scene,0.10)',showinfo", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    trocas = [float(x) for x in re.findall(r"pts_time:([\d.]+)", p.stderr)]
    flashes = [round(t2, 2) for t1, t2 in zip(trocas, trocas[1:]) if t2 - t1 <= 3.5 / 30]
    soltos = [round(t, 2) for t in trocas if bordas and all(abs(t - b) > 0.08 for b in bordas)]
    pretos = []
    metades = (["crop=iw:ih/2:0:0", "crop=iw:ih/2:0:ih/2"] if vertical else ["null"])
    for crop in metades:
        p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.video, "-an", "-vf",
                            f"{crop},scale=160:-2,blackframe=amount=85:threshold=24", "-f", "null", "-"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        pretos += [round(float(t), 2) for t in re.findall(r"blackframe.*? t:([\d.]+)", p.stderr)]
    pretos = sorted(set(pretos))
    log(f"piscada: {len(flashes)} flash(es) {flashes[:8]} | quadro preto: {pretos[:8]} | "
        f"troca fora do plano (corte dentro do take?): {soltos[:8]}")
    if flashes or pretos:
        log("REPROVADO: vídeo pisca. Abra os frames nesses tempos e corrija (take com corte interno, borda de cena "
            "colada num jump cut, B-roll curta demais).")
        ok = False
    elif soltos:
        log("CONFERIR: troca de imagem fora das bordas planejadas -> veja se o take tem corte interno e encurte.")
    if not ok:
        sys.exit(2)


if __name__ == "__main__":
    main()
