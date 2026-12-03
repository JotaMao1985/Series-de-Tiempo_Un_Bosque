# Lector F · vigila que ningun campo de texto (afirmacion, nota, motivo, motivos de prosa, sin_marcar, fuera,
# para_r5, observaciones) repita 4 palabras seguidas de alguna cita literal de la propia propuesta, y que ningun
# tramo de 6 palabras seguidas de una cita literal aparezca en esos campos. No lleva literales: lee el JSON.
import json, re, sys, unicodedata
ruta = sys.argv[1]
d = json.load(open(ruta, encoding="utf-8"))
def norm(t):
    t = unicodedata.normalize("NFKC", t).lower()
    t = re.sub(r"[^\w\s]", " ", t)
    return t.split()
literales = []
for e in d["entradas"]:
    for f in e.get("fuentes", []):
        literales.append((e["id"], norm(f["cita"])))
campos = []
for e in d["entradas"]:
    for k in ("afirmacion", "nota", "motivo"):
        if e.get(k): campos.append((e["id"] + "." + k, norm(e[k])))
    for p in e.get("prosa", []):
        campos.append((e["id"] + ".prosa-motivo", norm(p[2])))
        campos.append((e["id"] + ".prosa-nuevo", norm(p[1])))
for k, v in list(d["sin_marcar"].items()) + list(d["fuera"].items()):
    campos.append((k, norm(v)))
for i, t in enumerate(d["para_r5"]): campos.append((f"para_r5[{i}]", norm(t)))
for i, t in enumerate(d["observaciones"]): campos.append((f"observaciones[{i}]", norm(t)))
def ngr(ws, n): return {" ".join(ws[i:i+n]) for i in range(len(ws)-n+1)}
malos = 0
for ident, lit in literales:
    g = ngr(lit, 4)
    for nombre, ws in campos:
        c = g & ngr(ws, 4)
        if c:
            malos += 1
            print("SOLAPE", ident, "->", nombre, "|", sorted(c)[:2])
print("solapes de 4 palabras:", malos)
