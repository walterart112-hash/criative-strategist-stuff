"""Gera legendas .ass (libass) a partir das palavras com tempo + bloco "legenda" do plano.

Estilos: minimal | amarela | serif_karaoke | serif_palavra | sans_vazio | bold_branca | palavra_ativa | nenhuma
(qual estilo bate com qual referência: references/referencias.md)
Tudo pode ser sobrescrito no plano (fonte, tamanho, cor, posicao, max_palavras, maiuscula...).
legenda.enfase = palavras-chave em outra fonte dentro da frase (fonte_enfase, escala_enfase).
"""
import re

from ninja_lib import font_ass, hex_to_ass

PONT = re.compile(r"[.,!?;:…]$")

# tamanho = fração da ALTURA do quadro (split, wide)
ESTILOS = {
    # TELA DIVIDIDA (S1/S2), medido nas refs máximas (28/11): sans LIGHT, creme quente (não branco puro),
    # FRASE inteira de 3-5 palavras entrando de uma vez (corte seco, sem palavra a palavra), sombra escura
    # difusa, cravada na emenda (50%). Usar o estilo do 16:9 aqui deixou a legenda "fraca" (teste real, 28/11).
    "emenda":        {"fonte": "inter_light", "tam": (0.042, 0.042), "cor": "#FBE7CF", "maxp": 5, "maxc": 24,
                      "sombra": 0, "contorno": 0, "anim": "corte", "halo": 0.85,
                      "destaque_fonte": "inter_semibold", "y_padrao": (0.50, 0.50)},
    "minimal":       {"fonte": "inter_reg", "tam": (0.030, 0.045), "cor": "#FFFFFF", "maxp": 3, "maxc": 22,
                      "sombra": 2, "contorno": 0, "anim": "fade", "destaque_fonte": "intertight_bolditalic"},
    "amarela":       {"fonte": "inter_bold", "tam": (0.046, 0.070), "cor": "#F5C518", "maxp": 1, "maxc": 99,
                      "sombra": 3, "contorno": 0, "anim": "pop", "destaque_fonte": "archivo_black"},
    "serif_karaoke": {"fonte": "fraunces_bold", "tam": (0.055, 0.095), "cor": "#FFFFFF", "cor2": "#7E93A3",
                      "maxp": 1, "maxc": 99, "sombra": 2, "contorno": 0, "anim": "karaoke",
                      "destaque_fonte": "fraunces_black", "y_padrao": (0.50, 0.68)},
    "serif_palavra": {"fonte": "fraunces_black", "tam": (0.060, 0.090), "cor": "#FFFFFF", "maxp": 1, "maxc": 99,
                      "sombra": 3, "contorno": 0, "anim": "fade", "destaque_fonte": "fraunces_black",
                      "y_padrao": (0.50, 0.62)},  # W2
    # W1/W3. Padrão validado com criador real (26/11): GRANDE pro celular (16:9 ocupa só a largura da tela),
    # palavra só aparece quando é falada, halo pra ler em take claro, posição muda a cada frase fora do rosto.
    "sans_vazio":    {"fonte": "inter_semibold", "tam": (0.034, 0.095), "cor": "#FFFFFF", "maxp": 3, "maxc": 14,
                      "sombra": 4, "contorno": 0, "anim": "palavra", "espac": -0.03,
                      "halo": 1.2, "posicoes": "variar", "enfase_escala": 1.25,
                      "destaque_fonte": "intertight_bold"},
    "bold_branca":   {"fonte": "inter_bold", "tam": (0.040, 0.060), "cor": "#FFFFFF", "maxp": 2, "maxc": 16,
                      "sombra": 3, "contorno": 0, "anim": "pop", "destaque_fonte": "anton"},
    "palavra_ativa": {"fonte": "montserrat_xbold", "tam": (0.042, 0.062), "cor": "#FFFFFF", "cor_ativa": "#F5C518",
                      "maxp": 3, "maxc": 20, "sombra": 3, "contorno": 0, "anim": "pop", "maiuscula": True,
                      "destaque_fonte": "anton"},
}


