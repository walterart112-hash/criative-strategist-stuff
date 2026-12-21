"""Monta o vídeo final a partir de um plano.json (o Claude escreve o plano; este script executa).

python render.py edicoes/NOME/plano.json

Formatos: "split" (tela dividida 1080x1920) | "wide" (16:9 1920x1080). Nada além disso.
Veja references/plano-schema.md para todos os campos.
"""
import argparse
import math
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from captions import build_ass  # noqa: E402
from ninja_lib import (CANVAS, FONTES, FPS, font_file, load_json, log, need, probe, resolve,  # noqa: E402
                       run, save_json, sfx_path)

# ---------- cor (grade) ----------
GRADES = {
    "nenhum": "",
    "natural_quente": "eq=contrast=1.04:saturation=1.06:gamma=0.98,colorbalance=rm=0.03:rh=0.03:bh=-0.03",
    "limpo_neutro": "eq=contrast=1.04:saturation=1.02",
    "saturado_pop": "eq=contrast=1.08:saturation=1.28:brightness=0.01",
    "noturno_frio": ("eq=contrast=1.14:brightness=-0.03:saturation=0.86,"
                     "colorbalance=bs=0.07:bm=0.03:rh=-0.02,curves=all='0/0 0.12/0.06 0.5/0.47 1/0.96'"),
    "noturno_verde": ("eq=contrast=1.16:brightness=-0.03:saturation=0.80,"
                      "colorbalance=rs=-0.04:gs=0.04:bs=0.06:rh=0.02,curves=all='0/0 0.12/0.05 0.5/0.46 1/0.95'"),
    "escuro_intenso": ("eq=contrast=1.22:brightness=-0.04:saturation=0.92,"
                       "colorbalance=bs=0.05:rh=0.03,curves=all='0/0 0.15/0.05 0.55/0.52 1/0.97'"),
    "preto_e_branco": "hue=s=0,eq=contrast=1.18:brightness=-0.02",
    "filme_quente": ("eq=contrast=1.10:saturation=0.92,colorbalance=rs=0.03:bs=-0.02:rh=0.05:bh=-0.04,"
                     "curves=all='0/0.03 0.5/0.5 1/0.95'"),
}

def ENCODE(alta):
    # ~10 Mbps no máximo: Instagram recomprime tudo; 130 MB pra 35 s era desperdício.
    # 03/12: preset pelo nível do PC (maquina.py). PC fraco com "slow" levava vários minutos por vídeo.
    from maquina import PRESET, maquina
    preset = PRESET[maquina()["nivel"]][1 if alta else 0]
    return ["-c:v", "libx264", "-preset", preset, "-crf", "19" if alta else "21",
            "-maxrate", "12M" if alta else "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p"]


# Degradê da emenda da tela dividida (altura TOTAL da faixa de mistura, centrada na metade).
# Ref máxima (28/11): ~7-8% da altura, curva suave. Antes eram 90 px fundindo a B-roll em cima de PRETO
# e a pessoa só começava na metade: aparecia uma linha dura. Agora a pessoa começa por BAIXO da B-roll.
FEATHER = 160


def frames(t):
    return int(round(t * FPS))


