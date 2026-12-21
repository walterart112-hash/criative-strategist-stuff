"""Junta takes separados (avatar de IA tipo Veo: 6 x 8 s, ou vários takes de celular) num bruto só.

python juntar.py 1.mp4 2.mp4 3.mp4 --out brutos/nome.mp4
python juntar.py pasta_dos_takes/ --out brutos/nome.mp4
python juntar.py takes.zip --out brutos/nome.mp4

- Ordem natural pelo nome (1, 2, ..., 10; nunca 1, 10, 2). Confira a ordem impressa antes de seguir.
- Normaliza tudo pro tamanho/fps do 1º take (pad preto se algum vier diferente), áudio 48 kHz estéreo, e
  recodifica com qualidade alta (crf 16): emenda sem salto de áudio nem frame congelado.
- Take sem áudio ganha silêncio (senão o concat desalinha voz e imagem).
- Não corta nada: as pausas e o chiado do fim de cada take saem no cut.py, como num bruto normal.
"""
import argparse
import re
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import log, need, probe, run  # noqa: E402

VIDEO = {".mp4", ".mov", ".m4v", ".mkv", ".webm"}


def ordem_natural(p):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


def listar(entradas, tmp):
    arqs = []
    for e in map(Path, entradas):
        if e.is_dir():
            arqs += [p for p in e.iterdir() if p.suffix.lower() in VIDEO]
        elif e.suffix.lower() == ".zip":
            destino = Path(tmp) / e.stem
            with zipfile.ZipFile(e) as z:
                z.extractall(destino)
            arqs += [p for p in destino.rglob("*") if p.suffix.lower() in VIDEO and "__MACOSX" not in p.parts]
        elif e.suffix.lower() in VIDEO and e.exists():
            arqs.append(e)
        else:
            raise SystemExit(f"Não achei vídeo em: {e}")
    if len(entradas) == 1 or any(Path(e).is_dir() or Path(e).suffix.lower() == ".zip" for e in entradas):
        arqs.sort(key=ordem_natural)
    return arqs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entradas", nargs="+", help="arquivos (na ordem), uma pasta ou um .zip")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    need("ffmpeg")
    with tempfile.TemporaryDirectory() as tmp:
        arqs = listar(a.entradas, tmp)
        if len(arqs) < 2:
            raise SystemExit("Precisa de pelo menos 2 takes.")
        infos = [probe(p) for p in arqs]
        w, h = infos[0]["w"], infos[0]["h"]
        fps = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                   "-of", "csv=p=0", str(arqs[0])]).strip() or "30"
        log("ordem: " + " | ".join(f"{p.name} ({i['dur']:.1f}s)" for p, i in zip(arqs, infos)))
        cmd, filtros, pares = ["ffmpeg"], [], []
        for p in arqs:
            cmd += ["-i", str(p)]
        n = len(arqs)
        for k, info in enumerate(infos):
            filtros.append(f"[{k}:v]scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,"
                           f"setsar=1,fps={fps},format=yuv420p[v{k}]")
            if info["has_audio"]:
                filtros.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,apad,"
                               f"atrim=0:{info['dur']:.3f}[a{k}]")
            else:
                filtros.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{info['dur']:.3f}[a{k}]")
            pares.append(f"[v{k}][a{k}]")
        filtros.append("".join(pares) + f"concat=n={n}:v=1:a=1[v][a]")
        script = Path(tmp) / "f.txt"
        script.write_text(";\n".join(filtros), encoding="utf-8")
        out = Path(a.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        run(cmd + ["-filter_complex_script", str(script), "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
                   "-crf", "16", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)])
    log(f"bruto: {out} ({probe(out)['dur']:.1f}s, {n} takes). Agora: transcribe.py {out} ...")


if __name__ == "__main__":
    main()
