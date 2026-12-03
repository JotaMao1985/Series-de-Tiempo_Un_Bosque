# Capítulo 6 · ronda R5 «práctica» · cambios

> Las §0–§10 describen la entrega antes de los verificadores; donde difieran, manda la §11 («Tras los verificadores»).

Fecha: 2026-12-03. Un solo redactor (subagente redactor R5, Opus 5.5). **Sin commits ni push.**
Alcance: T5.1 y T5.2 de `PLAN_Mejora_Cap6.md` (D11, D12, §7.1). Base: `888ecb5` (R4 publicada). Fuente:
`diagnostico/cap6/ejercicios.md` (sobre `c537b0a`), contrastado con lo que R1–R4 ya habían resuelto, y las notas
`para_r5` de la R4.

## 0 · Archivos

- `ensamblado/cap6/templates_1_3.html`, `templates_4_6.html`, `templates_7_9.html`: un «Para practicar» en cada
  módulo del 1 al 9, antes del párrafo que cierra el módulo; en el M6, el `<h3>` del «eslogan».
- `ensamblado/cap6/templates_10_12.html`: el «Para practicar» del M10; el M11 rehecho (objetivo, nota, análisis a
  la vista, cabecera del taller, lista de verificación, aviso, desplegable de comprobaciones; sale el bloque R «Los
  seis fallos», se queda el de Python sobre `nobs`); en el M12, «Diez preguntas…» y los ejercicios 1–3 rehechos.
- `ensamblado/cap6/chapter.js`: `AUTOEVALUACIONES['auditoria']` y `AUTOEVALUACIONES['cap6']` enteros. Nada más
  (ni el motor, ni simuladores, ni tablas).
- `ensamblado/ensambla_cap6.py`: comprobaciones de ejercicios (3 → 13, paneles `c6mN-*`), botones (6 → 26),
  derivaciones (1 → 2), mensaje final, minutos de `courseData` y su comentario.
- `Htmls_Series/capitulo-6-pronostico-evaluacion.html`: reensamblado (748 KB).
- `Htmls_Series/index.html`, `Htmls_Series/README.md`: 64 → 75 preguntas, 59 → 69 ejercicios (`cuenta_sitio.py`).
- Guía del proyecto: `proyecto/modulos/m1-como-funciona.html`, `m2-que-serie-vale.html`,
  `proyecto/audita_proyecto.py` (dos comprobaciones) y `Htmls_Series/proyecto-pronostico-corte-iii.html`
  (reensamblada con `ensambla_proyecto.py`). Ver §5.
- Registro: `bibliografia/contraste/cap6.yml` (lo escribe `r4_registro.py`), `cap6_inventario.tsv`
  (`r4_inventario.py`); fuera de git, `bibliografia/_local/herramientas/cap6/r4_entradas.json` (copia previa en el
  scratchpad de la sesión, `respaldo_r5/`) y `r5_ayuda_datasets.out`.
- `diagnostico/cap6/comprobaciones/r5_*` (§9).

No se tocó: caps. 1–5 (sin diff), armazón y motor del quiz, plantilla, `simulacro.js`, bancos, preparciales,
`genera_cap6.R`, fechas, rúbrica ni calendario de la guía. Ninguna clase nueva de Tailwind (`compila_tailwind.py
--comprobar` en verde; un `y[a:T]` del código del M7 la generaba como propiedad arbitraria y se escribió
`y[seq(a, T)]`).

**Cómo está hecha la edición.** `r5_edita.py` parte de `git show 888ecb5:…` y aplica la ronda (textos en
`r5_textos_practicar.py`, `r5_textos_m11_m12.py`, `r5_autoevaluaciones.js`, `r5_quiz_cap6.js`); `--comprobar` dice
si los archivos de trabajo son los que produce. El código de cada solución vive en `r5_bloques/<id>.R` y `.py`;
`r5_reprex.R` / `r5_reprex.py` los ejecutan y escriben cada salida bajo su línea, y eso es lo que se pega. Las cifras
que no están bajo un `#>` (retros del taller y del quiz) están en `r5_cifras.out` con etiqueta. Cadena completa:
`r4_reune.py → r4_ediciones_maestra.py → r4_marca.py → r5_edita.py → ensambla_cap6.py → r5_registro.py →
r4_registro.py → r4_inventario.py → audita_citas.py --uso`. **Ojo:** `r4_marca.py` parte del commit de la R3 y
reescribe las plantillas; tras él hay que correr `r5_edita.py` (que parte de `888ecb5`, la R4 ya aplicada).

