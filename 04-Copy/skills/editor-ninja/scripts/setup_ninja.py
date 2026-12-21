"""Instala/verifica tudo que o Editor Ninja precisa. Rode uma vez (e sempre que algo faltar).

O que ele faz, em ordem (nada fora da pasta do Python, da pasta da skill e do cache do Whisper):
  1. confere o Python (3.10+) e o ffmpeg (programa que corta e monta o vídeo)
  2. instala as bibliotecas Python (Whisper, OpenCV, yt-dlp, Pillow...) com pip
  3. baixa as fontes das legendas (Google Fonts, licença livre) pra pasta da skill
  4. baixa o modelo de transcrição Whisper "medium" (~1,5 GB, uma vez só)
  5. testa a placa de vídeo NVIDIA (se tiver, transcreve ~6x mais rápido)
  6. mede o computador (forte / médio / fraco) e define quanto tempo cada edição vai levar

python setup_ninja.py            -> verifica e instala o que faltar
python setup_ninja.py --check    -> só verifica
python setup_ninja.py --npm-dir PASTA  -> usa pacotes @fontsource já baixados (offline)
"""
import argparse
import importlib
import io
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import AVISO_TESTE, FONTES, FONTS_DIR, font_file, log  # noqa: E402

PY_DEPS = {"faster_whisper": "faster-whisper", "cv2": "opencv-python<5", "yt_dlp": "yt-dlp", "PIL": "pillow",
           "numpy": "numpy", "fontTools": "fonttools",
           "truststore": "truststore"}  # certificados do Windows pro yt-dlp (antivírus/proxy)
CDN = "https://cdn.jsdelivr.net/npm/@fontsource/{pkg}@5/files/{pkg}-{sub}-{w}-{st}.woff"


def check_python():
    v = sys.version_info
    if v < (3, 10):
        log(f"FALTA Python 3.10+ (você tem {v.major}.{v.minor}). Instale o 3.12: "
            + ("winget install Python.Python.3.12" if platform.system() == "Windows" else "brew install python@3.12"))
        return False
    log(f"Python {v.major}.{v.minor} OK")
    return True


def check_modelo(install, modelo="medium"):
    """Baixa o Whisper no setup (1,5 GB). Antes baixava no 1º vídeo e parecia travado."""
    try:
        from faster_whisper import download_model
    except Exception:  # noqa: BLE001
        return False
    try:
        download_model(modelo, local_files_only=True)
        log(f"Modelo de transcrição ({modelo}) OK")
        return True
    except Exception:  # noqa: BLE001
        if not install:
            log(f"FALTA o modelo de transcrição ({modelo}, ~1,5 GB)")
            return False
    log(f"Baixando o modelo de transcrição Whisper {modelo} (~1,5 GB, só desta vez; pode levar alguns minutos)...")
    try:
        download_model(modelo)
        log(f"Modelo de transcrição ({modelo}) OK")
        return True
    except Exception as e:  # noqa: BLE001
        log(f"Modelo não baixou ({str(e)[:120]}). Ele baixa sozinho no 1º vídeo; confira a internet.")
        return False


def check_ffmpeg():
    ok = shutil.which("ffmpeg") and shutil.which("ffprobe")
    if ok:
        log("ffmpeg OK")
        return True
    so = platform.system()
    dica = {"Windows": "winget install Gyan.FFmpeg   (feche e abra o terminal depois)",
            "Darwin": "brew install ffmpeg"}.get(so, "sudo apt install ffmpeg")
    log(f"FALTA ffmpeg. Instale com: {dica}")
    return False


def check_py(install):
    falta = []
    for mod, pkg in PY_DEPS.items():
        try:
            m = importlib.import_module(mod)
            if mod == "cv2" and not hasattr(m, "CascadeClassifier"):
                raise ImportError("OpenCV 5 sem detector de rosto")  # força opencv-python<5
        except Exception:
            falta.append(pkg)
    if falta and install:
        log(f"Instalando: {' '.join(falta)}")
        cmd = [sys.executable, "-m", "pip", "install", "-q", *falta]
        r = subprocess.run(cmd)
        if r.returncode != 0:
            subprocess.run(cmd + ["--break-system-packages"])
        return check_py(False)
    if falta:
        log(f"FALTA python: {' '.join(falta)}")
        return False
    log("Python deps OK")
    return True


