# Capítulo 6 · ronda R3 («estructura») · cambios

Ronda R3 del `PLAN_Mejora_Cap6.md` (tareas T3.1 y T3.2; decisiones D5, D7, D8 y D9; §7, preguntas 4 y 6). Fecha:
2026-12-02. Un solo redactor; sin commit ni push. Base: `72f968e` (la R1 y la R2 publicadas y registradas).
Especificación: `diagnostico/cap6/lector_estudiante.md`, leída contra el capítulo tal como lo dejaron la R1 y la R2 (los
pasajes se localizaron por su texto), más lo que `R1_cambios.md` y `R2_cambios.md` dejaron para esta ronda.

**Archivos tocados**

| archivo | qué |
|---|---|
| `ensamblado/cap6/templates_1_3.html` | M1 (las cuatro métricas y «origen» anunciados, la pareja 4.89 / 1.86 explicada, «corte» → «origen», «Las dos primeras preguntas», «Llamemos», cierre), M2 ($T = 120$, cierre), M3 (entrada, índice de los errores, los diez orígenes en dos racimos, la tabla «cuatro de los diez», voz, lognormal también en R, cierre) |
| `ensamblado/cap6/templates_4_6.html` | M4 (voz, sMAPE y su asimetría también en R, cierre), **M5 (D5: objetivo, la regla «MASE < 1» con su condición en la definición, una sola nota de la escala del capítulo, la trampa de `accuracy()` sin la frase meta y con `d = 1, D = 0`, sección nueva «Qué dice, y qué no, un MASE menor que 1» con el MASE de la referencia partido por años, bloque R con dos líneas nuevas, cierre)**, M6 (los tres tramos de la selección, el 43.18 del M1, cierre) |
| `ensamblado/cap6/templates_7_9.html` | M7 (entrada que enlaza con el M1, sin el sílabo, MASE de la tabla con su escala, el ciclo presentado como protocolo y mapa, las dos cifras de `tsCV` impresas por el bloque, cierre), M8 (los ocho métodos con su procedencia, la cobertura definida donde se usa, leyenda de ✓/✗, cierre), M9 (FPP3 presentada, «sesgo relativo» definido antes de la tabla, primer hallazgo partido, segundo hallazgo frente a la advertencia del Capítulo 4, curtosis y asimetría en el bloque R, cierre) |
| `ensamblado/cap6/templates_10_12.html` | M10 (las tres series presentadas al abrir; el simulador pasa tras los tres casos; caso 1 con la escala del M5; caso 2 con cómo se evaluó; **TRM con MASE a un paso**; nota de los MASE reducida a lo de la TRM con remisión al M5; Nilo con su $T_0$ y su escala; leyendas ✓; **Resumen del capítulo** y cierre hacia el M11). M11: solo la frase de la semana 15 y la cita del enunciado. M12: el proyecto sin fecha, el calendario remitido a la guía y a la portada, «Ocho preguntas sobre el capítulo» |
| `ensamblado/cap6/chapter.js` | «Naïve» con la grafía del generador; «origen» en el simulador del M1; $T$ en la lectura del M2; la escala del MASE en la lectura de `tres-casos` y en la recta del 1; pie de la tabla del backtest y descripción de la del Nilo. **Nada del quiz** (ninguna cifra suya cambia) |
| `ensamblado/ensambla_cap6.py` | ciclo del M7 (etapa 1 sin repetir la regla del M3/M12; vuelta de la etapa 5); `courseData` con los minutos medidos y su convenio |
| `precalculo/genera_cap6.R` | **TRM: MASE con el naïve a un paso** (`resume_om(..., 1)` y el MASE del naïve por $h$ con `q_trm_1`; `escala_mase.m_usado = 1`); `casos.nilo.escala_mase` (m = 1, $Q = 148.39$) guardada; `fuga.seleccion.periodos`; «Naive» → «Naïve» en los nombres que ve el estudiante |
| `precalculo/salidas/cap6_evaluacion.json`, `cap6_datos.js` | regenerados (2 min 40 s): 9 hojas nuevas, ninguna retirada; las 62 distintas son nombres «Naïve», los segundos (y su orden), y la TRM (`tabla[].mase`, `tabla[].rmsse`, `escala_mase.mase_naive_h`) — nada más (`comprobaciones/r3_compara_json.out`) |
| `Htmls_Series/capitulo-6-pronostico-evaluacion.html` | reensamblado; reproducible (md5 `cfd46fa7…` dos veces) |
| `diagnostico/cap6/comprobaciones/r3_*` | guiones y salidas (abajo) |
| `diagnostico/cap6/capturas/r3/` | capturas a 1200 y 375 px (git las ignora) |

