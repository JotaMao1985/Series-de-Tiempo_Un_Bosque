import numpy as np, pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset

ap = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
n, h, T0 = len(ap), 12, 72

# No hay equivalente de tsCV: el bucle se escribe a mano, y eso es bueno
# porque obliga a decidir explicitamente el primer origen y la ventana.
def origen_movil(y, h, T0, ventana=None):
    origenes = range(T0, len(y) - h + 1)
    E = np.full((len(list(origenes)), h), np.nan)
    for i, T in enumerate(range(T0, len(y) - h + 1)):
        desde = 0 if ventana is None else max(0, T - ventana)
        tr = y[desde:T]
        fit = SARIMAX(np.log(tr), order=(0, 1, 1),
                      seasonal_order=(0, 1, 1, 12)).fit(disp=False)
        E[i] = y[T:T + h] - np.exp(fit.get_forecast(h).predicted_mean)
    return E

E = origen_movil(ap, h, T0)
print("origenes:", E.shape[0], "| errores:", E.size)
#> origenes: 61 | errores: 732
print("RMSE global:", round(float(np.sqrt(np.mean(E ** 2))), 4))
#> RMSE global: 18.9165
print("RMSE medio de los origenes:",
      round(float(np.mean(np.sqrt(np.mean(E ** 2, axis=1)))), 4))
#> RMSE medio de los origenes: 16.8133
print("RMSE por h:", np.round(np.sqrt(np.mean(E ** 2, axis=0)), 4))
#> RMSE por h: [10.344  12.8043 16.3777 17.9986 18.3149 19.2904 20.209  20.5708
#>  20.7252 21.8935 21.7144 22.6142]

# R da 18.9154 y 16.8123: una diferencia del 0.006 %, pese a la
# inicializacion difusa del filtro de statsmodels que el Capitulo 5
# documento. Sobre 61 reajustes el efecto se diluye por completo.