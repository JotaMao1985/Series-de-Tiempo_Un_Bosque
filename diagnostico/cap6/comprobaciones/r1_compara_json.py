"""Compara campo a campo cap6_evaluacion.json y cap6_datos.js regenerados con los de HEAD.
Uso, desde la raíz del repo:
  git show HEAD:precalculo/salidas/cap6_evaluacion.json > /tmp/a.json
  git show HEAD:precalculo/salidas/cap6_datos.js > /tmp/a.js
  python3 diagnostico/cap6/comprobaciones/r1_compara_json.py /tmp/a.json /tmp/a.js
Las hojas «distintas» se listan todas; las nuevas, todas también, agrupadas por su rama."""
import json, re, sys
from collections import Counter
def hojas(x, ruta=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from hojas(v, f"{ruta}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from hojas(v, f"{ruta}[{i}]")
    else:
        yield ruta, x
def rama(k):
    return re.sub(r"\[\d+\]", "[]", k)
def compara(a, b, nombre):
    ha, hb = dict(hojas(a)), dict(hojas(b))
    solo_a = sorted(set(ha) - set(hb)); solo_b = sorted(set(hb) - set(ha))
    dif = sorted(k for k in set(ha) & set(hb) if ha[k] != hb[k])
    print(f"== {nombre}: {len(ha)} hojas antes, {len(hb)} después")
    print(f"   solo antes: {len(solo_a)}")
    for k in solo_a: print(f"      {k}")
    print(f"   nuevas: {len(solo_b)}, por rama:")
    for r, c in sorted(Counter(rama(k) for k in solo_b).items()): print(f"      {c:4d}  {r}")
    print(f"   distintas: {len(dif)}")
    for k in dif: print(f"      {k}: {ha[k]!r} -> {hb[k]!r}")
a = json.load(open(sys.argv[1], encoding="utf-8"))
b = json.load(open("precalculo/salidas/cap6_evaluacion.json", encoding="utf-8"))
compara(a, b, "cap6_evaluacion.json")
def js(path):
    t = open(path, encoding="utf-8").read()
    i = t.index("const DATOS_CAP6 = ") + len("const DATOS_CAP6 = "); j = t.index(";\nconst SERIES_CAP6 = ")
    k = j + len(";\nconst SERIES_CAP6 = ")
    return json.loads(t[i:j]), json.loads(t[k:t.rindex(";")])
(da, sa), (db, sb) = js(sys.argv[2]), js("precalculo/salidas/cap6_datos.js")
compara(da, db, "cap6_datos.js · DATOS_CAP6")
compara(sa, sb, "cap6_datos.js · SERIES_CAP6")
print("DATOS_CAP6 del .js igual al .json:", db == b)
