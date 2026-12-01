#!/usr/bin/env python3
"""
r5_registro_maestra.py — ronda R5 del capítulo 5: lo que la práctica cambió en el registro de fuentes

La R5 rehízo los tres ejercicios del Módulo 11 con series nuevas (A10 de PBS, un airline simulado y los cafés de
Australia Meridional) y la autoevaluación entera. En el registro eso supone:

- RETIRA ocho entradas cuya frase ya no está en la página (pasan de `entradas` a `fuera`, con su motivo):
  las del E1 con co2 (c5-m11-40, -42, -45), las del E2 con USAccDeaths (c5-m11-47, -91) y las del E3 con la
  TRM y co2 (c5-m11-48, -49, -51).
- c5-m11-46 conserva el texto (huella), pero habla ahora de la serie simulada: nota nueva.
- c5-m11-92 cambia de texto (las cifras del E3 nuevo): afirmación y nota nuevas.
- En el inventario, la columna `r4` de esas filas, y la de las cadenas de la autoevaluación antigua
  (c5-m11-61 a -75, sin marcar) y de los comentarios de código de los ejercicios antiguos (c5-m11-43, -44),
  dice que se retiraron en la R5.

Edita `bibliografia/_local/herramientas/cap5/r4_entradas.json` (fuera de git) y la columna `r4` de
`bibliografia/contraste/cap5_inventario.tsv`. Es idempotente. Después: `ensambla_cap5.py`, `r4_registro.py`
(que retira la firma de las entradas cuya prosa o nota cambia) y la firma de un verificador que no redactó.

Uso:  python3 diagnostico/cap5/comprobaciones/r5_registro_maestra.py [--comprobar]
"""
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[3]
ENTRADAS = RAIZ / "bibliografia" / "_local" / "herramientas" / "cap5" / "r4_entradas.json"
INVENTARIO = RAIZ / "bibliografia" / "contraste" / "cap5_inventario.tsv"

E1 = "el ejercicio 1 cambió de serie (co2 → el gasto mensual del grupo ATC2 A10 de PBS) y ya no ajusta un modelo sin D"
RETIRA = {
    "c5-m11-40": f"Retirada en la R5 (2026-11-30): {E1}; la frase daba el tamaño de co2, que el capítulo ya no usa en ningún ejercicio.",
    "c5-m11-42": f"Retirada en la R5 (2026-11-30): {E1}. La comparación inválida entre distintos D se practica ahora en el "
                 "ejercicio 3, con la frase c5-m11-92.",
    "c5-m11-45": f"Retirada en la R5 (2026-11-30): {E1}. Lo mismo, con otra serie, en c5-m11-92.",
    "c5-m11-47": "Retirada en la R5 (2026-11-30): el ejercicio 2 cambió de serie (USAccDeaths → un airline simulado). La "
                 "frase nueva dice solo lo que imprime el bloque y comprueba r5_cifras [E2-02] (con la estación dentro "
                 "ndiffs() da 0; desestacionalizada con STL, 1), sin marca. El mecanismo en USAccDeaths sigue en c5-m3-14.",
    "c5-m11-91": "Retirada en la R5 (2026-11-30): el ejercicio 2 cambió de serie y ya no compara las dos pruebas de "
                 "nsdiffs(); lo mismo, con la misma fuente, está en el Módulo 3 (c5-m3-21).",
    "c5-m11-48": "Retirada en la R5 (2026-11-30): el ejercicio 3 ya no pide las tres evidencias de la TRM, que eran la tabla "
                 "del Módulo 8 (decisión D10); esa práctica la hace ahora el «Para practicar» del Módulo 8 con otra serie.",
    "c5-m11-49": "Retirada en la R5 (2026-11-30): el ejercicio 3 ya no compara el armónico con el airline sobre co2; la "
                 "convención de los 2 puntos sigue en c5-m6-07.",
    "c5-m11-51": "Retirada en la R5 (2026-11-30): con el apartado (a) del ejercicio 3 (las evidencias de la TRM) "
                 "desaparece la valoración de su concordancia.",
}

