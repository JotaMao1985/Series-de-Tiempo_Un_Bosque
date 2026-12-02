# Cap. 6 · Diagnóstico de ejercicios, autoevaluación, taller y práctica

Archivo: `Htmls_Series/capitulo-6-pronostico-evaluacion.html` (commit `c537b0a`, worktree
`course-content-improvement-227f2c`, 2026-12-01). Diagnóstico, sin ediciones en el repo. Las líneas
citadas son las del HTML ensamblado; el capítulo se ensambla desde `ensamblado/cap6/` (el quiz y el taller
viven en `chapter.js`, l. 947 y 1079; los ejercicios en `templates_10_12.html`, l. 538, 628 y 692) y cualquier
arreglo va allí. Fuera de esta lente: la prosa expositiva, las fuentes y el diseño de las gráficas.

Leído: objetivos de los doce módulos, las consignas de los 14 simuladores, las dos tablas ordenables
(`backtest` 8663, `nilo` 8691), el motor del quiz (6656–7020), el taller (`AUTOEVALUACIONES['auditoria']`,
8591, con la lista de verificación y el bloque de R que lo siguen, 4941–5050), el quiz `cap6` (8723–8935),
los tres ejercicios (5143, 5233, 5297) y la guía del proyecto (`proyecto-pronostico-corte-iii.html`), solo
para ver si los ejercicios la preparan. No se renderizó nada: el comportamiento del motor se leyó en el código.

Escala de veredictos (la de los caps. 2–5): **sirve** (publicable con retoques) · **se puede mejorar**
(núcleo sano, arreglos puntuales) · **hay que rehacer** (no mide lo que dice, se responde sin entender, o
enseña algo incorrecto).

Guiones y salidas (todo en `diagnostico/cap6/diag/`, prefijo `ejercicios_`):

| Guion | Qué hace | Salida |
|---|---|---|
| `ejercicios_carga.py` | palabras, código, simuladores y duración por módulo; primera tarea; consignas | `ejercicios_carga.out` |
| `ejercicios_cap6.R` | reproduce E1–E3 con implementación propia; recalcula las claves y retros del quiz `cap6` (backtest de 61 orígenes con `auto.arima` incluido) y las cifras de los diez pasos del taller | `ejercicios_cap6.out` |
| `ejercicios_smape_trm.py` | de dónde sale el «sMAPE 121.80 %» de la retro c de Q3 | `ejercicios_smape_trm.out` |
| `ejercicios_taller_avisos.R` | si los pasos del taller «se ejecutan sin ningún error ni aviso» | `ejercicios_taller_avisos.out` |
| `ejercicios_vuelca.js` | vuelca los dos quiz con texto visible, clave, pista, retro y tolerancia | `ejercicios_vuelca.json` |
| `ejercicios_longitud_opciones.js` | posición, «la más larga», pistas, tolerancias y el primer fallo de la múltiple del taller | `ejercicios_longitud_opciones.out` |
| `precalculo/audita_posicion_correcta.py` (el auditor del repo, sin tocar) | reparto de posiciones | `ejercicios_audita_posicion.out` |
| `ejercicios_en_pantalla.py` | busca en M1–M12, antes de cada instrumento, las cifras y frases que lo responden | `ejercicios_en_pantalla.out` |
| `ejercicios_proyecto.py` | lo que pide la guía del proyecto frente a lo que practican los ejercicios y el taller | `ejercicios_proyecto.out` |
| `ejercicios_series_lista.R` + `ejercicios_series_usadas.py` | lista de los 152 conjuntos instalados y su aparición en la práctica (ejercicio-guiado y quiz) de los caps. 1–6 | `ejercicios_series_lista.out`, `ejercicios_series_usadas.out` |
| `ejercicios_series_candidatas.R` | diez series candidatas no usadas, medidas para M1, M2, M3, M6, E1, E2 y E3 | `ejercicios_series_candidatas.out` |
| — | `grep -F` de las candidatas en `Htmls_Series/*.html` | `ejercicios_series_grep.out` |

Versiones: R 4.6.0, forecast 9.0.2, tseries 0.10.62. AirPassengers, USAccDeaths, co2 y Nile de `datasets`
coinciden con `precalculo/salidas/datos_series.json`; la TRM (n = 138) se lee de ese JSON.

---

## 0. Resultado de las ejecuciones

### 0.1 Soluciones de los ejercicios (`ejercicios_cap6.out`)

| Ej. | Cifra escrita | Salida real | ¿Coincide? |
|---|---|---|---|
| 1 | 25 orígenes; RMSE móvil snaive 331.3329 · auto 417.3851 · airline 434.9200 · media 942.4677 | idénticas (300 errores por método; `tsCV` y bucle propio coinciden, diferencia máxima 0) | sí |
| 1 | partición única: airline 288.8282 = auto 288.8282 · snaive 341.1639 · media 946.1645 | idénticas; `auto.arima` sobre los 60 de entrenamiento elige el propio airline, de ahí el empate | sí |
| 1 | DM airline–snaive p 0.9497 / 0.3711 / 0.2177; menor p 0.0641 en h = 7; MASE 0.4004 · 0.5012 · 0.5210 · 1.1517; Q 659.9; 933.2 … 259.5 | idénticas | sí |
| 2 | 313.18 · 366.84 · 17.13 %; Q 1.2559; tabla de RMSE, MAE, MAPE, MASE de los cinco métodos | idénticas | sí |
| 2 | «razones peor/mejor … 99.86 con MAPE, 99.81 con MASE» (5292) | sin redondear: **99.808** con MAPE y 99.803 con MASE | casi: el 99.86 no es la razón real (la conclusión «casi coinciden» se refuerza) |
| 3 | Shapiro 0.7312; coberturas 63.8889 … 100 y 79.4444 … 100; anchos 631.1552 / 1138.3547; σ 148.3 / 173.2, error 112.3 / 136.7; cobertura 50 % por h; 186.9 / 138.1; θ̂ −0.874 | idénticas (θ̂ −0.8741); Winkler 95 % = ancho medio en los dos, como dice el texto | sí |

