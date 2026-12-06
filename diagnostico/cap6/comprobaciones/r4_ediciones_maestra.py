#!/usr/bin/env python3
"""
r4_ediciones_maestra.py — correcciones de la R4 del capítulo 6 tras los verificadores

Los dos verificadores independientes (`diagnostico/cap6/R4_verificacion_A.md`, M1–M6,
114 de 117 firmadas, y `R4_verificacion_B.md`, M7–M12 y armazón, 111 de 114) no
hallaron ningún error con cita visible que enseñe lo contrario de su fuente; sí
frases propias que decían más que los números (A: J1–J3; B: dos Medios) y una
docena de Bajos. La sesión maestra decidió corregirlos (A1–A4, B1, B3, B4; B2, la
retro y la pista del quiz del M8, se corrigen a mano en `ensamblado/cap6/chapter.js`).
Este guion los aplica sobre `bibliografia/_local/herramientas/cap6/r4_entradas.json`
(fuera de git: lleva los literales) y reescribe `r4_marcas.json` (en git). No escribe
ningún literal y no añade ninguna fuente.

Las cifras nuevas de la prosa no se teclean: se leen de los datos que el capítulo
incrusta (`precalculo/salidas/cap6_datos.js` y `cap6_evaluacion.json`, que escribe
`genera_cap6.R`) y el guion aborta si no son las esperadas:
  · M8: el SARIMA gana 28, empata 17 y pierde 16 de los 61 orígenes frente a
    `auto.arima` (RMSE de los doce horizontes de cada origen, `backtest.tabla`);
  · M7: la ventana deslizante llega a un 11.4 % más de RMSE en h = 11 y a un 10 %
    en h = 12 (`origen_movil.ventanas.*.rmse_h`);
  · M9: 38.68 / 31.84 se dice «unas 1.2 veces» (el 1.22 de antes salía de las cifras
    sin redondear y no se reproducía con las de la frase).

Orden:  r4_reune.py → r4_ediciones_maestra.py → r4_marca.py → ensambla_cap6.py → r4_registro.py
(r4_reune.py rehace r4_entradas.json desde las propuestas; este guion se niega a
correr dos veces sobre el mismo archivo).

Uso:  python3 diagnostico/cap6/comprobaciones/r4_ediciones_maestra.py
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import r4_lib as L  # noqa: E402

AQUI = pathlib.Path(__file__).resolve().parent
ENTRADAS = L.RAIZ / "bibliografia" / "_local" / "herramientas" / "cap6" / "r4_entradas.json"
SALIDAS = L.RAIZ / "precalculo" / "salidas"
M = "maestra (tras los verificadores)"

dato = json.loads(ENTRADAS.read_text("utf-8"))
if dato.get("ediciones_maestra"):
    sys.exit("ABORTA: r4_entradas.json ya lleva las ediciones de la maestra; corre antes r4_reune.py")
E = {e["id"]: e for e in dato["entradas"]}


def prosa(ident, viejo, nuevo, motivo):
    E[ident].setdefault("prosa", []).append([viejo, nuevo, motivo])


def cambia_prosa(ident, viejo_antes, nuevo, motivo):
    """Sustituye el texto nuevo del cambio de prosa de `ident` cuyo texto viejo es `viejo_antes`."""
    ps = [p for p in E[ident].get("prosa") or [] if p[0] == viejo_antes]
    assert len(ps) == 1, (ident, viejo_antes[:60])
    ps[0][1:] = [nuevo, ps[0][2] + f". {motivo}"]


def marca(ident, viejo, nuevo, k=0):
    """En la marca k de `ident`, sustituye `viejo` (cualquier blanco casa con cualquier otro)."""
    m = E[ident]["marcas"][k]
    halla = list(re.finditer(L.flexible(viejo), m))
    assert len(halla) == 1, (ident, viejo[:60], len(halla))
    h = halla[0]
    E[ident]["marcas"][k] = m[:h.start()] + nuevo + m[h.end():]


def nota(ident, viejo, nuevo):
    t = E[ident].get("nota") or ""
    assert t.count(viejo) == 1, (ident, viejo[:60])
    E[ident]["nota"] = t.replace(viejo, nuevo)


# --------------------------------------------------------------------------- #
# Las cifras, de los datos
# --------------------------------------------------------------------------- #
_js = (SALIDAS / "cap6_datos.js").read_text("utf-8")
DATOS = json.loads(_js.split("const DATOS_CAP6 = ", 1)[1].split(";\nconst SERIES_CAP6 = ", 1)[0])
_tab = {z["id"]: z for z in DATOS["backtest"]["tabla"]}
_a, _b = _tab["sarima"]["rmse_origenes"], _tab["auto"]["rmse_origenes"]
GANA = sum(x < y for x, y in zip(_a, _b))
EMPATA = sum(x == y for x, y in zip(_a, _b))
PIERDE = sum(x > y for x, y in zip(_a, _b))
assert (len(_a), GANA, EMPATA, PIERDE) == (61, 28, 17, 16), (len(_a), GANA, EMPATA, PIERDE)
_gana = [g for g in DATOS["backtest"]["gana_por_origen"] if g["id"] == "auto"][0]["gana_sarima"]
assert f"{_gana:.1f}" == "45.9" and round(100 * GANA / 61, 4) == round(_gana, 4)
_ev = json.loads((SALIDAS / "cap6_evaluacion.json").read_text("utf-8"))["origen_movil"]["ventanas"]
_r = [d / e for e, d in zip(_ev["expansiva"]["rmse_h"], _ev["deslizante_72"]["rmse_h"])]
H_MAX = max(range(12), key=lambda i: _r[i]) + 1
PCT_MAX, PCT_12 = f"{100 * (_r[H_MAX - 1] - 1):.1f}", f"{100 * (_r[11] - 1):.0f}"
assert (H_MAX, PCT_MAX, PCT_12) == (11, "11.4", "10"), (H_MAX, PCT_MAX, PCT_12)

# --------------------------------------------------------------------------- #
# Lote A (M1–M6)
# --------------------------------------------------------------------------- #
# A1 · J1 · c6-m6-60: la tendencia con indicadoras sí extrapola, y se pasa
prosa("c6-m6-60",
      "), y un modelo que solo sabe interpolar\n        —vecinos en el espacio de los rezagos, una tendencia con "
      "indicadoras, un polinomio— no sabe llegar hasta ahí.",
      "). Los vecinos solo devuelven valores ya\n        vistos y el polinomio se desploma fuera del tramo en que se "
      "ajustó: ninguno llega hasta ahí. La tendencia con\n        indicadoras sí extrapola, pero prolonga una recta y "
      "se pasa en los $24$ meses.",
      f"{M}, J1 del verificador A: una tendencia con indicadoras sí extrapola (es lo que hace una recta) y "
      "sobrepronostica los 24 meses del bloque final (error medio −0.0841 en log; 8 de sus 24 pronósticos superan el "
      "máximo del desarrollo): vR4A_tendencia.out. Los vecinos no pasan del máximo visto y el polinomio se desploma")
marca("c6-m6-60",
      "), y un modelo que solo sabe interpolar —vecinos en el espacio de los rezagos, una tendencia con indicadoras, "
      "un polinomio— no sabe llegar hasta ahí.",
      "). Los vecinos solo devuelven valores ya vistos y el polinomio se desploma fuera del tramo en que se ajustó: "
      "ninguno llega hasta ahí. La tendencia con indicadoras sí extrapola, pero prolonga una recta y se pasa en los "
      "$24$ meses.")
E["c6-m6-60"]["afirmacion"] = (
    "Lo que engaña en el montaje es que el bloque final obliga a extrapolar: sus 24 meses superan el máximo de su mes "
    "en el desarrollo y 6 superan cualquier valor del desarrollo; los vecinos solo devuelven valores ya vistos y el "
    "polinomio se desploma, de modo que no llegan, y la tendencia con indicadoras extrapola una recta y se pasa en los "
    "24 meses; las dos validaciones prueban cada punto a un paso de lo ya visto y no lo avisan.")
E["c6-m6-60"]["nota"] += (
    " Tras el verificador A (J1): la frase decía que la tendencia con indicadoras «solo sabe interpolar» y «no sabe "
    "llegar»; sí extrapola y sobrepronostica los 24 meses (error medio −0.0841 en log; pendiente anual 0.1251 frente a "
    "un crecimiento real de 0.1118 en 1958–1960); 8 de sus 24 pronósticos superan el máximo global del desarrollo. El "
    "vecino más próximo no pasa del máximo visto (6.2246) y el polinomio da pronósticos de −25.81 a 5.74 en log "
    "(diagnostico/cap6/comprobaciones/vR4A_tendencia.out).")

# A2 · J2 · c6-m4-12: el MAPE con y fijo era simétrico; la asimetría del sMAPE es nueva, no heredada
cambia_prosa("c6-m4-12",
             "sigue penalizando más la subpredicción que la sobrepredicción, su cota",
             "con el valor observado fijo —donde el MAPE sí era\n          simétrico— penaliza más la subpredicción "
             "que la sobrepredicción del mismo tamaño, su cota",
             f"{M}, J2 del verificador A: «sigue» atribuía al MAPE un castigo mayor a la subpredicción, lo contrario "
             "de lo que muestra el módulo (con el pronóstico fijo el MAPE castiga más la sobrepredicción; con el "
             "observado fijo es simétrico)")
marca("c6-m4-12",
      "sigue penalizando más la subpredicción que la sobrepredicción del mismo tamaño",
      "con el valor observado fijo —donde el MAPE sí era simétrico— penaliza más la subpredicción que la "
      "sobrepredicción del mismo tamaño")
E["c6-m4-12"]["nota"] += (" Tras el verificador A (J2): con el valor observado fijo en 100 el MAPE da 50 al "
                          "quedarse 50 por debajo y 50 al pasarse 50 (simétrico), y el sMAPE 66.67 y 40; la prosa ya "
                          "no dice que el sMAPE «siga» la asimetría del MAPE.")

# A3 · J3 · c6-m6-08: «se queda corto» se leía como «subestima»
prosa("c6-m6-08", "el $k$-fold se queda corto y el origen móvil promete",
      "el $k$-fold se equivoca hacia el lado seguro —promete más error\n        del que hubo— y el origen móvil promete",
      f"{M}, J3 del verificador A: «se queda corto», dicho de una estimación del error, se lee como «subestima», lo "
      "contrario de lo que pasa; como la intro del simulador")
marca("c6-m6-08", "el $k$-fold se queda corto",
      "el $k$-fold se equivoca hacia el lado seguro —promete más error del que hubo—")
E["c6-m6-08"]["afirmacion"] = (
    "Con una regresión sobre rezagos el k-fold se equivoca hacia el lado seguro (promete más error del que hubo) y el "
    "origen móvil promete de más solo un 13.6 %, porque el modelo pronostica desde el nivel reciente y lo sigue cuando "
    "sube.")

# A4 · c6-m1-24: la cita del título del recuadro del AICc era redundante con la de c6-m1-25 (§7.5).
# Se funde: el título queda sin marca y la fila c6-m1-24 del inventario la cubre c6-m1-25. Los cambios de
# prosa del recuadro, que viajaban con c6-m1-24, pasan a c6-m1-25.
_m124 = E.pop("c6-m1-24")
dato["entradas"] = [e for e in dato["entradas"] if e["id"] != "c6-m1-24"]
E["c6-m1-25"].setdefault("prosa", [])[:0] = _m124.get("prosa") or []
E["c6-m1-25"]["inventario"] = list(dict.fromkeys((E["c6-m1-25"].get("inventario") or []) + ["c6-m1-24"]))
dato.setdefault("fundidas", {})["c6-m1-24"] = (
    "maestra (tras el verificador A): la cita de FPP3 §9.6 en el título en negrita del recuadro del AICc repetía lo "
    "que la frase siguiente (c6-m1-25) dice con su cita (§7.5): el título queda sin marca y la fila la cubre c6-m1-25")

# A4 · c6-m3-09: la cita visible cubría la mitad del MAE; la del RMSE es la p. 191 (ya fuente adicional)
marca("c6-m3-09", "la mediana minimizaría el MAE esperado y la media el RMSE esperado{{C|p. 211}}",
      "la mediana minimizaría el MAE esperado{{C|p. 211}} y la media el RMSE esperado{{C|p. 191}}")
nota("c6-m3-09", "La cita visible (p. 211) respalda la mitad del MAE",
     "Tras el verificador A, cada mitad lleva su cita visible: la p. 211 respalda la mitad del MAE")

# A4 · M1, frase sin marca: comparación de frecuencia sin fuente
prosa("c6-m1-04", "una confusión\n        de vocabulario que arruina más evaluaciones que cualquier error de cálculo.",
      "una confusión\n        de vocabulario.",
      f"{M}, verificador A (§3): «arruina más evaluaciones que cualquier error de cálculo» es una comparación de "
      "frecuencia sin fuente, del mismo tipo que «el error más común» que la ronda retiró en c6-m1-06")

# A4 · c6-m6-07: «eslogan» supone una afirmación muy repetida, que la ronda ya retiró en c6-m6-06
prosa("c6-m6-07", "El patrón no es el del eslogan.", "El patrón no es el que se plantea.",
      f"{M}, verificador A (§3): «eslogan» supone una afirmación muy repetida, la misma frecuencia sin fuente que se "
      "retiró en c6-m6-06 («Una afirmación frecuente» → «Se plantea»). El título del <h3> no se toca (títulos fuera de "
      "alcance)")
marca("c6-m6-07", "El patrón no es el del eslogan.", "El patrón no es el que se plantea.")

# --------------------------------------------------------------------------- #
# Lote B (M7–M12)
# --------------------------------------------------------------------------- #
# B1 · M8: el SARIMA gana 28, empata 17 (cuando auto.arima elige el airline) y pierde 16
prosa("c6-m8-69",
      "en el RMSE de los doce horizontes de cada origen solo le gana en el $45.9\\,\\%$ de los\n          orígenes, y",
      f"en el RMSE de los doce horizontes de cada origen le gana en ${GANA}$ de los ${len(_a)}$\n          orígenes "
      f"($45.9\\,\\%$), pierde en ${PIERDE}$ y empata en ${EMPATA}$, y",
      f"{M}, B1 (Medio, verificador B): «solo» y «menos de la mitad» mezclaban empates con derrotas; con los datos "
      f"(backtest.tabla, RMSE por origen) el SARIMA gana {GANA}, empata {EMPATA} (los orígenes en que auto.arima "
      f"elige el airline) y pierde {PIERDE}")
marca("c6-m8-69",
      "en el RMSE de los doce horizontes de cada origen solo le gana en el $45.9\\,\\%$ de los orígenes, y",
      f"en el RMSE de los doce horizontes de cada origen le gana en ${GANA}$ de los ${len(_a)}$ orígenes "
      f"($45.9\\,\\%$), pierde en ${PIERDE}$ y empata en ${EMPATA}$, y")
E["c6-m8-69"]["afirmacion"] = (
    f"Frente a auto.arima, el SARIMA gana en {GANA} de los 61 orígenes (45.9 %; RMSE de los doce horizontes de cada "
    f"origen), pierde en {PIERDE} y empata en {EMPATA}, y el contraste no rechaza a ningún horizonte: p = 0.9662, "
    "0.4245 y 0.2744 en h = 1, 6 y 12.")
E["c6-m8-69"]["nota"] += (f" Tras el verificador B (B1): la prosa dice ya {GANA}, {PIERDE} y {EMPATA}, leídos de "
                          "backtest.tabla (rmse_origenes) por r4_ediciones_maestra.py, como los cuenta el simulador.")
prosa("c6-m8-69",
      "<td>$\\mathbf{45.9\\,\\%}$</td></tr>",
      f"<td>$\\mathbf{{45.9\\,\\%}}$ (${EMPATA}$ empates)</td></tr>",
      f"{M}, B1: la tabla ponía el 45.9 % en negrita sin decir que en {EMPATA} orígenes los dos hacen el mismo "
      "pronóstico")
prosa("c6-m8-67",
      "ningún horizonte, el SARIMA solo le gana en el $45.9\\,\\%$ de los orígenes —menos\n        de la mitad— y tarda",
      f"ningún horizonte; en los ${len(_a) - EMPATA}$ orígenes en que <code>auto.arima</code> no elige el\n        <em>airline</em>, el "
      f"SARIMA gana ${GANA}$ y pierde ${PIERDE}$, y tarda",
      f"{M}, B1 (Medio, verificador B): el estudiante leía que auto.arima gana la mayoría de las veces; gana {PIERDE} "
      f"de 61 y empata {EMPATA}")
marca("c6-m8-67",
      "No hay diferencia significativa a ningún horizonte, el SARIMA solo le gana en el $45.9\\,\\%$ de los orígenes "
      "—menos de la mitad—",
      f"No hay diferencia significativa a ningún horizonte; en los ${len(_a) - EMPATA}$ orígenes en que "
      f"<code>auto.arima</code> no elige el <em>airline</em>, el SARIMA gana ${GANA}$ y pierde ${PIERDE}$")
E["c6-m8-67"]["afirmacion"] = (
    f"Entre el SARIMA y auto.arima no hay diferencia significativa a ninguno de los doce horizontes; en los "
    f"{len(_a) - EMPATA} orígenes en que auto.arima no elige el airline, el SARIMA gana {GANA} y pierde {PIERDE}.")
nota("c6-m8-67", "«menos de la mitad» es cierto, pero ver la observación sobre los empates.",
     "tras el verificador B (B1), la prosa ya no dice «menos de la mitad» y da las tres cuentas, leídas de los datos.")

# B3 · c6-m9-08: la geometría de la banda con el centro desplazado
prosa("c6-m9-08",
      "La banda de\n        $\\pm 1.28\\sigma$ se queda del lado equivocado y la de $\\pm 1.96\\sigma$ todavía alcanza.",
      "Con el centro\n        tan desplazado, el borde de la banda de $\\pm 1.28\\sigma$ queda casi encima del valor "
      "típico, así que cerca\n        de la mitad de los valores cae fuera, y la de $\\pm 1.96\\sigma$ todavía deja "
      "margen.",
      f"{M}, B3 (Medio, verificador B): con el centro desplazado unas 1.2σ el borde de la banda del 80 % está casi "
      "encima del valor típico, no «del lado equivocado»; la cobertura medida es 46.0 %")
marca("c6-m9-08",
      "La banda de $\\pm 1.28\\sigma$ se queda del lado equivocado y la de $\\pm 1.96\\sigma$ todavía alcanza{{F|§5.5}}",
      "Con el centro tan desplazado, el borde de la banda de $\\pm 1.28\\sigma$ queda casi encima del valor típico, "
      "así que cerca de la mitad de los valores cae fuera, y la de $\\pm 1.96\\sigma$ todavía deja margen{{F|§5.5}}")
E["c6-m9-08"]["afirmacion"] = (
    "Con los multiplicadores de la normal (±1.28σ para el 80 % y ±1.96σ para el 95 %), un centro desplazado unas "
    "1.2σ deja el borde de la banda del 80 % casi encima del valor típico, de modo que cerca de la mitad de los valores "
    "cae fuera, mientras la del 95 % todavía deja margen.")
nota("c6-m9-08", "Que con un centro desplazado 1.22σ la banda del 80 % quede mal situada y la del 95 % todavía alcance",
     "Que con un centro desplazado unas 1.2σ el borde de la banda del 80 % quede casi encima del valor típico (y "
     "cerca de la mitad caiga fuera) y la del 95 % todavía deje margen")

# B4 · c6-m9-61: el 1.22 no se reproducía con las dos cifras de la frase
prosa("c6-m9-61", "($31.84$): $1.22\\sigma$.", "($31.84$): unas $1.2$ veces esa $\\sigma$.",
      f"{M}, B4 (J1 del verificador B): 38.68 / 31.84 da 1.2148, que se lee 1.21; el 1.22 salía de las cifras sin "
      "redondear (1.2151). Se dice «unas 1.2 veces», que vale con las dos")
marca("c6-m9-61", "($31.84$): $1.22\\sigma$.", "($31.84$): unas $1.2$ veces esa $\\sigma$.")
E["c6-m9-61"]["afirmacion"] = E["c6-m9-61"]["afirmacion"].replace("es decir, 1.22σ.", "es decir, unas 1.2 veces esa σ.")
assert "unas 1.2 veces" in E["c6-m9-61"]["afirmacion"]
nota("c6-m9-61", "el 1.22 no se reproduce con las cifras redondeadas de la propia frase (ver observaciones).",
     "el 1.22 no se reproducía con las cifras redondeadas de la propia frase: tras el verificador B la prosa dice «unas "
     "1.2 veces esa σ».")

# B4 · c6-m8-12: dm.test sí avisa, y su salida dice el horizonte
prosa("c6-m8-12", "pidió y cambia el $p$-valor sin que nadie se entere.",
      "pidió y cambia el $p$-valor: la única señal es el aviso y la línea <code>Forecast horizon = 1</code> de la "
      "salida.",
      f"{M}, B4 (J2 del verificador B): dm.test emite un aviso y su salida impresa dice «Forecast horizon = 1» "
      "(vR4B_software.out); «sin que nadie se entere» solo es cierto si se ignoran las dos señales")
marca("c6-m8-12", "cambia el $p$-valor sin que nadie se entere",
      "cambia el $p$-valor: la única señal es el aviso y la línea <code>Forecast horizon = 1</code> de la salida")
nota("c6-m8-12", '«Sin que nadie se entere» es un poco fuerte (el aviso se emite y el objeto devuelto dice h = 1), pero describe lo que pasa si el aviso se ignora.',
     'La prosa decía que el p-valor cambiaba «sin que nadie se entere»; como el aviso se emite y el objeto devuelto dice h = 1, dice ahora que la única señal es el aviso y la línea «Forecast horizon = 1» de la salida (B4 de la maestra).')   # añadido el 2026-12-06: la nota citaba la frase retirada
E["c6-m8-12"]["afirmacion"] = (
    "Con h > 1, el estimador de varianza por defecto de dm.test (acf) puede salir negativo; entonces la función avisa "
    "y repite el cálculo con h = 1, que no es lo que se pidió y cambia el p-valor; la única señal es el aviso y la "
    "línea «Forecast horizon = 1» de la salida.")

# B4 · c6-m8-64: son doce autocovarianzas (rezagos 0 a 11)
prosa("c6-m8-64", "la varianza se estima con\n        $11$ autocovarianzas y es poco fiable",
      "la varianza se estima con\n        las autocovarianzas hasta el rezago $11$ y es poco fiable",
      f"{M}, B4 (J3 del verificador B): el estimador usa las autocovarianzas de los rezagos 0 a 11, doce en total")
marca("c6-m8-64", "la varianza se estima con $11$ autocovarianzas",
      "la varianza se estima con las autocovarianzas hasta el rezago $11$")
E["c6-m8-64"]["afirmacion"] = E["c6-m8-64"]["afirmacion"].replace(
    "se estima con 11 autocovarianzas", "se estima con las autocovarianzas hasta el rezago 11")
assert "hasta el rezago 11" in E["c6-m8-64"]["afirmacion"]

# B4 · c6-m7-64: «hasta» se leía como máximo, y el máximo está en h = 11 (de los datos)
prosa("c6-m7-64", "hasta un $10\\,\\%$ en $h = 12$.",
      f"hasta un ${PCT_MAX}\\,\\%$ en $h = {H_MAX}$ —en $h = 12$, la columna de la tabla, es un ${PCT_12}\\,\\%$—.",
      f"{M}, B4 (J4 del verificador B): el cociente deslizante/expansiva es 1.114 en h = 11 y 1.101 en h = 12; "
      "«hasta» se lee como máximo. Cifras leídas de cap6_evaluacion.json (origen_movil.ventanas.*.rmse_h)")
marca("c6-m7-64", "hasta un $10\\,\\%$ en $h = 12$",
      f"hasta un ${PCT_MAX}\\,\\%$ en $h = {H_MAX}$ —en $h = 12$, la columna de la tabla, es un ${PCT_12}\\,\\%$—")
E["c6-m7-64"]["afirmacion"] = (
    "A h = 1 las dos ventanas empatan (RMSE de 10.35 con la expansiva y 10.31 con la deslizante, 0.04 a favor de la "
    f"deslizante); la diferencia se abre con el horizonte hasta un {PCT_MAX} % en h = {H_MAX}, y en h = 12 es un "
    f"{PCT_12} % (22.61 frente a 24.89).")
nota("c6-m7-64", "«Hasta un 10 % en h = 12» describe el valor a h = 12; el cociente es mayor a h = 11 (1.114, "
     "backtest/origen_movil.ventanas.rmse_h), así que la frase no afirma un máximo.",
     "Tras el verificador B (J4), la prosa da el máximo (11.4 % en h = 11, cociente 1.114) y el valor de la columna "
     "de la tabla (10 % en h = 12), leídos de origen_movil.ventanas.*.rmse_h.")

# B4 · c6-m7-07: un patrón, no una causa
prosa("c6-m7-07", "Tiene\n        sentido: para acertar", "Una\n        explicación plausible: para acertar",
      f"{M}, B4 (J5 del verificador B): la tabla muestra un patrón, no la causa (la nota del lector ya lo proponía)")
marca("c6-m7-07", "Tiene sentido: para acertar", "Una explicación plausible: para acertar")
nota("c6-m7-07", 'si el redactor prefiere una frase que no afirme la causa, «Una explicación plausible:» en lugar de «Tiene sentido:» bastaría.',
     'por eso la prosa ya no afirma la causa: dice «Una explicación plausible:» donde decía «Tiene sentido:» (B4 de la maestra).')   # añadido el 2026-12-06: la nota seguía proponiendo lo ya hecho

# B4 · c6-m10-60: la cita de ?Nile, donde la ayuda dice lo que se le atribuye
prosa("c6-m10-60", "con el escalón de 1899 que estudió el Capítulo 4.",
      "con el cambio de nivel que la ayuda de R sitúa cerca de 1898 y que el Capítulo 4 modeló como un escalón\n"
      "        desde 1899.",
      f"{M}, B4 (J6 del verificador B): la ayuda de Nile dice «cerca de 1898»; el 1899 es la observación que eligió el "
      "Capítulo 4. La cita queda pegada a lo que la ayuda dice")
marca("c6-m10-60", "el caudal anual del Nilo, con el escalón de 1899 que estudió el Capítulo 4{{R|§Description}}",
      "el caudal anual del Nilo, con el cambio de nivel que la ayuda de R sitúa cerca de 1898{{R|§Description}}")
E["c6-m10-60"]["veredicto"] = "respaldada"
E["c6-m10-60"]["afirmacion"] = ("El Nilo es el caudal anual del río medido en Asuán (1871–1970), con un cambio de "
                                "nivel aparente que la ayuda de R de la serie sitúa cerca de 1898.")
E["c6-m10-60"]["nota"] = (
    "La ayuda de R de Nile (§Description) da la serie (caudal anual en Asuán, de 1871 a 1970) y el cambio aparente "
    "cerca de 1898. Tras el verificador B (J6), la marca acaba ahí: que el Capítulo 4 lo modelara como un escalón "
    "desde 1899 (observación 29) queda fuera de la marca y lo registra el cap. 4 (c4-m8-12). La ayuda remite a Cobb "
    "(1978) para ese cambio y da a Durbin y Koopman (2001) como procedencia de los datos (§Source): ninguna de las dos "
    "obras se cita (D10; c4-m1-15, c4-m8-12, c4-m10-83).")

# B4 · c6-m9-16: el 3.62 % es de residuales centrados; la banda no se centra (4.35 %), y sigue bajo el 5 %
prosa("c6-m9-16", "de los residuales estandarizados,\n          menos del $5\\,\\%$ nominal,",
      "de los residuales estandarizados,\n          menos del $5\\,\\%$ nominal —también sin restarles la media, "
      "como se construye la banda—,",
      f"{M}, B4 (J7 del verificador B): el 3.62 % es de residuales centrados, como los calcula el bloque del módulo; "
      "con la banda tal como se construye (sin centrar) quedan fuera 6 de 138, el 4.35 %, que sigue por debajo del 5 % "
      "(vR4B_trm_colas.out). Sin cifra nueva en la prosa")
marca("c6-m9-16", "de los residuales estandarizados, menos del $5\\,\\%$ nominal,",
      "de los residuales estandarizados, menos del $5\\,\\%$ nominal —también sin restarles la media, como se "
      "construye la banda—,")
E["c6-m9-16"]["nota"] += (" Tras el verificador B (J7): sin centrar (r/s, como la banda) quedan fuera 6 de 138 "
                          "(4.35 %), también por debajo del 5 %; la prosa lo dice sin cifra nueva.")

# B4 · J8 · notas del registro que atribuían a obras sin texto lo que nadie leyó
nota("c6-m8-07", "Que los d_i a horizonte h estén autocorrelacionados hasta ese orden es el fundamento de Diebold y "
     "Mariano (1995), sin texto en la caché: no se cita.",
     "Por qué los d_i a horizonte h están autocorrelacionados hasta ese orden no lo dice ninguna fuente leída: no se "
     "cita.")
nota("c6-m10-09", "es la misma modificación de muestra pequeña.",
     "la modificación se ve en el código de dm.test, que multiplica el estadístico por un factor que depende de n y "
     "de h (comprobado ejecutando, R4_verificacion_B.md §4).")

dato["para_r5"] += [
    "[maestra] B2 se corrigió ya en la R4 (retro y pista de la pregunta del M8 en chapter.js, con las cuentas leídas "
    "de los datos). Queda para la R5 la retro de la última opción de esa pregunta («Diebold–Mariano está diseñado "
    "precisamente para errores autocorrelacionados»).",
    "[maestra] El <h3> del M6 «La versión medida, que es más fina que el eslogan» y la retro del quiz del M6 siguen "
    "diciendo «eslogan»; la prosa del módulo ya no (verificador A).",
]
dato["ediciones_maestra"] = True
ENTRADAS.write_text(json.dumps(dato, ensure_ascii=False, indent=1), "utf-8")
marcas = [{"id": e["id"], "prosa": e.get("prosa") or [], "marcas": e["marcas"]} for e in dato["entradas"]]
(AQUI / "r4_marcas.json").write_text(json.dumps(marcas, ensure_ascii=False, indent=1) + "\n", "utf-8")
print(f"OK: {len(marcas)} entradas; {sum(len(m['prosa']) for m in marcas)} cambios de prosa; "
      f"{sum(len(m['marcas']) for m in marcas)} piezas de marca · M8: gana {GANA}, empata {EMPATA}, pierde {PIERDE} · "
      f"M7: {PCT_MAX} % en h = {H_MAX}, {PCT_12} % en h = 12")