## 1 · T5.1 · Diez «Para practicar» (M1–M10)

Forma del cap. 5 (`.exercise` > `.ejercicio-guiado`, tres entregables con letras, pista, solución; ids `c6mN-pista`,
`c6mN-sol`), con **R y Python en pestañas** dentro de la solución (todos los módulos del cap. 6 usan los dos). Python
lee los mismos datos de Rdatasets (`get_rdataset`), y las cifras coinciden con R salvo donde se dice (optimizador o
reparto aleatorio). Ninguna serie estaba en la práctica de los caps. 1–6 (`ejercicios_series_usadas.out`, grep en
`Htmls_Series/`); lo que el enunciado dice de cada una sale de su ayuda (`r5_ayuda_datasets.R`) o de lo que imprime
el bloque.

| Mód. | Serie | Qué ejercita (hueco de `ejercicios.md` §1.2) | Qué calcula |
|---|---|---|---|
| M1 | `gas` (forecast) | residual ≠ error en otra serie (antes: NADA) | RMSE residual del *airline* (1527.03) y, en tres orígenes, residual frente a pronóstico: razón 1.29, 5.32, 1.83 |
| M2 | `aus_livestock`, terneros y corderos de Victoria | elegir la referencia según la serie (antes: NADA) | cuatro referencias, 24 meses: en los terneros gana el naïve estacional con mucha diferencia (ρ̂₁₂ 0.927, `nsdiffs` 1); en los corderos (0.413, `nsdiffs` 0) la partición pone delante al naïve, pero es una lectura provisional de un tramo que el ejercicio remite al M7 (desde 60 orígenes gana el naïve estacional, según el verificador A); la media, 3.3 veces peor |
| M3 | `aus_vehicle_sales`, turismos | RMSE y MAE con ganadores distintos (antes: NADA) | media y naïve desde 60 orígenes: RMSE elige la media (6174/6487), MAE el naïve (4975/5135); 3 orígenes en desacuerdo; cuantiles del error |
| M4 | `aus_migration`, WA | MAPE cerca del cero | MAPE de la media 3713.72 % (mediana 75.59, máximo 38155.80 % con y = 12); MAPE y MAE ordenan distinto |
| M5 | `aus_accommodation`, ACT y NSW | Q a mano, comparar entre series, trampa de `as.numeric`, h ≤ m | Q 3.363 / 38.675; MASE 3.521 / 2.694; `ts` 2.694 frente a vector 2.149; por años 2.717→4.325 y 1.869→3.520 |
| M6 | `aus_arrivals`, Japón | cuándo engaña la validación (antes: ninguna cuenta) | k-fold, origen móvil de un paso, validación «tan lejos como el bloque» y bloque final, para rezagos y polinomio: 0.1911/0.2439/31.1276/4.7643 |
| M7 | `aus_outbound`, vacaciones en Fiyi | ventana deslizante y error por horizonte (antes: NADA) | `tslm` expansiva 0.2483 frente a deslizante (48) 0.0894, en h 1/6/12; `initial = T0 − 1 = 102` reproduce el bucle (diferencia 0) |
| M8 | `aus_births`, QLD | backtesting y DM | naïve estacional, `tslm` y `tslm` de 60 meses: 83.3 % de orígenes ganados, DM (Bartlett) p 0.0009 / 0.2661 / 0.9803 |
| M9 | `aus_vehicle_sales`, otros vehículos | cobertura a dos niveles y Winkler (antes: nadie calculaba Winkler) | cobertura 74.2/94.2 y 73.5/97.1; Winkler 9130.8 frente a 7088.6: el 95 % solo habría elegido mal |
| M10 | `gold` (forecast) | el procedimiento entero, los desenlaces | ordenado por el MASE fijado: partición de 5 días, la media primera (1.964); 60 orígenes, naïve 1.296 < deriva 1.317 < ARIMA 1.330 < media 2.073; DM ARIMA–naïve p 0.4398 / 0.9985 |