**Todas las cifras de las soluciones se reproducen**, salvo la razón 99.86 del E2 (cosmético).

### 0.2 Claves y retros

| Instrumento | Resultado |
|---|---|
| Quiz `cap6`, 8 preguntas | **Las 8 claves señalan la opción defendible**, pero **dos retros traen una cifra falsa** y **dos claves dicen algo que el capítulo contradice**: (1) **Q3, retro de c**: «el sMAPE da 121.80 %»; el sMAPE de ese pronóstico es **168.30** (168.2965 en R; 168.2955 desde el JSON), y 121.8299 es el APE del **séptimo mes de prueba** (`ape[6]` de `cap6_evaluacion.json`): se copió el campo equivocado. (2) **Q4, retro de a**: «solo tres de los cinco montajes muestran optimismo»; son **cuatro** (vecinos1 +40.0 %, vecinos3 +58.0 %, estacionales +37.0 %, polinomio +99.0 %; solo la regresión sobre rezagos, −21.8 %, no). (3) **Q3, opción d (correcta)**: «El MASE < 1 indica que el pronóstico le gana al método de referencia»; el propio M10 (4721) dice que leer el 1 como frontera «solo lo es a h = 1», y aquí h va de 1 a 24. En los datos la conclusión resulta cierta (la media tiene MAE 2.1698 y el naïve de verdad sobre la misma prueba 5.4848), pero por otra razón que la que el ítem enseña. (4) **Q8, opción c (correcta)**: «ese tramo empieza justo después del escalón de 1899»; la prueba de la partición empieza en **1951, 52 años después**. Lo que sí se mide: la pendiente de la deriva (1871–1950) es −2.9114 por año, porque el entrenamiento incluye el escalón, y la de 1951–1970 es −3.1827: el tramo de prueba baja como la recta. La frase viene del M10 (4741), que la clave repite. Resto de cifras de las retros, todas reproducidas: Q1 (10.155, 18.9154, razón 1.86, cortes 0.85–4.07, MASE 0.2297, Ljung–Box p 0.233), Q3 (1093.29, 116.73, 16 091.65 en −0.0029, MASE 0.6062, 6 meses < 0.1), Q4 (0.0476, 0.0391), Q5 (61), Q6 (sesgo +38.68, RMSE 42.55, razón 0.909, cobertura 95 % 93.4, al 80 % entre 44.3 y 47.5 por horizonte), Q7 (p 0.9662 / 0.4245 / 0.2744; 45.9 %; la diferencia es 1.7181, la retro dice «1.71», de restar las cifras ya redondeadas), Q8 (122.28 / 123.06 / 125.05 y 121.37 / 132.51 / 157.69 / 161.27) |
| Taller `auditoria`, 1 múltiple de 10 opciones | Las cifras de las seis retros se reproducen: paso 2 (rejilla de 27 modelos, ninguno falla: mínimo (1,2,2) AICc 1264.6024 con n 98; mejor con d = 1 (1,1,1) 1267.5074 con n 99; con d = 0, 1282.4986 con n 100), paso 3 (k por defecto 5, p 0.01; con k = 12, 0.7711), paso 5 (10.155 frente a 18.9154), paso 6 (0.1351 frente a 12.8984), paso 8 (2.4935 frente a 3.2153, +28.9 %), paso 9 (1093.29 %, MASE 0.6062). **Pero el paso 6 no es un error según el propio capítulo** (§3) |

### 0.3 Otras comprobaciones medidas

| Qué | Resultado |
|---|---|
| Paso 6 del taller con otra semilla | regresión lineal sobre los rezagos 1..13 de log(AP): el *k*-fold aleatorio es **pesimista en las 200 semillas probadas** (optimismo entre −33.0 % y −13.9 %; 0 semillas con optimismo > 0) |
| «Los diez pasos se ejecutan sin ningún error ni aviso» (enunciado del taller) | falso para el paso 3: `adf.test(log(ap))` emite «p-value smaller than printed p-value». El bloque del propio módulo lo tapa con `suppressWarnings` (`ejercicios_taller_avisos.out`) |
| Paso 3: qué concluye ADF | además del *k*: `adf.test` incluye tendencia, así que rechazar es «estacionaria alrededor de una tendencia», no «estacionaria». Con k = 13, p 0.5152; `ndiffs` 1 y `nsdiffs` 1 |
| Paso 2: el (1,2,2) | raíz MA de módulo 1.0209: la firma de la sobrediferenciación, que el taller no usa como segunda pista |
| Paso 7 («Partir con `window` … y reajustar»), marcado correcto | una sola partición: RMSE 43.1837 frente a 18.9154 por origen móvil. La guía del proyecto pone «Evalúan con una sola partición» como **el primer** fallo de los asistentes «que el taller del módulo 6.11 recorre» |
| E1 frente a la regla del proyecto | 25 orígenes con h = 12; la guía exige al menos 3h = 36 «y nunca menos de 10» (`ejercicios_proyecto.out`): **el ejercicio modelo no cumple el protocolo que se pedirá** |
| E1: ¿cuántas veces gana el airline? | en el 36 % de los 25 orígenes (frente al naïve estacional) |

