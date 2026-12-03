import numpy as np, pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.datasets import get_rdataset

av = get_rdataset("aus_vehicle_sales", "fpp3").data
x = av[av["Type"] == "Other"].copy()
x["Month"] = pd.to_datetime(x["Month"], format="%Y %b")
x = x.sort_values("Month")
y, mes = x["Count"].to_numpy(dtype=float), x["Month"].dt.month.to_numpy()
n, h, m = len(y), 12, 12
T0 = n - h - 59

def snaive(T, nivel):                    # el intervalo de snaive() de forecast
    tr = y[:T]
    res = tr[m:] - tr[:-m]
    se = np.sqrt(np.mean(res ** 2) * (np.arange(h) // m + 1))
    p = np.array([tr[T - m + (i % m)] for i in range(h)])
    z = stats.norm.ppf(0.5 + nivel / 200)
    return p, p - z * se, p + z * se

def regresion(T, nivel):                      # tendencia + mes, intervalo de prediccion t
    D = lambda i: np.column_stack([np.ones(len(i)), i, (mes[i][:, None] == np.arange(2, 13))]).astype(float)
    tr, fu = np.arange(T), np.arange(T, T + h)
    pr = sm.OLS(y[tr], D(tr)).fit().get_prediction(D(fu)).summary_frame(alpha=1 - nivel / 100)
    return pr["mean"].to_numpy(), pr["obs_ci_lower"].to_numpy(), pr["obs_ci_upper"].to_numpy()

def winkler(r, l, u, a):
    return (u - l) + (2 / a) * ((l - r) * (r < l) + (r - u) * (r > u))

for nombre, f in (("snaive", snaive), ("regresion", regresion)):
    filas = []
    for T in range(T0, n - h + 1):
        real = y[T:T + h]
        _, l8, u8 = f(T, 80)
        p, l9, u9 = f(T, 95)
        filas.append([np.mean((real >= l8) & (real <= u8)), np.mean((real >= l9) & (real <= u9)),
                      np.mean(u9 - l9), np.mean(winkler(real, l9, u9, 0.05)), np.mean(real - p)])
    c = np.mean(filas, axis=0) * [100, 100, 1, 1, 1]
    print(nombre, np.round(c, 1))
#> snaive [  74.2   94.2 7198.2 9130.8  775.3]
#> regresion [  73.5   97.1 6234.6 7088.6 -703.2]