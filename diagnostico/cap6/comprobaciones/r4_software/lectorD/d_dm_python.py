# Lector D (R4, cap. 6) · M8: la funcion dm_test del bloque Python del capitulo (copiada tal cual)
# frente a forecast::dm.test de R, con los mismos errores. Escribe/lee CSV en esta carpeta.
import warnings, csv, os
import numpy as np
from scipy import stats

def dm_test(e1, e2, h=1, power=2):
    d = np.abs(e1) ** power - np.abs(e2) ** power
    n = len(d)
    dbar = d.mean()
    gam = [np.sum((d[:n - k] - dbar) * (d[k:] - dbar)) / n for k in range(h)]
    V = (gam[0] + 2 * np.sum(gam[1:])) / n
    if V <= 0:
        warnings.warn("varianza negativa: se repite con h = 1")
        return dm_test(e1, e2, h=1, power=power)
    dm = dbar / np.sqrt(V)
    dm *= np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    return dm, 2 * stats.t.sf(abs(dm), df=n - 1)

# (a) el montaje simulado del capitulo (h = 1): se escribe para que R lo pase por dm.test
rng = np.random.default_rng(2026)
n = 61
comun = rng.normal(0, 20, n)
e1 = comun + rng.normal(0, 6, n)
e2 = comun + rng.normal(0, 6, n) + 3
dm, p = dm_test(e1, e2, h=1)
print(f"python montaje simulado h = 1: DM = {dm:.4f}  p = {p:.4f}")
np.savetxt("d_sim_py.csv", np.c_[e1, e2], delimiter=",")

# (b) errores reales de tsCV (los escribe d_dm_python.R): SARIMA contra ETS, h = 12 y h = 6
if os.path.exists("d_errores_h.csv"):
    A = np.loadtxt("d_errores_h.csv", delimiter=",", skiprows=1)
    for h, (i, j) in ((12, (0, 1)), (6, (2, 3)), (1, (4, 5))):
        dm, p = dm_test(A[:, i], A[:, j], h=h)
        print(f"python errores de tsCV (SARIMA contra ETS) h = {h:2d}: DM = {dm:.4f}  p = {p:.4f}")
