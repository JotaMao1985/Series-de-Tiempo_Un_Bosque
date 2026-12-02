# R1 · Registro de cambios · Capítulo 6 «Pronóstico y evaluación»

Ronda R1 del `PLAN_Mejora_Cap6.md` (tareas T1.1–T1.3; decisiones D2, D3, D4, lo que es error de D5, y la recomendación
6 de §7). Fecha: 2026-12-02. Un solo redactor. Especificación: `diagnostico/cap6/par_academico.md` (todos sus errores,
cifras incorrectas, imprecisiones y menores), las cifras falsas y claves del quiz de `lector_estudiante.md` y
`ejercicios.md`, `TimeSeriesSplit` y las Lecturas de `fuentes.md`, y las «Altas» de `graficas.md` que son errores de
texto. Base: `911495b`. Sin commit ni push.

**Archivos tocados**

| archivo | qué |
|---|---|
| `ensamblado/cap6/templates_1_3.html` | M1 (fórmula de la introducción que no se renderizaba, pasos 4 y 5 de la derivación, nota del AICc, bloque Python que converge), M2 (la nota «casos particulares de un ARIMA»), M3 (nota del `biasadj`) |
| `ensamblado/cap6/templates_4_6.html` | M4 (fila del MASE con su escala, bloques R y Python leen la TRM publicada, sMAPE real, asimetría en una observación), M5 («salvo que sea constante», nota de $Q$), M6 (sin el sílabo, intro del simulador, definición de optimismo, columna del origen móvil, párrafo de la lectura, aviso del polinomio, simulador de selección, comentarios de `TimeSeriesSplit` y `poly()`) |
| `ensamblado/cap6/templates_7_9.html` | M7 (intro del `origen-movil` sin «zona sombreada», trampa 1 de `tsCV` con su `initial`, bloque Python que converge), M8 (segundos leídos de los datos, intro del `diebold-mariano`, cabecera de la tabla, tres párrafos de la lectura, bloque R con los dos estimadores, bloque Python de Diebold–Mariano rehecho), M9 (intro del `winkler`, fila de la deriva, primer hallazgo, aviso de colas gruesas, bloques R y Python leen la TRM publicada) |
| `ensamblado/cap6/templates_10_12.html` | M10 (caso 1, notas de la TRM —hueco de DM y escala del MASE—, «solo a un mes vista», caso del Nilo entero con los dos modelos del escalón, tabla de DM, Winkler, aviso final, bloques R y Python), M11 (nota de los seis errores, enunciado del taller, «260 cifras», `library(tseries)`, bloque Python con la convergencia), M12 (solución del E1, Lecturas) |
| `ensamblado/cap6/chapter.js` | lecturas de `mape-cero`, `fuga-cv`, `seleccion-prueba` y la nota del Nilo de `tres-casos`; quiz `auditoria` (enunciado, retros de los pasos 6 y 9); quiz `cap6` Q3 (retro de c, opción d y su retro), Q4 (retros de a, c y d), Q6 (clave y retro), Q7 (clave con los segundos leídos de los datos), Q8 (enunciado, clave y retro); un comentario de `TABLAS_RANKING['nilo']` |
| `ensamblado/ensambla_cap6.py` | **dos cosas**: (1) marcadores `<!--DATO:clave-->` en las plantillas que se sustituyen por los segundos del backtest leídos de `cap6_evaluacion.json` (aborta si queda alguno sin valor); (2) la «vuelta» de la etapa 4 del ciclo («vuelve a la etapa 2» → «vuelve al modelo (Capítulos 4 y 5)»), que vive en el ensamblador y no en `cap6/` |
| `precalculo/genera_cap6.R` → `salidas/cap6_evaluacion.json`, `cap6_datos.js` | los dos modelos del escalón (partición y 36 orígenes) y sus DM; el modelo que elige `auto.arima` en cada origen (AirPassengers y Nilo); el estimador de Bartlett junto al de defecto en todas las DM; `biasadj` en la partición y en los 61 orígenes; escala del MASE de la TRM y MASE del naïve por $h$; la celda vacía de DM ($\max|d_i|$); $\sigma$ media de cada intervalo; residuales fuera de $\pm 2.576$; fechas de la partición del Nilo. El resto, idéntico campo a campo salvo los segundos (`comprobaciones/r1_compara_json.out`) |
| `precalculo/verifica_bloques_cap6.py` | lee también las marcas `#>` puestas al final de una línea de código (en los dos formatos, `#>` y `#&gt;`) |
| `Htmls_Series/capitulo-6-pronostico-evaluacion.html` | reensamblado; reproducible byte a byte (md5 `3fa11320…` dos veces seguidas) |
| `diagnostico/cap6/comprobaciones/r1_*` | guiones y salidas de esta ronda |
| `diagnostico/cap6/capturas/r1/` | 31 capturas (ignoradas por git) |

Los HTML de los capítulos 1 a 5, sus fuentes, el armazón del cap. 2, la plantilla, la guía del proyecto,
`simulacro.js`, los bancos y `preparcial` **no se tocaron** (`git diff --stat`: solo el HTML del cap. 6).

> **Nota.** Tras esta primera entrega, dos verificadores independientes (`R1_verificacion_A.md`, `R1_verificacion_B.md`)
> revisaron el diff y la sesión maestra decidió doce correcciones. Están en la última sección, «Tras los verificadores»;
> **donde contradice a las secciones de arriba, manda ella** (Lecturas de Shumway, la lectura del M6, las pendientes del
> Nilo, «superan con claridad», los nombres de los escalones, el verificador y las cifras de los verificadores al cerrar).

**Verificadores al cerrar (primera entrega; los finales, en «Tras los verificadores»)**

- `python3 precalculo/verifica_todo.py` → **11 verificadores en verde**, código 0 (`r1_verifica_todo.out`).
- `verifica_bloques_cap6.py --html …capitulo-6…` → **488 de 488 cifras, 0 bloques con discrepancias**, código 0 (línea
  base 415/434; el total sube porque ahora se leen las marcas en línea y porque hay bloques y salidas nuevas)
  (`r1_verifica_bloques.out`).
- El mismo verificador, ya con las marcas en línea, sobre los caps. 2–5: **487/487, 1084/1084, 1348/1348 y 2073/2073**,
  los cuatro con código 0 y 0 bloques con discrepancias (`r1_verifica_bloques_caps2a5.out`). Ninguno de los cuatro tiene
  marcas `#>` en línea dentro de un bloque (las 16 del sitio están todas en el cap. 6), así que el cambio no les añade
  cifras.
