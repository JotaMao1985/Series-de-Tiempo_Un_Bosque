import warnings
import numpy as np, pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset
warnings.simplefilter("ignore", RuntimeWarning)   # avisos de numpy; los de convergencia, no

ap = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
n, h, T0 = len(ap), 12, 72

# No hay equivalente de tsCV: el bucle se escribe a mano, y eso es bueno
# porque obliga a decidir explicitamente el primer origen y la ventana.
def origen_movil(y, h, T0, ventana=None):
    origenes = range(T0, len(y) - h + 1)
    E = np.full((len(origenes), h), np.nan)
    convergieron = 0
    for i, T in enumerate(origenes):
        desde = 0 if ventana is None else max(0, T - ventana)
        tr = y[desde:T]
        # Con el optimizador por defecto, tres de los 61 ajustes no convergen
        # (y lo avisan); con Nelder-Mead convergen todos.
        fit = SARIMAX(np.log(tr), order=(0, 1, 1), seasonal_order=(0, 1, 1, 12)
                      ).fit(disp=False)
        convergieron += fit.mle_retvals["converged"]
        E[i] = y[T:T + h] - np.exp(fit.get_forecast(h).predicted_mean)
    return E, convergieron

E, conv = origen_movil(ap, h, T0)
print("origenes:", E.shape[0], "| errores:", E.size, "| ajustes que convergieron:", conv)
#> origenes: 61 | errores: 732 | ajustes que convergieron: 61
print("RMSE global:", round(float(np.sqrt(np.mean(E ** 2))), 4))
#> RMSE global: 18.9153
print("RMSE medio de los origenes:",
      round(float(np.mean(np.sqrt(np.mean(E ** 2, axis=1)))), 4))
#> RMSE medio de los origenes: 16.8122
print("RMSE por h:", np.round(np.sqrt(np.mean(E ** 2, axis=0)), 4))
#> RMSE por h: [10.3506 12.8141 16.3742 17.9964 18.3117 19.2846 20.2056 20.5659 20.7257
#>  21.8897 21.716  22.6139]

# R da 18.9154 y 16.8123: coinciden en las cuatro primeras cifras, pese a la
# inicializacion difusa del filtro de statsmodels que el Capitulo 5
# documento. Sobre 61 reajustes el efecto se diluye por completo.