"""Pasta do projeto + memória do Ninja.

O Ninja é o editor fixo do criador: cada vídeo editado e cada ajuste pedido viram memória, e essa memória
mora NA PASTA DO PROJETO (CLAUDE.md, perfil/, memoria/). Por isso a skill sempre trabalha numa pasta só dela.

python projeto.py checar                       -> a pasta atual serve de projeto? (OK / NOVA / ERRADA)
python projeto.py criar                        -> monta pastas, memória, CLAUDE.md e guia (não apaga nada)
python projeto.py registrar edicoes/E          -> grava a edição entregue em memoria/edicoes.md (lê direcao/plano/tempo)
python projeto.py ajuste "pedido" [--fixo]     -> grava o ajuste pedido em memoria/ajustes.md (--fixo = gosto fixo)
python projeto.py memoria                      -> resumo do que o Ninja já sabe (ler antes de toda edição)
"""
import argparse
import json
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import SKILL_DIR, log  # noqa: E402

PASTAS = ["brutos", "prontos", "edicoes", "biblioteca/musicas/padrao", "biblioteca/broll", "biblioteca/sfx",
          "perfil", "memoria"]
MARCA = ["perfil/perfil_criador.json", "memoria/edicoes.md"]
CONSOLIDAR_A_CADA = 5  # a cada 5 edições, o Ninja relê a memória e escreve os padrões no CLAUDE.md


def _proibida(p):
    home = Path.home().resolve()
    ruins = {home, home / "Downloads", home / "Desktop", home / "Documents", home / "Documentos",
             home / "Área de Trabalho", home / "OneDrive", home / "Pictures", home / "Videos", home / "Vídeos",
             home / "Imagens", home / ".claude"}
    return p == Path(p.anchor) or p in ruins or SKILL_DIR.resolve() in (p, *p.parents) or \
        any(s in str(p).lower() for s in ("\\windows", "program files", "appdata", "/system", "/library"))


def checar(p=None):
    p = (p or Path.cwd()).resolve()
    if all((p / m).exists() for m in MARCA[:1]):
        return "OK", f"projeto do Ninja: {p}"
    if _proibida(p):
        return "ERRADA", f"{p} é uma pasta geral do computador (ou a pasta da skill)"
    itens = [x for x in p.iterdir() if not x.name.startswith(".") and x.name not in ("CLAUDE.md", "GUIA_DO_CRIADOR.md")]
    nossos = set(n.split("/")[0] for n in PASTAS)
    estranhos = [x for x in itens if x.name not in nossos and x.suffix.lower() not in (".mp4", ".mov", ".m4v", ".zip")]
    if len(estranhos) > 5:
        return "ERRADA", f"{p} já tem {len(estranhos)} arquivos/pastas de outras coisas"
    return "NOVA", f"pasta livre pra virar o projeto: {p}"


def criar():
    p = Path.cwd()
    st, msg = checar(p)
    if st == "ERRADA":
        raise SystemExit(f"NÃO criei nada: {msg}. Crie uma pasta só pro Ninja e abra o Claude Code nela.")
    for d in PASTAS:
        (p / d).mkdir(parents=True, exist_ok=True)
    # brutos soltos na raiz vão pra brutos/
    for v in p.iterdir():
        if v.is_file() and v.suffix.lower() in (".mp4", ".mov", ".m4v"):
            shutil.move(str(v), str(p / "brutos" / v.name))
            log(f"movi {v.name} pra brutos/")
    mem = p / "memoria"
    if not (mem / "edicoes.md").exists():
        (mem / "edicoes.md").write_text(
            "# Memória de edições\n\nUma entrada por vídeo entregue (o Ninja escreve sozinho com `projeto.py registrar`).\n"
            "Formato, receita, clima → música, takes usados, tempo, e o que o criador achou.\n", encoding="utf-8")
    if not (mem / "ajustes.md").exists():
        (mem / "ajustes.md").write_text(
            "# Ajustes pedidos\n\nTudo que o criador pediu pra mudar, com as palavras dele. `[FIXO]` = gosto fixo "
            "(vale pra todo vídeo daqui pra frente).\n", encoding="utf-8")
    if not (mem / "padroes.md").exists():
        (mem / "padroes.md").write_text(
            "# Padrões do criador\n\nO Ninja reescreve este arquivo a cada "
            f"{CONSOLIDAR_A_CADA} edições, conectando a memória: o que ele sempre aprova, o que sempre pede pra mudar, "
            "como ele pede, que tipo de vídeo manda, que música/take/legenda funciona pra ele.\n\n- (ainda sem edições)\n",
            encoding="utf-8")
    tpl = SKILL_DIR / "templates"
    if not (p / "GUIA_DO_CRIADOR.md").exists():
        shutil.copy(tpl / "GUIA_DO_CRIADOR.md", p / "GUIA_DO_CRIADOR.md")
    if not (p / "CLAUDE.md").exists():
        shutil.copy(tpl / "CLAUDE_projeto.md", p / "CLAUDE.md")
        log("CLAUDE.md criado (preencha {{PERFIL}} e {{ESCOLHAS}} depois das perguntas)")
    else:
        log("CLAUDE.md já existia: não sobrescrevi (complete as seções do Ninja à mão)")
    log(f"Projeto pronto em {p}")