- **Los 25 bloques, cada uno solo**, en una carpeta temporal vacía, sin librerías antepuestas, sin
  `salidas/datos_series.json` y sin silenciar avisos en el arnés (`r1_bloques.py`, adaptado del cap. 5, que corre R y
  Python): **los 25 terminan con código 0, ninguno emite `ConvergenceWarning` ni otro aviso, y 548 de 548 cifras de sus
  marcas `#>` están en su salida**. Los cuatro que leen la TRM corren dos veces, con el CSV de la página del curso y con
  el de la carpeta, con la misma salida (`r1_bloques.out`; se corrió antes de los dos últimos retoques de prosa, que no
  tocan ningún bloque).
- Reensamblado reproducible: md5 `3fa113202017ba7722c1171a9e2a1ed4` en dos ensamblados seguidos; los caps. 1–5,
  idénticos a HEAD.
- `audita_posicion_correcta.py` en verde (ninguna opción correcta cambió de sitio); `compila_tailwind.py --comprobar` en
  verde (no hay clases nuevas); `cuenta_sitio.py` en verde (no cambia ninguna cifra del sitio: 9 preguntas y 3 ejercicios
  en el cap. 6, como antes).
- `python3 -I diagnostico/cap6/comprobaciones/sin_literales_diagnostico.py` → 187 archivos, **0 coincidencias**.
- Por HTTP (servidor propio en 8765 y Chrome sin ventana en 9278, cerrados al acabar; `r1_revisa.js`, adaptado del
  cap. 5): los doce módulos a 1200 y 375 px con derivaciones, pistas y soluciones abiertas: **0 errores ni avisos de
  consola, 0 `.katex-error`, 0 `$` sin renderizar** (la primera pasada encontró uno, en la introducción del M1: era
  anterior a la ronda y se corrigió, abajo), ningún KaTeX dentro de `<pre>`, sin desbordamiento horizontal, todos los
  lienzos con su gráfico y ningún marcador `DATO` sin sustituir. Lecturas comprobadas: `mape-cero` con tope 100 da
  «meses por encima del tope 16» y con 16 200, 0; `fuga-cv` da los dos optimismos; `seleccion-prueba` da «error real sobre
  el prometido +364.3 %»; `tres-casos` con el Nilo ordena los siete métodos con los dos del escalón primeros; el M8 y la
  Q7 muestran los segundos de los datos (`123.96` y `0.45`) y ya no dicen «mismo modelo con otro nombre» (`r1_revisa.out`).

**Entorno:** R 4.6.0, forecast 9.0.2, tseries 0.10.62; Python 3.10 (mambaforge), statsmodels 0.14.6, numpy 2.2.6, scipy
1.15.3, pandas 2.3.3, scikit-learn 1.7.2; Node 22+; Chrome sin ventana.

**Guiones** (`diagnostico/cap6/comprobaciones/`)

| guion | salida | qué comprueba |
|---|---|---|
| `r1_comprobaciones.R` | `r1_comprobaciones.out` | cada corrección de R: $(1\pm k/n)$, intervalos de `meanf`/`rwf` frente al ARIMA, `biasadj` (factor, partición y 61 orígenes), sMAPE real y su asimetría en una observación, MASE de los retornos con $m = 1$ y $12$, MAE fuera de muestra de la media y del naïve, $Q$ con 72/120/132 meses, optimismos del JSON, `tsCV` con `initial` 71 y 72, los 61 `auto.arima`, DM con los dos estimadores, colas de la TRM, sesgo del naïve estacional en $\sigma$, $Q$ de la TRM y MASE del naïve por $h$, la celda vacía de DM, fechas y medias del Nilo, pendientes, los dos escalones en la partición y en los 36 orígenes con sus DM, `auto.arima` en el Nilo, el aviso de `adf.test`, el empate del E1 |
| `r1_comprobaciones.py` | `r1_comprobaciones_py.out` | el *airline* de statsmodels con el optimizador por defecto y con Nelder–Mead (M1 y los 61 orígenes del M7); el ejemplo de Diebold–Mariano con $h = 1$ y $12$, el término común y la tasa de rechazo con y sin diferencia; qué hace `TimeSeriesSplit` |
| — | `r1_genera_cap6.out` | la regeneración |
| `r1_compara_json.py` | `r1_compara_json.out` | `cap6_evaluacion.json` y `cap6_datos.js` regenerados frente a HEAD, hoja a hoja |
| `r1_bloques.py` | `r1_bloques.out` | los 25 bloques, cada uno solo |
| — | `r1_verifica_bloques.out`, `r1_verifica_bloques_caps2a5.out`, `r1_verifica_todo.out` | los verificadores al cerrar |
| `r1_revisa.js` | `r1_revisa.out` | la revisión por HTTP |

No se añadió ningún `<cite>`, `data-afirma`, autor, año ni página. Se **corrigieron** dos localizadores de las Lecturas,
leídos en `bibliografia/_local/` (abajo). Las remisiones nuevas («Módulo 2», «Módulo 6», «Capítulo 4», «Capítulos 4 y
5») son internas.

Líneas: «orig.» son las del HTML en `c537b0a` (las del informe del par); «ahora», las del HTML ensamblado tras la ronda.

---

## T1.1 · Los errores y las cifras incorrectas (D3)

