# Capítulo 6 · ronda R4 «fuentes» · verificación independiente, lote A (M1–M6)

Fecha: 2026-12-03. Verificador independiente A (subagente, contexto limpio): no redactó nada de esta ronda. Leyó
`CLAUDE.md`, `bibliografia/README.md` y, como modelo, `diagnostico/cap5/R4_verificacion_A.md` y sus guiones `v4A_*`.
**No leyó `diagnostico/cap6/R4_cambios.md` hasta terminar las secciones 1 a 6** (la 7 es la comparación), ni nada de
`bibliografia/_local/herramientas/cap6/`, ni las salidas de los lectores en `comprobaciones/r4_software/`: todas las
cifras las repitió con guiones propios.

No tocó prosa, plantillas, `bibliografia/contraste/cap6.yml` (sin `verificado_por`: las firmas van en
`comprobaciones/v4_firmas_A.txt`) ni nada versionado. Sin commits. El volcado con los pasajes de los libros se
escribió en el directorio temporal de la sesión, fuera del repo; ningún archivo de esta verificación lleva literales.

## 1. Resultado

| | entradas |
|---|---|
| Lote (c6-m1-* a c6-m6-*) | 117: 33 `respaldada`, 38 `con-matiz`, 46 `propia`, 0 `pendiente` |
| **Firmadas** | **114**: 33 `respaldada`, 38 `con-matiz`, 43 `propia` |
| **Sin firmar** | **3**, las tres `propia`: c6-m6-60 y c6-m4-12 (peso medio, §3), c6-m6-08 (bajo, §3) |

Ningún **error** en el sentido del §2: ninguna frase con cita visible enseña algo que su fuente no dice. Las tres sin
firmar son frases propias que, comprobadas en R o contra el propio capítulo, dicen algo inexacto.

Método por entrada (`comprobaciones/vR4A_vuelca.py`, adaptado del `v4A_vuelca.py` del cap. 5; su salida lleva texto
de libros y no se guardó en el repo): el texto de la afirmación **tal como está hoy** en el HTML con su huella (**los
117 `hash_texto` coinciden**; las 117 marcas de M1–M6 tienen entrada y ninguna entrada falta en el HTML), sus citas
visibles, el literal de `_local/citas/cap6.yml` y ±250–300 caracteres de la fuente alrededor, en la página del PDF
indicada o en la sección acotada como la acota el auditor. **Los 102 literales de las 71 citables están en su
sitio**, ninguno en la página siguiente. Leí cada pasaje y comparé con la frase **en su párrafo**
(`comprobaciones/vR4A_texto.py`). Números impresos comprobados en cabecera o pie: Cryer y Chan pp. 41, 191, 202,
203, 204, 210 y 211; Hamilton p. 72; Shumway y Stoffer (3.ª) p. 52; Hyndman y Khandakar p. 8. Las secciones de FPP3
(§5.2–§5.10, §7.5, §9.5, §9.6, §9.10, §12.4) y de las ayudas (`accuracy.forecast`, `naive`, `meanf`,
`forecast.Arima`, `shapiro.test`, `Nile`) contienen su literal.

Las 46 `propia` y las cifras de R de las citables las repetí con guiones propios: `comprobaciones/vR4A_software.R` →
`.out` y `vR4A_tendencia.R` → `.out` (R 4.6.0, forecast 9.0.2). Todo coincide con lo impreso (§4); lo que no
coincide es la **lectura** de dos cifras (c6-m6-60) y una dirección (c6-m4-12).

## 2. Errores (la frase, con su cita visible, enseña algo que la fuente no dice)

Ninguno en M1–M6.

| id | qué dice | qué dice la fuente | qué falla | propuesta | Lo que hizo la sesión maestra |
|---|---|---|---|---|---|
| — | — | — | — | — | |

## 3. Juicios (el veredicto, el localizador, la nota o la prosa deberían cambiar)

