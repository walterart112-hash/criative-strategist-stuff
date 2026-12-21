"""Mede o computador e classifica em forte / medio / fraco. Define o orçamento de tempo de cada edição.

python maquina.py            -> mede de novo (~20 s) e salva em ~/.editor-ninja/maquina.json
python maquina.py --ver      -> só mostra o que já foi medido

O setup roda isso sozinho. Os scripts (render, transcribe) leem o nível pra escolher preset/modelo,
e o SKILL.md usa o orçamento pra decidir quantas prévias e quanto tempo caçar takes.
"""
import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import log  # noqa: E402

ARQ = Path.home() / ".editor-ninja" / "maquina.json"

# Orçamento total por vídeo (do pedido ao arquivo final), em minutos, e como o fluxo muda.
NIVEIS = {
    "forte": {"teto_min": 10, "previas": 0, "busca_takes_min": 3,
              "descricao": "forte: entrego cada vídeo em até 10 minutos"},
    "medio": {"teto_min": 15, "previas": 1, "busca_takes_min": 4,
              "descricao": "médio: cada vídeo leva até uns 15 minutos"},
    "fraco": {"teto_min": 25, "previas": 1, "busca_takes_min": 4,
              "descricao": "mais simples: cada vídeo leva uns 20 a 25 minutos (funciona igual, só demora mais)"},
}
PRESET = {  # x264 do render final: (normal, qualidade alta)
    "forte": ("medium", "slow"),
    "medio": ("faster", "medium"),
    "fraco": ("veryfast", "faster"),
}


def _ram_gb():
    try:
        if platform.system() == "Windows":
            import ctypes

            class M(ctypes.Structure):
                _fields_ = [("l", ctypes.c_ulong), ("load", ctypes.c_ulong), ("total", ctypes.c_ulonglong),
                            ("a", ctypes.c_ulonglong * 6)]
            m = M()
            m.l = ctypes.sizeof(M)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
            return round(m.total / 2 ** 30)
        if platform.system() == "Darwin":
            return round(int(subprocess.check_output(["sysctl", "-n", "hw.memsize"])) / 2 ** 30)
        return round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2 ** 30)
    except Exception:  # noqa: BLE001
        return None


def _cpu_nome():
    try:
        if platform.system() == "Windows":
            import winreg
            k = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0")
            return winreg.QueryValueEx(k, "ProcessorNameString")[0].strip()
        if platform.system() == "Darwin":
            return subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip()
        for ln in open("/proc/cpuinfo"):
            if ln.startswith("model name"):
                return ln.split(":", 1)[1].strip()
    except Exception:  # noqa: BLE001
        pass
    return platform.processor() or "?"


def _gpu():
    """(nome, roda_whisper). Só conta GPU que transcreve de verdade."""
    nome = None
    if shutil.which("nvidia-smi"):
        try:
            nome = subprocess.check_output(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"],
                                           text=True, timeout=10).splitlines()[0].strip()
        except Exception:  # noqa: BLE001
            pass
    if not nome:
        return None, False
    try:
        r = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, r'%s'); "
                            "from setup_ninja import _gpu_roda; _gpu_roda()" % Path(__file__).resolve().parent],
                           capture_output=True, timeout=180)
        return nome, r.returncode == 0
    except Exception:  # noqa: BLE001
        return nome, False


def _bench_encode():
    """Codifica 4 s de 1080x1920 como o render final (x264 medium). Devolve quantas vezes o tempo real."""
    seg = 4
    with tempfile.TemporaryDirectory() as td:
        t0 = time.time()
        r = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", f"testsrc2=size=1080x1920:rate=30:duration={seg}",
                            "-vf", "noise=alls=8:allf=t", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
                            "-pix_fmt", "yuv420p", str(Path(td) / "b.mp4")], capture_output=True)
        dt = time.time() - t0
    return round(seg / dt, 2) if r.returncode == 0 and dt > 0 else None


def classificar(m):
    enc, ram, gpu = m.get("encode_x_tempo_real") or 0, m.get("ram_gb") or 8, m.get("gpu_transcreve")
    # calibrado 03/12: Ryzen 7 7700X + RTX 5060 + 31 GB = 1,46x -> forte (render real 36 s de vídeo em 29 s).
    # notebook 4 núcleos sem NVIDIA fica ~0,3x -> fraco.
    if gpu and enc >= 1.0 and ram >= 16:
        return "forte"
    if gpu or (enc >= 0.6 and ram >= 8):
        return "medio"
    return "fraco"


def medir():
    log("Medindo o computador (processador, memória, placa de vídeo e um teste de velocidade de ~10 s)...")
    gnome, groda = _gpu()
    m = {"cpu": _cpu_nome(), "threads": os.cpu_count(), "ram_gb": _ram_gb(), "gpu": gnome, "gpu_transcreve": groda,
         "encode_x_tempo_real": _bench_encode(), "sistema": platform.system(), "medido_em": time.strftime("%Y-%m-%d")}
    m["nivel"] = classificar(m)
    enc = m["encode_x_tempo_real"] or 0.3
    # estimativas por MINUTO de vídeo (scripts; o resto do tempo é o Ninja pensando, caçando takes e conferindo)
    m["estimativa_por_minuto"] = {
        "transcricao_s": 15 if groda else (90 if (m["threads"] or 4) >= 8 else 180),
        "render_final_s": round(60 / max(enc, 0.1) * 1.1),
    }
    m.update({k: v for k, v in NIVEIS[m["nivel"]].items()})
    ARQ.parent.mkdir(parents=True, exist_ok=True)
    ARQ.write_text(json.dumps(m, ensure_ascii=False, indent=2), encoding="utf-8")
    return m


def maquina():
    """Lê o perfil salvo (sem medir). Sem medição -> 'medio'."""
    try:
        m = json.loads(ARQ.read_text(encoding="utf-8"))
        if m.get("nivel") in NIVEIS:
            return m
    except Exception:  # noqa: BLE001
        pass
    return {"nivel": "medio", **NIVEIS["medio"]}


def resumo(m):
    g = m.get("gpu") or "sem placa NVIDIA"
    gtxt = f"{g} (transcreve rápido)" if m.get("gpu_transcreve") else f"{g} (transcrição vai no processador)"
    e = m.get("estimativa_por_minuto", {})
    return (f"PC: {m.get('cpu')} | {m.get('threads')} threads | {m.get('ram_gb')} GB RAM | {gtxt} | "
            f"render {m.get('encode_x_tempo_real')}x tempo real\n"
            f"[ninja] NÍVEL {m['nivel'].upper()}: {m['descricao']}. "
            f"Por minuto de vídeo: transcrição ~{e.get('transcricao_s', '?')} s, render final ~{e.get('render_final_s', '?')} s.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ver", action="store_true")
    a = ap.parse_args()
    m = maquina() if a.ver else medir()
    log(resumo(m) if "cpu" in m else "Ainda não medido. Rode: python maquina.py")
    print(json.dumps({k: m[k] for k in ("nivel", "teto_min", "previas", "busca_takes_min")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