| # | módulo | orig. → ahora | qué decía | qué dice ahora | evidencia |
|---|---|---|---|---|---|
| E1 | M4 | 3470–3477 → 3502 | Comentario Python: la asimetría del sMAPE «aparece al PROMEDIAR… no en una sola observación», con un ejemplo de pares intercambiados que empata | El ejemplo es de **una** observación con el valor real fijo en 100: quedarse 50 por debajo da $66.6667$, pasarse 50 por arriba $40.0$ (el MAPE da 50 en los dos); el comentario explica que el par intercambiado no es lo que decide quien pronostica | `r1_comprobaciones.out` § M4; salida real del bloque |
| E2 | M6, quiz Q4 | 3688–3692, 3700–3719, 3727–3731; 8800, 8815 → 3712–3770; quiz | El $k$-fold aleatorio «miente cuando el modelo interpola en el tiempo» porque el reparto deja los vecinos temporales en el entrenamiento | La tabla gana la columna **Optimismo del origen móvil** (que ya calculaba el generador: $+13.6$, $+42.9$, $+48.2$, $+38.2$, $+98.1\,\%$) y una frase que define el optimismo. La lectura: el $k$-fold promete de más en cuatro de cinco; el origen móvil también, entre el $38$ y el $98\,\%$, y en dos de ellos más; lo que engaña no es el reparto sino que el bloque final cae en niveles que nadie vio y un modelo que solo interpola no llega allí. El aviso del polinomio: el origen móvil de un paso también promete $0.2511$; hay que probar el modelo tan lejos como se le pedirá. Intro del simulador, retros de Q4 (a y d) y lectura de `fuga-cv` (los dos optimismos), igual. «Vecinos temporales» → «vecinos en el espacio de los rezagos» | `r1_comprobaciones.out` § M6 (4 de 5; 3 montajes con el origen móvil ≥ $k$-fold, uno es la regresión); `r1_revisa.out` |
| E3 | M8, simulador DM, M10 | 4239–4243, 4278–4280 → 4300–4340 | «`auto.arima` es el mismo modelo con otro nombre» | «No es el mismo modelo, pero no se distingue de él»: elige el *airline* en **17** de los 61 orígenes y un SARIMA$(2,0,0)(0,1,1)_{12}$ en los otros **44**. Lo guarda ahora el generador (`backtest.modelos_auto`) | `r1_genera_cap6.out`; `r1_comprobaciones.out` § M8 (17/44, recalculado aparte); `maestra_diagnostico.out` §1 |
| E4 | M8 Python | 4355–4368 → 4405–4460 | Contraste con $h = 12$ sobre errores independientes, «el término común se cancela», `nan` sin aviso | Rehecho con **$h = 1$** (errores independientes, sin solape): $\text{DM} = -1.4415$, $p = 0.1546$, **no detecta** el sesgo. El comentario explica por qué: con pérdida cuadrática $d = (e_1-e_2)(e_1+e_2)$ y el término común **no** se cancela ($\operatorname{var}(d) = 204\,654.0$ con él, $9\,355.6$ sin él). Repetido sobre 2000 muestras, rechaza 100 veces con el sesgo y 93 sin él. La función avisa y repite con $h = 1$ si la varianza sale negativa, como `dm.test` | `r1_comprobaciones_py.out` § M8 (y con $h = 12$, 21 de 200 semillas daban `nan`); salida real del bloque |
| E5 | M10 | 4716–4721 → 4824–4832 | Los MASE de la TRM pasan de 1 porque se comparan con el naïve **a un paso** | La escala es la del naïve **estacional** en el primer entrenamiento (enero de 2015 a junio de 2022), $Q = 258.45$ (a un paso sería $82.97$). El MASE del naïve crece con $h$: $0.43$ en $h = 1$, $1.60$ en $h = 12$, pasa de 1 desde $h = 5$; que a 12 meses llegue a $1.60$ y no ronde el 1 dice que en los años evaluados la TRM se movió más que en el entrenamiento | `casos.trm.escala_mase` del JSON; `r1_comprobaciones.out` § M10 (Q, MASE por $h$, 1.1731 y 3.6544) |
| E6 | M10 | 4697–4702 → 4805–4811 | El hueco de DM (naïve frente a naïve estacional, $h = 12$) por «pocos orígenes y horizontes largos», varianza «negativa» o «cero» | Con $h = m = 12$ el naïve estacional pronostica $y_T$, **lo mismo que el naïve**: errores idénticos en los 37 orígenes, $d_i \equiv 0$, y `dm.test` no puede calcular el estadístico con ningún estimador | `casos.trm.dm_sin_varianza` ($\max|d_i| = 0$, $\max|\Delta\hat y| = 0$); `r1_comprobaciones.out` § M10 (los dos estimadores avisan y paran con «Variance of DM statistic is zero») |
| E7 | M10, quiz Q8 | 4741–4742; 8920–8922 → 4841–4848; quiz | La partición de veinte años «empezaba justo después del escalón» | La prueba es 1951–1970, **52 años** después del escalón de 1899: un tramo que bajó a un ritmo parecido a la pendiente que la deriva aprendió de un entrenamiento con el escalón dentro ($-2.91$ por año de 1871 a 1950; $-3.18$ en la tendencia de 1951–1970). Clave de Q8: «en ese tramo el caudal bajó al ritmo de la recta que la deriva había aprendido»; su retro da las dos pendientes. Enunciado de Q8: «la partición única de 1951–1970» y «entre esos mismos métodos y la media» | `r1_comprobaciones.out` § M10 (años, medias $1097.8/839.6/877.0$, 52, pendientes) |
| C1 | M1 | 2939 → 2947 | Con $k = 20$ y $n = 60$ «vale $1.5$» | «vale $2$» | `r1_comprobaciones.out` § M1 ($2.0000$) |
| C2 | M4, quiz Q3 | 3468; 8782 → 3496; quiz | sMAPE `121.7959` / «$121.80\,\%$» | `168.2965` en el bloque (salida real) y «$168.30\,\%$» en la retro de Q3 (el 121.83 era el error porcentual del séptimo mes) | `r1_comprobaciones.out` § M4; `r1_bloques.out` |
| C3 | quiz Q4 | 8800 | «solo tres de los cinco montajes muestran optimismo» | «cuatro de los cinco muestran optimismo; este no» | § M6 |
| C4 | M8, M10, quiz Q7 | 4215–4216, 4279–4280, 4641; 8882 | $118.61$ s frente a $0.44$ s, «270 veces» (la tabla, $110.94$ y $0.42$) | Ver T1.3: se leen de los datos | `r1_revisa.out` |
| — | M3 | 3170–3175 → 3184–3194 | `biasadj` «le suma $\sigma_h^2/2$»; «con MAE, activarlo empeora; con RMSE, al revés» como hecho | Lo **multiplica** por $(1 + \sigma_h^2/2)$. La regla se presenta como lo que pasaría si el modelo fuera el correcto, y se miden los dos casos: en la partición 1959–1960 **mejora** las dos métricas (MAE $39.45 \to 37.10$, RMSE $43.18 \to 40.59$) y en los 61 orígenes **empeora** las dos (MAE $14.29 \to 14.33$, RMSE $18.92 \to 19.05$). Cifras del generador (`contraejemplos.biasadj`) | `r1_comprobaciones.out` § M3 (factor: $348.8338$ con $(1+\sigma^2/2)$ frente a $348.5849$ sumando) |
| — | Q3 | 8785–8787 | Correcta: «El MASE $< 1$ indica que el pronóstico le gana al método de referencia» | «… indica menos error que el de su escala: el naïve a un paso dentro del entrenamiento» (sigue correcta, en la misma posición). La retro añade que aquí también le gana al naïve fuera de muestra (MAE $2.17$ frente a $5.48$), pero que eso lo dice la comparación directa, no el MASE solo | `r1_comprobaciones.out` § M4 |
| — | Lecturas | 5411, 5414 → 5564, 5572 | FPP3 «5.8 (métodos de referencia y errores de pronóstico)»; Shumway y Stoffer «(4.ª ed.), sección 3.5 sobre pronóstico con ARIMA» | FPP3 **5.2** (métodos de referencia), 5.8 (exactitud del pronóstico puntual), 5.9, 5.10. Shumway y Stoffer **(3.ª ed.), secciones 3.5** (pronóstico con modelos ARMA) **y 3.7** (modelos integrados y su pronóstico) | encabezados leídos en `bibliografia/_local/web/hyndman2021forecasting/toolbox.txt` (5.2 «Some simple forecasting methods», 5.8 «Evaluating point forecast accuracy») y en `bibliografia/_local/texto/shumway2011time/` (la 3.ª ed., que confirman `obras.tsv` y `referencias.json`): §3.5 «Forecasting», §3.7 «Integrated Models for Nonstationary Data», que trata el pronóstico de los modelos integrados. La 4.ª no está en disco. **Ver dudas** |
| — | M6 | 3678–3679, 3683 → 3706–3713 | «ese reparto es el que menciona el syllabus del curso»; «La afirmación de manual es que… «sobrestima el desempeño»» | Sin el sílabo (§7.6): «Una afirmación frecuente es que la validación cruzada aleatoria sobrestima el desempeño», sin comillas; la intro pregunta «qué es lo que la hace fallar cuando falla» | — |
| — | M6 Python, quiz Q4 c | 3804; 8808 → 3844; quiz | `TimeSeriesSplit` «su ventana de prueba crece de tamaño y no fija el horizonte» | El entrenamiento crece y cada bloque de prueba es contiguo, posterior y de tamaño fijo (`test_size`); el código explica que avanza de bloque en bloque y mezcla horizontes, y que el M7 construye el origen móvil a mano. La retro de Q4 c ya no lo descarta por eso, sino porque la pregunta es qué dicen los números | `r1_comprobaciones_py.out` § M6 (pliegues de 24 con $n = 144$; `test_size=12`; `max_train_size`) |

