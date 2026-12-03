"""Lector A · R4 del capitulo 6 · comprobaciones en Python de los comentarios de codigo de los Modulos 1 y 2.
(statsmodels 0.14.6, scikit-learn 1.7.2). No lee ni escribe nada del repo.
Uso: python3 -I a_comprueba.py > a_comprueba_py.out 2>&1
"""
import warnings
import importlib
import pkgutil
import numpy as np
import pandas as pd
import statsmodels
import sklearn
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset

warnings.simplefilter("ignore", RuntimeWarning)
print("statsmodels", statsmodels.__version__, "| scikit-learn", sklearn.__version__)

ap = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
y = pd.Series(ap, index=pd.date_range("1949-01-01", periods=len(ap), freq="MS"))


def rmse(a, b):
    return float(np.sqrt(np.mean((np.asarray(a) - np.asarray(b)) ** 2)))


print("\n[m1-16] los primeros d + D*m = 13 valores ajustados del airline en statsmodels")
fit = SARIMAX(np.log(y), order=(0, 1, 1), seasonal_order=(0, 1, 1, 12)).fit(disp=False, method="nm", maxiter=2000)
aj = np.exp(fit.fittedvalues)
print("convergio:", fit.mle_retvals["converged"])
print("primeros 13 ajustados (exp):", np.round(aj[:13].to_numpy(), 2))
print("primeros 13 observados     :", y[:13].to_numpy())
print("ajustado 14 (primer residual con filtro asentado):", round(float(aj.iloc[13]), 2), "observado:", y.iloc[13])
print("RMSE con los 144:", round(rmse(y, aj), 4), "| sin los 13 primeros:", round(rmse(y[13:], aj[13:]), 4),
      "| razon con R 10.6455:", round(rmse(y[13:], aj[13:]) / 10.6455, 4))

print("\n[m2-17] statsmodels y metodos de referencia")
nombres = []
for modulo in ("statsmodels.tsa.forecasting", "statsmodels.tsa.holtwinters", "statsmodels.tsa.api"):
    try:
        m = importlib.import_module(modulo)
    except Exception as e:  # noqa: BLE001
        print(modulo, "no importa:", e)
        continue
    cand = [n for n in dir(m) if any(s in n.lower() for s in ("naive", "snaive", "drift", "mase", "benchmark"))]
    print(modulo, "-> nombres con naive/snaive/drift/mase/benchmark:", cand)
subs = [m.name for m in pkgutil.iter_modules(importlib.import_module("statsmodels.tsa.forecasting").__path__)]
print("submodulos de statsmodels.tsa.forecasting:", subs)
try:
    from sklearn.metrics import mean_absolute_percentage_error  # noqa: F401
    import sklearn.metrics as sm
    print("sklearn.metrics con 'mase' o 'scaled':", [n for n in dir(sm) if "mase" in n.lower() or "scaled" in n.lower()])
except Exception as e:  # noqa: BLE001
    print("sklearn.metrics:", e)
