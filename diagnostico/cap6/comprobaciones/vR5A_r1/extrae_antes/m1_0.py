import numpy as np, pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset

gas = get_rdataset("gas", "forecast").data["value"].to_numpy(dtype=float)
y = pd.Series(gas, index=pd.date_range("1956-01-01", periods=len(gas), freq="MS"))
print(len(y), y.index[0].strftime("%Y-%m"), y.index[-1].strftime("%Y-%m"))
#> 476 1956-01 1995-08

def airline(serie):
    return SARIMAX(np.log(serie), order=(0, 1, 1), seasonal_order=(0, 1, 1, 12)).fit(
        disp=False, method="nm", maxiter=4000)

def rmse(e):
    return float(np.sqrt(np.mean(np.asarray(e) ** 2)))

print("origen convergio residual pronostico razon")
#> origen convergio residual pronostico razon
for a in (1985, 1989, 1993):
    tr = y[: f"{a}-12"]
    te = y[f"{a + 1}-01": f"{a + 1}-12"]
    f = airline(tr)
    # los 13 primeros (d + D*m) son el arranque del filtro: fuera
    res = rmse((tr - np.exp(f.fittedvalues))[13:])
    pro = rmse(te - np.exp(f.get_forecast(12).predicted_mean))
    print(a, f.mle_retvals["converged"], round(res, 2), round(pro, 2), round(pro / res, 2))
#> 1985 True 918.62 1165.73 1.27
#> 1989 True 1150.34 6016.37 5.23
#> 1993 True 1478.06 2670.17 1.81