# Capítulo 6 · Afirmaciones que exigen fuente (diagnóstico, 2026-12-01)

Archivo leído: `Htmls_Series/capitulo-6-pronostico-evaluacion.html` (8 936 líneas, worktree en `c537b0a`): los doce módulos (`<template id="module-N">`), el pie, los
metadatos del JS (`DATOS_CAP6`, `SERIES_CAP6`) y sus comentarios que atribuyen algo, las tablas ordenables (`TABLAS_RANKING['backtest']` y `['nilo']`), las notas de los
simuladores, `AUTOEVALUACIONES['auditoria']` (10 pasos, 6 fallos), `AUTOEVALUACIONES['cap6']` (8 preguntas), los tres ejercicios, el taller y las lecturas.
Inventario completo, una fila por afirmación: `bibliografia/contraste/cap6_inventario.tsv` (273 filas, mismas columnas que el del capítulo 5; `hallado` y `r4` vacíos por encargo).
No se inventariaron las cifras que calcula R ni las derivaciones que el capítulo muestra paso a paso (propias); sí las frases que las enmarcan, y se anota `[SIN GENERADOR]`
donde una cifra está tecleada sin salir de R. El capítulo no tiene ningún `data-afirma` ni `cite.cita` (0 ocurrencias) ni los marcadores `PIE-REFERENCIAS`: el pie
está tecleado a mano (la sección 0 de `ensamblado/ensambla_cap6.py` impide que herede las citas del capítulo 5). **El capítulo se ensambla** desde `ensamblado/cap6/`
(`templates_*.html`, `chapter.js`): las líneas del TSV son las del HTML final. Lo repetido va en filas con `[REPITE c6-…]`; lo ya registrado en los capítulos 1 a 5, con `[= cN-…]`
(todo id citado existe: `diag/fuentes_valida.out`).

## Recuentos

| tipo | alta | media | baja | total |
|---|---:|---:|---:|---:|
| definicion | 20 | 2 | 0 | 22 |
| resultado | 42 | 35 | 11 | 88 |
| regla | 38 | 39 | 9 | 86 |
| dato | 5 | 13 | 18 | 36 |
| atribucion | 16 | 13 | 8 | 37 |
| historica | 0 | 2 | 2 | 4 |
| **total** | **121** | **104** | **48** | **273** |

Por módulo: pie, metadatos y comentarios del JS 14 (pie 4, JSON de datos 8, comentarios del JS 2) · M1 27 · M2 18 · M3 15 · M4 20 · M5 15 · M6 17 · M7 25 · M8 16 · M9 20 ·
M10 25 (prosa 23, notas de los simuladores 2) · M11 21 (taller y lista de verificación 18, retros de la auditoría 3) · M12 40 (recorrido y exigencias del informe 7, uso de IA y guía 3,
ejercicios 12, lecturas 8, autoevaluación 10). Filas de atribución a personas, obras o documentos (`atribucion` + `historica`): M0 10, M12 13, M11 4, M4 3, M8 3, el resto 0-2.

Estado de la búsqueda (clasificación del inventariante a partir de lo que dice `donde_buscar`, por `python3 diagnostico/cap6/diag/fuentes_cuenta.py`; precedencia de arriba abajo:
discrepa o error, matiz o tensión, no comprobable, no hallada, sin generador, parcial, respaldada, propia; una fila que solo repite hereda el estado de la repetida):

| estado | alta | media | baja | total |
|---|---:|---:|---:|---:|
| respaldada en lo leído | 33 | 28 | 9 | 70 |
| parcial | 7 | 17 | 3 | 27 |
| con matiz o tensión | 35 | 16 | 5 | 56 |
| discrepa o error | 6 | 2 | 0 | 8 |
| no hallada en lo leído | 22 | 19 | 3 | 44 |
| no comprobable aquí (obra sin texto en disco) | 13 | 4 | 2 | 19 |
| sin generador (norma 1) | 2 | 2 | 0 | 4 |
| propia o sin fuente necesaria | 3 | 16 | 26 | 45 |