| id | qué dice la frase | qué dicen la fuente o R | qué falla | propuesta | Lo que hizo la sesión maestra |
|---|---|---|---|---|---|
| J1 · **c6-m6-60** (`propia`, **Medio**, sin firmar) | «…es que el bloque final, 1959–1960, pide extrapolar. […] y un modelo que solo sabe interpolar —vecinos en el espacio de los rezagos, una tendencia con indicadoras, un polinomio— no sabe llegar hasta ahí» | R (`vR4A_tendencia.out`, mismo armado que la plantilla): la **tendencia con indicadoras sobrepronostica los 24 meses** del bloque final (error medio −0.0841 en log) y 8 de sus 24 pronósticos superan el máximo de todo el desarrollo. Los vecinos no pasan del máximo visto (6.2246 = máx. del desarrollo; error medio +0.17) y el polinomio se desploma (pronósticos de −25.8 a 5.7 en log; error medio +8.97). Las cifras de la frase (24 de 24 sobre el máximo de su mes, 6 sobre el máximo global) son exactas | Para uno de los tres modelos nombrados la explicación es falsa: una recta con indicadoras **sí extrapola** (es lo que hace una tendencia lineal) y **se pasa**, no «no llega». Enseña que una tendencia lineal «solo sabe interpolar». El mismo rótulo está en el comentario de `genera_cap6.R` (l. 532–535), sin consecuencias en la página | «…pide extrapolar. Sus $24$ meses quedan por encima de lo que ese mismo mes había alcanzado en todo el desarrollo ($6$ de ellos, por encima de cualquier valor del desarrollo). Los vecinos solo devuelven valores ya vistos y el polinomio se desploma fuera del tramo en que se ajustó: ninguno llega hasta ahí. La tendencia con indicadoras sí extrapola, pero prolonga una recta y se pasa en los $24$ meses. Las dos validaciones prueban cada punto a un paso de lo ya visto, y por eso ninguna de las dos lo avisa.» Ajustar `afirmacion` y nota (con las cifras de `vR4A_tendencia.out` o del lector C) | |
| J2 · **c6-m4-12** (`propia`, **Medio**, sin firmar) | «Su nombre promete simetría y no la tiene: **sigue** penalizando más la subpredicción que la sobrepredicción del mismo tamaño» | R (`vR4A_software.out`, M4): con el valor observado fijo en 100, el sMAPE da 66.67 al quedarse 50 por debajo y 40 al pasarse 50; el **MAPE da 50 en los dos** (con y fijo es simétrico, como dice el propio módulo en c6-m4-07). Con el pronóstico fijo, el MAPE y el sMAPE castigan más la **sobre**predicción. FPP3 §5.8 (penaliza más los errores negativos, e = y − ŷ) y el propio capítulo en el M4 («Fallo 1: minimizar MAPE empuja el pronóstico hacia abajo») y en el M10 (c6-m10-84: «penaliza más … los sobrepronósticos») dicen lo contrario de ese «sigue» | «Sigue» atribuye al MAPE un castigo mayor a la subpredicción, que es lo contrario de lo que el módulo acaba de mostrar. La asimetría del sMAPE con y fijo es real, pero es nueva, no heredada | «Su nombre promete simetría y no la tiene: con el valor observado fijo —donde el MAPE sí era simétrico— penaliza más la subpredicción que la sobrepredicción del mismo tamaño, su cota superior…». La `afirmacion` del registro ya dice «con el valor observado fijo»: basta con la prosa | |
| J3 · **c6-m6-08** (`propia`, Bajo, sin firmar) | «Con una regresión sobre rezagos el problema es mucho menor: **el $k$-fold se queda corto** y el origen móvil promete de más solo un $13.6\,\%$» | R: k-fold 0.0476 frente a 0.0391 en el bloque final (optimismo −21.8 %); origen móvil 0.0337 (+13.6 %). Todo exacto | «Se queda corto», dicho de una estimación del error, se lee como «subestima», que es lo contrario de lo que pasa (promete **más** error del que hubo). El registro lo aclara entre paréntesis; la prosa no, y el simulador lo dice bien más arriba («se equivoca hacia el lado seguro») | «…el problema es mucho menor: el $k$-fold se equivoca hacia el lado seguro —promete más error del que hubo— y el origen móvil promete de más solo un $13.6\,\%$…» | |
| c6-m1-24 (`respaldada`, firmada; Bajo, forma) | Cita visible de FPP3 §9.6 dentro del título en negrita del recuadro del AICc | §9.6 la respalda | La frase siguiente (c6-m1-25) dice lo mismo con su cita (§7.5): la del título es redundante y pesa en negrita | Opcional: quitar la cita (y la marca) del título y dejar la de c6-m1-25. Firmo como está | |
| c6-m2-01 (`respaldada`, firmada; Bajo, forma) | Cita visible en el cuadro «Objetivo» del M2 | FPP3 §5.2 lo dice | Ningún objetivo de los caps. 1–5 lleva cita, y la regla no aparece en el cuerpo del módulo | Opcional: llevar la regla al primer párrafo («…proporcionan la escala en la que leer cualquier otro número, y un modelo que no les gana no vale la pena (Hyndman y Athanasopoulos, 2021, §5.2)») y dejar el objetivo sin cita. Firmo como está | |
| c6-m3-09 (`respaldada`, firmada; Bajo) | «Si el modelo fuera el correcto, la mediana minimizaría el MAE esperado y la media el RMSE esperado (Cryer y Chan, 2008, p. 211)» | p. 211 respalda la mitad del MAE; la del RMSE está en la p. 191 (y FPP3 §5.8), registradas solo como fuentes adicionales | La cita visible cubre media frase | «(Cryer y Chan, 2008, pp. 191, 211)» o añadir la p. 191 como segunda cita visible. Firmo | |
| c6-m1-26 (`con-matiz`, firmada) | «…mismo $d$, mismo $D$, misma transformación (Hyndman y Athanasopoulos, 2021, §9.6)» | §9.6 lo dice solo del orden de diferenciación $d$ | La nota lo declara («la extensión del capítulo»): es exactamente lo que cubre `con-matiz` | Nada | |
| c6-m6-07 y el título «La versión medida, que es más fina que el eslogan» (Bajo, sin marca el título) | «El patrón no es el del eslogan» | — | «Eslogan» supone una afirmación muy repetida: es la misma frecuencia sin fuente que la ronda retiró en c6-m6-06 («Una afirmación frecuente» → «Se plantea») | «El patrón no es el que se plantea»; en el título, «más fina que la versión corta». Firmo c6-m6-07 (las cifras son exactas) | |
| M1, frase sin marca (l. 2828) | «…una confusión de vocabulario que arruina más evaluaciones que cualquier error de cálculo» | — | Comparación de frecuencia sin fuente, del mismo tipo que «el error más común de los informes», que la ronda retiró en c6-m1-06 | «…una confusión de vocabulario que arruina muchas evaluaciones» o quitar la comparación | |

