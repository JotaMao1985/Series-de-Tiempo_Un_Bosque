import numpy as np, pandas as pd
from statsmodels.datasets import get_rdataset

av = get_rdataset("aus_vehicle_sales", "fpp3").data
av["Month"] = pd.to_datetime(av["Month"], format="%Y %b")
y = av[av["Type"] == "Passenger"].sort_values("Month")["Count"].to_numpy(dtype=float)

h = 12
T0 = len(y) - h - 59                                   # 60 origenes
E = {"media": [], "naive": []}
for T in range(T0, len(y) - h + 1):
    tr, real = y[:T], y[T:T + h]
    E["media"].append(real - tr.mean())
    E["naive"].append(real - tr[-1])
E = {k: np.array(v) for k, v in E.items()}

for k, e in E.items():
    print(f"{k:6s} RMSE {np.sqrt(np.mean(e ** 2)):6.0f}  MAE {np.mean(np.abs(e)):6.0f}")
#> media  RMSE   6174  MAE   5135
#> naive  RMSE   6487  MAE   4975

rmse_o = {k: np.sqrt(np.mean(e ** 2, axis=1)) for k, e in E.items()}
mae_o = {k: np.mean(np.abs(e), axis=1) for k, e in E.items()}
print(int(np.sum((rmse_o["media"] < rmse_o["naive"]) != (mae_o["media"] < mae_o["naive"]))))
#> 3