Las pistas dicen por dónde entrar (qué función, qué estructura de datos, qué módulo), no qué concluir.

## 2 · T5.2 · Ejercicios 1–3 (rehechos, solo R, con entregables)

- **E1 · `us_change`, Consumption** (trimestral, sin estación). Preregistro antes de calcular (h = 8, MASE con escala
  de un paso, T₀ = 131, 60 orígenes ≥ 3h = 24, expansiva, referencias sin estación; el orden del modelo, MA(3) con
  media, sale de `auto.arima` sobre el primer entrenamiento). **Corregido tras el verificador B (§11):** con el MASE
  preregistrado la partición y el origen móvil ordenan igual (modelo primero: 0.4573 y 0.5545); solo el RMSE pone a
  la media delante en la partición, por una milésima. DM (power = 1, Bartlett) p 0.0024 / 0.0898 / 0.3351.
- **E2 · `aus_production`, Beer.** Sin la cifra en el enunciado. **Desde el verificador B, por origen móvil** (h = 8,
  24 orígenes): MAPE de la media 6.08 % y MASE 1.69; el naïve estacional 3.22 % y 0.86; lo evaluado recorre el 30.9 %
  de su nivel. (c) con la condición que pedía la R4.
- **E3 · `nsw_offences`, Theft.** El *airline* **subcubre** (37.9/63.2/77.9) y el naïve sobrecubre (82.8/95.6/99.3);
  el Winkler prefiere al *airline* al 80 % y al naïve al 95 %; la σ_h del modelo (0.0350, 0.0998 en log) frente al
  error real (0.0668, 0.1682), sin sesgo.

## 3 · El quiz (`AUTOEVALUACIONES['cap6']`), ítem por módulo

| # | Mód. | Tipo | Qué pide | Cifras |
|---|---|---|---|---|
| 1 | 1 | opción | cuál de cuatro cifras de `accuracy()` es error de pronóstico (la fila Training set de un pronóstico también es de residuales: nota [A] de la R4) | — |
| 2 | 2 | opción | referencia honesta (naïve) frente a escala del MASE (naïve estacional) | — |
| 3 | 3 | opción | ganador por RMSE y por MAE de dos vectores de errores | [Q3] |
| 4 | 4 | múltiple | cero, sMAPE, cambio de unidades, Celsius → Fahrenheit (correctas 1 y 3) | [Q4] |
| 5 | 5 | numérica | MASE con Q a mano y m = 4 (1.5 ± 0.01; la retro nombra 0.3438 y 0.6667) | [Q5] |
| 6 | 6 | opción | qué validación habría avisado del polinomio | texto del M6 |
| 7 | 7 | numérica | `initial` de `tsCV()` para T₀ = 60 (59 ± 0.5) | [Q7] |
| 8 | 8 | opción | DM por horizonte, nacimientos de Victoria, *airline* frente a naïve estacional | [Q8] |
| 9 | 9 | numérica | Winkler de [90, 110] con y = 115 (220 ± 0.5) | [Q9] |
| 10 | 10 | opción | qué se reporta si nadie se distingue del naïve | — |

Posiciones (taller y quiz juntos, como mide el auditor): 2413241342 · 314213; 4 en cada posición (25 %), racha 1;
la múltiple, {1, 3}. **Longitudes** (`r5_longitudes.out`): la más larga acierta 1 de 10 en el taller y 1 de 6 en el
quiz (antes, 3 de 4 legibles en el quiz); la más corta, 1 y 1. En la múltiple ni las dos más largas ni las dos más
cortas son las correctas. Ninguna retro trae una cifra de otro ítem ni de un ejercicio posterior. Las series del quiz
no salen en otra práctica, salvo el objeto `aus_births` (Victoria en la pregunta 8; Queensland, con el mismo diseño, en
el «Para practicar» del M8). Posiciones y longitudes, al día en §11.

## 4 · El taller del M11 (D12)

- **El análisis, a la vista:** diez pasos sobre el gasto trimestral en tabaco de Victoria (`aus_tobacco`), una sola
  serie, cada paso un bloque con su salida y, en comentario, la conclusión que se saca. Corre sin errores ni avisos.
