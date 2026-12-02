# Capítulo 6 leído como estudiante · hilo narrativo y comprensión

Archivo leído: `Htmls_Series/capitulo-6-pronostico-evaluacion.html` (árbol limpio en `c537b0a`; los doce `<template id="module-N">` enteros
y en orden, líneas 2733–5426), más el JavaScript que genera lo que el estudiante ve en cada simulador (7735–8590: los catorce
`SIMULADORES[...]`, selectores, rótulos y textos de «lectura»), las dos tablas ordenables `TABLAS_RANKING['backtest']` (8663) y `['nilo']` (8691),
las autoevaluaciones `AUTOEVALUACIONES['auditoria']` (8591) y `['cap6']` (8723: enunciados, opciones, pistas y retroalimentación), el JSON de
precálculos `DATOS_CAP6` (5452, que es lo único que ven los simuladores) y los minutos declarados en `courseData` (5432). Las líneas son del HTML
final, no de `ensamblado/cap6/`. Para el empalme: el cierre del capítulo 5 (`capitulo-5-sarima.html`: «Puente con el Capítulo 6» 7200–7205, «Lo que
viene» 7590–7594, la nota de `biasadj` 5806–5810, la comparación de 61 orígenes 7040–7160, la tabla de ideas 7262–7276), las promesas al 6 de los
capítulos 2, 3 y 4 (comprobadas en su sitio), la partición del Nilo del capítulo 4 (5174–5203), la guía del proyecto
(`proyecto-pronostico-corte-iii.html`, a la que remite el M12) y la tarjeta del 6 en `Htmls_Series/index.html` (776–797).

Lente: comprensión e hilo; no se juzga corrección técnica, fuentes ni diseño de gráficas. **No se renderizó la página ni se ejecutó ningún simulador:**
la lectura es del marcado y del JS (qué texto genera cada simulador, no cómo se ve ni cómo responde). Se ejecutó un solo bloque de R (el `adf.test` del
M11, ver §3) y se leyó la salida de la línea base del verificador de bloques que dejó el encargo (`diagnostico/cap6/comprobaciones/linea_base_bloques.out`).
Cuando se dice que una cifra «no sale de ningún bloque» es una búsqueda de la cadena en los `<pre>` y en el JSON (ver §3). No se editó nada fuera de
`diagnostico/cap6/`.

Cómo se distingue lo medido de lo opinado: cada hallazgo lleva al final **(M)** si se comprobó con un recuento, un `grep`, la lectura literal de dos
líneas que se contradicen, un cálculo o la comparación con otro archivo, y **(O)** si es juicio de lector sobre dónde se pierde alguien. Etiquetas:
**P** = pérdida de comprensión; **N** = dicho pero no mostrado (o mostrado donde no puede reproducirse); **D** = decoración, ruido o repetición;
**C** = carga. Las cifras salen de los guiones de `diagnostico/cap6/diag/` (salida en el `.out` del mismo nombre):
`lector_carga.py` (palabras, bloques y minutos; copia de la herramienta calibrada, con la lectura de las autoevaluaciones; también sobre el capítulo 5,
`lector_carga_cap5.out`), `lector_secciones.py`, `lector_intros.py` y `lector_numeros.py` (tamaño de secciones, introducciones de simulador, densidad
de cifras; con una corrección: las copias del capítulo 5 perdían texto cuando una fórmula lleva un `<`), `lector_terminos.py` (usos antes de la
presentación, remisiones, notación, voz, inglés, tiempos verbales, cierres), `lector_cifras.py` (cifras de la prosa frente a los bloques y al JSON),
`lector_datos.py` (el JSON frente a la prosa), `lector_empalme.py` (promesas y atribuciones entre capítulos, comprobadas en el destino),
`lector_quiz.py`, `lector_repeticiones.py` y `lector_ejecutable.R`.

Qué trae el estudiante: viene del capítulo 5 ya revisado. Sabe SARIMA y el *airline* (ARIMA(0,1,1)(0,1,1)$_{12}$), el ciclo de Box–Jenkins, el
intervalo $\sigma_h^2=\sigma^2\sum\psi_j^2$ y su abanico en escalones (cap. 4–5), `auto.arima` (cap. 4), el Nilo (ARIMA(1,1,1) y modelo del escalón de 1899) y la TRM como ARIMA(0,1,0) (cap. 4),
ADF con `k` y Ljung–Box (cap. 2–3), Shapiro (cap. 3–4), y del M11 del cap. 5: ETS definido, la comparación de seis métodos sobre una partición de 24
meses (el *airline* queda cuarto con 43.18) y sobre 61 orígenes (16.81), con RMSE/MAE/MAPE en el código pero sin sus fórmulas, la nota de que
`exp()` del pronóstico es la mediana y `biasadj` la corrige, y un puente que anuncia «origen móvil, cobertura empírica y métricas comparables». **No
trae:** las fórmulas de RMSE, MAE, MAPE, MASE, el conjunto de las cuatro referencias, «fuga de información», el procedimiento de origen móvil como
definición, Diebold–Mariano, cobertura empírica ni Winkler.

---

## 1. Mapa del arco

| Mód. | Pregunta que abre | Con qué cierra | Transición de entrada | Decl. | Medido (cerrado/abierto) |
|---|---|---|---|---|---|
| M1 · 6.1 Residual no es error (2733–2960) | ¿Qué dos cantidades se llaman «error»? | Nota «El AICc… tampoco basta» (2952–2958); **sin enlace al M2** | ✓ «Los cinco capítulos anteriores construyeron modelos» (2752) | 14 | 9,7 |
| M2 · 6.2 Referencias (2962–3123) | ¿Contra qué se lee un RMSE? | Aviso de la referencia honesta (3041–3047) + bloque; **sin enlace al M3** | débil: «Un RMSE aislado no significa nada» (2980), sin recoger el M1 | 12 | 8,0 |
| M3 · 6.3 RMSE y MAE (3125–3289) | ¿Qué optimiza cada una? | Aviso de la métrica fijada antes (3214–3220) + bloque | ninguna: abre con la definición (3143) | 14 | 8,1 |
| M4 · 6.4 MAPE y sMAPE (3291–3481) | ¿Por qué falla el porcentaje? | Nota «Cuándo sí usar el MAPE» + bloque; el enlace al M5 queda a mitad (3392) | ✓ «El RMSE y el MAE están en las unidades de la serie» (3309) | 14 | 11,8 |
| M5 · 6.5 MASE (3483–3644) | ¿Cómo se comparan series? | Tabla resumen de métricas (3552–3566) + bloque; **sin enlace al M6** | parcial: el objetivo cita «los dos problemas anteriores» (3495) | 12 | 7,7 |
| M6 · 6.6 Partición y fuga (3646–3852) | ¿Cuándo miente la validación cruzada aleatoria? | ✓ «El Módulo 7 lleva esta idea a su forma útil» (3760) | ✓ «Es lo que se ha usado en los módulos anteriores» (3666) | 18 | 12,8 |
| M7 · 6.7 Origen móvil (3854–4174) | ¿Cómo se construye la evaluación que decide? | Nota de los dos promedios (4083–4088) + bloque; **sin enlace al M8** | débil: «Una partición única produce un número con una varianza enorme» (3872) | 18 | 14,6 |
| M8 · 6.8 Backtesting y DM (4176–4375) | ¿Es real la diferencia entre dos métodos? | Nota técnica de `dm.test` + bloque; **sin enlace al M9** | ✓ «Con el motor del módulo anterior» (4195) | 18 | 9,3 |
| M9 · 6.9 Intervalo (4377–4599) | ¿El 95 % cubre el 95 %? | Aviso de normalidad + bloque; **sin enlace al M10** | por el capítulo (4396), no por la tabla del M8 (se recoge en 4466) | 16 | 12,7 |
| M10 · 6.10 Tres casos (4601–4892) | ¿Qué pasa cuando el modelo no gana? | Aviso «Qué habría pasado si el Capítulo 4…» + bloque | ✓ el objetivo (4613) y el párrafo (4620) | 20 | 12,2 |
| M11 · 6.11 Taller IA (4894–5052) | ¿Qué hay que comprobar antes de firmar? | «Lo que sí conviene delegar» (4969–4975) + bloque | por el calendario del curso (4913), no por el M10 | 16 | 5,0 (+4,4 quiz) |
| M12 · 6.12 Proyecto y cierre (5054–5426) | ¿Cómo se junta todo en el proyecto? | «Con esto termina el material» (5422) | tabla de los seis capítulos (5072) | 20 | 15,7 (+17,7 quiz) |