## T1.2 · Bloques que corren a un estudiante, convergencia, verificador (D2) e imprecisiones y menores del par

**Bloques (D2).** Los cinco bloques que leían `salidas/datos_series.json` leen ahora la copia publicada con el mismo
patrón de los caps. 4 y 5 (de la carpeta de trabajo si el CSV está; si no, de la página del curso): M4 R y Python, M9 R
y Python (la TRM, `trm_mensual_2015-01_2026-06.csv`, idéntica a la del precálculo: `r1_comprobaciones.out` l. 2), y M10
Python lee el Nilo con `get_rdataset("Nile")`. El taller (M11 R) carga `library(tseries)`. Las salidas `#>` de cada
bloque son las reales.

**Convergencia.** M1 Python: con el L-BFGS por defecto el ajuste de la serie completa no convergía (y lo avisaba);
con BFGS converge ese pero no el de 1949–1958; con **Nelder–Mead** convergen los dos, y el bloque lo imprime
(`convergio: True`). Salidas: coeficientes $-0.4018$/$-0.5569$ (dif. con R `[0. 0.]`), RMSE de residuales $10.7147$, de
pronóstico $43.1861$, discrepancia con R $0.0055\,\%$. M7 Python: con el defecto, 3 de 61 ajustes no convergían; con
Nelder–Mead, 61 de 61, y el bloque lo cuenta (RMSE $18.9153$, medio $16.8122$; «coinciden en las cuatro primeras cifras»
con R). M10 y M11 Python ya convergían: ahora lo comprueban e imprimen (`ajustes del ARIMA que no convergieron: 0`;
`convergio=True` en los seis ajustes). Solo se silencian los `RuntimeWarning` de numpy, como en el cap. 5.

**Verificador.** `esperados()` lee lo que sigue a la primera marca `#>` (o `#&gt;`) de cada línea, esté al principio o
tras el código. Las 16 marcas en línea de los bloques del sitio son del cap. 6; por una de ellas se había colado el sMAPE falso.