---

## 1. Cobertura: objetivo × dónde se practica, y cuánto se lee sin hacer nada

### 1.1 La primera tarea llega en el M11, y la siguiente en el M12

`ejercicios_carga.out`:

| Mód. | Palabras de prosa | Líneas de código | Simuladores | Tabla ordenable | Duración declarada |
|---|---|---|---|---|---|
| M1 | 1069 | 67 | 1 | — | 14 min |
| M2 | 541 | 63 | 1 | — | 12 |
| M3 | 553 | 56 | 1 | — | 14 |
| M4 | 661 | 68 | 2 | — | 14 |
| M5 | 452 | 65 | 1 | — | 12 |
| M6 | 817 | 78 | 2 | — | 18 |
| M7 | 1200 | 73 | 2 | — | 18 |
| M8 | 741 | 73 | 1 | 1 | 18 |
| M9 | 756 | 88 | 2 | — | 16 |
| M10 | 1233 | 99 | 1 | 1 | 20 |
| M11 | 578 | 64 | 0 | — | 16 |
| M12 | 1669 (con ejercicios) | 142 | 0 | — | 20 |

- **La primera tarea con respuesta comprobable es el taller, en la línea 4926 (M11).** Antes hay **8201
  palabras** de prosa (8023 en M1–M10 y 178 del M11): **41 min a 200 palabras por minuto, 55 a 150**, más
  730 líneas de código y 14 simuladores. Con la duración que el capítulo declara, **156 min (M1–M10)** sin
  que se pida nada. El quiz `cap6` (5128) y los tres ejercicios (5143, 5233, 5297) van al final del M12.
- **El capítulo no tiene ningún «Para practicar»** (0), frente a los 11 del cap. 5 que acaba de fijar la forma
  (un `ejercicio-guiado` por módulo, ids `c5m1`–`c5m10`).
- Las 14 consignas de simulador **no recogen respuesta y casi todas dan el resultado en la misma frase**:
  «oscila entre 7.7 y 9.0 … de 6.8 a 32.0» (M1, 2793); «verás siempre el mismo patrón» (M3, 3186); «compara el
  MAPE en 100 (25 %) con el de 200 (50 %)» (M4, 3335); «el *k*-fold da 0.0476 frente a … 0.0391, es decir, se
  queda corto en la dirección segura» (M6, 3688), que es la clave de Q4; «promete 16.20 y de verdad da 75.21»
  (M6, 3738); «el SARIMA pasa de 10.35 a 22.61» (M7, 3942); «p = 0.9662, 0.4245 y 0.2744. Son el mismo modelo
  con distinto nombre» (M8, 4239), que es la clave de Q7; «El mínimo está justo en el borde» (M9, 4423). La
  tabla `nilo` (4731) dice en su pie la respuesta de Q8.
- Las preguntas «¿…?» de la prosa (M1 4, M7 3, M8 3) son rótulos de tabla y del diagrama del protocolo, no
  tareas.

### 1.2 Objetivo × práctica

Etiquetas del quiz `cap6`: M1, M5, M4, M6, M7, M9, M8, M10 (`ejercicios_longitud_opciones.out`). Sin ítem:
**M2, M3** (y M12; el M11 tiene el taller).

| Mód. | Objetivo (resumen) | Quiz `cap6` | Taller | Ejercicio | Práctica real |
|---|---|---|---|---|---|
| M1 | residual ≠ error de pronóstico | Q1 (el caso del M1) | paso 5 (el mismo caso) | — | recuerdo; **calcular las dos cifras en otra serie: NADA** |
| M2 | las cuatro referencias; elegir la honesta | — | — | E1, E2 las calculan de paso | **elegir la referencia según la serie: NADA** |
| M3 | RMSE y MAE premian pronósticos distintos | — | — | — (la solución del E2 lo comenta) | **NADA** |
| M4 | los dos fallos del MAPE | Q3 (la tabla del M4) | paso 9 (la misma tabla) | E2 (un tercer fallo: la serie casi plana) | E2 |
| M5 | MASE: leerlo sin dudar | Q2 (20/25) | paso 8 | E1, E2 | E2; Q2 es una división con la fórmula en la pista |
| M6 | cuándo miente el *k*-fold; elegir mirando la prueba | Q4 (el montaje del M6) | paso 6 (contradice a Q4, §3) | — | **ninguna cuenta; la segunda fuga (elegir mirando la prueba), NADA** |
| M7 | origen móvil, ventana, error por horizonte | Q5 (61 orígenes, las cifras del M7) | — | E1, E3 | E1 y E3; **ventana deslizante y error por horizonte: NADA** |
| M8 | backtesting y Diebold–Mariano | Q7 (el caso del M8) | — | E1 (DM) | E1 |
| M9 | cobertura y Winkler | Q6 (la tabla del M9) | — | E3 (cobertura) | E3; **Winkler: nadie lo calcula** (el E3 lo deja igual al ancho) |
| M10 | el procedimiento completo, tres desenlaces | Q8 (el caso del Nilo) | — | E1 replica la lección; E3 usa el Nilo del M10 | E1 |
| M11 | auditar un análisis ajeno | — | el taller | — | el taller (§3) |
| M12 | guía del proyecto | — | — | — | ningún ejercicio pide fijar h, métrica, T₀ o ventana antes de ver resultados (el preregistro del proyecto) |

