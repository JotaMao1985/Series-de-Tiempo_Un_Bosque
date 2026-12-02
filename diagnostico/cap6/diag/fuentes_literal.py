#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Busca fragmentos literales de las obras en disco dentro del TSV y del informe del capítulo 6: cualquier tramo de 10 palabras
seguidas (en minúsculas y sin signos) que aparezca también en bibliografia/_local/texto/ o _local/web/ se imprime. El repo es
público: ningún fragmento de más de 9 palabras debe coincidir con un libro (las ayudas de R y el texto de FPP3 cuentan igual).
Uso:  python3 diagnostico/cap6/diag/fuentes_literal.py [archivo ...]   (por defecto, el TSV —columnas fuente_candidata y donde_buscar— y diagnostico/cap6/fuentes.md)
"""
import glob
import os
import re
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
CACHE = os.path.join(RAIZ, 'bibliografia', '_local')
N = 10


def palabras(t):
    return re.findall(r"[0-9a-záéíóúüñ]+(?:['’][a-z]+)?", t.lower())


def ventanas(ws):
    return (' '.join(ws[i:i + N]) for i in range(len(ws) - N + 1))


archivos = sys.argv[1:] or [os.path.join(RAIZ, 'bibliografia', 'contraste', 'cap6_inventario.tsv'),
                            os.path.join(RAIZ, 'diagnostico', 'cap6', 'fuentes.md')]
archivos = [a for a in archivos if os.path.exists(a)]
objetivo = {}
for a in archivos:
    for i, linea in enumerate(open(a, encoding='utf-8'), 1):
        if a.endswith('.tsv'):
            # la columna `texto` es del propio capítulo (con sus fórmulas, que coinciden con las de FPP3); se revisan
            # fuente_candidata y donde_buscar, que son del inventariante
            c = linea.rstrip('\n').split('\t')
            linea = ' '.join(c[5:7])
        for v in ventanas(palabras(linea)):
            objetivo.setdefault(v, []).append((os.path.relpath(a, RAIZ), i))
hits = {}
fuentes = glob.glob(os.path.join(CACHE, 'texto', '*', '*.txt')) + glob.glob(os.path.join(CACHE, 'web', '*', '*.txt'))
for f in fuentes:
    t = open(f, encoding='utf-8', errors='ignore').read()
    # las páginas de PDF cortan palabras con guion al final de línea: se unen
    t = re.sub(r'-\n\s*', '', t)
    for v in ventanas(palabras(t)):
        if v in objetivo:
            hits.setdefault(v, set()).add(os.path.relpath(f, CACHE))
print('archivos revisados:', [os.path.relpath(a, RAIZ) for a in archivos], '· fuentes en caché:', len(fuentes))
for v, fs in sorted(hits.items(), key=lambda x: objetivo[x[0]][0]):
    print(f'COINCIDE ({N} palabras): «{v}» · en {objetivo[v][0]} · caché {sorted(fs)[:2]}')
print('coincidencias:', len(hits))
sys.exit(1 if hits else 0)