«Respaldada» = un pasaje leído respalda la afirmación; según la norma lo verifica alguien que no la redactó. Etiquetas de `donde_buscar`: `[ERROR]` 8 filas (5 hallazgos distintos), `[CON-MATIZ]` 42,
`[TENSIÓN]` 13 (casi todas internas: el capítulo se contradice), `[NO HALLADO]` 55, `[PARCIAL]` 36, `[NO COMPROBABLE]` 23, `[SIN GENERADOR]` 7, `[EJEMPLAR]` 2; 64 filas llevan `[= cN-…]`.
Las rutas son `ruta:línea` bajo `bibliografia/_local/` (`texto/<clave>/pNNNN.txt` es el archivo de página e «impr.» la página impresa; `web/…` es FPP3 o una ayuda de R).
Lo que dicen las ayudas de `forecast` que no están en `_local/web/` (`accuracy`, `tsCV`, `dm.test`, `meanf`) se leyó **ejecutándolas**, con su código: `diag/fuentes_comprobaciones_r.R`
y `diag/fuentes_comprobaciones_dm_trm.R`; sklearn 1.7.2 y statsmodels 0.14.6, en `diag/fuentes_comprobaciones_sklearn.py` y `…_statsmodels.py`.

Qué había en la caché y qué se leyó (todo en esta sesión): FPP3 §5.2, §5.3, §5.4, §5.5, §5.6, §5.8, §5.9, §5.10 y §5.12 (`toolbox.txt`), §9.1, §9.5, §9.6 y §9.10 (`arima.txt:79, :265-266, :404, :887-891`) y
la línea de `advanced.txt:394` (NNETAR); **Cryer y Chan, capítulo 9** (§9.1, §9.4, §9.8: pp. 191, 203-204, 210-211; `p0201`, `p0213`-`p0214`, `p0220`-`p0221`) y p. 44 (`p0054`);
**Shumway y Stoffer 3.ª ed.** §2.2 (impr. 52), §3.5 (impr. 108) y §3.7 (impr. 141-143); **Hyndman y Khandakar (2008)**, pp. 7-12; las ayudas de R `AirPassengers`, `Nile`, `co2`, `USAccDeaths`, `naive`/`rwf`/`snaive`, `adf.test`,
`poly`, `meanf`, `accuracy`, `tsCV`, `dm.test`; el **sílabo** (`Syllabus/20948_Syllabus_Series_de_Tiempo_2026-II.docx` y el borrador `6_Series_de_Tiempo_2026-II.docx`, fuera del repo) y `PLAN_Material_Series_de_Tiempo.md`;
y los registros de los capítulos 1 a 5 para reutilizar ids. No se leyó Hamilton (su capítulo de pronóstico no se usó), ni Cryer fuera del capítulo 9, ni las secciones de FPP3 que el capítulo no usa.
La línea base de bloques (`diagnostico/cap6/comprobaciones/linea_base_bloques.out`, ya en el árbol) solo se usó para contrastar una cifra del M11.

## Lo que más pesa (ordenado por daño al estudiante)

1. **La regla para elegir la métrica «por el costo del error»** — `c6-m3-12` (M3), `c6-m7-11` (ciclo del M7), `c6-m5-13`, `c6-m12-04` (exigencia del informe del proyecto) y `c6-m3-11`. «Si un error del doble de tamaño hace el doble de daño, MAE;
   si hace más del doble, RMSE» y «el MASE por defecto» son el criterio que el estudiante aplica en el proyecto y en el quiz. [NO HALLADO]: FPP3 §5.8 (`toolbox.txt:747`) solo da razones de uso (el MAE se entiende y se calcula con facilidad; el RMSE
   se usa mucho y se interpreta peor) y §5.9 (`:929`) dice que MASE o RMSSE «suelen ser preferibles» como medidas sin escala; ninguna fuente leída trata la función de pérdida como criterio. Falta una obra sobre pronóstico puntual y función de pérdida.
