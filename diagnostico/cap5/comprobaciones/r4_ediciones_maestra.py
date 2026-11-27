#!/usr/bin/env python3
"""
r4_ediciones_maestra.py — correcciones de la R4 del capítulo 5 tras los verificadores

Los dos verificadores independientes (`diagnostico/cap5/R4_verificacion_A.md`, M1–M7,
y `R4_verificacion_B.md`, M8–M11 y armazón) hallaron 4 Medios y una veintena de
Bajos; la sesión maestra pidió corregirlos. Este guion los aplica sobre
`bibliografia/_local/herramientas/cap5/r4_entradas.json` (fuera de git: lleva los
literales) y reescribe `r4_marcas.json` (en git). No escribe ningún literal: la
única fuente nueva (c5-m10-09, FPP3 §9.6) copia su cita de la entrada c5-m6-03,
que ya la tenía comprobada.

Orden:  r4_reune.py → r4_ediciones_maestra.py → r4_marca.py → ensamblado 5 y 6 → r4_registro.py
(r4_reune.py rehace r4_entradas.json desde las propuestas; este guion se niega a
correr dos veces sobre el mismo archivo).

Las cifras nuevas de la prosa salen de las salidas de R que esta misma ronda pone
en los bloques de código (M6: la rejilla a menos de 2 puntos; M8: Ljung–Box con
14 rezagos), comprobadas con el verificador de bloques.

Uso:  python3 diagnostico/cap5/comprobaciones/r4_ediciones_maestra.py
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import r4_lib as L  # noqa: E402

AQUI = pathlib.Path(__file__).resolve().parent
ENTRADAS = L.RAIZ / "bibliografia" / "_local" / "herramientas" / "cap5" / "r4_entradas.json"
M = "maestra (tras los verificadores)"

dato = json.loads(ENTRADAS.read_text("utf-8"))
if dato.get("ediciones_maestra"):
    sys.exit("ABORTA: r4_entradas.json ya lleva las ediciones de la maestra; corre antes r4_reune.py")
E = {e["id"]: e for e in dato["entradas"]}


def prosa(ident, viejo, nuevo, motivo):
    E[ident].setdefault("prosa", []).append([viejo, nuevo, motivo])


def cambia_prosa(ident, viejo_antes, viejo, nuevo, motivo):
    """Sustituye el cambio de prosa de `ident` cuyo texto viejo es `viejo_antes`."""
    ps = [p for p in E[ident].get("prosa") or [] if p[0] == viejo_antes]
    assert len(ps) == 1, (ident, viejo_antes[:60])
    ps[0][:] = [viejo, nuevo, motivo]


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
# Lote A (M1–M7)
# --------------------------------------------------------------------------- #
# J1 · Medio · c5-m1-01: «el mejor» solo lo es dentro del tope p + q ≤ 5 de auto.arima
prosa("c5-m1-01",
      r"El mejor modelo ARIMA no estacional sobre $\log(\text{AirPassengers})$, un ARIMA($0,1,5$) elegido por "
      r"búsqueda exhaustiva, dejaba",
      "El ARIMA no estacional que se eligió allí sobre\n        $\\log(\\text{AirPassengers})$ con búsqueda "
      "exhaustiva —dentro del tope de cinco términos ARMA de <code>auto.arima()</code>—,\n        un ARIMA($0,1,5$), "
      "dejaba",
      f"{M}, J1 del verificador A: el ARIMA(0,1,5) es el mejor solo dentro del tope max.order = 5 (p + q + P + Q) de "
      "auto.arima (su ayuda, §Arguments); sin ese tope, R elige un ARIMA(3,1,3) con deriva con un AICc 27 puntos "
      "menor (R4_verificacion_A.md, §4). La conclusión del módulo no cambia")
marca("c5-m1-01",
      r"[[c5-m1-01]]El mejor modelo ARIMA no estacional sobre $\log(\text{AirPassengers})$, un ARIMA($0,1,5$) elegido "
      r"por búsqueda exhaustiva, dejaba",
      "[[c5-m1-01]]El ARIMA no estacional que se eligió allí sobre $\\log(\\text{AirPassengers})$ con búsqueda "
      "exhaustiva —dentro del tope de cinco términos ARMA de <code>auto.arima()</code>—, un ARIMA($0,1,5$), dejaba")
E["c5-m1-01"]["afirmacion"] = (
    "El ARIMA no estacional que se eligió allí sobre log(AirPassengers) con auto.arima exhaustivo (sin pasos, "
    "sin aproximación, sin parte estacional y con su tope p + q ≤ 5) es un ARIMA(0,1,5); sus residuales tienen "
    "autocorrelación muestral de 0.7245 en el rezago 12 y de 0.6727 en el 24, y la estructura sobrante más fuerte "
    "está en los múltiplos de 12 (12, 24 y 36), aunque otros rezagos también salen de la banda.")
E["c5-m1-01"]["nota"] += (" Tras el verificador A (J1): la prosa dice ya el tope de auto.arima (max.order = 5, "
                          "§Arguments de su ayuda); sin él, R elige un ARIMA(3,1,3) con deriva (AICc −288.41 frente a "
                          "−261.45), que deja también ρ̂12 = 0.717 y ρ̂24 = 0.620. La frase gemela del M7 («Allí el "
                          "mejor ARIMA no estacional…», sin marcar) se corrigió igual.")
prosa("c5-m1-01",
      "Allí el mejor ARIMA no estacional sobre esta misma serie era un ARIMA($0,1,5$)",
      "Allí el ARIMA no estacional elegido sobre esta misma\n          serie era un ARIMA($0,1,5$)",
      f"{M}, J1 del verificador A (frase gemela del M7, sin marcar): «el mejor» solo lo es dentro del tope de "
      "auto.arima")

# J2 · Medio · c5-m6-07 y c5-m6-53: en la rejilla hay seis a menos de 2 puntos, uno con k = 2
VIEJO_M6 = ("Los cuatro primeros están dentro de $1.7$ puntos de AICc, así que la evidencia no separa mucho; lo que "
            "decide en favor del más simple es que los tres competidores gastan uno o dos parámetros más para no "
            "mejorar el diagnóstico.")
NUEVO_M6 = ("Los cuatro primeros de la tabla están dentro de $1.7$ puntos de AICc, y en la rejilla hay seis modelos a menos de "
            "$2$ puntos del\n        <em>airline</em> —el bloque de código los lista—, por debajo de ese umbral: la "
            "evidencia no los separa mucho. Lo que\n        decide en favor del <em>airline</em> es que ninguno cambia "
            "el diagnóstico —todos pasan Ljung–Box— y cinco de los seis\n        gastan uno o dos parámetros más; el "
            "sexto, el ($1,1,0$)($0,1,1$)$_{12}$, tiene dos, como el <em>airline</em>, y deja\n        un Ljung–Box "
            "peor ($p = 0.0761$ frente a $0.2330$).")
cambia_prosa("c5-m6-07",
             "Los cuatro primeros están dentro de $1.7$ puntos de AICc, así\n        que la evidencia no separa mucho;",
             VIEJO_M6, NUEVO_M6,
             f"{M}, J2 del verificador A: en la rejilla de 36 hay seis modelos a menos de 2 puntos del airline, no tres, "
             "y uno, el (1,1,0)(0,1,1)12, tiene los mismos dos parámetros (lo deja un Ljung–Box peor). Las cifras las "
             "imprime ahora el bloque de R del módulo. «Por debajo de ese umbral» declara la convención del curso (D9)")
E["c5-m6-07"]["marcas"] = [
    "[[c5-m6-07]]Los cuatro primeros de la tabla están dentro de $1.7$ puntos de AICc, y en la rejilla hay seis modelos a "
    "menos de $2$ puntos del <em>airline</em> —el bloque de código los lista—, por debajo de ese umbral: la evidencia "
    "no los separa mucho[[/]]."]
E["c5-m6-07"]["afirmacion"] = (
    "Los cuatro primeros modelos de la tabla están a menos de 1.7 puntos de AICc del mejor, y en la rejilla de 36 hay seis a "
    "menos de 2 puntos del airline (umbral de convención del curso): el AICc no los separa mucho.")
E["c5-m6-07"]["nota"] = (
    "Cifras de R, que imprime el bloque del módulo: a 1.4178, 1.6144, 1.6281, 1.6468, 1.9095 y 1.9110 puntos del "
    "airline están (2,1,1)(0,1,1), (0,1,1)(1,1,1), (1,1,1)(0,1,1), (1,1,2)(0,1,1), (1,1,0)(0,1,1) y (0,1,2)(0,1,1). "
    "El umbral de 2 puntos es convención del curso, como c4-m6-08 y c4-m7-14.")
E["c5-m6-53"]["marcas"] = [
    "[[c5-m6-53]]Lo que decide en favor del <em>airline</em> es que ninguno cambia el diagnóstico —todos pasan "
    "Ljung–Box— y cinco de los seis gastan uno o dos parámetros más{{C|p. 8}}; el sexto, el ($1,1,0$)($0,1,1$)$_{12}$, "
    "tiene dos, como el <em>airline</em>, y deja un Ljung–Box peor ($p = 0.0761$ frente a $0.2330$)[[/]]."]
E["c5-m6-53"]["afirmacion"] = (
    "Entre los modelos que el AICc no separa del airline, ninguno cambia el diagnóstico; cinco gastan uno o dos "
    "parámetros más, y el sexto, con los mismos dos parámetros, deja un Ljung–Box peor: por parsimonia se queda el "
    "airline.")
E["c5-m6-53"]["nota"] = (
    "Cryer y Chan (p. 8) enuncian el principio de parsimonia (el modelo con el menor número de parámetros que "
    "represente bien la serie): es la idea de c3-m4-10 y respalda que, entre modelos parecidos, sobren los que gastan "
    "más parámetros. Lo demás sale de R (bloque del módulo): k = 4, 3, 3, 4, 2 y 3 frente a 2; Ljung–Box(24) p = "
    "0.1371, 0.2271, 0.2453, 0.1849, 0.0761 y 0.2254 frente a 0.2330 (todos pasan al 5 %). Que el (1,1,0)(0,1,1)12, "
    "con los mismos dos parámetros, se descarte por su Ljung–Box peor es lectura del capítulo, no de la fuente.")
prosa("c5-m6-53",
      "unique(res$nobs)      # todos iguales: la comparacion es legitima\n#&gt; [1] 131",
      "unique(res$nobs)      # todos iguales: la comparacion es legitima\n#&gt; [1] 131\n"
      "# A menos de 2 puntos de AICc del mejor (umbral de convencion del curso)\n"
      "res$delta &lt;- res$aicc - min(res$aicc)\n"
      "cerca &lt;- res[res$delta &lt; 2, c(\"modelo\", \"k\", \"delta\", \"lb\")]\n"
      "cerca &lt;- cerca[order(cerca$delta), ]\n"
      "cerca[, c(\"delta\", \"lb\")] &lt;- round(cerca[, c(\"delta\", \"lb\")], 4)\n"
      "cerca\n"
      "#&gt;                modelo k  delta     lb\n"
      "#&gt; 6  (0,1,1)(0,1,1)[12] 2 0.0000 0.2330\n"
      "#&gt; 30 (2,1,1)(0,1,1)[12] 4 1.4178 0.1371\n"
      "#&gt; 8  (0,1,1)(1,1,1)[12] 3 1.6144 0.2271\n"
      "#&gt; 18 (1,1,1)(0,1,1)[12] 3 1.6281 0.2453\n"
      "#&gt; 22 (1,1,2)(0,1,1)[12] 4 1.6468 0.1849\n"
      "#&gt; 14 (1,1,0)(0,1,1)[12] 2 1.9095 0.0761\n"
      "#&gt; 10 (0,1,2)(0,1,1)[12] 3 1.9110 0.2254",
      f"{M}, J2 del verificador A: el bloque de R imprime los modelos a menos de 2 puntos del mejor, que la prosa "
      "cuenta (salida real de R 4.6.0 con forecast 9.0.2, comprobada con el verificador de bloques)")

# J3 · c5-m4-11: la cita de FPP3 tras «del Capítulo 4», no tras la lista de etapas
marca("c5-m4-11",
      "{{C|p. 109}} del Capítulo 4, que tenía cuatro etapas: identificación, estimación, diagnóstico y uso{{F|§9.9}}[[/]]",
      "{{C|p. 109}} del Capítulo 4{{F|§9.9}}, que tenía cuatro etapas: identificación, estimación, diagnóstico y uso[[/]]")

# J4 · c5-m1-09: Acf() deja ver dos picos estacionales, no uno
cambia_prosa("c5-m1-09", "con los $20$ o $24$ por defecto",
             "con los $20$ o $24$ por defecto se ve un pico y no se sabe si decae",
             "con los que da por defecto <code>acf()</code> en una serie de $144$ meses solo se ve el pico\n        "
             "del $12$, y con los de <code>Acf()</code>, el del $12$ y el del $24$: no basta para saber si decae",
             f"{M}, J4 del verificador A (y cambio del lector A): «20» no es el valor por defecto (acf() da 21 "
             "rezagos con n = 144 y Acf() 24), y con los 24 de Acf() se ven dos picos estacionales, no uno")
marca("c5-m1-09",
      "con los que dan por defecto <code>acf()</code> y <code>Acf()</code> en una serie de $144$ meses se ve un pico y "
      "no se sabe si decae[[/]]",
      "con los que da por defecto <code>acf()</code> en una serie de $144$ meses solo se ve el pico del $12$, y con "
      "los de <code>Acf()</code>, el del $12$ y el del $24$: no basta para saber si decae[[/]]")
E["c5-m1-09"]["afirmacion"] = (
    "La regla del capítulo es pedir al menos 3m rezagos al calcular la ACF de una serie mensual: con los rezagos que "
    "acf() devuelve por defecto solo se ve el pico del 12, y con los de Acf(), el del 12 y el del 24, y eso no basta "
    "para saber si la autocorrelación decae.")
E["c5-m1-09"]["nota"] += (" Tras el verificador A (J4): con 21 rezagos acf() solo alcanza el pico del 12, y con 24 "
                          "Acf() alcanza el del 12 y el del 24 (0.762 y 0.520).")

# c5-m5-01: la fuente 3 (FPP3 §9.9) respalda la notación, no la historia del nombre
f = E["c5-m5-01"]["fuentes"]
assert len(f) == 3 and f[2]["clave"] == "hyndman2021forecasting" and f[2]["loc"] == "§9.9"
del f[2]
nota("c5-m5-01", "FPP3 §9.9 da la estructura (los términos estacionales se multiplican por los no estacionales); ", "")

# c5-m7-10: la cita de la p. 229 tras «La invertibilidad», no pegada al 6.06 (cifra de R)
marca("c5-m7-10",
      "[[c5-m7-10]]La invertibilidad, y con ella",
      "[[c5-m7-10]]La invertibilidad{{C|p. 229}}, y con ella")
marca("c5-m7-10", "errores estándar de $-1${{C|p. 229}}.", "errores estándar de $-1$.")

# c5-m6-02 y c5-m7-15: el punto, fuera del <strong> y tras la cita
prosa("c5-m6-02",
      "<strong>Hábito 1: el AICc tampoco es comparable entre distintos $D$.</strong>",
      "<strong>Hábito 1: el AICc tampoco es comparable entre distintos $D$</strong>.",
      f"{M}, verificador A (forma): la cita quedaba tras el punto final, fuera de la oración")
marca("c5-m6-02", "$D$.</strong>{{F|§9.9}}[[/]]", "$D$</strong>{{F|§9.9}}[[/]].")
prosa("c5-m7-15",
      r"<strong>$\exp$ del pronóstico en logaritmos es la MEDIANA, no la media.</strong>",
      r"<strong>$\exp$ del pronóstico en logaritmos es la MEDIANA, no la media</strong>.",
      f"{M}, verificador A (forma): la cita quedaba tras el punto final, fuera de la oración")
marca("c5-m7-15", "no la media.</strong>{{F|§5.6}}[[/]]", "no la media</strong>{{F|§5.6}}[[/]].")

# c5-m3-14: ya en modo narrativo («recomiendan Hyndman y Athanasopoulos (2021, §9.1)»): sin cambio.

# Notas que remitían a ids que no existen en cap5.yml
nota("c5-m2-17", "El bloque de fórmulas completo (c5-m2-16) cuelga de esta frase.",
     "El bloque de fórmulas que la precede cuelga de esta frase (no lleva marca propia).")
nota("c5-m7-03", "(la varianza no decide d; c5-m3-11)", "(la varianza no decide d; c5-m3-51)")

# --------------------------------------------------------------------------- #
# Lote B (M8–M11)
# --------------------------------------------------------------------------- #
# Medio · c5-m8-05: con n = 72 la regla «2m con tope T/5» da 14 rezagos
prosa("c5-m8-05",
      "AICc $= 857.32$, Ljung–Box($24$) con $p = 0.2477$.",
      "AICc $= 857.32$, Ljung–Box($24$) con $p = 0.2477$; con $72$ meses, el tope $T/5$ deja $14$ rezagos, y\n"
      "        Ljung–Box($14$) da $p = 0.336$: la conclusión es la misma.",
      f"{M}, verificador B (Medio): la regla que enuncia el capítulo (2m con tope T/5, FPP3 §5.4) da 14 rezagos con "
      "n = 72; el bloque de R imprime ahora también ese p-valor (salida real) y la conclusión no cambia")
prosa("c5-m8-05",
      'round(Box.test(residuals(f), lag = 24, type = "Ljung-Box", fitdf = 2)$p.value, 4)\n#&gt; [1] 0.2477',
      'round(Box.test(residuals(f), lag = 24, type = "Ljung-Box", fitdf = 2)$p.value, 4)\n#&gt; [1] 0.2477\n'
      "# Con n = 72 el tope T/5 deja 14 rezagos (no 24): la conclusion no cambia\n"
      'round(Box.test(residuals(f), lag = 14, type = "Ljung-Box", fitdf = 2)$p.value, 4)\n#&gt; [1] 0.336',
      f"{M}, verificador B (Medio): el bloque del M8 imprime Ljung–Box con los 14 rezagos que da la regla (salida "
      "real de R 4.6.0 con forecast 9.0.2)")
E["c5-m8-05"]["afirmacion"] = (
    "Con d = 1 y D = 1, auto.arima exhaustivo devuelve el airline sobre USAccDeaths, que pasa Ljung–Box tanto con 24 "
    "rezagos como con los 14 que deja el tope T/5 con 72 meses; con la mitad de observaciones que AirPassengers, los "
    "errores estándar son entre 1.4 y 2.4 veces mayores y los coeficientes, parecidos.")
E["c5-m8-05"]["nota"] += (" Tras el verificador B: con n = 72 el tope T/5 de FPP3 §5.4 (c5-m6-04) deja 14 rezagos; "
                          "Ljung–Box(14, fitdf = 2) p = 0.336, que imprime ahora el bloque de R del módulo. El "
                          "Ejercicio 2 del M11 conserva el 0.2477 con 24 rezagos (se anota para la R5).")

# Medio · c5-m10-09: no es cuestión de cuántos datos, sino de qué datos (FPP3 §9.6)
prosa("c5-m10-09",
      "Son <em>doce puntos de datos distintos</em>: los números no viven en la misma escala",
      "No son solo doce puntos menos: son datos distintos, la serie diferenciada de otra\n          manera, y los "
      "números no viven en la misma escala",
      f"{M}, verificador B (Medio): «doce puntos de datos distintos» presentaba la no comparabilidad como cuestión de "
      "cuántos datos; FPP3 §9.6 da otra razón: la diferenciación cambia los datos sobre los que se calcula la "
      "verosimilitud")
marca("c5-m10-09",
      "Son <em>doce puntos de datos distintos</em>: los números no viven en la misma escala{{F|§9.9}}[[/]]",
      "No son solo doce puntos menos: son datos distintos, la serie diferenciada de otra manera{{F|§9.6}}, y los "
      "números no viven en la misma escala{{F|§9.9}}[[/]]")
nueva = [dict(x) for x in E["c5-m6-03"]["fuentes"] if x["loc"] == "§9.6"]
assert len(nueva) == 1
E["c5-m10-09"]["fuentes"].insert(1, nueva[0])
E["c5-m10-09"]["afirmacion"] = (
    "Los AICc de modelos con distinto orden de diferenciación no son comparables: los armónicos (D = 0) y el airline "
    "(D = 1) calculan la verosimilitud sobre 143 y 131 observaciones, y no solo son doce menos: son datos distintos, "
    "porque la diferenciación cambia los datos sobre los que se calcula la verosimilitud.")
E["c5-m10-09"]["nota"] = E["c5-m10-09"]["nota"].replace(
    "FPP3 §9.9 exige los mismos órdenes de diferenciación",
    "FPP3 §9.9 exige los mismos órdenes de diferenciación, §9.6 da la razón (la diferenciación cambia los datos sobre "
    "los que se calcula la verosimilitud)")
assert "§9.6 da la razón" in E["c5-m10-09"]["nota"]

# Bajo · c5-m11-30: la nota de la tabla, sin contradecir la celda del ETS (M3) ni la celda sin cita
cambia_prosa("c5-m11-30",
             'Las columnas "dónde brilla" y "dónde falla" resumen resultados de las competencias M4 y M5 y de la '
             'literatura de <em>forecasting</em>; las cifras de la comparación de arriba, en cambio, están todas '
             'calculadas sobre esta serie y las reproduce el bloque de código de la comparación.',
             'Las columnas "dónde brilla" y "dónde falla" resumen resultados de las competencias M4 y M5 y de la '
             'literatura de <em>forecasting</em>; las cifras de la comparación de arriba, en cambio, están todas '
             'calculadas sobre esta serie y las reproduce el bloque de código de la comparación.',
             'Las columnas "dónde brilla" y "dónde falla" no son un resumen propio de competencias ni de estudios: '
             'cada afirmación recoge lo que dice la fuente que cita —la única sin fuente, que <code>ets()</code> no '
             'admite regresores, se comprobó en R—; las cifras de la comparación de arriba, en cambio, están todas '
             'calculadas sobre esta serie y las reproducen el bloque de código de la comparación, el del Módulo 9 y '
             'el generador de los datos del capítulo.',
             f"{M}, verificador B: la nota decía que las columnas no resumen estudios, y la celda del ETS resume, con "
             "Hyndman y Khandakar (2008, p. 12), el resultado de la competencia M3; y la celda de ets() no cita nada "
             "(propia, comprobada en R). Sigue sin atribuir nada a M4 y M5 (D9)")
E["c5-m11-30"]["marcas"] = [
    '[[c5-m11-30]]Las columnas "dónde brilla" y "dónde falla" no son un resumen propio de competencias ni de '
    'estudios: cada afirmación recoge lo que dice la fuente que cita —la única sin fuente, que <code>ets()</code> no '
    'admite regresores, se comprobó en R—; las cifras de la comparación de arriba, en cambio, están todas calculadas '
    'sobre esta serie y las reproducen el bloque de código de la comparación, el del Módulo 9 y el generador de los '
    'datos del capítulo.[[/]]']
E["c5-m11-30"]["afirmacion"] = (
    "Las columnas «dónde brilla» y «dónde falla» no son un resumen propio de competencias ni de estudios: cada "
    "afirmación recoge lo que dice la fuente que cita, salvo que ets() no admite regresores, comprobado en R; las "
    "cifras de la comparación están calculadas sobre esta serie y las reproducen los bloques de código y el generador "
    "de los datos.")
E["c5-m11-30"]["nota"] += (" Tras el verificador B: la celda del ETS resume, citando a Hyndman y Khandakar (2008, "
                           "p. 12), un resultado de la competencia M3 (de Hyndman et al., 2002, que no está en la "
                           "biblioteca); por eso la nota ya no dice que las columnas no resuman estudios, sino que no "
                           "son un resumen propio. La única celda sin cita es c5-m11-87 (propia, comprobada).")

# Bajo · c5-m10-57: «sigue ganando», con los matices del M11
prosa("c5-m10-57",
      "la respuesta del Módulo 11 es que el SARIMA sigue ganando:",
      "la respuesta del Módulo 11, desde $61$ orígenes, es que el SARIMA sigue por delante en\n          el RMSE "
      "medio, aunque no en cada origen ni en cada mes del horizonte:",
      f"{M}, verificador B: el M11 da una respuesta con matices (otros métodos le ganan en algunos orígenes, y con el "
      "error del mes 12 la armónica queda por delante)")
marca("c5-m10-57",
      "la respuesta del Módulo 11 es que el SARIMA sigue ganando:",
      "la respuesta del Módulo 11, desde $61$ orígenes, es que el SARIMA sigue por delante en el RMSE medio, aunque "
      "no en cada origen ni en cada mes del horizonte:")
E["c5-m10-57"]["afirmacion"] = (
    "Con m = 12 y una serie de doce años como AirPassengers, desde 61 orígenes el SARIMA queda por delante en el RMSE "
    "medio (16.81 frente a 22.38 de la regresión armónica), aunque no en cada origen ni en cada mes del horizonte; "
    "por eso el argumento de Fourier se reserva para cuando el SARIMA no cabe.")
E["c5-m10-57"]["nota"] += (" Tras el verificador B: en el 8.2 al 14.8 % de los orígenes algún rival le gana, y con el "
                           "error del mes 12 la armónica (16.17) queda por delante del SARIMA (18.22): cifras del "
                           "bloque del M11.")

# Bajo · c5-m10-50: 365.25 y 336 fuera del alcance de la cita de §10.5
prosa("c5-m10-50",
      "anual ($m = 365.25$) o tomados cada media hora con un patrón diario y otro semanal ($m = 48$ y $m = 336$ a la "
      "vez), el SARIMA",
      "anual ($m = 365$) o tomados cada media hora con un patrón diario ($m = 48$) y otro semanal ($m = 336$) a la "
      "vez, el SARIMA",
      f"{M}, verificador B: FPP3 §10.5 da 365 (no 365.25) para el patrón anual de los datos diarios y 48 para el "
      "diario de los de media hora; el 336 (7 × 48) es aritmética del capítulo y queda fuera de la marca citada")
E["c5-m10-50"]["marcas"] = [
    "[[c5-m10-50]]Con datos semanales ($m = 52$), diarios con patrón anual ($m = 365$) o tomados cada media hora con "
    "un patrón diario ($m = 48$){{F|§10.5}}[[/]]"]
E["c5-m10-50"]["veredicto"] = "respaldada"
E["c5-m10-50"]["afirmacion"] = (
    "Los datos semanales (periodo anual aproximado de 52), los diarios con patrón anual (365) y los de media hora con "
    "patrón diario (48) son casos de periodos largos.")
E["c5-m10-50"]["nota"] = (
    "FPP3 §10.5 da 52 como valor aproximado para el patrón anual de datos semanales, 365 para el de datos diarios y 48 "
    "para el patrón diario de los datos de media hora. Tras el verificador B, el 365.25 pasa a 365 (lo que da la "
    "fuente y lo que usa el bloque de R) y el 336 (7 × 48, la semana medida en medias horas; aritmética del capítulo) "
    "queda fuera de la marca.")

# Bajo · c5-m11-38: STL con su cita (§12.1), no bajo la de §10.5
marca("c5-m11-38", "Con $m$ grande, Fourier o STL; con $m$ pequeño, SARIMA{{F|§10.5}}[[/]]",
      "Con $m$ grande, Fourier{{F|§10.5}} o STL{{F|§12.1}}; con $m$ pequeño, SARIMA[[/]]")

# Bajo · c5-m11-35: «punto de partida» chocaba con el comentario del bloque del M1
cambia_prosa("c5-m11-35", "es el punto de partida por defecto</td>", "es el punto de partida por defecto</td>",
             "es el modelo de referencia de este capítulo</td>",
             f"{M}, verificador B: ninguna fuente lo da como punto de partida por defecto (D9), y el bloque de R del M1 "
             "llama «punto de partida» al ARIMA(0,1,5) del Capítulo 4: el airline es el modelo de referencia del "
             "capítulo (Módulos 5, 7 y 8)")
marca("c5-m11-35", "es el punto de partida de este capítulo[[/]]", "es el modelo de referencia de este capítulo[[/]]")
E["c5-m11-35"]["afirmacion"] = ("El modelo airline (0,1,1)(0,1,1)_m es el modelo de referencia de este capítulo: se "
                                "ajusta primero y con él se comparan los demás.")

# Bajo · c5-m11-13: los intervalos estrechos no son un defecto propio del ARIMA
cambia_prosa("c5-m11-13", "<td>$m$ grande o múltiple; quiebres estructurales; muchas series a la vez</td>",
             "<td>$m$ grande o múltiple; quiebres estructurales; muchas series a la vez</td>",
             "<td>$m$ grande o varias estacionalidades; intervalos que, como casi todos, tienden a quedar estrechos</td>",
             f"{M}, verificador B (y cambio del lector E): FPP3 §9.8 dice que los intervalos del ARIMA tienden a ser "
             "demasiado estrechos como la mayoría de los cálculos de intervalos de predicción; se retiran «quiebres "
             "estructurales» y «muchas series a la vez» (sin fuente)")
marca("c5-m11-13", "intervalos que tienden a quedar estrechos{{F|§9.8}}",
      "intervalos que, como casi todos, tienden a quedar estrechos{{F|§9.8}}")
E["c5-m11-13"]["afirmacion"] = ("El SARIMA no es adecuado con periodos largos ni con varias estacionalidades, y sus "
                                "intervalos, como los de casi todos los métodos, tienden a quedar demasiado estrechos.")

# Bajo · c5-m11-16: un supuesto no es un fallo: se dice por qué falla
cambia_prosa("c5-m11-16", "<td>No admite regresores; no modela autocorrelación residual</td>",
             "<td>No admite regresores; no modela autocorrelación residual</td>",
             "<td><code>ets()</code> no admite regresores; sus errores de un paso se suponen ruido blanco: la "
             "autocorrelación que quede no tiene dónde ir; todos sus modelos son no estacionarios</td>",
             f"{M}, verificador B (y cambio del lector E): «se suponen ruido blanco» es un supuesto, no un fallo; la "
             "consecuencia (la autocorrelación que quede no tiene dónde ir) es lectura del capítulo. «No admite "
             "regresores» se acota a la función ets(), comprobada en R")
marca("c5-m11-16", "sus errores de un paso se suponen ruido blanco{{F|§8.5}};",
      "sus errores de un paso se suponen ruido blanco{{F|§8.5}}: la autocorrelación que quede no tiene dónde ir;")
E["c5-m11-16"]["veredicto"] = "con-matiz"
E["c5-m11-16"]["afirmacion"] = ("Los modelos ETS suponen errores de un paso que son ruido blanco, de modo que la "
                                "autocorrelación que quede no tiene dónde ir, y todos son no estacionarios.")
E["c5-m11-16"]["nota"] += (" Matiz (tras el verificador B): que la autocorrelación que quede «no tenga dónde ir» es "
                           "la lectura del capítulo del supuesto de ruido blanco, no una frase de la fuente.")

# Bajo · lecturas: el título de Cryer y Chan, como la ficha de la referencia
cambia_prosa("c5-m11-90", "<tr><td>Box, Jenkins, Reinsel &amp; Ljung,", "<tr><td>Box, Jenkins, Reinsel &amp; Ljung,",
             "<tr><td>Cryer &amp; Chan, <em>Time Series Analysis</em> (2.ª ed.)</td><td>Cap. 10</td><td>Modelos "
             "estacionales: el ARMA estacional multiplicativo, los ARIMA estacionales no estacionarios, su "
             "especificación, ajuste y diagnóstico, y el pronóstico</td></tr>\n            <tr><td>Box, Jenkins, "
             "Reinsel &amp; Ljung,",
             "redactor (fila nueva del lector F) y, tras el verificador B, con el título de la ficha de la referencia "
             "(«Time Series Analysis»; el subtítulo de la portada no está en referencias.json): el capítulo 10 de Cryer "
             "y Chan es la fuente más completa del SARIMA en la caché y las lecturas no lo traían")
marca("c5-m11-90", "<em>Time Series Analysis: With Applications in R</em>", "<em>Time Series Analysis</em>")

# Bajo · c5-m9-08: el 1.0844 de la nota es de BFGS; con el L-BFGS por defecto, 1.0764
E["c5-m9-08"]["nota"] = E["c5-m9-08"]["nota"].replace(
    "y los coeficientes de R (1.0844 y 0.0290 frente a 1.0840 y 0.0290;",
    "y, con method='bfgs', los coeficientes de R (1.0844 y 0.0290 frente a 1.0840 y 0.0290; con el L-BFGS por "
    "defecto statsmodels se detiene en 1.0764, con una log-verosimilitud de 250.6002 frente a 250.6004: es casi plana "
    "en esa dirección, según el verificador B;")
assert "L-BFGS por defecto" in E["c5-m9-08"]["nota"], "la nota de c5-m9-08 no tenía el texto esperado"

# Coherencia de la letra del tope (T/5, como el M6): el resumen
cambia_prosa("c5-m11-36", "El AICc no compara entre distintos $D$; Ljung–Box con $2m$ rezagos</td>",
             "El AICc no compara entre distintos $D$; Ljung–Box con $2m$ rezagos</td>",
             "El AICc no compara entre distintos $D$; Ljung–Box con $2m$ rezagos, o $T/5$ si este es menor</td>",
             "lector F y, tras el verificador A, con la letra del M6 (T/5): FPP3 §5.4 sugiere ℓ = 2m para datos "
             "estacionales con tope T/5")
marca("c5-m11-36", "o $n/5$ si este es menor", "o $T/5$ si este es menor")

# Para la R5 (quiz, simulacro y ejercicio 2, que esta ronda no toca)
# Sesión maestra, tras alinear el deck: el resumen del M11 repetía el «solo sobre la serie sin tendencia» que la R4
# cambió en el M1 (c5-m1-16, «de preferencia»). Se alinea; la fila del resumen no lleva marca propia.
prosa("c5-m1-16",
      "La estacionalidad se ve en $m, 2m, 3m$, y solo sobre la serie sin tendencia",
      "La estacionalidad se ve en $m, 2m, 3m$, de preferencia sobre la serie sin tendencia",
      f"{M}: coherencia con el cambio de c5-m1-16 en el M1 (la fila del resumen del M11 repetía «solo»)")

dato["para_r5"] += [
    "[maestra] Autoevaluación del M9 (chapter.js): t = (1.0840 − 1)/0.4462 = 0.1883, mientras el bloque del M9 "
    "imprime 0.1882 (con los coeficientes sin redondear): verificador B.",
    "[maestra] Ejercicio 2 del M11: imprime Ljung–Box de USAccDeaths con 24 rezagos (0.2477); con n = 72 la regla "
    "2m con tope T/5 que enuncia el capítulo da 14 (p = 0.336, como el bloque del M8): verificador B.",
]

dato["ediciones_maestra"] = True
ENTRADAS.write_text(json.dumps(dato, ensure_ascii=False, indent=1), "utf-8")
marcas = [{"id": e["id"], "prosa": e.get("prosa") or [], "marcas": e["marcas"]} for e in dato["entradas"]]
(AQUI / "r4_marcas.json").write_text(json.dumps(marcas, ensure_ascii=False, indent=1) + "\n", "utf-8")
print(f"OK: {len(marcas)} entradas; {sum(len(m['prosa']) for m in marcas)} cambios de prosa; "
      f"{sum(len(m['marcas']) for m in marcas)} piezas de marca")