def montar_timeline(plano, dur, cortes):
    fmt = plano["formato"]
    itens = sorted((dict(x) for x in plano.get("timeline", [])), key=lambda x: x["ini"])
    # 28/11 ("vídeo pisca"): troca de cena a 1-3 frames de um jump cut deixava 1 frame do take seguinte
    # aparecer sozinho antes da B-roll. Borda de cena a <= 0,25 s de um corte encaixa NO corte.
    for it in itens:
        for k in ("ini", "fim"):
            perto = [c for c in (cortes or []) if abs(c - it[k]) <= 0.25]
            if perto:
                it[k] = min(perto, key=lambda c: abs(c - it[k]))
        it["ini"], it["fim"] = frames(it["ini"]) / FPS, frames(it["fim"]) / FPS
    out, t = [], 0.0
    for it in itens:
        ini, fim = max(0.0, it["ini"]), min(dur, it["fim"])
        if fim <= ini or ini < t - 0.01:
            if ini < t - 0.01:
                log(f"AVISO: item sobreposto ignorado/ajustado em {ini:.2f}s")
            ini = max(ini, t)
            if fim <= ini:
                continue
        if ini > t + 0.01:
            out.append({"ini": t, "fim": ini, "estado": "fala"})
        if it["estado"] not in ("fala", "split", "broll"):
            raise SystemExit(f"estado inválido: {it['estado']} (use fala | split | broll)")
        if fmt == "wide" and it["estado"] == "split":
            raise SystemExit("No 16:9 não existe estado 'split'. Use 'fala' ou 'broll'.")
        out.append({**it, "ini": ini, "fim": fim})
        t = fim
    if t < dur - 0.01:
        out.append({"ini": t, "fim": dur, "estado": "fala"})

    # nenhum pedaço com menos de 4 frames (flash): gruda no vizinho
    MIN = 4 / FPS
    limpo = []
    for seg in out:
        if seg["fim"] - seg["ini"] < MIN - 1e-6:
            if limpo:
                limpo[-1]["fim"] = seg["fim"]
                continue
            seg = {**seg, "_grudar": True}
        if limpo and limpo[-1].get("_grudar"):
            seg = {**seg, "ini": limpo.pop()["ini"]}
        limpo.append(seg)
    out = limpo

    # punch-in nos jump cuts: DESLIGADO por padrão (nenhuma referência usa zoom pulando).
    # Só liga se o plano pedir, e com zoom sutil (1.04) pra esconder pulo de cabeça muito feio.
    pi = plano.get("punch_in", {"auto": False})
    if pi.get("auto", False) and cortes:
        z = min(pi.get("zoom", 1.04), 1.06)
        quebrado = []
        for seg in out:
            if seg["estado"] == "broll" or "zoom" in seg:
                quebrado.append(seg)
                continue
            pontos = [c for c in cortes if seg["ini"] + 0.3 < c < seg["fim"] - 0.3]
            bordas = [seg["ini"], *pontos, seg["fim"]]
            for a, b in zip(bordas, bordas[1:]):
                quebrado.append({**seg, "ini": a, "fim": b})
        out = quebrado
        par = 0
        for seg in out:
            if seg["estado"] != "broll" and "zoom" not in seg:
                seg["zoom"] = 1.0 if par % 2 == 0 else z
                par += 1
    return out


def fala_filtro(src, bw, bh, zoom, face, painel_split):
    sw, sh = src["w"], src["h"]
    s = max(bw / sw, bh / sh) * zoom
    w2, h2 = math.ceil(sw * s / 2) * 2, math.ceil(sh * s / 2) * 2
    fx, fy = face["x"], face["y"]
    aspecto_igual = abs((sw / sh) - (bw / bh)) < 0.25
    ax = fx if aspecto_igual else 0.5
    ay = 0.40 if painel_split else (fy if aspecto_igual else 0.34)
    x = min(max(0, fx * w2 - bw * ax), w2 - bw)
    y = min(max(0, fy * h2 - bh * ay), h2 - bh)
    return f"scale={w2}:{h2}:flags=lanczos,crop={bw}:{bh}:{int(x)}:{int(y)},setsar=1"


def broll_filtro(bw, bh, seg, dur):
    mov = seg.get("mov", "zoom_in")
    f = ""
    if seg.get("_take_fim"):
        f += f"trim=duration={seg['_take_fim']:.3f},setpts=PTS-STARTPTS,"
    f += f"tpad=stop_mode=clone:stop_duration={dur + 1:.3f},"
    f += f"scale={bw}:{bh}:force_original_aspect_ratio=increase:flags=lanczos,crop={bw}:{bh}"
    if mov in ("zoom_in", "zoom_out"):
        k = seg.get("mov_forca", 0.06)
        expr = f"(1+{k}*t/{dur:.3f})" if mov == "zoom_in" else f"(1+{k}-{k}*t/{dur:.3f})"
        f += f",scale=w='trunc({bw}*{expr}/2)*2':h=-2:eval=frame,crop={bw}:{bh}"
    if "brilho" in seg or "saturacao" in seg:
        f += f",eq=brightness={seg.get('brilho', 0)}:saturation={seg.get('saturacao', 1)}"
    return f + ",setsar=1"