def _n_edicoes(p):
    t = (p / "memoria" / "edicoes.md").read_text(encoding="utf-8") if (p / "memoria" / "edicoes.md").exists() else ""
    return t.count("\n## ")


def registrar(pasta):
    p, e = Path.cwd(), Path(pasta)
    if not (e / "plano.json").exists():
        raise SystemExit(f"{e} não tem plano.json: registre a pasta da edição entregue (edicoes/AAAA-MM-DD_nome)")
    (p / "memoria").mkdir(exist_ok=True)
    arq = p / "memoria" / "edicoes.md"
    if not arq.exists():
        arq.write_text("# Memória de edições\n", encoding="utf-8")
    plano = {}
    try:
        plano = json.loads((e / "plano.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        pass
    tempo = ""
    try:
        t = json.loads((e / "tempo.json").read_text(encoding="utf-8"))
        if "fim" in t:
            tempo = f"{t['fim'] // 60}:{t['fim'] % 60:02d} (PC {t['nivel']}, teto {t['teto_s'] // 60} min)"
    except Exception:  # noqa: BLE001
        pass
    direcao = ""
    if (e / "direcao.md").exists():
        linhas = [ln.strip() for ln in (e / "direcao.md").read_text(encoding="utf-8").splitlines()
                  if ln.strip() and not ln.startswith("#")]
        direcao = " / ".join(linhas[:4])[:500]
    takes = sorted({Path(s["broll"]).name for s in plano.get("timeline", []) if s.get("broll")})
    mus = plano.get("musica", {}).get("arquivo") if isinstance(plano.get("musica"), dict) else None
    ent = [f"\n## {time.strftime('%Y-%m-%d %H:%M')} · {e.name}",
           f"- formato: {plano.get('formato', '?')} · receita: {plano.get('receita', '?')} · saída: {plano.get('saida', '?')}",
           f"- direção: {direcao or '(sem direcao.md)'}",
           f"- música: {mus or 'sem música'} · takes: {', '.join(takes) or 'nenhum'}",
           f"- tempo: {tempo or '?'}",
           "- reação do criador: (preencher quando ele responder: aprovou / pediu ajuste / o que elogiou)"]
    with open(arq, "a", encoding="utf-8") as f:
        f.write("\n".join(ent) + "\n")
    n = _n_edicoes(p)
    log(f"edição registrada na memória ({n} no total)")
    if n and n % CONSOLIDAR_A_CADA == 0:
        log(f"CONSOLIDAR: {n} edições. Releia memoria/edicoes.md + ajustes.md e reescreva memoria/padroes.md "
            "e a seção 'Padrões do criador' do CLAUDE.md (o que ele sempre aprova, sempre pede, como pede).")


def ajuste(texto, fixo):
    p = Path.cwd()
    (p / "memoria").mkdir(exist_ok=True)
    arq = p / "memoria" / "ajustes.md"
    if not arq.exists():
        arq.write_text("# Ajustes pedidos\n", encoding="utf-8")
    with open(arq, "a", encoding="utf-8") as f:
        f.write(f"- {time.strftime('%Y-%m-%d')} {'[FIXO] ' if fixo else ''}{texto}\n")
    log("ajuste registrado" + (" como GOSTO FIXO: escreva também em perfil_criador.json -> aprendizados e na seção "
                               "Aprendizados do CLAUDE.md" if fixo else ""))


def memoria():
    p = Path.cwd()
    out = []
    pad = p / "memoria" / "padroes.md"
    if pad.exists():
        out.append(pad.read_text(encoding="utf-8").strip())
    aj = p / "memoria" / "ajustes.md"
    if aj.exists():
        linhas = [ln for ln in aj.read_text(encoding="utf-8").splitlines() if ln.startswith("- ")]
        fixos = [ln for ln in linhas if "[FIXO]" in ln]
        out.append("## Gostos fixos\n" + ("\n".join(fixos) or "- nenhum ainda"))
        out.append("## Últimos ajustes\n" + ("\n".join(linhas[-8:]) or "- nenhum ainda"))
    ed = p / "memoria" / "edicoes.md"
    if ed.exists():
        blocos = ed.read_text(encoding="utf-8").split("\n## ")[1:]
        out.append(f"## Últimas edições ({len(blocos)} no total)\n" + "\n".join("## " + b.strip() for b in blocos[-3:]))
    print("\n\n".join(out) if out else "Sem memória ainda (projeto novo).")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("acao", choices=["checar", "criar", "registrar", "ajuste", "memoria"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--fixo", action="store_true")
    a = ap.parse_args()
    if a.acao == "checar":
        st, msg = checar()
        log(f"PASTA {st}: {msg}")
        if st == "ERRADA":
            sys.exit(2)
    elif a.acao == "criar":
        criar()
    elif a.acao == "registrar":
        registrar(a.arg or ".")
    elif a.acao == "ajuste":
        ajuste(a.arg or "", a.fixo)
    else:
        memoria()


if __name__ == "__main__":
    main()
