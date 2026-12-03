#!/usr/bin/env python3 -I
"""Lector E · comprueba el comentario del bloque de Python del M10 sobre el divisor de la autocovarianza
(n frente a n - k) en la prueba de Diebold-Mariano a mano. Statsmodels 0.14.6, scipy; sin red."""
import warnings
import numpy as np
from scipy import stats
from statsmodels.datasets import get_rdataset
from statsmodels.tsa.arima.model import ARIMA
warnings.filterwarnings("ignore")

nilo = get_rdataset("Nile").data["value"].to_numpy(dtype=float)

def arima111(tr, h): return ARIMA(tr, order=(1, 1, 1)).fit().forecast(h)
def deriva(tr, h):   return tr[-1] + np.arange(1, h + 1) * (tr[-1] - tr[0]) / (len(tr) - 1)

def errores(f, T0=60, h=5):
    return np.array([nilo[T:T + h] - np.asarray(f(nilo[:T], h), dtype=float) for T in range(T0, len(nilo) - h + 1)])

def dm(ea, eb, h, divisor):
    d = ea ** 2 - eb ** 2; n = len(d); dbar = d.mean()
    g = [np.sum((d[k:] - dbar) * (d[:n - k] - dbar)) / (n if divisor == "n" else n - k) for k in range(h)]
    est = dbar / np.sqrt((g[0] + 2 * sum(g[1:])) / n)
    est *= np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    return 2 * stats.t.cdf(-abs(est), df=n - 1)

ea, eb = errores(arima111), errores(deriva)
print("n origenes:", len(ea))
for divisor in ("n", "n-k"):
    print("divisor", divisor, [round(float(dm(ea[:, h - 1], eb[:, h - 1], h, divisor)), 4) for h in (1, 3, 5)])
