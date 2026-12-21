"""Corte seco em cima da fala: remove silêncio, respiro e trechos marcados como erro/repetição.

python cut.py BRUTO.mp4 --palavras palavras.json --out PASTA [--remover remover.json]
       [--gap 0.25] [--pre 0.06] [--pos 0.10]

remover.json (opcional, o Claude escreve depois de ler a transcrição):
  {"palavras": [[i_ini, i_fim], ...], "tempos": [[s, e], ...]}
  -> remove takes errados, frases repetidas, "é... ", gaguejo.

Gera: PASTA/corte.mp4, PASTA/palavras_corte.json (tempos já na linha do tempo cortada),
      PASTA/cortes.json (instantes dos jump cuts na linha do tempo nova)
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import FPS, load_json, log, need, probe, run, save_json  # noqa: E402


HOP = 0.01  # envelope de 10 ms


def envelope(video):
    """dB RMS a cada 10 ms. O corte usa o ÁUDIO pra achar onde a voz começa/termina de verdade:
    o tempo de palavra do Whisper erra o fim da sílaba e cortava a ponta da fala (27/11)."""
    import subprocess
    import numpy as np
    r = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000",
                        "-f", "f32le", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.float32)
    n = int(16000 * HOP)
    a = a[: len(a) // n * n].reshape(-1, n)
    return 20 * np.log10(np.sqrt((a ** 2).mean(axis=1)) + 1e-9)


def segmentos(todas, tirar, env, dur, gap, pre, pos):
    """todas = TODAS as palavras do bruto (em ordem); tirar = índices removidos.
    - Fronteira com silêncio: estende até a voz acabar (energia), + respiro (pos/pre).
    - Fronteira com trecho REMOVIDO (erro/repetição): corta no ponto mais silencioso entre a última palavra
      que fica e a primeira que sai (nunca colado na correção).
    - Pausa interna > gap: vira corte, mas sobra respiro natural dos dois lados."""
    import numpy as np
    fala = np.median([env[int(w["s"] / HOP):max(int(w["s"] / HOP) + 1, int(w["e"] / HOP))].mean() for w in todas])
    piso = np.percentile(env, 10)
    thr = max(piso + 6, fala - 24)
    # limiar de PAUSA mais alto: respiração/resíduo (ex.: voz separada por demucs) a -45 dB
    # quebrava o trecho silencioso e a pausa de 0,7 s não virava corte (28/11)
    thr_pausa = max(thr, fala - 18)

    def e_at(t):
        k = min(len(env) - 1, max(0, int(t / HOP)))
        return env[k]

    def vale(a, b):  # instante mais silencioso entre a e b
        a, b = max(0.0, a), min(dur, b)
        if b - a < 2 * HOP:
            return (a + b) / 2
        ks = range(int(a / HOP), int(b / HOP) + 1)
        k = min(ks, key=lambda k: env[min(k, len(env) - 1)])
        return k * HOP

    def silencio(a, b):  # maior trecho contínuo abaixo do limiar entre a e b (s)
        run = best = 0
        for k in range(int(a / HOP), int(b / HOP) + 1):
            if env[min(k, len(env) - 1)] < thr_pausa:
                run += 1
                best = max(best, run)
            else:
                run = 0
        return best * HOP

    # 03/12: voz REAL = passa de fala-10 (sílaba falada), depois volta até 0,10 s enquanto > thr_pausa (consoante
    # suave). Com o limiar baixo o chiado do Veo (-33..-40 dB) contava como voz e a palavra esticada pelo Whisper
    # ("until" 1,0 s, "because" 1,1 s) trazia 0,8–1 s de silêncio junto (frank_07 reprovado, 02/12).
    forte = fala - 10

    def voz_ini(w):  # 1º instante com voz dentro da palavra (o Whisper às vezes começa cedo)
        t = w["s"]
        while t < w["e"] - 0.08 and e_at(t) < forte:
            t += HOP
        t0 = t
        while t - HOP >= w["s"] - 0.05 and t0 - t < 0.10 and e_at(t - HOP) > thr_pausa:
            t -= HOP
        return t

    def voz_fim(w):  # último instante com voz (o Whisper às vezes termina tarde, em cima do silêncio)
        t = w["e"]
        while t > w["s"] + 0.08 and e_at(t - HOP) < forte:
            t -= HOP
        t0 = t
        while t + HOP <= w["e"] + 0.05 and t - t0 < 0.10 and e_at(t) > thr_pausa:
            t += HOP
        return t

    def buraco(w1, w2):  # 29/11: avatar de IA (Veo) tem chiado/room tone em -33..-40 dB no fim de cada take:
        # o silencio() nunca achava trecho "silencioso" e pausas de 1,6–2 s ficavam. Sem palavra por >= 0,6 s
        # e energia média bem abaixo da fala = pausa, mesmo com chiado.
        a, b = voz_fim(w1) + 0.08, voz_ini(w2) - 0.08
        if b - a < 0.45:
            return False
        return float(env[int(a / HOP):int(b / HOP)].mean()) < fala - 8

    def pausa(w1, w2):  # só vira corte se o ÁUDIO tiver silêncio de verdade
        # 28/11: o Whisper estica o fim da palavra por cima do silêncio ("up," 0,64 s) e o buraco entre
        # palavras some; pausas de 0,8 s passavam. Agora mede o silêncio real desde o meio da 1ª palavra.
        # 03/12: mede até a voz REAL da 2ª palavra (o silêncio pode estar escondido dentro dela)
        return silencio(w1["s"] + 0.5 * (w1["e"] - w1["s"]), voz_ini(w2) + 0.05) >= gap - 0.1 or buraco(w1, w2)

    thr_ext = max(thr, fala - 16)  # extensão até a voz acabar: chiado de fundo não conta como voz (29/11)


    segs, cur = [], None
    for idx, w in enumerate(todas):
        if w["i"] in tirar:
            continue
        prev = todas[idx - 1] if idx > 0 else None
        nxt = todas[idx + 1] if idx + 1 < len(todas) else None
        # começo deste pedaço
        if cur is None or (prev is not None and (prev["i"] in tirar or pausa(prev, w))):
            if prev is not None and prev["i"] in tirar:
                s = vale(prev["e"] - 0.03, w["s"] + 0.02)
            else:
                lim = (voz_fim(prev) if prev else 0.0)
                t = voz_ini(w)
                while t - HOP > lim and w["s"] - t < 0.30 and e_at(t - HOP) > thr_ext:
                    t -= HOP
                s = max((lim + t) / 2 if prev else 0.0, t - pre)
            if cur is not None:
                segs.append(cur)
            cur = [s, w["e"]]
        # fim deste pedaço
        if nxt is None or nxt["i"] in tirar or pausa(w, nxt):
            if nxt is not None and nxt["i"] in tirar:
                e = vale(w["e"] - 0.02, nxt["s"] + 0.03)
            else:
                lim = voz_ini(nxt) if nxt else dur
                t = t0 = voz_fim(w)
                while t + HOP < lim and t - t0 < 0.30 and e_at(t) > thr_ext:
                    t += HOP
                e = min((lim + t) / 2 if nxt else dur, t + pos)
            cur[1] = e
            segs.append(cur)
            cur = None
    if cur is not None:
        segs.append(cur)
    out = []
    for s, e in segs:
        if out and s - out[-1][1] < 0.05:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return [[round(s, 3), round(e, 3)] for s, e in out if e - s >= 0.12]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--palavras", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--remover")
    ap.add_argument("--gap", type=float, default=0.35, help="pausa interna acima disso vira corte (s)")
    ap.add_argument("--pre", type=float, default=0.06, help="respiro antes da voz começar (depois da energia)")
    ap.add_argument("--pos", type=float, default=0.12, help="respiro depois da voz acabar (depois da energia)")
    a = ap.parse_args()
    need("ffmpeg")

    info = probe(a.video)
    palavras = load_json(a.palavras)
    remover = load_json(a.remover) if a.remover else {}
    tirar = set()
    for i0, i1 in remover.get("palavras", []):
        tirar.update(range(i0, i1 + 1))
    for s, e in remover.get("tempos", []):
        tirar.update(w["i"] for w in palavras if w["s"] >= s - 0.01 and w["e"] <= e + 0.01)
    fica = [w for w in palavras if w["i"] not in tirar]
    segs = segmentos(palavras, tirar, envelope(a.video), info["dur"], a.gap, a.pre, a.pos)
    if not segs:
        raise SystemExit("Nada sobrou depois do corte.")

    # alinha cada segmento a frames inteiros pra não dessincronizar
    segs = [[round(s * FPS) / FPS, round(e * FPS) / FPS] for s, e in segs]
    segs = [s for s in segs if s[1] > s[0]]

    # normaliza resolução: lado menor = 1080 (mantém orientação do bruto)
    w, h = info["w"], info["h"]
    scale = "scale=-2:1080" if w >= h else "scale=1080:-2"

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    lines = []
    for k, (s, e) in enumerate(segs):
        lines.append(f"[0:v]trim=start={s}:end={e},setpts=PTS-STARTPTS,fps={FPS},{scale},setsar=1[v{k}];")
        lines.append(f"[0:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS,"
                     f"afade=t=in:d=0.012,afade=t=out:st={max(0, e - s - 0.015):.3f}:d=0.015[a{k}];")
    lines.append("".join(f"[v{k}][a{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[vo][ao]")
    script = out / "corte_filtro.txt"
    script.write_text("\n".join(lines), encoding="utf-8")
    run(["ffmpeg", "-i", str(Path(a.video).resolve()), "-filter_complex_script", script.name, "-map", "[vo]", "-map", "[ao]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "corte.mp4"], cwd=out)

    # remapeia tempos das palavras
    # cada palavra vai pro segmento com mais sobreposição (borda pela energia ≠ tempo do Whisper;
    # pelo "s" sumiam "If"/"and", pelo meio sumia "it." esticado em cima do silêncio — 28/11)
    dono = {}
    for w in fica:
        ov = [min(w["e"], e) - max(w["s"], s) for s, e in segs]
        k = max(range(len(segs)), key=lambda k: ov[k])
        if ov[k] > -0.05:
            dono[w["i"]] = k
    novas, cortes, t0 = [], [], 0.0
    for k_seg, (s, e) in enumerate(segs):
        for w in fica:
            if dono.get(w["i"]) == k_seg:
                novas.append({**w, "i": len(novas), "orig": w["i"],
                              "s": round(t0 + min(max(w["s"], s), e - 0.1) - s, 3),
                              "e": round(t0 + min(max(w["e"], s + 0.1), e) - s, 3)})
        t0 += e - s
        cortes.append(round(t0, 3))
    save_json(novas, out / "palavras_corte.json")
    save_json({"cortes": cortes[:-1], "duracao": round(t0, 3), "segmentos_bruto": segs}, out / "cortes.json")
    log(f"Bruto {info['dur']:.1f}s -> corte {t0:.1f}s | {len(segs)} pedaços | {len(fica)} palavras")


if __name__ == "__main__":
    main()
