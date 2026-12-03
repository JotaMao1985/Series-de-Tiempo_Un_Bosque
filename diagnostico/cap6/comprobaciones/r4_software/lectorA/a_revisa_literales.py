"""Lector A: comprueba que ningun literal de cita (>= 4 palabras seguidas) aparece en afirmacion, nota, motivo,
motivos de prosa, sin_marcar ni observaciones de prop_A.json. Lee el JSON; no contiene literales."""
import json, re, sys
ruta = sys.argv[1]
d = json.load(open(ruta, encoding="utf-8"))
def toks(t):
    return re.findall(r"\w+", t.lower())
lit = []
for e in d["entradas"]:
    for f in e.get("fuentes", []):
        lit.append((e["id"], toks(f["cita"])))
def runs(t, n=4):
    t = toks(t)
    return {" ".join(t[i:i + n]) for i in range(len(t) - n + 1)}
mal = 0
campos = []
for e in d["entradas"]:
    for c in ("afirmacion", "nota", "motivo", "software"):
        if e.get(c):
            campos.append((e["id"] + "." + c, e[c]))
    for v, n, m in e.get("prosa", []):
        campos.append((e["id"] + ".prosa-motivo", m))
for k, v in d["sin_marcar"].items(): campos.append((k, v))
for i, v in enumerate(d["observaciones"]): campos.append((f"obs{i}", v))
for i, v in enumerate(d["para_r5"]): campos.append((f"r5-{i}", v))
todos = set()
for _, t in lit:
    todos |= runs(" ".join(t))
for nombre, texto in campos:
    comunes = runs(texto) & todos
    if comunes:
        mal += 1
        print("COINCIDE", nombre, sorted(comunes)[:3])
print("campos revisados:", len(campos), "| coincidencias:", mal)