| par | módulo | antes | después | evidencia |
|---|---|---|---|---|
| imprecisión | M1 paso 5 | razón de RMSE $1.86$ frente al $1.03$ de una razón de ECM | la fórmula, en unidades del RMSE, da $\sqrt{1.028} = 1.014$; la medida es $1.86$ | § M1 ($1.0140$, $1.8627$) |
| imprecisión | M1 nota AICc | «estimación del optimismo del paso 2»; «ordenar modelos anidados» | «estima la distancia entre el error de una observación nueva (paso 3) y el de los residuales (paso 2)»; «ordenar modelos ajustados sobre los mismos datos —mismo $d$, mismo $D$, misma transformación—, anidados o no» | juicio del par |
| imprecisión | M1 Python | sin converger y sin decirlo | ver arriba | `r1_comprobaciones_py.out` |
| imprecisión | M2 nota | «tres de ellos son casos particulares de un ARIMA»; «la media no encaja»; los intervalos «salen de la misma fórmula» | los cuatro (la media es un ARIMA$(0,0,0)$ con constante); la media tiene $\psi_j = 0$ desde $j = 1$; la deriva es la excepción: `rwf(drift = TRUE)` suma la incertidumbre de la pendiente y su intervalo sale más ancho | § M2 (semiancho a $h = 24$: $302.91$ frente a $276.32$; `meanf` $188.78$ frente a $186.08$, constante en $h$) |
| imprecisión | M3 `biasadj` | ver T1.1 | ver T1.1 | |
| imprecisión | M4/M9/M10/M11 bloques | no corrían | corren solos | `r1_bloques.out` |
| imprecisión | M5 nota | «$Q$ es una constante de la serie» | $Q$ depende del entrenamiento y con ventana expansiva cambia ($23.02$ con 72 meses, $30.45$ con 132); el capítulo usa la del primer entrenamiento para todos los métodos y orígenes | § M5 |
| imprecisión | M8 ETS a $h = 12$ | «el SARIMA pierde y la pérdida es significativa» | depende del estimador: defecto $\text{DM} = 3.5558$, $p = 0.0007$; Bartlett $1.1576$, $p = 0.2516$; con 11 autocovarianzas la varianza es poco fiable; lo robusto es que la ventaja está en los horizontes cortos. El bloque R imprime los dos. Naïve estacional a $h = 12$: «$p = 0.0600$, en el borde: con Bartlett da $0.0380$» | `backtest.dm[*].p_bartlett`; § M8 |
| imprecisión | M9 colas | «el $95\,\%$ nominal con $1.96$ es optimista» | fuera de $\pm 1.96$ cae el $3.62\,\%$ (cubre de más); fuera de $\pm 2.576$, el $2.17\,\%$, más del doble del $1\,\%$: lo que falla es el $99\,\%$. El bloque Python imprime también el $\pm 2.576$ ($2.1898$ con 137 diferencias) | `normalidad[].fuera_2576`; § M9 |
| imprecisión | M9, Q6 | «centro desplazado casi una desviación típica» | $38.68$, más que la $\sigma$ media del intervalo ($31.84$): $1.22\sigma$. Q6: «más de una $\sigma$ del intervalo»; la retro da las tres cifras | `intervalos.metodos[snaive].sigma95`; § M9 ($1.2151$) |
| imprecisión | M9 `winkler` | «el intervalo óptimo es el más estrecho que todavía acierta» | «con el valor observado ya conocido»…; antes de observarlo, apretar a ciegas se paga con 40 por unidad | juicio del par; sin afirmación nueva que pida fuente |
| imprecisión | M10 Nilo y cap. 4 | ver T1.3 | ver T1.3 | |
| imprecisión | M11 | «el material se publica con las 260 cifras contrastadas» | las cifras se contrastan con el script, que lee también las marcas en línea; sin número | — |
| menor | M4 tabla, auditoría paso 9 | MASE $0.6062$ sin su escala; «mejor que la referencia» | «MASE (escala: naïve a un paso, $m = 1$)»; la retro del paso 9 dice qué compara | § M4 ($0.6062$ con $m = 1$; $0.6116$ con $m = 12$) |
| menor | M5 | «salvo que la serie sea constante» | «salvo que el entrenamiento se repita exactamente cada $m$ periodos (una serie constante es el caso extremo)» | § M5 ($Q = 0$) |
| menor | M6 | dos definiciones de optimismo | la tabla define $1 - \text{estimado}/\text{real}$; el simulador de selección dice «un error real un $364\,\%$ mayor que el prometido» y su lectura «error real sobre el prometido» | — |
| menor | M6 Python | «como hace `poly()` de R» | `poly()` usa polinomios ortogonales: mismo espacio, mismas predicciones | — |
| menor | M7 | «$71$ errores y $60$» sin decir con qué `initial` | «con `initial = 71`, … $72$ … $61$» (lo que imprime el bloque) | § M7 |
| menor | M7 Python | otra versión, avisos sin declarar | ver arriba | |
| menor | ciclo, etapa 4 | «vuelve a la etapa 2» | «vuelve al modelo (Capítulos 4 y 5) antes de repetir las etapas 3 y 4» (en `ensambla_cap6.py`) | — |
| menor | M8 tabla | «% de orígenes que gana» sin decir sobre qué | «(RMSE de los 12 horizontes)», y en la intro del simulador | — |
| menor | M8 | «las cuatro referencias» | «los cuatro primeros rivales de la tabla» | — |
| menor | M9 | «ocho métodos» con siete filas | fila de la **deriva** ($+0.07$, $63.4$, $79.5$, $243.0$, $485.5$, del JSON); el primer hallazgo nombra los cuatro modelos y añade que un sesgo pequeño no basta: la deriva cubre el $63.4\,\%$ porque su RMSE ($80.79$) supera la $\sigma$ media de su intervalo ($61.99$) | `intervalos`, `backtest.tabla` |
| menor | M10 | «solo a un mes vista» | «con claridad solo a un mes vista: a seis meses, frente a la media, el $p$ queda en el borde ($0.0500$; $0.0246$ con Bartlett)» | § M10 ($0.050019$, $0.024632$) |
| menor | M11 | «sin ningún error ni aviso» (enunciado, pregunta y nota) | «sin ningún error, y el único aviso (el del paso 3…) no señala ningún problema»; nota: «ningún aviso señala el problema» | § M11 |
| menor | E1 solución | «la partición única corona al *airline*» | «lo pone primero, empatado con `auto.arima`, que en esa partición elige ese mismo modelo» | § M12 |

**Una más, encontrada en la revisión por HTTP** (anterior a la ronda): en la introducción del M1,
`\sum_{j<h}` llevaba un `<` crudo que el navegador leía como etiqueta: la fórmula no se renderizaba y se perdía el resto
de la frase. Ahora es `&lt;`.

## T1.3 · El Nilo frente al cap. 4 (D4) y los tiempos

**Lo que el M10 atribuía al cap. 4.** La tabla del cap. 4 (HTML l. 5186–5193) tiene naïve ($123.06$), ARIMA$(1,1,1)$
($125.05$), escalón ($127.99$), escalón + AR(1) ($128.31$) y media ($133.31$), y advierte que no hay que
sobreinterpretarla (l. 5194–5199); su l. 5880 deja al 6 la duda de diferenciar o modelar el escalón. El M10 decía que el
cap. 4 había comparado deriva, naïve y ARIMA y que «habría concluido» extrapolar una recta, y que el orden por origen
móvil «coincide con lo que el Capítulo 4 había concluido». Ahora: el cap. 4 comparó cinco modelos, ganó el naïve,
advirtió que no había que sobreinterpretarlo y dejó la duda; este capítulo añade la deriva, que con esa partición queda
primera. El aviso final ya no dice qué «habría concluido» el cap. 4: dice que decidir con una partición habría coronado a
la deriva, «que es justo lo que el Capítulo 4 se negó a hacer». La nota del simulador `tres-casos` y el enunciado de Q8,
igual.

**El cálculo nuevo.** `genera_cap6.R` añade los dos modelos del escalón con la especificación del cap. 4
(`Arima(·, order = c(0,0,0)` o `c(1,0,0)`, `xreg = 1{t ≥ 1899}`, pronóstico con `xreg = rep(1, h)`), en la partición
(reproduce $127.99$ y $128.31$) y en los 36 orígenes, con sus DM frente al ARIMA$(1,1,1)$. Resultado:

| | partición 1951–1970 | 36 orígenes, $h = 5$ | $h = 5$ | DM frente al ARIMA ($h = 1, 3, 5$) |
|---|---|---|---|---|
| Escalón + AR(1) | $128.31$ (6.º) | **$116.65$** (1.º) | $120.08$ | $0.8575$, $0.7751$, $0.3970$ |
| Escalón | $127.99$ (5.º) | $117.14$ (2.º) | $119.96$ | $0.7941$, $0.7815$, $0.3928$ |
| ARIMA$(1,1,1)$ | $125.05$ | $121.37$ (3.º) | $130.43$ | — |

**Lo que contesta el M10 con esos números** (párrafo nuevo, «La duda que dejó el Capítulo 4 tiene aquí su respuesta
fuera de muestra»): modelar el escalón pronostica algo mejor que diferenciar, con la ventaja en los horizontes largos,
pero la diferencia no es significativa a ningún horizonte ($p$ entre $0.39$ y $0.86$); las dos lecturas pronostican
igual de bien y las dos superan con claridad al naïve y a la deriva; lo que decide entre ellas es lo que se sabe de la
serie (un parámetro y banda que no se ensancha frente a una raíz unitaria que el cap. 4 sospechó que sobraba). También
cambian: la lectura de la tabla (la deriva sigue pasando del primer puesto al último; los escalones, del 5.º y 6.º a los
dos primeros; el ARIMA queda 3.º), la tabla de DM (dos filas nuevas), «`auto.arima` —que elige el mismo ARIMA$(1,1,1)$
en 33 de los 36 orígenes—», y el párrafo de Winkler (cinco de siete cubren el $100\,\%$ y los dos del escalón el
$97.2\,\%$; Winkler de $591.89$ a $1171.24$, mismo orden que el RMSE salvo ARIMA y `auto.arima`, que se intercambian por
un $0.2\,\%$). El bloque R del M10 añade el escalón (RMSE $117.1427$ y los tres $p$). El bloque Python sigue con los
cuatro métodos de antes.

