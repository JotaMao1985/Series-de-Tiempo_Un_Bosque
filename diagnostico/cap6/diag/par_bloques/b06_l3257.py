import numpy as np, pandas as pd
from statsmodels.datasets import get_rdataset

ap = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
T, h, m = 73, 12, 12
tr, real = ap[:T], ap[T:T + h]

snaive = np.array([tr[-m + (i % m)] for i in range(h)])
deriva = tr[-1] + np.arange(1, h + 1) * (tr[-1] - tr[0]) / (len(tr) - 1)

for nombre, p in [("naive estacional", snaive), ("deriva", deriva)]:
    e = real - p
    print(f"{nombre:17s} RMSE {np.sqrt(np.mean(e**2)):8.5f}  MAE {np.mean(np.abs(e)):8.5f}")
#> naive estacional  RMSE 46.21057  MAE 45.41667
#> deriva            RMSE 50.82060  MAE 39.40741

# La media minimiza el error cuadratico y la mediana el absoluto:
# comprobado sobre una muestra asimetrica cualquiera
rng = np.random.default_rng(2026)
Y = rng.lognormal(0, 1, 200_000)
rej = np.linspace(0.5, 3.0, 501)
f_rmse = rej[np.argmin([np.mean((Y - f)**2) for f in rej])]
f_mae  = rej[np.argmin([np.mean(np.abs(Y - f)) for f in rej])]
print(f"minimo RMSE en {f_rmse:.3f} (media {Y.mean():.3f}) | "
      f"minimo MAE en {f_mae:.3f} (mediana {np.median(Y):.3f})")
#> minimo RMSE en 1.645 (media 1.647) | minimo MAE en 1.000 (mediana 1.002)

# En una lognormal la media y la mediana estan a un 65 % de distancia, asi
# que la eleccion de metrica cambia el pronostico optimo, no solo su nota.