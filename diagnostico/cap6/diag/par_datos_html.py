# Extrae el DATOS_CAP6 incrustado en el HTML (l. 5452) y lo compara con precalculo/salidas/cap6_datos.js
import json, re, pathlib, subprocess
raiz = pathlib.Path(__file__).resolve().parents[3]
src = subprocess.run(["git","show","c537b0a:Htmls_Series/capitulo-6-pronostico-evaluacion.html"],
                     cwd=raiz, capture_output=True, text=True).stdout
def objeto(txt, nombre):
    i = txt.index("const %s = " % nombre) + len("const %s = " % nombre)
    dec = json.JSONDecoder()
    o, _ = dec.raw_decode(txt[i:])
    return o
h = objeto(src, "DATOS_CAP6")
js = (raiz / "precalculo/salidas/cap6_datos.js").read_text()
p = objeto(js, "DATOS_CAP6")
print("claves:", list(h.keys()))
print("identico al cap6_datos.js del precalculo:", h == p)
ev = json.loads((raiz / "precalculo/salidas/cap6_evaluacion.json").read_text())
comunes = [k for k in h if k in ev]
print("claves comunes con cap6_evaluacion.json:", comunes, "| iguales:", all(h[k] == ev[k] for k in comunes))
json.dump(h, open(pathlib.Path(__file__).parent / "par_datos_html.json", "w"), ensure_ascii=False, indent=1)
