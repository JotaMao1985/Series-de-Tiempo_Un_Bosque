import numpy as np, pandas as pd
from statsmodels.datasets import get_rdataset

lv = get_rdataset("aus_livestock", "tsibbledata").data
lv["Month"] = pd.to_datetime(lv["Month"], format="%Y %b")

def serie(animal):
    x = lv[(lv["Animal"] == animal) & (lv["State"] == "Victoria")].sort_values("Month")
    return x["Count"].to_numpy(dtype=float), x["Month"].iloc[0].strftime("%Y-%m")

def referencias(y, h=24, m=12):
    tr, te = y[:-h], y[-h:]
    pron = {
        "Media": np.repeat(tr.mean(), h),
        "Naive": np.repeat(tr[-1], h),
        "Naive estacional": np.array([tr[-m + (i % m)] for i in range(h)]),
        "Deriva": tr[-1] + np.arange(1, h + 1) * (tr[-1] - tr[0]) / (len(tr) - 1),
    }
    for nombre, p in pron.items():
        e = te - p
        print(f"{nombre:17s} RMSE {np.sqrt(np.mean(e ** 2)):7.0f}  MAE {np.mean(np.abs(e)):7.0f}")

for animal in ("Calves", "Lambs"):
    y, inicio = serie(animal)
    print(animal, len(y), inicio)
    referencias(y)
