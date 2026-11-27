# Lector E · comprobaciones adicionales (statsmodels 0.14.6) de los comentarios del bloque de Python del M10
import warnings, importlib, numpy as np, pandas as pd, statsmodels, statsmodels.api as sm
warnings.simplefilter("ignore")
from statsmodels.tsa.deterministic import Fourier, DeterministicProcess
from statsmodels.tsa.statespace.sarimax import SARIMAX
print("statsmodels", statsmodels.__version__)
print("auto_arima en statsmodels.tsa:", any("auto_arima" in n for n in dir(statsmodels.tsa)),
      "| pmdarima instalado:", importlib.util.find_spec("pmdarima") is not None)
ap = np.log(sm.datasets.get_rdataset("AirPassengers").data["value"].values)
s = pd.Series(ap, index=pd.date_range("1949-01", periods=len(ap), freq="MS"))
conv50, conv2000 = [], []
for K in range(1, 7):
    dp = DeterministicProcess(s.index, constant=False, additional_terms=[Fourier(12, order=K)])
    X = dp.in_sample()
    f50 = SARIMAX(s, exog=X, order=(0, 1, 4), trend="n").fit(disp=False)            # maxiter por defecto
    f2k = SARIMAX(s, exog=X, order=(0, 1, 4), trend="n").fit(disp=False, maxiter=2000)
    conv50.append(bool(f50.mle_retvals["converged"])); conv2000.append(bool(f2k.mle_retvals["converged"]))
print("convergen con maxiter por defecto (K=1..6):", conv50, "-> no convergen:", conv50.count(False))
print("convergen con maxiter=2000 (K=1..6):", conv2000, "-> no convergen:", conv2000.count(False))
X = DeterministicProcess(s.index, constant=False, additional_terms=[Fourier(12, order=6)]).in_sample()
print("K=6: columnas", X.shape[1], "rango", np.linalg.matrix_rank(X.values),
      "columnas identicamente cero:", [c for c in X.columns if X[c].abs().max() < 1e-12])
