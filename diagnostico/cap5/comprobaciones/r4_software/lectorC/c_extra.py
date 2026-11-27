# Lector C · complemento: tipo de inicialización por bloques y coincidencias a 4 decimales con R
import warnings
import numpy as np, pandas as pd, statsmodels.api as sm
from statsmodels.tsa.statespace.sarimax import SARIMAX
warnings.simplefilter("ignore")
ap = np.log(sm.datasets.get_rdataset("AirPassengers").data["value"].values)
s = pd.Series(ap, index=pd.date_range("1949-01", periods=len(ap), freq="MS"))
m = SARIMAX(s, order=(0,1,1), seasonal_order=(0,1,1,12), trend="n")
f = m.fit(disp=False, method="bfgs", maxiter=1000)
ini = m.ssm.initialization
for k, b in ini.blocks.items():
    print("bloque de", len(k), "estados:", b.initialization_type)
print("approximate_diffuse_variance usada:", ini.approximate_diffuse_variance)
usa = sm.datasets.get_rdataset("USAccDeaths").data
u = pd.Series(usa["value"].values.astype(float), index=pd.date_range("1973-01", periods=len(usa), freq="MS"))
for sd in (False, True):
    mm = SARIMAX(u, order=(0,1,1), seasonal_order=(0,1,1,12), trend="n", simple_differencing=sd)
    ff = mm.fit(disp=False, method="bfgs", maxiter=1000)
    print(f"USAccDeaths simple_differencing={sd}: ma1={ff.params['ma.L1']:.6f} sma1={ff.params['ma.S.L12']:.6f}")
