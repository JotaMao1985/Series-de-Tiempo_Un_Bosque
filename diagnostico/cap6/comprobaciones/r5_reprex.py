#!/usr/bin/env python3
"""R5 del capitulo 6 · ejecuta un bloque de Python y escribe cada salida debajo de su linea, tras "#> ".

Equivalente de r5_reprex.R: el codigo que se pega en el capitulo lleva la salida REAL. Corre con los
mismos avisos que el verificador de bloques (todo silenciado salvo ConvergenceWarning, que se imprime).
Uso: python3 -I r5_reprex.py r5_bloques/m1.py > r5_bloques/m1.py.out
"""
import ast, contextlib, io, sys, warnings

warnings.filterwarnings("ignore")
try:
    from statsmodels.tools.sm_exceptions import ConvergenceWarning
    warnings.simplefilter("always", ConvergenceWarning)
except Exception:
    pass
warnings.showwarning = lambda m, c, f, l, file=None, line=None: print(f"{c.__name__}: {m}")

ruta = sys.argv[1]
src = open(ruta, encoding="utf-8").read()
lineas = src.splitlines()
arbol = ast.parse(src)
glob = {"__name__": "__main__"}
pos = 0
for nodo in arbol.body:
    fin = nodo.end_lineno
    if pos < fin:
        print("\n".join(lineas[pos:fin]))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        # como un guion (python3 archivo.py), no como una consola: una expresion suelta no imprime nada
        exec(compile(ast.Module(body=[nodo], type_ignores=[]), ruta, "exec"), glob)
    out = buf.getvalue().rstrip("\n")
    if out:
        print("\n".join("#> " + l for l in out.splitlines()))
    pos = max(pos, fin)
if pos < len(lineas):
    print("\n".join(lineas[pos:]))