Declarado: 192 min. Medido con la herramienta calibrada: 116,2 min de lectura cerrada y 127,6 de lectura abierta (con pista y solución de los tres
ejercicios), más 22,1 de leer enunciados, opciones y retros de las dos autoevaluaciones. El reparto se discute en §4. (M)

### Lectura del arco

El capítulo se cuenta en cinco tramos que el lector percibe: **medir** (M1 residual frente a error, M2 referencias, M3–M5 las métricas), **partir**
(M6 la fuga, M7 el origen móvil), **comparar** (M8 backtesting y Diebold–Mariano), **juzgar el intervalo** (M9) y **aplicar y cerrar** (M10 tres casos, M11
auditoría con IA, M12 proyecto). Es un arco firme, y su hilo es uno solo: **la pareja residual / error de pronóstico** (10.155 frente a 18.92 en el M1)
que cada tramo vuelve a poner a prueba. Cada módulo abre con una caja «Objetivo» que dice para qué sirve (12 de 12), el cuerpo está ordenado
«demostración medida, simulador, tabla, bloque» y los tres casos del M10 son honestos: ninguno es un éxito sin matices. Las 31 remisiones «Módulo N» de
la prosa (19 hacia atrás y 12 hacia delante) y las 7 de las retros de las autoevaluaciones se cumplen en su destino (`lector_terminos.out` §B). (M)

Donde el hilo afloja:

- **Solo dos módulos de los once de contenido mencionan el siguiente** (el M6 al final, 3756–3760, y el M4 a mitad de un aviso, 3392). M1 a M3, M5, M7 a M11
  terminan en un bloque de código o en un aviso sin una frase que diga qué sigue ni para qué (`lector_terminos.out` §H2). Con la misma búsqueda («Módulo k+1» o «módulo siguiente»),
  el capítulo 5 actual lo menciona en sus once módulos de contenido (entre 1 y 3 veces cada uno, y en el último cuarto del módulo en ocho). (M)
- **El protocolo está en el medio y usa lo que viene después.** El ciclo «El protocolo completo» del M7 (495 palabras en cinco pestañas, 3956–4070) pide
  cobertura al 80 y al 95 %, puntaje de Winkler, `dm.test` y `varestimator = "bartlett"`: se presentan en el M8 (4224, 4283) y el M9 (4402). El
  estudiante lo lee con tres de las cinco etapas por enseñar y no hay un resumen equivalente al final del capítulo. (M)
- **La práctica llega toda en el M12.** M1–M11 no piden nada al lector salvo mover deslizadores (0 `ejercicio-guiado`; el capítulo 5 actual trae uno en
  cada módulo 1 a 10 y tres en el 11). El M12 reúne la guía del proyecto, la autoevaluación de ocho preguntas, tres ejercicios con 142 líneas de R y sus
  discusiones de 165, 202 y 260 palabras (los tres párrafos más largos del capítulo) y las lecturas. (M)
- **El M11 reescribe lo ya dicho.** Las seis trampas del M11 (residual, AICc entre distinto `d`, ADF con `k` bajo, MAPE sobre una serie que cruza
  el cero, validación cruzada aleatoria, `as.numeric()` en `accuracy()`) ya estaban en M1, M4, M5, M6 y los capítulos 2 y 4; el módulo las cuenta otra vez
  en una tabla, en un bloque y en un quiz de diez opciones. Un par de cifras como 12.8984 / 0.1351 sale en 10 líneas del archivo. (M)

### Promesas y atribuciones entre capítulos (`lector_empalme.py`, 34 filas: 27 se cumplen, 4 parcialmente, 3 no)

| # | Dónde se afirma | Qué | ¿Se cumple? |
|---|---|---|---|
| 1 | Cap. 5 7200–7205 («Puente con el Capítulo 6») | «validación de *origen móvil*, cobertura empírica de los intervalos frente a la nominal, y métricas que se puedan comparar entre series» | **Sí:** M7, M9, M3–M5. |
| 2 | Cap. 5 5806–5810 | «Cuál de las dos [mediana o media tras el log] conviene depende de con qué se mida el error, y eso es del Capítulo 6» | **Parcial.** El M3 (3170–3175) lo dice en una nota, pero **ningún bloque lo muestra** (`biasadj` aparece 0 veces en los `<pre>` del 6) y lo describe distinto: el 5 «la multiplica por $1+\sigma_h^2/2$», el 6 «le suma $\sigma_h^2/2$». (M) |
| 3 | Cap. 4 3322 | «la evaluación honesta… es el Capítulo 6, que puede mandarte de vuelta al principio» | **Sí:** el ciclo del M7 con «Qué te devuelve atrás». |
| 4 | Cap. 4 5202 | medir con «más de un origen, y preguntándose si la diferencia es significativa» (Nilo) | **Sí:** M10 caso 3, con Diebold–Mariano. |
| 5 | Cap. 4 5880 | «la duda final, diferenciar o modelar el escalón, no la resuelve ningún criterio dentro de muestra… Hay que medirla fuera de muestra, y eso es el Capítulo 6» | **No.** La tabla del Nilo del 6 (4731, JSON `casos.nilo`) trae ARIMA(1,1,1), naïve, media, deriva y `auto.arima`; el modelo del escalón no está en la tabla ni en el bloque (4788–4827). El M10 lo cita solo como explicación (4739–4742). (M) |
| 6 | Cap. 4 5581 | los intervalos «tienden a quedar demasiado estrechos… medir cuánto lo son es trabajo del Capítulo 6» | **Parcial.** El 6 mide la cobertura, pero encuentra lo contrario en el *airline* (98.4 % al 95 %, 4478–4481) y en el Nilo (excesos positivos en los cinco niveles, de hasta +29 puntos, M12 ej. 3), y no lo relaciona con la advertencia del 4. (M) |
| 7 | Cap. 4 6085 | «el intervalo del 95 % del naïve cubre el 89.6 %» fuera de muestra en la TRM | **Sí** (M10 4655), sin remitir a la advertencia del 4. |
| 8 | Cap. 3 7228 | comparar AR(1) y MA(2) de `lh` «por validación de origen móvil, que es lo que hará el Capítulo 6» | **Parcial.** `lh` no aparece en el 6; la nota de normalidad de cap. 3 6240 sí se retoma (M9 4492). (M) |
| 9 | Cap. 6 M10 4726–4729 y 4776–4779, simulador `tres-casos` (8535) y pregunta 8 (8906) | la partición única del Capítulo 4 sobre el Nilo «ordena deriva (122.28) < naïve (123.06) < ARIMA(1,1,1)» y «habría concluido que para el Nilo lo mejor es extrapolar una tendencia lineal» | **No.** La tabla del capítulo 4 (5186–5192) trae naïve 123.06, ARIMA(1,1,1) 125.05, escalón, escalón + AR(1) y media: **no trae la deriva ni 122.28**, el primero es el naïve y el propio capítulo advierte que «la conclusión no es “el naïve es mejor”» (5199). (M) |
| 10 | Cap. 6 M10 4738–4742 | el orden por origen móvil «coincide con lo que el Capítulo 4 había concluido por otras vías: el modelo con el escalón de 1899 describe mejor la serie» | **Parcial.** El 4 dice que el escalón mejora el ajuste dentro de muestra pero «no pronostica mejor» (5196–5197); el ganador por origen móvil del 6 es el ARIMA(1,1,1), del que el 4 dice que «probablemente está diferenciando una serie que no tiene raíz unitaria» (5174). (M/O) |
| 11 | Cap. 6 M12 5395 | «el hallazgo del Módulo 1 del Capítulo 4»: $\hat\theta=-0.874$ cancela buena parte de la integración | **Sí** (cap. 4 2981, 3077). |
| 12 | Cap. 6 M11 4921 | los seis errores «están documentados en los Capítulos 2, 4, 5» | **Sí** (cap. 2 3787, cap. 4 3269, cap. 5 5522). |
| 13 | Cap. 6 M7 4086 | el 16.81 «lo citó el Módulo 11 del Capítulo 5» | **Sí** (cap. 5 7117). |
| 14 | Cap. 6 M1 2833 | «en el Capítulo 5 el *airline*… quedaba cuarto» sobre los 24 meses | **Sí** (43.18, cuarto de seis, cap. 5 7067). |
| 15 | Guía del proyecto 3045, 3241, 3277, 3811, 3829, 4055 | 6.12 «lo dice así», ejercicio 1 del 6.12, 6.8 (`dm.test` pasa a $h=1$), «seis exigencias» | **Sí** en las seis. |

---

## 2. Dónde se pierde el lector, módulo por módulo

### M1 · Residual no es error de pronóstico (2733–2960) · 842 palabras, 14 declarados, 9,7 medidos

