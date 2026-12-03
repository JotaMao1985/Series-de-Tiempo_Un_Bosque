#!/usr/bin/env python3
"""
r5_edita.py — ronda R5 (práctica) del capítulo 6: aplica la ronda sobre la fuente de ensamblado

Parte SIEMPRE de los archivos tal como estaban en el commit BASE (`888ecb5`, la R4 publicada) y les aplica:

  1. un «Para practicar» al final de cada módulo del 1 al 10, antes de su párrafo de cierre
     (`r5_textos_practicar.py`), con la solución en R y en Python tal como la imprimen
     `r5_bloques/mN.R.out` y `mN.py.out`;
  2. el taller del Módulo 11 rehecho: el análisis a la vista, paso a paso
     (`r5_bloques/taller_todo.R.out`), una pregunta por paso, la lista de verificación sin las cifras
     del taller y las comprobaciones en un desplegable (`r5_textos_m11_m12.py`);
  3. los ejercicios 1 a 3 del Módulo 12 rehechos y «Ocho preguntas» → «Diez preguntas»;
  4. el título del Módulo 6 que decía «eslogan» (nota de la R4);
  5. en `chapter.js`, `AUTOEVALUACIONES['auditoria']` y `AUTOEVALUACIONES['cap6']` enteros
     (`r5_autoevaluaciones.js`, `r5_quiz_cap6.js`); nada más de `chapter.js`;
  6. en `ensambla_cap6.py`, la comprobación del número de ejercicios y botones, el mensaje final y los
     minutos de `courseData` (`MINUTOS`, abajo, medidos con `r3_minutos.py`).

Cada texto que se sustituye tiene que aparecer exactamente una vez; si no, aborta sin escribir.

Uso:  python3 diagnostico/cap6/comprobaciones/r5_edita.py              → escribe los archivos de trabajo
      python3 diagnostico/cap6/comprobaciones/r5_edita.py --comprobar  → solo dice si están al día
Después: python3 ensamblado/ensambla_cap6.py
"""
import html
import pathlib
import re
import subprocess
import sys

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
BASE = "888ecb5"
BLOQUES = AQUI / "r5_bloques"
sys.path.insert(0, str(AQUI))
from r5_textos_practicar import PRACTICAR  # noqa: E402
import r5_textos_m11_m12 as T  # noqa: E402

PLANTILLAS = ["templates_1_3.html", "templates_4_6.html", "templates_7_9.html", "templates_10_12.html"]
CAP6 = "ensamblado/cap6"

# Minutos de lectura medidos (r3_minutos.py, columna «abierto», sobre el HTML ensamblado de esta ronda).
AUTO = {"auditoria": "21.6", "cap6": "16.0"}          # lectura de las dos autoevaluaciones (r3_minutos.py)
MINUTOS = {1: 16, 2: 14, 3: 13, 4: 17, 5: 16, 6: 19, 7: 20, 8: 16, 9: 19, 10: 23, 11: 28, 12: 17}


def base(ruta: str) -> str:
    return subprocess.run(["git", "show", f"{BASE}:{ruta}"], cwd=RAIZ, check=True,
                          capture_output=True, text=True).stdout


def una_vez(texto: str, viejo: str, nuevo: str, que: str) -> str:
    n = texto.count(viejo)
    if n != 1:
        raise SystemExit(f"ABORTA ({que}): el texto aparece {n} veces")
    return texto.replace(viejo, nuevo)


def codigo(archivo: str) -> str:
    return html.escape((BLOQUES / archivo).read_text("utf-8").rstrip("\n"), quote=False)


def pre(lang: str, archivo: str, sangria: str) -> str:
    return f'{sangria}<pre><code class="language-{lang}">{codigo(archivo)}</code></pre>\n'


def botones(ident: str, s: str) -> str:
    return (f'{s}<div class="ejercicio-acciones">\n'
            f'{s}  <button type="button" class="ejercicio-boton" aria-expanded="false" aria-controls="{ident}-pista">\n'
            f'{s}    <i class="fas fa-lightbulb" aria-hidden="true"></i> Pista <i class="fas fa-chevron-down" aria-hidden="true"></i>\n'
            f'{s}  </button>\n'
            f'{s}  <button type="button" class="ejercicio-boton" aria-expanded="false" aria-controls="{ident}-sol">\n'
            f'{s}    <i class="fas fa-key" aria-hidden="true"></i> Solución <i class="fas fa-chevron-down" aria-hidden="true"></i>\n'
            f'{s}  </button>\n'
            f'{s}</div>\n')


