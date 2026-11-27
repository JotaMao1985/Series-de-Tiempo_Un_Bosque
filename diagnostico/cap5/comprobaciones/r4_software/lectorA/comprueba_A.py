"""comprueba_A.py · lector A, R4 «fuentes» del capítulo 5 (M1 y M2): lo que los bloques de Python dicen de statsmodels.
Sin literales de ninguna obra. Uso: python3 -I comprueba_A.py (la salida va a comprueba_A_py.out). statsmodels 0.14.6."""
import inspect, warnings
import numpy as np, pandas as pd, statsmodels, statsmodels.api as sm
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.arima_process import ArmaProcess
from statsmodels.graphics.tsaplots import plot_acf
warnings.simplefilter("ignore", RuntimeWarning)
print("statsmodels", statsmodels.__version__, "numpy", np.__version__)
ap = np.log(sm.datasets.get_rdataset("AirPassengers").data["value"].values)
s = pd.Series(ap, index=pd.date_range("1949-01", periods=len(ap), freq="MS"))

print("\n== M1: acf de statsmodels frente a los valores de R (0.9537 0.7619 0.5205 0.3193; banda 0.1633)")
acf = sm.tsa.acf(ap, nlags=36, fft=False)
print(np.round(acf[[1, 12, 24, 36]], 4), round(1.96 / np.sqrt(len(ap)), 4))
print("firma de plot_acf: lags =", inspect.signature(plot_acf).parameters["lags"].default,
      " · adjusted =", inspect.signature(plot_acf).parameters["adjusted"].default)
src = inspect.getsource(plot_acf)
print("   en el código de plot_acf, cuando lags es None el máximo es (min(int(10*log10(nobs)), nobs//2 - 1)):", "10 * np.log10" in src or "10*np.log10" in src)
print("   rezagos que dibuja con n = 144:", min(int(10 * np.log10(144)), 144 // 2 - 1))
print("   sm.tsa.acf: nlags por defecto con n = 144:", inspect.signature(sm.tsa.acf).parameters["nlags"].default,
      "→ el cuerpo usa min(int(10 * np.log10(nobs)), nobs - 1) =", min(int(10 * np.log10(144)), 143))

print("\n== M2: simple_differencing, nobs y sigma2")
for sd in (False, True):
    f = SARIMAX(s, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12), trend="n", simple_differencing=sd).fit(disp=False, method="bfgs", maxiter=1000)
    print(f"simple_differencing={sd!s:5s} convergió={f.mle_retvals['converged']} nobs={int(f.nobs)} "
          f"ma1={f.params['ma.L1']:+.4f} sma1={f.params['ma.S.L12']:+.4f} sigma2={f.params['sigma2']:.6f} llf={f.llf:.4f}")
th, Th, s2 = f.params["ma.L1"], f.params["ma.S.L12"], f.params["sigma2"]
print("gamma0 con el sigma2 de statsmodels:", round(s2 * (1 + th**2) * (1 + Th**2), 6))
d1 = np.diff(ap); w = d1[12:] - d1[:-12]
print("varianza muestral de la serie diferenciada (ddof=1):", round(w.var(ddof=1), 6), " n =", len(w))
print("SSR/n con n = 131 sobre los 131 valores finales de la serie diferenciada: no se calcula (el filtro de statsmodels da otros residuos)")

print("\n== M2: heladería con ArmaProcess")
phi, Phi = 0.6, 0.7
poli = np.convolve([1, -phi], np.r_[1, np.zeros(11), -Phi])
print("poli[[0, 1, 12, 13]]:", np.round(poli[[0, 1, 12, 13]], 2))
acf = ArmaProcess(poli, [1]).acf(14)
print("rho1, rho11, rho12, rho13, rho1*rho12:", np.round(acf[[1, 11, 12, 13]], 4), round(acf[1] * acf[12], 4))
ar = np.r_[1, -np.r_[phi, np.zeros(10), Phi, -phi * Phi]]
psi = ArmaProcess(ar, np.r_[1]).arma2ma(lags=20000)
print("phi = 0.9: psi_12 y phi^12 + Phi:", round(float(psi[12]), 5), round(0.9**12 + 0.7, 5), " (con phi = 0.6, Phi = 0.7)")
ar9 = np.r_[1, -np.r_[0.9, np.zeros(10), 0.7, -0.9 * 0.7]]
psi9 = ArmaProcess(ar9, np.r_[1]).arma2ma(lags=20000)
print("phi = 0.9: sum psi^2 y factorizada:", round(float((psi9**2).sum()), 3), round(1 / ((1 - 0.9**2) * (1 - 0.7**2)), 3), " · psi_12:", round(float(psi9[12]), 5), round(0.9**12 + 0.7, 5))

print("\n== M1: rezagos que dibuja plot_acf() con lags=None y n = 144")
from statsmodels.graphics.tsaplots import _prepare_data_corr_plot
lags, nlags, irregular = _prepare_data_corr_plot(ap, None, True)
print("nlags =", nlags, "· último rezago dibujado =", lags[-1])