No se tocó: caps. 1–5 (`git diff --stat -- Htmls_Series/`: solo el HTML del cap. 6), el armazón, la plantilla, la guía
del proyecto y `ensambla_proyecto.py`, la portada, `simulacro.js`, bancos, preparciales; del quiz, nada; del taller
del M11, solo la frase con fecha; de los ejercicios, nada. Ningún título de módulo ni id cambia; ninguna clase nueva de
Tailwind; ningún `<cite>`, `data-afirma`, autor, año, sección ni DOI nuevos (las remisiones nuevas son internas: módulos
y capítulos del curso, leídas en su destino).

**Cómo se editó.** `r3_edita.py` (copia del del cap. 5) con siete listas en cadenas crudas: `r3_ediciones_m1_3.py`,
`_m4_6`, `_m7_9`, `_m10_12`, `_js`, `_ciclo_minutos` y `_genera`. **99 sustituciones y 1 traslado** sobre HEAD;
`--comprobar` da «idéntico a HEAD + ediciones» en los siete archivos. Después: `Rscript precalculo/genera_cap6.R`
(`r3_genera_cap6.out`) y `python3 ensamblado/ensambla_cap6.py`.

---

## Decisión que conviene mirar primero: la escala del MASE de la TRM (D5)

La R1 dejó la TRM del M10 con la escala del naïve **estacional** ($Q = 258.45$) y los retornos del M4 con la del naïve
**a un paso** (0.6062, $m = 1$): dos reglas en el mismo capítulo. El encargo fija una: naïve estacional para las series
con estación; para las que no la tienen, el naïve a un paso, dicho explícitamente. La TRM no tiene estación (lo dice
el propio M10, por el cap. 5), así que pasa a $m = 1$: $Q = 82.97$, y los MASE de su tabla se multiplican por 3.115
(naïve 1.173 → **3.654**, ETS 3.702, `auto.arima` 4.101, deriva 4.270, naïve estacional 5.417, media 8.663). El orden
no cambia. El MASE del naïve por horizonte va de 1.33 ($h = 1$) a 5.00 ($h = 12$): ya a un mes vista pasa de 1, porque
en los años evaluados la TRM se movió de un mes a otro más que en el entrenamiento, que es exactamente la segunda
condición del M5. El M5 avisa de que `accuracy()` aplicaría a una serie mensual la escala estacional y de cómo pedir la
otra (`d = 1, D = 0`, comprobado en `forecast` 9.0.2 leyendo `accuracy.forecast` y ejecutándolo, y con una línea nueva
en el bloque del M5). Ninguna pregunta del quiz cita un MASE de la TRM en niveles.

---

## T3.1 · Lo que dice `lector_estudiante.md`, hallazgo por hallazgo

Estados: **hecho** · **en parte** · **ya resuelto** (por la R1 o la R2) · **no tocado** (con motivo).

### Por módulo (§2)

