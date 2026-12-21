"""Acha onde está o rosto no vídeo (posição média), pra enquadrar e posicionar legenda no lado vazio.

python detect_face.py VIDEO.mp4 --out PASTA
Gera: PASTA/rosto.json {"x":0.62,"y":0.31,"h":0.18,"lado_vazio":"esquerda"}  (0-1, relativo ao quadro)
"""
import argparse
import statistics
import sys
from pathlib import Path

import cv2

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import log, save_json  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", required=True)
    ap.add_argument("--amostras", type=int, default=24)
    a = ap.parse_args()

    xml = Path(__file__).resolve().parent.parent / "assets" / "haarcascade_frontalface_default.xml"
    cas = cv2.CascadeClassifier(str(xml))
    if cas.empty():
        cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    cap = cv2.VideoCapture(a.video)
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 1
    xs, ys, hs = [], [], []
    W = H = 1
    for k in range(a.amostras):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(n * (k + 0.5) / a.amostras))
        ok, fr = cap.read()
        if not ok:
            continue
        H, W = fr.shape[:2]
        g = cv2.cvtColor(cv2.resize(fr, (W // 2, H // 2)), cv2.COLOR_BGR2GRAY)
        g = cv2.equalizeHist(g)
        faces = cas.detectMultiScale(g, 1.1, 5, minSize=(30, 30))
        if len(faces):
            x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
            xs.append((x + w / 2) * 2 / W)
            ys.append((y + h / 2) * 2 / H)
            hs.append(h * 2 / H)
    cap.release()
    if xs:
        r = {"x": round(float(statistics.median(xs)), 3), "y": round(float(statistics.median(ys)), 3),
             "h": round(float(statistics.median(hs)), 3), "achou": len(xs)}
    else:
        r = {"x": 0.5, "y": 0.35, "h": 0.2, "achou": 0}
        log("Rosto não detectado; usando centro. Confira nos frames.")
    r["lado_vazio"] = "esquerda" if r["x"] > 0.56 else ("direita" if r["x"] < 0.44 else "nenhum")
    save_json(r, Path(a.out) / "rosto.json")
    log(f"rosto {r}")


if __name__ == "__main__":
    main()
