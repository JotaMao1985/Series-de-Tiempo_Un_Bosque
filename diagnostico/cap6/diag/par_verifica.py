# Comprobaciones en Python del cap. 6 (par academico): convergencia de SARIMAX en los bloques
# #2 (l. 2871) y #14 (l. 4136), y el termino comun del ejemplo de Diebold-Mariano (l. 4337).
import warnings, numpy as np, pandas as pd, statsmodels, scipy
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.datasets import get_rdataset
from statsmodels.tools.sm_exceptions import ConvergenceWarning
print("statsmodels", statsmodels.__version__, "| numpy", np.__version__, "| scipy", scipy.__version__, "| pandas", pd.__version__)
ap = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)

def ajusta(y, **kw):
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        f = SARIMAX(np.log(y), order=(0, 1, 1), seasonal_order=(0, 1, 1, 12)).fit(disp=False, **kw)
    aviso = any(issubclass(x.category, ConvergenceWarning) for x in w)
    return f, aviso

print("\n== Bloque l. 2871: airline con toda la serie")
f0, a0 = ajusta(ap)
print("defecto  coef", np.round(f0.params[:2], 5), "converged", f0.mle_retvals.get("converged"), "aviso", a0, "llf", round(f0.llf, 4))
f1, a1 = ajusta(ap, method="nm", maxiter=20000)
print("NM       coef", np.round(f1.params[:2], 5), "converged", f1.mle_retvals.get("converged"), "llf", round(f1.llf, 4))
f2, a2 = ajusta(ap, start_params=f1.params, maxiter=500)
print("L-BFGS desde NM coef", np.round(f2.params[:2], 5), "converged", f2.mle_retvals.get("converged"), "aviso", a2, "llf", round(f2.llf, 4))
for nombre, f in (("defecto", f0), ("convergido", f2)):
    aj = np.exp(f.fittedvalues)
    print(f"  {nombre}: |dif| con R (-0.4018, -0.5569):", np.round(np.abs(f.params[:2] - np.array([-0.4018, -0.5569])), 4),
          "| RMSE residuales 14..144:", round(float(np.sqrt(np.mean((ap[13:] - aj[13:]) ** 2))), 4))
for nombre, kw in (("defecto", {}), ("NM", {"method": "nm", "maxiter": 20000})):
    ft, at = ajusta(ap[:120], **kw)
    pred = np.exp(ft.get_forecast(24).predicted_mean)
    print(f"  entrenamiento 1949-58, {nombre}: converged {ft.mle_retvals.get('converged')} aviso {at} coef {np.round(ft.params[:2], 5)}"
          f" RMSE pronostico {np.sqrt(np.mean((ap[120:] - pred) ** 2)):.4f}")

print("\n== Bloque l. 4136: origen movil, 61 origenes")
E0, E1, sin_conv = [], [], []
for T in range(72, 133):
    f, a = ajusta(ap[:T])
    conv = f.mle_retvals.get("converged") and not a
    E0.append(ap[T:T + 12] - np.exp(f.get_forecast(12).predicted_mean))
    if not conv:
        sin_conv.append(T)
        g, _ = ajusta(ap[:T], method="nm", maxiter=20000)
        g, _ = ajusta(ap[:T], start_params=g.params, maxiter=500)
        f = g
    E1.append(ap[T:T + 12] - np.exp(f.get_forecast(12).predicted_mean))
E0, E1 = np.array(E0), np.array(E1)
print("origenes sin converger (aviso o converged=False):", len(sin_conv), sin_conv)
for nombre, E in (("tal cual", E0), ("reajustando los no convergidos", E1)):
    print(f"  {nombre}: RMSE global {np.sqrt(np.mean(E ** 2)):.4f} | medio de origenes {np.mean(np.sqrt(np.mean(E ** 2, axis=1))):.4f}")
    print("    por h:", np.round(np.sqrt(np.mean(E ** 2, axis=0)), 4))

print("\n== Ejemplo de Diebold-Mariano (l. 4355-4371): el termino comun con perdida cuadratica")
rng = np.random.default_rng(2026)
n = 61
comun = rng.normal(0, 20, n)
u1 = rng.normal(0, 6, n); u2 = rng.normal(0, 6, n)
e1 = comun + u1; e2 = comun + u2 + 3
d = e1 ** 2 - e2 ** 2
d_sin = u1 ** 2 - (u2 + 3) ** 2
print("var(d) con termino comun:", round(float(d.var()), 2), "| sin termino comun:", round(float(d_sin.var()), 2))
print("d = (e1 - e2)(e1 + e2): correlacion de d con el termino comun:", round(float(np.corrcoef(d, comun)[0, 1]), 4))
from scipy import stats
def dm_test(e1, e2, h=1, power=2):
    d = np.abs(e1) ** power - np.abs(e2) ** power
    n = len(d); dbar = d.mean()
    gam = [np.sum((d[:n - k] - dbar) * (d[k:] - dbar)) / n for k in range(h)]
    V = (gam[0] + 2 * np.sum(gam[1:])) / n
    dm = dbar / np.sqrt(V) * np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    return dm, 2 * stats.t.sf(abs(dm), df=n - 1), V
for h in (1, 12):
    dm, p, V = dm_test(e1, e2, h=h)
    dm2, p2, V2 = dm_test(u1, u2 + 3, h=h)
    print(f"h={h:2d}: con comun DM={dm:.4f} p={p:.4f} V={V:.3f} | sin comun DM={dm2:.4f} p={p2:.4f}")
# Varianza de largo plazo negativa con h grande: cuantas semillas la dan
neg = 0
for s in range(200):
    r = np.random.default_rng(s); c = r.normal(0, 20, n)
    _, _, V = dm_test(c + r.normal(0, 6, n), c + r.normal(0, 6, n) + 3, h=12)
    neg += V <= 0
print("semillas (de 200) con V <= 0 a h=12 en el dm_test de Python (que no lo trata):", neg)
