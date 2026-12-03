# Capítulo 6 · R5 · verificación independiente A (los «Para practicar» c6m1–c6m10)

Fecha: 2026-12-03. Verificador A, sin haber redactado nada de la ronda. Base `888ecb5` + el diff sin commit de la
R5. No se editó el capítulo ni sus fuentes. `R5_cambios.md` y `comprobaciones/r5_*` se leyeron **después** de
cerrar el juicio propio (la comparación va al final).

**Veredicto: aceptable con correcciones.** Los veinte bloques (diez de R y diez de Python) corren solos, en una
carpeta vacía y en un proceso nuevo, y reproducen su `#>` línea a línea (**10/10 R, 10/10 Python**). El HTML
ensamblado lleva los diez ejercicios idénticos a la fuente. Las cifras clave se reproducen con código propio. Cada
práctica está en su módulo, ejercita su objetivo con algo distinto del ejemplo del texto y usa una serie que no
aparece en ningún otro sitio de `Htmls_Series/` ni en `ejercicios_series_usadas.out` (`aus_vehicle_sales` sale en
dos módulos con columnas distintas). Ninguna práctica lleva `data-afirma`, `<cite>` ni autores; los únicos nombres
propios son los epónimos Diebold–Mariano y Winkler. Hay **tres hallazgos de gravedad media**:

- en el M2, «la referencia honesta de los corderos es el naïve» es un efecto de la partición única: desde 60
  orígenes gana el naïve estacional;
- en el M10, el enunciado fija el MASE como métrica pero la solución ordena por RMSE, y con el MASE el ARIMA queda
  tercero, no segundo;
- en el M7, el enunciado describe `aus_outbound` con dos rasgos («residentes», «por menos de un año») que la ayuda
  no dice.

El resto son siete hallazgos **bajos**.

## Cómo se comprobó

| Qué | Resultado | Salida (`diagnostico/cap6/comprobaciones/`) |
|---|---|---|
| Extracción de los diez ejercicios desde `ensamblado/cap6/` (enunciado, pista, solución y bloques); comparación con el HTML ensamblado | los diez bloques `.exercise` completos están idénticos en `capitulo-6-pronostico-evaluacion.html` | `vR5A_extrae.py`, `vR5A_extrae.out`, `vR5A_extrae/m*.txt` |
| Cada bloque, solo, tal como lo copiaría el estudiante. R: `Rscript --vanilla` sin red (proxies a `127.0.0.1:9`). Python: `python3 -I` con red, porque `get_rdataset()` descarga de Rdatasets. Siempre en una carpeta temporal vacía | **R 10/10 y Python 10/10 idénticos a su `#>`**, código 0, ningún archivo escrito. stderr vacío salvo en el Python del M1: 9 `RuntimeWarning` de `matmul` (numpy 2.2.6 con Accelerate; ver A8) | `vR5A_bloques.py`, `vR5A_bloques_R.out`, `vR5A_bloques_py.out`, `vR5A_bloques/m*.{R,py}.out` |
| Ayuda de las nueve series (solo Description, Format y Details) y, en los datos: periodo, n, huecos y NA | ocho de nueve enunciados están respaldados; el del M7 no (A3); ninguna serie tiene huecos ni NA salvo `gold` (34, como dice el M10) | `vR5A_ayuda.R`, `vR5A_ayuda.out` |
| Dónde aparece cada serie en `Htmls_Series/`, en `chapter.js` y por módulo | todas son nuevas. Los «gas» y «gold» de otras páginas son la palabra «gas» (UKgas, canadian_gas, aus_production) y la clase CSS `text-gold`. `aus_vehicle_sales` está en el M3 (Passenger) y en el M9 (Other) | `vR5A_series.py`, `vR5A_series.out` |
| Cifras de las lecturas y comprobaciones de juicio, con código propio | ver los hallazgos y la lista de lo comprobado | `vR5A_cifras.R`, `vR5A_cifras.out` |
| M2: ¿la referencia honesta de cada serie resiste muchos orígenes? | terneros sí; corderos no (A1) | `vR5A_corderos.R`, `vR5A_corderos.out` |
| Por HTTP (servidor 8767, Chrome sin ventana por CDP en 9281), a 1200 y 375 px, pulsando Pista y Solución y alternando las pestañas R y Python | los veinte paneles abren; 0 `.katex-error`, 0 «$» sueltos, 0 KaTeX dentro de `<pre>`; la página mide lo mismo que la ventana (no hay desborde); Prism activo; la pestaña Python se muestra y oculta la de R, y vuelve; consola sin errores ni avisos | `vR5A_revisa.js`, `vR5A_revisa.out`; capturas en `diagnostico/cap6/capturas/vR5A/` |
| `sin_literales_diagnostico.py` | **0 coincidencias**. La primera versión de `vR5A_ayuda.out` coincidía en diez palabras con la ayuda de `aus_arrivals`; se regeneró imprimiendo la ayuda en tramos de ocho palabras. **Esa salida se retiró en la segunda lectura**: trocear un texto para que el detector no lo vea no es aceptable, y ahora `vR5A_ayuda.out` solo dice, rasgo por rasgo, si la ayuda lo contiene | — |