- **P 2786–2789 contra 2851–2868 · dos razones entre residual y pronóstico en el mismo módulo.** La prosa dice $10.155$ frente a $18.92$, «$1.86$ veces mayor»;
  el bloque que sigue imprime $8.8353$ frente a $43.1837$ y comenta «La razón entre los dos es 4.888». El $18.92$ sale del origen móvil del M7 («como
  enseñará el Módulo 7»), no de ningún bloque del M1, y las dos parejas miden cosas distintas (todo el ajuste frente a 61 orígenes a $h=12$; la partición
  de 1958 a $h=24$) sin decirlo. (M)
- **P 2851, 2861, 3068 y la prosa de 2786 · RMSE, MAE, MAPE y MASE se usan antes de definirse.** El primer bloque imprime las cuatro columnas de
  `accuracy()`; sus fórmulas llegan en el M3 (3146), el M4 (3316) y el M5 (3511). `lector_terminos.out` §A: «RMSE» entra en 2786, «MAE» y «MAPE» en 3025,
  «MASE» en 3045. El capítulo 5 usó RMSE/MAE/MAPE en código (M11) sin definirlos, así que el estudiante los trae como nombres, no como fórmulas. (M)
- **P 2833 · «Las tres primeras preguntas no implican la tercera»:** la tabla (2819–2831) tiene cuatro filas y la frase se cita a sí misma (la idea
  es «las dos primeras no implican la tercera»). (M)
- **P 2793, 2805 y el simulador (7735–7790) · «corte» frente a «origen».** El módulo llama «cortes» a los once puntos que recorre el deslizador; desde el M3
  el capítulo llama «orígenes» a lo mismo, y el primer corte (T = 72, 1954-12) es el $T_0$ del M7. Nunca se dice que son lo mismo. (M)
- **N 2939 · «Con $k = 20$ y $n = 60$ vale $1.5$»:** $(1+k/n)/(1-k/n)$ da $2.0$ ($1.5$ corresponde a $k=12$). Fuera de la lente, pero medible. (M)
- **Sin enlace al M2.** Termina en la nota sobre AICc (2952–2958). (M)
- **Lo que sí encaja · 2776–2781, el aviso de `accuracy(fit)`:** nombra exactamente el error que el capítulo viene a evitar, con el nombre de la fila
  (`Training set`). Es el mejor arranque posible.

### M2 · Los métodos de referencia (2962–3123) · 546 palabras, 12 declarados, 8,0 medidos

- **P 3025, 3045, 3068–3073 · tres métricas sin definir en una tabla, y «el MASE del Módulo 5» en el aviso.** La tabla (3024–3032) trae RMSE, MAE y MAPE; el
  bloque, además, MASE ($7.2213\ldots$). (M)
- **N 3038–3039 · «En la TRM, en cambio, el ganador de los cuatro es el naïve simple… el Módulo 10 lo desarrolla»:** la cifra sale solo de la tabla del M10
  (4655), que ningún bloque produce (ver M10). (M)
- **Lo que sí encaja · 3000–3006, la nota «tres de ellos son casos particulares de un ARIMA»:** conecta con los capítulos 4 y 5 (naïve $=$ ARIMA(0,1,0),
  estacional $=$ SARIMA(0,0,0)(0,1,0)$_m$) y explica por qué su intervalo crece como $\sigma\sqrt h$. Es la mejor frase del módulo.
- **Sin enlace al M3.** (M)

### M3 · RMSE y MAE (3125–3289) · 564 palabras, 14 declarados, 8,1 medidos

- **N 3170–3175 · la nota de `biasadj`.** Dice que con MAE la mediana es correcta y «activar `biasadj` **empeora** el resultado», y con RMSE al revés: ningún
  bloque del capítulo usa `biasadj`; el cap. 5 solo calcula los tres valores (530.58, 530.61, 525.46). Y la descripción difiere de la del 5 («la multiplica por
  $1+\sigma_h^2/2$» frente a «le suma $\sigma_h^2/2$»; en escala logarítmica son dos cosas distintas). (M)
- **N 3159–3167 y 3273–3285 · la fórmula de $\arg\min$ se demuestra solo en la pestaña de Python.** La simulación lognormal (media 1.647, mediana 1.002) no está
  en la pestaña de R, que termina en el caso de 12 errores. El estudiante que trabaja en R no ve el sustento de la afirmación central del módulo. (M)
- **P 3180–3182, 3186–3187 · «los 61 orígenes de AirPassengers que construye el Módulo 7» y «los 10 orígenes en conflicto»:** «origen» entra aquí, 700 líneas antes
  de su definición. La tabla (3199–3212) lista **4 de los 10** (los cuatro primeros) y no lo dice; los diez son tres racimos contiguos (7 entre 1955-01 y
  1956-05, 3 entre 1959-03 y 1959-05), no diez comparaciones independientes, y «16 % de las comparaciones» (3182) lo trata como si lo fueran. (M)
- **P 3219 · «el hermano pequeño de la fuga de información del Módulo 6»:** el M6 define la fuga como usar información posterior al origen o elegir el modelo mirando
  la prueba; elegir la métrica a posteriori no está en esa definición (se acepta como analogía; la guía del proyecto lo repite, 3544). (O)
- **Sin enlace al M4**, y abre directamente con la definición (3143) sin párrafo de entrada. (M)

### M4 · MAPE y sMAPE (3291–3481) · 691 palabras, 14 declarados, 11,8 medidos

- **N 3388–3389 y 3466–3477 · «el sMAPE… sigue penalizando más la subpredicción que la sobrepredicción».** El bloque Python que debería mostrarlo da
  $66.6667$ y $66.6667$ y el comentario concede que «aquí sí empatan; la asimetría… aparece al promediar sobre una distribución». La asimetría del sMAPE no se
  muestra en ninguna parte. (M)
- **P 3423, 3455 · la TRM se lee de `salidas/datos_series.json`**, un archivo que existe en el repositorio (`precalculo/salidas/`) pero no junto al capítulo ni en la página del curso; los capítulos 2 a 5 leen
  `trm_mensual_2015-01_2026-06.csv` (carpeta de trabajo o página del curso). El estudiante no puede ejecutar el «Fallo 2», que es la mitad del módulo. (M)
- **N 3369 · el MASE de la TRM ($0.6062$)** sale del simulador `mape-cero` (JSON), no del bloque, que calcula MAPE, mediana, máximo, MAE y RMSE. (M)
- **D 3317, 3323–3324 · MPE** se define y se explica en un párrafo y no vuelve a usarse (2 apariciones en la prosa, 0 en tablas o bloques). (M)
- **Lo que sí encaja · 3328–3350, el escenario de dos valores** (100 o 200 con probabilidad ½): una demostración que se hace a mano y que el bloque R verifica
  en tres líneas (25 / 37.5 / 50).

### M5 · MASE (3483–3644) · 485 palabras, 12 declarados, 7,7 medidos

- **P 3513–3514 y 3585 · se dice que $\text{MASE}<1$ significa «menos error… que el naïve estacional» y el primer ejemplo del módulo da al propio naïve
  estacional $2.4935$.** La aclaración («Los MASE de esta tabla son todos mayores que $1$, y no es una contradicción… leer el $1$ como frontera solo lo es
  a $h=1$», 4716–4721) está **cinco módulos después**, en el caso de la TRM. Quien lee el M5 con el objetivo «leer su valor sin dudar: $\text{MASE}<1$
  significa algo concreto» (3496) se queda con una regla que el propio ejemplo contradice. (M)
- **P/N 3520–3521 y tablas de M7–M10 · la escala $Q$ de «los orígenes» no se declara.** El M5 define $Q$ sobre el entrenamiento de la partición y fija el bloque en
  $28.5741$ (entrenamiento hasta 1958); las tablas del M7, M8 y M10 dan $\text{MASE}=0.621$ para un MAE de $14.29$, es decir, $Q=23.017$, que es la escala del **primer
  origen** (entrenamiento 1..72). Con la $Q$ del M5 el mismo MAE daría $0.500$ (`lector_cifras.out`, última sección). Ningún módulo dice cuál se usa en origen móvil;
  el ejercicio 1 sí la usa (la de los primeros 36 meses, 5208). (M)
- **D 3507–3512, 3563, 3619–3633 · RMSSE** se define, entra en una tabla y en el bloque Python y no vuelve a usarse (4 apariciones, todas en el M5). (M)
- **D 3543 · «Trampa real encontrada auditando este capítulo»:** el contenido (el MASE cambia según la clase del conjunto de prueba) es útil; la frase meta no
  añade nada para quien lee. (O)