| Mód. | Hallazgo | Estado | Qué se hizo |
|---|---|---|---|
| M1 | Dos razones (1.86 y 4.888) sin decir que miden cosas distintas | hecho | Párrafo antes del bloque: un solo origen, hasta 24 meses, 8.84 / 43.18 = 4.89; tramos y horizontes distintos |
| M1 | RMSE, MAE, MAPE y MASE antes de definirse | hecho | Párrafo que las anuncia con su módulo (3, 4 y 5) y dice qué resumen |
| M1 | «Las tres primeras preguntas no implican la tercera» | hecho | «Las dos primeras preguntas no responden la tercera» |
| M1 | «corte» frente a «origen» | hecho | «Origen» se define en el M1 y el simulador (intro, nota, línea vertical, deslizador, lectura, `aria-label`) dice «origen». La retro de la Q1 del quiz conserva «cortes» (quiz fuera de alcance) |
| M1 | $k = 20$, $n = 60$ vale 1.5 | ya resuelto (R1) | |
| M1 | Sin enlace al M2 | hecho | Cierre hacia el M2 |
| M2 | Tres métricas sin definir en la tabla; MASE en el bloque | hecho | Quedan anunciadas en el M1 |
| M2 | La TRM «el Módulo 10 lo desarrolla» sin código | no tocado | La cifra está en `DATOS_CAP6` (regla del encargo: bloque o datos) |
| M2 | Sin enlace al M3 | hecho | |
| M3 | `biasadj` sin bloque y descrito distinto | ya resuelto (R1) | |
| M3 | La lognormal solo en Python | hecho | La pestaña de R hace la misma demostración (1.655 / 1.655 / 1.005 / 1.003) |
| M3 | «origen» antes de su definición; la tabla lista 4 de 10 sin decirlo; «16 % de las comparaciones» | hecho | «Origen» ya está definido en el M1; «Los cuatro primeros de los diez»; «el 16 % de los orígenes… no son diez casos independientes: siete entre 1955-01 y 1956-05 y tres entre 1959-03 y 1959-05, y dos orígenes vecinos comparten once de sus doce meses de prueba» (fechas del JSON) |
| M3 | «hermano pequeño de la fuga» (analogía) | en parte | «la versión pequeña de lo que el Módulo 6 llama fuga de información: dejar que el resultado de la prueba decida el procedimiento» |
| M3 | Sin entrada y sin enlace al M4 | hecho | Párrafo de entrada y cierre |
| M4 | La asimetría del sMAPE no se muestra | ya resuelto (R1, Python); hecho en R | El bloque R calcula el sMAPE (168.2965) y la asimetría en una observación (66.6667 / 40) |
| M4 | TRM desde `salidas/datos_series.json` | ya resuelto (R1) | |
| M4 | MASE 0.6062 solo del JSON | no tocado | Está en los datos; su escala ya la decía la tabla (R1) y ahora la regla del M5 |
| M4 | MPE se define y no se usa | no tocado | Contenido (forma parte de la definición); no es de estructura |
| M4 | Sin enlace al M5 | hecho | |
| M5 | **«MASE < 1» con un primer ejemplo que da 2.4935; aclaración cinco módulos después** | hecho | La definición dice qué es $Q$ (error del naïve estacional a un paso dentro del entrenamiento) y las dos condiciones de la regla ($h = 1$ y periodo de prueba no más difícil). Sección nueva con el MASE de la referencia partido por años: 1.6565 el primero (1959 cambió un 66 % más que un año típico del entrenamiento) y 3.3305 el segundo (el horizonte). El objetivo ya no promete leerlo «sin dudar» |
| M5 | **La escala $Q$ de los orígenes no se declara (28.57 frente a 23.02)** | hecho | Una sola nota (las dos de la R1, fundidas): $Q$ del **primer** entrenamiento —el de la partición, si hay una; el del primer origen, si hay muchos—, fija para todos los métodos y orígenes; 23.02 / 28.57 / 30.45 según el entrenamiento; $m = 12$ con estación, $m = 1$ sin ella (retornos, TRM, Nilo), «donde se usa $m = 1$, se dice». La tabla del M7, el caso 1, el pie del backtest, la TRM, el Nilo y el simulador de los tres casos dicen su escala |
| M5 | RMSSE sin uso posterior | no tocado | Contenido; está en la tabla de métricas |
| M5 | «Trampa real encontrada auditando este capítulo» | hecho | «Una trampa de `accuracy()`», y la voz impersonal |
| M5 | Sin enlace al M6 | hecho | |
| M6 | Sílabo | ya resuelto (R1) | |
| M6 | Optimismo con dos definiciones; «se queda corto» | ya resuelto (R1, R2) | |
| M6 | Tres modelos sin bloque; la selección sin bloque y sin decir qué tramos | en parte | Las cifras están en los datos. Los tramos (1949-01–1956-12, 1957-01–1958-12, 1959-01–1960-12) los guarda ahora el generador (`fuga.seleccion.periodos`) y la prosa los dice; el 43.18 se enlaza con el bloque del M1 |
| M6 | Cierre | hecho | La frase «El Módulo 7 lleva esta idea…» pasa de la nota a un cierre tras el bloque |
| M7 | El ciclo usa términos que llegan después | hecho | «El protocolo, en cinco etapas» con un párrafo que dice dónde se define cada cosa (cobertura y Winkler, M9; `dm.test`, M8) y que el resumen está al final del M10 |
| M7 | «vuelve a la etapa 2» | ya resuelto (R1) | |
| M7 | «…lo que separa al SARIMA de `auto.arima`» | hecho | La vuelta de la etapa 5 remite al M8: no se distinguen y se elige por las otras razones |
| M7 | 71/60 frente a 72/61 | ya resuelto (R1) | |
| M7 | 18.9422 y 18.7674 sin bloque | hecho | El bloque las imprime (con `initial = 72`: 60 orígenes completos, 18.9422; sin filtrar, 18.7674) |
| M7 | Tabla de ventanas y 41.74/42.65 solo en el JSON | no tocado | Están en los datos |
| M7 | Sílabo (segunda mención) | hecho | «la alternativa temporal a la validación cruzada aleatoria del Módulo 6» |
| M7 | El primer bloque llega tras 1 190 palabras | no tocado | Mover el bloque arriba dejaría las cifras de la prosa antes de su código; el módulo crece a 1 456 palabras por el párrafo del protocolo |
| M7 | Sin enlace al M8 | hecho | |
| M8 | «Ocho métodos» sin nombrar | hecho | Las cuatro referencias del M2, el *airline*, y ETS (cap. 5, M11), STL + ARIMA (cap. 5, M10) y `auto.arima` (cap. 4, M7), comprobados en el título de esos módulos |
| M8 | Cobertura y Winkler antes del M9 | hecho | Remisión al M9 y una frase que dice qué es la cobertura del 95 % |
| M8 | ✓ y ✗ sin leyenda | hecho | En el M8 y en las dos tablas de $p$ del M10 |
| M8 | 45.9 % frente a 20 de 61; 118.61 / 0.44; «cuatro referencias» | ya resuelto (R1, R2) | |
| M8 | Tres filas de DM y 20.34 solo en el JSON | no tocado | Están en los datos |
| M8 | Aviso de `dm.test` no mostrado; DM en Python simulado | no tocado | R1 decidió el ejemplo simulado; el aviso es contenido |
| M8 | Sin enlace al M9 | hecho | |
| M9 | «Ocho métodos» con siete filas | ya resuelto (R1) | |
| M9 | «Sesgo relativo» en la cabecera antes de definirse | hecho | Párrafo antes de la tabla |
| M9 | Tres párrafos densos | en parte | El primer hallazgo se parte en dos |
| M9 | Contra la advertencia del cap. 4 (intervalos «demasiado estrechos») | hecho | El segundo hallazgo la cita (leída en el cap. 4, l. 5576–5581) y la mide: tres de los cuatro modelos quedan algo por debajo del 95 % (94.3, 93.6, 92.1) y el SARIMA es la excepción |
| M9 | 44–48 % solo en el JSON | no tocado | Datos |
| M9 | Curtosis 5.05 y asimetría 0.756 no calculadas en R | hecho | El bloque R las imprime (5.0532, 0.7560) |
| M9 | La pestaña de Python no evalúa cobertura | no tocado | Exige un origen móvil de SARIMA en statsmodels; contenido de bloque, no de estructura |
| M9 | «FPP3» sin expandir | hecho | «FPP3, el primer texto de las Lecturas del Módulo 12» (sin autor nuevo; la sección la deja la R4) |
| M9 | Sin enlace al M10 | hecho | |
| M10 | El simulador abre el módulo con tres series sin presentar | hecho | El párrafo de entrada presenta las tres; el simulador pasa tras el caso 3 («Los tres casos, juntos») |
| M10 | El caso de la TRM sin código y sin decir cómo se evaluó | en parte | La prosa dice la serie (138 meses, 2015-01 a 2026-06), el primer origen (junio de 2022, $T_0 = 90$), $h$, los 37 orígenes y la escala; las cifras están en los datos. No se añadió bloque |
| M10 | Lo atribuido al cap. 4 sobre el Nilo | ya resuelto (R1) | |
| M10 | La aclaración de «MASE > 1» pertenece al M5; la recta «MASE = 1» | hecho | La regla vive en el M5; la nota de la TRM se queda con lo propio de la serie y remite al M5; la recta dice «MASE = 1 (error de la escala)» y la lectura da la escala de cada serie |
| M10 | Nilo desde `datos_series.json` en Python; cuatro métodos frente a cinco | ya resuelto (R1) | |
| M10 | Carga (1 304 palabras) | no tocado | Crece a 2 266 con la presentación y el resumen del capítulo |
| M10 | Resumen del capítulo | hecho | Al final del M10: tabla «Idea / Dónde queda» (el formato del cap. 5) y un párrafo que apunta al M11 y al M12 |
| M11 | «La semana 15 del curso…» y la cita del enunciado | hecho (D8, §7.6) | «Un análisis de pronóstico hecho con ayuda de un asistente de IA tiene que quedar verificado, paso a paso, por quien lo firma. Este módulo es ese verificador.» |
| M11 | Historia del material (22 / 11), «260» | en parte | El «260» ya lo quitó la R1; el «22 cifras… 11 estaban mal» queda para la R5 (ver dudas) |
| M11 | Quiz antes de la lista, siete filas, `adf.test`, numeración, «APE», análisis no mostrado | no tocado | Taller: R5 |
| M12 | Presente sobre el proyecto y la entrega | hecho | «El proyecto de pronóstico del curso consiste en…»; «las fechas de cada semestre, en esa guía y en la portada del curso»; sale la opción con Estadística Espacial (era de 2026-II) |
| M12 | Sin resumen del capítulo | hecho | Está al final del M10 |
| M12 | «Ocho preguntas sobre los doce módulos» | hecho | «Ocho preguntas sobre el capítulo» |
| M12 | Las seis exigencias repiten la etapa 1 del ciclo palabra por palabra | hecho | El ciclo deja de repetirla; las exigencias, que casan con la guía, se presentan como «el protocolo del Módulo 7, aplicado a un informe» |
| M12 | Ejercicios (carga, 99.86/99.81, «288.83») | no tocado | R5 |