- **Una pregunta de opción por paso** (4 opciones), así el resultado cuenta pasos juzgados bien («X de 10») en vez de
  todo o nada; el motor no se tocó. No se anuncia cuántos hay que corregir.
- **Fallos según el capítulo:** 3 AICc entre distintos d (142 frente a 141 observaciones); 4 Ljung–Box con
  `fitdf = length(coef(fit))`, que cuenta la deriva (0.3962 frente a 0.5628); 5 residuales como error (0.1110 frente
  a 0.1671 desde 40 orígenes); 6 **una sola partición** (otros tramos dan 0.0504–0.2549); 7 **elegir el modelo
  mirando la prueba** (promete 0.0405, da 0.1668); 9 `as.numeric()` (0.6488 frente a 0.8154). Bien: 1, 2 (partición
  temporal), 8 (MAPE en una serie lejos del cero) y 10 (abanico sin cobertura: incompleto, no erróneo). El paso 6
  viejo (validación aleatoria de la matriz de rezagos, que contradecía al M6) salió.
- **La lista de verificación** sin la columna de cifras del taller, con lo que se trató en cada módulo (diez filas);
  las comprobaciones en R, en un desplegable «para después de responder». El aviso de las «22 … 11 estaban mal»
  **se retira** (sin registro que lo compruebe), con el texto que propuso el lector F de la R4; ya no dice qué
  «predice» un asistente. La nota «Por qué estos seis errores» se sustituye por una que dice que el análisis está
  escrito para el taller. Sobre la IA queda solo la regla del curso (c6-m11-60, -61, sin cambio de texto).

## 5 · La guía del proyecto

- `m1-como-funciona.html`: lo que el taller recorre pasa a «evaluar con una sola partición, elegir el modelo
  mirando la prueba, comparar el AICc de modelos con distinta diferenciación, poner mal los grados de libertad del
  Ljung–Box y presentar los residuales como errores de pronóstico» (fuera el MAPE cerca del cero, que el taller ya no
  trata como fallo).
- **Fuera del encargo literal, pero necesario:** `m2-que-serie-vale.html` citaba dos veces el E1 viejo (USAccDeaths):
  la cuenta de las 13 observaciones se dice ahora por sí misma, sin remitir al ejercicio, y «el naïve estacional le
  gana al *airline*» remite al M8 (a h = 12 ya no se distingue con claridad). `audita_proyecto.py` comprobaba esas dos
  cosas en el M12; ahora comprueba el ejemplo de `tsCV` en el «Para practicar» del 6.7 (que es el módulo que la guía
  cita) y la cuenta de la guía. Nada de fechas, rúbrica ni calendario. `ensambla_proyecto.py --revisar` igual,
  `audita_proyecto.py` «Todo limpio».

## 6 · Hallazgos de `ejercicios.md` y notas `para_r5`