Servidor y Chrome cerrados (`lsof -i :8767 -i :9281` vacío). Versiones: R 4.6.0, forecast 9.0.2, fpp3 1.0.3,
tsibbledata 0.4.1; Python 3.10 (mambaforge), statsmodels 0.14.6, scipy 1.15.3, scikit-learn 1.7.2, numpy 2.2.6,
pandas 2.3.3.

## Fichas

| Mód. | Serie | ¿Ejercita el objetivo? | ¿Solución correcta? | Pista | Veredicto |
|---|---|---|---|---|---|
| M1 | `gas` (forecast) | Sí. Es el procedimiento del módulo (*airline*, residual frente a error, varios cortes) sobre otra serie | Sí. Con 19 orígenes (1975–1993), la razón va de 1.29 a 9.30 y nunca baja de 1: la lectura «no es una constante» se sostiene | dice qué función usar | **sirve** (A4) |
| M2 | `aus_livestock`, terneros y corderos de Victoria | Sí. Elegir la referencia según la serie, con un contraste entre una serie con estación y otra con poca | Las cifras, sí; la conclusión sobre los corderos no resiste muchos orígenes (A1) | dice por dónde entrar | **se puede mejorar** (A1) |
| M3 | `aus_vehicle_sales`, Passenger | Sí, con dos métodos distintos de los del módulo. Usa orígenes, pero el propio M3 ya los usa (61 de AirPassengers) | Sí: 720 errores, 3 de 60 orígenes en desacuerdo, cuantiles reproducidos | «mira varios cuantiles» señala el camino sin dar el resultado | **sirve** (A9) |
| M4 | `aus_migration`, WA | Sí: el Fallo 2 (cerca del cero), con la serie cruzando el cero de verdad | Sí. El máximo pesa el 85.6 % de la suma de los APE. Sin él, el MAPE sigue en 582.62 %, coherente con «el MAPE no sirve» | dice por dónde entrar; es la regla del módulo («se mira el mínimo de la prueba») | **sirve** (A6) |
| M5 | `aus_accommodation`, ACT y NSW | Sí, pero calca los tres puntos del módulo (Q a mano, trampa de `as.numeric`, partición por años) sobre otra serie | Sí. `as.numeric` da MAE/Q₁ = 2.149, comprobado. (c) es álgebra exacta para el naïve estacional con h ≤ m | la de (c) remite a donde está la respuesta (A5) | **sirve** (A5) |
| M6 | `aus_arrivals`, Japón | Sí, y añade una tercera validación que sí avisa | Sí. El k-fold de los rezagos es optimista en **199 de 200 semillas** (de 0.1262 a 0.1456, frente a 0.1451), así que «aquí no se equivoca hacia el lado seguro» no depende de la semilla 2026 | dice por dónde entrar | **sirve** |
| M7 | `aus_outbound`, Fiyi, vacaciones | Sí: ventana deslizante, error por horizonte y `initial`. El resultado invierte el del módulo | Sí. «La pendiente cambió», medido: +0.084 al año (log) en 2005–2008, +0.127 en 2009–2012 y −0.010 en 2013–2017 | práctica y útil (`start = time(y)[a]`) | **sirve** (A3, A10) |
| M8 | `aus_births`, QLD | Sí: DM por horizonte frente al porcentaje de orígenes, la lectura del M8 | Sí. 83.3 % = 50 de 60; DM (Bartlett) reproducido con código propio (con el estimador por defecto, 0.0009 / 0.3052 / 0.9819: misma lectura) | dice qué estructura de datos montar | **sirve** |
| M9 | `aus_vehicle_sales`, Other | Sí; es la primera vez que el capítulo pide calcular Winkler | Sí. Cobertura y Winkler recalculados con código propio (2/α = 40): 74.2/94.2/9130.8 y 73.5/97.1/7088.6 | dice dónde están los límites | **sirve** (A10) |
| M10 | `gold` (forecast) | Sí: el procedimiento entero, con dos desenlaces a la vez | Las cifras, sí; el orden que da la lectura no es el de la métrica fijada (A2). «Fuera de la primera condición» es cierto: a h = 1 el MASE del naïve es 0.739 | dice por dónde entrar; el resto ya lo fija el enunciado | **se puede mejorar** (A2, A7) |