### M6 · Partición temporal y fuga de información (3646–3852) · 862 palabras, 18 declarados, 12,8 medidos

- **D 3667–3669 · «el que menciona el syllabus del curso como conexión con la ciencia de datos»:** una remisión institucional sin contenido (aparece en
  3667 y en el M7, 3876; en ningún otro capítulo). (M)
- **P 3703–3710 y 3741 · «optimismo» con dos definiciones en el mismo módulo.** La columna de la tabla es $(\text{real}-k\text{-fold})/\text{real}$ ($+99\,\%$ para el
  polinomio); el texto del simulador de selección es $(\text{real}-\text{prometido})/\text{prometido}$ ($364\,\%$). Con la segunda definición el polinomio tendría $9\,447\,\%$;
  con la primera, la selección de 36 modelos tendría $78.5\,\%$. Y el M1 usa «optimismo» para el sesgo de los residuales que corrige el AIC (2954), un tercer uso. (M)
- **P/N 3684, 3703–3710, 3715–3719 · tres de los cinco modelos no se definen ni se calculan.** «Vecinos más cercanos» (1 y 3), «tendencia $+$ indicadoras de mes» y la
  columna «origen móvil» de la tabla no salen de ningún bloque (el bloque hace `rezagos` y `polinomio`, y solo el $k$-fold y el bloque final); el simulador los nombra «sobre los
  rezagos». Además la explicación («con una regresión sobre rezagos no ocurre: los rezagos ya contienen a los vecinos») valdría igual para los vecinos más cercanos
  **sobre los rezagos**, que muestran $+40$ y $+58\,\%$. (M/O)
- **P 3691–3692 y 8793–8810 · «se queda corto en la dirección segura»** (el $k$-fold promete $0.0476$ y lo real es $0.0391$: el procedimiento promete **más error**). «Corto»
  suena a subestimar; la pregunta 4 lo repite y su retro dice que «solo tres de los cinco» montajes muestran optimismo: la tabla muestra cuatro de cinco (8800). (M)
- **N 3731–3754 · «La otra fuga» no tiene ningún bloque.** Los 36 modelos, $16.20$, $75.21$, $364\,\%$ y $47.60$ viven solo en el JSON (simulador `seleccion-prueba`), y el
  módulo no dice **qué 24 meses** son la «validación» y cuáles el «bloque posterior» (el $43.18$ del *airline* coincide con el RMSE a 24 meses de 1959–60 del M1, pero no se dice). (M)
- **Lo que sí encaja · 3722–3726, el polinomio de grado 8** ($0.1351$ frente a $12.8984$, 95 veces): una sola cifra que se reproduce en R y en Python (el $k$-fold de Python
  da otra, y el comentario lo explica: «depende de la semilla»).
- **Cierra bien:** «El Módulo 7 lleva esta idea a su forma útil» (3760). (M)

### M7 · Validación de origen móvil (3854–4174) · 1 190 palabras, 18 declarados, 14,6 medidos

- **P 3956–4070 · el ciclo se presenta antes de poder usarse.** Etapa 4 pide cobertura al 80 y 95 % y Winkler (4045); etapa 5, `dm.test` y `varestimator = "bartlett"` (4063);
  etapa 2 dice que aceptar la referencia «en la TRM es lo correcto» (4025), que se muestra en el M10. El estudiante lo lee con esos términos sin presentar (`lector_terminos.out`
  §A). (M)
- **P 3999, 4025, 4053 · «vuelve a la etapa 2» / «se arregla volviendo al modelo»:** las cinco etapas no incluyen una de «ajustar el modelo» (la 2 es «Elegir la
  referencia»), así que el retorno no tiene destino. (M/O)
- **P 4067 · «elige por costo, simplicidad e interpretabilidad, que es lo que separa al SARIMA de `auto.arima`»:** la frase no se entiende (el M8 dice que son el mismo modelo). (O)
- **P/N 4073–4080 · la prosa contradice al bloque.** Dice que la columna $h=1$ tiene $71$ errores y la $h=12$ solo $60$; el bloque (4106–4107, con `initial = 71`) imprime
  $72\ldots61$; los $71$ y $60$ son los de `initial = 72`. Las cifras $18.9422$ y $18.7674$ no se imprimen en ningún bloque (el bloque da $18.7452$ para la versión sin filtrar). (M)
- **N 3926–3931 · tabla de ventanas:** MAE $14.29$, MASE $0.621$ y las cifras de la ventana deslizante (salvo $20.0956$) no salen del bloque; la $Q$ del MASE no se declara (ver M5). La
  introducción del simulador (3942–3946) da $41.74$ y $42.65$ del naïve estacional, que solo están en el JSON. (M)
- **D 3876 · «es lo que el syllabus del curso contrapone a la validación cruzada estándar»** (segunda mención). (M)
- **C · el primer bloque llega tras 1 190 palabras**, el máximo del capítulo (todos los módulos 1–11 ponen su bloque al final, después de la prosa y los simuladores que citan sus cifras); el
  M7 además tiene el ciclo (495 palabras), un aviso de 108 palabras y una nota de 80. (M)
- **Sin enlace al M8.** (M)
- **Lo que sí encaja · 4084–4087, «Dos maneras de promediar»:** concilia el 18.92 con el 16.81 del capítulo 5 (la desigualdad de Jensen) y lo dice: es el módulo que cierra una cuenta abierta.

### M8 · Backtesting y la prueba de Diebold–Mariano (4176–4375) · 782 palabras, 18 declarados, 9,3 medidos

- **P 4195–4204 · «ocho métodos» que el texto no nombra.** La tabla se genera por JS (8663) y el módulo no dice que cuatro son las referencias del M2, uno es el *airline* y tres (ETS sobre log,
  STL + ARIMA, `auto.arima`) vienen de los capítulos 4 y 5; en el capítulo 6 ninguno de esos tres se presenta (`lector_terminos.out` §A). (M)
- **P 4212–4216 · cobertura, Winkler y segundos antes de M9.** «Ordena por cobertura del 95 %… el SARIMA se desploma al quinto puesto» usa una columna que el M9 define en 4402. (M)
- **P 4254–4262 y 4682–4686, 4755–4758 · las marcas ✓ y ✗ no tienen leyenda** (tres tablas: la de M8 sin pie ni caption, las dos de M10 con un caption solo para lector de pantalla; el nivel $5\,\%$ no se nombra). (M)
- **P 4254, 4241–4243 contra el simulador · «% de orígenes que gana» y «el $45.9\,\%$ de los orígenes» frente a «orígenes con $d_i<0$ (gana el SARIMA)».** La tabla agrega los 12 horizontes por origen;
  el simulador cuenta un horizonte: contra `auto.arima`, $20$, $23$ y $23$ de $61$ ($33$, $38$, $38\,\%$). El estudiante lee $45.9\,\%$ en la introducción y $20$ de $61$ al primer clic. (M)
- **P 4269 · «a las cuatro referencias»** son naïve estacional, deriva, ETS y STL, mientras que el M2 llamó «los cuatro métodos de referencia» a media, naïve, naïve estacional y deriva. (M)
- **N/P 4215, 4279–4280 y pregunta 7 (8882) · «$118.61$ s frente a $0.44$ s… 270 veces» frente a la tabla que el estudiante ordena (110.94 y 0.42; 264 veces).** Ninguna de las dos
  cifras de la prosa está en el JSON. (M)
- **N 4271, 4257–4261 · el RMSE de la deriva a $h=12$ (20.34) y las tres filas restantes de la tabla de Diebold–Mariano** solo están en el JSON; el bloque R reproduce las filas del naïve
  estacional y la de ETS a $h=12$. (M)
- **N 4283–4288 · el aviso de `dm.test`** (varianza negativa, continúa con $h=1$) no se muestra: ningún bloque usa `varestimator` ni imprime el aviso. (M)
- **D/N 4340–4371 · la pestaña de Python calcula Diebold–Mariano sobre errores simulados** ($-2.3888$, $p=0.0201$), no sobre los datos del capítulo; las pestañas R y Python dejan de ser equivalentes
  y la lección del comentario («comparar dos RMSE por separado no aprovecha ese emparejamiento») no se muestra con ningún cálculo. (M)
- **Sin enlace al M9.** (M)

### M9 · Evaluar el intervalo: cobertura y Winkler (4377–4599) · 839 palabras, 16 declarados, 12,7 medidos

- **P 4434, 4449–4464 · «Qué hacen de verdad los ocho métodos» sobre una tabla de siete filas** (falta la deriva, que sí está en el JSON). La columna «Sesgo relativo $\overline e/\text{RMSE}$» se usa en la cabecera
  antes de definirse en la prosa (4469, con valor absoluto). (M)