### Transversales (§3)

| Hallazgo | Estado | Qué se hizo |
|---|---|---|
| Términos antes de su definición: métricas, origen, fuga, cobertura, Winkler, DM | hecho | Ver M1, M3, M7, M8 |
| ETS, STL + ARIMA, `auto.arima` sin presentar | hecho | M8 los nombra con su capítulo y módulo |
| Jensen, Harvey–Leybourne–Newbold, Hyndman y Koehler | no tocado | Atribuciones: R4. Jensen ya va glosado («la raíz es cóncava») |
| $n$ con cuatro sentidos | en parte | $T$ para el entrenamiento (M2 y su simulador, que decía $n = 120$); $n$ queda para los errores evaluados (M3, M8). M7 sigue con $y_1,\dots,y_n$ para la serie y los ejercicios con $n = 72$, $n = 468$ (R5) |
| «corte» / «origen» | hecho | M1 |
| «Naive» / «naïve» | hecho | El generador escribe «Naïve» en los nombres que ve el estudiante (tablas, simuladores, quiz gráfico); los códigos (`naive`, `snaive`) no cambian; en los bloques, «Naive» sigue siendo un nombre de R |
| «optimismo» con tres usos | ya resuelto (R1) | |
| Índice del error de pronóstico | en parte | El M3 enlaza su $e_i$ con el $e_{T+h}$ del M1 |
| Voz | hecho en la prosa | «Llamemos», «tu modelo», «mira el mínimo», «Comprueba siempre que tu…» pasan a impersonal. **El ciclo del M7 sigue en segunda persona**: es la convención del componente en los caps. 2–5 («Qué te devuelve atrás» lo escribe `ciclo_html.py`, compartido) |
| Cifras sin bloque ni dato (24 de 67) | hecho | Ver «Cifras» abajo: quedan solo aritmética a la vista, números de sección y, en un ejercicio, 99.86/99.81 (R5) |
| Pestañas R/Python no equivalentes | en parte | M3 (lognormal) y M4 (sMAPE) igualadas en R; M8, M9, M11, M12 no |
| Repeticiones verbatim (regla de la métrica, «doble de daño») | hecho | El ciclo deja de repetir al M3 y al M12 |
| Tres listas del mismo procedimiento | hecho | El resumen y las exigencias dicen que son el protocolo del M7 |
| Intros que adelantan el resultado | no tocado | La R2 revisó las catorce frente al dibujo |
| Cierres (solo el M6 apuntaba al siguiente) | hecho | M1–M10 cierran con un párrafo hacia el siguiente (`r3_revisa.out`, «último elemento»); el M10, hacia el M11 y el M12 |