## Hallazgos

| id | Gravedad | Mód. | Lugar en la fuente | Qué está mal | Evidencia | Propuesta |
|---|---|---|---|---|---|---|
| A1 | **Media** | M2 | `templates_1_3.html` 562–563 (Respuesta), 653–658 (b), 659–662 (c) | La Respuesta y (c) dan por establecido que la referencia de los corderos es el naïve («tiene que ganarle al naïve, que es la referencia que compite»), y (b) lo apoya en que `nsdiffs()` no pide diferencia estacional. Es un efecto de la partición única. Desde 60 orígenes gana el naïve estacional: con h = 12, RMSE 94 705 frente a 106 109 del naïve; con h = 24, 107 697 frente a 109 440 de la deriva y 110 268 del naïve. Además, la estación de los corderos no es despreciable (la fuerza estacional que calcula `nsdiffs()`, `seas.heuristic`, vale 0.538; el umbral, leído en su código, es 0.64), y el propio M2 dice que en datos con estación la referencia es el naïve estacional. La frase «con una sola partición es una lectura provisional» existe, pero la Respuesta en negrita y (c) concluyen como si no lo fuera. En los terneros, la conclusión resiste (8003 frente a 24 976) | `vR5A_corderos.out` (60 orígenes y `seas.heuristic` 0.977 y 0.538); `vR5A_cifras.out` M2 | Respuesta: «En los terneros, el naïve estacional, con mucha diferencia; en los corderos, **en esta partición**, el naïve, con la deriva casi empatada y el naïve estacional tercero: un orden que no es firme.» Final de (b): «En los corderos ese rezago vale $0.413$ y `nsdiffs()` no pide diferencia: hay estación, pero pesa menos, y en estos $24$ meses el último valor anticipó mejor. Con una sola partición es una lectura provisional, y aquí lo es de verdad: el Módulo 7 enseña a medirla desde muchos orígenes.» Final de (c): «… tiene que ganarles a las tres que compiten —naïve, deriva y naïve estacional—, que en esta serie quedan cerca.» Si se quiere dar la cifra de 60 orígenes, va al bloque con etiqueta (`r5_cifras.R`), no a mano |
| A2 | **Media** | M10 | `templates_10_12.html` 377 (enunciado: «fija … el MASE»), 380 (a), 473–474 (lectura (a)), 475–478 (lectura (b)) | El enunciado aplica el procedimiento: fija el MASE como métrica antes de mirar. Pero (a) ordena por RMSE sin decirlo y (b) da el orden por RMSE («el ARIMA segundo (5.215), la deriva tercera (5.249)»). Con el MASE fijado, el orden por origen móvil es naïve 1.296, **deriva 1.317, ARIMA 1.330**, media 2.073: el ARIMA es tercero. En la partición única, por MASE (es decir, por MAE), la deriva (7.920) va delante del ARIMA (7.939), al revés que por RMSE. La conclusión del ejercicio no cambia (la media gana la partición y es la última por origen móvil; nadie vence al naïve), pero la solución contradice el preregistro que el propio enunciado enseña | `#>` del bloque (b); `vR5A_cifras.out` M10: MAE de la partición 7.680 / 7.920 / 6.027 / 7.939; orden MASE en (a) «media naive deriva arima» y en (b) «naive deriva arima media» | Bloque (a): imprimir la métrica fijada, p. ej. `una <- sapply(metodos, function(f) { e <- y[(n - h + 1):n] - as.numeric(f(subset(y, end = n - h))); c(RMSE = sqrt(mean(e^2)), MASE = mean(abs(e)) / Q) }); round(una[, order(una["MASE", ])], 2)`, y regenerar el `#>` con `r5_reprex.R`. Lectura (a): «En los últimos $5$ días, con el MASE fijado, la media es primera, por delante del naïve, la deriva y el ARIMA; con el RMSE, el ARIMA y la deriva se cambian el puesto.» (las cifras, del `#>` nuevo). Lectura (b): «Por origen móvil, con el MASE fijado, el naïve es primero ($1.296$), la deriva segunda ($1.317$), el ARIMA tercero ($1.330$) y la media última ($2.073$); con el RMSE, el ARIMA pasa delante de la deriva ($5.215$ frente a $5.249$), sin que cambie nada de lo que se reporta.» Mismo cambio en el Python (imprime ya el MASE) |
| A3 | ~~Media~~ **retirado en la segunda lectura** (falso positivo: el título de la ayuda sí lo dice) | M7 | `templates_7_9.html` 235–236, enunciado | «cuenta cada mes los **residentes** de Australia que salen del país **por menos de un año**». La ayuda dice solo «Number of individuals departing Australia», por destino y motivo, de enero de 2005 a junio de 2017. «Residentes» y «por menos de un año» no están ni en la ayuda ni en los datos. Puede ser cierto (salidas de corta duración de residentes), pero no se leyó en ninguna fuente: es lo que prohíbe la norma 2 del `CLAUDE.md`. El informe dice que todo lo de los enunciados «sale de su ayuda» | `vR5A_ayuda.out` (aus_outbound) | «`aus_outbound`, del paquete `fpp3`, cuenta cada mes las personas que salen de Australia, por destino y motivo del viaje, de enero de 2005 a junio de 2017.» (o registrar la fuente que dé el resto) |
| A4 | Baja | M1 | `templates_1_3.html` 249–252, enunciado (a) y (b) | «Ajusta sobre su logaritmo» y «El RMSE de los residuales»: no dice en qué escala. Quien ajuste `Arima(log(gas), …)` obtiene 0.0497 (en log), no 1527.03. El módulo usa `lambda = 0` y cuenta en las unidades de la serie, pero el enunciado no lo pide | `vR5A_cifras.out` M1: 0.0497 en log y 1527.03 en gas | (a): «El RMSE de los residuales, en las unidades de la serie (con `lambda = 0`, como el módulo), del modelo ajustado con toda la serie.» |
| A5 | Baja | M5 | `templates_4_6.html` 559–561, pista de (c) | «Para (c), vuelve a las dos condiciones con que el Módulo 5 lee un MASE menor que 1»: remite al sitio donde está la respuesta. Con la partición por años del enunciado, que ya separa la primera condición, la pista deja una sola candidata. Es el mismo caso que A10 del cap. 5 | lectura de la pista y del M5 («Partido por años de prueba se ven las dos condiciones») | «Para (c), compara qué pronostica el naïve estacional en cada uno de los dos años de prueba con lo que mide $Q$.» |
| A6 | Baja | M4 | `templates_4_6.html` 302–303, lectura (c) | «… o el MASE del Módulo 5»: el estudiante del M4 aún no ha visto el MASE. Va en la solución, no en lo que se pide, así que no impide hacer el ejercicio | orden de los módulos | «… o el MASE, que el Módulo 5 presenta y que no divide por el valor observado.» o quitar la alternativa |
| A7 | Baja | M10 | `templates_10_12.html` 382–383, enunciado (c), y 398 (Respuesta) | «cuál de los tres desenlaces del módulo es este» presupone uno, y la Respuesta dice «Dos desenlaces a la vez». Quien conteste uno solo no falla, pero la pregunta lo empuja a elegir | enunciado frente a Respuesta | «… y qué desenlaces del módulo aparecen aquí.» |
| A8 | Baja | M1 | bloque Python de `c6m1` | Al correrlo, salen 9 `RuntimeWarning: divide by zero / overflow / invalid value encountered in matmul`, tres por origen. Son ruido conocido de numpy 2.x con Accelerate en macOS, ya visto en los bloques Python de los módulos de los caps. 5 y 6 (R1 del cap. 5 lo aceptó). No cambian ninguna cifra | `vR5A_bloques/m1.py.out` | ninguna; si se quiere evitar que el estudiante se alarme, una línea de comentario como la de los bloques del módulo |
| A9 | Baja | M3, M4, M5, M7 | `templates_1_3.html` 973; `templates_4_6.html` 303–304 y 647; `templates_7_9.html` 351 | «Python da las mismas cifras», pero el Python de esos cuatro calcula solo una parte. M3: no calcula los cuantiles de (c). M4: no calcula la mediana de (a). M5: no calcula (b), que es propio de `accuracy()` de R. M7: no calcula (b), que es propio de `tsCV()`. Las que calcula coinciden. El M10 lo dice bien («las mismas cifras de (b)») | bloques Python | «Python da las mismas cifras de (a) y (b)» (M3), «… de (a) y (b), salvo la mediana» (M4), «… de (a) y (c); (b) es propio de `accuracy()`» (M5), «… de (a); (b) es propio de `tsCV()`» (M7) |
| A10 | Baja | M3 y M9; M7–M9 | `templates_1_3.html` 870; `templates_7_9.html` 1019 | `aus_vehicle_sales` se usa en dos módulos (Passenger en el M3, Other en el M9), y el M9 lo dice («los otros vehículos»): **aceptable**, con el precedente de `Seatbelts` en el cap. 5. Además, el M7, el M8 y el M9 usan el mismo modelo, `tslm(y ~ trend + season)`, que ningún módulo del curso usa con ese nombre. El M7 lo escribe entero en el enunciado y el M6 ya tenía «Tendencia + indicadoras de mes» en su tabla, así que se puede hacer | `vR5A_series.out`; `grep tslm` en `Htmls_Series/` (0 fuera de las tres prácticas) | ninguna obligada. Si se quiere variar, el M9 admite el *airline* en lugar de la regresión |