**Tiempos.** Las tres cifras de tiempo de las plantillas (M8 dos veces, M10 una) son marcadores `<!--DATO:seg_auto-->`,
`seg_sarima` y `razon_seg` que `ensambla_cap6.py` sustituye por los segundos de `cap6_evaluacion.json`, con los mismos
decimales que la tabla ordenable (hoy `123.96`, `0.45`, «unas 275 veces»; la prosa añade «en esta medición; los segundos
cambian de una máquina a otra»). La clave de Q7 los lee en tiempo de ejecución de `BT.tabla`. Ninguna cifra de tiempo
queda escrita a mano.

**Comparación de los JSON** (`r1_compara_json.out`): 12 827 hojas antes, 13 092 después; **ninguna desaparece**; 265
nuevas (todas de lo añadido arriba); 18 distintas: los segundos de `origen_movil.tiempos` y `backtest.tabla` (y el orden
por segundos, donde naïve y naïve estacional se intercambian), la fecha `generado` y `casos.nilo.orden`, que ahora incluye
los escalones. Nada más cambió. La salida del generador repite la reconciliación con el cap. 5 (diferencias
$\le 0.0003$).

## Hallazgos de las otras lentes que eran errores de texto

| lente | dónde | qué se hizo |
|---|---|---|
| gráficas (Alta) | M4 `mape-cero` | la lectura decía «barras que se salen del gráfico 16» cuando el eje crece y no se sale ninguna; ahora «meses por encima del tope». **La escala que no cambia con el deslizador es de la R2** (opción de escala estricta en el armazón) y la intro sigue pidiendo «ajusta el umbral de la escala» |
| gráficas (Alta) | M7 `origen-movil` | «la zona sombreada» → «la línea verde oscura es el entrenamiento…; los meses más viejos pasan a gris claro («Descartado por la ventana»)», que es lo que se dibuja (captura `m7-origen-movil-1200.png`) |
| gráficas (Alta) | M8, Q7 | segundos leídos de los datos (T1.3) |
| práctica | Q3, Q4, Q8 | T1.1 |
| fuentes | `TimeSeriesSplit`, Lecturas, sílabo del M6 | T1.1 |

## Lo que no se hizo, y por qué

- **R2:** la escala estricta de `crearGraficoBarras` (y con ella el deslizador del `mape-cero`), la escala logarítmica
  del `fuga-cv` que viene activada (el dibujo se lee al revés; el texto nuevo habla de RMSE estimados, no de barras «más
  bajas»), ejes, `aria-label`, colores por método, marcos, iconos, «cinco métricas» frente a las cuatro columnas de la
  tabla.
- **R3:** un solo MASE en la estructura (D5): aquí solo se declaró la convención en el M5 y la escala de la TRM en el M10;
  el objetivo del M5 («MASE $< 1$ significa algo concreto») y el pie de `TABLAS_RANKING['backtest']` («un $38\,\%$ menos
  de error que el naïve estacional de referencia») siguen como estaban. Términos antes de su definición, resumen al
  final, tiempo sin fecha (la semana 15, el M7 que remite al «syllabus», la frase del borrador en el M11), minutos.
  «La solución estándar son tres conjuntos» (fuentes, R4).
- **R4:** ninguna cita nueva. La afirmación de que `rwf(drift = TRUE)` suma la incertidumbre de la pendiente está medida
  ($302.91$ frente a $276.32$) pero no tiene fuente leída; la nueva de Winkler se redactó para no necesitarla (no dice
  que sea un puntaje propio).
- **R5:** el taller del M11 se rehace entero. Aquí solo se tocó lo que era error de esta ronda: el enunciado («sin
  aviso»), la retro del paso 6 (ya no atribuye el fallo al reparto aleatorio) y la del paso 9 (la escala del MASE). **El
  paso 6 sigue marcado como fallo** y la fila «Que la validación respete el orden temporal… $0.1351$ frente a $12.8984$»
  de la lista de verificación sigue igual, aunque el M6 nuevo dice que el origen móvil de un paso tampoco lo habría
  avisado: es justo lo que la R5 tiene que decidir. «$22$ cifras escritas a mano, $11$ mal» (M11) no deja rastro
  verificable y no se tocó. Longitudes de opción del quiz: la opción d de Q3 y la clave de Q6 cambiaron de texto en su
  misma posición.
- **El verificador** sigue ejecutando Python con `filterwarnings('ignore')`, anteponiendo `library(tseries)` y corriendo
  desde `precalculo/` (puntos ciegos b y c del par). No se cambió para no mover lo que da en los caps. 2–5; lo cubre
  `r1_bloques.py`, que corre cada bloque solo y sin silenciar nada. Conviene decidir si el verificador lo incorpora.
- La salida del generador muestra un «Warning message: Variance is negative…» en la sección de la TRM: viene del
  respaldo con Bartlett de `dm_de` para la pareja naïve/naïve estacional a $h = 12$ ($d_i \equiv 0$), que ya existía; no
  cambia ninguna cifra y la celda queda vacía, como debe.

## Dudas para la sesión maestra

1. **Shumway y Stoffer en las Lecturas.** La 4.ª ed. (la del curso, con alta en la biblioteca) no está en disco; la 3.ª
   sí. Cambié a «(3.ª ed.), secciones 3.5 y 3.7», que es lo que leí. Si se prefiere mantener la 4.ª, hay que leer su
   índice antes de dar la sección; la R4 puede decidirlo.
2. **Nelder–Mead en vez de BFGS** en los bloques de statsmodels del M1 y del M7 (el cap. 5 usa BFGS): BFGS no converge en
   el ajuste de 1949–1958. Es una elección de optimizador, no de modelo.
3. **El mecanismo `<!--DATO:…-->` en `ensambla_cap6.py`.** Es la forma que encontré de que la prosa diga los segundos de
   la tabla sin escribirlos a mano; la alternativa era decirlos sin decimales. Si se prefiere la segunda, son tres
   marcadores.
4. **La lectura nueva del M6** («lo que engaña es extrapolar, no el reparto») sale de la tabla del generador; la frase
   «las dos validaciones prueban cada punto a un paso de lo ya visto» es razonamiento, no medida (el par midió en el
   montaje de un vecino que el error sube de la primera a la segunda mitad del bloque final; no lo puse en pantalla).