| Hallazgo / nota | Qué se hizo |
|---|---|
| 0 «Para practicar»; M1, M2, M3, M6 sin práctica | diez, uno por módulo (§1) |
| Q3 sMAPE 121.80, Q4 «tres de cinco», Q8 «justo después del escalón», Q3 d contra el M10 | ya corregidos en R1/R4; ahora los ítems se rehicieron |
| La más larga acierta 4 de 5; 8 pistas dan el criterio; 7 de 8 repiten el caso del módulo; M2, M3 sin ítem | §3 |
| Retros del taller que respondían el quiz (pasos 5 y 9) o empujaban a fallarlo (paso 6) | taller nuevo, otra serie; ninguna retro responde un ítem |
| Taller: paso 6 contra el M6, paso 7 correcto, sin Ljung–Box, «seis» anunciado cuatro veces, respuestas debajo, todo o nada, «sin ningún aviso» falso, tres series | §4 |
| E1 con 25 orígenes (< 3h), pista que da la conclusión; E2 con la cifra en el enunciado y «99.86»; E3 repite el M10, sin Winkler, solo sobrecobertura | §2 |
| Preregistro y ventana deslizante sin practicar | E1 (a) y M7 |
| [A] retro del AICc entre d (dos razones) | retro del paso 3: «diferenciar cambia la serie sobre la que se calcula la verosimilitud» y el nobs |
| [A] «Training set nunca habla de pronóstico» | Q1 (b): también la del pronóstico es de residuales |
| [A] «responden preguntas distintas»; [A] «el error más común…» | desaparecen con el quiz viejo |
| [B] sMAPE «también se acerca a cero»; «6 meses»; regla de la métrica | Q4: el denominador vale cero si los dos lo valen; el ítem del sMAPE de la TRM salió; Q3 dice «criterio del curso» |
| [C] «única» métrica sin unidades; «eslogan» y «siempre» en el quiz del M6; trampa de `accuracy()` | desaparecen; la trampa está en el paso 9 y en el M5 |
| [D] `auto.arima` gana más; «diseñado» (DM); «el mismo desfase» | desaparecen; la retro de Q8 dice solo lo que hace `dm.test` (h y autocovarianzas hasta h − 1, leído en su código) |
| [E] «no llega» y 1.22σ; «cuatro métricas» frente a «cinco» | Q6 viejo salió; la nota del simulador `tres-casos` (cuatro del selector) y la prosa (cinco puntuales) son las dos ciertas: sin cambio |
| [F] 22/11 y asistentes; nota de los seis; ADF k < m; c6-m12-31, -35, -37, -17; E1 c6-m12-12 a -15 | §4; el taller ya no usa `adf.test`; las demás salen con quiz y ejercicios (filas `fuera`, §7) |
| [maestra] retro de la última opción del M8; `<h3>` del «eslogan» | la pregunta se rehízo; el título es «La versión medida, más fina que la afirmación» |
| R4 «Lo que no cierra», M8 «solo en el 45.9 %» | la prosa ya dice 28/16/17 (R4); el enunciado del quiz salió |

## 7 · Registro

- **Nuevas** (las dos `propia`): **c6-m11-63** (el aviso reescrito) y **c6-m11-64** (el análisis corre sin errores ni
  avisos). **Nota al día:** **c6-m11-62** (remitía a la nota que salió). Por firmar:
  `comprobaciones/r5_por_firmar.txt` (los tres). `r4_registro.py`: 232 entradas, 229 firmas conservadas, 1 retirada
  (c6-m11-62). Ninguna `verificado_por` puesta. `audita_citas.py` en verde (F08 solo vigila las citables; estas tres
  son `propia` y esperan firma igual).
- **Inventario:** 29 filas del taller viejo, los ejercicios viejos y el quiz viejo pasan a `fuera` con «Retirada en
  la R5»; las tres filas de la lista que siguen literales (c6-m11-05, -06, -08) conservan «sin marcar» con su motivo
  al día. `RETIRADAS` de `r4_firmas.py`: no hace falta (no se retiró ninguna entrada firmada).
- **Frases nuevas sin marca** (repiten reglas registradas o salen del bloque): las filas de la lista de verificación
  (repiten c6-m1-04/-06/-11, c6-m4-10/-17, c6-m5-10, c6-m6-05, c6-m12-63); «la referencia honesta es la mejor de
  las cuatro» (M2, repite el M2); «el MAPE pondera cada error por el inverso del valor observado» (M4, álgebra);
  «`tsCV()` pronostica desde la observación siguiente a `initial`» (M7 y Q7, comprobado en el bloque); E2 (c) (repite
  c6-m4-17); en las retros, la temperatura de Q4 (cuenta en [Q4]).

## 8 · Minutos (convenio de la R3, abierto)

| | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| declarado antes | 11 | 9 | 9 | 12 | 11 | 15 | 16 | 11 | 15 | 18 | 5 | 16 |
| medido ahora | 15.7 | 13.2 | 13.1 | 16.7 | 15.6 | 18.8 | 20.3 | 15.5 | 19.2 | 22.4 | 27.6 | 16.5 |
| declarado ahora | 16 | 13 | 13 | 17 | 16 | 19 | 20 | 16 | 19 | 22 | 28 | 16 |

Distancia máxima 0.49. Total 148 → 215. Autoevaluaciones aparte: taller 4.6 → 21.2 min, quiz 17.4 → 15.8.

## 9 · Verificación (todo corrido en esta sesión)