2. **El M6 entero descansa sobre una tesis sin fuente y contradice al sílabo** — `c6-m6-01`, `c6-m6-06`, `c6-m6-07`, `c6-m6-08`, `c6-m6-14`, `c6-m0-11` (JSON). «La validación cruzada aleatoria miente solo cuando el modelo interpola en el tiempo» sale de cinco
   montajes de R; ninguna fuente leída la afirma (FPP3 §5.10, `toolbox.txt:931-1010`, no trata la validación aleatoria; el registro del capítulo 2 ya lo marcó con matiz: `c2-m9-12`). El módulo la presenta como refutación de «la afirmación de manual» (`c6-m6-06`),
   pero esa afirmación («sobrestima el desempeño del modelo») está **en el sílabo del propio curso** (Módulo IV, «Conexión con ciencia de datos»): el capítulo contradice, sin decirlo, el documento institucional. «La solución estándar son tres conjuntos» (`c6-m6-14`):
   FPP3 enseña dos (`toolbox.txt:696`). Y la autoevaluación dice «solo tres de los cinco montajes muestran optimismo» (`c6-m12-33`) cuando la tabla del módulo da cuatro de cinco con optimismo positivo.
3. **TimeSeriesSplit de sklearn mal descrito, en el código y en un distractor del quiz** — `c6-m6-15`, `c6-m12-34`. [ERROR] comprobado con scikit-learn 1.7.2 (`diag/fuentes_comprobaciones_sklearn.out`): en `TimeSeriesSplit` crece el **entrenamiento**;
   la prueba tiene tamaño fijo (24 con n = 144 por defecto) y `test_size` la fija en h. El capítulo dice que la ventana de prueba crece y que no fija el horizonte, y el quiz usa esa frase para descartar la opción: el estudiante que acierta aprende algo falso.
4. **El «hueco» de Diebold–Mariano sobre la TRM, explicado al revés** — `c6-m10-10`, `c6-m10-11`, `c6-m10-12`. [ERROR] comprobado ejecutando `forecast::dm.test` (`diag/fuentes_comprobaciones_dm_trm.out`): a h = 12 con m = 12 el naïve estacional y el naïve dan **el mismo pronóstico**
   (ambos y_T), la diferencia de pérdidas es cero en los 37 orígenes y la varianza es exactamente 0 con los dos estimadores (no «negativa» con el de defecto); `dm.test` avisa, reintenta con h = 1 y para con error. La lección general («con pocos orígenes y horizontes largos
   DM se queda sin datos») no es la causa. Relacionado: «auto.arima es el mismo modelo con otro nombre» (`c6-m8-09`, `c6-m8-11`, `c6-m10-03`, `c6-m10-19`) [SIN GENERADOR]: el generador no guarda el orden que elige en cada origen.
5. **Las atribuciones al sílabo y a la semana 15** — `c6-m11-01`, `c6-m6-03`, `c6-m7-02`, `c6-m12-08`. La frase entrecomillada «cada paso verificado formalmente por el estudiante» está en el borrador `6_Series_de_Tiempo_2026-II.docx` (29 de julio) y **no** en el sílabo vigente
   (`20948_…2026-II.docx`, 7 de septiembre), cuya semana 15 reúne la validación temporal (backtesting y origen móvil) y el uso de asistentes de IA con verificación crítica, más el Taller 5. El capítulo dice también que el uso de la IA «está permitido»;
   el sílabo pide además «uso responsable y citado». Hay que decidir qué texto rige y citarlo (ninguno es obra de la biblioteca: [NO COMPROBABLE] desde `bibliografia/`).
6. **Diebold–Mariano, Harvey–Leybourne–Newbold y Hyndman–Koehler: el núcleo teórico del capítulo no tiene texto en disco** — `c6-m8-04`, `c6-m8-05`, `c6-m8-15`, `c6-m5-01`, `c6-m12-26` a `c6-m12-29`. Los tres artículos tienen alta en la biblioteca y ninguno tiene texto en la caché: [NO COMPROBABLE].
   Se respaldan en segunda mano: la ayuda y el código de `dm.test` (ejecutados) confirman H0 de igual exactitud, d = |e₁|^p − |e₂|^p, varianza con autocovarianzas hasta h − 1, la corrección HLN y los datos bibliográficos; FPP3 §5.8 y §5.12 (`toolbox.txt:759, :1131`)
   atribuyen a H&K el MASE y la recomendación de no usar el sMAPE. Pero «es el artículo que… argumenta contra el MAPE» (`c6-m12-27`) [PARCIAL]: FPP3 solo atribuye a H&K lo del sMAPE (`:755`). Las Lecturas dan el artículo de HLN sin revista ni volumen.
