"""Caça e baixa takes e música REAIS em YouTube, TikTok e Instagram (Reels). NUNCA banco de vídeo.
Banco (Pexels, Pixabay, Mixkit, Envato/VideoHive, Storyblocks, Shutterstock, "free stock footage", "no copyright
b-roll"...) fica genérico e foi reprovado. A busca descarta sozinha o que tem cara de banco.

BUSCAR nas 3 fontes (padrão), ordenado por visualizações:
  python buscar_midia.py buscar "husband wife in bed at night" --n 8
  python buscar_midia.py buscar "mulher assoando nariz" --fonte tiktok,insta
  python buscar_midia.py buscar "dark piano edit audio" --fonte yt          (música: YouTube costuma bastar)
  --curtos = só vídeos < 3 min no YouTube (UGC/shorts).

  YouTube: busca do yt-dlp. TikTok/Instagram: a busca deles exige login e a do yt-dlp está quebrada, então
  acha os links por buscador web (site:tiktok.com / site:instagram.com/reel) e lê views/duração/tamanho de cada um.
  O DuckDuckGo costuma bloquear o Python como robô (HTTP 202 "anomaly"; Bing/Brave/Startpage também). Aí use a
  ROTA DO NAVEGADOR (funciona sempre, testada em 30/11):
  python buscar_midia.py navegador "cena 1" "cena 2" ...   -> imprime um JS pronto. Abra https://duckduckgo.com
  no navegador interno, rode o JS (javascript_tool) e passe os links que ele devolver pro `info`:
  python buscar_midia.py info tiktok.com/@x/video/123 instagram.com/reel/abc ...   (aceita link sem https://)

BAIXAR só o trecho (vale pra URL de YouTube, TikTok e Instagram):
  python buscar_midia.py video URL --ini 12.5 --fim 16 --out edicoes/X/broll/01.mp4
  python buscar_midia.py audio URL --ini 0 --fim 60 --out edicoes/X/musica.m4a
"""
import argparse
import base64
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import log, need  # noqa: E402

# cara de banco de vídeo / footage genérico: descartado da lista (título, canal ou uploader)
BANCO = re.compile(
    r"stock|royalty[\s-]?free|copyright[\s-]?free|no[\s-]?copyright|free[\s-]?(4k|hd)?[\s-]?(footage|video|b-?roll)"
    r"|footage|b-?roll|videohive|envato|pexels|pixabay|mixkit|coverr|storyblocks|shutterstock|pond5|artgrid"
    r"|motion ?array|getty|istock|adobe stock|dreamstime|depositphotos|videvo|canva|free download|clip(s)? for edit",
    re.I)
# clipe de música / lyric / visualizer: tem milhões de views e sobe pro topo da lista, mas nunca serve de take
CLIPE = re.compile(r"official (music )?video|official audio|visuali[sz]er|lyric|\(audio\)|m/v|videoclipe", re.I)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"


def _ssl():
    """Windows com antivírus/proxy: Python usa os certificados do sistema (truststore) e o curl interno do
    yt-dlp (TikTok/Instagram) recebe um PEM exportado do repositório do Windows."""
    try:
        import truststore
        truststore.inject_into_ssl()
    except ImportError:
        pass
    if os.name != "nt" or os.environ.get("CURL_CA_BUNDLE"):
        return
    try:
        import ssl
        pem = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "editor-ninja" / "ca_windows.pem"
        if not pem.exists():
            pem.parent.mkdir(parents=True, exist_ok=True)
            partes = []
            for store in ("ROOT", "CA"):
                for cert, enc, _ in ssl.enum_certificates(store):
                    if enc == "x509_asn":
                        partes.append("-----BEGIN CERTIFICATE-----\n" + base64.encodebytes(cert).decode()
                                      + "-----END CERTIFICATE-----\n")
            try:
                import certifi
                partes.append(Path(certifi.where()).read_text())
            except ImportError:
                pass
            pem.write_text("".join(partes))
        os.environ["CURL_CA_BUNDLE"] = os.environ["SSL_CERT_FILE"] = str(pem)
    except Exception:  # noqa: BLE001
        pass


def ytdlp():
    try:
        import yt_dlp  # noqa: F401
    except ImportError:
        raise SystemExit("Falta o yt-dlp. Rode: pip install -U yt-dlp")
    try:
        import truststore  # noqa: F401
        return [sys.executable, "-c",
                "import sys, truststore; truststore.inject_into_ssl(); import yt_dlp; "
                "sys.argv[0] = 'yt-dlp'; sys.exit(yt_dlp.main())"]
    except ImportError:
        return [sys.executable, "-m", "yt_dlp"]


