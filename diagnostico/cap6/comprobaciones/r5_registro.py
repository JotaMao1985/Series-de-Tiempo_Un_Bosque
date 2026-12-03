#!/usr/bin/env python3
"""
r5_registro.py — ronda R5 (práctica) del capítulo 6: lo que la práctica cambia en el registro de fuentes

La R5 rehízo el taller del Módulo 11, los ejercicios 1 a 3 y la autoevaluación, y añadió diez «Para practicar». En
el registro eso supone (sobre `bibliografia/_local/herramientas/cap6/r4_entradas.json`, fuera de git):

- DOS ENTRADAS NUEVAS, las dos `propia` y sin fuente (las marca `r5_edita.py` en la plantilla del M11):
  c6-m11-63, el aviso bajo la lista de verificación, reescrito sin la historia de las «22 cifras, 11 mal» (sin
  registro) ni lo que «predice» un asistente (sin obra), con el texto que propuso el lector F de la R4; y
  c6-m11-64, que el código del análisis del taller corre sin errores ni avisos (comprobado ejecutándolo).
- NOTAS AL DÍA: c6-m11-62 remitía a la nota «Por qué estos seis errores y no otros», que ya no existe, y tras el
  verificador B su frase cambia (ya no dice que todos los fallos «dependen del contexto de los datos»); c6-m12-66
  decía «c6-m11-08, que la R5 rehace». Las tres entradas de la R5 llevan `redactado_por` de la R5.
- FILAS DEL INVENTARIO QUE SALEN (de `sin_marcar` a `fuera`, con su motivo): las del taller viejo, de los
  ejercicios viejos y de las cadenas de la autoevaluación vieja, cuyo texto ya no está en el capítulo.
- Las tres filas de la lista de verificación que siguen literales (c6-m11-05, -06, -08) conservan su motivo, al
  día: la lista sigue y esas filas repiten reglas registradas en sus módulos.

Es idempotente. Orden de la cadena: r4_reune.py → r4_ediciones_maestra.py → r4_marca.py → **r5_edita.py** →
ensambla_cap6.py → **r5_registro.py** → r4_registro.py → r4_inventario.py (y `audita_citas.py --uso`). Ningún
`verificado_por`: firman los verificadores.

Uso:  python3 diagnostico/cap6/comprobaciones/r5_registro.py [--comprobar]
"""
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[3]
ENTRADAS = RAIZ / "bibliografia" / "_local" / "herramientas" / "cap6" / "r4_entradas.json"
FECHA = "2026-12-03"
R5 = f"Retirada en la R5 ({FECHA})"

NUEVAS = [
    {
        "id": "c6-m11-63",
        "tipo": "regla",
        "afirmacion": "Una cifra escrita en un comentario junto a una llamada, sin que nadie haya ejecutado el código, es "
                      "una cifra supuesta y no leída; por eso las cifras de los comentarios del material se contrastan "
                      "con la salida real mediante precalculo/verifica_bloques_cap6.py, que lee también las marcas #> "
                      "puestas al final de una línea de código.",
        "veredicto": "propia",
        "nota": "Regla del curso (la norma de cifras del repo: toda cifra sale de ejecutar el código) y descripción de "
                "una herramienta del propio repo, no una afirmación de obra. Sustituye al aviso viejo, que contaba la "
                "historia de 22 cifras escritas a mano y 11 erróneas, sin registro que la respalde (filas c6-m11-09 y "
                "c6-m11-10, que salen), y decía que un asistente «predice» la salida, sin obra. Es el texto que propuso "
                "el lector F de la R4.",
        "software": "precalculo/verifica_bloques_cap6.py (marcas #> en línea propia y al final de una línea: función "
                    "`marcas()`); diagnostico/cap6/comprobaciones/r5_bloques_cap6.out.",
        "lector": "R5",
    },
    {
        "id": "c6-m11-64",
        "tipo": "dato",
        "afirmacion": "El código del análisis que audita el taller del Módulo 11 corre sin errores ni avisos.",
        "veredicto": "propia",
        "nota": "Comprobado ejecutándolo: diagnostico/cap6/comprobaciones/r5_bloques/taller_todo.R corre con "
                "r5_reprex.R (options(warn = 1)) sin escribir nada en la salida de errores, y el verificador de bloques "
                "lo ejecuta encadenado con el resto del capítulo sin discrepancias. Es la propiedad en la que se apoya "
                "c6-m11-62.",
        "software": "diagnostico/cap6/comprobaciones/r5_bloques/taller_todo.R (salida taller_todo.R.out, sin avisos); "
                    "r5_bloques_cap6.out. R 4.6.0, forecast 9.0.2, fpp3 1.0.3.",
        "lector": "R5",
    },
]

