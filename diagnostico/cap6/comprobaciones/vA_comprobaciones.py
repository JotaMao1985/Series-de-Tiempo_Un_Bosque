# Verificador A · R1 del cap. 6 · comprobaciones en Python (código propio).
# Desde la raíz del worktree:
#   python3 diagnostico/cap6/comprobaciones/vA_comprobaciones.py > diagnostico/cap6/comprobaciones/vA_comprobaciones_py.out 2>&1
import warnings, subprocess, json, tempfile, os
import numpy as np
from scipy import stats
import sklearn
from sklearn.model_selection import TimeSeriesSplit

print("numpy", np.__version__, "| sklearn", sklearn.__version__)

# --- DM independiente: la fórmula de dm.test de R (acf, divisor n, HLN, t con n-1 gl)
def dm_ref(e1, e2, h=1):
    d = e1**2 - e2**2; n = len(d); db = d.mean()
    gam = np.array([np.sum((d[:n-k]-db)*(d[k:]-db))/n for k in range(h)])
    V = (gam[0] + 2*gam[1:].sum())/n
    if V <= 0:
        return None
    s = db/np.sqrt(V) * np.sqrt((n + 1 - 2*h + h*(h-1)/n)/n)
    return s, 2*stats.t.sf(abs(s), n-1)

print("\n== Ejemplo del capítulo (semilla 2026), reconstruido ==")
rng = np.random.default_rng(2026); n = 61
comun = rng.normal(0, 20, n); e1 = comun + rng.normal(0, 6, n); e2 = comun + rng.normal(0, 6, n) + 3
for h in (1, 12):
    print(f"h={h:2d}:", dm_ref(e1, e2, h))
print("RMSE:", round(float(np.sqrt(np.mean(e1**2))), 4), round(float(np.sqrt(np.mean(e2**2))), 4))
print("var(d) con/sin comun (np.var, ddof=0):", round(float(np.var(e1**2-e2**2)), 1),
      round(float(np.var((e1-comun)**2-(e2-comun)**2)), 1))
# la misma cifra con dm.test de R sobre los mismos vectores
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump({"e1": e1.tolist(), "e2": e2.tolist()}, f); fn = f.name
out = subprocess.run(["Rscript", "-e",
    f"suppressMessages(library(forecast)); x<-jsonlite::fromJSON('{fn}'); z<-dm.test(x$e1,x$e2,h=1,power=2); cat('R dm.test h=1:', z$statistic, z$p.value, '\\n')"],
    capture_output=True, text=True)
print(out.stdout.strip(), out.stderr.strip()[:200]); os.unlink(fn)

print("\n== Potencia: 2000 réplicas, h=1, con sesgo 3 y sin sesgo (mismo diseño que el bloque) ==")
for sesgo in (3, 0):
    rech = 0
    for s in range(2000):
        r = np.random.default_rng(s); c = r.normal(0, 20, n)
        z = dm_ref(c + r.normal(0, 6, n), c + r.normal(0, 6, n) + sesgo, 1)
        rech += z[1] < 0.05
    print(f"sesgo {sesgo}: {rech}/2000")
# potencia teórica aproximada: E[d] = -9; var(d) teórica
# d = (u1-u2-3)(2c+u1+u2+3); simulación grande para var(d)
r = np.random.default_rng(1); N = 2_000_000
c = r.normal(0, 20, N); u1 = r.normal(0, 6, N); u2 = r.normal(0, 6, N)
d = (c+u1)**2 - (c+u2+3)**2
se = d.std()/np.sqrt(n)
print("E[d] ~", round(d.mean(), 2), "| sd(d) ~", round(d.std(), 1), "| z esperado con n=61 ~", round(abs(d.mean())/se, 3),
      "| potencia aprox. al 5 %:", round(stats.norm.sf(1.96 - abs(d.mean())/se) + stats.norm.cdf(-1.96 - abs(d.mean())/se), 3))
# Contraste de la lección: con pérdida absoluta o con la diferencia de errores, ¿se detectaría?
dd = (e1 - e2)
tt = dd.mean()/(dd.std(ddof=1)/np.sqrt(n))
print("t sobre e1-e2 (sesgo directo):", round(tt, 3), "p =", round(2*stats.t.sf(abs(tt), n-1), 6))

print("\n== h=12 sobre errores independientes: ¿cuántas semillas dan varianza negativa? ==")
neg = sum(dm_ref(*(lambda r, c: (c + r.normal(0, 6, n), c + r.normal(0, 6, n) + 3))(np.random.default_rng(s), np.random.default_rng(s).normal(0, 20, n)), 12) is None for s in range(200))
print("(montaje aproximado) varianza <= 0 en", neg, "de 200")

print("\n== TimeSeriesSplit: ¿qué crece? ==")
X = np.arange(100)
for tr, te in TimeSeriesSplit(n_splits=4).split(X):
    print("train", len(tr), "test", len(te), "test", te[0], "-", te[-1])
for tr, te in TimeSeriesSplit(n_splits=3, test_size=12).split(X):
    print("test_size=12 -> train", len(tr), "test", len(te))