def lista(items, s: str) -> str:
    return (f'{s}<ol style="list-style-type: lower-alpha; margin-top: 0.5rem; margin-bottom: 0;">\n'
            + "".join(f"{s}  <li>{x}</li>\n" for x in items) + f"{s}</ol>\n")


def lecturas(ls, s: str) -> str:
    out = ""
    for i, x in enumerate(ls):
        estilo = ' style="margin-bottom:0;"' if i == len(ls) - 1 else ""
        out += f"{s}<p{estilo}>{x}</p>\n"
    return out


def practicar(n: int) -> str:
    d = PRACTICAR[n]
    ident = f"c6m{n}"
    s = "      "
    return (f'{s}<div class="exercise">\n'
            f'{s}  <h4><i class="fas fa-pen-to-square mr-2" aria-hidden="true"></i>Para practicar</h4>\n'
            f'{s}  <div class="ejercicio-guiado">\n'
            f'{s}    <p class="ejercicio-enunciado" style="margin-bottom: 0.75rem;">{d["enunciado"]}</p>\n'
            + lista(d["items"], s + "    ")
            + botones(ident, s + "    ")
            + f'{s}    <div class="ejercicio-panel pista" id="{ident}-pista" hidden>\n'
            f'{s}      <p style="margin:0;">{d["pista"]}</p>\n'
            f'{s}    </div>\n'
            f'{s}    <div class="ejercicio-panel solucion" id="{ident}-sol" hidden>\n'
            f'{s}      <p><strong>Respuesta: {d["respuesta"]}</strong></p>\n'
            f'{s}      <div class="code-tabs">\n'
            f'{s}        <div class="code-tabs-nav" role="tablist" aria-label="Solución del ejercicio del Módulo {n}">\n'
            f'{s}          <button class="code-tab-btn active" data-lang="r" role="tab" aria-selected="true">R</button>\n'
            f'{s}          <button class="code-tab-btn" data-lang="python" role="tab" aria-selected="false">Python</button>\n'
            f'{s}        </div>\n'
            f'{s}        <div class="code-tab-panel active" data-lang="r" role="tabpanel">\n'
            + pre("r", f"m{n}.R.out", s + "          ")
            + f'{s}        </div>\n'
            f'{s}        <div class="code-tab-panel" data-lang="python" role="tabpanel" hidden>\n'
            + pre("python", f"m{n}.py.out", s + "          ")
            + f'{s}        </div>\n'
            f'{s}      </div>\n'
            + lecturas(d["lecturas"], s + "      ")
            + f'{s}    </div>\n'
            f'{s}  </div>\n'
            f'{s}</div>\n\n')


def ejercicio(d) -> str:
    n = d["n"]
    ident = f"c6e{n}"
    s = "      "
    return (f'{s}<div class="ejercicio-guiado">\n'
            f'{s}  <p class="ejercicio-enunciado" style="margin-bottom: 0.75rem;"><span class="ejercicio-numero">{n}.</span>'
            f'{d["enunciado"]}</p>\n'
            + lista(d["items"], s + "  ")
            + botones(ident, s + "  ")
            + f'{s}  <div class="ejercicio-panel pista" id="{ident}-pista" hidden>\n'
            f'{s}    <p style="margin:0;">{d["pista"]}</p>\n'
            f'{s}  </div>\n'
            f'{s}  <div class="ejercicio-panel solucion" id="{ident}-sol" hidden>\n'
            f'{s}    <p><strong>Respuesta: {d["respuesta"]}</strong></p>\n'
            + pre("r", f"e{n}.R.out", s + "    ")
            + lecturas(d["lecturas"], s + "    ")
            + f'{s}  </div>\n'
            f'{s}</div>\n\n')


def taller() -> tuple[str, str]:
    """El análisis a la vista, partido por pasos, y el bloque de las comprobaciones."""
    todo = (BLOQUES / "taller_todo.R.out").read_text("utf-8")
    analisis, comprueba = todo.split("# Las comprobaciones", 1)
    comprueba = "# Las comprobaciones" + comprueba
    trozos = re.split(r"\n(?=# Paso \d+\.)", analisis.strip("\n"))
    s = "      "
    vista = ""
    for t in trozos:
        vista += f'{s}<pre><code class="language-r">{html.escape(t.strip(chr(10)), quote=False)}</code></pre>\n'
    bloque = (f'{s}    <pre><code class="language-r">{html.escape(comprueba.strip(chr(10)), quote=False)}</code></pre>')
    return vista + "\n", bloque


