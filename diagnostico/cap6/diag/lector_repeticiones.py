#!/usr/bin/env python3
"""Lector-estudiante del capitulo 6 · repeticiones: secuencias de 9 o mas palabras que aparecen en dos o mas sitios de la
prosa (modulos 1-12, sin <pre>, sin <script>), y ideas que el capitulo dice en varios modulos (cuenta de frases clave).

Uso:  python3 -I lector_repeticiones.py ruta/capitulo-6-pronostico-evaluacion.html

La prosa se normaliza (minusculas, sin signos, formula en linea = «M»). Se agrupan los n-gramas de 9 palabras repetidos y se
fusionan los solapados en la secuencia maxima. Se da, de cada secuencia, el modulo y la linea aproximada de cada aparicion.
"""
import html
import re
import sys
from collections import defaultdict

src = open(sys.argv[1], encoding="utf-8").read()
L = src.split("\n")
rango = {}
for i, l in enumerate(L, 1):
    m = re.search(r'<template id="module-(\d+)">', l)
    if m:
        rango[int(m.group(1))] = [i, None]
    if "</template>" in l:
        for k, v in rango.items():
            if v[1] is None and i > v[0]:
                v[1] = i
                break


def modulo_de(n):
    for k, (a, b) in rango.items():
        if a <= n <= b:
            return k


en_pre = False
toks = []  # (palabra, linea)
for i, l in enumerate(L, 1):
    if modulo_de(i) is None:
        continue
    if "<pre" in l:
        en_pre = True
    if not en_pre:
        t = re.sub(r"\$\$.*?\$\$", " ", l)
        t = re.sub(r"\$[^$]*\$", " M ", t)
        t = html.unescape(re.sub(r"<[^>]+>", " ", t)).lower()
        t = re.sub(r"[^\wáéíóúüñ ]+", " ", t)
        for w in t.split():
            toks.append((w, i))
    if "</pre>" in l:
        en_pre = False

N = 9
idx = defaultdict(list)
for p in range(len(toks) - N + 1):
    g = tuple(w for w, _ in toks[p:p + N])
    idx[g].append(p)
rep = {g: ps for g, ps in idx.items() if len(ps) >= 2 and len({modulo_de(toks[q][1]) for q in ps}) >= 1}
# solo las repeticiones que no son vecinas de si mismas (a menos de 40 palabras)
marcadas = set()
res = []
for g, ps in sorted(rep.items(), key=lambda z: z[1][0]):
    ps2 = [p for p in ps]
    if max(ps2) - min(ps2) < 40:
        continue
    if all(p in marcadas for p in ps2):
        continue
    # extender hacia delante mientras todas las apariciones coincidan
    ext = N
    while all(p + ext < len(toks) for p in ps2) and len({toks[p + ext][0] for p in ps2}) == 1:
        ext += 1
    for p in ps2:
        for q in range(p, p + ext):
            marcadas.add(q)
    res.append((ps2, ext))
print(f"== Secuencias de {N}+ palabras repetidas en dos o mas sitios de la prosa: {len(res)} ==")
for ps, ext in res:
    frase = " ".join(w for w, _ in toks[ps[0]:ps[0] + ext])
    sitios = "; ".join(f"M{modulo_de(toks[p][1])} l.{toks[p][1]}" for p in ps)
    print(f"[{ext} palabras] «{frase[:150]}{'…' if len(frase) > 150 else ''}» -> {sitios}")

print()
print("== Ideas que el capitulo repite (frases clave, veces y sitios) ==")
IDEAS = [
    ("«el MASE por defecto; RMSE o MAE si el costo del error lo justifica; MAPE solo si la serie esta lejos del cero»", r"MASE por defecto"),
    ("«si un error del doble de tamano hace el doble de dano, MAE; si hace mas del doble, RMSE»", r"doble de daño|hace más del doble"),
    ("«un resultado, no un fracaso» / «si el modelo no le gana, hay que decirlo»", r"no un fracaso|es un resultado|no le gana"),
    ("«la metrica se elige antes de ver los resultados»", r"antes de (?:mirar|ver) (?:los|ningún)"),
    ("«el modelo se reajusta en cada origen (si no, es fuga)»", r"reajust"),
    ("«una sola particion no decide / no basta»", r"una sola partici[óo]n|partici[óo]n [úu]nica"),
    ("«cobertura al 80 % Y al 95 %»", r"80\\\\?,?\\?%.*95|al \$80"),
    ("«los residuales no son errores de pronostico»", r"residuales"),
    ("«el naive estacional es la referencia / denominador del MASE»", r"naïve estacional"),
    ("«el MAPE cruza el cero / 1093 %»", r"1093|cruza el cero"),
    ("«as.numeric() cambia la escala del MASE»", r"as\.numeric\(\)"),
    ("«la validacion cruzada aleatoria miente cuando el modelo interpola (polinomio 0.1351 / 12.8984)»", r"12\.8984"),
    ("«auto.arima es el mismo modelo con otro nombre / 270 veces mas lento»", r"270 veces|mismo modelo con (?:otro|distinto) nombre"),
    ("«18.92 / 10.155 / 1.86» (residual frente a pronostico del airline)", r"10\.155|10\.16"),
    ("«naive estacional: 46 % al 80 %, 93.4 % al 95 %»", r"46\.0|93\.4"),
]
en_pre = False
prosa = {}
for i, l in enumerate(L, 1):
    if modulo_de(i) is None:
        continue
    if "<pre" in l:
        en_pre = True
    if not en_pre:
        prosa[i] = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", l)))
    if "</pre>" in l:
        en_pre = False
for nombre, pat in IDEAS:
    hits = [(i, modulo_de(i)) for i, t in prosa.items() if re.search(pat, t)]
    mods = sorted({m for _, m in hits})
    print(f"{nombre}: {len(hits)} lineas en M{mods}")

# la misma cifra repetida: cuantas veces sale en prosa de cada modulo
print()
print("== La misma cifra, escrita en la prosa (sin codigo) en cuantos sitios ==")
for cif in ("18.92", "10.155", "1.86", "0.1351", "12.8984", "1093", "16 092", "2.4935", "3.2153", "0.6062", "43.18", "98.4", "46.0", "93.4", "118.61", "270", "0.621", "89.6", "61 orígenes", "732"):
    pat = re.escape(cif)
    hits = [(i, modulo_de(i)) for i, t in prosa.items() if re.search(r"(?<![\d.])" + pat, t)]
    print(f"  {cif}: {len(hits)} lineas en M{sorted({m for _, m in hits})}")
