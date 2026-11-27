# Lector B · R4 del capítulo 5 · Módulos 3 y 4. Python con statsmodels 0.14.6.
# Comprueba comentarios de código (c5-m3-19, c5-m3-20, c5-m4-26). Sin literales de cita.
import warnings
import numpy as np, statsmodels, statsmodels.api as sm
from statsmodels.tsa import stattools
from statsmodels.tsa.stattools import kpss
from statsmodels.tsa.arima_process import ArmaProcess

warnings.simplefilter("ignore")
print("statsmodels", statsmodels.__version__, "numpy", np.__version__)

print("\n== c5-m3-19: statsmodels no trae ndiffs/nsdiffs ==")
nombres = [n for n in dir(stattools) if n.lower() in ("ndiffs", "nsdiffs")]
print("en statsmodels.tsa.stattools:", nombres or "ninguno")
print("en statsmodels.tsa.api:", [n for n in dir(sm.tsa) if "diffs" in n.lower()] or "ninguno")
# y en el código fuente instalado (búsqueda de texto, sin importar los submódulos)
import pathlib, re
raiz = pathlib.Path(statsmodels.__file__).parent
hallados = []
for f in raiz.rglob("*.py"):
    if "tests" in f.parts:
        continue
    for n, linea in enumerate(f.read_text("utf-8", errors="ignore").splitlines(), 1):
        if re.search(r"\bdef\s+(ndiffs|nsdiffs)\b", linea):
            hallados.append(f"{f.relative_to(raiz)}:{n}")
print("definiciones de ndiffs/nsdiffs en el código instalado de statsmodels:", hallados or "ninguna")

print("\n== c5-m3-20: KPSS sobre USAccDeaths ==")
uad = sm.datasets.get_rdataset("USAccDeaths").data["value"].values.astype(float)
def dif(x, d=0, D=0, m=12):
    for _ in range(D):
        x = x[m:] - x[:-m]
    if d:
        x = np.diff(x, n=d)
    return x
r0 = kpss(dif(uad, 0, 1), regression="c", nlags=4)
r1 = kpss(dif(uad, 1, 1), regression="c", nlags=4)
print("D=1, d=0: estadístico", round(r0[0], 4), " valores críticos", r0[3])
print("D=1, d=1: estadístico", round(r1[0], 4))
print("5 % crítico (regression='c'):", r0[3]["5%"], " rechaza con D=1,d=0:", r0[0] > r0[3]["5%"], " rechaza con D=1,d=1:", r1[0] > r1[3]["5%"])

print("\n== c5-m4-26: np.polymul equivale a la función `mult` del bloque de R (convolución de coeficientes) ==")
def mult(a, b):
    r = np.zeros(len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            r[i + j] += a[i] * b[j]
    return r
a = np.r_[1.0, -0.6]; b = np.zeros(13); b[0] = 1.0; b[12] = -0.7
print("np.polymul == mult:", np.allclose(np.polymul(a, b), mult(a, b)))
print("polinomio resultante (potencias ascendentes):", np.round(mult(a, b), 4))

print("\n== c5-m4: ArmaProcess reproduce la ACF del bloque (SAR(1) Phi=0.7) ==")
ar = np.polymul(np.r_[1.0], np.r_[1.0, np.zeros(11), -0.7])
acf = ArmaProcess(ar, np.r_[1.0]).acf(37)[1:]
print("rho12, rho24, rho36:", np.round(acf[[11, 23, 35]], 3), " intermedios máx:", float(np.max(np.abs(acf[:11]))))