### Empalme (§5) y promesas

- Cap. 5 → `biasadj` y cap. 4 → escalón del Nilo: ya resueltos (R1).
- Cap. 4 → intervalos «demasiado estrechos»: **hecho** (M9).
- Cap. 3 → `lh` por origen móvil: **no tocado** (la promesa es del cap. 3, que esta ronda no toca; el 6 no tiene `lh`).
- Guía del proyecto: no se tocó; las seis exigencias siguen iguales.
- Portada: no se tocó; `cuenta_sitio.py` en verde (los minutos no los lee nadie fuera del capítulo).

## T3.2 · Tiempo sin fecha (D8)

Barrido de `semana`, `2026`, `entrega`, `calendario`, `Corte` en las fuentes del 6: solo quedaban la semana 15 del M11 y
el presente del M12 (más los nombres de archivo de la TRM y las semillas `2026`, que no son fechas del curso). El
capítulo ya no fecha nada del semestre: remite el calendario a la guía y a la portada. «260 cifras» lo había quitado la
R1. El nombre de la guía (`proyecto-pronostico-corte-iii.html`) no se toca.

## T3.2 · Minutos medidos (D9)

Herramienta: `r3_minutos.py`, copia de la del cap. 5 sin cambiar fórmula ni convenio (palabras/180 + 3 por simulador + 2
por bloque; pista y solución abiertas). Antes = HEAD; se declara la columna «abierto», como en los caps. 2–5; el
desarrollo plegado del M1 (266 palabras, unos 1.5 min) y las dos autoevaluaciones (la del taller, 4.6 min; la del M12,
18.5 min) se declaran aparte, en el comentario de `courseData`, como en los caps. 4 y 5.

| Mód. | Palabras antes → después | Medido antes | Medido después | Declarado antes → ahora | Distancia ahora |
|---|---|---|---|---|---|
| M1 | 864 → 1 089 | 9.8 | 11.1 | 14 → **11** | 0.1 |
| M2 | 628 → 665 | 8.5 | 8.7 | 12 → **9** | 0.3 |
| M3 | 647 → 765 | 8.6 | 9.2 | 14 → **9** | 0.2 |
| M4 | 730 → 768 | 12.1 | 12.3 | 14 → **12** | 0.3 |
| M5 | 555 → 972 | 8.1 | 10.4 | 12 → **10** | 0.4 |
| M6 | 1 112 → 1 170 | 14.2 | 14.5 | 18 → **15** | 0.5 |
| M7 | 1 266 → 1 456 | 15.0 | 16.1 | 18 → **16** | 0.1 |
| M8 | 961 → 1 120 | 10.3 | 11.2 | 18 → **11** | 0.2 |
| M9 | 1 094 → 1 277 | 14.1 | 15.1 | 16 → **15** | 0.1 |
| M10 | 1 746 → 2 266 | 14.7 | 17.6 | 20 → **18** | 0.4 |
| M11 | 552 → 551 | 5.1 | 5.1 | 16 → **5** (+ 4.6 del taller) | 0.1 |
| M12 | 801 / 1 787 → 816 / 1 802 | 15.9 | 16.0 | 20 → **16** (+ 18.5 del quiz) | 0.0 |
| Total | 11 942 → 13 918 (abierto) | 136.3 | 147.2 | 192 → **147** | |