REDACTOR_R5 = "subagente redactor de la ronda R5 del capítulo 6 (Opus 5.5)"
AFIRMACION_62 = "Los fallos del taller están en decisiones que no producen error ni aviso: el código corre y la cifra parece razonable."
NOTA_66 = ("Regla del curso (la norma de cifras: toda cifra sale de ejecutar el código), no una afirmación de obra. Remite a "
           "la fila de la lista de verificación del Módulo 11 sobre las cifras de los comentarios (c6-m11-08), que sigue "
           "con el mismo texto en la lista del taller rehecho en la R5; el aviso que la explica es c6-m11-63.")
NOTA_62 = ("Es lo que muestra el propio módulo: desde la R5 el taller audita un análisis de diez pasos sobre el gasto "
           "trimestral en tabaco de Victoria cuyo código corre sin errores ni avisos (c6-m11-64), y ninguno de los pasos "
           "que hay que corregir —el AICc entre distintos d, los grados de libertad del Ljung–Box, los residuales como "
           "error de pronóstico, una sola partición, elegir el modelo mirando la prueba y as.numeric() antes de "
           "accuracy()— produce un error o un aviso; cada uno da una cifra de aspecto razonable, y las comprobaciones "
           "del módulo los destapan midiendo. Tras el verificador B de la R5 la frase ya no dice que todos «dependen del "
           "contexto de los datos», que no describía los pasos de fitdf ni de as.numeric(). Criterio del curso, no una "
           "afirmación de obra.")

SALEN = {
    "c6-m11-03": "la nota «Por qué estos seis errores y no otros» se sustituyó por la que explica el taller nuevo "
                 "(c6-m11-64).",
    "c6-m11-04": "el enunciado del taller ya no dice que el flujo sea «del tipo que produce un asistente»: el análisis "
                 "está escrito para el taller y se dice.",
    "c6-m11-07": "la lista de verificación ya no tiene la fila de las pruebas de raíz unitaria: el taller nuevo no usa "
                 "adf.test; la regla sigue en el capítulo 2 (c2-m6-10).",
    "c6-m11-09": "el aviso bajo la lista se reescribió (c6-m11-63) sin lo que «predice» un asistente.",
    "c6-m11-10": "el aviso bajo la lista se reescribió (c6-m11-63) sin la historia de las 22 y las 11 cifras.",
    "c6-m11-14": "el bloque «Los seis fallos» del taller viejo salió con el taller.",
    "c6-m11-15": "el bloque «Los seis fallos» del taller viejo salió con el taller (adf.test con k = 5).",
    "c6-m11-19": "la pregunta única del taller viejo se sustituyó por una pregunta por paso.",
    "c6-m11-20": "la pregunta única del taller viejo se sustituyó por una pregunta por paso; as.numeric() sigue en el "
                 "paso 9 del taller nuevo y en el Módulo 5 (c6-m5-10).",
    "c6-m11-21": "la pregunta única del taller viejo se sustituyó por una pregunta por paso; el taller nuevo no usa "
                 "adf.test.",
    "c6-m12-11": "el ejercicio 1 cambió de serie (USAccDeaths → us_change, Consumption).",
    "c6-m12-12": "el ejercicio 1 cambió de serie; su solución ya no dice «lo honesto es quedarse con el método más "
                 "simple».",
    "c6-m12-13": "el ejercicio 1 cambió de serie; su discusión no interpreta los parámetros del airline.",
    "c6-m12-14": "el ejercicio 1 cambió de serie; ya no dice que el naïve estacional «no estima nada».",
    "c6-m12-15": "el ejercicio 1 cambió de serie (la caída de 1974 era de USAccDeaths).",
    "c6-m12-16": "el ejercicio 2 cambió de serie (co2 → aus_production, Beer); su lectura mide el recorrido de la "
                 "prueba respecto de su nivel.",
    "c6-m12-17": "el ejercicio 2 cambió de serie; su lectura (c) dice que el MAPE, al comparar entre series, mezcla la "
                 "calidad del pronóstico con cuánto varía cada serie respecto de su nivel, como pedía la nota de la R4.",
    "c6-m12-18": "el ejercicio 2 cambió de serie y de lectura.",
    "c6-m12-19": "el ejercicio 3 cambió de serie (Nile → nsw_offences, Theft).",
    "c6-m12-20": "el ejercicio 3 cambió de serie.",
    "c6-m12-21": "el ejercicio 3 cambió de serie.",
    "c6-m12-22": "el ejercicio 3 cambió de serie; su Winkler ya no coincide con el ancho.",
    "c6-m12-31": "la autoevaluación se rehízo; ninguna retro dice que el MASE sea «la única» métrica sin unidades.",
    "c6-m12-32": "la autoevaluación se rehízo; el ítem del sMAPE de la TRM salió.",
    "c6-m12-35": "la autoevaluación se rehízo; ninguna retro habla de las colas y el nivel del 95 %.",
    "c6-m12-36": "la autoevaluación se rehízo; la idea sigue en el ítem del Módulo 10 («cambiarla hasta que salga "
                 "significativa es buscar el resultado»), sin atribución.",
    "c6-m12-37": "la autoevaluación se rehízo; la retro del ítem del Módulo 8 dice solo lo que hace dm.test (el "
                 "argumento h y las autocovarianzas hasta h − 1), sin atribuir un propósito al artículo.",
    "c6-m12-38": "la autoevaluación se rehízo; el ítem del Nilo salió.",
    "c6-m12-39": "la autoevaluación se rehízo; el ítem del Nilo salió.",
}

