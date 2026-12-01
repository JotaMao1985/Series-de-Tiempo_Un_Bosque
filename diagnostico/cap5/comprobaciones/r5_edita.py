#!/usr/bin/env python3
"""R5 del capítulo 5 · aplica la ronda de práctica sobre los archivos del commit base.

Reejecutable: no parte de los archivos de trabajo sino de `git show <BASE>:...`, así que correrlo dos veces
da el mismo resultado. Pasos:
  r5_ediciones_cortos    los diez «Para practicar» de M1 a M10 (T5.1) y el aviso del Excel en M3 y M7
                                                          -> templates_1_3, _4_6, _7_9, _10_11
  r5_ediciones_m11       los ejercicios 1, 2 y 3 (T5.2) y «Once preguntas»          -> templates_10_11
  r5_ediciones_quiz      AUTOEVALUACIONES['cap5'] y acfQuiz()                         -> chapter.js
  r5_ediciones_minutos   minutos declarados (D8) y recuento de ejercicios             -> ensambla_cap5.py

Uso (desde la raíz del repo):
    python3 diagnostico/cap5/comprobaciones/r5_edita.py [--comprobar]
Con --comprobar no escribe: dice si los archivos de trabajo son ya lo que el guion produciría.
Después, en este orden: python3 ensamblado/ensambla_cap5.py; python3 ensamblado/ensambla_cap6.py,
y `git status` no debe mostrar el capítulo 6.

Comprueba al escribir que los elementos con `data-afirma` (firma de la R4) son los mismos, con el mismo
contenido byte a byte, salvo los que la ronda declara (r5_ediciones_m11.CAMBIA y .RETIRA), y que no hay
ninguno nuevo; y que el número de `<cite>` cambia solo por los de las marcas retiradas.
"""
import hashlib
import pathlib
import re
import subprocess
import sys

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(AQUI))
import r5_ediciones_cortos, r5_ediciones_m11, r5_ediciones_quiz, r5_ediciones_minutos  # noqa: E402

BASE = "52581fb"
PLANTILLAS = ["templates_1_3.html", "templates_4_6.html", "templates_7_9.html", "templates_10_11.html"]
JS = "ensamblado/cap5/chapter.js"
ENS = "ensamblado/ensambla_cap5.py"
MINUTOS_QUIZ = 24       # lectura de la autoevaluación, de r5_minutos_despues.out


def base(ruta):
    return subprocess.run(["git", "show", f"{BASE}:{ruta}"], cwd=RAIZ, capture_output=True, text=True,
                          check=True).stdout


def marcas(texto):
    """{id: elemento entero} de cada `data-afirma` (en `<span>` o en otro elemento)."""
    salida = {}
    for m in re.finditer(r'<(\w+)[^>]*\bdata-afirma="([^"]+)"', texto):
        etiqueta, ident = m.group(1), m.group(2)
        prof = 0
        for t in re.finditer(rf"<{etiqueta}\b|</{etiqueta}>", texto[m.start():]):
            prof += 1 if not t.group(0).startswith("</") else -1
            if prof == 0:
                salida[ident] = texto[m.start():m.start() + t.end()]
                break
    return salida


antes = {n: base(f"ensamblado/cap5/{n}") for n in PLANTILLAS}
despues = r5_ediciones_cortos.aplica(dict(antes))
despues = r5_ediciones_m11.aplica(despues)

m0, m1 = {}, {}
for n in PLANTILLAS:
    m0.update(marcas(antes[n])); m1.update(marcas(despues[n]))
RETIRA, CAMBIA = set(r5_ediciones_m11.RETIRA), set(r5_ediciones_m11.CAMBIA)
assert set(m0) - RETIRA == set(m1), sorted(set(m0) ^ set(m1))
cambiadas = sorted(k for k in m1 if m0[k] != m1[k])
assert set(cambiadas) == CAMBIA, cambiadas
citas_retiradas = sum(m0[k].count("<cite") for k in RETIRA)
c0 = sum(t.count("<cite") for t in antes.values()); c1 = sum(t.count("<cite") for t in despues.values())
assert c0 - citas_retiradas == c1, (c0, citas_retiradas, c1)

js = r5_ediciones_quiz.aplica(base(JS))
ens = r5_ediciones_minutos.aplica(base(ENS), MINUTOS_QUIZ)

salidas = {f"ensamblado/cap5/{n}": despues[n] for n in PLANTILLAS}
salidas[JS] = js
salidas[ENS] = ens

if "--comprobar" in sys.argv:
    distintos = [r for r, t in salidas.items() if (RAIZ / r).read_text(encoding="utf-8") != t]
    print("OK  los archivos de trabajo son lo que produce el guion" if not distintos
          else "DISTINTOS: " + ", ".join(distintos))
    sys.exit(1 if distintos else 0)

for ruta, t in salidas.items():
    (RAIZ / ruta).write_text(t, encoding="utf-8")

print(f"marcas data-afirma en las cuatro plantillas: {len(m0)} antes, {len(m1)} después; "
      f"retiradas {len(RETIRA)} ({', '.join(sorted(RETIRA))}); cambia de texto {', '.join(cambiadas)}; "
      f"<cite>: {c0} antes, {c1} después")
for ruta in salidas:
    t = (RAIZ / ruta).read_text(encoding="utf-8")
    print(f"  {hashlib.md5(t.encode()).hexdigest()}  {len(t.splitlines()):>5} líneas  {ruta}")