def render_segmento(k, seg, plano, base, work, src, video, face, W, H):
    n = frames(seg["fim"]) - frames(seg["ini"])
    if n <= 0:
        return None
    dur = n / FPS
    out = work / f"seg_{k:04d}.mp4"
    cmd = ["ffmpeg"]
    est = seg["estado"]
    if est in ("fala", "split"):
        cmd += ["-ss", f"{seg['ini']:.3f}", "-i", str(video)]
    if est in ("broll", "split"):
        br = resolve(base, seg.get("broll"))
        if not br or not br.exists():
            raise SystemExit(f"B-roll não encontrado: {seg.get('broll')} (segmento {seg['ini']:.2f}s)")
        if br.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            cmd += ["-loop", "1", "-framerate", str(FPS), "-i", str(br)]  # print/imagem
        else:
            # 03/12: sem -stream_loop. Take mais curto que a cena voltava pro 1º frame = piscada (frank_05).
            # Agora segura o último frame (tpad clone) e, se tem corte de câmera no fim do trecho, para antes dele.
            cmd += ["-ss", f"{seg.get('broll_ini', 0):.3f}", "-i", str(br)]
    zoom = seg.get("zoom", 1.0)
    if est == "fala":
        fc = f"[0:v]fps={FPS},{fala_filtro(src, W, H, zoom, face, False)}[o]"
    elif est == "broll":
        fc = f"[0:v]fps={FPS},{broll_filtro(W, H, seg, dur)}[o]"
    else:
        half = H // 2
        mask = work / "mask_split.png"
        cmd += ["-loop", "1", "-i", str(mask)]
        meia = FEATHER // 2
        # 28/11: fundo preto + overlay deixava o 1º frame da metade de baixo PRETO (a pessoa entrava 1 frame
        # atrasada) = piscada a cada troca pra split. Agora a pessoa É o fundo (pad) e tudo começa em PTS 0.
        fc = (f"[0:v]fps={FPS},setpts=PTS-STARTPTS,{fala_filtro(src, W, H - half + meia, zoom, face, True)},"
              f"pad={W}:{H}:0:{half - meia}:black[b1];"
              f"[1:v]fps={FPS},setpts=PTS-STARTPTS,{broll_filtro(W, half + meia, seg, dur)},format=rgba[t0];"
              f"[2:v]format=gray,setpts=PTS-STARTPTS[m];[t0][m]alphamerge[top];"
              f"[b1][top]overlay=0:0:format=auto:eof_action=repeat[o]")
    cmd += ["-filter_complex", fc, "-map", "[o]", "-frames:v", str(n), "-an",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), str(out)]
    run(cmd)
    return out


def fazer_mask(work, W, H):
    from PIL import Image
    half = H // 2
    meia = FEATHER // 2
    h = half + meia
    img = Image.new("L", (W, h), 255)
    px = img.load()
    for y in range(half - meia, h):
        t = (y - (half - meia)) / FEATHER
        v = int(round(255 * (1 - t * t * (3 - 2 * t))))  # smoothstep: sem degrau no começo nem no fim
        for x in range(W):
            px[x, y] = v
    img.save(work / "mask_split.png")