**Módulos sin ninguna práctica que pida trabajo: M1, M2, M3 y M6** (solo recuerdo en el quiz o nada).
Ningún módulo tiene práctica dentro de él (0 «Para practicar»).

---

## 2. Fichas del quiz `cap6` (`AUTOEVALUACIONES['cap6']`, 8723–8935)

**Motor** (6656–7020; el de los caps. 4–5). En `opcion` y `grafico` el primer fallo deshabilita la opción,
muestra la pista y deja reintentar; el segundo marca la correcta y muestra la retro de la elegida. En
`multiple` el primer fallo dice «De las N que marcaste, X están en la respuesta, y te faltan Y» más la pista
(6952); el segundo, el desglose por opción. La numérica acepta `Math.abs(dada − respuesta) <= tolerancia`
(6873). **El «Resultado: X de 8» suma los aciertos al segundo intento** (6749). Retros: 24 de 24 opciones
con la suya.

Las formas de contestarse solo (`ejercicios_longitud_opciones.out`, `ejercicios_audita_posicion.out`,
`ejercicios_en_pantalla.out`):

- **(a) Posición** — sana: 3 4 2 1 3 (1→1, 2→1, 3→2, 4→1); el auditor del repo pasa. La múltiple Q3, 2 de 4
  en b y d.
- **(b) Tamaño** — **la más larga acierta 4 de 5**: Q1 (115 frente a 52–63), Q6 (164 frente a 57–65: 2.72
  veces la media de las otras), Q7 (116 frente a 64–77), Q8 (153 frente a 77–102). En Q4 la correcta (115) es
  la segunda; la más larga es el distractor a (120). Q3 no cae (marcar las dos más largas da una de dos).
- **(c) Pistas** — **las ocho dan el criterio o la fórmula**, y cuatro apuntan a las palabras de la clave: Q4
  «Compara la dirección del error» (clave: «se quedó corto»); Q6 «Un intervalo demasiado estrecho fallaría en
  los dos niveles. Piensa qué otra cosa puede desplazar…» (descarta a y nombra la b: «desplazado»); Q7 «el
  porcentaje de orígenes ganados está por debajo del 50 % y la tabla agregada dice lo contrario» (clave a); Q8
  «qué tramo concreto de la serie cubre la primera» (clave c: «un tramo»). Q2 da la fórmula entera («el MAE
  del método dividido por la escala Q») y Q5 la regla del último origen.
- **(d) Respuestas en pantalla — 7 de 8 son el caso del módulo con sus cifras**: Q1 es el M1 (2788: «18.92:
  1.86 veces mayor») y la fila de la lista del M11; Q3 es la tabla del M4 (1093.29, 0.6062); Q4 es la consigna
  del simulador del M6 (3692) que la clave parafrasea; Q5 usa n = 144, T₀ = 72, h = 12, los del M7, que dice
  «salen 61 orígenes» (3902); Q6 es la tabla del M9 y la frase de 4472 («con un centro desplazado casi una
  desviación típica, la banda … se queda del lado equivocado»), que la clave copia; Q7 es el M8 (4243, mismas
  p y «el mismo modelo con distinto nombre»); Q8 es el M10 y su tabla ordenable. Solo Q2 trae números nuevos.
- **(e) Retros que filtran** — el taller va **antes** que el quiz y sus retros responden: la del paso 5 («el
  RMSE real es 18.92, casi el doble») es Q1; la del paso 9 («El MASE del mismo pronóstico es 0.6062, es decir,
  mejor que la referencia») es Q3 d, y su «16 092 %» es Q3 b. La del paso 6, en cambio, **empuja a fallar
  Q4**: quien aprendió del taller que «validar la matriz de rezagos con `sample()`» es un fallo elige a. Dentro
  del quiz, las retros adelantan los ejercicios: Q7 («Cuando dos métodos empatan estadísticamente, deciden el
  costo, la simplicidad») es la conclusión del E1; Q6 («Comprobar solo el 95 % habría dado el intervalo por
  bueno») es la del E3; la retroFallo de Q5 explica el desfase de `initial` que el E1 necesita.
- **Tolerancias**: no castigan el redondeo. Q2 (0.8 ± 0.01) acepta 0.8 y 0.805 y rechaza 1.25 (la división
  invertida), que la retroFallo nombra; Q5 (61 ± 0.5) rechaza 60 y 62, y la retroFallo nombra el 60. Las dos
  numéricas son triviales: una división y una resta con la regla en la pista.