5. **El ejemplo de Diebold–Mariano en Python** cambió de lección: antes «la detecta porque el término común se cancela»;
   ahora «con este ruido común y 61 orígenes un sesgo de 3 no se detecta, porque el término común no se cancela con
   pérdida cuadrática». Es lo que dan los números con el $h$ correcto; la alternativa era retirarlo.
6. **La respuesta al cap. 4** («lo que decide entre ellas es lo que se sabe de la serie») es un juicio sobre unos
   resultados que no distinguen los dos modelos. ¿Basta, o el cap. 6 debería decir solo que no se distinguen?
7. **La fila de la deriva en el M9** obligó a matizar el primer hallazgo («un sesgo pequeño tampoco basta») con la
   $\sigma$ media del intervalo, que añadí al generador. La alternativa era retitular «siete de los ocho métodos».
8. **La nota de la TRM en el M10** añade una inferencia: si el MASE del naïve a 12 meses llega a $1.60$ y no ronda el 1,
   la TRM se movió más en los años evaluados que en el entrenamiento. Es aritmética de la definición, pero es una
   afirmación nueva sobre la serie.
9. **El paso 6 del taller** (ver arriba): su retro ya no culpa al reparto aleatorio, pero el paso sigue marcado como
   fallo. Lo dejo para la R5, que rehace el taller.

---

## Tras los verificadores

Correcciones decididas por la sesión maestra sobre `R1_verificacion_A.md` y `R1_verificacion_B.md`, con las mismas
restricciones (solo la fuente, reensamblar, sin tocar los caps. 1–5 ni nada del taller que sea de la R5). Cifras
nuevas, todas del generador regenerado (`r1_genera_cap6.out`) o de un bloque con su `#>`.

