import numpy as np, pandas as pd
from statsmodels.datasets import get_rdataset

ob = get_rdataset("aus_outbound", "fpp3").data
x = ob[(ob["Country"] == "Fiji") & (ob["Purpose"] == "Holiday")].copy()
x["Month"] = pd.to_datetime(x["Month"], format="%Y %b")
x = x.sort_values("Month")
y = np.log(x["Count"].to_numpy(dtype=float))
mes = x["Month"].dt.month.to_numpy()
n, h = len(y), 12
T0 = n - h - 35
print(n, T0)
#> 150 103

def diseno(idx):                     # tendencia + indicadoras de mes
    D = (mes[idx][:, None] == np.arange(2, 13)).astype(float)
    return np.column_stack([np.ones(len(idx)), idx, D])

def errores(w=None):
    E = []
    for T in range(T0, n - h + 1):               # T = origen, en la numeracion de R
        a = 0 if w is None else T - w
        tr, fu = np.arange(a, T), np.arange(T, T + h)
        beta = np.linalg.lstsq(diseno(tr), y[tr], rcond=None)[0]
        E.append(y[fu] - diseno(fu) @ beta)
    return np.array(E)

for nombre, e in (("expansiva", errores()), ("deslizante_48", errores(48))):
    r = lambda c: np.sqrt(np.mean(c ** 2))
    print(f"{nombre:14s} global {r(e):.4f}  h1 {r(e[:, 0]):.4f}  h6 {r(e[:, 5]):.4f}  h12 {r(e[:, 11]):.4f}")
#> expansiva      global 0.2483  h1 0.2041  h6 0.2394  h12 0.2891
#> deslizante_48  global 0.0894  h1 0.0743  h6 0.0856  h12 0.1034