Comprobado y **sin problema** (para no repetir el trabajo):

- **M1.** `gas`: 476 meses, de 1956-01 a 1995-08. Las tres razones y el «de 1.29 a 5.32». Python con 13
  residuales menos, tal como dice la lectura y explica el bloque del módulo. «Diferencias de décimas»: máximo 0.16.
- **M2.** 558 meses, de 1972-07 a 2018-12, sin huecos (el `ts(start = c(1972, 7))` está bien alineado). Las dos
  métricas ordenan igual en las dos series. El «más del triple» (3.31). El ρ̂₁₂ de la serie diferenciada y
  `nsdiffs`.
- **M3.** T₀ = 217 da 60 orígenes y 720 errores. El patrón que se lee (mediana menor y máximo mayor del naïve) es el
  que describe el M3: el MAE premia muchos errores pequeños y el RMSE castiga los picos.
- **M4.** n = 170 (de 1981 T2 a 2023 T3). Tres trimestres negativos y el 12 en la prueba. El MAPE ordena al revés
  que el MAE en el primer puesto. «Fallo 2» es el título del módulo.
- **M5.** 74 trimestres (de 1998 T1 a 2016 T2), millones de dólares australianos (ayuda). Q con m = 4 sobre el
  entrenamiento de la partición, como fija el M5. El cociente con la prueba como vector es MAE/Q₁.
