import numpy as np, pandas as pd, statsmodels.api as sm, warnings
from statsmodels.tsa.statespace.sarimax import SARIMAX
warnings.simplefilter("ignore", RuntimeWarning)   # solo avisos de coma flotante de numpy

y = sm.datasets.get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
meses = pd.date_range("1949-01", periods=len(y), freq="MS")

def airline(k, h):
    """El airline sobre log(y) con los k primeros meses: mediana de h pasos."""
    s = pd.Series(np.log(y[:k]), index=meses[:k])
    modelo = dict(order=(0, 1, 1), seasonal_order=(0, 1, 1, 12), trend="n")
    # Se estima diferenciando, como R, y se pronostica con el modelo en niveles:
    # con simple_differencing=True, get_forecast() daria la serie diferenciada.
    est = SARIMAX(s, simple_differencing=True, **modelo).fit(disp=False, method="bfgs", maxiter=1000)
    f = SARIMAX(s, **modelo).filter(est.params)
    return np.exp(f.get_forecast(h).predicted_mean.to_numpy()), est.mle_retvals["converged"]

def naive_estacional(k, h):
    return y[k - 12 + np.arange(h) % 12]           # repite los ultimos 12 meses

# statsmodels no trae ets() ni la eleccion automatica de auto.arima: aqui van el
# SARIMA y el naive estacional; los otros cuatro metodos, en el bloque de R.

# --- 1. Una sola particion: entrenar con 120 meses, hasta 1958-12 -------------
obs = y[120:]
p_sar, ok = airline(120, 24)
print(ok)
#> True
for nombre, p in (("sarima", p_sar), ("snaive", naive_estacional(120, 24))):
    e = obs - p                                     # rmse, mae, mape y sesgo
    print(nombre, np.round([np.sqrt(np.mean(e**2)), np.mean(np.abs(e)),
                            100 * np.mean(np.abs(e / obs)), np.mean(e)], 2))
#> sarima [43.18 39.45  8.52 39.45]
#> snaive [76.99 71.25 15.52 71.25]

# --- 2. El crecimiento de los totales anuales ---------------------------------
tot = y.reshape(12, 12).sum(axis=1)               # una fila por anio, 1949-1960
print(np.round(100 * (tot[1:] / tot[:-1] - 1), 1))
#> [10.3 21.8 15.8 14.2  6.2 18.9 15.6 12.2  3.4 12.4 11.2]
print(np.round(100 * np.array([p_sar[:12].sum() / tot[9] - 1,      # 1959 frente a 1958
                               p_sar[12:].sum() / p_sar[:12].sum() - 1]), 1))
#> [4.7 6.9]

# --- 3. 61 origenes, h = 12: el SARIMA frente al naive estacional --------------
rmse = {"sarima": [], "snaive": []}
convergieron = 0
for k in range(72, 133):                          # de 1954-12 a 1959-12
    o = y[k:k + 12]
    p, ok = airline(k, 12)
    convergieron += ok
    rmse["sarima"].append(np.sqrt(np.mean((o - p) ** 2)))
    rmse["snaive"].append(np.sqrt(np.mean((o - naive_estacional(k, 12)) ** 2)))
r = {m: np.array(v) for m, v in rmse.items()}
print(len(r["sarima"]), convergieron)             # origenes y ajustes que convergieron
#> 61 61
print(np.round([r["sarima"].mean(), r["snaive"].mean()], 2),
      round(100 * np.mean(r["snaive"] < r["sarima"]), 1))
#> [16.81 41.24] 11.5