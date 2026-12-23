#!/usr/bin/env python3
"""Sensor computational (Böckeler) — 8 checagens determinísticas (7 Böckeler + trava SPEC) pré-verificador.
Uso: python3 sensor_computational.py peca.json
Saída: computational: X/8 + defeitos precisos. Exit 0 se 8/8, 1 se reprova.
Não julga tensão/significado — isso é do verificador inferential, depois.
"""
import json, re, sys, pathlib
def main(p):
    d=json.loads(pathlib.Path(p).read_text())
    checks=[]
    #1 campos obrigatórios
    req=["personagem","cena_que_volta","fase","sinal_saida","trava","contraste"]
    missing=[k for k in req if not str(d.get(k,"")).strip()]
    checks.append((not missing, f"1 campos obrigatórios: faltam {missing}" if missing else "1 campos obrigatórios ok"))
    #2 verbatim fonte + denominador número
    verb=d.get("verbatim",[]); den=str(d.get("denominador",""))
    ok2=bool(verb) and all(v.get("texto") and (v.get("fonte") or v.get("link")) for v in verb) and bool(re.search(r"\d+\s*/\s*\d+|\bn\s*=\s*\d+",den))
    checks.append((ok2,"2 verbatim+fonte e denominador numérico ok" if ok2 else "2 verbatim sem fonte/link ou denominador sem número (ex 0/168)"))
    #3 fase1 sem preço/produto/método
    texto=str(d.get("texto",""))
    proibidos=d.get("termos_proibidos_fase1",["US$","R$","preço","price","checkout","método","method","Mapa 3","beta"])
    hits=[t for t in proibidos if t.lower() in texto.lower()] if str(d.get("fase","")).lower().startswith(("1","aten")) else []
    checks.append((not hits, f"3 Fase1 contém proibido {hits}" if hits else "3 Fase1 sem preço/produto/método ok"))
    #4 número com fonte mesma linha
    bad=[]
    for i,line in enumerate(texto.splitlines(),1):
        if re.search(r"\d",line) and not re.search(r"https?://|fonte:|source:",line,re.I):
            # allow zone/date/scene numbers marked in allowlist
            if not any(a in line for a in d.get("numeros_permitidos_sem_fonte",[])):
                bad.append(i)
    checks.append((not bad, f"4 número sem fonte nas linhas {bad}" if bad else "4 números com fonte na linha ok"))
    #5 proveniência completa
    prov=d.get("proveniencia",{})
    reqp=["referencia","parte","forma","risco","metrica"]
    mp=[k for k in reqp if not str(prov.get(k,"")).strip()]
    checks.append((not mp, f"5 proveniência incompleta {mp}" if mp else "5 proveniência completa ok"))
    #6 contrato empresa
    emp=d.get("empresa",{})
    ok6=all(str(emp.get(k,"")).strip() for k in ["nome","link_anuncio","data_coleta"]) and bool(re.search(r"\d",str(emp.get("dias_ativo","")))) and bool(re.search(r"\d",str(emp.get("variacoes",""))))
    checks.append((ok6,"6 contrato empresa link+data+dias+variações ok" if ok6 else "6 contrato empresa incompleto: link_anuncio/data_coleta/dias_ativo/variacoes"))
    #7 registro rodada
    reg=d.get("registro_rodada",{})
    ok7=bool(str(reg.get("empresa","")).strip()) and str(reg.get("resultado","")).strip()!="" 
    checks.append((ok7,"7 registro rodada com empresa+resultado (negativa conta) ok" if ok7 else "7 registro rodada sem linha empresa/resultado"))
    #8 trava SPEC: risco + fora de escopo + critério testável
    spec=d.get("spec",{})
    risco=str(spec.get("risco","")).strip().lower()
    fora=spec.get("fora_de_escopo","")
    fora_ok=bool(fora) and all(str(x).strip() for x in fora) if isinstance(fora,list) else bool(str(fora).strip())
    crit=str(spec.get("criterio_aceite","")).lower()
    crit_ok=all(w in crit for w in ["dado","quando","então"]) or all(w in crit for w in ["given","when","then"])
    ok8=risco in ("low","med","high","baixo","medio","médio","alto") and fora_ok and crit_ok
    checks.append((ok8,"8 trava SPEC risco+fora_de_escopo+critério dado/quando/então ok" if ok8 else "8 trava SPEC incompleta: spec.risco low/med/high, spec.fora_de_escopo, spec.criterio_aceite dado/quando/então"))
    passed=sum(1 for ok,_ in checks if ok)
    print(f"computational: {passed}/8")
    for ok,msg in checks: print(("PASS " if ok else "FAIL ")+msg)
    return 0 if passed==8 else 1
if __name__=="__main__":
    if len(sys.argv)!=2: print(__doc__); raise SystemExit(2)
    raise SystemExit(main(sys.argv[1]))