SIGUEN = {
    "c6-m11-05": "Fila de la lista de verificación del taller (error de pronóstico y no residual), que sigue en la R5 "
                 "con el mismo texto. Repite la regla del Módulo 1, registrada en c6-m1-04 y c6-m1-06.",
    "c6-m11-06": "Fila de la lista de verificación del taller (AICc con el mismo d y D), que sigue en la R5 con el "
                 "mismo texto. Repite c6-m1-11 (FPP3 §9.6).",
    "c6-m11-08": "Fila de la lista de verificación del taller (cifras de los comentarios = salida real), que sigue en "
                 "la R5 con el mismo texto. Regla del curso; el aviso que la explica es c6-m11-63.",
}


def main() -> int:
    comprobar = "--comprobar" in sys.argv
    dato = json.loads(ENTRADAS.read_text("utf-8"))
    antes = json.dumps(dato, ensure_ascii=False, sort_keys=True)
    por_id = {e["id"]: e for e in dato["entradas"]}
    for nueva in NUEVAS:
        if nueva["id"] in por_id:
            por_id[nueva["id"]].update(nueva)
        else:
            dato["entradas"].append(dict(nueva))
    por_id = {e["id"]: e for e in dato["entradas"]}
    por_id["c6-m11-62"]["nota"] = NOTA_62
    por_id["c6-m11-62"]["afirmacion"] = AFIRMACION_62
    por_id["c6-m12-66"]["nota"] = NOTA_66
    for ident in ("c6-m11-62", "c6-m11-63", "c6-m11-64"):
        por_id[ident]["redactado_por"] = REDACTOR_R5
    for ident, motivo in SALEN.items():
        if ident in dato["sin_marcar"]:
            del dato["sin_marcar"][ident]
        dato["fuera"][ident] = f"{R5}: {motivo}"
    for ident, motivo in SIGUEN.items():
        dato["sin_marcar"][ident] = motivo
    despues = json.dumps(dato, ensure_ascii=False, sort_keys=True)
    if comprobar:
        print("OK  r4_entradas.json ya tiene la R5" if antes == despues else "FALTA aplicar la R5 a r4_entradas.json")
        return 0 if antes == despues else 1
    ENTRADAS.write_text(json.dumps(dato, ensure_ascii=False, indent=1) + "\n", "utf-8")
    print(f"OK  {len(NUEVAS)} entradas nuevas, 1 nota al día, {len(SALEN)} filas fuera, {len(SIGUEN)} motivos al día "
          f"({'sin cambios' if antes == despues else 'escrito'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
