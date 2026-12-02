"""R1 del capítulo 6 · comprobaciones de las correcciones que son de Python.

M1 y M7: el airline de statsmodels con el optimizador por defecto y con Nelder-Mead
(convergencia y cifras). M8: el ejemplo de Diebold-Mariano con h = 1 y h = 12, el
término común, y la tasa de rechazo con y sin diferencia. M6: qué hace de verdad
TimeSeriesSplit. Uso, desde la raíz del repo:
  MPLBACKEND=Agg python3 diagnostico/cap6/comprobaciones/r1_comprobaciones.py \
      > diagnostico/cap6/comprobaciones/r1_comprobaciones_py.out 2>&1
"""
import warnings
import numpy as np, pandas as pd, scipy, sklearn, statsmodels
from scipy import stats
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset
from sklearn.model_selection import TimeSeriesSplit

print("numpy", np.__version__, "| scipy", scipy.__version__, "| statsmodels", statsmodels.__version__,
      "| scikit-learn", sklearn.__version__, "| pandas", pd.__version__)
ap = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
y = pd.Series(ap, index=pd.date_range("1949-01-01", periods=len(ap), freq="MS"))


def rmse(a, b):
    return float(np.sqrt(np.mean((np.asarray(a) - np.asarray(b)) ** 2)))


def ajusta(serie, metodo):
    kw = {} if metodo is None else {"method": metodo, "maxiter": 2000}
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        warnings.simplefilter("ignore", RuntimeWarning)
        f = SARIMAX(np.log(serie), order=(0, 1, 1), seasonal_order=(0, 1, 1, 12)).fit(disp=False, **kw)
    return f, [x.category.__name__ for x in w]


print("\n== M1 · el airline con toda la serie y con 1949-1958 ==")
for metodo in (None, "nm"):
    f, wf = ajusta(y, metodo)
    g, wg = ajusta(y[:120], metodo)
    print(f"{str(metodo):5s} convergio {f.mle_retvals['converged']} / {g.mle_retvals['converged']}"
          f"  coef {np.round(f.params[:2].to_numpy(), 4)}"
          f"  RMSE residuales {rmse(y[13:], np.exp(f.fittedvalues)[13:]):.4f}"
          f"  RMSE pronostico {rmse(y[120:], np.exp(g.get_forecast(24).predicted_mean)):.4f}"
          f"  avisos {sorted(set(wf + wg))}")

print("\n== M7 · 61 origenes ==")
for metodo in (None, "nm"):
    E, conv, avisos = [], 0, []
    for T in range(72, 133):
        f, w = ajusta(ap[:T], metodo)
        conv += f.mle_retvals["converged"]; avisos += w
        E.append(ap[T:T + 12] - np.exp(f.get_forecast(12).predicted_mean))
    E = np.array(E)
    print(f"{str(metodo):5s} convergieron {conv} de {len(E)} | ConvergenceWarning: "
          f"{avisos.count('ConvergenceWarning')} | RMSE {np.sqrt(np.mean(E ** 2)):.4f}"
          f" | medio {np.mean(np.sqrt(np.mean(E ** 2, axis=1))):.4f}"
          f" | discrepancia con R 18.9154: {100 * abs(np.sqrt(np.mean(E ** 2)) / 18.9154 - 1):.4f} %")


print("\n== M8 · el ejemplo de Diebold-Mariano ==")


def dm_crudo(e1, e2, h=1, power=2):
    d = np.abs(e1) ** power - np.abs(e2) ** power
    n = len(d); dbar = d.mean()
    gam = [np.sum((d[:n - k] - dbar) * (d[k:] - dbar)) / n for k in range(h)]
    V = (gam[0] + 2 * np.sum(gam[1:])) / n
    with np.errstate(invalid="ignore"):
        dm = dbar / np.sqrt(V) * np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    return dm, 2 * stats.t.sf(abs(dm), df=n - 1), V


n = 61
rng = np.random.default_rng(2026)
comun = rng.normal(0, 20, n)
e1 = comun + rng.normal(0, 6, n)
e2 = comun + rng.normal(0, 6, n) + 3
for h in (1, 12):
    dm, p, V = dm_crudo(e1, e2, h)
    print(f"h = {h:2d}: DM = {dm:.4f}  p = {p:.4f}")
print(f"var(d) con el termino comun {np.var(e1 ** 2 - e2 ** 2):.1f} | sin el "
      f"{np.var((e1 - comun) ** 2 - (e2 - comun) ** 2):.1f}")
print(f"RMSE {rmse(e1, 0):.4f} / {rmse(e2, 0):.4f}")
nan12 = sum(np.isnan(dm_crudo(*(lambda r, c: (c + r.normal(0, 6, n), c + r.normal(0, 6, n) + 3))(
    np.random.default_rng(s), np.random.default_rng(s).normal(0, 20, n)), 12)[0]) for s in range(200))
print("con h = 12, semillas 0..199 con varianza negativa (DM = nan):", nan12)
for sesgo in (3, 0):
    rech = 0
    for s in range(2000):
        r = np.random.default_rng(s)
        c = r.normal(0, 20, n)
        rech += dm_crudo(c + r.normal(0, 6, n), c + r.normal(0, 6, n) + sesgo, 1)[1] < 0.05
    print(f"h = 1, sesgo {sesgo}: rechaza en {rech} de 2000 ({rech / 2000:.4f})")

print("\n== M6 · TimeSeriesSplit ==")
X = np.arange(144)
for kw in ({}, {"test_size": 12}, {"test_size": 12, "max_train_size": 72}):
    tss = TimeSeriesSplit(n_splits=5, **kw)
    print(kw, [(len(a), int(a[0]), int(a[-1]), len(b), int(b[0]), int(b[-1])) for a, b in tss.split(X)])
