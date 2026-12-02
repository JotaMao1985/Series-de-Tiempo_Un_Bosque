import numpy as np, json
from statsmodels.tsa.arima.model import ARIMA

nilo = np.asarray(json.load(open("salidas/datos_series.json"))["nilo"]["valores"],
                  dtype=float)

def arima111(tr, h):
    return ARIMA(tr, order=(1, 1, 1)).fit().forecast(h)

def naive(tr, h):   return np.repeat(tr[-1], h)
def media(tr, h):   return np.repeat(tr.mean(), h)
def deriva(tr, h):
    return tr[-1] + np.arange(1, h + 1) * (tr[-1] - tr[0]) / (len(tr) - 1)

metodos = {"arima111": arima111, "naive": naive, "media": media, "deriva": deriva}

# (a) una particion: entrenamiento hasta 1950, prueba 20 anos
tr, te = nilo[:80], nilo[80:]
una = {k: float(np.sqrt(np.mean((te - np.asarray(f(tr, 20), dtype=float)) ** 2)))
       for k, f in metodos.items()}
print({k: round(v, 4) for k, v in sorted(una.items(), key=lambda z: z[1])})
#> {'deriva': 122.2814, 'naive': 123.0624, 'arima111': 125.062, 'media': 133.3132}

# (b) 36 origenes con h = 5
def movil_rmse(f, T0=60, h=5):
    e = [nilo[T:T + h] - np.asarray(f(nilo[:T], h), dtype=float)
         for T in range(T0, len(nilo) - h + 1)]
    return float(np.sqrt(np.mean(np.array(e) ** 2)))

movil = {k: movil_rmse(f) for k, f in metodos.items()}
print({k: round(v, 4) for k, v in sorted(movil.items(), key=lambda z: z[1])})
#> {'arima111': 121.3307, 'media': 132.5134, 'naive': 157.6873, 'deriva': 161.27}

# Diebold-Mariano a mano: statsmodels no lo trae. Las dos normalizaciones
# son lo que hay que acertar: la autocovarianza divide entre n y NO entre
# n - k, y encima va la correccion de Harvey-Leybourne-Newbold.
from scipy import stats

def errores(f, T0=60, h=5):
    return np.array([nilo[T:T + h] - np.asarray(f(nilo[:T], h), dtype=float)
                     for T in range(T0, len(nilo) - h + 1)])

def dm(ea, eb, h):
    d = ea ** 2 - eb ** 2; n = len(d); dbar = d.mean()
    g = [np.sum((d[k:] - dbar) * (d[:n - k] - dbar)) / n for k in range(h)]
    est = dbar / np.sqrt((g[0] + 2 * sum(g[1:])) / n)
    est *= np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    return 2 * stats.t.cdf(-abs(est), df=n - 1)

ea, eb = errores(arima111), errores(deriva)
print([round(float(dm(ea[:, h - 1], eb[:, h - 1], h)), 4) for h in (1, 3, 5)])
#> [0.0176, 0.0279, 0.0013]
# R da 0.0278 en el segundo: la diferencia esta en el ajuste del ARIMA, no
# en la prueba. Con la autocovarianza dividida entre n - k, h = 5 daria
# 0.0011 en vez de 0.0013.

# El veredicto se invierte con el mismo codigo y los mismos datos.
print("deriva: puesto", 1, "->", 4)
#> deriva: puesto 1 -> 4