7. **Las Lecturas: §5.8 de FPP3 no trata los métodos de referencia, y §3.5 de Shumway no es el pronóstico ARIMA** — `c6-m12-23` [ERROR], `c6-m12-30`. Los métodos de referencia están en §5.2 (`toolbox.txt:127`); §5.8 es la exactitud del pronóstico puntual (`:690`). En la 3.ª ed. de Shumway, §3.5
   «Forecasting» supone un proceso estacionario con parámetros conocidos (`texto/shumway2011time/p0121.txt:40-45`, impr. 108) y el pronóstico de ARIMA está en §3.7 (`p0155.txt:3-13`, impr. 142); la 4.ª, la que se cita, no se puede leer (`c4-m10-77`).
8. **Cifras tecleadas sin generador (norma 1)** — `c6-m1-21` [ERROR]: «con k = 20 y n = 60 vale 1.5»; (1 + k/n)/(1 − k/n) vale **2.0** (`diag/fuentes_comprobaciones_r.out`). `c6-m11-10` y `c6-m11-11`: «22 cifras a mano, 11 mal» no tiene registro, y «las 260 cifras
   contrastadas» no sale del verificador, que en la línea base cuenta 434 cifras anunciadas, 415 en la salida real, 19 sin aparecer y termina con código 1. La prosa de `c6-m7-22` dice 71 y 60 errores por columna de `tsCV`; la salida del bloque, 72 y 61.
9. **El MAPE y el sMAPE: lo que FPP3 sostiene y lo que el capítulo añade** — `c6-m4-01`, `c6-m4-09`, `c6-m4-05`, `c6-m4-12`, `c6-m4-20`. FPP3 §5.8 respalda que el MAPE falla con ceros y que pesa más los errores negativos (`toolbox.txt:751-753`) y que H&K recomiendan no usar el sMAPE (`:755`).
   No respaldan: «la métrica más usada de la industria y la que más decisiones equivocadas ha producido» [NO HALLADO]; que el equipo evaluado por MAPE «aprende a subpronosticar»; que el sMAPE «penaliza más la subpredicción» (el propio bloque Python muestra un empate, `c6-m4-20`);
   la forma del sMAPE (el capítulo usa |y| + |ŷ|; FPP3, sin valores absolutos, puede ser negativo, así que la cota de 200 % es de la versión del capítulo).
10. **El MASE: la lectura «menor que 1» y el 38 %** — `c6-m5-06`, `c6-m10-01`, `c6-m10-13` a `c6-m10-15`. FPP3 (`toolbox.txt:761`) da la lectura solo para la forma no estacional (naïve de un paso); el capítulo la extiende al estacional («prediciendo un paso dentro del pasado»)
    y en el M10 dice que el SARIMA «comete un 38 % menos de error que el naïve estacional» cuando unas líneas más abajo explica que el MASE compara con el error del entrenamiento, no con el del pronóstico del naïve. La trampa de `accuracy()` (`c6-m5-10`) sí está respaldada por el código ejecutado:
    decide la escala con `frequency(x)` del conjunto de prueba; la ayuda solo dice que por defecto se escala con el naïve estacional en series estacionales.
11. **Cobertura y colas** — `c6-m9-01`, `c6-m7-19`, `c6-m9-16`, `c6-m9-09`. «Cobertura empírica» no está definida en ninguna fuente leída (FPP3 §5.9 solo da la expectativa de un cuantil, `toolbox.txt:857`); la regla del ciclo («el 80 % falla y el 95 % no: hay sesgo») no está en ninguna; y «con colas gruesas el 95 % es
    optimista» choca con el propio bloque Python (solo el 3.65 % de los residuos sale de ±1.96, menos del 5 %; el registro del capítulo 4 ya lo marcó, `c4-m9-25`). FPP3 ofrece el bootstrap como salida (`:499-541`), que el capítulo no menciona.
