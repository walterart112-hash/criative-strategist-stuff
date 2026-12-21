"""Biblioteca compartilhada do Editor Ninja (caminhos, ffmpeg, fontes, cores)."""
import json
import re
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
ASSETS = SKILL_DIR / "assets"
FONTS_DIR = ASSETS / "fonts"
SFX_DIR = None  # não existe mais SFX sintético: só sons reais baixados pro projeto
FPS = 30

VERSAO = "1.33 (versão de teste)"
CONTATO = "Gustavo, no PV do WhatsApp ou no direct do Instagram"
AVISO_TESTE = (f"Editor Ninja {VERSAO}. Esta é uma VERSÃO DE TESTE: pode ter erro. Achou qualquer problema, "
               f"me fala \"Ninja, reporta um erro\" que eu monto o relatório, e manda pro {CONTATO}.")

CANVAS = {"split": (1080, 1920), "wide": (1920, 1080)}

# Catálogo de fontes. Todas OFL (uso comercial e redistribuição liberados).
# ass = nome de família único gravado no TTF convertido (evita confusão de peso no libass).
FONTES = {
    "fraunces_black":       {"pkg": "fraunces",          "w": 900, "st": "normal", "ass": "Ninja Fraunces Black"},
    "fraunces_bold":        {"pkg": "fraunces",          "w": 700, "st": "normal", "ass": "Ninja Fraunces Bold"},
    "dmserif":              {"pkg": "dm-serif-display",  "w": 400, "st": "normal", "ass": "Ninja DM Serif"},
    "playfair_bolditalic":  {"pkg": "playfair-display",  "w": 700, "st": "italic", "ass": "Ninja Playfair BoldItalic"},
    "instrument_italic":    {"pkg": "instrument-serif",  "w": 400, "st": "italic", "ass": "Ninja Instrument Italic"},
    "intertight_reg":       {"pkg": "inter-tight",       "w": 400, "st": "normal", "ass": "Ninja InterTight"},
    "intertight_bold":      {"pkg": "inter-tight",       "w": 700, "st": "normal", "ass": "Ninja InterTight Bold"},
    "intertight_bolditalic":{"pkg": "inter-tight",       "w": 700, "st": "italic", "ass": "Ninja InterTight BoldItalic"},
    "inter_light":          {"pkg": "inter",             "w": 300, "st": "normal", "ass": "Ninja Inter Light"},
    "inter_reg":            {"pkg": "inter",             "w": 400, "st": "normal", "ass": "Ninja Inter"},
    "inter_semibold":       {"pkg": "inter",             "w": 600, "st": "normal", "ass": "Ninja Inter SemiBold"},
    "inter_bold":           {"pkg": "inter",             "w": 700, "st": "normal", "ass": "Ninja Inter Bold"},
    "inter_bolditalic":     {"pkg": "inter",             "w": 700, "st": "italic", "ass": "Ninja Inter BoldItalic"},
    "montserrat_xbold":     {"pkg": "montserrat",        "w": 800, "st": "normal", "ass": "Ninja Montserrat XBold"},
    "archivo_black":        {"pkg": "archivo-black",     "w": 400, "st": "normal", "ass": "Ninja Archivo Black"},
    "anton":                {"pkg": "anton",             "w": 400, "st": "normal", "ass": "Ninja Anton"},
    "bebas":                {"pkg": "bebas-neue",        "w": 400, "st": "normal", "ass": "Ninja Bebas"},
    "space_grotesk":        {"pkg": "space-grotesk",     "w": 500, "st": "normal", "ass": "Ninja Space Grotesk"},
    "dmsans_med":           {"pkg": "dm-sans",           "w": 500, "st": "normal", "ass": "Ninja DM Sans"},
}


def font_file(key):
    return FONTS_DIR / f"{key}.ttf"


def font_ass(key):
    if key not in FONTES:
        raise SystemExit(f"Fonte desconhecida: {key}. Opções: {', '.join(FONTES)}")
    return FONTES[key]["ass"]


def need(binary):
    if not shutil.which(binary):
        raise SystemExit(f"'{binary}' não encontrado no PATH. Rode: python {SKILL_DIR/'scripts'/'setup_ninja.py'}")


_FF_MAJOR = None


def ffmpeg_major():
    """Versão principal do ffmpeg instalado (ex: 6, 7, 9). 0 se não der pra ler (build git)."""
    global _FF_MAJOR
    if _FF_MAJOR is None:
        try:
            out = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout
            m = re.search(r"ffmpeg version n?(\d+)\.", out)
            _FF_MAJOR = int(m.group(1)) if m else 99  # build git/sem número = novo
        except Exception:  # noqa: BLE001
            _FF_MAJOR = 99
    return _FF_MAJOR


def run(cmd, cwd=None, quiet=True):
    """Roda um comando; se falhar, mostra o final do stderr e para.

    Compatibilidade: o ffmpeg 7+ trocou -filter_complex_script por -/filter_complex
    (o 9 removeu o antigo). Aqui a troca é automática, então os scripts podem usar
    -filter_complex_script sempre. NUNCA usar o filtro drawtext (segfault no Windows):
    texto é sempre libass (.ass) ou PNG feito no Pillow.
    """
    if isinstance(cmd, list) and cmd and cmd[0] == "ffmpeg":
        cmd = ["ffmpeg", "-hide_banner", "-y", "-loglevel", "error"] + cmd[1:]
        if "-filter_complex_script" in cmd and ffmpeg_major() >= 7:
            cmd = ["-/filter_complex" if c == "-filter_complex_script" else c for c in cmd]
    r = subprocess.run(cmd, cwd=cwd, capture_output=quiet, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        err = (r.stderr or "")[-3000:]
        raise SystemExit(f"Falhou: {' '.join(map(str, cmd))[:400]}\n{err}")
    return r.stdout


def probe(path):
    need("ffprobe")
    out = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", str(path)])
    d = json.loads(out)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    w, h = (int(v["width"]), int(v["height"])) if v else (0, 0)
    rot = 0
    if v:
        for sd in v.get("side_data_list", []) or []:
            if "rotation" in sd:
                rot = abs(int(float(sd["rotation"])))
        rot = rot or abs(int(v.get("tags", {}).get("rotate", 0) or 0))
    if rot in (90, 270):
        w, h = h, w
    return {"dur": float(d["format"]["duration"]), "w": w, "h": h, "has_audio": a is not None}


def hex_to_ass(hexcolor, alpha=0):
    """#RRGGBB -> &HAABBGGRR (alpha 0 = opaco, 255 = transparente)."""
    h = hexcolor.lstrip("#")
    r, g, b = h[0:2], h[2:4], h[4:6]
    return f"&H{alpha:02X}{b}{g}{r}".upper()


def load_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save_json(obj, p):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def resolve(base, p):
    """Resolve caminho relativo ao arquivo do plano."""
    if p is None:
        return None
    p = Path(p)
    return p if p.is_absolute() else (Path(base) / p).resolve()


def sfx_path(path, base):
    """SFX é sempre um arquivo REAL do projeto (biblioteca/sfx/...). Nada de som sintético genérico."""
    p = resolve(base, path)
    if p and p.exists():
        return p
    raise SystemExit(f"SFX não encontrado: {path} (baixe um som real pra biblioteca/sfx/ ou tire do plano)")


# Windows (cp1252) imprimia "ATEN��O"/"c�mera" nos logs: força UTF-8 na saída de todo script da skill
for _f in (sys.stdout, sys.stderr):
    try:
        _f.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass


def log(msg):
    print(f"[ninja] {msg}", flush=True)
    sys.stdout.flush()