def _ts(t):
    t = max(0.0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def _clean(txt, maiusc):
    txt = txt.replace("{", "(").replace("}", ")").replace("\\", "")
    return txt.upper() if maiusc else txt


def agrupar(palavras, maxp, maxc, forcar_sozinho=(), equilibrar=False):
    grupos, cur = [], []
    for k, w in enumerate(palavras):
        quebra = False
        if cur:
            chars = sum(len(x["w"]) + 1 for x in cur) + len(w["w"])
            if (len(cur) >= maxp or chars > maxc or PONT.search(cur[-1]["w"])
                    or w["s"] - cur[-1]["e"] > 0.35 or cur[-1].get("fim_frase") or w["i"] in forcar_sozinho or cur[-1]["i"] in forcar_sozinho):
                quebra = True
        if quebra:
            grupos.append(cur)
            cur = []
        cur.append(w)
    if cur:
        grupos.append(cur)
    if equilibrar:
        # frase inteira (estilo emenda): nada de palavra órfã ("As a men's performance" / "coach,").
        # Se sobrou 1 palavra por limite de tamanho, puxa a última do grupo anterior pra fazer par.
        for k in range(1, len(grupos)):
            g, ant = grupos[k], grupos[k - 1]
            if (len(g) == 1 and len(ant) >= 3 and not PONT.search(ant[-1]["w"]) and not ant[-1].get("fim_frase")
                    and g[0]["i"] not in forcar_sozinho and ant[-1]["i"] not in forcar_sozinho
                    and g[0]["s"] - ant[-1]["e"] <= 0.35):
                g.insert(0, ant.pop())
    return grupos


def _anim(tipo, x, y):
    if tipo == "pop":
        return "\\fscx82\\fscy82\\t(0,90,\\fscx104\\fscy104)\\t(90,150,\\fscx100\\fscy100)"
    if tipo == "subir":
        return f"\\move({x},{y + 14},{x},{y},0,120)\\fad(80,0)"
    if tipo in ("fade", "karaoke"):
        return "\\fad(60,0)"
    return ""


def build_ass(plano, palavras, W, H, rosto=None):
    leg = dict(plano.get("legenda") or {})
    estilo = leg.get("estilo", "emenda" if W < H else "minimal")
    if W < H and estilo == "minimal":
        estilo = "emenda"  # o "minimal" das refs de tela dividida É o estilo emenda
    eventos = []
    fi = 0 if W < H else 1

    def header(styles):
        return ("[Script Info]\nScriptType: v4.00+\nWrapStyle: 0\nScaledBorderAndShadow: yes\n"
                f"PlayResX: {W}\nPlayResY: {H}\nYCbCr Matrix: TV.709\n\n[V4+ Styles]\n"
                "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
                "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
                "Alignment, MarginL, MarginR, MarginV, Encoding\n" + "\n".join(styles) +
                "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")

    def style_line(name, fonte, size, cor, cor2="#FFFFFF", sombra=2, contorno=0, espac=0.0):
        return (f"Style: {name},{font_ass(fonte)},{int(size)},{hex_to_ass(cor)},{hex_to_ass(cor2)},"
                f"{hex_to_ass('#000000')},{hex_to_ass('#000000', 150)},0,0,0,0,100,100,{espac * size:.1f},0,1,"
                f"{contorno},{sombra},5,40,40,40,1")

    styles, extra_styles = [], {}

    def ensure_style(fonte, size, cor, sombra=2):
        key = f"X{len(extra_styles)}"
        styles.append(style_line(key, fonte, size, cor, sombra=sombra))
        extra_styles[key] = 1
        return key

    # halo: sombra escura difusa em volta do texto (legível em take claro, sem caixa preta)
    halo = ""
    a3 = 0  # alpha do contorno visível (usado pra revelar palavra sem endurecer o halo)
    halo_cfg = leg.get("halo", ESTILOS.get(estilo, {}).get("halo"))
    if halo_cfg:
        forca = float(halo_cfg) if not isinstance(halo_cfg, bool) else 1.0
        a3 = int(255 - 150 * min(forca, 1.5))
        halo = (f"\\bord{max(2, int(H * 0.004 * forca))}\\3c&H000000&"
                f"\\3a&H{a3:02X}&\\blur{int(H * 0.007)}")
    vis = f"\\1a&H00&\\3a&H{a3:02X}&\\4a&H96&"   # palavra visível (sombra do estilo = alpha 150)
    invis = "\\1a&HFF&\\3a&HFF&\\4a&HFF&"

    if estilo != "nenhuma":
        base = dict(ESTILOS.get(estilo, ESTILOS["minimal"]))
        fonte = leg.get("fonte", base["fonte"])
        size = H * leg.get("tamanho", base["tam"][fi])
        cor = leg.get("cor", base["cor"])
        cor2 = leg.get("cor_secundaria", base.get("cor2", "#FFFFFF"))
        maxp = leg.get("max_palavras", base["maxp"])
        maxc = leg.get("max_caracteres", base["maxc"])
        maiusc = leg.get("maiuscula", base.get("maiuscula", False))
        anim = leg.get("animacao", base["anim"])
        sombra = leg.get("sombra", base["sombra"])
        base["sombra"] = sombra
        styles.append(style_line("Leg", fonte, size, cor, cor2, sombra, leg.get("contorno", base["contorno"]),
                                 leg.get("espacamento", base.get("espac", 0.0))))
        # posição
        pos = leg.get("posicao")
        if pos:
            x, y = int(pos["x"] * W), int(pos["y"] * H)
        elif W < H:  # split: emenda das duas metades
            x, y = W // 2, int(H * base.get("y_padrao", (0.5, 0.5))[0])
        elif estilo in ("sans_vazio", "minimal") and rosto and rosto.get("lado_vazio") in ("esquerda", "direita"):
            x = int(W * (0.30 if rosto["lado_vazio"] == "esquerda" else 0.70))
            y = int(H * 0.50)
        elif rosto and "y" in rosto and estilo not in ("serif_karaoke", "serif_palavra"):
            # pessoa centralizada no 16:9: legenda abaixo do queixo, nunca em cima do rosto
            fy, fh = float(rosto["y"]), float(rosto.get("h", 0.2))
            x, y = W // 2, int(H * min(0.86, max(0.66, fy + fh * 1.1)))
        else:
            x, y = W // 2, int(H * base.get("y_padrao", (0.5, 0.80))[1])

        # ênfase inline: palavra-chave em outra fonte DENTRO da frase (ex.: sans + serif itálica)
        enf_fonte = leg.get("fonte_enfase", "instrument_italic")
        enf_escala = leg.get("escala_enfase", base.get("enfase_escala", 1.3))
        enfase = {}
        for e in leg.get("enfase", []):
            e = {"palavra": e} if isinstance(e, int) else dict(e)
            enfase[e["palavra"]] = e

        def fmt(w):
            t = _clean(w["w"], maiusc)
            e = enfase.get(w["i"])
            if not e:
                return t
            fn = font_ass(e.get("fonte", enf_fonte))
            sc = int(100 * e.get("escala", enf_escala))
            c = f"\\c{hex_to_ass(e['cor'])}" if e.get("cor") else ""
            # volta pra fonte base sem \r (\r apagaria halo e transparência da palavra)
            volta = f"\\fn{font_ass(fonte)}\\fscx100\\fscy100\\c{hex_to_ass(cor)}"
            return f"{{\\fn{fn}\\fscx{sc}\\fscy{sc}{c}}}{t}{{{volta}}}"

        destaques = {d["palavra"]: d for d in plano.get("destaques", []) if "palavra" in d}
        grupos = agrupar(palavras, maxp, maxc, set(destaques), equilibrar=base.get("anim") == "corte")
        oculto = [(t["ini"], t["fim"]) for t in plano.get("sem_legenda", [])]

        # posições variadas: a legenda muda de lugar a cada FRASE (não a cada grupo), sempre fora do rosto.
        # "variar" = ciclo padrão; ou lista de nomes: abaixo | esquerda | direita | topo | baixo_esq | baixo_dir
        x0, y0 = x, y
        ciclo = []
        pv = leg.get("posicoes", base.get("posicoes") if not pos else None)
        if pv and W > H:
            fx = float((rosto or {}).get("x", 0.5))
            fy = float((rosto or {}).get("y", 0.4))
            fh = float((rosto or {}).get("h", 0.28))
            hw = fh * H / W * 0.55                       # meia largura do rosto (fração da largura)
            topo_rosto = max(0.0, fy - fh * 0.6)
            lugares = {
                "abaixo": (x0 / W, y0 / H),
                "esquerda": (max(0.16, (fx - hw) / 2), fy),
                "direita": (min(0.84, (fx + hw + 1) / 2), fy),
                "topo": (0.5, max(0.08, topo_rosto * 0.5)),
                "baixo_esq": (max(0.18, (fx - hw) / 2), 0.80),
                "baixo_dir": (min(0.82, (fx + hw + 1) / 2), 0.80),
            }
            nomes = (["abaixo", "esquerda", "direita", "abaixo", "baixo_dir", "esquerda", "topo", "direita",
                      "baixo_esq"] if pv == "variar" else list(pv))
            ciclo = [(int(lugares[n][0] * W), int(lugares[n][1] * H)) for n in nomes if n in lugares]
        frase = 0

        # split: no estado `fala` (pessoa em tela cheia) o meio da tela pode cair na boca, se o rosto do
        # bruto é baixo (teste real 28/11: rosto em 41%, queixo em 55%). Aí a legenda desce pra baixo do queixo
        # só nesses trechos; no `split` fica na emenda. `legenda.y_fala` sobrescreve.
        divide = [(t["ini"], t["fim"]) for t in plano.get("timeline", []) if t.get("estado") in ("split", "broll")]
        y_fala = None
        if W < H and not pos:
            if leg.get("y_fala"):
                y_fala = int(H * leg["y_fala"])
            elif rosto and "y" in rosto:
                queixo = float(rosto["y"]) + float(rosto.get("h", 0.2)) * 0.5
                if queixo > y0 / H - 0.04:
                    y_fala = int(H * min(0.74, queixo + 0.08))

        def y_do_estado(t, y):
            if y_fala is None or any(a <= t + 0.02 < b for a, b in divide):
                return y
            return y_fala

        trava = 0.0  # fim do último destaque: nada entra antes disso
        for gi, g in enumerate(grupos):
            x, y = ciclo[frase % len(ciclo)] if ciclo else (x0, y0)
            y = y_do_estado(max(g[0]["s"], trava), y)
            if ciclo and (g[-1].get("fim_frase") or re.search(r"[.?!]$", g[-1]["w"])):
                frase += 1
            ini = max(g[0]["s"], trava)
            prox = grupos[gi + 1][0]["s"] if gi + 1 < len(grupos) else g[-1]["e"] + 0.5
            fim = min(prox, g[-1]["e"] + 0.6)
            if fim <= ini + 0.08:
                continue
            if any(a <= ini < b for a, b in oculto):
                continue
            d = destaques.get(g[0]["i"]) if len(g) == 1 else None
            if d:
                x, y = x0, y_do_estado(ini, y0)  # destaque fica no lugar de honra (abaixo do queixo)
                fim = max(fim, ini + d.get("min_dur", 0.7))
                trava = fim
                # escala padrão relativa: legenda base grande -> destaque cresce menos (não estoura o quadro)
                esc_pad = 1.5 if estilo in ("serif_karaoke", "amarela") else min(2.3, max(1.5, 2.3 * 0.05 * H / size))
                dsize = size * d.get("escala", esc_pad)
                st = ensure_style(d.get("fonte", base["destaque_fonte"]), dsize, d.get("cor", cor), base["sombra"])
                txt = _clean(d.get("texto", g[0]["w"]), maiusc)
                ef = (f"\\fad({int(leg.get('fade_in_ms', 120)) + 40},{int(leg.get('fade_out_ms', 160)) + 40})"
                      if anim == "palavra" else
                      "\\fscx80\\fscy80\\t(0,110,\\fscx103\\fscy103)\\t(110,180,\\fscx100\\fscy100)")
                eventos.append(f"Dialogue: 2,{_ts(ini)},{_ts(fim)},{st},,0,0,0,,{{\\an5{halo}\\pos({x},{y}){ef}}}{txt}")
                if d.get("pequeno"):
                    st2 = ensure_style(fonte, size * 0.9, cor, base["sombra"])
                    eventos.append(f"Dialogue: 2,{_ts(ini)},{_ts(fim)},{st2},,0,0,0,,"
                                   f"{{\\an5{halo}\\pos({x},{int(y - dsize * 0.62)})\\fad(60,0)}}{_clean(d['pequeno'], maiusc)}")
                continue
            if anim == "palavra":
                # só aparece o que já foi falado: cada palavra entra (fade curto) no instante em que é dita,
                # no lugar final dela (as próximas ficam invisíveis, a frase não pula). Frase sai com fade.
                fi_ms, fo_ms = int(leg.get("fade_in_ms", 120)), int(leg.get("fade_out_ms", 160))
                for wi, w in enumerate(g):
                    a = ini if wi == 0 else w["s"]
                    b = g[wi + 1]["s"] if wi + 1 < len(g) else fim
                    if b <= a:
                        continue
                    partes = []
                    for k, x2 in enumerate(g):
                        if k < wi:
                            partes.append(f"{{{vis}}}{fmt(x2)}")
                        elif k == wi:
                            ent = f"{invis}\\t(0,{fi_ms},{vis})"
                            partes.append(f"{{{ent}}}{fmt(x2)}")
                        else:
                            partes.append(f"{{{invis}}}{fmt(x2)}")
                    # fade de saída só nos últimos ms, e só se a última palavra tiver tempo de firmar antes
                    fo = min(fo_ms, int((b - a) * 1000) - fi_ms - 80)
                    sai = f"\\fad(0,{fo})" if wi == len(g) - 1 and fo >= 60 else ""
                    eventos.append(f"Dialogue: 1,{_ts(a)},{_ts(b)},Leg,,0,0,0,,"
                                   f"{{\\an5{halo}\\pos({x},{y}){sai}}}{' '.join(partes)}")
                continue
            if anim == "karaoke":
                parts = []
                for w in g:
                    cs = max(5, int(round((w["e"] - w["s"]) * 100)))
                    parts.append(f"{{\\kf{cs}}}{fmt(w)}")
                txt = " ".join(parts)
            elif estilo == "palavra_ativa":
                # um evento por palavra: a falada fica colorida
                ativa = hex_to_ass(leg.get("cor_ativa", base["cor_ativa"]))
                for wi, w in enumerate(g):
                    a = w["s"] if wi else ini
                    b = g[wi + 1]["s"] if wi + 1 < len(g) else fim
                    txt = " ".join((f"{{\\c{ativa}}}{_clean(x2['w'], maiusc)}{{\\r}}" if x2 is w
                                    else fmt(x2)) for x2 in g)
                    pre = _anim(anim, x, y) if wi == 0 else ""
                    eventos.append(f"Dialogue: 1,{_ts(a)},{_ts(b)},Leg,,0,0,0,,{{\\an5{halo}\\pos({x},{y}){pre}}}{txt}")
                continue
            else:
                txt = " ".join(fmt(w) for w in g)
            eventos.append(f"Dialogue: 1,{_ts(ini)},{_ts(fim)},Leg,,0,0,0,,{{\\an5{halo}\\pos({x},{y}){_anim(anim, x, y)}}}{txt}")

    # textos livres (CTA, títulos, números)
    for t in plano.get("textos", []):
        st = ensure_style(t.get("fonte", "inter_bold"), H * t.get("tamanho", 0.06), t.get("cor", "#FFFFFF"),
                          t.get("sombra", 3))
        tx, ty = int(t.get("x", 0.5) * W), int(t.get("y", 0.5) * H)
        eventos.append(f"Dialogue: 3,{_ts(t['ini'])},{_ts(t['fim'])},{st},,0,0,0,,"
                       f"{{\\an5{halo}\\pos({tx},{ty}){_anim(t.get('animacao', 'pop'), tx, ty)}}}{_clean(t['texto'], t.get('maiuscula', False))}")

    if not styles:
        styles.append(style_line("Leg", "inter_reg", 40, "#FFFFFF"))
    return header(styles) + "\n".join(eventos) + "\n"
