"""Prepara um take baixado (TikTok/Reels/YouTube): corta o trecho, ACHA A LEGENDA QUEIMADA e recorta fora dela.

python preparar_take.py cand/x.mp4 --ini 3.3 --fim 4.9 --out broll/02_cerveja.mp4
python preparar_take.py cand/x.mp4 --ini 0 --fim 3 --out broll/01.mp4 --formato wide     (take tela cheia 16:9)
  --formato split (padrão): janela 1080x1040 (metade de cima + faixa do degradê), a mesma área que o render usa.
  --foco 0.4   : onde fica o assunto (0 = topo, 1 = base) quando sobra espaço pra escolher.
  --sem-texto  : não procurar legenda (take limpo).

Como acha a legenda: TikTok/Reels queimam texto claro com contorno/sombra escura, PARADO no mesmo lugar enquanto
o fundo mexe. O script amostra ~16 quadros do trecho, marca pixel claro colado em pixel escuro, fica só com o que
persiste em >= 55% dos quadros, e transforma isso em faixas horizontais. Depois escolhe a maior janela na proporção
certa que não encosta em nenhuma faixa (se não couber na largura toda, estreita a janela mantendo a proporção).

Também avisa corte de câmera dentro do trecho (o take pisca no vídeo) e grava PREVIEW.jpg ao lado da saída:
quadro do meio com as faixas de texto em vermelho e a janela escolhida em verde. ABRA o preview antes de usar.
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import log, need, run  # noqa: E402

JANELA = {"split": (1080, 1040), "wide": (1920, 1080)}


def quadros(cap, ini, fim, n):
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    out = []
    for t in np.linspace(ini, max(ini, fim - 1 / fps), n):
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, f = cap.read()
        if ok:
            out.append((t, f))
    return out


def faixas_texto(frames, h):
    """Faixas [y0, y1] (px) com texto queimado parado."""
    soma = None
    for _, f in frames:
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
        claro = ((g > 200) & (hsv[..., 1] < 90)).astype(np.uint8)
        escuro = cv2.dilate((g < 70).astype(np.uint8), np.ones((5, 5), np.uint8))
        borda = cv2.Canny(g, 80, 200) > 0
        m = (claro & escuro).astype(np.float32) * cv2.dilate(borda.astype(np.uint8), np.ones((3, 3), np.uint8))
        soma = m if soma is None else soma + m
    fixo = (soma / max(1, len(frames))) >= 0.55
    linha = fixo.sum(axis=1) / fixo.shape[1]
    tem = linha > 0.004
    # fecha buracos entre linhas de texto (entrelinha) e descarta ruído fino
    gap, minimo = int(h * 0.025), int(h * 0.008)
    faixas, y = [], 0
    while y < h:
        if tem[y]:
            y0 = y
            fim = y
            while y < h and (tem[y] or (y - fim) < gap):
                if tem[y]:
                    fim = y
                y += 1
            if fim - y0 >= minimo:
                pad = int(h * 0.012)
                faixas.append([max(0, y0 - pad), min(h, fim + pad)])
        y += 1
    return faixas


def escolher_janela(w, h, faixas, prop, foco):
    """Maior janela (x, y, cw, ch) com cw/ch = prop, livre das faixas; centrada horizontalmente."""
    livres, y = [], 0
    for a, b in sorted(faixas):
        if a > y:
            livres.append((y, a))
        y = max(y, b)
    if y < h:
        livres.append((y, h))
    melhor = None
    for a, b in livres:
        alt = b - a
        ch = min(alt, int(w / prop))
        cw = int(ch * prop)
        if cw < w * 0.45:  # estreito demais: vira zoom feio
            continue
        alvo = a + (alt - ch) * foco
        yy = int(min(max(a, alvo), b - ch))
        cand = (ch, (w - cw) // 2, yy, cw)
        if not melhor or cand[0] > melhor[0]:
            melhor = cand
    if not melhor:
        return None
    ch, x, yy, cw = melhor
    return x, yy, cw - cw % 2, ch - ch % 2


def cortes_camera(cap, ini, fim):
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    cap.set(cv2.CAP_PROP_POS_MSEC, ini * 1000)
    ant, cortes, t = None, [], ini
    while t < fim:
        ok, f = cap.read()
        if not ok:
            break
        hist = cv2.calcHist([cv2.cvtColor(cv2.resize(f, (160, 284)), cv2.COLOR_BGR2HSV)], [0, 1], None,
                            [30, 32], [0, 180, 0, 256])
        cv2.normalize(hist, hist)
        if ant is not None and cv2.compareHist(ant, hist, cv2.HISTCMP_BHATTACHARYYA) > 0.5:
            cortes.append(round(t - ini, 2))
        ant, t = hist, t + 1 / fps
    return cortes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--ini", type=float, required=True)
    ap.add_argument("--fim", type=float, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--formato", choices=list(JANELA), default="split")
    ap.add_argument("--foco", type=float, default=0.4)
    ap.add_argument("--sem-texto", action="store_true")
    a = ap.parse_args()
    need("ffmpeg")
    cap = cv2.VideoCapture(a.video)
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    ow, oh = JANELA[a.formato]
    frames = quadros(cap, a.ini, a.fim, 16)
    if not frames:
        raise SystemExit("Não consegui ler quadros nesse trecho (confira --ini/--fim).")
    faixas = [] if a.sem_texto else faixas_texto(frames, h)
    jan = escolher_janela(w, h, faixas, ow / oh, a.foco)
    if not jan:
        raise SystemExit(f"Texto queimado em quase todo o quadro ({faixas}): take descartado. Pegue outro.")
    x, y, cw, ch = jan
    if a.formato == "wide" and w < h:
        log("AVISO: take vertical no 16:9 é proibido (vira zoom gigante). Ache um take horizontal.")
    cortes = cortes_camera(cap, a.ini, a.fim)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-ss", f"{a.ini:.3f}", "-t", f"{a.fim - a.ini:.3f}", "-i", a.video, "-vf",
         f"crop={cw}:{ch}:{x}:{y},scale={ow}:{oh}:flags=lanczos,setsar=1,fps=30", "-an",
         "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", str(out)])
    meio = frames[len(frames) // 2][1].copy()
    for a0, b0 in faixas:
        cv2.rectangle(meio, (0, a0), (w - 1, b0), (0, 0, 255), max(2, w // 200))
    cv2.rectangle(meio, (x, y), (x + cw, y + ch), (0, 255, 0), max(3, w // 150))
    cv2.imwrite(str(out.with_name(out.stem + "_PREVIEW.jpg")), cv2.resize(meio, (360, int(360 * h / w))))
    tx = ", ".join(f"{a0 / h:.0%}-{b0 / h:.0%}" for a0, b0 in faixas) or "nenhuma"
    log(f"texto queimado: {tx} | janela y {y / h:.0%}-{(y + ch) / h:.0%}, largura {cw / w:.0%} | {out}")
    if cortes:
        log(f"AVISO: corte de câmera em {cortes} s do trecho: encurte (--fim) pra não piscar.")


if __name__ == "__main__":
    main()
