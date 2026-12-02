import numpy as np, pandas as pd
from statsmodels.datasets import get_rdataset

ap = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
idx = pd.date_range("1949-01-01", periods=len(ap), freq="MS")
y = pd.Series(ap, index=idx)
tr, te = y[:120], y[120:]
h, m = 24, 12

# statsmodels no trae los metodos de referencia: son cuatro lineas
ref = {
    "Media":            np.repeat(tr.mean(), h),
    "Naive":            np.repeat(tr.iloc[-1], h),
    "Naive estacional": np.array([tr.iloc[-m + (i % m)] for i in range(h)]),
    "Deriva":           tr.iloc[-1] + np.arange(1, h + 1) *
                        (tr.iloc[-1] - tr.iloc[0]) / (len(tr) - 1),
}

# El MASE escala con el MAE del naive ESTACIONAL sobre el ENTRENAMIENTO
q = np.mean(np.abs(tr.to_numpy()[m:] - tr.to_numpy()[:-m]))
print(round(q, 4))   #> 28.5741

for nombre, p in ref.items():
    e = te.to_numpy() - np.asarray(p, dtype=float)
    print(f"{nombre:17s} RMSE {np.sqrt(np.mean(e**2)):8.4f}  "
          f"MAE {np.mean(np.abs(e)):8.4f}  "
          f"MAPE {100*np.mean(np.abs(e/te.to_numpy())):7.4f}  "
          f"MASE {np.mean(np.abs(e))/q:6.4f}")
#> Media             RMSE 219.4392  MAE 206.3417  MAPE 44.2346  MASE 7.2213
#> Naive             RMSE 137.3290  MAE 115.2500  MAPE 23.5775  MASE 4.0334
#> Naive estacional  RMSE  76.9946  MAE  71.2500  MAPE 15.5234  MASE 2.4935
#> Deriva            RMSE 115.7035  MAE  91.6155  MAPE 18.4084  MASE 3.2062

# Coinciden con R hasta el ultimo decimal impreso: estos cuatro metodos no
# tienen nada que estimar, asi que no hay optimizador que pueda discrepar.