def headline_png(hd, work, W, H):
    """Caixa de headline (ex: vermelha) com palavras em itálico. Desenhada com Pillow."""
    from PIL import Image, ImageDraw, ImageFont
    size = int(H * hd.get("tamanho", 0.028 if W < H else 0.05))
    f_reg = ImageFont.truetype(str(font_file(hd.get("fonte", "inter_bold"))), size)
    f_reg2 = ImageFont.truetype(str(font_file(hd.get("fonte_linhas", "inter_reg"))), size)
    f_it = ImageFont.truetype(str(font_file(hd.get("fonte_italico", "inter_bolditalic"))), size)
    italicos = {w.lower() for w in hd.get("italico", [])}
    maxw = int(W * hd.get("largura", 0.86))
    linhas = hd.get("linhas") or [hd["texto"]]
    pad_x, pad_y, gap = int(size * 0.8), int(size * 0.55), int(size * 0.28)
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    rend = []
    for li, ln in enumerate(linhas):
        fbase = f_reg if li == 0 or hd.get("tudo_negrito") else f_reg2
        toks, wsum = [], 0
        for wd in ln.split(" "):
            ft = f_it if wd.lower().strip(".,!?") in italicos else fbase
            tw = tmp.textlength(wd + " ", font=ft)
            toks.append((wd, ft, tw))
            wsum += tw
        rend.append((toks, wsum - tmp.textlength(" ", font=fbase)))
    bw = min(maxw, int(max(w for _, w in rend) + 2 * pad_x))
    lh = int(size * 1.18)
    bh = lh * len(rend) + 2 * pad_y + gap * 0
    img = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=int(size * 0.45), fill=hd.get("cor_caixa", "#E5141B"))
    y = pad_y
    for toks, wsum in rend:
        x = (bw - wsum) / 2
        for wd, ft, tw in toks:
            d.text((x, y), wd, font=ft, fill=hd.get("cor_texto", "#FFFFFF"))
            x += tw
        y += lh
    p = work / f"headline_{abs(hash(hd['texto'] if 'texto' in hd else linhas[0])) % 10**6}.png"
    img.save(p)
    return p, bw, bh


def medir_lufs(path, ini=0.0, dur=None, filtro=""):
    """Loudness integrada (LUFS) de um trecho. Usado pra pôr a música SEMPRE abaixo da voz."""
    import json as _j
    import re as _re
    import subprocess
    cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-ss", f"{ini}", "-i", str(path)]
    if dur:
        cmd += ["-t", f"{dur:.3f}"]
    af = (filtro + "," if filtro else "") + "loudnorm=print_format=json"
    cmd += ["-vn", "-af", af, "-f", "null", "-"]
    err = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    m = _re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", err)
    try:
        v = float(_j.loads(m.group(0))["input_i"])
        return v if v > -70 else -70.0
    except Exception:  # noqa: BLE001
        return -23.0


VOZ = ("highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,"
       "equalizer=f=3500:width_type=o:width=1.2:g=2")  # presença: voz recorta a música sem subir volume


def inicio_som(path, ini=0.0):
    """Primeiro instante com som a partir de `ini`. Música baixada costuma ter silêncio no começo:
    a trilha tem que tocar desde o frame 1, nunca entrar 3 s depois."""
    import re as _re
    import subprocess
    err = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-ss", f"{ini}", "-t", "15", "-i", str(path),
                          "-vn", "-af", "silencedetect=n=-45dB:d=0.15", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    ini_s = _re.search(r"silence_start: (-?[\d.]+)", err)
    fim_s = _re.search(r"silence_end: ([\d.]+)", err)
    if ini_s and fim_s and float(ini_s.group(1)) <= 0.05:
        pula = float(fim_s.group(1))
        log(f"música tinha {pula:.2f}s de silêncio no início: pulando")
        return ini + pula
    return ini
# música: tira grave embolado e abre espaço na faixa da voz (1–4 kHz)
EQ_MUSICA = ("highpass=f=90,lowshelf=f=160:g=-4,equalizer=f=1200:width_type=o:width=1.5:g=-4,"
             "equalizer=f=3000:width_type=o:width=1.5:g=-5")


