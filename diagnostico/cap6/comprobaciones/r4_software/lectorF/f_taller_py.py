# Lector F · comprueba los dos comentarios Python del bloque del taller (M11): nobs de SARIMAX con y sin
# simple_differencing sobre el Nilo, y que el valor por defecto de adf.test (R) es k = 5 con n = 144.
import warnings
import numpy as np
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset
import statsmodels
print("statsmodels", statsmodels.__version__)
nilo = get_rdataset("Nile").data["value"].to_numpy(dtype=float)
print("n =", len(nilo))
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    for d in (0, 1, 2):
        f = SARIMAX(nilo, order=(1, d, 1)).fit(disp=False)
        print(f"defecto  d={d} nobs={f.nobs} convergio={f.mle_retvals['converged']}")
    for d in (0, 1, 2):
        f = SARIMAX(nilo, order=(1, d, 1), simple_differencing=True).fit(disp=False)
        print(f"simple   d={d} nobs={f.nobs} convergio={f.mle_retvals['converged']}")
    print("avisos:", len(w))