- **M6.** 127 trimestres, 106 + 16 filas. La partición, la fila 40 y los índices de Python, equivalentes a los de R.
  El polinomio, 31.1276 y 4.7643 en R y en Python. «La validación tan lejos como el bloque avisa».
- **M7.** n = 150, T₀ = 103 = n − h − 35, 36 = 3h. `initial = 102` reproduce el bucle con diferencia 0, coherente
  con lo que el M7 dice de `initial`. La deslizante gana en los tres horizontes por un factor de 2.7–2.8. «AirPassengers no cambia de régimen y gana la expansiva» es lo que dice el
  M7.
- **M8.** n = 564 (de 1975 a 2021). La ventana de 60 meses con `window(tr, start = time(tr)[length(tr) - 59])`.
  «La misma regresión pasa de última a primera». El `dm_bartlett` de Python es la fórmula de `dm.test`, leída en
  su código (pesos 1 − k/h, el factor `k` de muestra pequeña y t con n − 1 grados de libertad), y da los mismos
  *p*.
- **M9.** El signo del sesgo («se queda corto» = real > pronóstico). El intervalo del naïve estacional en Python
  sigue la σ de `snaive()`. «Mirando solo el 95 % se habría elegido el naïve estacional» (0.8 frente a 2.1 puntos
  del nominal).
- **M10.** `gold`: 1108 días y 34 NA. `na.interp` en una serie sin estación es exactamente la interpolación lineal:
  coincide con `approx()` y con `pandas.interpolate`. T₀ = n − h − 59. Q con m = 1 sobre el primer entrenamiento
  (la regla del M5). DM con `power = 1` (la pérdida del MASE). El cambio medio diario de la prueba (2.31) es menor
  que Q (3.07): la segunda condición se cumple y lo que lleva el MASE por encima de 1 es el horizonte, como dice la
  lectura.

