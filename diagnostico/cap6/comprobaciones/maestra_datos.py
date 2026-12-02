"""Comprobaciones de la sesión maestra sobre los datos del cap. 6 (precalculo/salidas/cap6_*.json) y el HTML.
Uso: python3 -I diagnostico/cap6/comprobaciones/maestra_datos.py"""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
H = (R / "Htmls_Series/capitulo-6-pronostico-evaluacion.html").read_text(encoding="utf-8")
def busca(o, f, ruta=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from busca(v, f, f"{ruta}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from busca(v, f, f"{ruta}[{i}]")
    elif f(ruta, o): yield ruta, o
for nombre in ("cap6_evaluacion.json", "cap6_pronostico.json"):
    d = json.loads((R / "precalculo/salidas" / nombre).read_text(encoding="utf-8"))
    print(f"== {nombre}")
    for ruta, v in busca(d, lambda r, v: isinstance(v, (int, float)) and round(v, 2) in (121.80, 168.30, 110.94, 118.61, 0.42, 0.44)):
        print("  ", ruta, v)
    for ruta, v in busca(d, lambda r, v: "optimismo_" in r.split(".")[-1]):
        print("  ", ruta, v)
print("== HTML")
for pat in (r"121\.8", r"168\.3", r"118\.61", r"110\.94", r"270 veces", r"1899", r"tres de los cinco"):
    print(f"  {pat}: líneas", [H.count("\n", 0, m.start()) + 1 for m in re.finditer(pat, H)])
