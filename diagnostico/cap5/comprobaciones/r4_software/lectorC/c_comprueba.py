# Lector C · R4 del capítulo 5 · comprobaciones de statsmodels (0.14.6). Sin literales de cita.
import warnings
import numpy as np, pandas as pd, statsmodels, statsmodels.api as sm
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.stats.diagnostic import acorr_ljungbox
warnings.simplefilter("ignore")
print("statsmodels", statsmodels.__version__, "numpy", np.__version__)

ap = np.log(sm.datasets.get_rdataset("AirPassengers").data["value"].values)
s = pd.Series(ap, index=pd.date_range("1949-01", periods=len(ap), freq="MS"))
usa = sm.datasets.get_rdataset("USAccDeaths").data
print("USAccDeaths: columnas", list(usa.columns), "n", len(usa))
u = pd.Series(usa["value"].values.astype(float), index=pd.date_range("1973-01", periods=len(usa), freq="MS"))

def ajusta(y, orden, est, sd, method="bfgs"):
    m = SARIMAX(y, order=orden, seasonal_order=est, trend="n", simple_differencing=sd)
    kw = {} if method is None else {"method": method, "maxiter": 1000}
    f = m.fit(disp=False, **kw)
    return m, f

print("\n== [m6-10] simple_differencing = False/True: nobs, burn, llf, aic, bic")
for sd in (False, True):
    m, f = ajusta(s, (0,1,1), (0,1,1,12), sd)
    print(f"simple_differencing={sd!s:5}  nobs={int(f.nobs)}  nobs_effective={getattr(f, 'nobs_effective', None)}  "
          f"loglikelihood_burn={m.loglikelihood_burn}  nobs_diffuse={getattr(f, 'nobs_diffuse', None)}  "
          f"ma1={f.params['ma.L1']:+.4f} sma1={f.params['ma.S.L12']:+.4f}  llf={f.llf:.4f}  aic={f.aic:.3f}  bic={f.bic:.3f}  "
          f"sigma2={f.params['sigma2']:.6f}")
m, f = ajusta(s, (0,1,1), (0,1,1,12), False)
ini = m.ssm.initialization
print("tipo de inicialización del espacio de estados (por defecto):", getattr(ini, "initialization_type", None),
      "| enforce_stationarity:", m.enforce_stationarity, "| estados:", m.k_states, "| k_diff (estados de diferenciación):", m._k_diff if hasattr(m, "_k_diff") else None)
try:
    print("bloques de la inicialización:", {k: v for k, v in ini.blocks.items()} if hasattr(ini, "blocks") else None)
except Exception as e:
    print("bloques:", e)

print("\n== [m6-10] los AIC/BIC con nobs = 144 para distintos (d, D): ¿comparables?")
for (d, D) in [(1,1), (1,0), (0,1), (1,2)]:
    mm, ff = ajusta(s, (0,d,1), (0,D,1,12), False)
    print(f"(0,{d},1)(0,{D},1)[12]  nobs={int(ff.nobs)}  burn={mm.loglikelihood_burn}  llf={ff.llf:.3f}  aic={ff.aic:.3f}  bic={ff.bic:.3f}  nobs_effective={getattr(ff, 'nobs_effective', None)}")

print("\n== [m6-10] optimizador por defecto: ¿converge?")
m0 = SARIMAX(s, order=(0,1,1), seasonal_order=(0,1,1,12), trend="n")
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    f0 = m0.fit(disp=False)
    print("método por defecto: converged =", f0.mle_retvals.get("converged"), "| avisos:", [str(x.message)[:90] for x in w])
f1 = m0.fit(disp=False, method="bfgs", maxiter=1000)
print("bfgs: converged =", f1.mle_retvals.get("converged"))
print("por defecto  ma1, sma1 =", np.round(f0.params[["ma.L1", "ma.S.L12"]].values, 4), " llf =", round(f0.llf, 4))
print("bfgs         ma1, sma1 =", np.round(f1.params[["ma.L1", "ma.S.L12"]].values, 4), " llf =", round(f1.llf, 4))

print("\n== [m6-12] USAccDeaths: coeficientes con y sin simple_differencing")
for sd in (False, True):
    m, f = ajusta(u, (0,1,1), (0,1,1,12), sd)
    print(f"simple_differencing={sd!s:5}  nobs={int(f.nobs)}  ma1={f.params['ma.L1']:+.4f} sma1={f.params['ma.S.L12']:+.4f}  llf={f.llf:.4f}  converged={f.mle_retvals['converged']}")