Voz: enunciados y pistas en segunda persona; lecturas impersonales. Ninguna frase nueva afirma una definición, un
resultado o una regla que no esté ya en su módulo o que no salga del bloque. Las dos que el informe declara sin
marca («la referencia honesta es la mejor de las cuatro», que repite c6-m2-14, y «`tsCV()` pronostica desde la
observación siguiente a `initial`», comprobada en el bloque) están bien así. La excepción es la descripción de
`aus_outbound` (A3).

## Lo que no se pudo comprobar

- La red del estudiante: los bloques Python dependen de que Rdatasets sirva `gas`, `gold` y los conjuntos de
  `fpp3` y `tsibbledata` (hoy los sirve; corrieron con red). Los bloques R usan `fpp3::` y `tsibbledata::` sin
  `library()`, así que basta con tener los paquetes instalados.
- Los minutos declarados de cada módulo con la práctica abierta (fuera de este lote).
- Si el estudiante, sin pista de semilla, obtiene en el k-fold del M6 cifras cercanas a 0.1317 y 0.1911: con otras
  199 semillas, la regresión da entre 0.1262 y 0.1456 y el polinomio entre 0.1662 y 0.2252. La lectura no cambia.

## Respuestas a las dudas del redactor que caen en esta parte

- **3 (`aus_vehicle_sales` en el M3 y el M9).** Aceptable (A10): son columnas distintas y el M9 lo dice.
- **8 (leer el Python contra el R).** Hecho: 10/10 reproducen su `#>`. M1 (statsmodels) difiere en el RMSE de
  residuales por los 13 del arranque y en décimas en el de pronóstico, y lo dice. M6 difiere solo en el k-fold, y lo
  dice. M10 coincide en (b). Lo único inexacto es el «las mismas cifras» de cuatro lecturas (A9).

## Comparación con `R5_cambios.md` (leído después)

- **Coincide** con lo medido: los diez «Para practicar» en su módulo, con R y Python en pestañas, y las cifras de la
  tabla del §1, todas reproducidas. Ninguna serie estaba en la práctica de los caps. 1–6. No hay marca nueva en las
  prácticas. Las dos frases sin marca del §7 están bien así. La coincidencia de la ayuda de `aus_arrivals` con FPP3
  (§9) es la misma que encontré yo.
- **El informe dice algo que no es exacto:**
  - §1: «lo que el enunciado dice de cada una sale de su ayuda». No en el M7 (A3).
  - §1, fila M2: «gana … el naïve (corderos …)», presentado como diagnóstico de la serie. Es de una partición, y
    desde 60 orígenes no se sostiene (A1).
  - §1: «las pistas dicen por dónde entrar, no qué concluir». La del M5 (c) remite a la respuesta (A5).
- **El informe sabe y el capítulo no dice:** la fila del M10 del §1 da el naïve primero «(MASE 1.296)», o sea, la
  métrica fijada; la lectura (b) del capítulo, en cambio, ordena el resto por RMSE (A2).
- **No lo vio el informe:** A1, A2, A3, A4, A6, A7, A8 (los avisos de `matmul` del M1; el §9 no los menciona) y A9.

## Segunda lectura (2026-12-03)

Tras la §11 de `R5_cambios.md`. Método igual que en la primera lectura: los diez ejercicios se extrajeron otra vez
de `ensamblado/cap6/` y los veinte bloques corrieron en un proceso nuevo, en una carpeta vacía (R sin red; Python
con `-I`). Cambiaron el texto de los diez, salvo el M6, el bloque R del M10 y los Python del M8 y del M9.

- **Bloques:** R 10/10 y Python 10/10 reproducen su `#>` (`vR5A_bloques_R.out`, `vR5A_bloques_py.out`). El HTML
  ensamblado lleva los diez ejercicios idénticos a la fuente (`vR5A_extrae.out`). Lo de antes está en `vR5A_r1/`.
- **HTTP** (8767, CDP 9281), a 1200 y 375 px, con pistas, soluciones y las dos pestañas: 20/20 sin
  `.katex-error`, sin «$» sueltos, sin desborde, con Prism activo y la consola limpia (`vR5A_revisa.out`).
  Servidor y Chrome cerrados.