def woff_to_ttf(data, out, family):
    from fontTools.ttLib import TTFont
    f = TTFont(io.BytesIO(data))
    f.flavor = None
    name = f["name"]
    for rec in list(name.names):
        if rec.nameID in (1, 4, 6, 16, 17, 21, 22):
            name.removeNames(nameID=rec.nameID)
    ps = family.replace(" ", "")
    for nid, val in ((1, family), (2, "Regular"), (4, family), (6, ps), (16, family), (17, "Regular")):
        name.setName(val, nid, 3, 1, 0x409)
        name.setName(val, nid, 1, 0, 0)
    # marca como Regular para o libass não tentar sintetizar bold/italic
    f["OS/2"].fsSelection = (f["OS/2"].fsSelection & ~0b100001) | 0b1000000
    f["head"].macStyle = 0
    f.save(out)


def fetch_font(key, spec, npm_dir):
    data = b""  # subset "latin" já cobre á é í ó ú â ê ô ã õ ç
    if npm_dir:
        for tgz in Path(npm_dir).glob(f"fontsource-{spec['pkg']}-[0-9]*.tgz"):
            with tarfile.open(tgz) as t:
                m = t.getmember(f"package/files/{spec['pkg']}-latin-{spec['w']}-{spec['st']}.woff")
                data = t.extractfile(m).read()
    if not data:
        url = CDN.format(pkg=spec["pkg"], sub="latin", w=spec["w"], st=spec["st"])
        with urllib.request.urlopen(url, timeout=30) as r:
            data = r.read()
    woff_to_ttf(data, font_file(key), spec["ass"])


def check_fonts(install, npm_dir):
    FONTS_DIR.mkdir(parents=True, exist_ok=True)
    falta = [k for k in FONTES if not font_file(k).exists()]
    if falta and install:
        for k in falta:
            try:
                fetch_font(k, FONTES[k], npm_dir)
                log(f"fonte {k} OK")
            except Exception as e:  # noqa: BLE001
                log(f"fonte {k} falhou ({e}). Tente: npm pack @fontsource/{FONTES[k]['pkg']} e --npm-dir")
        falta = [k for k in FONTES if not font_file(k).exists()]
    log("Fontes OK" if not falta else f"FALTAM fontes: {falta}")
    return not falta


def _gpu_roda():
    """Teste de verdade: carrega o Whisper tiny na GPU e transcreve 1 s de silêncio.
    (contar a placa não basta: sem cuBLAS/cuDNN o ctranslate2 acha a GPU e quebra na hora de usar)"""
    import numpy as np
    from transcribe import liberar_dlls_cuda
    liberar_dlls_cuda()
    from faster_whisper import WhisperModel
    m = WhisperModel("tiny", device="cuda", compute_type="float16")
    list(m.transcribe(np.zeros(16000, dtype=np.float32))[0])


def check_gpu(install):
    try:
        import ctranslate2
        n = ctranslate2.get_cuda_device_count()
    except Exception:
        log("ctranslate2 indisponível ainda")
        return
    if not n:
        log("GPU para transcrição: não, vai usar CPU (medium, ~2 min por minuto de vídeo; funciona)")
        return
    try:
        _gpu_roda()
        log("GPU para transcrição: OK (rápida)")
        return
    except Exception as e:  # noqa: BLE001
        erro = str(e)[:120]
    if install:
        log(f"GPU achada mas não roda ({erro}). Instalando cuBLAS + cuDNN do CUDA 12...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "nvidia-cublas-cu12", "nvidia-cudnn-cu12==9.*"])
        try:
            subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, r'%s'); "
                            "from setup_ninja import _gpu_roda; _gpu_roda()" % Path(__file__).resolve().parent],
                           check=True, capture_output=True)
            log("GPU para transcrição: OK (rápida)")
            return
        except Exception:  # noqa: BLE001
            pass
    log(f"GPU não roda ({erro}). Transcrição vai na CPU (funciona, mais lenta).")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--npm-dir")
    a = ap.parse_args()
    inst = not a.check
    log(AVISO_TESTE)
    log("Preparando o ambiente do Editor Ninja: Python, ffmpeg, bibliotecas, fontes, modelo de transcrição, GPU "
        "e velocidade do PC.")
    if not check_python():
        sys.exit(1)
    res = {"ffmpeg": check_ffmpeg(), "bibliotecas Python": check_py(inst), "fontes": check_fonts(inst, a.npm_dir)}
    res["modelo de transcrição"] = check_modelo(inst) if res["bibliotecas Python"] else False
    check_gpu(inst)
    if res["ffmpeg"] and res["bibliotecas Python"]:
        try:
            from maquina import medir, resumo
            log(resumo(medir()))
        except Exception as e:  # noqa: BLE001
            log(f"medição do PC falhou ({str(e)[:100]}): vou tratar como médio")
    falta = [k for k, ok in res.items() if not ok]
    if not falta:
        log("TUDO PRONTO. O Ninja pode editar.")
    else:
        log(f"Ainda falta: {', '.join(falta)} (veja as linhas acima). Rode de novo depois de resolver.")
        sys.exit(1)


if __name__ == "__main__":
    main()