12. **El caso del Nilo: fechas, fuente y tramo** — `c6-m0-06`, `c6-m10-17`, `c6-m10-18`, `c6-m12-40`. `?Nile` da la serie como de Durbin y Koopman (2001) y cita a Cobb (1978) solo para un «cambio aparente cerca de 1898» (`web/rcoreteam2026r/Nile.txt:5-7, :19-20`); el JSON atribuye la serie a Cobb y el capítulo fecha el escalón en 1899.
    Y el M10 y el quiz dicen que la partición de veinte años «empezaba justo después del escalón de 1899», cuando la prueba son 1951-1970 (entrenamiento hasta 1950): las fechas del propio capítulo no cuadran.
13. **La derivación del M1 y el AICc** — `c6-m1-18`, `c6-m1-20`, `c6-m1-24`, `c6-m1-25`, `c6-m1-26`. «Un resultado clásico» sin obra; Cryer (pp. 203-204, `p0213.txt:43-47`, `p0214.txt:1-5`) da la varianza del error con parámetros de regresión estimados como γ₀[1 + 1/n + c(n, l)], que coincide con 1 + k/n con la tendencia coseno (k = 3)
    y no con la lineal (1 + 4/n con k = 2): depende del diseño y del plazo. «El AICc hace exactamente esta corrección» y el término 2k como «estimación del optimismo» no están en ninguna fuente leída (Shumway §2.2 lo da como estimador de la discrepancia de Kullback–Leibler). Respaldado: el AICc compara dentro de la misma clase y no entre ARIMA y ETS
    (FPP3 `arima.txt:887-891`), no por «anidados»; «ni con una red neuronal»: sin fuente.
14. **Todo lo que el taller dice de los asistentes de IA** — `c6-m11-02`, `c6-m11-09`, `c6-m11-12`, `c6-m11-13`, `c6-m11-03`. «Escriben código de series de tiempo razonable», «un asistente que escribe la salida junto a la llamada la está prediciendo», «es rápido y fiable en el andamiaje» y «falla donde falla un estudiante con prisa»: ninguna obra de la biblioteca trata
    modelos de lenguaje; el sílabo solo dice que fallan de forma característica en dos puntos. Y «los seis errores son los que la construcción de este material encontró» solo se contrasta con los registros de auditoría del repo.
15. **La tabla «Cuándo usarla» y las reglas de decisión sin fuente** — `c6-m5-12`, `c6-m7-06`, `c6-m7-21`, `c6-m9-05`, `c6-m9-12`: elegir por «costo, simplicidad e interpretabilidad» si DM no separa, «el intervalo óptimo es el más estrecho que todavía acierta» (FPP3 `toolbox.txt:878` relaciona Winkler con los cuantiles), «la ventana deslizante gana si hay cambio de régimen», ganador por «calibración» o por «costo total».

Lo que sí sostienen las fuentes y conviene citar en la ronda de fuentes (candidatas con su localizador, todas en el TSV):
las definiciones de los cuatro métodos de referencia (FPP3 `toolbox.txt:139, :147, :157, :167`) y su equivalencia con ARIMA (ayuda de `rwf`, `web/hyndman2026forecast/naive.txt:129-132`; FPP3 `arima.txt:79, :265-266`);
residuales frente a error de pronóstico (FPP3 `toolbox.txt:250-254, :694-704, :737-739`, `:986`); MAE, RMSE, MAPE, sMAPE y MASE/RMSSE (`:745-765`) y que minimizar el MAE da la mediana y el RMSE la media (`:747`; Cryer §9.8, `texto/cryer2008time/p0221.txt:3-12`, impr. 211, con el logaritmo como ejemplo);
la mediana al retrotransformar y la media con ajuste (FPP3 `:609-611`, `naive.txt:97-102`, Cryer `p0220.txt:16-48`); el puntaje de Winkler y el cuantil/pinball (`:846-880`); la validación cruzada de series de tiempo y su nombre «origen móvil» (`:931-1010`);
las desviaciones de los cuatro métodos de referencia en la Tabla 5.2 (`:455-460`) y los multiplicadores de la Tabla 5.1 (`:418-433`); que el AICc no compara entre órdenes de diferenciación ni entre clases (`arima.txt:404, :887-891`);
el aviso de `dm.test` con varianza no positiva y la opción de Bartlett (ayuda y código ejecutados); que el MASE de `accuracy()` depende de `frequency(x)` (código ejecutado); que hay pocos errores fuera de muestra para concluir y que un criterio penalizado suele ser mejor (Hyndman y Khandakar 2008, `texto/hyndman2008automatic/p0007.txt:46-49`, `p0008.txt:1-6`);
el efecto de un espacio de modelos mayor (H&K, `p0012.txt:15-24`) para el caso de la TRM.

