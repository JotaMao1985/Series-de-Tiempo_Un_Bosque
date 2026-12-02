import numpy as np, json
from scipy import stats

def winkler(y, li, ls, nivel):
    a = 1 - nivel / 100
    return (ls - li) + (2 / a) * ((li - y) * (y < li) + (y - ls) * (y > ls))

# El comportamiento del puntaje, sobre un caso de juguete que se puede
# comprobar a mano: observado 100, intervalos del 95 % de distintos anchos
for ancho in (10, 40, 80):
    li, ls = 100 - ancho / 2, 100 + ancho / 2
    print(f"ancho {ancho:3d} y dentro -> W = {winkler(100.0, li, ls, 95):8.2f}")
#> ancho  10 y dentro -> W =    10.00
#> ancho  40 y dentro -> W =    40.00
#> ancho  80 y dentro -> W =    80.00

# Y el mismo ancho con el observado justo fuera: la penalizacion es 2/alfa
print("ancho 10, observado 106 ->", round(float(winkler(106.0, 95.0, 105.0, 95)), 2))
#> ancho 10, observado 106 -> 50.0
# 10 de ancho + 40 * 1 de penalizacion: quedarse un punto fuera cuesta 40.

# Colas gruesas: por que el 95 % nominal es optimista
serie = json.load(open("salidas/datos_series.json"))["trm"]["valores"]
r = np.diff(np.asarray(serie, dtype=float))       # residuales del ARIMA(0,1,0)
z = (r - r.mean()) / r.std(ddof=1)
print("curtosis:", round(float(np.mean(z ** 4)), 4),
      "| Shapiro p:", round(float(stats.shapiro(r).pvalue), 6))
#> curtosis: 5.0152 | Shapiro p: 0.000738
print("fuera de +-1.96 (%):", round(float(100 * np.mean(np.abs(z) > 1.96)), 4))
#> fuera de +-1.96 (%): 3.6496
# Menos del 5 % se sale, pero los que se salen se salen MUCHO:
print("|z| maximo:", round(float(np.abs(z).max()), 4))
#> |z| maximo: 3.7991

# R da curtosis 5.0532 y Shapiro 0.0006 sobre los mismos datos: residuals()
# de un ARIMA(0,1,0) devuelve n = 138 valores y np.diff devuelve 137, porque
# el primero de R es el arranque del filtro. La conclusion es la misma.