## 4. Propias repetidas (y cifras de R dentro de entradas citables)

Salidas: `comprobaciones/vR4A_software.out` y `vR4A_tendencia.out`. Todas coinciden con lo impreso.

| entradas | lo que repetí | resultado |
|---|---|---|
| c6-m1-05, -60 | filas y avisos de `accuracy()` | `accuracy(fit)`: solo «Training set», 0 avisos ni mensajes capturados; `accuracy(fc, te)`: «Training set» y «Test set»; 8.8353/43.1837, razón 4.8876 |
| c6-m1-22, c6-m3-60 | 61 orígenes (`tsCV`, `initial = 71`), airline con `lambda = 0` | 61 orígenes completos, 732 errores; RMSE 18.9154 frente a 10.1550 de los residuales, razón 1.8627; MAE 14.2936; con `biasadj` 19.0495 y 14.3290; partición 1959–60 con `biasadj` 40.5912 y 37.1037 |
| c6-m3-08 | factor de `biasadj` | `biasadj = TRUE` = exp(μ)(1 + σ_h²/2) hasta 1.1e-13; sin él, exp(μ) exacto |
| c6-m1-18, -20, -21, -25 | identidades | E[SSR/n] 0.9149 (simulado) frente a 0.9167 con n = 60, k = 5; (1+k/n)/(1−k/n) = 1.0282 (raíz 1.0140) y 2; log del cociente 0.0278 = 2k/n; factor exacto con tendencia lineal a un paso 1.0281 (1 + 4/n = 1.0278), como Cryer y Chan pp. 203–204 |
| c6-m1-15 | Ljung–Box del airline (24, fitdf 2) | Q = 26.4458, p = 0.2330; «cuarto» del cap. 5 comprobado en su HTML (l. 6963–6966) y en c5-m11-04 |
| tabla del M2, c6-m2-12, -13, -60 | cuatro referencias; equivalencias con ARIMA | RMSE 219.44/137.33/76.99/115.70, MAE 206.34/115.25/71.25/91.62, MAPE 44.23/23.58/15.52/18.41; diferencias de pronósticos puntuales 8.5e-14, 0, 0, 5.7e-14; airline 43.18 |
| c6-m2-07, -09, -61 | semianchos del 95 % | naïve: 1, 2, 3.4641, 4.8990 (√h); naïve frente a Arima(0,1,0): bandas iguales hasta 1.8e-5; naïve estacional h = 13/h = 1: 1.4142; meanf 188.78 frente a 186.08 (1.0145 = 1.0042 × 1.0103; la σ es la misma en los dos); deriva h = 24: 302.91 frente a 276.32 (1.0962 = √(1 + h/(T − 1))) |
| c6-m3-10 y tabla | 61 orígenes, naïve estacional frente a deriva | 10 conflictos (16.39 %): 1955-01, -10, -12, 1956-01, -03, -04, -05 y 1959-03, -04, -05; en los diez gana la deriva por MAE y el naïve estacional por RMSE; las cuatro filas de la tabla, iguales |
| c6-m4-08, -60, -09 | escenario 100/200 | MAPE mínimo en 100 (25 %), 37.5 % en 150, 50 % en 200; RMSE mínimo en 150; MAE = 50 en todo [100, 200] |
| c6-m4-03, -05, -11, -14, -12, -13 y tabla de la TRM | log-retornos de la TRM (CSV del repo), media, 24 meses | MAPE 1093.288, mediana 116.729, máx. 16091.65 (mes −0.0029), MPE 448.8, MAE 2.1698, RMSE 2.6375, MASE (m = 1) 0.6062; sMAPE 168.2965 frente a −96.7579 en la forma de FPP3; mín. \|y\|+\|ŷ\| 0.4672 frente a mín. \|y\| 0.0029; 137 retornos, 71 negativos, 66 positivos, 67 cambios de signo, 6 con \|r\| < 0.1; sMAPE 66.67/40 con y fijo (J2) |
| c6-m4-18 | mínimo | min(AirPassengers) = 104; el orden de la tabla del M2 es el mismo por RMSE, MAE y MAPE |
| c6-m5-02, -07, -08, -10, -64, -65, -67 | Q y MASE | Q (m = 12) 23.0167/28.5741/30.45 con 72/120/132; MASE 2.4935 (1.6565 y 3.3305 por años); `accuracy` con ts 2.4935, con `as.numeric` 3.2153 (Q m = 1 22.1597), 28.9 %; `d = 1, D = 0` 3.2153; MASE por horizonte en 61 orígenes 1.645–1.711; ×1000: RMSE y MAE ×1000, MAPE y MASE ×1; Q = 0 en una periódica y en una constante |
| c6-m6-07, -08, -09, -60, -61 | los cinco montajes con el armado de la plantilla | k-fold/origen móvil/bloque: rezagos 0.0476/0.0337/0.0391 (−21.8/+13.6 %); 1 vecino 0.1092/0.1040/0.1821 (+40.0/+42.9); 3 vecinos 0.0805/0.0993/0.1917 (+58.0/+48.2); tendencia 0.0587/0.0576/0.0931 (+37.0/+38.2); polinomio 0.1351/0.2511/12.8984 (+99.0/+98.1); 24/24 sobre el máximo de su mes y 6 sobre el global. **Errores medios del bloque final: tendencia −0.0841 (se pasa, J1)** |
| c6-m6-11, -12, -62 | rejilla de 36 (d = D = 1) | ganador de validación (0,1,0)(0,1,0): 16.20 → 75.21 (364 %); ganador por AICc (0,1,1)(0,1,1): 28.77 → 43.18; promedio 47.60 |
| deducciones (c6-m1-23, -64, c6-m3-03, -05, -12, -13, c6-m4-06, c6-m5-12, -14, -62, -63, -70, c6-m6-01, -04, -06, -14) | — | se siguen de la definición o de las entradas que las preceden, y ninguna se atribuye a una obra. c6-m6-04 y c6-m6-14: busqué «leakage» y un tercer conjunto de validación en toda la caché; solo aparecen las fugas espectrales de Cryer y Chan, como dice la nota |