| Qué | Resultado | Salida |
|---|---|---|
| Verificador de bloques del cap. 6, `--html` | **824 de 824**, 290 marcas, 0 avisos, 0 discrepancias (35 bloques R, 21 Python) | `r5_bloques_cap6.out` |
| `verifica_todo.py` | **12 de 12 en verde** | `r5_verifica_todo.out` |
| `audita_posicion_correcta.py` | en verde (§3) | `r5_posicion.out` |
| longitudes | §3 | `r5_longitudes.out` |
| `audita_citas.py`, `genera_referencias.py --comprobar` | OK; 129 citas sin cambios | en `verifica_todo` |
| `ensambla_proyecto.py --revisar`, `audita_proyecto.py` | igual · Todo limpio | en `verifica_todo` |
| `cuenta_sitio.py`, `compila_tailwind.py --comprobar` | al día | en `verifica_todo` |
| literales | `r4_sin_literales.py` 0; `sin_literales_diagnostico.py` 0 (la ayuda de `aus_arrivals` repetía diez palabras de FPP3: su volcado va a `_local/`) | `r5_sin_literales.out` |
| reensamblado | dos veces, mismo md5 (`031166e7…`); `r5_edita.py --comprobar` y `r5_registro.py --comprobar` OK; caps. 1–5 sin diff | — |
| HTTP (8765, CDP 9278), 1200 y 375 px | doce módulos con pistas, soluciones y desplegables abiertos: 0 `.katex-error`, 0 «$» sueltos, sin desborde, código desplegado y coloreado, la pestaña Python abre; taller y quiz en tres pasadas (10/10 al primero, 10/10 al segundo, 0/10 con dos fallos), la correcta marcada en todos; bordes de las tres numéricas; consola limpia. Servidor y Chrome cerrados | `r5_recorrido.out`, capturas en `capturas/r5/` (ignoradas) |
| `node --check chapter.js` | limpio | — |

## 10 · Dudas para la sesión maestra

1. **El M11 mide 28 min** (el convenio cuenta 2 min por bloque y el análisis va en once). Se puede juntar en menos
   bloques si se prefiere; lo dejé un bloque por paso para que cada pregunta remita a uno.
2. **La guía, más allá de «solo lo que recorre el taller»** (§5): dos frases del M2 de la guía y dos comprobaciones de
   `audita_proyecto.py` dependían del E1 viejo. Si no se quiere tocar, la alternativa es conservar un ejercicio con
   USAccDeaths, que D11 descarta.
3. **Objetos repetidos con otra serie:** `aus_vehicle_sales` en M3 (turismos) y M9 (otros); `nsw_offences` en el E3
   (hurtos) y en el quiz del cap. 5 (otras ofensas). Precedente: `Seatbelts` en el cap. 5.
4. **E1: la partición deja a la media y al modelo a una milésima** (0.3263 y 0.3273): «se invierte el podio» es cierto
   en el primer puesto, pero la inversión es por un margen mínimo; la lectura lo dice. `nsw_offences` daba una
   inversión más amplia, pero ya estaba en el E3.
5. **Q2, Q6 y Q10 no traen cifras;** Q3, Q5 y Q9 usan datos de diseño (vectores pequeños), con los resultados
   calculados en `r5_cifras.R`. El Q7 practica lo mismo que el (b) del M7 (`initial = T0 − 1`), a propósito.
6. **Paso 4 del taller:** el *p* mal calculado no cambia la conclusión (0.3962 frente a 0.5628); la retro lo dice. Se
   buscó una serie donde cruzara 0.05 y ninguna de las candidatas lo hacía.
7. **`redactado_por`** de c6-m11-63 y -64 dice «redactor de la R4» porque `r4_registro.py` pone una constante; la
   firma la tiene que poner alguien que no sea yo de todos modos.
8. Los verificadores deberían leer la Python de cada «Para practicar» contra su R (M1 y M10 usan statsmodels; M6
   difiere en el k-fold por el reparto aleatorio).
9. `r4_capturas.js` / `.out` estaban sin seguimiento al empezar (no son de esta ronda).

## 11 · Tras los verificadores (2026-12-03)

