# Lector D (R4, cap. 6) · comentarios del codigo Python del M7 y del M8: busca en statsmodels 0.14.6
# (instalado) algo equivalente a tsCV (validacion de origen movil) y a una prueba de Diebold-Mariano.
import os, re, sys, importlib.util
import statsmodels, sklearn
print("statsmodels", statsmodels.__version__, "| scikit-learn", sklearn.__version__)
raiz = os.path.dirname(statsmodels.__file__)
patrones = {
    "diebold": re.compile(r"diebold", re.I),
    "dm_test": re.compile(r"\bdm_test\b|\bdiebold_mariano\b", re.I),
    "TimeSeriesSplit": re.compile(r"TimeSeriesSplit"),
    "rolling origin / origen movil": re.compile(r"rolling[ _-]?origin|rolling forecasting origin|time series cross", re.I),
    "cross_val": re.compile(r"cross_val|crossval|cross-valid|cross valid", re.I),
}
hallazgos = {k: [] for k in patrones}
for d, _, fs in os.walk(raiz):
    if os.sep + "tests" in d:   # las pruebas de statsmodels no son funcionalidad
        continue
    for f in fs:
        if f.endswith((".py",)):
            ruta = os.path.join(d, f)
            try:
                txt = open(ruta, encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            for k, p in patrones.items():
                for m in p.finditer(txt):
                    linea = txt.count("\n", 0, m.start()) + 1
                    hallazgos[k].append(f"{os.path.relpath(ruta, raiz)}:{linea}")
for k, v in hallazgos.items():
    print(f"{k}: {len(v)} coincidencias fuera de tests", v[:8])
# lo que hay en sklearn: TimeSeriesSplit (solo reparte indices: no ajusta ni pronostica)
from sklearn.model_selection import TimeSeriesSplit
import numpy as np
for tr, te in TimeSeriesSplit(n_splits=3, test_size=12).split(np.arange(60)):
    print("TimeSeriesSplit: entrenamiento", tr[0], "-", tr[-1], "| prueba", te[0], "-", te[-1])
print("sklearn TimeSeriesSplit solo devuelve indices (no ajusta modelos ni devuelve errores):",
      not hasattr(TimeSeriesSplit, "fit") and not hasattr(TimeSeriesSplit, "predict"))
for pk in ("sktime", "statsforecast", "pmdarima", "darts"):
    print(pk, "instalado:", importlib.util.find_spec(pk) is not None)
