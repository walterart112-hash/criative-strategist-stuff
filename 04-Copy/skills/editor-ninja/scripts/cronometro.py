"""Cronômetro da edição: segura o teto de tempo do nível do PC (forte 10 min, médio 15, fraco 25).

python cronometro.py inicio edicoes/E            -> marca o começo e mostra o orçamento de cada etapa
python cronometro.py marca  edicoes/E <etapa>    -> etapas: limpar, direcao, material, plano, render, entrega
python cronometro.py fim    edicoes/E            -> tempo total (guarda em ~/.editor-ninja/historico.csv)
"""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from maquina import ARQ, maquina  # noqa: E402
from ninja_lib import log  # noqa: E402

# prazo de cada etapa (fração do teto, acumulada). Material (takes) é o que mais estoura.
ETAPAS = [("limpar", 0.25, "transcrição lida, remover.json feito, cut + rosto rodados"),
          ("direcao", 0.35, "direcao.md escrito"),
          ("material", 0.65, "takes e música prontos"),
          ("plano", 0.75, "plano.json pronto"),
          ("render", 0.95, "render + QA aprovados"),
          ("entrega", 1.00, "arquivo entregue")]


def fmt(s):
    s = max(0, int(s))
    return f"{s // 60}:{s % 60:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("acao", choices=["inicio", "marca", "fim"])
    ap.add_argument("pasta")
    ap.add_argument("etapa", nargs="?")
    a = ap.parse_args()
    pasta = Path(a.pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    arq = pasta / "tempo.json"

    if a.acao == "inicio":
        m = maquina()
        teto = m["teto_min"] * 60
        d = {"inicio": time.time(), "nivel": m["nivel"], "teto_s": teto, "marcas": {}}
        arq.write_text(json.dumps(d, indent=1), encoding="utf-8")
        log(f"PC {m['nivel'].upper()}: teto {m['teto_min']} min | prévias: {m['previas']} | "
            f"caça de takes: até {m['busca_takes_min']} min")
        log("Prazos: " + " · ".join(f"{e} {fmt(teto * f)}" for e, f, _ in ETAPAS))
        return

    if not arq.exists():
        raise SystemExit("Sem início. Rode: cronometro.py inicio " + a.pasta)
    d = json.loads(arq.read_text(encoding="utf-8"))
    gasto = time.time() - d["inicio"]
    teto = d["teto_s"]

    if a.acao == "marca":
        nomes = [e for e, _, _ in ETAPAS]
        if a.etapa not in nomes:
            raise SystemExit(f"etapa inválida. Use: {', '.join(nomes)}")
        d["marcas"][a.etapa] = round(gasto)
        arq.write_text(json.dumps(d, indent=1), encoding="utf-8")
        prazo = teto * dict((e, f) for e, f, _ in ETAPAS)[a.etapa]
        k = nomes.index(a.etapa)
        prox = ETAPAS[k + 1] if k + 1 < len(ETAPAS) else None
        if gasto <= prazo:
            log(f"{a.etapa}: {fmt(gasto)} (prazo {fmt(prazo)}) OK. Falta {fmt(teto - gasto)} do teto."
                + (f" Próximo: {prox[0]} até {fmt(teto * prox[1])}." if prox else ""))
        else:
            log(f"ATRASADO: {a.etapa} em {fmt(gasto)}, prazo era {fmt(prazo)}. Falta {fmt(teto - gasto)} do teto. "
                "Corte caminho: sem nova busca de takes (frase sem take fica em tela cheia), "
                "sem prévia, render final direto + QA.")
        return

    d["fim"] = round(gasto)
    arq.write_text(json.dumps(d, indent=1), encoding="utf-8")
    hist = ARQ.parent / "historico.csv"
    novo = not hist.exists()
    with open(hist, "a", encoding="utf-8") as f:
        if novo:
            f.write("data,pasta,nivel,teto_s,total_s\n")
        f.write(f"{time.strftime('%Y-%m-%d %H:%M')},{pasta.name},{d['nivel']},{teto},{round(gasto)}\n")
    log(f"TOTAL {fmt(gasto)} de {fmt(teto)} ({'dentro' if gasto <= teto else 'ESTOUROU'} do teto, PC {d['nivel']}).")


if __name__ == "__main__":
    main()
