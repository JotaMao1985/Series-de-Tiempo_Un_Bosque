#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construye bibliografia/contraste/cap6_inventario.tsv (mismas columnas que cap5_inventario.tsv) a partir de las filas
que se declaran abajo, en fuentes_filas_*.py. Para cada fila busca `texto` en el HTML del capítulo (con las etiquetas quitadas,
igual que fuentes_valida.py) y toma la línea más cercana a la pista `hint`; si el texto no está, avisa y no escribe.
Los ids c6-mN-XX se asignan por orden de aparición dentro de cada módulo; @@clave@@ en `donde` se sustituye por el id de la fila
con esa clave (para los REPITE / = c6-…).
Uso:  python3 diagnostico/cap6/diag/fuentes_construye.py
"""
import html
import os
import re
import sys
import json
import collections

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
HTML = os.path.join(RAIZ, 'Htmls_Series', 'capitulo-6-pronostico-evaluacion.html')
TSV = os.path.join(RAIZ, 'bibliografia', 'contraste', 'cap6_inventario.tsv')
LIN = open(HTML, encoding='utf-8').read().split('\n')
CRUDO = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', l)) for l in LIN]
CRUDO_U = [html.unescape(c) for c in CRUDO]

# rutas abreviadas (bajo bibliografia/_local/)
F = 'web/hyndman2021forecasting/toolbox.txt'
A = 'web/hyndman2021forecasting/arima.txt'
NV = 'web/hyndman2026forecast/naive.txt'
CR = 'texto/cryer2008time/'
SS = 'texto/shumway2011time/'
HK = 'texto/hyndman2008automatic/'
EXEC = 'ayuda/código de R ejecutados (forecast 9.0.2, R 4.6.0; no están en _local/web/; diag/fuentes_comprobaciones_r.out)'
SIL = 'sílabo vigente (Syllabus/20948_Syllabus_Series_de_Tiempo_2026-II.docx, fuera del repo)'

FILAS = []   # (modulo, hint, tipo, prio, clave, texto, fuente, donde)


def R(mod, hint, tipo, prio, clave, texto, fuente, donde):
    FILAS.append((mod, hint, tipo, prio, clave, texto, fuente, donde))


def localiza(texto, hint, mod):
    t = re.sub(r'\s+', ' ', texto)
    cand = [i for i, c in enumerate(CRUDO, 1) if t in c or html.unescape(t) in CRUDO_U[i - 1]]
    if not cand:
        return None
    return min(cand, key=lambda i: abs(i - hint))


exec(open(os.path.join(os.path.dirname(__file__), 'fuentes_filas_m0_m3.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(__file__), 'fuentes_filas_m4_m7.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(__file__), 'fuentes_filas_m8_m12.py'), encoding='utf-8').read())

# ids
cont = collections.Counter()
ids = []
claves = {}
for f in FILAS:
    cont[f[0]] += 1
    i = f'c6-m{f[0]}-{cont[f[0]]:02d}'
    ids.append(i)
    if f[4]:
        assert f[4] not in claves, f'clave repetida {f[4]}'
        claves[f[4]] = i

errores = []
salida = ['\t'.join(['id', 'modulo', 'linea', 'tipo', 'texto', 'fuente_candidata', 'donde_buscar', 'hallado', 'prioridad', 'r4'])]
for f, i in zip(FILAS, ids):
    mod, hint, tipo, prio, clave, texto, fuente, donde = f
    n = localiza(texto, hint, mod)
    if n is None:
        errores.append(f'{i}: el texto no está en el HTML: {texto[:70]}')
        continue
    d = re.sub(r'@@(\w+)@@', lambda m: claves[m.group(1)], donde)
    for campo in (texto, fuente, d):
        assert '\t' not in campo and '\n' not in campo, i
    salida.append('\t'.join([i, str(mod), str(n), tipo, re.sub(r'\s+', ' ', texto), fuente, d, '', prio, '']))
if errores:
    print('\n'.join(errores))
    print(len(errores), 'filas con problemas: no se escribe el TSV')
    sys.exit(1)
open(TSV, 'w', encoding='utf-8').write('\n'.join(salida) + '\n')
json.dump(claves, open(os.path.join(os.path.dirname(__file__), 'fuentes_ids.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
print(len(salida) - 1, 'filas escritas en', os.path.relpath(TSV, RAIZ))
