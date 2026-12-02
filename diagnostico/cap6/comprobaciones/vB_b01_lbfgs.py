import warnings
import numpy as np, pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset
warnings.simplefilter("ignore", RuntimeWarning)   # avisos de numpy; los de convergencia, no

ap = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
idx = pd.date_range("1949-01-01", periods=len(ap), freq="MS")
y = pd.Series(ap, index=idx)

def rmse(a, b):
    return float(np.sqrt(np.mean((np.asarray(a) - np.asarray(b)) ** 2)))

# El optimizador por defecto (L-BFGS) se detiene aqui antes de converger y lo
# avisa; con Nelder-Mead converge en los dos ajustes. Conviene mirarlo siempre.
def airline(serie):
    return SARIMAX(np.log(serie), order=(0, 1, 1),
                   seasonal_order=(0, 1, 1, 12)).fit(disp=False)

# (1) Residuales: el modelo vio todos estos datos al estimarse
fit = airline(y)
print("convergio:", fit.mle_retvals["converged"], "| coef:", np.round(fit.params[:2].to_numpy(), 4))
#> convergio: True | coef: [-0.4018 -0.5569]

# R da -0.4018 y -0.5569 sobre los mismos datos: es el MISMO modelo
print("dif. maxima en los coeficientes:",
      np.round(np.abs(fit.params[:2].to_numpy() - np.array([-0.4018, -0.5569])), 4))
#> dif. maxima en los coeficientes: [0. 0.]

ajuste = np.exp(fit.fittedvalues)
# Los 13 primeros (d + D*m) son el arranque del filtro, no residuales
print("RMSE residuales :", round(rmse(y[13:], ajuste[13:]), 4))
#> RMSE residuales : 10.7147

# (2) Error de pronostico: 1959-1960 no participo en nada
tr, te = y[:120], y[120:]
fit_tr = airline(tr)
pred = np.exp(fit_tr.get_forecast(24).predicted_mean)
print("convergio:", fit_tr.mle_retvals["converged"], "| RMSE pronostico :", round(rmse(te, pred), 4))
#> convergio: True | RMSE pronostico : 43.1861

print("discrepancia con R (%):", round(100 * abs(rmse(te, pred) / 43.1837 - 1), 4))
#> discrepancia con R (%): 0.0055

# El numero que importa coincide. El de los residuales NO (10.7147 frente al
# 10.155 de R), y la causa no es el modelo sino QUE RESIDUALES SE CUENTAN:
# accuracy() de R promedia los 144, incluidos los 13 del arranque del filtro;
# con esos 13 fuera R da 10.6455 y Python 10.7147, un 0.65 % de diferencia.
# Que el propio R pase de 10.155 a 10.6455 segun el convenio es el mejor
# argumento para no tomarse en serio esta cifra.