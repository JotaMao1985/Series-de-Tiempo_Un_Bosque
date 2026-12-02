#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comprueba lo que el capítulo 6 dice de statsmodels (M2 l. 3094, M7 l. 4143, M8 l. 4340 y 4863): «no trae los métodos de
referencia / el equivalente de tsCV / Diebold-Mariano». Busca en el código del paquete instalado (sin las pruebas) las
cadenas «diebold», «TimeSeriesSplit|rolling origin|tscv», «MASE» y un pronosticador «naive». No escribe nada del repo."""
import os
import re
import statsmodels
raiz = os.path.dirname(statsmodels.__file__)
buscas = {'diebold': r'diebold', 'tscv/rolling origin/TimeSeriesSplit': r'TimeSeriesSplit|rolling.?origin|tscv',
          'MASE': r'\bMASE\b|mean_absolute_scaled', 'class *Naive': r'class\s+\w*Naive\w*'}
print('statsmodels', statsmodels.__version__)
for nombre, rx in buscas.items():
    hallazgos = []
    for dp, dn, fn in os.walk(raiz):
        if os.sep + 'tests' in dp:
            continue
        for f in fn:
            if f.endswith('.py'):
                t = open(os.path.join(dp, f), encoding='utf-8', errors='ignore').read()
                if re.search(rx, t, re.I if nombre != 'MASE' else 0):
                    hallazgos.append(os.path.relpath(os.path.join(dp, f), raiz))
    print(f'{nombre:40} {len(hallazgos)} archivos', hallazgos[:4])