def edita_plantillas(textos: dict) -> dict:
    junto = "".join(textos[p] for p in PLANTILLAS)
    # 1. «Para practicar» del 1 al 10, antes del párrafo que cierra cada módulo
    for n in range(1, 11):
        ini = junto.index(f'<template id="module-{n}">')
        fin = junto.index("</template>", ini)
        mod = junto[ini:fin]
        aside = mod.rfind('      <aside class="fuentes-modulo"')
        cierre = mod.rfind("\n      <p>", 0, aside) + 1
        if aside < 0 or cierre <= 0 or "Para practicar" in mod:
            raise SystemExit(f"ABORTA: no encuentro dónde poner el «Para practicar» del Módulo {n}")
        mod = mod[:cierre] + practicar(n) + mod[cierre:]
        junto = junto[:ini] + mod + junto[fin:]
    # 4. Módulo 6: el «eslogan» del título
    junto = una_vez(junto, "<h3>La versión medida, que es más fina que el eslogan</h3>",
                    "<h3>La versión medida, más fina que la afirmación</h3>", "título del M6")
    # 2. Módulo 11
    junto = una_vez(junto, T.OBJETIVO_M11_VIEJO, T.OBJETIVO_M11_NUEVO, "objetivo del M11")
    i = junto.index('      <div class="note">\n        <p><strong>Por qué estos seis errores')
    j = junto.index("      <h3>Lo que sí conviene delegar</h3>")
    vista, comprueba = taller()
    junto = (junto[:i] + T.NOTA_M11 + "\n" + vista + T.QUIZ_M11 + "\n"
             + T.LISTA_M11.replace("@@COMPRUEBA@@", comprueba) + "\n" + junto[j:])
    # el bloque viejo de R («Los seis fallos») sale; el de Python (nobs en statsmodels) se queda, solo
    i = junto.index('      <div class="code-tabs">\n        <div class="code-tabs-nav" role="tablist" aria-label="Verificación automática">')
    j = junto.index("      <p>La lista sirve igual para un trabajo propio.")
    viejo = junto[i:j]
    py = re.search(r'<pre><code class="language-python">.*?</code></pre>', viejo, re.S).group(0)
    # el comentario nombraba el AICc entre distintos d como «fallo 2»: en el taller nuevo es el paso 3
    py = una_vez(py, "# El equivalente del fallo 2 en Python es PEOR,", "# El equivalente del paso 3 del taller en Python es PEOR,",
                 "comentario de Python del M11")
    py = una_vez(py, "# En R el nobs baja a 100, 99 y 98", "# En R el nobs del Nilo baja a 100, 99 y 98", "comentario de Python del M11")
    junto = junto[:i] + T.PYTHON_M11_ANTES + "      " + py + "\n\n" + junto[j:]
    # c6-m11-62 (verificador B de la R5): no todos los fallos «dependen del contexto de los datos»
    junto = una_vez(junto, "Los fallos del taller están en las decisiones que no dan error y que dependen del contexto de los datos",
                    "Los fallos del taller están en decisiones que no dan error ni aviso: el código corre y la cifra parece razonable",
                    "c6-m11-62")
    # 3. Módulo 12
    junto = una_vez(junto, "<p>Ocho preguntas sobre el capítulo.", "<p>Diez preguntas sobre el capítulo, una por módulo del 1 al 10.",
                    "cabecera del quiz")
    i = junto.index("      <h3>Ejercicios</h3>\n")
    j = junto.index("      <h3>Lecturas</h3>")
    junto = junto[:i] + "      <h3>Ejercicios</h3>\n\n" + "".join(ejercicio(d) for d in T.EJERCICIOS) + junto[j:]
    # de vuelta a las cuatro plantillas, por sus marcas de módulo
    salida, resto = {}, junto
    cortes = {"templates_1_3.html": '  <template id="module-4">', "templates_4_6.html": '  <template id="module-7">',
              "templates_7_9.html": '  <template id="module-10">'}
    for p in PLANTILLAS[:-1]:
        k = resto.index(cortes[p])
        salida[p], resto = resto[:k], resto[k:]
    salida[PLANTILLAS[-1]] = resto
    return salida


def edita_chapter(js: str) -> str:
    i = js.index("    // ================================================================\n    // Módulo 11 — Auditoría de un análisis asistido por IA")
    j = js.index("    ];\n", js.index("AUTOEVALUACIONES['auditoria'] = [", i)) + len("    ];\n")
    js = js[:i] + (AQUI / "r5_autoevaluaciones.js").read_text("utf-8") + js[j:]
    i = js.index("    AUTOEVALUACIONES['cap6'] = [")
    j = js.index("\n    ];\n", i) + len("\n    ];\n")
    return js[:i] + (AQUI / "r5_quiz_cap6.js").read_text("utf-8") + js[j:]