## 5. Cambios de prosa revisados (M1–M6 y el ciclo)

`comprobaciones/vR4A_difprosa.py` → `vR4A_difprosa.out`: prosa de las plantillas en `HEAD` (`f433a99`) frente a la
de hoy, sin marcas ni citas, por líneas y por palabras. Leí cada cambio. **Ninguno introduce un error ni una cifra
a mano** (ninguna cifra nueva en la prosa de M1–M6). Todos acotan algo que decía más que la fuente o que R:

- M1: «nunca puede usarse» → «no es una guía fiable»; fuera «el error más común»; «su varianza es enorme» → la
  frase de Hyndman y Khandakar; la fórmula σ²(1 + k/n) pasa a «aproximadamente, si…» (correcto: con tendencia
  lineal el factor exacto es 1 + 4/n, no 1 + 2/n); el recuadro del AICc ya no dice «hace exactamente esta
  corrección» ni «anidados o no» (correcto). Queda sin tocar «arruina más evaluaciones que cualquier error de
  cálculo» (§3).
- M2: «no tienen parámetros» → «apenas estiman nada» (correcto, FPP3 §5.3); el comentario de Python, igual.
- M3: «toda serie a la que se le aplica un logaritmo tiene predictiva asimétrica» → «modelada en logaritmos, con
  errores normales» (correcto, Cryer y Chan p. 211); la regla del costo queda rotulada «Como criterio de este curso».
