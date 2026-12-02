import numpy as np
from scipy import stats

# statsmodels no trae Diebold-Mariano: son ocho lineas, y escribirlas
# obliga a entender la correccion de Harvey-Leybourne-Newbold.
def dm_test(e1, e2, h=1, power=2):
    d = np.abs(e1) ** power - np.abs(e2) ** power
    n = len(d)
    dbar = d.mean()
    # varianza de long-run: autocovarianzas hasta el orden h-1
    gam = [np.sum((d[:n - k] - dbar) * (d[k:] - dbar)) / n for k in range(h)]
    V = (gam[0] + 2 * np.sum(gam[1:])) / n
    dm = dbar / np.sqrt(V)
    # correccion de muestra finita de Harvey, Leybourne y Newbold (1997)
    k = np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    dm *= k
    return dm, 2 * stats.t.sf(abs(dm), df=n - 1)

# Con errores simulados con la MISMA estructura que los reales:
rng = np.random.default_rng(2026)
n = 61
comun = rng.normal(0, 20, n)              # el tramo, que afecta a los dos
e1 = comun + rng.normal(0, 6, n)          # metodo 1
e2 = comun + rng.normal(0, 6, n) + 3      # metodo 2, algo peor
dm, p = dm_test(e1, e2, h=12)
print(f"DM = {dm:.4f}  p = {p:.4f}")
#> DM = -2.3888  p = 0.0201

# La leccion del montaje: el termino `comun` es enorme comparado con la
# diferencia entre metodos, y aun asi DM la detecta cuando existe, porque
# trabaja con la DIFERENCIA de perdidas y el termino comun se cancela.
# Comparar dos RMSE por separado no aprovecha ese emparejamiento.
print("RMSE 1:", round(float(np.sqrt(np.mean(e1**2))), 4),
      "| RMSE 2:", round(float(np.sqrt(np.mean(e2**2))), 4))
#> RMSE 1: 20.3007 | RMSE 2: 22.278