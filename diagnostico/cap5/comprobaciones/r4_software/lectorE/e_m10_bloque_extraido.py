import numpy as np, pandas as pd, statsmodels.api as sm, warnings
from statsmodels.tsa.deterministic import Fourier, DeterministicProcess
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.seasonal import STL
warnings.simplefilter("ignore", RuntimeWarning)   # solo avisos de coma flotante de numpy

ap = np.log(sm.datasets.get_rdataset("AirPassengers").data["value"].values)
s = pd.Series(ap, index=pd.date_range("1949-01", periods=len(ap), freq="MS"))

# Fourier: statsmodels los genera con DeterministicProcess. Fijamos los errores
# en ARIMA(0,1,4) para que la comparacion entre K sea limpia (statsmodels no
# trae auto.arima). Con las 50 iteraciones por defecto, tres de los seis
# ajustes no convergen; con 2000, todos (columna "conv").
for K in range(1, 7):
    dp = DeterministicProcess(s.index, constant=False,
                              additional_terms=[Fourier(12, order=K)])
    X = dp.in_sample()
    f = SARIMAX(s, exog=X, order=(0, 1, 4), trend="n").fit(disp=False, maxiter=2000)
    print(f"K={K}  terminos={X.shape[1]:2d}  conv={f.mle_retvals['converged']}  aic={f.aic:9.2f}")
#> K=1  terminos= 2  conv=True  aic=  -306.95
#> K=2  terminos= 4  conv=True  aic=  -389.88
#> K=3  terminos= 6  conv=True  aic=  -414.35
#> K=4  terminos= 8  conv=True  aic=  -470.59
#> K=5  terminos=10  conv=True  aic=  -502.38
#> K=6  terminos=12  conv=True  aic=  -501.62
# La verosimilitud es plana cerca del maximo: otro optimizador mueve algun K
# unas decimas, pero no el orden (K = 5 sigue primero).

# TRAMPA: con K = m/2, statsmodels emite 12 columnas y R solo 11. La de mas es
# el seno de frecuencia m/2, que es IDENTICAMENTE CERO: la matriz de diseno
# queda con rango 11 y una columna sobra.
X = DeterministicProcess(s.index, constant=False,
                         additional_terms=[Fourier(12, order=6)]).in_sample()
print(X.shape[1], np.linalg.matrix_rank(X.values),
      [c for c in X.columns if X[c].abs().max() < 1e-12])
#> 12 11 ['sin(6,12)']
# Hay que quitarla a mano: X = X.drop(columns="sin(6,12)")

# STL: aqui se descompone y se modela el resto a mano
res = STL(s, period=12, robust=False).fit()
desestacionalizada = s - res.seasonal
f = SARIMAX(desestacionalizada, order=(1, 1, 1), trend="t").fit(disp=False, maxiter=2000)
print(f.mle_retvals["converged"], round(f.aic, 2))
#> True -643.05
# Cuidado: este AIC no se compara con NINGUNO de los anteriores. Ni siquiera
# modela la misma serie: modela la desestacionalizada. Y el ARIMA de stlm() en
# R da un AIC de -543.24 (-542.95 es su AICc) porque stlm() estima el
# componente estacional de otra forma.