- M4: fuera «la que más decisiones equivocadas ha producido» y «cualquier serie… cruza el cero constantemente»;
  «infinito o no está definido» (FPP3); el sMAPE «del mismo tamaño» (el «sigue» anterior queda: §3, J2).
- M5: «acercarse a cero» → «anularse» (correcto: Q = 0 en una serie periódica); «Por defecto» → «Suele preferirse».
- M6: fuera «la forma más habitual», «mucho más común», «la solución estándar»; «Una afirmación frecuente» → «Se
  plantea»; «cualquier valor anterior» → «del desarrollo» (comprobado: 6 de 24); «ningún parámetro» →
  «ningún coeficiente» (correcto: estima σ²).
- **Ciclo (`ETAPAS_CICLO`)**: «estiman como mucho un parámetro (la media o la deriva)» en la etapa de referencias,
  coherente con c6-m2-02; «puede haber sesgo» en la vuelta de la cobertura y en la frase de cierre (M9, fuera de mi
  lote, pero la cautela es correcta). Sección 0 y 7b del ensamblador: solo armazón (CSS heredado, pie por el
  generador, comprobación de que no llegan marcas de otro capítulo); no tocan prosa.
- **Citas en títulos u objetivos**: c6-m2-01 (Objetivo del M2) y c6-m1-24 (título en negrita del recuadro del
  AICc). Sostenidas por su fuente; la primera es la única aparición de la regla y la segunda es redundante con la
  frase siguiente: propuesta opcional en §3. El Objetivo del M6 lleva una marca `propia` sin cita (c6-m6-01): bien.

## 6. Comprobaciones globales

- `python3 precalculo/audita_citas.py` (`vR4A_audita.out`, `vR4A_audita_avisos.out`): **116 hallazgos, todos F08**
  (71 de M1–M6: las 33 + 38 citables); 1624 citas literales comprobadas, 0 sin caché, 0 sin literal local. Los A01
  del cap. 6 son el pie generado y las listas de fuentes: ninguna atribución sin marca en la prosa de M1–M6.
