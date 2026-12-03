import numpy as np, pandas as pd
from scipy import stats
from statsmodels.datasets import get_rdataset

bi = get_rdataset("aus_births", "fpp3").data
x = bi[bi["State"] == "QLD"].copy()
x["Month"] = pd.to_datetime(x["Month"], format="%Y %b")
x = x.sort_values("Month")
y, mes = x["Births"].to_numpy(dtype=float), x["Month"].dt.month.to_numpy()
n, h, m = len(y), 12, 12
T0 = n - h - 59

def regresion(a, T):                                   # tendencia + mes, con las filas a..T-1
    D = lambda i: np.column_stack([np.ones(len(i)), i, (mes[i][:, None] == np.arange(2, 13))])
    tr, fu = np.arange(a, T), np.arange(T, T + h)
    return D(fu) @ np.linalg.lstsq(D(tr).astype(float), y[tr], rcond=None)[0]

E = {"snaive": [], "reg_ult60": []}
for T in range(T0, n - h + 1):
    real = y[T:T + h]
    E["snaive"].append(real - np.array([y[T - m + (i % m)] for i in range(h)]))
    E["reg_ult60"].append(real - regresion(T - 60, T))
E = {k: np.array(v) for k, v in E.items()}
print({k: round(float(np.sqrt(np.mean(e ** 2))), 1) for k, e in E.items()})
#> {'snaive': 202.7, 'reg_ult60': 186.1}

def dm_bartlett(e1, e2, h, power=2):              # dm.test(..., varestimator = "bartlett")
    d = np.abs(e1) ** power - np.abs(e2) ** power
    n, dc = len(d), d - d.mean()
    cov = np.array([np.sum(dc[: n - k] * dc[k:]) / n for k in range(h)])
    var = (cov[0] + 2 * np.sum((1 - np.arange(1, h) / h) * cov[1:])) / n
    est = d.mean() / np.sqrt(var) * np.sqrt((n + 1 - 2 * h + h / n * (h - 1)) / n)
    return 2 * stats.t.cdf(-abs(est), df=n - 1)

print([round(float(dm_bartlett(E["reg_ult60"][:, k - 1], E["snaive"][:, k - 1], k)), 4) for k in (1, 6, 12)])
#> [0.0009, 0.2661, 0.9803]