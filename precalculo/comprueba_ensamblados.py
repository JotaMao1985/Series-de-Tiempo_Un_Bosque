#!/usr/bin/env python3
"""comprueba_ensamblados.py — los capítulos 4, 5 y 6 se reensamblan idénticos, sin escribir nada

`ensambla_cap4.py`, `ensambla_cap5.py` y `ensambla_cap6.py` escriben el capítulo que
construyen, así que no pueden correr tal cual dentro de `verifica_todo.py` (que solo
incluye verificadores que no escriben). Este guion copia a una carpeta temporal lo
que necesitan —`ensamblado/`, `Htmls_Series/`, `precalculo/`, `plantilla/` y
`bibliografia/` sin `_local/`—, corre allí la cadena 4 → 5 → 6 dos veces y comprueba
que cada HTML sale byte a byte igual al del árbol, y que la segunda pasada da lo
mismo que la primera. El árbol no se toca. (El capítulo 3 tiene su propio modo de
comprobación y ya está en `verifica_todo.py`.)

Uso:  python3 precalculo/comprueba_ensamblados.py      Devuelve 1 si alguno difiere.
"""
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CAPITULOS = [
    (4, "capitulo-4-modelos-arima.html"),
    (5, "capitulo-5-sarima.html"),
    (6, "capitulo-6-pronostico-evaluacion.html"),
]
COPIAR = ["ensamblado", "Htmls_Series", "precalculo", "plantilla", "bibliografia"]


def md5(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


def main():
    fallos = []
    with tempfile.TemporaryDirectory(prefix="comprueba_ensamblados_") as t:
        copia = Path(t)
        for d in COPIAR:
            shutil.copytree(RAIZ / d, copia / d, symlinks=True,
                            ignore=shutil.ignore_patterns("_local", "__pycache__", ".DS_Store"))
        for pasada in (1, 2):
            for n, nombre in CAPITULOS:
                p = subprocess.run([sys.executable, f"ensambla_cap{n}.py"], cwd=copia / "ensamblado",
                                   capture_output=True, text=True)
                if p.returncode != 0:
                    fallos.append(f"pasada {pasada}: ensambla_cap{n}.py termina con código {p.returncode}: "
                                  + (p.stdout + p.stderr).strip().splitlines()[-1][:200])
                    continue
                a, b = md5(RAIZ / "Htmls_Series" / nombre), md5(copia / "Htmls_Series" / nombre)
                estado = "igual" if a == b else "DIFIERE"
                print(f"pasada {pasada} · cap. {n}: {estado} al del árbol ({b[:12]})")
                if a != b:
                    fallos.append(f"pasada {pasada}: el cap. {n} reensamblado no es el del árbol")
    if fallos:
        print("\n".join(["", "FALLA:"] + ["  " + f for f in fallos]))
        return 1
    print("Los caps. 4, 5 y 6 se reensamblan idénticos, dos veces.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