def _rodar(cmd, timeout=90):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        return None


def busca_yt(q, n, curtos):
    r = _rodar(ytdlp() + ["--flat-playlist", "-J", "--no-warnings", f"ytsearch{n}:{q}"])
    if not r or r.returncode != 0:
        log(f"YouTube falhou: {(r.stderr[-300:] if r else 'timeout')}")
        return []
    out = []
    for e in json.loads(r.stdout).get("entries", []):
        d = e.get("duration") or 0
        if curtos and d and d > 180:
            continue
        out.append({"fonte": "yt", "views": e.get("view_count") or 0, "dur": d, "titulo": e.get("title") or "",
                    "canal": e.get("channel") or e.get("uploader") or "",
                    "url": e.get("url") or e.get("webpage_url"), "wh": None})
    return out


BLOQUEADO = set()


def _web(q, padrao):
    """Links do buscador web (DuckDuckGo, sem login). Ele bloqueia rajadas de busca: tenta 2 endpoints com pausa.
    Bloqueado -> avisa pra buscar no navegador e usar `info URL...`."""
    if BLOQUEADO:  # já bloqueou nesta busca: não perde 12 s por fonte tentando de novo
        BLOQUEADO.add(q)
        return []
    for base in ["https://html.duckduckgo.com/html/?q=", "https://lite.duckduckgo.com/lite/?q="]:
        req = urllib.request.Request(base + urllib.parse.quote(q), headers={"User-Agent": UA, "Accept-Language": "en-US,en"})
        try:
            resp = urllib.request.urlopen(req, timeout=25)
            html = urllib.parse.unquote(resp.read().decode("utf-8", "replace"))
        except Exception as e:  # noqa: BLE001
            log(f"buscador web falhou ({e})")
            continue
        if resp.status == 202 or "anomaly" in html.lower():  # desafio anti-robô: não adianta insistir
            break
        links = re.findall(padrao, html)
        if links:
            return links
    BLOQUEADO.add(q)
    return []


def _meta(url, fonte):
    r = _rodar(ytdlp() + ["-J", "--no-warnings", "--no-playlist", url], timeout=60)
    if not r or r.returncode != 0:
        return None
    try:
        d = json.loads(r.stdout)
    except json.JSONDecodeError:
        return None
    return {"fonte": fonte, "views": d.get("view_count") or 0, "dur": d.get("duration") or 0,
            "titulo": (d.get("title") or d.get("description") or "").replace("\n", " "),
            "canal": d.get("uploader") or d.get("channel") or "", "url": url,
            "wh": (d.get("width"), d.get("height"))}


def busca_social(q, n, fonte):
    if fonte == "tiktok":
        links = _web(f"site:tiktok.com {q}", r"https?://(?:www\.)?tiktok\.com/@[\w.\-]+/video/\d+")
    else:
        links = _web(f"site:instagram.com/reel {q}", r"https?://(?:www\.)?instagram\.com/reel/[\w\-]+")
    links = list(dict.fromkeys(links))[:n]
    with ThreadPoolExecutor(6) as ex:
        return [m for m in ex.map(lambda u: _meta(u, fonte), links) if m]


def buscar(q, n, curtos, fontes):
    _ssl()
    rows = []
    with ThreadPoolExecutor(1) as ex:
        yt = ex.submit(busca_yt, q, n, curtos) if "yt" in fontes else None
        for f in ("tiktok", "insta"):  # um de cada vez: o buscador web bloqueia rajada
            if f in fontes:
                rows += busca_social(q, n, f)
        if yt:
            rows += yt.result()
    listar(rows)
    if BLOQUEADO:
        print(f'-- buscador web bloqueou TikTok/Instagram (anti-robô). Rota do navegador: '
              f'buscar_midia.py navegador "{q}" "outra cena" ...  (imprime o JS e o passo a passo)')


JS = r"""const qs=%s;const out={};
for(const q of qs){for(const s of ['site:tiktok.com ','site:instagram.com/reel ']){
const t=await (await fetch('https://html.duckduckgo.com/html/?q='+encodeURIComponent(s+q))).text();
const m=t.match(/(tiktok\.com%%2F%%40[^%%"&]+%%2Fvideo%%2F\d+|instagram\.com%%2Freel%%2F[\w\-]+)/g)||[];
out[s+q]=[...new Set(m.map(decodeURIComponent))].filter(u=>!/reel\/[\w\-]{1,9}$/.test(u)).slice(0,8)}}
out"""