NOTAS = {
    "c5-m11-46": "Desde la R5 el ejercicio 2 usa un airline simulado (semilla 11, 96 meses) en lugar de USAccDeaths: el "
                 "camino de ndiffs() primero lleva a d = 0 y D = 1, el de nsdiffs() primero a d = 1 y D = 1, así que los "
                 "dos modelos tienen distinto d y sus AICc se evalúan sobre 84 y 83 observaciones de series distintas; el "
                 "bloque del ejercicio lo imprime (R 4.6.0, forecast 9.0.2), con Ljung–Box(19) de 0.0000 y 0.9042. FPP3 "
                 "§9.6 respalda que el AICc no compara entre distintos órdenes de diferenciación. Repite c5-m6-02 y c5-m3-14.",
    "c5-m11-92": "Desde la R5 el ejercicio 3 compara, sobre el logaritmo de la facturación de cafés, restaurantes y comida "
                 "para llevar de Australia Meridional (aus_retail), el mejor SARIMA con D = 0 (d = 1, el que da ndiffs()) "
                 "y el mejor con D = 1 (d = 0, el que da ndiffs() sobre la serie diferenciada estacionalmente, como enseña el "
                 "Módulo 3), los dos con deriva: AICc −1426.52 y −1403.56 (a 22.96 puntos), sobre 440 observaciones de "
                 "∇log y y 429 de ∇12 log y (bloque e3 y r5_cifras [E3-01]). FPP3 pide los mismos órdenes de diferenciación "
                 "para comparar AICc (§9.6 y §9.9) y Cryer y Chan (p. 233) dan el coste en datos de la diferencia "
                 "estacional (441 − 12 = 429). Repite c5-m10-09.",
    "c5-m11-93": "FPP3 §5.4 enuncia las propiedades de los residuales de innovación para cualquier método de pronóstico, no "
                 "solo los ARIMA; que el diagnóstico no dependa del n efectivo de la verosimilitud es la lectura del capítulo "
                 "(el Ljung–Box se calcula con los residuales, no con la verosimilitud). Repite c5-m10-09. Desde la R5 la "
                 "frase está en el ejercicio 3, sobre dos SARIMA de aus_retail con distinto d y distinto D.",
}
AFIRMACION = {
    "c5-m11-92": "En el ejercicio 3 la comparación de AICc entre el mejor SARIMA con D = 0 y el mejor con D = 1 hay que "
                 "rechazarla: aunque estén a 22.96 puntos, el primero se calcula sobre 440 observaciones de ∇log y y el "
                 "segundo sobre 429 de ∇12 log y, con distintos órdenes de diferenciación.",
}
SOFTWARE = {
    "c5-m11-46": "diagnostico/cap5/comprobaciones/r5_bloques/e2.R (salida e2.out): d = 0 y D = 1 por un camino, D = 1 y "
                 "d = 1 por el otro; nobs 84 y 83; Ljung–Box(19) 0.0000 y 0.9042. R 4.6.0, forecast 9.0.2.",
    "c5-m11-92": "diagnostico/cap5/comprobaciones/r5_bloques/e3.R (salida e3.out) y r5_cifras.R [E3-01] (22.96 sin "
                 "redondear antes de restar). R 4.6.0, forecast 9.0.2, tsibbledata 0.4.1.",
}
TEXTO_R5 = {"c5-m11-92": "la comparación de AICc hay que rechazarla : $-1426.52$ y $-1403.56$ están a $22.96$ puntos, pero "
                          "uno se calcula sobre $440$ observaciones de $\\nabla\\log y$ y el otro sobre $429$ de "
                          "$\\nabla_{12}\\log y$"}
INVENTARIO_R5 = {i: "retirada en la R5 (ejercicio rehecho con otra serie)" for i in RETIRA}
INVENTARIO_R5.update({f"c5-m11-{n}": "retirada en la R5 (autoevaluación rehecha)"
                      for n in list(range(61, 74)) + [75]})
INVENTARIO_R5.update({"c5-m11-43": "retirada en la R5 (ejercicio 1 rehecho con otra serie)",
                      "c5-m11-44": "retirada en la R5 (ejercicio 1 rehecho con otra serie)"})


def main() -> int:
    comprobar = "--comprobar" in sys.argv
    d = json.loads(ENTRADAS.read_text("utf-8"))
    cambios = []
    por_id = {e["id"]: e for e in d["entradas"]}
    fuera = d["fuera"]
    for ident, motivo in RETIRA.items():
        if ident in por_id:
            d["entradas"] = [e for e in d["entradas"] if e["id"] != ident]
            cambios.append(f"retira {ident}")
        if fuera.get(ident) != motivo:
            fuera[ident] = motivo
            cambios.append(f"motivo de {ident} en fuera")
    por_id = {e["id"]: e for e in d["entradas"]}
    for campo, tabla in (("nota", NOTAS), ("software", SOFTWARE), ("afirmacion", AFIRMACION)):
        for ident, valor in tabla.items():
            if por_id[ident].get(campo) != valor:
                por_id[ident][campo] = valor
                cambios.append(f"{campo} de {ident}")
    lineas = INVENTARIO.read_text("utf-8").split("\n")
    presentes = set()
    for i, l in enumerate(lineas):
        c = l.split("\t")
        if c[0] in INVENTARIO_R5:
            presentes.add(c[0])
            if c[-1] != INVENTARIO_R5[c[0]]:
                c[-1] = INVENTARIO_R5[c[0]]
                lineas[i] = "\t".join(c)
                cambios.append(f"inventario de {c[0]}")
        if c[0] in TEXTO_R5 and c[4] != TEXTO_R5[c[0]]:
            c[4] = TEXTO_R5[c[0]]
            lineas[i] = "\t".join(c)
            cambios.append(f"texto del inventario de {c[0]}")
    faltan = sorted(set(INVENTARIO_R5) - presentes)
    if faltan:
        print("AVISO  sin fila en el inventario: " + ", ".join(faltan))
    if comprobar:
        print("pendiente: " + ", ".join(cambios) if cambios else "OK  nada que cambiar")
        return 1 if cambios else 0
    ENTRADAS.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", "utf-8")
    INVENTARIO.write_text("\n".join(lineas), "utf-8")
    print(f"OK  {len(cambios)} cambios: " + (", ".join(cambios) if cambios else "nada que cambiar"))
    print(f"    entradas: {len(d['entradas'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