- **`sin_literales_diagnostico.py`:** 0.
- **Corrección de método.** En la primera lectura volqué la ayuda de R a `vR5A_ayuda.out` partida en tramos de ocho
  palabras para que el detector no la viera. No se hace así. `vR5A_ayuda.R` lee ahora la ayuda en memoria e imprime
  solo si contiene cada rasgo que el enunciado atribuye a la serie. Ahora lee también el **título**, que la primera
  versión dejaba fuera.

| id | Veredicto | Qué se comprobó |
|---|---|---|
| A1 M2 | **cerrado, con un resto bajo (A11)** | La Respuesta, (b) y (c) tratan el orden de los corderos como «lo que dice un solo tramo, no un diagnóstico de la serie», y (c) pide ganar a las tres que compiten y deja la elección al Módulo 7. Ya no enseña que la referencia de los corderos sea el naïve |
| A2 M10 | **cerrado** | El bloque (a) imprime RMSE y MASE de la partición, ordenados por MASE: 1.964 / 2.503 / 2.581 / 2.587. Coincide con mi MAE/Q (`vR5A_cifras.out`: MAE 6.027 / 7.680 / 7.920 / 7.939, con Q = 3.069). El (b), por MASE: 1.296 / 1.317 / 1.330 / 2.073. Las lecturas dicen que con el RMSE el ARIMA y la deriva se cambian el puesto (9.074 y 9.108; 5.215 y 5.249). Todas las cifras están bajo `#>`. El Python sigue dando las de (b) |
| A3 M7 | **retirado: era un falso positivo mío** | La primera lectura miró solo Description, Format y Details de la ayuda. Su **título** dice que son salidas de residentes de corta duración, de menos de un año (`vR5A_ayuda.out`: «resident departures», «short term» y «<1 year», TRUE). El texto original estaba respaldado. El nuevo («las personas que salen de Australia, por destino y motivo del viaje») también es correcto, pero da menos información. Si se quiere, se puede volver a la redacción original, que la ayuda respalda. Lo que dice la primera lectura sobre la norma 2 y la frase de la comparación «no en el M7 (A3)» quedan anuladas |
| A4 M1 | **cerrado** | (a) pide el RMSE «en las unidades de la serie (ajusta con `lambda = 0`, como el módulo)» |
| A5 M5 | **cerrado** | La pista lleva a comparar qué pronostica el naïve estacional en cada año de prueba con lo que mide Q. Señala el camino sin nombrar la condición |
| A6 M4 | **cerrado** | «o el MASE, que presenta el Módulo 5» |
| A7 M10 | **cerrado** | «qué desenlaces del módulo aparecen aquí» |
| A8 M1 | aceptado por la maestra | los 9 `RuntimeWarning` siguen saliendo, igual que antes |
| A9 M3, M4, M5, M7 | **cerrado** | Cada lectura dice ahora qué partes reproduce Python, y coincide con lo que calcula cada bloque |
| A10 | **cerrado** (no exigía cambio) | En Python se renombró `tslm` a `regresion` / `reg_ult60` en M8 y M9. Los dos bloques corren y dan las mismas cifras |

**Lo nuevo:**

| id | Gravedad | Lugar | Qué | Propuesta |
|---|---|---|---|---|
| A11 | Baja | M2, lectura (b) final y (c) (`templates_1_3.html`, bloque `c6m2-sol`) | «con tres referencias tan cerca» y «que en esta serie quedan cerca» no casan con las cifras que el estudiante tiene en pantalla. En esta partición, el naïve y la deriva están a la par (112 566 y 113 227), pero el naïve estacional va un 32 % detrás (149 004). Lo de «cerca» es cierto desde 60 orígenes (`vR5A_corderos.out`: 106 109 / 105 935 / 94 705 con h = 12), y eso el estudiante no lo ve | (b): «… con dos referencias empatadas y una serie con estación, qué tramo toque puede cambiar el orden, y el Módulo 7 enseña a medirlo desde muchos orígenes.» (c): «… tiene que ganarles a las tres que compiten —naïve, deriva y naïve estacional—, y cuál de ellas es la referencia lo decide una evaluación desde muchos orígenes (Módulo 7), no esta partición.» |

Ninguna otra frase cambiada introduce un problema. Con esto, de los tres hallazgos medios de la primera lectura,
A1 y A2 quedan resueltos y A3 se retira.