Tras `R5_verificacion_A.md` (los «Para practicar») y `R5_verificacion_B.md` (ejercicios, quiz, taller, guía,
registro), con las decisiones de la sesión maestra. Todo en los guiones de la ronda (`r5_textos_*.py`,
`r5_autoevaluaciones.js`, `r5_quiz_cap6.js`, `r5_bloques/*`, `r5_edita.py`, `r5_registro.py`): `r5_edita.py
--comprobar` sigue reproduciendo la ronda desde `888ecb5`.

| Hallazgo | Qué se hizo |
|---|---|
| **A-A1** M2, corderos | Respuesta, (b) y (c) los tratan como lectura de un solo tramo, no como diagnóstico de la serie; (c) pide ganar a las tres que compiten y remite al M7 para decidir la referencia. Tabla del §1 corregida |
| **A-A2** M10, métrica fijada | El bloque (a) imprime RMSE y MASE de la partición y los ordena por MASE; (b) también. Lecturas: partición media 1.964 < naïve 2.503 < deriva 2.581 < ARIMA 2.587; origen móvil naïve 1.296 < deriva 1.317 < ARIMA 1.330 < media 2.073; con el RMSE, ARIMA y deriva se cambian el puesto, sin que cambie lo que se reporta |
| **A-A3** M7, `aus_outbound` | «cuenta cada mes las personas que salen de Australia, por destino y motivo del viaje», lo que dice la ayuda |
| A-A4 M1 | (a) pide el RMSE en las unidades de la serie, con `lambda = 0` |
| A-A5 M5 | Pista de (c): «compara qué pronostica el naïve estacional en cada uno de los dos años de prueba con lo que mide Q» |
| A-A6 M4 | «o el MASE, que presenta el Módulo 5» |
| A-A7 M10 | «qué desenlaces del módulo aparecen aquí» |
| A-A8 M1 | `RuntimeWarning` de numpy: aceptado (decisión de la maestra) |
| A-A9 M3, M4, M5, M7 | «Python da las mismas cifras de (a) y (b)» / «salvo la mediana» / «(b) es propio de `accuracy()`» / «(b) es propio de `tsCV()`» |
| A-A10 `tslm` | En Python (M8, M9) la función se llama `regresion` y la clave `reg_ult60`: allí no hay `tslm` |
| **B-A1 (Alta)** E1 | El bloque imprime el MASE de la partición (modelo 0.4573, media y naïve 0.4677, deriva 0.4678). Respuesta y (b) nuevas: con el MASE preregistrado coinciden; solo el RMSE pone a la media delante por una milésima; un tramo así no separa métodos, y fijar la métrica antes evita escoger la que convenga. **Guía:** `m7-informe.html` remite al Nilo del 6.10 («la deriva pasa del primer puesto con una partición al último con treinta y seis orígenes»); `audita_proyecto.py` comprueba esa frase en el M10 («deriva pasa del primer puesto al último») y en la guía, y `CITADOS` incluye «6.10» |
| **B-M2** E2 | Rehecho por origen móvil: h = 8, 24 orígenes, expansiva, MASE con la escala del primer entrenamiento. Media: MAPE 6.08 %, MASE 1.69; naïve estacional 3.22 %, 0.86; recorrido del 30.9 % del nivel |
| **B-M1** comentario de Python del M11 | «el paso 3 del taller» y «el nobs del Nilo» |
| **B-M3** Q2 frente a c6-m2-15 | Q2 rehecha sobre el caso que el M2 y el M5 dicen igual: serie mensual sin estación → naïve y escala del naïve a un paso; los distractores son el naïve estacional por ser mensual y la escala por defecto de `accuracy()` |
| **B-M4** c6-m11-62 | «Los fallos del taller están en decisiones que no dan error ni aviso: el código corre y la cifra parece razonable»; nota al día. Queda por firmar |
| **B-M5** pistas | Paso 5: «la definición de residual del Módulo 1»; 6: «cuántos números independientes hay detrás»; 7: «la segunda parte del Módulo 6»; 8: «en qué condiciones el Módulo 4 da el MAPE por bueno»; 9: «el recuadro sobre `accuracy()` del Módulo 5»; Q2: «qué decide el Módulo 2 y qué el 5»; Q6: «a qué distancia del último dato visto prueba cada validación»; Q10: «separa lo que dice el RMSE agregado de lo que dice el contraste». El comentario de `chapter.js` dice ahora que Q6 y Q10 remiten al caso de su módulo |
| **B-M6** guía y asistentes | «Hay fallos que no dan error ni aviso, los cometa una persona o un asistente, y el taller … recorre varios» |
| B1 patrón de claves | Taller 2 4 1 3 1 3 2 4 4 1 (antes 2 4 1 3 2 4 1 3 4 2); con el quiz, 1→5, 2→3, 3→4, 4→4 de 16 (31 %), racha 2. Auditor en verde |
| B2 módulo por paso | 6, 1, 7, 6, 4, 5, 9 para los pasos 2, 3/5, 6, 7, 8, 9, 10; 11 en 1 y 4. `audita_alineacion_modulos.py` en verde |
| B3 nota del M11 | «cada uno con su código y, donde la hay, su salida y la conclusión» |
| B4 `ndiffs` | Retro del paso 3 y comprobaciones: `nsdiffs()` primero y `ndiffs()` sobre la serie con la diferencia estacional (1 y 1) |
| B5 paso 1 | La retro añade que el cap. 5 prefiere el correlograma sin tendencia, y que el paso no da cifras que engañen |
| B6 guía, M8 | «la ventaja del SARIMA *airline* sobre él queda en el borde de la significación» |
| B7 auditor | La comprobación de la longitud mínima lee el texto de la guía tras «La razón:» (seis años, trece observaciones, poco más de veinte) y ya no revienta si falta; sin aritmética constante |
| B8 registro | `redactado_por` de c6-m11-62, -63, -64: la R5 (`r4_registro.py` acepta el campo por entrada). Nota de c6-m12-66 al día (firma retirada). Las filas c6-m11-05/-06/-08 del inventario, con su línea de hoy (`r4_inventario.py`) |
| B9 Q8 y el M8 | Se deja (otro estado, sin cifras compartidas) y se dice en §3 |
| B10 E3 (c) | «Explica la cobertura del *airline*» |
| B11 retros | Paso 2 ya no anuncia que los pasos siguientes usan mal la prueba; paso 5 usa el 0.1391 de la prueba (a la vista en el paso 6) en lugar del origen móvil; Q2 ya no comparte la escala con el paso 9 |
| B12 Q4 | aceptado |

