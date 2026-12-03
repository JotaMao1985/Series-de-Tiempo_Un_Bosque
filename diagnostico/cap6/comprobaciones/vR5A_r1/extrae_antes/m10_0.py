import numpy as np, pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset

oro = get_rdataset("gold", "forecast").data["value"]
print(len(oro), int(oro.isna().sum()))
#> 1108 34
y = oro.interpolate(method="linear").to_numpy()      # lo mismo que na.interp() aqui

n, h = len(y), 5
T0 = n - h - 59
def arima011(tr):
    f = SARIMAX(tr, order=(0, 1, 1)).fit(disp=False)
    assert f.mle_retvals["converged"]
    return f.forecast(h)
metodos = {
    "naive":  lambda tr: np.repeat(tr[-1], h),
    "deriva": lambda tr: tr[-1] + np.arange(1, h + 1) * (tr[-1] - tr[0]) / (len(tr) - 1),
    "media":  lambda tr: np.repeat(tr.mean(), h),
    "arima":  arima011,
}
E = {k: np.array([y[T:T + h] - f(y[:T]) for T in range(T0, n - h + 1)]) for k, f in metodos.items()}
Q = np.mean(np.abs(np.diff(y[:T0])))
for k, e in E.items():
    print(f"{k:6s} RMSE {np.sqrt(np.mean(e ** 2)):.3f}  MASE {np.mean(np.abs(e)) / Q:.3f}")
#> naive  RMSE 5.161  MASE 1.296
#> deriva RMSE 5.249  MASE 1.317
#> media  RMSE 8.025  MASE 2.073
#> arima  RMSE 5.215  MASE 1.330