def navegador(consultas):
    print("1. Abra https://duckduckgo.com no navegador interno (precisa estar NA origem duckduckgo.com).")
    print("2. Rode este JS (javascript_tool). Devolve até 8 links de TikTok e 8 de Reels por cena:")
    print()
    print(JS % json.dumps(consultas))
    print()
    print("3. Meça e filtre banco: python buscar_midia.py info <links...>   (pode colar sem https://)")


def listar(rows):
    banco = [r for r in rows if BANCO.search(f"{r['titulo']} {r['canal']}")
             or (r["fonte"] == "yt" and CLIPE.search(r["titulo"]))]
    rows = [r for r in rows if r not in banco]
    rows.sort(key=lambda r: r["views"], reverse=True)
    for r in rows:
        d = int(r["dur"] or 0)
        fmt = ""
        if r["wh"] and all(r["wh"]):
            w, h = r["wh"]
            fmt = " vertical" if h > w else " horizontal"
        print(f"{r['fonte']:>6} | {r['views']:>12,} views | {d // 60}:{d % 60:02d}{fmt} | {r['titulo'][:60]} | {r['url']}")
    if banco:
        print(f"-- {len(banco)} descartado(s) por cara de banco/footage/clipe de música: "
              + "; ".join(b["titulo"][:40] for b in banco[:6]))
    if not rows:
        print("Nada real. Reformule (em inglês costuma achar mais; descreva a CENA: 'pov', 'vlog', 'my husband'...).")


def baixar(url, ini, fim, out, so_audio):
    need("ffmpeg")
    _ssl()
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ytdlp() + ["--no-playlist", "--no-warnings", "--force-overwrites"]
    if ini is not None and fim is not None:
        cmd += ["--download-sections", f"*{ini}-{fim}", "--force-keyframes-at-cuts"]
    if so_audio:
        cmd += ["-f", "bestaudio/best", "-x", "--audio-format", "m4a", "-o", str(out.with_suffix("")) + ".%(ext)s"]
    else:
        cmd += ["-f", "bv*[height<=1920]+ba/b[height<=1920]/bv*+ba/b", "--merge-output-format", "mp4",
                "-o", str(out.with_suffix("")) + ".%(ext)s"]
    cmd.append(url)
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise SystemExit(f"Download falhou:\n{r.stderr[-800:]}")
    achado = sorted(out.parent.glob(out.stem + ".*"), key=lambda p: p.stat().st_mtime)
    log(f"baixado: {achado[-1] if achado else out}")


def main():
    # Windows (cp1252) quebrava com título com emoji/acento: força UTF-8 na saída
    for f in (sys.stdout, sys.stderr):
        try:
            f.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("buscar")
    b.add_argument("consulta")
    b.add_argument("--n", type=int, default=8, help="resultados por fonte")
    b.add_argument("--curtos", action="store_true", help="YouTube: só vídeos < 3 min")
    b.add_argument("--fonte", default="yt,tiktok,insta", help="yt, tiktok, insta (separados por vírgula)")
    i = sub.add_parser("info", help="mede e filtra links achados no navegador (TikTok/Instagram/YouTube)")
    i.add_argument("urls", nargs="+")
    nv = sub.add_parser("navegador", help="imprime o JS pra achar links de TikTok/Reels pelo navegador interno")
    nv.add_argument("consultas", nargs="+")
    for nome in ("audio", "video"):
        d = sub.add_parser(nome)
        d.add_argument("url")
        d.add_argument("--ini", type=float)
        d.add_argument("--fim", type=float)
        d.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.cmd == "navegador":
        navegador(a.consultas)
    elif a.cmd == "info":
        _ssl()
        a.urls = [u if u.startswith("http") else "https://www." + u.removeprefix("www.") for u in a.urls]
        fonte = lambda u: "tiktok" if "tiktok" in u else ("insta" if "instagram" in u else "yt")  # noqa: E731
        with ThreadPoolExecutor(6) as ex:
            listar([m for m in ex.map(lambda u: _meta(u, fonte(u)), a.urls) if m])
    elif a.cmd == "buscar":
        buscar(a.consulta, a.n, a.curtos, {f.strip() for f in a.fonte.split(",")})
    else:
        baixar(a.url, a.ini, a.fim, a.out, a.cmd == "audio")


if __name__ == "__main__":
    main()
