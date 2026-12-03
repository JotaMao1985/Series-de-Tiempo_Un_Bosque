#!/usr/bin/env python3
"""Verificador B, R5 cap. 6: longitud de las opciones del taller y del quiz (texto visible
aproximado: sin etiquetas, sin barras invertidas de escape, sin los $ de KaTeX), posición de la
correcta y si la más larga acierta. Lee ensamblado/cap6/chapter.js. Uso: python3 vR5B_longitudes.py"""
import re, pathlib, statistics as st

js = pathlib.Path(__file__).resolve().parents[3].joinpath("ensamblado/cap6/chapter.js").read_text(encoding="utf-8")

def bloque(nombre):
    i = js.index(f"AUTOEVALUACIONES['{nombre}'] = [")
    j = js.index("\n    ];", i)
    return js[i:j]

def visible(s):
    s = s.replace("\\'", "'").replace("\\\\", "\\")
    s = re.sub(r"<[^>]+>", "", s).replace("&lt;", "<").replace("&gt;", ">")
    s = s.replace("$", "").replace("\\,", " ")
    return s

for nombre in ("auditoria", "cap6"):
    b = bloque(nombre)
    items = re.split(r"\n      \{\n        tipo: ", b)[1:]
    print(f"== {nombre}: {len(items)} ítems")
    gana_larga = 0; n_op = 0; resumen_pos = []
    for k, it in enumerate(items, 1):
        tipo = it.split("'")[1]; mod = re.search(r"modulo: (\d+)", it).group(1)
        ops = re.findall(r"texto: '((?:[^'\\]|\\.)*)',\s*correcta: (true|false)", it)
        if not ops:
            print(f"  #{k} M{mod} {tipo}: sin opciones"); continue
        n_op += 1
        L = [len(visible(t)) for t, _ in ops]; C = [c == "true" for _, c in ops]
        pos = [i + 1 for i, c in enumerate(C) if c]
        mas_larga = max(range(len(L)), key=lambda i: L[i])
        acierta = C[mas_larga]; gana_larga += acierta
        corr = [L[i] for i in range(len(L)) if C[i]]; inc = [L[i] for i in range(len(L)) if not C[i]]
        rango = sorted(L)
        print(f"  #{k} M{mod} {tipo:8s} correcta(s) en {pos} · longitudes {L} · la más larga acierta: {'SÍ' if acierta else 'no'}"
              f" · correcta/media incorrectas = {st.mean(corr)/st.mean(inc):.2f}")
        resumen_pos.append(pos)
    print(f"  la más larga acierta en {gana_larga} de {n_op} ítems con opciones")