def edita_ensamblador(py: str) -> str:
    py = una_vez(py, '''n_ej = html.count('<div class="ejercicio-guiado">')''',
                 '''n_ej = html.count('<div class="ejercicio-guiado">')   # 10 «Para practicar» (R5) y 3 ejercicios''', "conteo")
    py = una_vez(py, '''se esperaban 3")''', '''se esperaban 13")''', "mensaje del conteo")
    m = re.search(r"if n_ej != 3:", py)
    if not m:
        raise SystemExit("ABORTA: no encuentro la comprobación del número de ejercicios")
    py = py.replace("if n_ej != 3:", "if n_ej != 13:", 1)
    py = una_vez(py, "for k in (1, 2, 3):", "for k in [f\"e{i}\" for i in range(1, 4)] + [f\"m{i}\" for i in range(1, 11)]:",
                 "ids de los paneles")
    py = una_vez(py, '''if html.count(f'id="c6e{k}-{sufijo}"') != 1:''', '''if html.count(f'id="c6{k}-{sufijo}"') != 1:''',
                 "id del panel")
    py = una_vez(py, '''fallos.append(f"el panel c6e{k}-{sufijo} no aparece exactamente una vez")''',
                 '''fallos.append(f"el panel c6{k}-{sufijo} no aparece exactamente una vez")''', "mensaje del panel")
    py = re.sub(r"if n_botones_ej != 6:", "if n_botones_ej != 26:", py, count=1)
    py = una_vez(py, '''se esperaban 6")''', '''se esperaban 26")''', "mensaje de los botones")
    py = una_vez(py, '''2 quizzes · 3 ejercicios · 1 ciclo de 5 etapas")''',
                 '''2 quizzes · 13 ejercicios (10 «Para practicar» y 3) · 1 ciclo de 5 etapas")''', "mensaje final")
    # una segunda caja de derivación: las comprobaciones del taller del Módulo 11
    py = una_vez(py, "if n_der != 1:", "if n_der != 2:   # Módulo 1 y comprobaciones del taller del Módulo 11 (R5)", "derivaciones")
    py = una_vez(py, 'cajas de derivación, se esperaba 1")', 'cajas de derivación, se esperaban 2")', "mensaje derivaciones")
    py = una_vez(py, "if n_paneles_der != 1:", "if n_paneles_der != 2:", "paneles de derivación")
    py = una_vez(py, 'paneles de derivación, se esperaba 1")', 'paneles de derivación, se esperaban 2")', "mensaje paneles")
    py = una_vez(py, "Módulo 11 (4.6 min de lectura) y la del Módulo 12 (18.5 min).",
                 f"Módulo 11 ({AUTO['auditoria']} min de lectura) y la del Módulo 12 ({AUTO['cap6']} min).", "minutos del quiz")
    py = una_vez(py, "(2026-12-02, R3; de nuevo el 2026-12-03, tras el verificador).",
                 "(2026-12-02, R3; de nuevo el 2026-12-03, tras el verificador, y en la R5, con los «Para practicar»).",
                 "fecha de la medida")
    for n, minutos in MINUTOS.items():
        py, k = re.subn(rf'(\{{ id: {n}, title: "[^"]*", shortTitle: "[^"]*", duration: ")\d+ min(" }})',
                        rf"\g<1>{minutos} min\g<2>", py)
        if k != 1:
            raise SystemExit(f"ABORTA: los minutos del Módulo {n}")
    return py


def main() -> int:
    comprobar = "--comprobar" in sys.argv
    plantillas = edita_plantillas({p: base(f"{CAP6}/{p}") for p in PLANTILLAS})
    nuevos = {f"{CAP6}/{p}": t for p, t in plantillas.items()}
    nuevos[f"{CAP6}/chapter.js"] = edita_chapter(base(f"{CAP6}/chapter.js"))
    nuevos["ensamblado/ensambla_cap6.py"] = edita_ensamblador(base("ensamblado/ensambla_cap6.py"))
    distintos = [r for r, t in nuevos.items() if (RAIZ / r).read_text("utf-8") != t]
    if comprobar:
        print("OK  los archivos de trabajo son los que produce la ronda" if not distintos
              else "DISTINTOS: " + ", ".join(distintos))
        return 1 if distintos else 0
    for r, t in nuevos.items():
        (RAIZ / r).write_text(t, "utf-8")
    print(f"OK  escritos {len(nuevos)} archivos ({len(distintos)} cambiaron)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
