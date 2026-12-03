"""Lector C · R4 del cap. 6 · M5 y M6 · lo que el código Python del capítulo afirma, ejecutado.
scikit-learn 1.7.2, numpy. Uso: python3 -I c_m6_sklearn.py > c_m6_sklearn.out
La serie AirPassengers se lee de ap_desde_R.csv (volcada desde R: no se usa la red)."""
import csv, pathlib
import numpy as np, sklearn
from sklearn.model_selection import KFold, TimeSeriesSplit

print("scikit-learn", sklearn.__version__, "· numpy", np.__version__)
aqui = pathlib.Path(__file__).resolve().parent
ap = np.array([float(r["value"]) for r in csv.DictReader(open(aqui / "ap_desde_R.csv"))])
print("n =", len(ap))

print("\n[m6-15] KFold(shuffle=True) mezcla pasado y futuro")
for k, (tr, te) in enumerate(KFold(n_splits=5, shuffle=True, random_state=2026).split(np.arange(107))):
    print(f"  pliegue {k}: prueba mínimo {te.min()} máximo {te.max()}; entrenamiento con índices posteriores a la prueba:",
          bool((tr > te.min()).any()))

print("\n[m6-15] TimeSeriesSplit: crece el ENTRENAMIENTO; la prueba es contigua, posterior y de tamaño fijo")
for kw in ({}, {"test_size": 12}, {"test_size": 1, "gap": 11}):
    nombre = "TimeSeriesSplit(n_splits=4%s)" % "".join(f", {a}={b}" for a, b in kw.items())
    print(" ", nombre, "sobre n = 144")
    cortes = list(TimeSeriesSplit(n_splits=4, **kw).split(np.arange(144)))
    for tr, te in cortes:
        print(f"    entrenamiento {len(tr):3d} (0-{tr[-1]})  prueba {len(te):3d} ({te[0]}-{te[-1]})")
    print("    tamaños de prueba:", sorted({len(te) for _, te in cortes}),
          "· la prueba siempre posterior al entrenamiento:", all(te.min() > tr.max() for tr, te in cortes),
          "· avance del origen entre cortes:", sorted({int(b[0].max() - a[0].max()) for a, b in zip(cortes, cortes[1:])}))

print("\n[m6-15] Con test_size = h el bloque de prueba contiene los horizontes 1..h desde su origen; el origen avanza h")
tr, te = list(TimeSeriesSplit(n_splits=3, test_size=12).split(np.arange(60)))[-1]
print("  último origen:", tr.max(), "· horizontes cubiertos:", list(te - tr.max()))
print("  con n_splits grande y test_size = 1 el origen avanza de a 1; para h > 1 hace falta gap = h - 1:")
tr, te = list(TimeSeriesSplit(n_splits=3, test_size=1, gap=11).split(np.arange(60)))[-1]
print("  gap = 11, test_size = 1: origen", tr.max(), "prueba", te[0], "-> horizonte", te[0] - tr.max())

print("\n[m5-15 / m6-16 / m6-17] Los bloques Python de M5 y M6, ejecutados con AirPassengers de R")
tr_, te_, m, h = ap[:120], ap[120:], 12, 24
snaive = np.array([tr_[-m + (i % m)] for i in range(h)])
def metricas(real, pred, entrena, m=1):
    e = real - pred
    Q = np.mean(np.abs(entrena[m:] - entrena[:-m]))
    return np.mean(np.abs(e)) / Q
print("  MASE con m = 12:", round(metricas(te_, snaive, tr_, 12), 4), "· con m = 1:", round(metricas(te_, snaive, tr_, 1), 4))

y, P = np.log(ap), 13
X = np.column_stack([y[P - k:len(y) - k] for k in range(P + 1)])
t = np.arange(P, len(y)).reshape(-1, 1)
dev_X, dev_y, dev_t = X[:-24, 1:], X[:-24, 0], t[:-24]
fin_X, fin_y, fin_t = X[-24:, 1:], X[-24:, 0], t[-24:]
def ols(A, b):
    A1 = np.column_stack([np.ones(len(A)), A]); return np.linalg.lstsq(A1, b, rcond=None)[0]
def predice(beta, A): return np.column_stack([np.ones(len(A)), A]) @ beta
def evalua(hazX_dev, hazX_fin):
    kf = KFold(n_splits=5, shuffle=True, random_state=2026); e_k = []
    for tr_i, te_i in kf.split(hazX_dev):
        beta = ols(hazX_dev[tr_i], dev_y[tr_i]); e_k.append(dev_y[te_i] - predice(beta, hazX_dev[te_i]))
    e_k = np.concatenate(e_k); beta = ols(hazX_dev, dev_y); e_f = fin_y - predice(beta, hazX_fin)
    return np.sqrt(np.mean(e_k ** 2)), np.sqrt(np.mean(e_f ** 2))
k, f = evalua(dev_X, fin_X); print("  rezagos   -> kfold", round(k, 4), "| bloque final", round(f, 4))
c0, s0 = dev_t.mean(), dev_t.std()
pol = lambda tt: np.column_stack([((tt - c0) / s0) ** g for g in range(1, 9)])
k, f = evalua(pol(dev_t), pol(fin_t)); print("  polinomio -> kfold", round(k, 4), "| bloque final", round(f, 4))
