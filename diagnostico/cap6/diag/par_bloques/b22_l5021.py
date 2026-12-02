import numpy as np
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset

nilo = get_rdataset("Nile").data["value"].to_numpy(dtype=float)

# El equivalente del fallo 2 en Python es PEOR, porque el n efectivo no baja:
# statsmodels informa el mismo nobs para todo d, asi que la tabla de AIC
# parece comparable cuando no lo es.
for d in (0, 1, 2):
    f = SARIMAX(nilo, order=(1, d, 1)).fit(disp=False)
    print(f"d={d}  nobs={f.nobs}  AIC={f.aic:10.4f}")
#> d=0  nobs=100  AIC= 1287.6382
#> d=1  nobs=100  AIC= 1267.2187
#> d=2  nobs=100  AIC= 1276.8122

# En R el nobs baja a 100, 99 y 98 y el problema salta a la vista; aqui hay
# que saberlo. Con simple_differencing=True si lo descuenta:
for d in (0, 1, 2):
    f = SARIMAX(nilo, order=(1, d, 1), simple_differencing=True).fit(disp=False)
    print(f"d={d}  nobs={f.nobs}")
#> d=0  nobs=100
#> d=1  nobs=99
#> d=2  nobs=98

# Regla practica, valida en los dos lenguajes: antes de leer una tabla de
# AIC/AICc/BIC, comprobar que la columna del numero de observaciones es
# constante. Si no lo es, la tabla no se puede ordenar.