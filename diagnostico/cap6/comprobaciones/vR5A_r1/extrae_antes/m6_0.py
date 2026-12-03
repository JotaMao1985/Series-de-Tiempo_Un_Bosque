import numpy as np, pandas as pd
from numpy.polynomial import Polynomial
from sklearn.model_selection import KFold
from statsmodels.datasets import get_rdataset

ar = get_rdataset("aus_arrivals", "fpp3").data
x = ar[ar["Origin"] == "Japan"].copy()
x["t"] = pd.PeriodIndex(x["Quarter"].str.replace(" ", ""), freq="Q")
y = np.log(x.sort_values("t")["Arrivals"].to_numpy(dtype=float))
n, P = len(y), 5
filas = np.arange(P, n)                       # fila i: y[i] con sus rezagos y[i-1..i-P]
Y = y[filas]
L = np.column_stack([y[filas - k] for k in range(1, P + 1)])
t = filas + 1.0                               # el indice de tiempo, como en R
dev, fin = np.arange(len(Y) - 16), np.arange(len(Y) - 16, len(Y))
print(len(dev), len(fin))
#> 106 16

def rezagos(a, b):
    A = np.column_stack([np.ones(len(a)), L[a]])
    beta = np.linalg.lstsq(A, Y[a], rcond=None)[0]
    return np.column_stack([np.ones(len(b)), L[b]]) @ beta

def polinomio(a, b):
    return Polynomial.fit(t[a], Y[a], 8)(t[b])

rmse = lambda e: float(np.sqrt(np.mean(np.square(e))))

def evalua(predice, bloque=16, inicio=40):
    kf = KFold(5, shuffle=True, random_state=2026)
    kfold = np.concatenate([Y[dev[b]] - predice(dev[a], dev[b]) for a, b in kf.split(dev)])
    movil1 = [Y[i] - predice(dev[:i], dev[i:i + 1])[0] for i in range(inicio, len(dev))]
    lejos = np.concatenate([Y[dev[i:i + bloque]] - predice(dev[:i], dev[i:i + bloque])
                            for i in range(inicio, len(dev) - bloque + 1)])
    final = Y[fin] - predice(dev, fin)
    return [round(rmse(e), 4) for e in (kfold, movil1, lejos, final)]

print("rezagos  ", evalua(rezagos))
#> rezagos   [0.1271, 0.1248, 0.1376, 0.1451]
print("polinomio", evalua(polinomio))
#> polinomio [0.1985, 0.2439, 31.1276, 4.7643]