def audio_final(plano, base, work, video, dur, timeline, com_musica=True, nome="audio_final.wav", _corr=0.0):
    ins = ["-i", str(video)]
    fc = [f"[0:a]{VOZ},aresample=48000,aformat=channel_layouts=stereo[vz0]"]
    mix = []
    idx = 1
    mus = plano.get("musica") if com_musica else None
    if mus and mus.get("arquivo"):
        mp = resolve(base, mus["arquivo"])
        if not mp.exists():
            raise SystemExit(f"Música não encontrada: {mp}")
        # nível RELATIVO à voz (medido), nunca absoluto: o arquivo da música pode vir alto ou baixo.
        voz_i = medir_lufs(video, filtro=VOZ)
        ini_m = inicio_som(mp, mus.get("ini_musica", 0))
        mus_i = medir_lufs(mp, ini_m, dur, EQ_MUSICA)
        abaixo = max(12, mus.get("abaixo_da_voz_db", 15))  # piso de 12 dB: voz SEMPRE manda
        ganho = (voz_i - abaixo) - mus_i + mus.get("ajuste_db", 0) + _corr
        log(f"voz {voz_i:.1f} LUFS | música {mus_i:.1f} LUFS -> ganho {ganho:+.1f} dB (fica {abaixo} dB abaixo)")
        ins += ["-stream_loop", "-1", "-ss", f"{ini_m:.3f}", "-i", str(mp)]
        fo = mus.get("fade_out", 1.5)
        fc.append(f"[{idx}:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,aresample=48000,"
                  f"aformat=channel_layouts=stereo,{EQ_MUSICA},volume={ganho:.2f}dB,"
                  f"afade=t=in:d={mus.get('fade_in', 0.15)},afade=t=out:st={max(0, dur - fo):.3f}:d={fo}[m0]")
        duck = mus.get("ducking", "suave")
        if duck:
            # suave (padrão): música cede ~2–3 dB quando ele fala e respira nas pausas, sem sumir.
            # "forte" = o antigo (~6–8 dB), que fazia a música desaparecer no celular.
            sc = ("threshold=0.05:ratio=4:attack=20:release=400:makeup=1" if duck == "forte"
                  else "threshold=0.12:ratio=2:attack=40:release=300:makeup=1")
            fc.append("[vz0]asplit=2[vz][sc]")
            fc.append(f"[m0][sc]sidechaincompress={sc}[mx]")
        else:
            fc.append("[vz0]anull[vz]")
            fc.append("[m0]anull[mx]")
        fc.append("[mx]asplit=2[m][mstem]")
        mix.append("[m]")
        idx += 1
    else:
        fc.append("[vz0]anull[vz]")

    # SFX: só os que o plano listar, um a um, com motivo. Não existe SFX automático.
    # Nunca em entrada de legenda. 16:9 das referências = zero SFX.
    sfx = list(plano.get("sfx", []))
    if plano.get("sfx_auto"):
        log("AVISO: sfx_auto foi removido (gerava som genérico em todo corte). Ignorado.")
    if len(sfx) > max(3, int(dur / 10)):
        raise SystemExit(f"{len(sfx)} SFX em {dur:.0f}s é demais. Referências usam 0 a poucos. Corte a lista.")
    for s in sfx:
        if s["t"] >= dur:
            continue
        ins += ["-i", str(sfx_path(s["arquivo"], base))]
        ms = max(0, int(s["t"] * 1000))
        fc.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
                  f"adelay={ms}|{ms},volume={min(s.get('volume_db', -18), -10)}dB[s{idx}]")
        mix.append(f"[s{idx}]")
        idx += 1
    lufs = plano.get("lufs", -14)
    tem_stem = "[m]" in mix
    if tem_stem:
        fc.append("[vz]asplit=2[vzm][vstem]")
        vz = "[vzm]"
    else:
        vz = "[vz]"
    fc.append(f"{vz}{''.join(mix)}amix=inputs={1 + len(mix)}:normalize=0:duration=first,"
              f"loudnorm=I={lufs}:TP=-1.5:LRA=11,aresample=48000[ao]")
    script = work / (nome + "_filtro.txt")
    script.write_text(";\n".join(fc), encoding="utf-8")
    out = work / nome
    extra = []
    if tem_stem:
        extra = ["-map", "[vstem]", "-t", f"{dur:.3f}", str(work / "stem_voz.wav"),
                 "-map", "[mstem]", "-t", f"{dur:.3f}", str(work / "stem_musica.wav")]
    run(["ffmpeg", *ins, "-filter_complex_script", str(script), "-map", "[ao]", "-t", f"{dur:.3f}", str(out), *extra])
    if tem_stem:
        # CHECAGEM OBRIGATÓRIA: a música (já com ducking) tem que ficar bem abaixo da voz
        gv, gm = medir_lufs(work / "stem_voz.wav"), medir_lufs(work / "stem_musica.wav")
        gap = gv - gm
        save_json({"voz_lufs": gv, "musica_lufs": gm, "diferenca_db": round(gap, 1)}, work / "audio_check.json")
        log(f"CHECAGEM voz x música: voz {gv:.1f} | música {gm:.1f} | diferença {gap:.1f} dB (alvo 14-24)")
        alvo = max(12, mus.get("abaixo_da_voz_db", 15))
        if _corr == 0.0 and not (14 <= gap <= 24):
            log("Fora da faixa. Recalibrando a música 1 vez.")
            return audio_final(plano, base, work, video, dur, timeline, com_musica, nome, _corr=gap - alvo)
        if gap < 12:
            raise SystemExit("REPROVADO: música alta demais em relação à voz. Suba abaixo_da_voz_db.")
    return out