**Firmas.** Lote `R5B` en `r4_firmas.py` (`v5_firmas_B.txt`): firmadas c6-m11-63 y c6-m11-64. Registro: 232
entradas, 230 firmas. **Por firmar** (`comprobaciones/r5_por_firmar.txt`): **c6-m11-62** (prosa y nota) y
**c6-m12-66** (nota).

**Minutos** (medido abierto → declarado): M1 15.8 → 16 · M2 13.6 → 14 · M3 13.1 → 13 · M4 16.8 → 17 · M5 15.7 → 16 ·
M6 18.8 → 19 · M7 20.4 → 20 · M8 15.5 → 16 · M9 19.2 → 19 · M10 22.6 → 23 · M11 27.6 → 28 · M12 17.0 → 17.
Autoevaluaciones: taller 21.6, quiz 16.0.

**Verificación tras las correcciones (corrida en esta sesión):** bloques **833 de 833** (293 marcas, 0 avisos, 0
discrepancias); `verifica_todo.py` **12 de 12**; posición en verde (orden 2413132441314213); longitudes: la más
larga acierta 0 de 10 en el taller y 0 de 6 en el quiz, la más corta 1 y 0; `audita_citas.py` OK;
`genera_referencias.py --comprobar` OK; `ensambla_proyecto.py --revisar` igual, `audita_proyecto.py` «Todo limpio»,
`prueba_audita_proyecto.py` 70 de 70; `cuenta_sitio.py` y Tailwind al día; literales 0 y 0; reensamblado con el mismo
md5 dos veces (`d8544697…`), caps. 1–5 sin diff; por HTTP (8765, CDP 9278) los doce módulos a 1200 y 375 px sin
errores, taller y quiz en tres pasadas con la correcta marcada en cada ítem y los bordes de las numéricas; consola
limpia; servidor y Chrome cerrados.