| # | Línea | Tipo · etiqueta | Nivel | Veredicto |
|---|---|---|---|---|
| Q1 | 8725 | opción · M1 | recordar el caso del M1 | se puede mejorar |
| Q2 | 8753 | numérica · M5 | dividir, con la fórmula en la pista | se puede mejorar |
| Q3 | 8764 | múltiple · M4 | recordar la tabla del M4 | se puede mejorar (dos arreglos obligados) |
| Q4 | 8792 | opción · M6 | recordar la consigna del simulador | **hay que rehacer** |
| Q5 | 8820 | numérica · M7 | contar con los números del M7 | **hay que rehacer** |
| Q6 | 8831 | gráfico · M9 | recordar la frase del M9 | **hay que rehacer** |
| Q7 | 8876 | opción · M8 | recordar el caso del M8 | **hay que rehacer** |
| Q8 | 8904 | opción · M10 | recordar el caso del M10; clave con un dato falso | **hay que rehacer** |

**Q1 · residual frente a error.** Distractores buenos (b y d son prácticas correctas que no responden la
pregunta). Pero es el caso del M1 con sus cifras, la correcta es la más larga (1.96 veces), y la retro del
paso 5 del taller la responde antes. *Mejora*: otra serie con sus dos cifras (§7: `nsw_offences` Theft,
residuales 844.47 frente a 2117.38 por origen móvil) y opciones parejas.

**Q2 · MASE = 20/25.** Número nuevo, pero la pista da la fórmula: queda una división. *Mejora*: dar un tramo
corto de entrenamiento para calcular Q, o preguntar la lectura con h > 1, que es lo que el M10 matiza.

**Q3 · MAPE y MASE de la TRM.** Dos arreglos obligados: la retro de c (sMAPE 168.30, no 121.80, §0.2) y la
redacción de d, que contradice el M10 (decir «menos error que el naïve a un paso dentro del entrenamiento»,
como la retroAcierto de Q2). Además es la tabla del M4 y la retro del paso 9 del taller lo responde. *Mejora*:
otra serie que cruce el cero (§7: `us_change` Consumption).

**Q4 · *k*-fold con rezagos.** La clave repite la consigna del simulador del M6 («se queda corto en la
dirección segura»), la pista lo señala, la retro de a trae una cifra falsa («tres de los cinco»: son cuatro) y
el taller enseña lo contrario (§3). *Rehacer*: con otra serie y pidiendo el criterio, no la lectura; §7 da
`nsw_offences` Theft (rezagos −6.9 %, 3 vecinos +56.2 %, polinomio +85.1 %).

**Q5 · número de orígenes.** Mismos n, T₀ y h que el M7, que imprime el 61; la pista da la regla. *Rehacer*:
otros números (p. ej. con `initial` de `tsCV`, que es donde el M7 dice que se tropieza).

**Q6 · cobertura del naïve estacional.** Buen gráfico y buena idea. Pero la clave copia la frase de 4472, es
2.72 veces más larga que las otras y la pista descarta a y nombra la b. *Rehacer*: otro método o serie y
opciones parejas; §7 da `forecast::gas`, cuyo naïve cubre 27.1 / 51.7 / 65.8 % al 50 / 80 / 95 %.

**Q7 · Diebold–Mariano SARIMA frente a `auto.arima`.** Es el M8 con sus p y su frase; la correcta es la más
larga; la pista apunta a ella. *Rehacer*: dar p de otro par y pedir la decisión; §7: `aus_births` Victoria,
donde el airline gana al naïve estacional solo en el 43.3 % de los orígenes y los p (Bartlett) son 0.0207 /
0.3356 / 0.5435 en h = 1, 6, 12.

**Q8 · el Nilo.** La clave trae un dato falso (el tramo de prueba no empieza tras el escalón, §0.2), la
correcta es la más larga y el M10 y su tabla lo resuelven en pantalla. *Rehacer*: corregir el mecanismo («la
deriva hereda la pendiente que el escalón de 1899 deja en el entrenamiento, y 1951–1970 baja a ese ritmo») y
llevarlo a otra serie (§7: `us_change` Consumption, donde la partición corona a la media y el origen móvil al
modelo).

---

## 3. El taller del M11 (`AUTOEVALUACIONES['auditoria']`, 8591)

Una múltiple de 10 pasos, 6 correctos (2, 3, 5, 6, 8, 9), retro por opción, pista y retroAcierto.

**¿Son errores de verdad?** Cinco sí, y se reproducen (§0.2): AICc entre distintos d (paso 2), ADF con k < m
(3), residuales como pronóstico (5), MASE sin frecuencia (8), MAPE sobre retornos (9). **El sexto no:**

- **Paso 6** («`sample(rep(1:5, …))` para validar de forma cruzada la matriz de rezagos») se marca como
  fallo, pero el M6 midió que con una regresión sobre esos rezagos el *k*-fold aleatorio **no** es optimista
  (−21.8 %; en las 200 semillas probadas, entre −33.0 % y −13.9 %), el M6 lo dice (3718: «Con una regresión
  sobre rezagos no ocurre») y **Q4 del quiz lo pregunta con esa clave**. La retro justifica el fallo con el
  polinomio de grado 8, **que no usa la matriz de rezagos** (predice con t). Con 1 o 3 vecinos sobre los
  rezagos sí sería fallo (+40.0 %, +58.0 %), pero el paso no dice qué modelo se valida. Tal como está, el
  taller enseña lo contrario que su propio capítulo.

**Lo que el taller no cuenta:**

- **Paso 7, una sola partición, marcado correcto** («Es el mínimo honesto del Módulo 6»). La guía del proyecto
  dice que los asistentes «Evalúan con una sola partición … y el taller del módulo 6.11 las recorre», y el M10
  enseña que esa partición corona al peor método. Del mismo modo, **los grados de libertad del Ljung–Box**,
  que la guía pone en esa misma lista, no aparecen (el paso 4 usa `checkresiduals`, que los pone bien: df 22
  con lag 24). De los cuatro fallos que la guía atribuye al taller, el taller trata dos.
