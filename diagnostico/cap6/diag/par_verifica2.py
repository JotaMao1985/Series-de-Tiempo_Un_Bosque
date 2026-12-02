# Bloque l. 4830 (Nilo, Python): el comentario "con la autocovarianza dividida entre n - k, h = 5 daria 0.0011"
# y la convergencia de statsmodels ARIMA(1,1,1) en los 36 origenes.
import warnings, numpy as np
from scipy import stats
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.datasets import get_rdataset
nilo = get_rdataset("Nile").data["value"].to_numpy(dtype=float)
avisos = 0
def arima111(tr, h):
    global avisos
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        f = ARIMA(tr, order=(1, 1, 1)).fit()
    avisos += sum("onverg" in str(x.message) for x in w)
    return f.forecast(h)
def deriva(tr, h): return tr[-1] + np.arange(1, h + 1) * (tr[-1] - tr[0]) / (len(tr) - 1)
def errores(f, T0=60, h=5):
    return np.array([nilo[T:T + h] - np.asarray(f(nilo[:T], h), dtype=float) for T in range(T0, len(nilo) - h + 1)])
def dm(ea, eb, h, entre_n=True):
    d = ea ** 2 - eb ** 2; n = len(d); dbar = d.mean()
    g = [np.sum((d[k:] - dbar) * (d[:n - k] - dbar)) / (n if entre_n else n - k) for k in range(h)]
    est = dbar / np.sqrt((g[0] + 2 * sum(g[1:])) / n) * np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    return 2 * stats.t.cdf(-abs(est), df=n - 1)
ea, eb = errores(arima111), errores(deriva)
print("avisos de convergencia en los 36 ajustes:", avisos)
print("p (divisor n)    :", [round(float(dm(ea[:, h - 1], eb[:, h - 1], h)), 4) for h in (1, 3, 5)])
print("p (divisor n - k):", [round(float(dm(ea[:, h - 1], eb[:, h - 1], h, False)), 4) for h in (1, 3, 5)])
