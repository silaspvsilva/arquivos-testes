#!/usr/bin/env python3
"""Gera index.html a partir da planilha de casos de teste (sem dependências externas).
Uso: python3 build.py caminho/da/planilha.xlsx"""
import sys, json, re, datetime, os, unicodedata
from xlsx_lib import load

SHEETS = {"Dados_Saldos":"Dados/Saldos","RM TOTVS":"RM TOTVS","CD":"CD","Zanthus":"Zanthus","Digital":"Digital",
          "Fiscal":"Fiscal","Financeiro":"Financeiro","Contábil":"Contábil","Supply":"Supply","Comercial":"Comercial","Big Bang":"Big Bang"}
# Colunas obrigatórias (letra) e opcionais (por nome do cabeçalho)
COL = dict(id="A", etapa="B", proc="F", tipo="H", prio="I", reg="J", horas="N", resp="O", status="P", defeito="Q")
OPC = dict(data=["data execucao","data de execucao"], sev=["severidade","severidade do defeito"],
           sit=["situacao do defeito","status do defeito"])

def norm(s): return unicodedata.normalize("NFKD", s or "").encode("ascii","ignore").decode().lower().strip()

def status(s):
    n = norm(s)
    if re.search(r"passou|aprov|^ok$|sucesso", n): return "passou"
    if re.search(r"falh|reprov", n): return "falhou"
    if re.search(r"bloq", n): return "bloqueado"
    if re.search(r"andamento|execucao$", n) and "nao" not in n: return "andamento"
    return "pendente"

def data(v):
    if not v: return ""
    try:
        f = float(v)
        if f > 20000: return (datetime.date(1899,12,30)+datetime.timedelta(days=int(f))).isoformat()
    except ValueError: pass
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", v) or None
    if m: return m.group(0)
    m = re.match(r"(\d{2})/(\d{2})/(\d{4})", v)
    return f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else ""

def main(path):
    wb = load(path)
    resumo = {r.get("A"): r for r in wb["Resumo Executivo"][1:]}
    casos, frentes = [], []
    for aba, nome in SHEETS.items():
        rows = wb[aba]; head = {norm(v): k for k, v in rows[0].items()}
        opc = {k: next((head[n] for n in ns if n in head), None) for k, ns in OPC.items()}
        r = resumo.get(nome, {})
        frentes.append({"nome": nome, "horasPlan": float(r.get("G", 0) or 0)})
        for x in rows[1:]:
            if not x.get("P"): continue
            casos.append({"f": nome, "id": x.get("A",""), "et": x.get("B",""), "tp": x.get("H",""), "pr": x.get("I",""),
                "rg": x.get("J","")=="Sim", "h": float(x.get("N",0) or 0), "rs": x.get("O",""),
                "st": status(x.get("P")), "df": (x.get("Q") or "").strip(),
                "dt": data(x.get(opc["data"])) if opc["data"] else "",
                "sv": (x.get(opc["sev"]) or "").strip() if opc["sev"] else "",
                "sd": (x.get(opc["sit"]) or "").strip() if opc["sit"] else ""})
    here = os.path.dirname(os.path.abspath(__file__))
    tpl = open(os.path.join(here, "template.html"), encoding="utf-8").read()
    payload = json.dumps({"fonte": os.path.basename(path), "gerado": datetime.date.today().isoformat(),
                          "frentes": frentes, "casos": casos}, ensure_ascii=False, separators=(",",":"))
    open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(tpl.replace("/*__DATA__*/null", payload))
    print(f"{len(casos)} casos, {len(frentes)} frentes -> index.html")

if __name__ == "__main__": main(sys.argv[1])