## Atribuciones que el capítulo hace hoy sin cita

- **Hyndman y Koehler (2006)** (MASE, «propusieron»; Lecturas), **Diebold–Mariano** (nombre de la prueba, «responde exactamente a eso», «diseñado para errores autocorrelacionados»), **Harvey–Leybourne–Newbold** (corrección de muestra pequeña, en comentarios de código y en prosa): ninguno con cita en el texto; solo las Lecturas los dan.
- **Winkler** (el puntaje, «FPP3 secc. 5.9» sin año ni autor; FPP3 lo atribuye a Winkler 1972), **sMAPE** (FPP3 lo atribuye a Armstrong 1978 y a su uso en la competencia M3), **MASE/RMSSE** sin obra en prosa, **MPE** sin fórmula en ninguna fuente leída.
- **Rolling-origin / time series cross-validation / backtesting / fuga de información (data leakage)**: términos presentados como vocabulario del curso; solo FPP3 §5.10 nombra el origen móvil. «Backtesting» y «fuga» solo están en el sílabo o en ninguna parte.
- **El sílabo del curso** (tres veces: `c6-m6-03`, `c6-m7-02`, `c6-m11-01`) y **«la afirmación de manual»** (`c6-m6-06`).
- **Box–Jenkins** (ciclo: `c6-m11-19` en la autoevaluación del taller y `c6-m12-02` en el recorrido del M12), **STL**, **Box–Cox**, **Ljung–Box**, **Shapiro–Wilk** y **Jensen**: nombrados sin autor ni año. STL tiene texto en la caché (`texto/cleveland1990stl`); Ljung–Box lo respaldan Cryer (pp. 183-184) y FPP3 §5.4 (`toolbox.txt:357-363`); Jensen no está en ninguna fuente.
- **Atribuciones de estatus**: «la métrica más usada de la industria» (`c6-m4-01`), «el error más común de los informes de pronóstico» (`c6-m1-06`), «mucho más común» (`c6-m6-10`), «la solución estándar» (`c6-m6-14`), «tiene nombre propio» (`c6-m3-13`), «resultado clásico» (`c6-m1-18`).
- **Las ayudas de R y el software** (`accuracy`, `tsCV`, `dm.test`, `adf.test`, `poly`, sklearn, statsmodels) y **las series** (AirPassengers: Box, Jenkins y Reinsel 1994 según `?AirPassengers`; Nilo: Durbin y Koopman 2001; co2: Keeling y Whorf; USAccDeaths: Brockwell y Davis 1991; TRM: datos.gov.co sin obra de datos en la biblioteca).

## Epónimos y métodos nombrados que necesitan obra o decisión

| nombre | dónde | estado en la biblioteca y en disco |
|---|---|---|
| Diebold–Mariano (1995) | M8, M10, Lecturas, quiz | alta (`diebold1995comparing`), sin texto; la ayuda de `dm.test` ejecutada da los datos bibliográficos |
| Harvey, Leybourne y Newbold (1997) | M8, M10, Lecturas, quiz | alta (`harvey1997testing`), sin texto |
| Hyndman y Koehler (2006) | M5, Lecturas | alta (`hyndman2006another`), sin texto; FPP3 lo cita como origen del MASE |
| Winkler (1972) | M9 | **sin alta**; citado en FPP3 §5.9 y en su lista de referencias (`toolbox.txt:876, :1145`) |
| Armstrong (1978, p. 348) y la competencia M3 (Makridakis y Hibon 2000) | M4 (sMAPE «en competiciones») | **sin alta**; citados en FPP3 (`toolbox.txt:753`) y en H&K 2008 (`texto/hyndman2008automatic/p0021.txt:33`) |
| Gneiting y Katzfuss (2014) | M9 (cobertura, CRPS) | **sin alta**; FPP3 §5.12 lo recomienda para el pronóstico distribucional (`toolbox.txt:1133, :1137`) |
| Cuantil / *pinball* y CRPS | no aparecen en el capítulo | FPP3 §5.9 los trata (`toolbox.txt:846-905`); el M9 los omite y las Lecturas describen §5.9 solo como «intervalos y Winkler» |
| Brockwell y Davis (1991), Durbin y Koopman (2001), Cobb (1978) | series de los ejercicios y del M10 | los dos primeros **sin alta** (citados por las ayudas de R); Cobb con alta y sin texto |
| Tashman (nombrado en el encargo), «rolling origin» | M7 | ninguna fuente en disco los trae; FPP3 §5.10 (`toolbox.txt:939`) usa «rolling forecasting origin» sin atribuir |
| Competencias M4 y M5 | no aparecen en el capítulo | ninguna fuente leída las nombra |
| Shumway y Stoffer (4.ª ed.) | Lecturas (§3.5) | alta; la caché es la 3.ª, parcial |

