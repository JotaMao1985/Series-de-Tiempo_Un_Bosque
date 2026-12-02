"""¿TimeSeriesSplit hace crecer la prueba o el entrenamiento? Uso: python3 -I …/maestra_tsplit.py"""
import numpy as np, sklearn
from sklearn.model_selection import TimeSeriesSplit
print("scikit-learn", sklearn.__version__)
for kw in ({}, {"test_size": 12}):
    print("TimeSeriesSplit(n_splits=4%s) sobre 60 datos:" % "".join(f", {k}={v}" for k, v in kw.items()))
    for tr, te in TimeSeriesSplit(n_splits=4, **kw).split(np.arange(60)):
        print(f"  entrenamiento {len(tr):3d} (0–{tr[-1]})  prueba {len(te):3d} ({te[0]}–{te[-1]})")
