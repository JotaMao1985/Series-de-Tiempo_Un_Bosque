import numpy as np, pandas as pd
from statsmodels.datasets import get_rdataset

ac = get_rdataset("aus_accommodation", "fpp3").data
ac["t"] = pd.PeriodIndex(ac["Date"].str.replace(" ", ""), freq="Q")

def mase_a_mano(estado, h=8, m=4):
    y = ac[ac["State"] == estado].sort_values("t")["Takings"].to_numpy(dtype=float)
    tr, te = y[:-h], y[-h:]
    Q = np.mean(np.abs(tr[m:] - tr[:-m]))                  # naive estacional, m = 4
    e_sn = te - np.array([tr[-m + (i % m)] for i in range(h)])
    e_dr = te - (tr[-1] + np.arange(1, h + 1) * (tr[-1] - tr[0]) / (len(tr) - 1))
    return {"Q": Q, "MASE_snaive": np.mean(np.abs(e_sn)) / Q,
            "MASE_deriva": np.mean(np.abs(e_dr)) / Q,
            "MASE_sn_h1a4": np.mean(np.abs(e_sn[:4])) / Q,
            "MASE_sn_h5a8": np.mean(np.abs(e_sn[4:])) / Q}

for corto, estado in (("ACT", "Australian Capital Territory"), ("NSW", "New South Wales")):
    print(corto, {k: round(float(v), 3) for k, v in mase_a_mano(estado).items()})
#> ACT {'Q': 3.363, 'MASE_snaive': 3.521, 'MASE_deriva': 4.064, 'MASE_sn_h1a4': 2.717, 'MASE_sn_h5a8': 4.325}
#> NSW {'Q': 38.675, 'MASE_snaive': 2.694, 'MASE_deriva': 3.683, 'MASE_sn_h1a4': 1.869, 'MASE_sn_h5a8': 3.52}