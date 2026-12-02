#!/usr/bin/env python3
"""vB · Compara campo a campo las salidas del generador del cap. 6 en HEAD y en el árbol.
Aplana cada JSON (y el objeto de cap6_datos.js) en rutas → valor y lista: claves nuevas,
claves retiradas y valores cambiados, separando lo que cambia por los tiempos de cómputo.
Uso: python3 -I vB_compara_json.py   (desde la raíz del repo)"""
import json, re, subprocess, sys
def cabeza(ruta):
    return subprocess.run(["git", "show", f"HEAD:{ruta}"], capture_output=True, text=True, check=True).stdout
def arbol(ruta):
    return open(ruta, encoding="utf-8").read()
def carga(texto, ruta):
    if ruta.endswith(".js"):
        i = texto.index("const DATOS_CAP6 = ") + len("const DATOS_CAP6 = ")
        return json.JSONDecoder().raw_decode(texto[i:])[0]
    return json.loads(texto)
def aplana(o, p="", out=None):
    if out is None: out = {}
    if isinstance(o, dict):
        for k, v in o.items(): aplana(v, f"{p}.{k}" if p else k, out)
    elif isinstance(o, list):
        # listas de objetos con id: se indexan por id para no confundir reordenamientos
        if o and all(isinstance(x, dict) and "id" in x for x in o) and len({x["id"] for x in o}) == len(o):
            for x in o: aplana(x, f"{p}[id={x['id']}]", out)
        elif o and all(isinstance(x, dict) and {"a","b","h"} <= set(x) for x in o):
            for x in o: aplana(x, f"{p}[{x['a']}~{x['b']}~h{x['h']}]", out)
        else:
            for i, x in enumerate(o): aplana(x, f"{p}[{i}]", out)
    else:
        out[p] = o
    return out
TIEMPO = re.compile(r"segundos|tiempo|seg\b|razon_seg", re.I)
for ruta in ["precalculo/salidas/cap6_evaluacion.json", "precalculo/salidas/cap6_datos.js",
             "precalculo/salidas/cap6_pronostico.json"]:
    try:
        a = aplana(carga(cabeza(ruta), ruta)); b = aplana(carga(arbol(ruta), ruta))
    except Exception as e:
        print(f"## {ruta}: no se pudo cargar ({e})"); continue
    nuevas = sorted(set(b) - set(a)); fuera = sorted(set(a) - set(b))
    cambia = sorted(k for k in set(a) & set(b) if a[k] != b[k])
    t_c = [k for k in cambia if TIEMPO.search(k)]; o_c = [k for k in cambia if not TIEMPO.search(k)]
    print(f"## {ruta}: {len(a)} hojas en HEAD, {len(b)} en el árbol")
    print(f"   claves nuevas: {len(nuevas)} | retiradas: {len(fuera)} | valores cambiados: {len(cambia)} "
          f"(de tiempo: {len(t_c)}, otros: {len(o_c)})")
    raices = {}
    for k in nuevas:
        r = re.sub(r"\[\d+\]", "[]", k); raices[r] = raices.get(r, 0) + 1
    print("   nuevas (agrupadas):")
    for r, n in sorted(raices.items()): print(f"      {n:4d}  {r}")
    for k in fuera: print(f"   RETIRADA {k} = {a[k]!r}"[:200])
    for k in t_c: print(f"   tiempo   {k}: {a[k]!r} -> {b[k]!r}")
    for k in o_c: print(f"   CAMBIA   {k}: {a[k]!r} -> {b[k]!r}"[:220])

# ¿El DATOS_CAP6 del .js es el mismo objeto que cap6_evaluacion.json?
d = carga(arbol("precalculo/salidas/cap6_datos.js"), ".js")
e = json.loads(arbol("precalculo/salidas/cap6_evaluacion.json"))
fd, fe = aplana(d), aplana(e)
print("\n## DATOS_CAP6 (.js) frente a cap6_evaluacion.json:",
      "idénticos" if fd == fe else f"DIFIEREN en {len(set(fd) ^ set(fe))} claves y "
      f"{sum(1 for k in set(fd) & set(fe) if fd[k] != fe[k])} valores")