Distancia máxima: 0.5 min (criterio del plan: < 3). El M11 declara 5 min porque su taller es el quiz, que el convenio
cuenta aparte; ver dudas. (El «antes» de `lector_estudiante.md`, 127.6, se midió sobre `c537b0a`; la R1 y la R2
subieron la prosa.)

## Cifras de la prosa y de dónde sale cada una

`r3_cifras.py` (→ `r3_cifras.out`, código 0):

1. **Las 50 cifras nuevas o movidas de esta ronda, todas «ok»**: cada una está en la prosa del módulo y coincide, al
   redondeo con que se escribe, con su origen —una salida de bloque (8.84, 43.18, 4.89; 1.6565, 3.3305, 3.2153; 18.9422,
   18.7674, 60; 5.05, 0.756) o un campo de `DATOS_CAP6` (23.02, 28.57, 30.45; los tramos de la selección; 6.8 y 32.0; 94.3,
   93.6, 92.1; los seis MASE de la TRM, 82.97, 258.45, 1.33, 5.00, $T_0 = 90$, 37, 138; 1930 y $T_0 = 60$ del Nilo; las
   fechas de los diez conflictos)—. Dos son aritmética de cifras impresas: 66 % (1.6565 − 1) y «unas tres veces»
   (258.45/82.97 = 3.115).
2. **Barrido de toda la prosa** (371 números con decimales o de tres cifras, años fuera) contra los `<pre>` y
   `DATOS_CAP6`, por redondeo: **8 sin bloque ni dato** — 1.028 y 1.014 (M1, la fórmula $(1+k/n)/(1-k/n)$ a la vista),
   6.10, 6.11 y 5.10 (números de sección), 10.16 (M11, redondeo del `10.1550` del bloque del M1) y 99.86 / 99.81 (E2, R5).

`r3_lector_cifras.out` es la herramienta del diagnóstico (`diag/lector_cifras.py`) sobre el capítulo nuevo; su lista
de cifras está escrita a mano sobre `c537b0a` y busca literales que la R1 ya cambió (121.80, 118.61, «71 y 60»…): queda
como referencia, no como medida.

## Lo que no se hizo, y por qué

| Qué | Por qué |
|---|---|
| Taller del M11 (salvo la fecha), quiz, ejercicios y su notación ($n = 72$, 99.86/99.81) | R5 |
| HLN, Jensen, Hyndman y Koehler, la sección de FPP3 | R4 (citas) |
| Bloques nuevos para el caso de la TRM, la cobertura en Python, DM en Python con datos | Contenido de bloque; las cifras ya salen de los datos |
| Voz del ciclo del M7 | Convención del componente compartido (caps. 2–5) |
| `.tabla-ranking` a 375 px | Pendiente de la R2 (armazón) |
| `lh` del cap. 3 | Promesa de otro capítulo |

## Guiones y comprobaciones