- **C 4468–4476, 4478–4489, 4492–4497 · tres párrafos de 142, 121 y 102 palabras** con cinco a ocho cifras por frase; es el módulo con más cifras por cada 100 palabras de prosa (7,3; media del capítulo 5: 5,8; del 6: 3,7). (M)
- **P 4396–4398, 4492–4497 contra cap. 4 5581 · el 4 anticipó intervalos «demasiado estrechos»**; el 6 mide al *airline* con 98.4 % al 95 % («sobrestima su propia incertidumbre», 4480) y no concilia las dos cosas. (M)
- **N 4475 · «entre el 44 % y el 48 % en los doce»** (naïve estacional) solo está en el JSON; **N 4493–4495 · curtosis 5.05 y asimetría 0.756:** el bloque R no las calcula; el de Python imprime
  $5.0152$ y el comentario afirma «R da curtosis 5.0532», que no se imprime. (M)
- **P 4549, 4581 · TRM desde `salidas/datos_series.json`** (ver M4): los tres Shapiro y el bloque de colas gruesas no se pueden reproducir. (M)
- **N 4506–4546 y 4558–4595 · la pestaña de Python no evalúa cobertura:** solo hace Winkler de juguete y curtosis. La definición central del módulo (cobertura empírica por origen) existe solo en R. (M)
- **P 4405 · «FPP3 secc. 5.9»:** la sigla no se expande en el capítulo (el M12 cita el libro sin ella). (M)

### M10 · Tres casos, tres desenlaces (4601–4892) · 1 304 palabras, 20 declarados, 12,2 medidos

- **C/P 4623–4633 · el primer elemento después de dos frases es un simulador con tres series (AirPassengers, TRM, Nilo) que todavía no se han presentado** (71 palabras antes del simulador, el mínimo del capítulo): la
  lección («cambiar de serie cambia el ganador») se lee antes de los casos. (M)
- **N 4649–4663, 4670–4695, 4697–4703 · el caso de la TRM no tiene código.** La tabla de seis métodos por seis columnas, los 15 valores $p$ de Diebold–Mariano y la nota de la varianza negativa
  («negativa con el estimador por defecto y exactamente cero con el de Bartlett… `dm.test()` devuelve error») solo existen en el JSON; el único bloque R del módulo es el del Nilo, y ni
  la serie (138 meses desde 2015-01, $T_0=90$, primer origen 2022-06) ni el método de las 37 evaluaciones se describen en el módulo. (M)
- **P 4726–4729, 4776–4779 · la partición del Capítulo 4 coronaba, según el 6, a la deriva; el capítulo 4 coronaba al naïve** (ver Promesas, fila 9). Lo repiten la nota del simulador (8535) y la
  pregunta 8 (8906). El módulo cuyo titular es «la partición única corona al método que resulta ser el peor» (4724) descansa sobre una partición que el 4 no hizo. (M)
- **P 4738–4742 · «coincide con lo que el Capítulo 4 había concluido»**, cuando el modelo del escalón del 4 no participa en la comparación (Promesas, filas 5 y 10). (M/O)
- **P 4716–4721 · la aclaración de «MASE $>1$»** pertenece al M5 (ver arriba), y el simulador `tres-casos` dibuja la línea «MASE $=1$» (8561) sobre tres series, con los seis MASE de la TRM por encima. (M)
- **P 4833 · la pestaña de Python lee el Nilo de `salidas/datos_series.json`** cuando R usa `Nile` y el bloque de Python del M11 usa `get_rdataset("Nile")`. (M)
- **N 4793–4808 · el bloque corre cuatro métodos y la tabla de la partición única y del móvil trae cinco** (`auto.arima`, que coincide con el ARIMA(1,1,1) en la partición, 125.0452). (M)
- **C · 613 palabras el caso 2 y 484 el caso 3**, tres tablas de $p$ o de métricas, una tabla ordenable y un bloque de 99 líneas; el «Caso 1» son 80 palabras que resumen M7–M9. (M)
- **Lo que sí encaja · 4697–4703, «El hueco de la tabla no es un olvido»:** explica por qué la prueba no se calcula en lugar de rellenarla.

### M11 · Taller: auditar un análisis asistido por IA (4894–5052) · 533 palabras y una autoevaluación de 790, 16 declarados, 5,0 + 4,4 medidos

- **P (tiempo) 4913–4914 · «La semana 15 del curso es un taller de pronóstico asistido por IA, y su enunciado dice «cada paso verificado formalmente por el estudiante»»:** la semana 15 fue
  la del 9 al 15 de noviembre (la guía fecha en ella el avance y el informe); hoy es 1 de diciembre. La frase y la cita del enunciado hablan en presente de algo ya ocurrido. (M)
- **D/N 4919–4923, 4960–4966 · la historia de cómo se hizo el material.** «Los seis… son los seis que la construcción de este material encontró auditando su propio código», «Al construir este
  capítulo se escribieron a mano 22 cifras… 11 estaban mal», «se publica con las 260 cifras contrastadas… por un script (`precalculo/verifica_bloques_cap6.py`)»: ninguna de las tres cifras sale de
  nada que el estudiante vea, el script no está en la carpeta del estudiante, y la línea base del verificador, hoy, anuncia **434** cifras y confirma **415** en la salida real, con dos bloques de Python
  con cifras distintas (el del M1: $-0.4019$ frente a $-0.4021$, $43.1888$ frente a $43.1768$; el del M7: $18.9165$ frente a $18.9157$). La frase «las 260 cifras contrastadas» está obsoleta o no
  significa lo que dice. (M)
- **P 4926–4939 y 4941–4958 · el quiz va antes de la lista que lo contesta.** El estudiante marca seis de diez opciones (4926) y solo después lee la lista de verificación (4941), que es, en siete filas, la
  clave del quiz. (O)
- **P 4949–4955 · la lista tiene siete filas y el quiz seis fallos:** la fila «Que las cifras de los comentarios sean salida real» (4955, la que 4961 llama «la más importante») no es ninguno de los diez pasos. Y la numeración
  difiere: el bloque R (4987–5011) numera los fallos 1–6 (residual, AICc, ADF, MAPE, validación cruzada, MASE), el quiz marca los pasos 2, 3, 5, 6, 8 y 9 (`lector_quiz.out`). (M)
- **P/N 5001–5002 · el bloque no corre tal como está.** Con solo `library(forecast)`, `adf.test` no existe («could not find function»); el verificador del repo arranca la sesión con
  `library(tseries)` (`precalculo/verifica_bloques_cap6.py` 113), un preludio que el estudiante no ve (`lector_ejecutable.out`). (M)
- **P 4928–4929 contra 5001 · «Los diez pasos se ejecutan sin ningún error ni aviso»**, y el paso 3 envuelve `adf.test` en `suppressWarnings()`: sí avisa. (M)
- **N 4997–4998 · «el “mejor” global de la rejilla completa es un (1,2,2) con AICc 1264.6024»** solo está escrito como comentario; el bloque calcula $d=0,1,2$ con $(1,d,1)$, no la rejilla. (M)
- **D · cada fallo se cuenta tres veces dentro del módulo** (tabla 4949–4954, bloque, retro del quiz) y ya estaba en M1, M4, M5 y M6: 12.8984 está en 10 líneas del archivo, 3.2153 en 7, 1093 en 9 (`lector_repeticiones.out`). (M)
- **P · el «análisis asistido por IA» no se muestra.** Lo que se audita son diez líneas sueltas, no un informe ni un código de un asistente; el enunciado dice «Abajo hay un flujo de trabajo completo»
  (4928) y ese flujo es la lista de opciones. (O)
- **Lo que sí encaja · 4969–4975, «Lo que sí conviene delegar»:** da el criterio (andamiaje sí, decisiones que no dan error no) y cierra el módulo mirando al curso.

### M12 · El proyecto y cierre del curso (5054–5426) · 762 palabras (1 737 abiertas), 20 declarados, 15,7 + 17,7 medidos

- **P (tiempo) 5092, 5121–5123, 5422–5423 · presente y futuro sobre lo ya ocurrido.** «El proyecto pide elegir una serie real…», «Las fechas, las reglas y la rúbrica del proyecto están en la guía»,
  «El siguiente paso es el proyecto: una serie propia… y un informe que resista la lista de verificación del Módulo 11». El proyecto se entregó entre el 15 y el 21 de noviembre; la guía
  (`proyecto-pronostico-corte-iii.html` 3072–3078) sigue con la tabla de hitos en presente y la portada (`index.html` 538–606) con el calendario del proyecto, que su propio comentario manda
  retirar «al terminar la semana 16». (M)