- Fallos del propio capítulo que no entran: elegir el modelo o la métrica mirando la prueba (M6, la «otra
  fuga»), reutilizar los coeficientes en cada origen (M7), las filas incompletas de `tsCV` (M7), el aviso de
  varianza negativa de `dm.test` (M8).
- En el paso 3 hay un segundo error que no se nombra: `adf.test` contrasta contra «estacionaria alrededor de
  una tendencia», no contra «estacionaria». Y en el paso 2, el (1,2,2) tiene una raíz MA de módulo 1.0209, la
  firma de la sobrediferenciación.
- El enunciado («Los diez pasos se ejecutan sin ningún error ni aviso») es falso para el paso 3: `adf.test`
  avisa, y el bloque del módulo lo calla con `suppressWarnings`.
- El flujo mezcla tres series (`nilo`, `ap`, la TRM) aunque se presenta como lo que produce un asistente al
  pedirle «modela y pronostica esta serie».

**¿Se contesta sin entender?**

- **El número de correctas se anuncia cuatro veces**: el objetivo («un caso con seis errores reales»), la
  nota («Por qué estos seis errores»), el título («Encuentra los seis fallos») y el enunciado («hay
  **seis**»).
- **Las respuestas están debajo, en el mismo módulo**: la lista de verificación (4941–4956) trae las seis
  filas con la cifra que delató cada una, y el bloque de R siguiente se titula «Los seis fallos» y los
  numera. Basta desplazarse.
- El motor, tras el primer fallo, dice cuántas de las marcadas son correctas: marcar 2, 3, 5, 6, 8 devuelve
  «5 están en la respuesta, y te falta 1»; marcar las diez, «6 están en la respuesta, y te faltan 0». Con el
  «seis» anunciado, el segundo intento es casi gratuito.
- Longitud: las correctas miden 99.7 caracteres de media y las incorrectas 86.0; marcar las seis más largas
  acierta cuatro.
- Posiciones 2, 3, 5, 6, 8, 9: el auditor del repo pasa, pero el patrón es regular (no, sí, sí, repetido).

**¿La corrección parcial puntúa lo que debe?** No hay corrección parcial: el motor puntúa exacto o nada
(`exacto`, 6932) y el resumen dice «Resultado: X de 1». Quien encuentra cinco de los seis obtiene lo mismo que
quien no encuentra ninguno; quien marca los diez, lo mismo que quien marca uno. Lo «parcial» es solo el
mensaje del primer fallo, y ese mensaje es el que regala la respuesta. El comentario del código (8587) dice
que el componente «ya corrige parcialmente»: corrige parcialmente la retro, no la nota.

Veredicto: **hay que rehacer**. El núcleo vale (cinco errores reales, con su cifra, en la forma en que los
comete un asistente), pero uno de los seis enseña lo contrario que el M6 y Q4, las respuestas están en
pantalla y anunciadas, y la puntuación no distingue 5 de 0. *Rehacer*: (1) cambiar el paso 6 por uno que sí
mienta (3 vecinos sobre los rezagos, o el polinomio en t) o por la otra fuga del M6 (elegir el modelo con el
menor RMSE de prueba); (2) marcar el paso 7 como fallo o cambiarlo, y añadir los grados de libertad del
Ljung–Box, para que el taller cubra lo que la guía del proyecto dice que cubre; (3) no anunciar cuántos son;
(4) llevar la lista de verificación y el bloque de R detrás de la corrección (o a un desplegable); (5) una
pregunta por paso (sí/no con su retro) para que el resumen cuente aciertos; (6) una sola serie en el flujo, y
corregir «sin ningún aviso».

---

## 4. Fichas de los ejercicios guiados (M12, 5143–5413)

Comunes a los tres: van después del quiz, en el último módulo; las soluciones solo están en R; no fijan
entregables; **los tres usan series ya practicadas** (USAccDeaths: caps. 1 y 2; co2: caps. 1 y 2; Nile:
cap. 4 y caso del M10, `ejercicios_series_usadas.out`). Ninguno pide decidir antes de ver resultados (h,
métrica, T₀, ventana), que es lo primero que pide el preregistro del proyecto.

| Ej. | Serie | Módulos | Veredicto |
|---|---|---|---|
| E1 | USAccDeaths | M2, M5, M7, M8, M10 | **se puede mejorar** |
| E2 | co2 | M2, M3, M4, M5 | **se puede mejorar** |
| E3 | Nile | M7, M9 | **se puede mejorar** |

**E1 · partición frente a origen móvil y DM (5143).** Cifras exactas, y el ejercicio pide trabajo real con
un desenlace que no está en pantalla (USAccDeaths no aparece en M1–M11). Pero:
1. **25 orígenes con h = 12 no cumplen la regla del proyecto** (≥ 3h = 36): el ejercicio que sirve de modelo
   enseña un protocolo que el proyecto no admitiría, sin decirlo.
2. **La pista anticipa la conclusión** («en los primeros orígenes está estimando dos parámetros con poco más
   de veinte datos efectivos»), y la retro de Q7 da la regla de decisión.
3. El «modelo más complejo» de la partición empata con `auto.arima` porque `auto.arima` elige el mismo
   airline; la solución no lo dice.