| Guion | Salida | Resultado |
|---|---|---|
| `r3_edita.py` + `r3_ediciones_*.py` (7) | — | 99 sustituciones y 1 traslado sobre HEAD; `--comprobar`: «idéntico a HEAD + ediciones» en los 7 archivos |
| `Rscript precalculo/genera_cap6.R` | `r3_genera_cap6.out` | código 0; 2 min 40 s |
| `r1_compara_json.py` (de la R1) | `r3_compara_json.out` | 13 255 → 13 264 hojas; 0 retiradas; 9 nuevas; 62 distintas (nombres, segundos, TRM) |
| `r3_minutos.py` | `r3_minutos_antes.out`, `r3_minutos_despues.out` | tabla de arriba |
| `r3_cifras.py` | `r3_cifras.out` | 50/50 ok; barrido: 8 sin origen, todas explicadas |
| `r3_control.py` (copia del cap. 5) | `r3_control.out` | ninguna cadena no cruda sospechosa en las listas; 0 caracteres de control y 0 comandos sin barra, igual que HEAD, en el HTML, las plantillas, `chapter.js`, el ensamblador y el generador |
| `precalculo/verifica_todo.py` | `r3_verifica_todo.out` | **12 verificadores en verde**, código 0 (caps. 3–6 reproducibles, guía, Tailwind, citas, cuenta del sitio) |
| `verifica_bloques_cap6.py --html` | `r3_bloques.out` | **507 de 507 cifras, 169 de 169 marcas, 0 `ConvergenceWarning`, 0 bloques con discrepancias** (antes 488/488 y 161: ocho marcas nuevas en M3, M4, M5, M7 y M9) |
| `audita_posicion_correcta.py` | `r3_audita_posicion.out` | verde |
| `compila_tailwind.py --comprobar` | `r3_tailwind.out` | código 0 |
| `sin_literales_diagnostico.py` | `r3_sin_literales.out` | 0 coincidencias |
| `cuenta_sitio.py` | `r3_cuenta_sitio.out` | «Las cifras escritas coinciden con las contadas» |
| `r3_revisa.js` (de `r1_revisa.js`) | `r3_revisa.out`, `capturas/r3/` | Por HTTP (8765, Chrome sin ventana en 9278, los dos cerrados), los 12 módulos a 1200 y 375 px con los paneles abiertos: **0 errores de consola, 0 `.katex-error`, 0 «$» sueltos**, 0 KaTeX en `<pre>`, ninguna página más ancha que la ventana, todos los lienzos con gráfico, 0 marcadores DATO; el último elemento de M1–M10 es el cierre; el simulador del M10 va tras el caso 3; la lectura de `tres-casos` da la escala con el MASE; los segundos de la prosa y de la Q7 son los de los datos. «TODO EN ORDEN» |
| `ensambla_cap6.py` dos veces | — | md5 `cfd46fa79f749ece43979c26cf1c00e0` las dos; caps. 1–5 idénticos a HEAD |

## Dudas para la sesión maestra

1. **La TRM con $m = 1$** (sección de arriba). Sigue la regla del encargo y unifica con el M4 y el Nilo, pero cambia seis
   cifras publicadas y deja la TRM fuera de lo que `accuracy()` haría por defecto (el M5 lo dice). La alternativa era
   la regla «$m$ = frecuencia de la serie» (TRM con 258.45 y el M4 a 0.6116), que tocaría el M4, la Q3 y la retro del
   paso 9 del taller.
2. **«Naïve» en el generador.** Cambia 24 hojas del JSON solo de grafía; los ids no. Si la R4 o la R5 leen nombres del
   JSON, buscan ya «Naïve».
3. **El M11 declara 5 min** porque el convenio cuenta el quiz aparte (4.6 min); su trabajo real es el quiz. ¿Se suma en
   este módulo, como excepción, o se deja para cuando la R5 rehaga el taller?
4. **«22 cifras escritas a mano; 11 estaban mal»** (M11): historia del material, sin rastro verificable. No es una fecha,
   así que lo dejé para la R5; si la maestra lo considera un «recuento que ya no es cierto», sale en una línea.
5. **La portada como lugar del calendario.** El M12 dice «las fechas de cada semestre, en esa guía y en la portada»,
   como pide el encargo; el comentario de la portada manda retirar el calendario del proyecto tras la semana 16. Si se
   retira y no vuelve cada semestre, la frase queda en «en esa guía».
6. **La opción conjunta con Estadística Espacial** salió del M12 por ser de 2026-II; la guía la sigue diciendo.
7. **Resumen del capítulo.** Diez filas «Idea / Dónde queda» al final del M10, como el del cap. 5; a 375 px se lee en
   dos columnas estrechas. El M10 sube a 18 min.
8. **La retro de la Q1 del quiz** dice «en los once cortes medidos»: el capítulo ya dice «orígenes». No es falso; lo
   dejo para la R5.

---

## Tras el verificador

Verificador independiente: `R3_verificacion.md` (guiones `comprobaciones/vR3_*`). Correcciones decididas por la sesión
maestra, aplicadas con las mismas reglas (listas de `r3_edita.py` en cadenas crudas, solo la fuente, reensamblado).
Ahora son **102 sustituciones y 1 traslado** sobre HEAD. **Donde esta sección contradice a las de arriba, manda ella**:
condición del MASE, sitio del simulador del M10, M9, M12, minutos y cifras de cierre.

