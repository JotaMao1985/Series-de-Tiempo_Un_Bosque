"""Lector D · R4 del capítulo 5 · comprobaciones en Python (statsmodels 0.14.6), módulos 8 y 9.
python3 comprobaciones_D.py   (con MPLBACKEND=Agg si hiciera falta)"""
import warnings, datetime as dt
import numpy as np, pandas as pd, statsmodels, statsmodels.api as sm
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.stattools import kpss
RAIZ = "."
print("statsmodels", statsmodels.__version__, "numpy", np.__version__)

print("\n== 1. KPSS de statsmodels sobre USAccDeaths (M8: 0.8672, 0.0713, valor crítico 0.463)")
uad = sm.datasets.get_rdataset("USAccDeaths").data["value"].values.astype(float)
def dif(x, d, D, m=12):
    for _ in range(D): x = x[m:] - x[:-m]
    for _ in range(d): x = np.diff(x)
    return x
for nombre, x in [("crudo", dif(uad, 0, 0)), ("D=1", dif(uad, 0, 1)), ("d=1, D=1", dif(uad, 1, 1))]:
    s, p, l, cv = kpss(x, regression="c", nlags=4)
    print(f"  KPSS {nombre:9s} estadístico {s:.4f}  valores críticos {cv}")

print("\n== 2. SARIMAX en USAccDeaths: con y sin simple_differencing (comentario del M8)")
su = pd.Series(uad, index=pd.date_range("1973-01", periods=len(uad), freq="MS"))
for sd in (True, False):
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        f = SARIMAX(su, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12), trend="n", simple_differencing=sd).fit(disp=False)
    print(f"  simple_differencing={sd}: nobs={f.nobs}  ma={f.params['ma.L1']:.4f}  sma={f.params['ma.S.L12']:.4f}  "
          f"convergió={f.mle_retvals['converged']}  avisos={[x.category.__name__ for x in w]}")
d = f.params["ma.L1"] - (-0.4303)
print("  diferencia de θ̂ sin la opción respecto a R (-0.4303):", round(d, 4))

print("\n== 3. SARIMAX con exog en log(AirPassengers): ¿es la regresión con errores SARIMA? (M9)")
ap = np.log(sm.datasets.get_rdataset("AirPassengers").data["value"].values.astype(float))
idx = pd.date_range("1949-01", periods=len(ap), freq="MS")
s = pd.Series(ap, index=idx)
dias = idx.days_in_month.values.astype(float)
def pascua(anio):
    a, b, c = anio % 19, anio // 100, anio % 100
    d, e = b // 4, b % 4
    f, g = (b + 8) // 25, (b - ((b + 8) // 25) + 1) // 3
    h = (19*a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2*e + 2*i - h - k) % 7
    m = (a + 11*h + 22*l) // 451
    return ((h + l - 7*m + 114) // 31, ((h + l - 7*m + 114) % 31) + 1)
es_pascua = np.array([1.0 if pascua(t.year)[0] == t.month else 0.0 for t in idx])
X = np.column_stack([np.log(dias), es_pascua])
mod = SARIMAX(s, exog=X, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12), trend="n", simple_differencing=True)
f2 = mod.fit(disp=False, method="bfgs", maxiter=1000)
print("  con simple_differencing=True: nobs =", f2.nobs, " cov_type por defecto:", f2.cov_type)
print("  nombres de los parámetros:", list(f2.params.index))
print("  coef:", f2.params.round(4).values, " e.e. (cov_type por defecto):", f2.bse.round(4).values)
f2h = mod.fit(disp=False, method="bfgs", maxiter=1000, cov_type="approx")
print("  e.e. con hessiana numérica:", f2h.bse.round(4).values, " t(β=1) x1:", round(float((f2h.params['x1'] - 1) / f2h.bse['x1']), 4))
modn = SARIMAX(s, exog=X, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12), trend="n")
fn = modn.fit(disp=False, method="bfgs", maxiter=1000)
print("  sin simple_differencing: nobs =", fn.nobs, " coef:", fn.params.round(4).values, " nobs_diffuse =", fn.nobs_diffuse)
print("  sin simple_differencing: estados =", modn.k_states, "· de ellos, de diferenciación:", modn._k_states_diff,
      "· varianza de la inicialización aproximadamente difusa:", modn.ssm.initialization.approximate_diffuse_variance,
      "· loglikelihood_burn:", modn.loglikelihood_burn)
print("  longitud de exog y de la serie:", len(modn.exog), len(s))

print("\n== 4. ¿SARIMAX(exog, d=D=1, simple_differencing=True) = regresión de la serie diferenciada sobre los regresores diferenciados con errores SARMA?")
yd = dif(ap, 1, 1)
Xd = np.column_stack([dif(X[:, j], 1, 1) for j in range(2)])
mod_d = SARIMAX(yd, exog=Xd, order=(0, 0, 1), seasonal_order=(0, 0, 1, 12), trend="n")
fd = mod_d.fit(disp=False, method="bfgs", maxiter=1000)
print("  SARIMAX sobre datos diferenciados explícitos:", np.round(np.asarray(fd.params), 4), " nobs =", fd.nobs)
print("  diferencia máxima con simple_differencing=True:", round(float(np.max(np.abs(np.asarray(fd.params) - np.asarray(f2.params)))), 6))

print("\n== 5. Pascua: ¿el algoritmo del bloque da el Domingo de Pascua gregoriano? (contraste con dateutil.easter)")
from dateutil.easter import easter, EASTER_WESTERN
malos = [y for y in range(1583, 2300) if dt.date(y, *pascua(y)) != easter(y, EASTER_WESTERN)]
print("  años 1583-2299 donde el algoritmo difiere de dateutil.easter(EASTER_WESTERN):", malos)
print("  1949-1960:", [dt.date(y, *pascua(y)).isoformat() for y in range(1949, 1961)])
print("  caen en domingo (1583-2299):", all(dt.date(y, *pascua(y)).weekday() == 6 for y in range(1583, 2300)))

print("\n== 6. TRM: el ajuste forzado de Python (M8)")
st_ = pd.read_csv(RAIZ + "/Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")["trm"]
st_.index = pd.date_range("2015-01", periods=len(st_), freq="MS")
g = SARIMAX(st_, order=(0, 1, 0), seasonal_order=(1, 0, 0, 12), trend="n", simple_differencing=True).fit(disp=False)
print("  Φ̂ =", round(g.params["ar.S.L12"], 4), " t =", round(g.tvalues["ar.S.L12"], 3), " convergió:", g.mle_retvals["converged"])

print("\n== 7. ¿Por qué se mueve θ̂ en USAccDeaths sin simple_differencing? Se agranda la varianza del prior difuso")
for v in (1e6, 1e8, 1e10, 1e12):
    m = SARIMAX(su, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12), trend="n")
    m.initialize_default(approximate_diffuse_variance=v)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        r = m.fit(disp=False)
    print(f"  approximate_diffuse_variance={v:.0e}: ma={r.params['ma.L1']:.4f}  sma={r.params['ma.S.L12']:.4f}  convergió={r.mle_retvals['converged']}")