def cor_auto(video, dur):
    """Escolhe a cor pela LUZ da gravação. Nunca escurece vídeo gravado de dia."""
    import re as _re
    import subprocess
    lumas = []
    for t in (dur * 0.2, dur * 0.5, dur * 0.8):
        r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1",
                            "-vf", "signalstats,metadata=print", "-f", "null", "-"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        m = _re.search(r"YAVG=([\d.]+)", r.stderr + r.stdout)
        if m:
            lumas.append(float(m.group(1)))
    y = sum(lumas) / len(lumas) if lumas else 100
    escolha = "natural_quente" if y > 90 else "nenhum"
    log(f"cor auto: brilho médio {y:.0f} -> {escolha}")
    return escolha


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plano")
    ap.add_argument("--so-audio", action="store_true")
    ap.add_argument("--rapido", action="store_true", help="prévia em 540p pra conferir rápido")
    a = ap.parse_args()
    need("ffmpeg")

    plano_path = Path(a.plano).resolve()
    base = plano_path.parent
    plano = load_json(plano_path)
    fmt = plano.get("formato")
    if fmt not in CANVAS:
        raise SystemExit("formato precisa ser 'split' (tela dividida) ou 'wide' (16:9). O Ninja não faz outro.")
    W, H = CANVAS[fmt]
    video = resolve(base, plano["video"])
    src = probe(video)
    dur = src["dur"]
    palavras = load_json(resolve(base, plano["palavras"]))
    cortes = load_json(resolve(base, plano["cortes"]))["cortes"] if plano.get("cortes") else []
    rosto = plano.get("rosto")
    if isinstance(rosto, str):
        rosto = load_json(resolve(base, rosto))
    rosto = rosto or {"x": 0.5, "y": 0.35, "lado_vazio": "nenhum"}

    work = base / "_render"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    fontes_local = work / "fonts"
    fontes_local.mkdir()
    for k in FONTES:
        if font_file(k).exists():
            shutil.copy(font_file(k), fontes_local / font_file(k).name)

    timeline = montar_timeline(plano, dur, cortes)
    save_json(timeline, work / "timeline_final.json")
    log(f"{fmt} {W}x{H} | {dur:.1f}s | {len(timeline)} segmentos")

    audio = audio_final(plano, base, work, video, dur, timeline)
    sem_musica = None
    if plano.get("musica") and plano.get("exportar_sem_musica", True) and not a.rapido:
        sem_musica = audio_final(plano, base, work, video, dur, timeline, com_musica=False, nome="audio_sem_musica.wav")
    if a.so_audio:
        log(f"áudio: {audio}")
        return

    if fmt == "split":
        fazer_mask(work, W, H)
    # take com corte de câmera DENTRO do trecho usado = "corte no meio do nada" (28/11). Avisa antes de renderizar.
    import subprocess
    for seg in timeline:
        br = resolve(base, seg.get("broll")) if seg.get("broll") else None
        if not br or not br.exists() or br.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            continue
        b0 = seg.get("broll_ini", 0)
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{b0:.3f}", "-t", f"{seg['fim'] - seg['ini']:.3f}",
                            "-i", str(br), "-an", "-vf", "scale=180:-2,select='gt(scene,0.12)',showinfo", "-f", "null", "-"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        cortes_take = [float(c) for c in re.findall(r"pts_time:([\d.]+)", r.stderr)]
        inicio = [c for c in cortes_take if c <= 0.25]
        if inicio:  # sobra de outra cena no começo do take (download/recorte): pula sozinho
            seg["broll_ini"] = round(b0 + max(inicio) + 1 / FPS, 3)
            log(f"take {seg['broll']}: pulei {max(inicio) + 1 / FPS:.2f}s do começo (frame de outra cena)")
            cortes_take = [c - max(inicio) - 1 / FPS for c in cortes_take if c > 0.25]  # relativo ao novo início
        cena = seg["fim"] - seg["ini"]
        fim_corte = [c for c in cortes_take if c >= cena - 0.6]
        if fim_corte:  # corte de câmera perto do fim: para 1 frame antes e segura (não pisca)
            seg["_take_fim"] = round(min(fim_corte) - 1 / FPS, 3)
            log(f"take {seg['broll']}: corte de câmera em {min(fim_corte):.2f}s, segurando o frame anterior até o fim da cena")
            cortes_take = [c for c in cortes_take if c < cena - 0.6]
        try:
            sobra = probe(br)["dur"] - seg.get("broll_ini", 0)
            if sobra < cena - 0.02:
                log(f"take {seg['broll']}: {sobra:.2f}s pra uma cena de {cena:.2f}s, segurando o último frame "
                    f"{cena - sobra:.2f}s" + (" (muito: troque o take ou encurte a cena)" if cena - sobra > 0.4 else ""))
        except Exception:  # noqa: BLE001
            pass
        if cortes_take:
            log(f"AVISO: {seg['broll']} tem corte de câmera em {', '.join(f'{float(c):.2f}' for c in cortes_take)}s "
                f"do trecho usado (cena {seg['ini']:.2f}s): mude broll_ini/recorte o take, senão o vídeo pisca.")
    # 03/12: mesmo take em 2 cenas = reprovado (frank_07). Avisa aqui; o QA lista também.
    usados = {}
    for seg in timeline:
        if seg.get("broll"):
            br = resolve(base, seg["broll"])
            k0 = (str(br), round(seg.get("broll_ini", 0), 1))
            if k0 in usados and usados[k0] != seg["ini"]:
                log(f"AVISO: o mesmo take ({seg['broll']}) entra 2x ({usados[k0]:.2f}s e {seg['ini']:.2f}s). Troque um.")
            usados.setdefault(k0, seg["ini"])
    segs = []
    for k, seg in enumerate(timeline):
        p = render_segmento(k, seg, plano, base, work, src, video, rosto, W, H)
        if p:
            segs.append(p)
    lista = work / "lista.txt"
    lista.write_text("".join(f"file '{p.name}'\n" for p in segs), encoding="utf-8")
    run(["ffmpeg", "-f", "concat", "-safe", "0", "-i", lista.name, "-c", "copy", "base_video.mp4"], cwd=work)

    # legendas
    (work / "legendas.ass").write_text(build_ass(plano, palavras, W, H, rosto), encoding="utf-8")

    # passe final: cor + grão + vinheta + overlays + legenda + abertura
    vf = []
    cor = plano.get("cor", "auto")
    if cor == "auto":
        cor = cor_auto(video, dur)
    NOTURNAS = ("noturno_frio", "noturno_verde", "escuro_intenso")
    if cor in NOTURNAS and cor_auto(video, dur) != "nenhum":
        log(f"AVISO: '{cor}' escurece gravação de DIA. Trocado por natural_quente.")
        cor = "natural_quente"
    g = GRADES.get(cor)
    if g is None:
        raise SystemExit(f"cor inválida. Opções: {', '.join(GRADES)}")
    if g:
        vf.append(g)
    if plano.get("vinheta"):
        vf.append("vignette=PI/5")
    grao = plano.get("grao", 0)
    if grao:
        vf.append(f"noise=alls={int(2 + 4 * min(grao, 1))}:allf=t")  # grão leve: grão forte infla o arquivo
    ins = ["-i", "base_video.mp4"]
    chain = f"[0:v]{','.join(vf) if vf else 'null'}[c0]"
    last = "c0"
    hds = plano.get("headlines", [])
    if plano.get("headline"):
        hds = [plano["headline"], *hds]
    for i, hd in enumerate(hds, start=1):
        png, bw, bh = headline_png(hd, work, W, H)
        ins += ["-loop", "1", "-i", png.name]
        cy = int(H * hd.get("y", 0.475 if fmt == "split" else 0.2))
        chain += (f";[{i}:v]format=rgba,fade=t=in:st={hd['ini']}:d=0.15:alpha=1[h{i}];"
                  f"[{last}][h{i}]overlay=(W-w)/2:{cy - bh // 2}:enable='between(t,{hd['ini']},{hd['fim']})'"
                  f":shortest=1[c{i}]")
        last = f"c{i}"
    post = ["ass=legendas.ass:fontsdir=fonts"]
    ab = plano.get("abertura", "corte")
    if ab == "letterbox":
        # barras pretas que se abrem do centro (0,6s). drawbox com h=0 pinta tudo, por isso o enable.
        hexp = "max(2\\,ih/2*(1-t/0.6))"
        post.append(f"drawbox=x=0:y=0:w=iw:h='{hexp}':color=black:t=fill:enable='lt(t,0.6)'")
        post.append(f"drawbox=x=0:y='ih-{hexp}':w=iw:h='{hexp}':color=black:t=fill:enable='lt(t,0.6)'")
    elif ab == "fade":
        post.append("fade=t=in:st=0:d=0.8")
    lb = plano.get("letterbox_fixo", 0)
    if lb:
        bar = int(H * lb)
        post.append(f"drawbox=x=0:y=0:w=iw:h={bar}:color=black:t=fill,drawbox=x=0:y=ih-{bar}:w=iw:h={bar}:color=black:t=fill")
    if plano.get("final") == "fade":
        post.append(f"fade=t=out:st={max(0, dur - 0.5):.3f}:d=0.5")
    if a.rapido:
        post.append(f"scale={W // 2}:{H // 2}")
    chain += f";[{last}]{','.join(post)},format=yuv420p[vo]"
    (work / "final_filtro.txt").write_text(chain, encoding="utf-8")

    saida = resolve(base, plano.get("saida", "final.mp4"))
    saida.parent.mkdir(parents=True, exist_ok=True)
    alta = plano.get("qualidade") == "alta"
    run(["ffmpeg", *ins, "-i", audio.name, "-filter_complex_script", "final_filtro.txt",
         "-map", "[vo]", "-map", f"{len(hds) + 1}:a", "-t", f"{dur:.3f}",
         *ENCODE(alta), "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(saida)], cwd=work)
    log(f"PRONTO: {saida} ({saida.stat().st_size / 1e6:.0f} MB)")
    if sem_musica:
        s2 = saida.with_name(saida.stem + "_sem_musica" + saida.suffix)
        run(["ffmpeg", "-i", str(saida), "-i", str(sem_musica), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
             "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", "-movflags", "+faststart", str(s2)])
        log(f"versão sem música (se o Instagram silenciar o áudio): {s2}")


if __name__ == "__main__":
    main()