*Mejora*: una serie mensual larga (§7: `nsw_offences` Theft, n 348, 60 orígenes: la partición corona al
naïve y deja al modelo tercero; el origen móvil corona al modelo; DM del modelo contra el naïve estacional p
1e-04 / 0.1935 / 0.8308), una pista que pregunte sin adelantar, y pedir antes el preregistro (h, métrica, T₀).

**E2 · el MAPE de la media en co2 (5233).** La lección (un MAPE bajo en una serie que varía poco respecto de
su nivel) es nueva: no está en los módulos. Pero:
1. **El enunciado da la cifra** (7.60 %) y pregunta «¿Es un buen resultado?», que se contesta sin calcular.
2. **La pista da la comparación y la conclusión** («compáralo con el MAPE del naïve estacional sobre
   AirPassengers (15.52 %), que es un método mucho mejor sobre una serie mucho más difícil»).
3. co2 es práctica de los caps. 1 y 2; la razón «99.86» no es la real (99.81).
4. Es una sola partición: no practica el origen móvil.
*Mejora*: otra serie y sin la cifra en el enunciado (§7: `aus_births` Victoria, variación 63.5 %, MAPE de la
media 13.03 % y MASE 5.52; `aus_production` Beer, MAPE 6.36 % y MASE 1.77), y que la pista pregunte por el
denominador sin dar la comparación.

**E3 · cobertura en cinco niveles sobre el Nilo (5297).** Cifras exactas y una buena descomposición (σ
frente al error real, el exceso por horizonte). Pero:
1. **Es el caso 3 del M10 con el mismo montaje** (T₀ = 60, h = 5, 36 orígenes, ARIMA(1,1,1) y naïve), y dos de
   sus piezas están impresas: el Shapiro p = 0.7312 (M9, 4493) y la cobertura del 100 % al 95 % («Los cinco
   métodos cubren el 100 %», M10, 4770).
2. **La pista da la estructura de la respuesta** («si todos los excesos tienen el mismo signo, la explicación
   es una sola y no cinco»), y la retro de Q6 da la moraleja.
3. Solo practica la sobrecobertura; el capítulo no tiene ningún ejercicio donde el intervalo cubra de menos.
4. Winkler no se calcula (coincide con el ancho porque nadie se sale).
*Mejora*: una serie donde el modelo **subcubra** con residuales no normales (§7: `nsw_offences` Theft, modelo
39.6 / 66.2 / 81.2 % al 50 / 80 / 95 % con Shapiro p < 0.0001, mientras el naïve sobrecubre 85.0 / 96.2 /
99.2), con Winkler, para que cobertura y Winkler puedan discrepar.

---

## 5. Simuladores y tablas como práctica

Catorce simuladores en M1–M10 y dos tablas ordenables, todos sobre AirPassengers, la TRM y el Nilo. Ninguno
recoge una respuesta. Las consignas dicen el resultado (§1.1) y tres de ellas son la clave de un ítem del quiz
(Q4, Q7 y, con la tabla `nilo`, Q8).

---

## 6. ¿Preparan la guía del proyecto?

`ejercicios_proyecto.out`. La guía pide: preregistro (aparece 30 veces) de h, métrica, T₀ y ventana con su
razón; al menos 3h orígenes y nunca menos de 10; referencia; Diebold–Mariano; cobertura al 80 y al 95 % **y**
Winkler; declaración de uso de IA.

| Lo que pide el proyecto | Dónde se practica en el cap. 6 |
|---|---|
| decidir h, métrica, T₀ y ventana antes de mirar | **en ningún sitio**: los tres ejercicios los dan hechos |
| ≥ 3h orígenes | E3 sí (36 ≥ 15); **E1 no** (25 < 36) |
| ventana deslizante frente a expansiva | **en ningún sitio** |
| referencia adecuada a la serie | E1 y E2 las calculan; nadie elige |
| Diebold–Mariano | E1 |
| cobertura 80 y 95 % | E3 (cinco niveles) |
| Winkler | **en ningún sitio** (el E3 lo deja igual al ancho) |
| auditar lo que produce un asistente | el taller, que no trata la partición única ni el Ljung–Box que la guía le atribuye |

---

## 7. Datos: qué series usa la práctica y cuáles faltan

**Medido** (`ejercicios_series_usadas.out`: los 152 conjuntos instalados de datasets, forecast, tsibbledata,
fpp3 y tsibble, más la TRM y las simuladas, buscados en cada `ejercicio-guiado` y cada quiz de los caps. 1–6).

- **Práctica de los caps. 2–5**: AirPassengers, BJsales, EuStockMarkets, JohnsonJohnson, LakeHuron, Nile, PBS,
  Seatbelts, TRM, UKDriverDeaths, UKgas, USAccDeaths, WWWusage, airmiles, aus_retail, austres, beaver2,
  canadian_gas, co2, discoveries, gafa_stock, global_economy, lh, lynx, nhtemp, ny_childcare, pelt, souvenirs,
  sunspot.year, treering, us_employment, us_gasoline, wineind, woolyrnq y series simuladas.
- **Práctica del cap. 1**: AirPassengers, UKgas, USAccDeaths, aus_production (columna Gas), co2, fdeaths,
  mdeaths, nottem, sunspots.
