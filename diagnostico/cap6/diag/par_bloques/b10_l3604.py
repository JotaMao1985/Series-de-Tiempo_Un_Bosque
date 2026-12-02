import numpy as np
from statsmodels.datasets import get_rdataset

ap = get_rdataset("AirPassengers").data["value"].to_numpy(dtype=float)
tr, te, m, h = ap[:120], ap[120:], 12, 24
snaive = np.array([tr[-m + (i % m)] for i in range(h)])

def metricas(real, pred, entrena, m=1):
    e = real - pred
    Q = np.mean(np.abs(entrena[m:] - entrena[:-m]))
    Qr = np.sqrt(np.mean((entrena[m:] - entrena[:-m]) ** 2))
    return {
        "RMSE":  np.sqrt(np.mean(e ** 2)),
        "MAE":   np.mean(np.abs(e)),
        "MAPE":  100 * np.mean(np.abs(e / real)),
        "sMAPE": 200 * np.mean(np.abs(e) / (np.abs(real) + np.abs(pred))),
        "MASE":  np.mean(np.abs(e)) / Q,
        "RMSSE": np.sqrt(np.mean(e ** 2)) / Qr,
    }

a = metricas(te, snaive, tr, m)
print({k: round(float(v), 4) for k, v in a.items()})
#> {'RMSE': 76.9946, 'MAE': 71.25, 'MAPE': 15.5234, 'sMAPE': 17.0126,
#>  'MASE': 2.4935, 'RMSSE': 2.3686}

# La misma serie en pasajeros en vez de miles de pasajeros
b = metricas(te * 1000, snaive * 1000, tr * 1000, m)
print({k: round(float(b[k] / a[k]), 4) for k in a})
#> {'RMSE': 1000.0, 'MAE': 1000.0, 'MAPE': 1.0, 'sMAPE': 1.0,
#>  'MASE': 1.0, 'RMSSE': 1.0}

# La trampa de R no existe aqui porque el periodo es un argumento explicito,
# pero el error equivalente si: pasar m=1 a una serie mensual
print("MASE con m=12:", round(metricas(te, snaive, tr, 12)["MASE"], 4))
#> MASE con m=12: 2.4935
print("MASE con m=1 :", round(metricas(te, snaive, tr, 1)["MASE"], 4))
#> MASE con m=1 : 3.2153