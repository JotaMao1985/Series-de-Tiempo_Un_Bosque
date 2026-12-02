# Verificador A: el bloque Python del M1 con Nelder-Mead, ¿converge y da lo anunciado?
import warnings, numpy as np
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset
warnings.simplefilter("ignore", RuntimeWarning)
y = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
def fit(s, **kw): return SARIMAX(np.log(s), order=(0,1,1), seasonal_order=(0,1,1,12)).fit(disp=False, **kw)
for kw in ({}, {"method": "nm", "maxiter": 2000}):
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        f = fit(y, **kw); ft = fit(y[:120], **kw)
    rm = lambda a, b: float(np.sqrt(np.mean((a-b)**2)))
    print(kw or "lbfgs", "| conv", f.mle_retvals["converged"], ft.mle_retvals["converged"],
          "| coef", np.round(np.asarray(f.params)[:2], 4),
          "| RMSE resid", round(rm(y[13:], np.exp(f.fittedvalues)[13:]), 4),
          "| RMSE pron", round(rm(y[120:], np.exp(ft.get_forecast(24).predicted_mean)), 4),
          "| avisos de convergencia:", sum("onverg" in str(x.message) for x in w))