| # | punto | qué se hizo |
|---|---|---|
| 1 | M10: «superan con claridad al naïve y a la deriva» (A·N1) | `genera_cap6.R` calcula ahora los DM de los dos escalones frente al naïve y la deriva (`casos.nilo.dm_escalon`, $h = 1, 3, 5$). La prosa dice lo que dan: menos error que los dos, pero el contraste solo es claro a $h = 5$ ($p$ de $0.0187$ a $0.0377$); a $h = 1$ y $3$ va de $0.0473$ a $0.1287$ y solo uno de los ocho (escalón con AR(1) frente a la deriva, $h = 1$) baja de $0.05$; el ARIMA$(1,1,1)$, en cambio, los supera a los tres horizontes |
| 2 | M6 y retro de Q4 (A·N2, N5) | «el problema no aparece» → «es mucho menor: el $k$-fold se queda corto y el origen móvil promete de más solo un $13.6\,\%$». «Niveles que ningún entrenamiento había visto» → el bloque final «pide extrapolar: sus $24$ meses quedan por encima de lo que ese mismo mes había alcanzado en todo el desarrollo ($6$ de ellos, por encima de cualquier valor anterior)»; las dos cifras las calcula el generador (`fuga.cv.bloque_final_vs_desarrollo`: 24 de 24 y 6). La retro de Q4 dice lo mismo |
| 3 | M10 y Q8: las pendientes $-2.91$/$-3.18$ (A·N3, B·P1) | Retiradas en la prosa y en la retro. Queda: en 1951–1970 la deriva le gana al naïve por un $0.63\,\%$ (generador: `casos.nilo.particion_deriva_frente_naive_pct` $= 0.6346$; la retro de Q8 lo lee del dato), «una diferencia que no dice nada»; con un solo tramo la partición no decide entre métodos tan cercanos. La clave de Q8 pasa a «mide el comportamiento en un tramo de veinte años, donde los métodos quedan demasiado cerca para que su orden signifique algo» (misma posición) |
| 4 | Ninguna cifra a mano (A·N4, B·P1) | Al generador: $Q$ con 72, 120 y 132 meses (`contraejemplos.escala_por_entrenamiento`: $23.0167$, $28.5741$, $30.45$), el MAE del naïve sobre los retornos (`mape_cero.mae_naive` $= 5.4848$; el $2.17$ ya era `mape_cero.mae`), el sesgo del naïve estacional en $\sigma$ (`intervalos.metodos[].sesgo_en_sigma95`, $1.2151$), los dos recuentos del bloque final y la diferencia de la partición del Nilo. Las pendientes, fuera. Repasé las cifras nuevas de la R1 contra el JSON y los bloques: las demás ya estaban (TRM, biasadj, Bartlett, $\sigma$ de la deriva, MASE por $h$, escalones). Las que son aritmética de una fórmula a la vista ($k = 20$, $n = 60$ da $2$; $\sqrt{1.028}$; $11 = h - 1$ autocovarianzas; $52 = 1951 - 1899$) se dejan en la prosa |
| 5 | Menores | **M2**: la media y la deriva suman las dos la incertidumbre de su parámetro, y sus intervalos salen algo más anchos que los del ARIMA; en la deriva eso además cambia la forma del abanico, que se abre más deprisa que $\sigma\sqrt h$ (comprobado con la tabla de FPP3 §5.5 de las desviaciones de los cuatro métodos, en `_local/`; sin cita, que es de la R4). **M10 caso 1**: «deja de ser significativa» → «deja de ser clara», como el M8. **Q7**: la diferencia de RMSE se calcula en el navegador de `BT.tabla` ($20.6335 - 18.9154 \to 1.72$). **M10**: «unas N veces más (en la medición de la tabla del Módulo 8: los segundos cambian de una máquina a otra)», con N del dato. **Python del M10**: el puesto de la deriva se calcula (`sorted(...).index("deriva") + 1`). **M3**: la línea `#>` cortada como la corta R (`[1]` … `[11]`) |
| 6 | Shumway | Vuelve a la convención de los caps. 2–5 (cap. 4 l. 6837): «(4.ª ed., 2017): el pronóstico con modelos ARMA y el de los modelos integrados… En la 3.ª edición (2011), capítulo 3, son las secc. 3.5 (pronóstico) y 3.7 (modelos integrados para datos no estacionarios); la numeración de la 4.ª puede ser otra.» Casa con la cabecera (`ensambla_cap6.py`:106, 4.ª ed.) |
| 7 | Paso 6 del taller | Sin tocar: R5 |
| 8 | Tabla del Nilo a 1200 px (B·P3) | Nombres cortos en el generador: «Escalón» y «Escalón + AR(1)» (también en el simulador `tres-casos`). Medido por HTTP (`r1_revisa.js` mide ahora marco/contenido de cada tabla ordenable): ver abajo |
| 9 | El escalón + AR(1) sin código (B·P4) | El bloque R del M10 ajusta los dos escalones con una función `esc(p)` e imprime los tres RMSE ($121.3709$, $117.1427$, $116.6520$) y la matriz de los seis $p$ de DM frente al ARIMA, con sus `#>` reales. El bloque de Python sigue con los cuatro métodos de antes |
| 10 | `verifica_bloques_cap6.py` (B·P2) | Reescrito: (a) cada marca `#>` se contrasta por **fichas completas y en orden** con la salida de su bloque; un número anunciado con $d$ decimales casa con el de la salida que redondeado a $d$ da lo mismo; también `TRUE/FALSE/True/False`; se ignoran los índices de R (`[1]`, `[,2]`) y lo que sigue a `<-`; solo si la marca entera no casa, se recorta en un hueco de 3+ espacios antes de texto (el comentario de quien escribió el bloque: «#> 0.0713     ya no rechaza con d = 1»). (b) Python silencia todos los avisos salvo `ConvergenceWarning`, que se imprime en la salida de su bloque y **cuenta como fallo**. (c) R corre `--vanilla` sin precargar ninguna librería. (d) Todo corre en una carpeta temporal vacía distinta en cada ejecución (ya no `/tmp/verifica_cap6` fijo, ni `precalculo/`); Python con `-I -u` y la salida de error junto a la normal, para que avisos y mensajes caigan en su bloque. Casos fabricados (`r1b_fabrica.py`): `659.9 → 59.9` en una marca en línea, `origenes: 61 → 12`, `convergio: True → False`, y un ajuste que deja de converger: **los cuatro atrapados** (antes, los tres primeros pasaban). El endurecimiento destapó un fallo real del cap. 6: el bloque R del M7 anunciaba dos vectores como `[1] … [9] …` y R los imprime con nombres `h=1 … h=12`; corregido con la salida real |
| 11 | `ensambla_cap6.py` (B·P5) | Los segundos se leen del **mismo** `DATOS_CAP6` que se incrusta (`cap6_datos.js`), no de `cap6_evaluacion.json`; aborta si faltan `auto` o `sarima`, si queda **cualquier** `<!--DATO` en el HTML final (venga de las plantillas o de `chapter.js`), si el `DATOS_CAP6` incrustado no es el que se leyó, o si los segundos no aparecen en la prosa. Probado en una copia del árbol (`r1b_prueba_dato.py`): un marcador en `chapter.js` y una clave inexistente abortan |
| 12 | Reproducibilidad en `verifica_todo.py` (B·P6) | Guion nuevo `precalculo/comprueba_ensamblados.py`: copia `ensamblado/`, `Htmls_Series/`, `precalculo/`, `plantilla/` y `bibliografia/` (sin `_local/`) a una carpeta temporal, corre allí `ensambla_cap4/5/6.py` dos veces y compara byte a byte con el árbol, sin escribir en él. Los tres son reproducibles hoy; entra en `verifica_todo.py` como «capítulos 4, 5 y 6 reproducibles» (1.3 s) |

**Verificadores al cerrar, tras las correcciones**

- `verifica_todo.py` → **12 verificadores en verde** (el nuevo, «capítulos 4, 5 y 6 reproducibles»), código 0
  (`r1_verifica_todo.out`). Una primera pasada dio en rojo el de Tailwind en las doce páginas: Tailwind lee
  `ensamblado/**/*.py`, y una rebanada `html[_i:_j]` del ensamblador nuevo se leía como clase arbitraria
  (`[_i:_j]`) y cambiaba la hoja compartida; reescrita con `split`, la hoja vuelve a ser la de antes (lo encontré
  compilando en una copia del árbol y comparando selectores; sin tocar ninguna página).
- Verificador endurecido sobre el cap. 6: **488 de 488 fichas, 161 de 161 marcas, 0 `ConvergenceWarning`, 0 bloques con
  discrepancias**, código 0 (`r1_verifica_bloques.out`). Sobre los caps. 2–5, sin tocarlos: **394/394 (172 marcas),
  961/961 (295), 1273/1273 (375) y 1969/1969 (411)**, los cuatro con 0 avisos de convergencia y código 0
  (`r1_verifica_bloques_caps2a5.out`). Las cifras bajan respecto de la primera entrega porque ya no se cuentan los
  números del comentario que sigue a la salida. En su primera pasada el endurecimiento marcó en los caps. 3–5 dieciséis
  marcas (6, 5 y 5), todas por números del comentario («(> 1: estacionario)», «!= 0.9654 de R», «p < 0.01»…) o de una
  cabecera de nombres (`B1 B12 B13`), no por errores: lo
  que se corrigió fue el verificador (el recorte en el hueco), no los capítulos.
- Casos fabricados (`r1b_fabrica.out`): los cuatro, atrapados.
- Los 25 bloques, cada uno solo (`r1_bloques.out`): código 0, 0 `ConvergenceWarning`, **577 de 577** cifras.
- Reensamblado: md5 `3ce41153c7b3bd9814b5798b665179ed` dos veces; `comprueba_ensamblados.py`: caps. 4, 5 y 6
  idénticos en dos pasadas; caps. 1–5 idénticos a HEAD (`git diff --stat`: solo el HTML del cap. 6).
- Comparación de los JSON con HEAD (`r1_compara_json.out`): 12 827 → 13 255 hojas, 0 retiradas, 428 nuevas, 14
  distintas (segundos, fecha y el orden del Nilo).
- `audita_posicion_correcta.py` y `compila_tailwind.py --comprobar` en verde; `sin_literales_diagnostico.py`: 0
  coincidencias.
- Por HTTP (8765/9278, cerrados): los doce módulos a 1200 y 375 px, 0 errores de consola, 0 `.katex-error`, 0 `$`
  sueltos, 0 marcadores `DATO`; **las dos tablas ordenables caben a 1200 px (740/740)**; a 375 px se desplazan dentro de
  su marco (301/476), como las demás. El `tres-casos` del Nilo muestra «Escalón + AR(1)» y «Escalón» primeros
  (`r1_revisa.out`).

**Dudas que quedan** (además de las de arriba que sigan en pie: Nelder–Mead, la lección del ejemplo DM, la respuesta al
cap. 4, la fila de la deriva, la inferencia de la TRM, el paso 6 para la R5):
- El recorte del verificador en un hueco de 3+ espacios es un criterio de forma: una cifra errónea escrita *después* de
  ese hueco, tras texto, no se contrasta. Lo que va antes (la salida) sí, ficha a ficha.
- El verificador ahora descarga la TRM de la página del curso en los caps. 2–6 (ya no corre en `precalculo/`): sin red,
  fallaría. Es lo que le pasaría al estudiante.
- La DM de los escalones frente al naïve y la deriva usa el estimador de defecto (con Bartlett, los mismos órdenes de
  magnitud; el JSON guarda los dos).
