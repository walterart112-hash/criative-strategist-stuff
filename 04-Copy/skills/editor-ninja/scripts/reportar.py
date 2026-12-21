"""Monta o relatório de erro da versão de teste, pronto pra mandar pro Gustavo.

python reportar.py "o que aconteceu, com as palavras do criador" [--erro "mensagem/traceback"] [--edicao edicoes/E]

Gera RELATORIO_DE_ERRO_AAAA-MM-DD_HHMM.md na raiz do projeto com: versão, sistema, PC (nível), ffmpeg/Python,
o que a pessoa descreveu, o erro técnico, a etapa e os arquivos da edição. NÃO inclui vídeos nem dados pessoais
(nome de usuário do Windows é trocado por USUARIO).
"""
import argparse
import json
import platform
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ninja_lib import CONTATO, VERSAO, log  # noqa: E402


def _anon(txt):
    home = str(Path.home())
    txt = txt.replace(home, "~").replace(home.replace("\\", "/"), "~")
    return re.sub(r"([\\/])Users([\\/])[^\\/\s]+", r"\1Users\2USUARIO", txt)


def _cmd(c):
    try:
        return subprocess.run(c, capture_output=True, text=True, timeout=20).stdout.strip().splitlines()[0]
    except Exception:  # noqa: BLE001
        return "não encontrado"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("descricao")
    ap.add_argument("--erro", default="")
    ap.add_argument("--edicao", default="")
    ap.add_argument("--etapa", default="")
    a = ap.parse_args()

    maq = {}
    try:
        maq = json.loads((Path.home() / ".editor-ninja" / "maquina.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        pass
    linhas = [f"# Relatório de erro: Editor Ninja {VERSAO}",
              f"Data: {time.strftime('%Y-%m-%d %H:%M')}", "",
              "## O que aconteceu (palavras do criador)", a.descricao or "(sem descrição)", ""]
    if a.etapa:
        linhas += ["## Etapa", a.etapa, ""]
    if a.erro:
        linhas += ["## Erro técnico", "```", _anon(a.erro.strip())[:6000], "```", ""]
    linhas += ["## Ambiente",
               f"- Sistema: {platform.system()} {platform.release()} ({platform.machine()})",
               f"- Python: {sys.version.split()[0]}",
               f"- ffmpeg: {_cmd(['ffmpeg', '-version'])[:80]}",
               f"- PC: {maq.get('cpu', '?')} | {maq.get('threads', '?')} threads | {maq.get('ram_gb', '?')} GB | "
               f"GPU: {maq.get('gpu') or 'nenhuma'} (transcreve: {maq.get('gpu_transcreve')}) | "
               f"nível: {maq.get('nivel', 'não medido')}", ""]
    if a.edicao and Path(a.edicao).exists():
        e = Path(a.edicao)
        arqs = sorted(x.relative_to(e).as_posix() for x in e.rglob("*") if x.is_file() and "_render" not in x.parts)
        linhas += [f"## Edição: {e.name}", "Arquivos: " + ", ".join(arqs[:60]), ""]
        for nome in ("direcao.md", "tempo.json"):
            if (e / nome).exists():
                linhas += [f"### {nome}", "```", _anon((e / nome).read_text(encoding="utf-8"))[:3000], "```", ""]
        if (e / "plano.json").exists():
            linhas += ["### plano.json", "```json", _anon((e / "plano.json").read_text(encoding="utf-8"))[:5000], "```", ""]
    hist = Path.home() / ".editor-ninja" / "historico.csv"
    if hist.exists():
        linhas += ["## Tempos das últimas edições", "```",
                   "\n".join(hist.read_text(encoding="utf-8").splitlines()[-6:]), "```", ""]
    linhas += ["---", f"Mande este arquivo pro {CONTATO}. Obrigado por testar!"]
    out = Path.cwd() / f"RELATORIO_DE_ERRO_{time.strftime('%Y-%m-%d_%H%M')}.md"
    out.write_text("\n".join(linhas), encoding="utf-8")
    log(f"Relatório pronto: {out}")
    log(f"Mande esse arquivo pro {CONTATO}.")


if __name__ == "__main__":
    main()