- `python3 precalculo/genera_referencias.py --comprobar` (`vR4A_referencias.out`): los 6 capítulos sin cambios (129
  citas en el 6).
- **Citas visibles, estático** (`vR4A_enlaces.py` → `.out`): 79 en M1–M6, todas con texto y el loc de su
  `data-loc`, enlazadas a la lista «Fuentes citadas en este módulo» de su módulo; cada lista tiene exactamente las
  obras citadas en él; 0 espacios antes de puntuación.
- **Frases sin marca con cuantificadores** (`vR4A_sin_marca.py` → `.out`): salen «arruina más evaluaciones…» (M1) y
  «eslogan» (M6), en §3; el resto son instrucciones o retórica sin contenido atribuible.
- `python3 precalculo/verifica_todo.py` (`vR4A_verifica_todo.out`): 11 de 12; falla solo «ninguna cita de
  memoria», por los 116 F08. Los capítulos 4, 5 y 6 se reensamblan idénticos; `git status` de lo versionado, igual
  antes y después de esta verificación.
- `diagnostico/cap6/comprobaciones/sin_literales_diagnostico.py`: 441 archivos, 0 con coincidencias (incluye los
  míos).

## Lo que no pude comprobar

- **Recorrido visual por HTTP** (KaTeX, 375 px): no lo hice; lo de las citas es estático.
- **Los bloques de Python** de M1–M6 (statsmodels, scikit-learn): no los repetí; las cifras de R, todas.
- La serie de la TRM la leí del CSV publicado en `Htmls_Series/datos/`, no de `datos_series.json`; las cifras
  coinciden con las del capítulo.
- Shumway y Stoffer p. 52 es de la 3.ª edición (la que hay en disco); el registro la usa solo como fuente adicional
  de c6-m1-25, sin cita visible.

## 7. Comparación con `R4_cambios.md` (leído después de lo anterior)

- El registro de cambios dice que el redactor no leyó cada pasaje y que el resto es la lectura de los lectores
  comprobada mecánicamente. En M1–M6 la lectura una a una da 0 errores con cita visible, 3 entradas sin firmar y
  observaciones de forma; las cifras, repetidas por mí, coinciden todas.
- **c6-m6-60**: el registro cuenta como error de fondo corregido «por encima de cualquier valor anterior» y lo
  confirmo (6 de 24 sobre el máximo del desarrollo). No trata la otra mitad de la frase: el rótulo «solo sabe
  interpolar» aplicado a la tendencia con indicadoras, que se pasa en los 24 meses (J1). La «Decisión D10» declara
  propia la tesis del M6; la tesis general («pide extrapolar») se sostiene, la explicación modelo por modelo no.
- **c6-m4-12**: el cambio 25 añade «del mismo tamaño» y lo justifica con y fijo; no ve que el «sigue» contradice el
  Fallo 1 del mismo módulo y c6-m10-84 («penaliza más los sobrepronósticos»), que el propio registro firma en el M10
  (J2).
- **c6-m6-08**: el registro lleva «(promete más error del que hubo)» en la `afirmacion`; la prosa no (J3).
- **Citas en el Objetivo del M2 y en el título del AICc**: el registro las deja como duda abierta (§2 de «Lo que no
  cierra», duda 3). Mi juicio: se sostienen; moverlas es opcional (§3).
- **Errores de fondo** que el registro dice haber corregido en mis módulos (σ²(1 + k/n) como aproximación, el
  recuadro del AICc, «no tienen parámetros», Q «se anula», «ningún coeficiente», «cualquier valor anterior»): los
  cinco confirmados con R (§4, §5).
- **Comprobaciones**: coinciden con las mías (116 F08 y ningún otro código; `genera_referencias --comprobar` sin
  cambios). No pude abrir `bibliografia/_local/herramientas/cap6/` (el permiso para leerlo fue denegado en esta
  sesión), así que la comparación con las propuestas de los lectores queda por hacer.

## 8. Guiones y salidas