print("\n== [m6-12] USAccDeaths, simple_differencing = False: varios optimizadores y puntos de partida")
m = SARIMAX(u, order=(0,1,1), seasonal_order=(0,1,1,12), trend="n")
rng = np.random.default_rng(1)
filas = []
for meth in ("lbfgs", "bfgs", "nm", "powell", "cg"):
    for start in ([-0.1, -0.1, 1e4], [-0.9, -0.9, 1e5], [0.5, 0.5, 1e6], None):
        try:
            f = m.fit(start_params=start, method=meth, maxiter=3000, disp=False) if start is not None else m.fit(method=meth, maxiter=3000, disp=False)
            filas.append((meth, start, round(f.params["ma.L1"], 4), round(f.params["ma.S.L12"], 4), round(f.llf, 4), f.mle_retvals.get("converged")))
        except Exception as e:
            filas.append((meth, start, "error", str(e)[:40], None, None))
for fl in filas: print(fl)
print("llf máximo:", max(x[4] for x in filas if x[4] is not None))
conv = [x for x in filas if x[5] is True]
print("coef ma1 entre los ajustes convergidos: mín", min(x[2] for x in conv), "máx", max(x[2] for x in conv), " (n =", len(conv), ")")

print("\n== [m6-10] log(AP): R da -0.4018 y -0.5569; diferencia entre statsmodels default y simple (4.º decimal)")
_, fa = ajusta(s, (0,1,1), (0,1,1,12), False); _, fb = ajusta(s, (0,1,1), (0,1,1,12), True)
print("diferencias absolutas ma1, sma1:", abs(fa.params["ma.L1"] - fb.params["ma.L1"]), abs(fa.params["ma.S.L12"] - fb.params["ma.S.L12"]))
print("simple vs R (-0.401828, -0.556945):", round(fb.params["ma.L1"], 6), round(fb.params["ma.S.L12"], 6))

print("\n== [m7-17] get_forecast con simple_differencing = True y por defecto")
_, mal = ajusta(s, (0,1,1), (0,1,1,12), True)
print("simple_differencing=True: pronóstico a 24 meses =", round(float(mal.get_forecast(steps=24).predicted_mean.iloc[-1]), 4),
      "| primeros 3:", np.round(mal.get_forecast(steps=3).predicted_mean.values, 4))
_, ok = ajusta(s, (0,1,1), (0,1,1,12), False)
fc = ok.get_forecast(steps=24)
print("por defecto: pronóstico a 24 meses =", round(float(fc.predicted_mean.iloc[-1]), 4), " exp =", round(float(np.exp(fc.predicted_mean.iloc[-1])), 2))
print("último valor observado (log):", round(ap[-1], 4))
print("un paso, y h=24 del modelo simple_differencing: índice de fechas", mal.get_forecast(steps=2).predicted_mean.index[:2].tolist())

print("\n== [m7-18] sigma2, intervalo y media de statsmodels")
ci = fc.conf_int(alpha=0.05)
print("sigma2 =", round(ok.params["sigma2"], 6))
print("exp(media, lo95, hi95) =", np.round(np.exp([fc.predicted_mean.iloc[-1], ci.iloc[-1, 0], ci.iloc[-1, 1]]), 2))
sig = (ci.iloc[-1, 1] - fc.predicted_mean.iloc[-1]) / 1.959964
print("exp(mu + sigma_h^2/2) =", round(float(np.exp(fc.predicted_mean.iloc[-1] + sig**2 / 2)), 2))
R = np.array([399.66, 690.85]); P = np.exp(ci.iloc[-1].values)
print("anchura del intervalo: statsmodels", round(P[1] - P[0], 2), " R", round(R[1] - R[0], 2), " cociente", round((P[1] - P[0]) / (R[1] - R[0]), 4))
print("cociente de sigma: raíz(0.001348/0.001371) =", round(np.sqrt(0.001348 / 0.001371), 4))
print("sigma2 de R = ssq/(131-2) frente a MLE ssq/131:", round(0.001371 * 129 / 131, 6))

print("\n== [m6-11] residuales y Ljung-Box")
res = ok.resid
print("primeros 13 residuales de statsmodels (valores):", np.round(res.values[:13], 4))
print("máximo absoluto de los 12 primeros:", round(float(np.abs(res.values[:12]).max()), 4), " el 13.º:", round(float(res.values[12]), 4))
print("LB(24) con todos:", round(float(acorr_ljungbox(res, lags=[24], model_df=2)["lb_pvalue"].iloc[0]), 4),
      " sin los 13 primeros:", round(float(acorr_ljungbox(res.values[13:], lags=[24], model_df=2)["lb_pvalue"].iloc[0]), 4))
print("desviación típica de los residuales 14..144:", round(float(res.values[13:].std(ddof=1)), 4))

print("\n== [m7] arma_acf del airline ajustado (valores del bloque)")
from statsmodels.tsa.arima_process import arma_acf
th, TH = -0.4018, -0.5569
ma = np.zeros(14); ma[0] = 1; ma[1] = th; ma[12] = TH; ma[13] = th * TH
r = arma_acf(np.r_[1.0], ma, lags=14)[1:]
print(np.round(r[[0, 10, 11, 12]], 4), round(float(r[0] * r[11]), 4))