## Obras que faltan

- **En la biblioteca pero sin texto en caché** (hoy no se pueden contrastar): `diebold1995comparing`, `harvey1997testing`, `hyndman2006another` (los tres sostienen el núcleo del capítulo), `shumway2017time` (4.ª ed., la que se cita; la caché es la 3.ª, que sí trae §3.5 y §3.7), `box2016time` y `brockwell2016introduction` (solo el pie), `box1994time` (fuente de AirPassengers según R),
  `cobb1978problem` (fecha del cambio del Nilo), `guerrero1993timeseries` (comentario del JS).
- **No están en la biblioteca y las fuentes leídas las nombran**: Winkler (1972); Armstrong (1978); Gneiting y Katzfuss (2014); Makridakis y Hibon (2000) y Hyndman *et al.* (2002) (la competencia M3, en H&K 2008); Hyndman (2001), el comentario a la M3 que H&K citan para «el espacio de modelos mayor daña el pronóstico»;
  Brockwell y Davis (1991) y Durbin y Koopman (2001) (fuentes de `?USAccDeaths` y `?Nile`); Ord, Fildes y Kourentzes (2017) (FPP3 §5.12, métodos de referencia).
- **Obras que el capítulo necesita y ninguna fuente en disco nombra** (no se dan autores porque no se leyeron): una obra sobre la **validez de la validación cruzada estándar con modelos autorregresivos** (la tesis del M6); una que defina la **fuga de información** y la partición en **tres conjuntos**;
  una sobre la **función de pérdida y la elección de la medida de error puntual** (la regla del costo lineal); una que defina el **backtesting** y la **evaluación con origen móvil**; una sobre la **cobertura empírica** de los intervalos de pronóstico (la ficha de Gneiting y Katzfuss puede servir si se da de alta);
  y, para el taller, una fuente sobre el **uso de asistentes de IA** en el análisis estadístico (o declarar propias esas afirmaciones). Documentación citable de **scikit-learn** y de **statsmodels** (los avisos del M2, M6, M7, M8 y M11) y de las ayudas de `accuracy`, `tsCV` y `dm.test`, que no están en `_local/web/`
  (convendría extraerlas con `extrae_fuente.py --web` y darlas de alta en `instantaneas.yml`).
- **Institucionales**: el sílabo (`Syllabus/20948_Syllabus_Series_de_Tiempo_2026-II.docx` y el borrador `6_…docx`) no está en `bibliografia/`; tres atribuciones del capítulo dependen de él.

## Guiones

`diag/fuentes_construye.py` (construye el TSV desde `fuentes_filas_*.py`, localiza cada fragmento en el HTML y asigna los ids) · `diag/fuentes_valida.py` (273 filas, 0 problemas: columnas, ids, vocabulario, fragmento en la línea, claves de `referencias.json`, ids de los capítulos 1 a 5) ·
`diag/fuentes_cuenta.py` (recuentos de arriba) · `diag/fuentes_literal.py` (ningún tramo de 10 palabras de la caché en `fuente_candidata`, `donde_buscar` ni este informe) · `diag/fuentes_comprobaciones_*.{R,py}` y sus `.out` (lo que se ejecutó).