- **D/P 5072–5088 · el cierre del curso es una tabla de los seis capítulos al principio y dos frases al final** (5422); el capítulo no tiene resumen de sus doce módulos: lo más parecido son el ciclo del M7 (a la
  mitad) y la lista del M11 (siete filas). (M)
- **C 5143–5403 · tres ejercicios con 142 líneas de R en las soluciones** y discusiones de 165, 202 y 260 palabras; solo R (no hay Python en ninguna solución). La discusión del ejercicio 3 introduce, en
  un solo párrafo de 260 palabras, $\hat\sigma$ a un paso frente al error real, la desviación de los cambios anuales por periodo y $\hat\theta=-0.874$. (M)
- **P 5292–5293 · «las razones peor/mejor casi coinciden ($99.86$ con MAPE, $99.81$ con MASE)»:** no dice qué razón (es media/*airline*, que se deduce de la tabla de 5279–5284); ningún bloque la calcula. (M)
- **P · la autoevaluación (5128–5139, 8723–8935) dice «Ocho preguntas sobre los doce módulos» y cubre ocho módulos (1, 4, 5, 6, 7, 8, 9, 10), en el orden 1, 5, 4, 6, 7, 9, 8, 10; no pregunta nada de M2, M3 ni M12 (el M11 tiene su propia autoevaluación).** En
  la pregunta 7 las 8 cifras del enunciado y de la correcta están en la prosa del M8 (`lector_quiz.out`); la opción correcta es la más larga en 4 de las 5 preguntas de opción única (1, 6, 7, 8). (M)
- **D 5102–5103 · la tercera exigencia repite palabra por palabra la etapa 1 del ciclo del M7 («el MASE por defecto; RMSE o MAE si el costo del error lo justifica; MAPE solo si la serie está lejos del
  cero», 23 palabras idénticas en 4003 y 5102), y la guía del proyecto lo dice otra vez (3574);** la segunda exigencia (5100–5101) repite la etapa 2 (4017, 4025). (M)
- **P · el ejercicio 1 dice que «la partición única corona al *airline* (RMSE 288.83)»;** el bloque (5189–5190) imprime la misma cifra para `auto.arima` ($288.8282$, el mismo modelo), sin comentarlo. (M)
- **Lo que sí encaja · las soluciones de los ejercicios 1 y 3:** explican con cifras que el bloque imprime, y el ejercicio 1 pasa de «el orden se invierte» a «el contraste no
  lo respalda» con las cifras a la vista; la guía del proyecto lo cita por su número.

---

## 3. Problemas transversales

### Lo que se usa antes de definirse (`lector_terminos.out` §A)

| Término | Primer uso en la prosa | Presentación | Qué se pierde |
|---|---|---|---|
| RMSE, MAE, MAPE, MASE | M1 2786–2851; M2 3025, 3045 | M3 3146; M4 3316; M5 3511 | las cuatro columnas de `accuracy()` y de la tabla de referencias llegan antes de saber qué miden |
| origen / origen móvil | M3 3180; M5 3519; M6 3684 | M7 3875–3880 | cinco usos antes de la definición; «corte» (M1) es lo mismo |
| fuga de información | M3 3219 | M6 3673 | analogía con la «métrica a posteriori» antes de saber qué es |
| cobertura, Winkler | M1 2828; M7 3987–4053; M8 4213 | M9 4402–4405 | ciclo y tabla de backtesting las usan antes |
| Diebold–Mariano, `dm.test`, `bartlett` | M7 4063 | M8 4224–4234, 4287 | etapa 5 del ciclo |
| ETS, STL + ARIMA, `auto.arima` | M1 2957; M7 4067; M8 4259 | no se presentan en el 6 (cap. 5 M11, cap. 4) | la tabla de ocho métodos se lee sin saber cuáles son nuevos |
| Jensen, Harvey–Leybourne–Newbold, FPP3, «Hyndman y Koehler (2006)» | M7 4086; M10 4674; M9 4405; M5 3501 | ninguna en el 6 (solo la referencia completa en M12 5410–5418) | nombres sin presentar |
| APE | M11 4952 | — (el M4 usa «$p_i$» en valor absoluto) | sigla nueva en la lista del M11 |

### Vocabulario y notación que cambian (`lector_terminos.out` §C–§D)

- **$n$ significa cuatro cosas:** tamaño del entrenamiento (M2 3010; M10 4726), tamaño de la prueba (M3 3145; M4 3316), longitud de toda la serie (M7 3880; M12, $n=72$ y $n=468$) y número de orígenes (M8 4228). (M)
- **«corte»** (M1, simulador y nota 2805) **frente a «origen»** (M3 en adelante) para el mismo objeto; «fecha de corte» en M12 5098 significa otra cosa (la fecha de descarga). (M)
- **«las cuatro referencias»** del M2 (media, naïve, naïve estacional, deriva) frente a las de M8 4269 (naïve estacional, deriva, ETS, STL). (M)
- **«optimismo»** con tres usos (M1 2954, el sesgo de los residuales; M6 tabla, un cociente; M6 3741, otro cociente). (M)
- **«Naive»/«naive»** (tablas del JSON, nota de `TABLAS_RANKING` 8686, ciclo 4021) frente a «naïve» (76 veces en la prosa). (M)
- **Notación respecto de 4 y 5:** coincide ($\hat y_{T+h\mid T}$, $e_{T+h}$ en M1 y cap. 4, $\hat\varepsilon_t$ para el residual, $\sigma_h^2$, $\psi_j$). El error de pronóstico cambia de índice (M1 $e_{T+h}$, M3 $e_i$, M7 $e_{T,j}$, M8 $e^{(1)}_i$): cuatro formas para la misma cosa, cada una definida donde se usa. (M)
- **Inglés sin traducir:** 11 glosas en cursiva entre paréntesis (todas con el término español delante), `backtesting` como préstamo (título del M8), el subtítulo en inglés de cada módulo (doce, como en los capítulos 4 y 5), `Training set`/`Test set` como nombres de fila de R, `shuffle` en la lista del M11. No hay inglés suelto en la prosa. (M)

### Dicho pero no mostrado (`lector_cifras.out`)

De los **67** grupos de cifras de la prosa y las tablas que se revisaron, **24 no salen de ningún bloque**: 20 viven solo en el JSON de los simuladores o de las tablas ordenables, 1 es una cuenta (la razón del M1, que la búsqueda por prefijo da por hallada) y 3 no están en ninguna parte
(el efecto de `biasadj` con MAE, la pareja 118.61 / 0.44 y la razón $99.86 / 99.81$). La escala $Q$ de M7–M10 se calculó aparte (ver M5). Por módulo, grupos sin código / revisados: M1 2/5, M2 1/2, M3 3/5, M4 1/5, M5 0/2, M6 3/6, M7 2/6, M8 5/9, M9 1/7, M10 5/8, M11 0/6, M12 1/6. Los casos
más serios para la comprensión: el caso de la TRM del M10 entero, los tres modelos del M6 y la selección de 36 modelos, las tres filas de la tabla de Diebold–Mariano del M8, la tabla de ventanas del M7 y la escala $Q$. (M)

**Bloques que el estudiante no puede ejecutar tal como están:** los cinco que leen `salidas/datos_series.json` (M4 R y Python, M9 R y Python, M10 Python) y el `adf.test` del M11. Los capítulos 2 a 5 leen la TRM de
`trm_mensual_2015-01_2026-06.csv`, que sí está publicado en `Htmls_Series/datos/`. (M)

**Pestañas R y Python no equivalentes:** M3 (la lognormal solo en Python), M4 (el sMAPE solo en Python), M8 (Diebold–Mariano real en R, simulado en Python), M9 (la cobertura solo en R), M11 (seis comprobaciones en R, una en
Python), M12 (solo R). (M)

### Repeticiones (D) (`lector_repeticiones.out`)

- **Verbatim, solo dos pasajes:** «si un error del doble de tamaño hace el doble de daño» (M3 3216; M7 4007) y la regla de la métrica (23 palabras en M7 4003 y M12 5102; la guía del proyecto lo repite, 3574). (M)
- **Por idea, mucho:** 12.8984 en 10 líneas, 2.4935 en 12, 3.2153 en 7, 1093 en 9, 18.92 en 18 líneas; «una sola partición no decide/no basta» en M1, M7, M10 y M12 (7 líneas). (M)
- **Tres listas del mismo procedimiento:** el ciclo del M7 (5 etapas), la lista del M11 (7 filas) y las seis exigencias del M12 (más la rúbrica de la guía), sin que ninguna diga que repite a las otras. (O)

### Introducciones de simulador (`lector_intros.out`)

976 palabras en los catorce simuladores (el capítulo 5: 1 000). Seis adelantan el resultado antes de mover nada: `sesgo-mape` (6 cifras: «el mínimo está en 100», «25 % frente a 50 %»), `residual-vs-error`, `error-por-horizonte`
y `diebold-mariano` (4 cifras cada uno), `seleccion-prueba` (3: «promete 16.20 y da 75.21… 364 %»), `fuga-cv`. La lectura que el estudiante hace al mover el deslizador ya está escrita encima. (O)

### Plegados y componentes

Un solo desarrollo plegado en todo el capítulo (el del M1, 248 palabras); el ciclo del M7 es el segundo componente de lectura en pestañas (495 palabras, de las que solo se ve el primer panel) y la tabla ordenable aparece dos veces (M8, M10). La derivación
del M1 funciona como lo que es: opcional y marcada. (M)

### Voz (`lector_terminos.out` §E)

Prosa expositiva casi toda impersonal. Segunda persona fuera de los simuladores y los ejercicios: el ciclo del M7 (32 formas: «Qué haces», «Qué te devuelve atrás», «Fijas…»), el aviso del M5 («Comprueba siempre que tu conjunto de
prueba…», 3549) y el M3 («con la que gana tu modelo», 3218). M12 usa imperativos en los enunciados de ejercicios (esperable). (M)

### Cierres

Ver §1: solo el M6 cierra con enlace al siguiente. Los módulos M4 y M5 anuncian al siguiente a mitad de módulo («el MASE del módulo siguiente», 3392; «promediarlo en el Módulo 7», 3520), y los demás no lo anuncian. (M)

---

## 4. Carga

Medida con la fórmula de minutos del capítulo 4 y 5 (palabras de prosa / 180 + 3 por simulador + 2 por bloque; un par R/Python cuenta como uno) y sobre el capítulo 5 actual con el mismo instrumento (`lector_carga.out`, `lector_carga_cap5.out`).

| Mód. | Palabras (cerr./abiertas) | Código (bloques/líneas) | Fórmulas bloque / línea | Simul. | Tablas | Ejerc. | Declarado | Medido cerrado | Medido abierto | + autoevaluación | Declarado / abierto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 842 / 842 (+248 plegadas) | 1 / 67 | 2 (+2) / 24 | 1 | 1 | 0 | 14 | 9,7 | 9,7 | — | 1,45 |
| M2 | 546 | 1 / 63 | 4 / 23 | 1 | 1 | 0 | 12 | 8,0 | 8,0 | — | 1,49 |
| M3 | 564 | 1 / 56 | 2 / 25 | 1 | 1 | 0 | 14 | 8,1 | 8,1 | — | 1,72 |
| M4 | 691 | 1 / 68 | 2 / 35 | 2 | 1 | 0 | 14 | 11,8 | 11,8 | — | 1,18 |
| M5 | 485 | 1 / 65 | 2 / 15 | 1 | 1 | 0 | 12 | 7,7 | 7,7 | — | 1,56 |
| M6 | 862 | 1 / 78 | 0 / 61 | 2 | 1 | 0 | 18 | 12,8 | 12,8 | — | 1,41 |
| M7 | 1 190 | 1 / 73 | 0 / 60 | 2 | 1 (+ciclo) | 0 | 18 | 14,6 | 14,6 | — | 1,23 |
| M8 | 782 | 1 / 73 | 1 / 71 | 1 | 1 (+ranking) | 0 | 18 | 9,3 | 9,3 | — | 1,93 |
| M9 | 839 | 1 / 88 | 2 / 89 | 2 | 1 | 0 | 16 | 12,7 | 12,7 | — | 1,26 |
| M10 | 1 304 | 1 / 99 | 0 / 110 | 1 | 3 (+ranking) | 0 | 20 | 12,2 | 12,2 | — | 1,63 |
| M11 | 533 | 1 / 64 | 0 / 21 | 0 | 1 | 0 | 16 | 5,0 | 5,0 | 4,4 | 3,23 |
| M12 | 762 / 1 737 | 3 / 142 | 0 / 79 | 0 | 1 | 3 | 20 | 4,2 | 15,7 | 17,7 | 1,28 |
| **Total** | 9 400 / 10 375 | 14 / 936 | 15 / 613 | 14 | 14 | 3 | **192** | 116,2 | **127,6** | 22,1 | 1,50 |
| *Cap. 5 (actual)* | 15 977 / 19 380 | 27 / 1 719 | 15 / 1 810 | 14 | 24 | 13 | 251 | 158,8 | 203,7 | 24,5 | 1,23 |

(M)

### Lectura

- **El capítulo 6 es el más ligero de los dos en prosa** (9 400 palabras frente a 15 977; 14 bloques frente a 27; 3,7 cifras por 100 palabras frente a 5,8) y el reparto entre módulos es más parejo que en el 5 (de 7,7 a 14,6 minutos de lectura cerrada en
  los módulos 1–10; en el 5 va de 9,2 a 22,6). No hay un módulo que desborde como el M2 y el M3 del 5. (M)
- **Los minutos declarados no son lo medido.** El capítulo 5 actual declara lo que mide (razón declarado/abierto entre 0,97 y 1,04 en los módulos 1–11). El 6 declara 192 y mide 127,6: declara entre 1,18 y 1,93 veces lo medido en los módulos 1–10,
  3,23 veces en el M11 (5,0 de prosa; 9,4 con el quiz) y 1,28 veces en el M12 (15,7; 33,4 con el quiz). Un estudiante que lee a 180 palabras por minuto acaba cada módulo, de M1 a M10, en dos tercios del tiempo declarado. (M)
- **El M12 declara 20 min y mide 33,4 solo de lectura** (recorrido, guía, nota, 17,7 de autoevaluación y 15,7 de ejercicios con la solución abierta); hacer los tres ejercicios (142 líneas de R) cuesta más que leerlos. El M11 declara 16 y mide 9,4. (M)
- **Dónde se concentra el esfuerzo de lectura, pese a todo:** M9 (7,3 cifras por 100 palabras, tres párrafos de 102–142 palabras), M10 (1 304 palabras, 82 cifras en la prosa, tres casos y cuatro tablas con números) y M8 (5,5 cifras por 100 palabras, la tabla de 8 × 8). La herramienta
  cuenta cada celda de tabla como una palabra y no pesa la densidad numérica, así que estos tres módulos son más pesados de lo que sus 9–13 minutos sugieren. (O)
- **Qué se desbalancea:** la práctica (0 ejercicios en 11 módulos, 3 en el último, 177 líneas de R de solución), el M7 (el primer bloque llega tras 1 190 palabras y el ciclo duplica el módulo) y el M10 (tres casos con dos de ellos sin código). (M)

### Dónde partiría o movería (sin renumerar; de mayor a menor rendimiento)

1. Mover la aclaración de «MASE $>1$» (4716–4721) al M5 y declarar en el M5 qué $Q$ se usa en origen móvil; corregir 3513–3514 («es mejor que el naïve estacional» solo a $h=1$). Bajo coste, quita el problema de comprensión más repetido.
2. Presentar RMSE/MAE/MAPE/MASE como nombres en el M1–M2 con una remisión («se definen en los módulos 3 a 5») o reordenar para que las definiciones precedan a las tablas del M2, y definir «origen» en el M3 con una frase (el M7 lo formaliza).
3. Sacar el ciclo «El protocolo completo» del M7 y ponerlo en el M12 (donde ya están las seis exigencias), después de M8 y M9; o enunciarlo al final del M9.
4. Dar al caso de la TRM del M10 un bloque (y la serie: una línea de procedencia) o partir el M10 en tres (uno por caso) con el simulador al final de cada caso.
5. Corregir las dos atribuciones al capítulo 4 (deriva y «tendencia lineal») o añadir el escalón al caso del Nilo, que es la promesa del capítulo 4.
6. Poner un ejercicio por módulo (como en el 5 actual) y dejar en el M12 la guía, la autoevaluación y la lectura.
7. Retirar del M11 y del M12 los presentes y futuros sobre semanas y entregas, y la historia del material (22, 11, 260).

---

## 5. Empalme con el capítulo 5, con la guía y con la portada

### Lo que el 6 toma del 5

El empalme de apertura funciona: el M1 (2752–2756) recoge el abanico del 5 y declara la pregunta («este capítulo entero es esa pregunta»). Las promesas del puente del 5 se cumplen (§1, fila 1). Lo que el 6 da por sabido del 5 y sí está: el *airline* y su cuarto puesto (cap. 5 7060),
el 16.81 de 61 orígenes (7117), la inicialización difusa de statsmodels (3633, 5509), la rejilla de 36 modelos con $d=D=1$ (5582), el abanico escalonado y el mapa mes × año. Lo que da por sabido y está en otros capítulos: ETS (cap. 5 M11), `auto.arima` (cap. 4) y Shapiro (cap. 3–4); y
**`biasadj` se retoma sin mostrar nada** (§1, fila 2). La nota del 5 («eso es del Capítulo 6») queda cumplida en el texto y no en un cálculo. (M)

### Lo que 2 a 4 prometen al 6

Cumplidas: origen móvil (cap. 2 5097), normalidad de los intervalos (cap. 3 6240), evaluación honesta que «te devuelve atrás» (cap. 4 3322), significación con más de un origen (cap. 4 5202), cobertura del naïve (cap. 4 6085). **No cumplidas:** el modelo del escalón del Nilo fuera de muestra (cap. 4 5880), `lh` por origen móvil (cap. 3 7228) y la advertencia de intervalos «estrechos» (cap. 4 5581), que el 6 contradice sin decirlo. (M)

### La guía del proyecto

Las remisiones de la guía al 6 (6.1, 6.3 a 6.5, 6.6, 6.7, 6.8, 6.9, 6.11, 6.12, con el ejercicio 1) se cumplen en el destino, y el M12 remite a la guía con el nombre correcto del archivo (`proyecto-pronostico-corte-iii.html`). Las **seis exigencias del M12** coinciden con el enunciado de la guía (4055). **Tiempo:** la guía mantiene la tabla de hitos con sus
fechas (27 oct, 3, 10 y 15 nov, exposición del 16 al 21) y habla del proyecto en presente; el M12 hace lo mismo (§2). (M)

### La tarjeta de la portada (`index.html` 776–797)

«Semanas 12–16 · Capítulo 6 · Módulo IV», «12 módulos · 14 simuladores» (cierto: 14). La descripción cita el residual, las referencias, las cuatro métricas, la fuga, el origen móvil, el *backtesting* con Diebold–Mariano, la cobertura y el taller de auditoría; **omite los tres casos (M10) y el proyecto y cierre (M12)**, es decir, los dos módulos
que más pesan en palabras y en práctica. El calendario del proyecto sigue en la portada. (M)

---

## 6. Lo que funciona (no romper al revisar)

- **El arranque del M1** (2752–2756, 2776–2781): une el capítulo con el 4 y el 5, nombra el error más común (`accuracy(fit)` y su fila `Training set`) y lo hace medible.
- **Una caja «Objetivo» por módulo** (12 de 12) y una estructura estable («definición, demostración medida, simulador, tabla, bloque»): el lector sabe qué esperar.
- **Las demostraciones mínimas:** el escenario de dos valores del MAPE (3328–3350), la lognormal del M3, el polinomio de grado 8 del M6, el aviso `initial` frente a `window` del M7 (4073–4080, con el origen del desfase en el bloque).
- **Los casos que no ganan** (M10): el naïve que nadie vence, el hueco de la tabla que se explica en lugar de rellenarse, y el Nilo donde el orden se invierte.
- **Los comentarios de los bloques que declaran su límite** (M1 2907–2912, M6 3844–3848, M7 4168–4170, M9 4593–4595, M10 4882–4884): hacen que el estudiante vea qué es modelo y qué es entorno.
- **Las 31 remisiones internas de la prosa se cumplen** y las que apuntan hacia delante están rotuladas con su módulo.
- **El M12 como puente al trabajo real:** las seis exigencias coinciden con la guía y el ejercicio 1 se cita desde ella.

---

## 7. Los diez problemas que más dañan la comprensión (orden de daño)

1. **P (M) · Lo que el 6 atribuye al capítulo 4 sobre el Nilo no está en el 4, y la duda que el 4 dejó para el 6 queda sin contestar.** La deriva (122.28) «coronada» por la partición del 4, la «tendencia lineal» y la coincidencia con el escalón (M10 4726–4742, 4776–4779; simulador 8535; pregunta 8906) frente a la tabla del 4 (5186–5199) y su promesa (5880).
2. **P (M) · El protocolo y las tablas usan términos antes de presentarlos:** RMSE/MAE/MAPE/MASE en M1–M2, «origen» desde el M3, cobertura/Winkler/`dm.test`/`bartlett` en el ciclo del M7 y en la tabla del M8; el resumen está a la mitad del capítulo y no hay uno al final.
3. **P (M) · El MASE se enseña con una regla que su primer ejemplo contradice y con una escala que no se declara:** $\text{MASE}<1$ frente a $2.4935$ (M5), aclaración cinco módulos después (M10 4717), y $Q=23.017$ en M7–M10 frente a $28.5741$ del M5 (0.621 frente a 0.500).
4. **N (M) · Cifras que el estudiante no puede reproducir:** 24 de 67 grupos sin código; el caso de la TRM entero (M10), tres de cinco modelos del M6, la selección de 36 modelos, la tabla de ventanas y de Diebold–Mariano.
5. **P (M) · Dos cifras o dos definiciones para lo mismo:** 118.61 / 0.44 / 270 (prosa y quiz) frente a 110.94 / 0.42 (tabla); 71 y 60 errores frente a 72 y 61; «optimismo» con tres usos y dos cocientes; 1.86 frente a 4.888 en el M1; «solo tres de los cinco» frente a cuatro; «ocho métodos» frente a siete filas; 45.9 % frente a 20 de 61.
6. **P (M) · Bloques que no se pueden ejecutar o que no son equivalentes:** cinco leen `salidas/datos_series.json`, `adf.test` sin `tseries`, Diebold–Mariano simulado en Python, cobertura solo en R, lognormal solo en Python.
7. **P (M) · Tiempo verbal de lo ya ocurrido:** «La semana 15 del curso es un taller…» (M11 4913), «El proyecto pide…» y «El siguiente paso es el proyecto» (M12 5092, 5422), la guía con sus hitos, la portada con el calendario, y «las 260 cifras contrastadas» (4965) frente a las 434 que el verificador anuncia hoy.
8. **C (M) · Práctica y minutos:** 0 ejercicios en M1–M11 frente a 3 en el M12; el M12 declara 20 min y mide 33,4 de lectura; la autoevaluación cubre 8 de 12 módulos, fuera de orden, con la correcta más larga en 4 de 5 preguntas de opción única; los minutos declarados son 1,5 veces lo medido (el 5 declara lo medido).
9. **D (M/O) · Repetición del mismo núcleo:** 12.8984 en 10 líneas, 3.2153 en 7, 1093 en 9; el M11 re-cuenta lo ya contado; menciones al *syllabus* (3667, 3876) y a la construcción del material (3543, 4919–4923, 4963); MPE y RMSSE sin uso posterior.
10. **P (O) · El M10 y el M11 no cumplen del todo su papel de cierre:** el M10 abre con un simulador de tres series no presentadas y concentra tres casos (1 304 palabras, dos sin código); el M11 no muestra el «análisis asistido por IA» que dice auditar (diez opciones sueltas, el quiz antes de la lista) y el curso termina en una línea («Con esto termina el material», 5422).

---

## 8. Lo que no se pudo comprobar

- **Nada se renderizó ni se ejecutó en el navegador:** no se vio ningún simulador ni ninguna tabla ordenable; lo que se dice de ellos es lo que genera su JS y el JSON. Tampoco se comprobó si «Marca la casilla para saltar solo a los 10 orígenes» o las pestañas funcionan.
- **Los bloques de código no se reejecutaron** (salvo el `adf.test`). Las discrepancias de cifras entre bloque y comentario (M1 Python, M7 Python) son las de la línea base del verificador que dejó el encargo, obtenida en este entorno; no se sabe si el estudiante, con otra versión de `statsmodels`, ve las del comentario.
- **No se recalcularon las cifras del JSON ni las de las pruebas** (Diebold–Mariano, Winkler, cobertura): se contrastaron entre sí, con la prosa y con los bloques, no con un recálculo independiente. La $Q=23.017$ y los cocientes de «optimismo» sí se calcularon a partir del JSON.
- **El capítulo 5 se leyó solo en los sitios que remiten al 6 o que el 6 cita**, y el capítulo 4 solo en la comparación del Nilo y en las promesas al 6; no se releyeron enteros.
- **Los minutos son los de la fórmula** (180 palabras por minuto, 3 por simulador, 2 por bloque), no tiempos de estudiantes; no pesan la densidad numérica de las tablas ni el tiempo de ejecutar un ejercicio.
- **Fuentes, citas literales y corrección técnica** quedan fuera de esta lente (se anotaron la aritmética del M1 y las definiciones de «optimismo» solo porque son medibles y afectan a la comprensión).