En `diagnostico/cap6/comprobaciones/`: `vR4A_vuelca.py` (su salida, con texto de libros, no se guardó en el repo) ·
`vR4A_texto.py` · `vR4A_difprosa.py` / `.out` · `vR4A_software.R` / `.out` · `vR4A_tendencia.R` / `.out` ·
`vR4A_enlaces.py` / `.out` · `vR4A_sin_marca.py` / `.out` · `vR4A_audita.out`, `vR4A_audita_avisos.out` ·
`vR4A_referencias.out` · `vR4A_verifica_todo.out` · `v4_firmas_A.txt` (114 ids: el lote menos c6-m4-12, c6-m6-08 y
c6-m6-60).

## Segunda lectura (2026-12-03)

Releí las 5 entradas de mi lote en `comprobaciones/r4_por_firmar.txt` como la primera vez: prosa marcada en el HTML de
hoy, en su párrafo (`vR4A_texto.py`), registro, literal en la caché (`vR4A_vuelca.py`; salida fuera del repo) y
cifras con mi código. **Las 5 huellas coinciden con `hash_texto`**; los 5 literales de c6-m3-09 están en sus páginas
(pp. 191 y 211 de Cryer y Chan, y FPP3 §5.8). `vR4A_tendencia.R` reejecutado da lo mismo que antes
(`vR4A2_tendencia.out`, idéntico). `audita_citas.py` (`vR4A2_audita.out`): 5 hallazgos, todos F08 de las citables por
firmar. Citas estáticas de M1–M6 (`vR4A2_enlaces.out`): 79, ninguna con problemas; la lista del M3 sigue igual a sus
obras citadas.

| id | qué cambió | veredicto |
|---|---|---|
| c6-m3-09 | cada mitad lleva su cita: «…minimizaría el MAE esperado (Cryer y Chan, 2008, p. 211) y la media el RMSE esperado (Cryer y Chan, 2008, p. 191)» | Cada cita respalda su mitad (p. 211: la mediana minimiza el error absoluto medio; p. 191: el de menor error cuadrático medio es la esperanza condicional, con el modelo conocido). **Firmo** |
| c6-m4-12 | «con el valor observado fijo —donde el MAPE sí era simétrico— penaliza más la subpredicción que la sobrepredicción del mismo tamaño» | J2 resuelto: con y = 100, MAPE 50 y 50, sMAPE 66.67 y 40 (`vR4A_software.out`). Ya no contradice el Fallo 1 ni c6-m10-84. **Firmo** |
| c6-m6-07 | «El patrón no es el que se plantea» | Cifras sin cambio (38–98 %, dos de cuatro por encima del k-fold). **Firmo.** El título `<h3>` «…más fina que el eslogan» queda, sin marca: la maestra lo deja fuera de alcance; observación menor |
| c6-m6-60 | la redacción propuesta en J1: los vecinos no pasan de lo visto, el polinomio se desploma, la tendencia con indicadoras extrapola una recta y se pasa en los 24 meses | J1 resuelto. Las cifras de la nota (−0.0841; 8 de 24 sobre el máximo; 0.1251 frente a 0.1118; 6.2246; −25.81 a 5.74) coinciden con `vR4A_tendencia.out`. **Firmo** |
| c6-m6-08 | «el k-fold se equivoca hacia el lado seguro —promete más error del que hubo—» | J3 resuelto (0.0476 frente a 0.0391). **Firmo** |
| c6-m1-25 (fusión de c6-m1-24) | el título del recuadro queda sin marca ni cita («El AICc penaliza el número de parámetros, pero tampoco basta.») | La huella de c6-m1-25 es la de mi primera lectura (`2f261a5238dbae74`), igual que su prosa, su nota y sus fuentes: mi firma anterior vale. El título repite lo que c6-m1-25 respalda con §7.5. c6-m1-24 ya no existe en el registro ni en el HTML: su línea en `v4_firmas_A.txt` (primera tanda) queda huérfana |

Añadidas al final de `comprobaciones/v4_firmas_A.txt` las 5: c6-m3-09, c6-m4-12, c6-m6-07, c6-m6-60 y c6-m6-08. Con
ellas firmo las 116 entradas que quedan en el lote.
