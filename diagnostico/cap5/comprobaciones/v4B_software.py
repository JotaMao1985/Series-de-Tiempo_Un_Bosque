"""Verificador B · R4 del cap. 5 · cifras de Python del lote M8–M11 (c5-m8-03, c5-m9-08, c5-m9-58).

Los datos (AirPassengers, USAccDeaths) se leen de R con Rscript para no depender de la red.
Uso: python3 diagnostico/cap5/comprobaciones/v4B_software.py > diagnostico/cap5/comprobaciones/v4B_software_py.out 2>&1
"""
import io
import subprocess
import warnings

import numpy as np
import pandas as pd
import statsmodels
import statsmodels.api as sm
from statsmodels.tsa.stattools import kpss

warnings.filterwarnings("ignore")
print("statsmodels", statsmodels.__version__)


def serie_r(nombre):
    txt = subprocess.run(["Rscript", "-e", f"cat(as.numeric({nombre}), sep='\\n')"],
                         capture_output=True, text=True, check=True).stdout
    return np.array([float(x) for x in txt.split()])


u = serie_r("USAccDeaths")
ap = np.log(serie_r("AirPassengers"))
print("\n==== c5-m8-03 · KPSS de statsmodels sobre USAccDeaths ====")
d12 = u[12:] - u[:-12]
dd = np.diff(d12)
for nl in (4, "auto"):
    r = [kpss(x, regression="c", nlags=nl) for x in (u, d12, dd)]
    print(f"nlags={nl}: crudo {r[0][0]:.4f} · ∇12 {r[1][0]:.4f} · ∇∇12 {r[2][0]:.4f} · críticos {r[1][3]}")

print("\n==== c5-m9-08 / c5-m9-58 · SARIMAX con exog ====")
fechas = pd.date_range("1949-01-01", periods=145, freq="MS")
dias = np.diff(fechas.values).astype("timedelta64[D]").astype(float)
# Pascua por el método anónimo gregoriano (independiente del bloque)
def pascua(Y):
    a, b, c = Y % 19, Y // 100, Y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    return (h + l - 7 * m + 114) // 31
mes_p = {Y: pascua(Y) for Y in range(1949, 1961)}
es_p = np.array([1.0 if fechas[t].month == mes_p[fechas[t].year] else 0.0 for t in range(144)])
X = np.column_stack([np.log(dias[:144]), es_p])
orden, est = (0, 1, 1), (0, 1, 1, 12)
fs = sm.tsa.SARIMAX(ap, exog=X, order=orden, seasonal_order=est, simple_differencing=True).fit(disp=False)
dif = lambda v: np.diff(v[12:] - v[:-12], axis=0)
fm = sm.tsa.SARIMAX(dif(ap), exog=dif(X), order=(0, 0, 1), seasonal_order=(0, 0, 1, 12)).fit(disp=False)
print("simple_differencing=True:", np.round(fs.params[:4], 4), "nobs", fs.nobs)
print("diferenciadas a mano:     ", np.round(fm.params[:4], 4), "nobs", fm.nobs,
      "· máx. diferencia", float(np.max(np.abs(fs.params - fm.params))))
fa = sm.tsa.SARIMAX(ap, exog=X, order=orden, seasonal_order=est, simple_differencing=True).fit(disp=False, cov_type="approx")
print("e.e. (cov_type='approx'):", np.round(fa.bse[:2], 4))
fn = sm.tsa.SARIMAX(ap, exog=X, order=orden, seasonal_order=est).fit(disp=False)
print("sin la opción: nobs", fn.nobs, "· loglikelihood_burn", fn.loglikelihood_burn,
      "· params", np.round(fn.params[:4], 4))

print("\n==== c5-m9-58 · USAccDeaths sin simple_differencing ====")
for kw in ({}, {"simple_differencing": True}):
    f = sm.tsa.SARIMAX(u, order=orden, seasonal_order=est, **kw).fit(disp=False)
    print(kw or "por defecto", np.round(f.params[:2], 4), "nobs", f.nobs)
for var in (1e6, 1e8, 1e10):
    m = sm.tsa.SARIMAX(u, order=orden, seasonal_order=est, initial_variance=var)
    print(f"initial_variance={var:g}:", np.round(m.fit(disp=False).params[:2], 4))

print("\n==== c5-m9-08 · ¿el 1.0764 es un óptimo distinto o una parada temprana? ====")
mod = sm.tsa.SARIMAX(ap, exog=X, order=orden, seasonal_order=est, simple_differencing=True)
for nombre, ini in (("por defecto", None), ("arranque en los coeficientes de R", [1.0840, 0.0290, -0.3337, -0.5206, fs.params[-1]])):
    for met in ("lbfgs", "bfgs", "nm", "powell"):
        r = mod.fit(start_params=ini, method=met, maxiter=5000, disp=False)
        print(f"{nombre:34s} {met:7s} params {np.round(r.params[:4], 4)} llf {r.llf:.4f}")