- **El cap. 6 repite todas las suyas**: USAccDeaths (caps. 1, 2), co2 (caps. 1, 2), Nile (cap. 4), la TRM
  (caps. 2, 4, 5), AirPassengers (caps. 1, 2, 3, 5).

Candidatas (`ejercicios_series_candidatas.out`; ninguna aparece en `Htmls_Series/`, salvo el conjunto
`aus_production`, cuya columna Gas usa el quiz del cap. 1: `ejercicios_series_grep.out`). Todas con 60 orígenes
de ventana expansiva (h = 12 mensual, 8 trimestral, 5 diaria); modelo airline (log si la serie es positiva) o
ARIMA(0,1,1) si no hay estación.

| Para | Candidata | Lo medido que la hace servir |
|---|---|---|
| **M1** · residual frente a error | `nsw_offences`, Theft (mensual, n 348) | residuales 844.47 frente a 2117.38 por origen móvil (razón 2.51); en 11 cortes la razón va de 0.63 a 4.64, con 2 cortes < 1, como el 0.845 del M1 |
| | `forecast::gas` (mensual, n 476) | 1527.03 frente a 4213.02 (2.76); cortes entre 1.51 y 4.48 |
| | contrapunto: `aus_vehicle_sales`, Passenger (n 288) | razón 0.73 y **los 11 cortes < 1**: los residuales no siempre son optimistas; sirve para «comprobar, no suponer» |
| **M2** · qué referencia | `aus_production`, Electricity (trimestral, n 218) | con estación, **gana la deriva** (RMSE 1957.06 frente a 2194.13 del naïve estacional) |
| | `nsw_offences`, Theft | mensual y **gana el naïve** (2210.96 < deriva 2216.73 < naïve estacional 2509.18) |
| | `us_change`, Consumption (trimestral, n 198) | **gana la media** (0.5235 < naïve 0.5403) |
| **M3** · RMSE frente a MAE | `aus_vehicle_sales`, SUV (n 288) | naïve estacional frente a deriva: ganadores distintos en 9 de 60 orígenes; naïve frente a naïve estacional, en 13 de 60 |
| | `aus_vehicle_sales`, Passenger | **el segundo puesto agregado cambia**: por RMSE la media (6174.04 < naïve 6486.55), por MAE el naïve (4975.23 < media 5134.91) |
| | `aus_production`, Beer (n 218) | media frente a naïve: ganadores distintos en 14 de 60 orígenes |
| **M6** · cuándo miente el *k*-fold | `nsw_offences`, Theft (log, rezagos 1..13) | reproduce el patrón del M6: rezagos −6.9 %, 3 vecinos +56.2 %, polinomio de grado 8 +85.1 % |
| | `aus_arrivals`, Japan (trimestral, n 127) | polinomio: *k*-fold 0.1944 frente a 4.7643 en el bloque final; 3 vecinos +44.0 % |
| | aviso para el diseño: `forecast::gas`, `aus_production` Electricity | la regresión sobre rezagos sale «optimista» (+38.1 %, +49.0 %), pero el origen móvil de un paso da lo mismo que el *k*-fold (0.0570 frente a 0.0542; 0.0196 frente a 0.0189): el bloque final es más difícil, no hay fuga. La práctica tiene que comparar el *k*-fold con el origen móvil, no solo con el bloque final, que es lo que mide el «optimismo» del M6 |
| **E1** · partición frente a origen móvil + DM | `nsw_offences`, Theft | partición: naïve 740.54 < deriva < modelo 1080.19; origen móvil: modelo 2117.38 primero; DM frente al naïve estacional p 1e-04 / 0.1935 / 0.8308 |
| | `us_change`, Consumption | partición: la media primera y el modelo último; origen móvil: el modelo primero (0.5018) |
| | `aus_births`, Victoria (n 564) | el naïve estacional gana en los dos (225.88 frente a 232.56 del airline por origen móvil); el airline gana solo en el 43.3 % de los orígenes; DM 0.0207 / 0.3356 / 0.5435 |
| **E2** · MAPE que halaga | `aus_births`, Victoria | variación 63.5 %; la media tiene MAPE 13.03 % y MASE 5.52 |
| | `aus_production`, Beer | MAPE 6.36 % y MASE 1.77 |
| | `forecast::gold` (diaria, 34 NA interpolados) | MAPE 1.03 % y MASE 1.31: un MAPE «excelente» peor que la referencia |
| **E3** · cobertura | `nsw_offences`, Theft | el modelo **subcubre**: 39.6 / 66.2 / 81.2 % al 50 / 80 / 95 %, Shapiro p < 0.0001; el naïve sobrecubre 85.0 / 96.2 / 99.2 (orígenes de 3 en 3) |
| | `forecast::gas` | naïve 27.1 / 51.7 / 65.8 %; modelo 51.2 / 77.1 / 91.7 % |
| | `aus_vehicle_sales`, SUV | el modelo sobrecubre (87.9 / 99.6 / 100 %) y el naïve subcubre al 50 % (57.1) |
| **Q3, Q4 del quiz** | `us_change`, Consumption | cruza el cero (mín −2.28, máx 2.32): el MAPE no sirve y el MASE sí |

Para M7 (ventana deslizante) y M9 (Winkler) cualquiera de las mensuales largas (`nsw_offences`, `gas`,
`aus_births`) tiene longitud de sobra: el barrido no midió la ventana deslizante ni el Winkler, y antes de
proponerlas para eso hay que medirlo.
