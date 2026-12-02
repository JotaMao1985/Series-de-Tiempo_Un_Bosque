#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comprueba lo que el capítulo 6 dice de sklearn (M6, l. 3803-3806 y autoevaluación, l. 8808-8814):
«TimeSeriesSplit respeta el orden, pero su ventana de prueba crece de tamaño y no fija el horizonte h».
Imprime los tamaños de entrenamiento y de prueba de cada pliegue con n = 144 (el AirPassengers) y con los argumentos por defecto
y con test_size = 12. No escribe nada del repo."""
import sklearn
import numpy as np
from sklearn.model_selection import TimeSeriesSplit, KFold
print('scikit-learn', sklearn.__version__)
x = np.arange(144)
for nombre, ts in (('por defecto (n_splits=5)', TimeSeriesSplit(n_splits=5)),
                   ('test_size=12', TimeSeriesSplit(n_splits=5, test_size=12)),
                   ('expansiva, gap=0, max_train_size=None', TimeSeriesSplit(n_splits=10, test_size=12))):
    print('\n' + nombre)
    for i, (a, b) in enumerate(ts.split(x)):
        print(f'  pliegue {i + 1}: entrenamiento {len(a):3d} (hasta el índice {a[-1]:3d}) · prueba {len(b):3d} (índices {b[0]}..{b[-1]})')
print('\nargumentos de TimeSeriesSplit:', TimeSeriesSplit.__init__.__code__.co_varnames[1:6])
kf = KFold(n_splits=5, shuffle=True, random_state=2026)
a, b = next(kf.split(x))
print('KFold(shuffle=True): primer pliegue, prueba =', sorted(b)[:8], '… (índices no contiguos)')
