import numpy as np, pandas as pd
from statsmodels.datasets import get_rdataset

mg = get_rdataset("aus_migration", "fpp3").data
x = mg[mg["State"] == "WA"].copy()
x["t"] = pd.PeriodIndex(x["Quarter"].str.replace(" ", ""), freq="Q")
y = x.sort_values("t")["NOM"].to_numpy(dtype=float)
print(len(y), x["t"].min(), x["t"].max())

h, m = 12, 4
tr, te = y[:-h], y[-h:]
pron = {"media": np.repeat(tr.mean(), h), "naive": np.repeat(tr[-1], h),
        "snaive": np.array([tr[-m + (i % m)] for i in range(h)])}
for k, p in pron.items():
    ape = 100 * np.abs((te - p) / te)
    print(f"{k:6s} MAPE {ape.mean():8.2f}  max {ape.max():9.2f}  MAE {np.mean(np.abs(te - p)):8.2f}")