| # | grav. | punto | qué se hizo |
|---|---|---|---|
| 1 | Media | Condición del MASE en el M5 y fila del resumen: con $m = 12$ el MASE del naïve estacional es plano en $h$ hasta $m$ (`vR3_condicion_h.out`: 1.645–1.711), así que «a horizontes más largos también la referencia se equivoca más» era falso | La definición dice ahora: primera condición, $h \le m$ con la escala estacional (hasta ahí el naïve estacional hace el mismo pronóstico que mide $Q$) y solo $h = 1$ con $m = 1$; segunda, un periodo de prueba no más difícil que el entrenamiento. La sección «Qué dice, y qué no…» atribuye el 1.6565 a la segunda condición y el 3.3305 a la primera, y añade un párrafo: dentro de $h \le m$ el horizonte no cuenta; sobre los 61 orígenes del M7, con la $Q$ de sus 72 primeros meses, el MASE del naïve estacional va de **1.645 a 1.711** de $h = 1$ a $h = 12$. **El bloque R del M5 lo calcula** (`tsCV` con `snaive`, líneas nuevas). La fila del M5 del resumen lleva las dos condiciones |
| 2 | Media | La TRM con $m = 1$ | Se queda (decisión de la maestra, anotada por ella en el plan como desviación de la letra de D5) |
| 3 | Media | El M12 remitía las fechas también a la portada | Solo a la guía del proyecto |
| 4 | Media | M9: «en efecto» confirmaba lo del cap. 4 mirando solo el 95 % | «Los dos niveles no lo confirman sin más»: al 95 % tres de los cuatro modelos quedan por debajo (94.3, 93.6, 92.1) y el SARIMA se pasa (98.4); al 80 % los cuatro cubren de más (82.5, 81.1, 82.7 y 91.7, de `DATOS_CAP6.intervalos`); «cuánto, y en qué sentido, en una serie y a un nivel concretos, solo lo dice la cobertura medida» |
| 5a | Baja | El M11 no cerraba hacia el M12 | Párrafo final: la lista sirve igual para un trabajo propio; el M12 la aplica al proyecto |
| 5b | Baja | El simulador trasladado partía el caso del Nilo | Va tras los tres casos completos (con el aviso «Qué habría pasado…» y el bloque) y antes del resumen; su intro («Los tres casos, juntos…») y la entrada del módulo («el simulador del final los junta») casan con ese sitio |
| 5c | Baja | Restos de «corte» | Retro de la Q1 del quiz: «en los once orígenes medidos» (solo esa palabra); `aria-label` estático del lienzo del M1: «Serie con el origen (fin del entrenamiento) y el pronóstico» |
| 5d | Baja | Cierre del M2 y apertura del M3 repetidos | La apertura del M3 queda en una frase: «Las dos resumen los mismos errores, de dos maneras distintas.» |
| 5e | Baja | Filas del resumen sin sujeto | Cada fila nombra su objeto: «Las referencias…», «El MAPE…», «El MASE…», «Fuga de información…», «El origen móvil…», «El backtesting…», «El intervalo se mide con la cobertura… y con el puntaje de Winkler…», «Con el mismo procedimiento…» |
| 5f | Baja | Se perdió la modalidad conjunta con Estadística Espacial | El *tip-box* del M12: la guía trae «las modalidades de presentación —entre ellas, el proyecto conjunto con Estadística Espacial— y las fechas de cada semestre» (la guía lo dice: l. 3055 y su módulo 8) |
| — | — | «22 … 11 estaban mal» (M11) y «El siguiente paso es el proyecto» | Sin tocar: R5 y tal cual, por decisión de la maestra |

**Minutos tras las correcciones** (`r3_minutos_despues.out`, rehecho): el M5 sube a 11.1 y se declara **11** (antes 10);
los demás no cambian de minuto declarado (M9 15.3, M10 17.8, M11 5.2). Declarado 148, medido 148.4; razón
abierto/declarado entre 0.97 y 1.04 en los doce.

**Verificadores tras las correcciones** (sustituyen a las cifras de la tabla «Guiones y comprobaciones» donde difieran):

- `r3_edita.py --comprobar`: «idéntico a HEAD + ediciones» en los 7 archivos (102 sustituciones, 1 traslado).
- `verifica_todo.py`: **12 en verde**, código 0 (`r3_verifica_todo.out`).
- Bloques del cap. 6: **509 de 509 cifras, 170 de 170 marcas `#>`, 0 `ConvergenceWarning`, 0 bloques con discrepancias** (`r3_bloques.out`; la marca nueva es la del MASE del naïve estacional por $h$ en el M5).
- `audita_posicion_correcta.py` en verde; `compila_tailwind.py --comprobar` código 0; `sin_literales_diagnostico.py` 0 coincidencias; `r3_control.py` en orden.
- `r3_cifras.py`: **57 de 57** cifras nuevas o movidas «ok» (las siete nuevas: 1.645 y 1.711 del bloque del M5; 82.5, 81.1, 82.7, 91.7 y 98.4 de `DATOS_CAP6.intervalos`); barrido: las mismas 8 sin origen, explicadas arriba.
- `r3_revisa.js` por HTTP (8765/9278, cerrados) a 1200 y 375 px con los paneles abiertos: 0 errores de consola, 0 `.katex-error`, 0 «$» sueltos, sin desbordes; el M11 termina en su cierre hacia el M12; en el M10 el simulador va tras el bloque y antes del «Resumen del capítulo». «TODO EN ORDEN».
- Reensamblado: md5 `2a7af1cebd8b8c23f303ec101bd05b87` dos veces; caps. 1–5 idénticos a HEAD.
