"""Verificador A · R4 cap. 5: lo que c5-m6-12 dice de statsmodels (y el arranque
de los residuales del M1), repetido con guion propio.
python3 -I diagnostico/cap5/comprobaciones/v4A_software.py > .../v4A_software_py.out"""
import warnings
import numpy as np, pandas as pd, statsmodels, statsmodels.api as sm
from statsmodels.tsa.statespace.sarimax import SARIMAX
warnings.simplefilter("ignore")
print("statsmodels", statsmodels.__version__)


def serie(nombre, log=False):
    v = sm.datasets.get_rdataset(nombre).data["value"].values.astype(float)
    inicio = {"AirPassengers": "1949-01", "USAccDeaths": "1973-01"}[nombre]
    return pd.Series(np.log(v) if log else v, index=pd.date_range(inicio, periods=len(v), freq="MS"))


R = {"ap": (-0.4018, -0.5569), "uad": (-0.430270, -0.552792)}
for clave, y in (("ap", serie("AirPassengers", True)), ("uad", serie("USAccDeaths"))):
    for sd in (False, True):
        f = SARIMAX(y, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12), trend="n",
                    simple_differencing=sd).fit(disp=False, method="bfgs", maxiter=1000)
        th, TH = f.params["ma.L1"], f.params["ma.S.L12"]
        print(f"{clave} simple_differencing={sd!s:5}: nobs={int(f.nobs)} nobs_eff={getattr(f, 'nobs_effective', None)} "
              f"burn={f.loglikelihood_burn} theta={th:+.6f} Theta={TH:+.6f} llf={f.llf:.4f} "
              f"|dif R| = {abs(th - R[clave][0]):.6f}, {abs(TH - R[clave][1]):.6f}  converged={f.mle_retvals.get('converged')}")

# (d, D) distintos: nobs que informa statsmodels por defecto
y = serie("AirPassengers", True)
for o, so in (((0, 1, 1), (0, 0, 1, 12)), ((0, 1, 1), (0, 1, 1, 12)), ((0, 2, 1), (0, 1, 1, 12))):
    f = SARIMAX(y, order=o, seasonal_order=so, trend="n").fit(disp=False, method="bfgs", maxiter=1000)
    print("orden", o, so, "nobs", int(f.nobs), "nobs_effective", f.nobs_effective, "aic", round(f.aic, 2))

# USAccDeaths por defecto: mismo óptimo con otros optimizadores
y = serie("USAccDeaths")
for met in ("lbfgs", "bfgs", "nm", "powell"):
    f = SARIMAX(y, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12), trend="n").fit(disp=False, method=met, maxiter=5000)
    print(f"uad por defecto, {met:6}: theta={f.params['ma.L1']:+.4f} Theta={f.params['ma.S.L12']:+.4f} llf={f.llf:.4f}")
