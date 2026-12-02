import numpy as np
from sklearn.model_selection import KFold, TimeSeriesSplit   # solo ilustrativo
from statsmodels.datasets import get_rdataset

# ADVERTENCIA sobre sklearn: KFold(shuffle=True) es lo que NO hay que usar.
# TimeSeriesSplit si respeta el orden, pero su ventana de prueba crece de
# tamano y no fija el horizonte h: para evaluar a h meses vista hay que
# construir el origen movil a mano, como en el Modulo 7.

ap = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
y, P = np.log(ap), 13
X = np.column_stack([y[P - k:len(y) - k] for k in range(P + 1)])  # y, l1..lP
t = np.arange(P, len(y)).reshape(-1, 1)
dev_X, dev_y, dev_t = X[:-24, 1:], X[:-24, 0], t[:-24]
fin_X, fin_y, fin_t = X[-24:, 1:], X[-24:, 0], t[-24:]

def ols(A, b):
    A1 = np.column_stack([np.ones(len(A)), A])
    return np.linalg.lstsq(A1, b, rcond=None)[0]

def predice(beta, A):
    return np.column_stack([np.ones(len(A)), A]) @ beta

def evalua(hazX_dev, hazX_fin):
    kf = KFold(n_splits=5, shuffle=True, random_state=2026)
    e_k = []
    for tr_i, te_i in kf.split(hazX_dev):
        beta = ols(hazX_dev[tr_i], dev_y[tr_i])
        e_k.append(dev_y[te_i] - predice(beta, hazX_dev[te_i]))
    e_k = np.concatenate(e_k)
    beta = ols(hazX_dev, dev_y)
    e_f = fin_y - predice(beta, hazX_fin)
    return np.sqrt(np.mean(e_k ** 2)), np.sqrt(np.mean(e_f ** 2))

k, f = evalua(dev_X, fin_X)
print("rezagos   -> kfold", round(k, 4), "| bloque final", round(f, 4))
#> rezagos   -> kfold 0.047 | bloque final 0.0391

# Polinomio de grado 8 en t, centrado y escalado como hace poly() de R
c0, s0 = dev_t.mean(), dev_t.std()
pol = lambda tt: np.column_stack([((tt - c0) / s0) ** g for g in range(1, 9)])
k, f = evalua(pol(dev_t), pol(fin_t))
print("polinomio -> kfold", round(k, 4), "| bloque final", round(f, 4))
#> polinomio -> kfold 0.2186 | bloque final 12.8984

# El bloque final coincide con R hasta el ultimo decimal (12.8984): no
# depende de ningun sorteo. El k-fold NO coincide (0.2186 frente a 0.1351)
# porque el reparto de pliegues es otro, y esa es una lectura en si misma:
# el numero que promete el k-fold aleatorio depende de la semilla, y el
# error real no.