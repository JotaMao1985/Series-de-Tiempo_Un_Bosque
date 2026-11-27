# Capítulo 5 · ronda R4 «fuentes» · verificación independiente, lote B (M8–M11 y armazón)

Fecha: 2026-11-24. Verificador independiente B (subagente, contexto limpio): no redactó nada de esta ronda.
Leyó `CLAUDE.md`, `bibliografia/README.md` y, como modelo, `diagnostico/cap4/R4_verificacion_B.md` y sus guiones
`v4B_*`. No leyó `diagnostico/cap5/R4_cambios.md` ni nada de `bibliografia/_local/herramientas/cap5/` (salvo su propia
carpeta `verificacion/`) hasta terminar las secciones 1 a 8; la 9 es la comparación.

No toqué nada fuera de mis archivos: ni la prosa, ni `cap5.yml` (sin `verificado_por`: la firma está en
`comprobaciones/v4_firmas_B.txt`), ni el JS. Sin commits. Reensamblé una vez para comprobar el armazón (§6): la huella
md5 del HTML del cap. 5 fue `cd32f6f1…` antes y después, y la del cap. 6, `d6a949f6…`, igual a la de HEAD. Ningún literal
de fuente en este archivo salvo fragmentos de menos de 25 palabras.

Guiones y salidas: `comprobaciones/v4B_vuelca.py` → `bibliografia/_local/herramientas/cap5/verificacion/v4B_vuelca.out`
(fuera de git: lleva texto de los libros; cada entrada con su texto de hoy, su huella, su párrafo, sus citas visibles, el
literal y ±500 caracteres de la fuente en su localizador); `v4B_software.R` → `.out` (R 4.6.0, forecast 9.0.2, escrito
desde cero, con un algoritmo de Pascua distinto del del bloque); `v4B_software.py` → `v4B_software_py.out`
(statsmodels 0.14.6); `v4B_listas.py` → `.out` (listas por módulo, lista del capítulo y pie); `v4B_audita.out`,
`v4B_genera_referencias.out`, `v4B_bloques_cap5.out`.

## 1. Resultado

| | entradas |
|---|---|
| Lote B (`c5-m8-*` a `c5-m11-*`) | 124 (M8 21, M9 23, M10 20, M11 60) |
| Veredictos del registro | 53 `respaldada`, 27 `con-matiz`, 42 `propia`, 2 `pendiente` |
| **Firmadas** | **123** |
| **Sin firmar** | **1**: c5-m11-30 (`propia`) |

Las 124 huellas de prosa coinciden con `hash_texto` (comprobado también con `audita_citas.py --huella` en cuatro al
azar). Los 162 literales de mis entradas tienen la huella del registro y están en su página (PDF) o en la sección que dice
el localizador (FPP3 y ayudas de R); ninguno cae fuera de su sitio. Qué significa la firma: leí el pasaje en su contexto,
el veredicto, el localizador y la nota son correctos y la cita visible no cubre nada que la fuente no diga; en las
`propia` repetí la cuenta o la derivación (§4); en las dos `pendiente` el motivo es cierto: datos.gov.co no está en
`referencias.json` ni en `instantaneas.yml` (c5-m8-55), y de Shumway y Stoffer solo hay en caché la 3.ª edición, parcial;
en ella comprobé que §3.9 se titula «Multiplicative Seasonal ARIMA Models» y que el problema 3.38 pide ajustar un ARIMA
estacional a la serie de nacimientos de EE. UU., que es lo que dice hoy la fila de lecturas (c5-m11-56).

`git diff HEAD -- ensamblado/cap5/chapter.js` está vacío: la ronda no tocó quiz, autoevaluaciones ni simuladores.

## 2. Errores (algo que el estudiante lee mal o una cita pegada a lo que la fuente no dice)

| id o lugar | qué dice | qué dice la fuente | qué falla | propuesta de texto | Lo que hizo la sesión maestra |
|---|---|---|---|---|---|
| **c5-m11-30** (M11, nota bajo la tabla «SARIMA frente a lo que se usa hoy») · Bajo | «Las columnas "dónde brilla" y "dónde falla" no resumen competencias ni estudios: cada celda recoge lo que dice la fuente que cita» | La celda «dónde brilla» del ETS (c5-m11-15) dice, citando a Hyndman y Khandakar (2008, p. 12), que en los datos estacionales de la competencia M3 el ETS rindió mejor que el ARIMA: es el resultado de un estudio (Hyndman et al., 2002, que el artículo cita y no está en la biblioteca). Y la celda «dónde falla» del ETS empieza por «ets() no admite regresores» (c5-m11-87), que no cita nada: es `propia`, comprobada en R. | La nota se contradice con la tabla que tiene encima: el estudiante lee que las columnas no resumen competencias y, dos filas más arriba, una celda resume una. Y «cada celda» no es exacto. | «Las columnas "dónde brilla" y "dónde falla" no son un resumen propio de competencias ni de estudios: cada afirmación recoge lo que dice la fuente que cita —la única sin fuente, que `ets()` no admite regresores, se comprobó en R—; las cifras de la comparación de arriba…» Cambia la huella; la firmaría. | corregido por el redactor a petición de la maestra: el texto propuesto («no son un resumen propio de competencias ni de estudios: cada afirmación recoge lo que dice la fuente que cita —la única sin fuente, que `ets()` no admite regresores, se comprobó en R—…»); la celda de `ets()` sigue `propia` comprobada (c5-m11-87). Reverificar |

## 3. Juicios (firmadas; el veredicto se sostiene, pero algo debería cambiar)

| id o lugar | qué falla | propuesta | Lo que hizo la sesión maestra |
|---|---|---|---|
| **c5-m8-05** (M8) frente a **c5-m11-36** y la etapa «ajustar» del ciclo (`ensambla_cap5.py`) · Medio | La ronda cambió la regla de Ljung–Box a «$2m$ rezagos, o $n/5$ si este es menor» (FPP3 §5.4, bien leída). Pero el M8 da para USAccDeaths, con $n = 72$, «Ljung–Box($24$) con $p = 0.2477$»: con la regla que el propio capítulo enuncia tocarían $14$ rezagos ($72/5 = 14.4$). La conclusión no cambia: con 14 rezagos (fitdf 2) $p = 0.336$; con 12, 0.3245 (`Rscript` en §4). El mismo 0.2477 sale en el bloque de R del M8 y en el Ejercicio 2 del M11 (salida «0.0000 0.2477»). Es la única serie del lote con $n/5 < 2m$ (AirPassengers 28.8, TRM 27.6, co2 93.6). | O se dice en el M8 «Ljung–Box($14$) —el tope $n/5$ con $72$ meses— con $p = 0.336$» (y en los dos bloques `lag = 14`), o se avisa en una frase de que con $n = 72$ el tope deja 14 rezagos y el resultado no cambia. Cifras de R, ya calculadas; el registro de c5-m8-05 cambiaría de huella. Si los módulos 4 y 6 (lote A) dicen «al menos $2m$», revisar que digan lo mismo. | corregido por el redactor a petición de la maestra: la prosa añade que con 72 meses el tope $T/5$ deja 14 rezagos y Ljung–Box(14) da p = 0.336: la conclusión es la misma; el bloque de R del M8 lo imprime (salida real). Ejercicio 2 sin tocar, anotado para la R5. Reverificar |
| **c5-m10-09** (M10, «la lección central del módulo») · Medio | «…su verosimilitud se evalúa sobre $143$ observaciones; el airline … sobre $131$. Son *doce puntos de datos distintos*: los números no viven en la misma escala (§9.9)». FPP3 da otra razón (§9.6: la diferenciación cambia los datos sobre los que se calcula la verosimilitud). Los dos ajustes no comparten 131 datos y difieren en doce: uno ve $\nabla y_t$ y el otro $\nabla\nabla_{12} y_t$, series distintas. Leído tal cual, sugiere que bastaría igualar el número de puntos para poder comparar. Las cifras (143, 131) son correctas. | «…el airline usa $D=1$ y la evalúa sobre $131$. No son solo doce puntos menos: son datos distintos, la serie diferenciada de otra manera, y los números no viven en la misma escala (…, §9.9).» Puede añadirse la cita a §9.6. | corregido por el redactor a petición de la maestra: «No son solo doce puntos menos: son datos distintos, la serie diferenciada de otra manera (§9.6), y los números no viven en la misma escala (§9.9)», con la fuente §9.6. Reverificar |
| **c5-m10-57** (M10, cierre) · Bajo | «la respuesta del Módulo 11 es que el SARIMA sigue ganando». El M11 da una respuesta con matices: gana por RMSE medio a 12 y a 24 meses (16.81 frente a 22.38 de la armónica; 26.00 frente a 28.30), pero con el error del mes 12 la armónica (16.17) le gana (18.22). La nota del registro lo sabe; la prosa no. | «…en la comparación desde $61$ orígenes del Módulo 11, el SARIMA sigue por delante: el argumento de Fourier…» | corregido por el redactor a petición de la maestra: «desde 61 orígenes, … el SARIMA sigue por delante en el RMSE medio, aunque no en cada origen ni en cada mes del horizonte». Reverificar |
| **c5-m10-50** (M10) · Bajo | La cita (FPP3 §10.5) va pegada a un paréntesis con $m = 365.25$ y $m = 336$, que §10.5 no escribe (da 365, «aproximadamente 52» y 48). El 365.25 sí está en FPP3 (§2.1 y, como 365.25/7, §12.1); el 336 no aparece en la caché de FPP3. La nota lo reconoce. | O bien «$m = 365$» como en §10.5, o una segunda cita a §12.1 tras el 365.25; el 336 se queda como aritmética del capítulo ($7 \times 48$). | corregido por el redactor a petición de la maestra: 365 en lugar de 365.25 y el 336 fuera de la marca citada («con un patrón diario ($m = 48$) y otro semanal ($m = 336$)»); veredicto `respaldada`. Reverificar |
| **c5-m11-38** (M11, resumen) · Bajo | «Con $m$ grande, Fourier o STL; con $m$ pequeño, SARIMA (§10.5)»: §10.5 no habla de STL. La 3.ª fuente del registro (§12.1, STL con varios periodos) no se ve. | Añadir la cita visible a §12.1 (o a §3.6, «cualquier tipo de estacionalidad») tras «STL». | corregido por el redactor a petición de la maestra: «Fourier (§10.5) o STL (§12.1)». Reverificar |
| **c5-m11-35** (M11, resumen) · Bajo | «El airline es el punto de partida de este capítulo»: el bloque de R del M1 se abre con «# 0. El punto de partida: el ARIMA(0,1,5) con que terminó el Capítulo 4». Dos «puntos de partida» distintos. | «…es el modelo de referencia de este capítulo» (Módulos 5, 7 y 8). | corregido por el redactor a petición de la maestra: «es el modelo de referencia de este capítulo». Reverificar |
| **c5-m11-13** (M11, tabla, SARIMA «dónde falla») · Bajo | «intervalos que tienden a quedar estrechos (§9.8)»: FPP3 lo dice «como con la mayoría de los cálculos de intervalos de predicción»; no es un defecto propio del ARIMA y la fila del ETS no lo lleva. | «intervalos que, como casi todos, tienden a quedar estrechos» | corregido por el redactor a petición de la maestra: «intervalos que, como casi todos, tienden a quedar estrechos». Reverificar |
| **c5-m11-16** (M11, tabla, ETS «dónde falla») · Bajo | «sus errores de un paso se suponen ruido blanco» es un supuesto, no un fallo; la columna no dice por qué falla (la vieja, «no modela autocorrelación residual», sí lo decía, sin fuente). La nota lo explica bien. | «sus errores de un paso se suponen ruido blanco: la autocorrelación que quede no tiene dónde ir» | corregido por el redactor a petición de la maestra: «…se suponen ruido blanco: la autocorrelación que quede no tiene dónde ir»; pasa a `con-matiz`. Reverificar |
| **c5-m11-15** (M11, tabla) · Bajo | El resultado de la M3 es de segunda mano: Hyndman y Khandakar (p. 12) resumen a Hyndman et al. (2002). La cita visible es correcta (el artículo lo dice tal cual), como la de `?BJsales` en el cap. 4. Solo afecta a c5-m11-30 (§2). | Ninguna mientras `data-via` no exista. | corregido por el redactor a petición de la maestra: sin cambio (la propuesta era ninguna) |
| **Lecturas del M11** (c5-m11-53 a -57, -90) · Bajo | La tabla está tecleada con «Hyndman & Athanasopoulos» (con «&», como en el cap. 4) y da a Cryer y Chan el título «Time Series Analysis: With Applications in R», que es el de la portada (comprobado en `cryer2008time/p0001.txt`), mientras la ficha generada de la lista dice solo «Time Series Analysis» (la de `referencias.json`). | Igualar: o el subtítulo entra en Zotero, o la tabla usa el título de la ficha. Es de Zotero, no de la ronda. | corregido por el redactor a petición de la maestra: la fila de Cryer y Chan lleva el título de la ficha, *Time Series Analysis* (2.ª ed.); «Hyndman & Athanasopoulos» con «&», como en el cap. 4. c5-m11-90, reverificar |

### Observaciones sobre entradas firmadas (no impiden la firma)

- **La tabla «dónde brilla / dónde falla» (c5-m11-11 a -25).** Cada celda la respalda su cita: SARIMA (§9.1, §10.5,
  §9.8), ETS (§8.5, H&K p. 12, §9.10), armónica (§10.5, §12.1 con el ejemplo de la temperatura), Prophet (§12.2: los cuatro
  elementos, «estacionalidad fuerte y varias temporadas», «mucho más rápido que la DHR y completamente automático», «rara
  vez da mejor exactitud, como ilustran estos dos ejemplos»), NNAR (§12.4: rezagos como entradas, pesos «aprendidos» de los
  datos, relaciones no lineales complejas, intervalos por simulación con residuales remuestreados). La fila de los
  *transformers* ya no está y «RNN / LSTM» pasó a «Redes neuronales (NNAR)», que es lo que FPP3 trata.
- **Lecturas.** TBATS salió de la fila de §12.1: la palabra no aparece en ninguna página de la caché de FPP3 (3.ª ed.), y
  §12.1 trata STL con varios periodos y términos de Fourier con varios periodos, como dice ahora la fila. La fila nueva de
  Cryer y Chan (cap. 10) recoge los títulos de §10.2 a §10.5 (págs. del PDF 240, 243, 244 y 251). La de Box et al. ya no
  afirma nada de su contenido; las dos fuentes discrepan en el año (FPP3: 1970; Cryer y Chan escriben «primera edición …
  (1976)»), y la fila no da ninguno. c5-m11-10 dice «un libro de 1970» solo de la familia ARIMA, con FPP3 §9.12.
- **Ljung–Box «$2m$ con tope $T/5$»** (c5-m11-36): FPP3 §5.4 da $\ell = 2m$ para datos estacionales y $\ell = T/5$ si
  aquel es mayor, en el párrafo de Box–Pierce, y la de Ljung–Box se presenta como «relacionada» con la misma $\ell$. Bien
  leído y `con-matiz`. El único choque es el de §3 (USAccDeaths).
- **Regla de 2 puntos de AICc** (c5-m11-49): declarada convención del capítulo («la distancia que este capítulo toma por
  convención como insuficiente»); 180.200 − 178.209 = 1.991. Y el ejercicio advierte después que esa comparación es
  inválida (c5-m11-92).
- **`nsdiffs()`**: la historia del cambio de prueba por defecto ya no está en la prosa ni en el comentario del bloque
  («Y las pruebas de nsdiffs pueden discrepar»). c5-m11-91 cita `?nsdiffs` §Details: «seas» por defecto y umbral 0.64,
  literal en su sitio. En R: `nsdiffs(USAccDeaths)` 1 con «seas», 0 con «ocsb». Fuera del capítulo, la fuente del deck
  (`diapositivas/fuentes/capitulo_5.md:535`) sigue contando la historia con el NEWS de forecast.
- **TRM** (c5-m8-54 `propia`, c5-m8-55 `pendiente`): el promedio mensual lo hace `precalculo/genera_datos.R:101`
  (`aggregate(valor ~ mes, …, FUN = mean)`); la copia fija tiene 138 filas de 2015-01 a 2026-06; los HTML de los caps. 2,
  3 y 4 nombran el archivo 3, 2 y 3 veces. La procedencia (Superintendencia, datos.gov.co) no es obra de la biblioteca:
  `pendiente` correcto. Desapareció «la usa todo el mundo» y la frase sin fuente sobre el volumen y la volatilidad.
- **Hipótesis de mercados eficientes** (c5-m8-11, `con-matiz`): FPP3 §1.1 la presenta con el tipo de cambio; la prosa la
  atribuye «tal como la presentan … para los tipos de cambio» y separa el argumento del arbitraje mensual (c5-m8-60,
  `propia`). Bien separado.
- **«131 observaciones» del M9** (c5-m9-54): el bloque del M9 entrena con `window(ap, end = c(1958, 12))`: 120
  observaciones (107 efectivas tras las dos diferencias). «Sobre la muestra de entrenamiento» es correcto; el 131 era el
  $n$ efectivo de la serie completa.
- **c5-m9-08.** La nota da β̂ = 1.0844 en statsmodels. Con el ajuste por defecto (L-BFGS) obtengo 1.0764 y log-verosimilitud
  250.6002; con Nelder–Mead o Powell, o arrancando en los coeficientes de R, 1.0840–1.0844 y 250.6004. La verosimilitud es
  casi plana en esa dirección y L-BFGS para antes. La afirmación (el mismo modelo que `Arima(…, xreg = )`) se sostiene; los
  e.e. con `cov_type='approx'` son los de R (0.4462 y 0.0111).
- **c5-m9-58.** Sin `simple_differencing`, el modelo de AirPassengers tiene nobs 144 y `loglikelihood_burn` 13 (con la
  opción, 131), y θ̂ de USAccDeaths pasa de −0.4303 a −0.3924; con `initial_variance` 1e8 vuelve a −0.4304 y con 1e10 a −0.4303 (`v4B_software_py.out`).
- **c5-m11-02.** La columna $k$ usa `n_par` del JSON más «+ 11» para el STL (`chapter.js:1316`): ETS log 16, ETS cruda 17,
  armónica 16 (11 Fourier + 4 MA + deriva), STL 2 + 11 (el STL de entrenamiento es ARIMA(1,1,0) con deriva). Coincide.
- **c5-m11-04.** «Queda cuarto con las tres métricas»: empatado en el cuarto puesto con `auto.arima`, que elige el mismo
  airline; el calendario queda sexto también por MAE (41.45) y MAPE (8.95).

## 4. Propias repetidas (`v4B_software.R` → `.out`; `v4B_software.py` → `_py.out`)

Todas las cifras de las 42 `propia` del lote, y las de las `respaldada`/`con-matiz` que llevan cifras, se reproducen:

| entradas | resultado |
|---|---|
| c5-m8-01, -50 | USAccDeaths: n 72, 1973-01 a 1978-12; correlación media anual–rango anual 0.248 (AirPassengers 0.991) |
| c5-m8-02, c5-m11-47 | `ndiffs` 0 y 1 (kpss y adf; pp da 0 y 0); var(estacional STL)/var(serie) 0.799; sobre la serie ajustada por STL, `ndiffs` 1 con kpss, adf y pp; serie menos medias mensuales, 1; KPSS de nivel 0.198 → 0.817 (1.022 tras ∇12), crítico 0.463 |
| c5-m8-03 | statsmodels `kpss(regression='c', nlags=4)`: 0.1901, 0.8672, 0.0713; críticos 0.347 / 0.463 / 0.574 / 0.739 (con `nlags='auto'` la de ∇∇12 sería 0.2483, también sin rechazo) |
| c5-m8-04 | log(AP) 1 1 1 0; USAccDeaths 0 1 1 0; co2 1 1 1 1; TRM 1 1 0 0 |
| c5-m8-05 | ARIMA(0,1,1)(0,1,1)[12]: −0.4303 (0.1228), −0.5528 (0.1784), AICc 857.32, LB(24, fitdf 2) 0.2477; AirPassengers −0.4018 (0.0896), −0.5569 (0.0731); cocientes 1.37 y 2.44 |
| c5-m8-07, -09, -10, -58, -59, -53, -06 | TRM n 138, 2015-01 a 2026-06; nsdiffs 0/0; ρ̂ −0.0025, −0.0672, 0.0714, banda 0.1675; Φ̂ 0.0013, e.e. 0.0899, t 0.0146; AICc 1708.001 y 1705.941, nobs 137 y 137; `auto.arima` ARIMA(0,1,0); ancho del 95 % a 12 meses 1649.5 / 1655.6 (SAR) / 2325.4 (D = 1), razón 1.41, σ² ×1.99 |
| c5-m8-57, -08 | ACF de ∇log(AP) en 12/24/36: 0.841, 0.737, 0.657 (banda 0.164); en niveles 0.762, 0.521, 0.319 (log AP) y 0.637, 0.490, 0.225 (TRM) |
| c5-m8-56, -54 | el archivo existe y lo leen los bloques de R y de Python del M8; `genera_datos.R:101` |
| c5-m9-09 | días 28–31; 31/28 − 1 = 0.107 |
| c5-m9-11, -12, -60, -52 | AICc −483.2101 / −486.538 / −490.7221; BIC −474.77 / −475.35 / −476.83; β̂ log(días) 1.1157 (t 2.39) y 1.0840 (e.e. 0.4462, t 2.43); Pascua 0.0290 (t 2.60); t contra 1 0.1882; IC 0.21–1.96; e^0.029 − 1 = 2.94 %; Pascua 1949–1960 con otro algoritmo (Gauss): 2 en marzo (1951, 1959) y 10 en abril; ΔAICc 7.51; entrenamiento 120 obs. (107 efectivas); RMSE 43.18 y 45.48 |
| c5-m9-04 | meses de 31 días de 2015–2026: 21, 22 o 23 días de lunes a viernes (24, 25 y 35 meses) |
| c5-m9-57 | `Arima` en niveles y sobre las series diferenciadas a mano: −0.3337, −0.5206, 1.0840 frente a 1.0845, 0.029; loglik 250.601 y 250.600 |
| c5-m9-08, -58 | ver §3, observaciones |
| c5-m10-51, -04, -07 | 156 − 52 = 104; `auto.arima(z)` ARIMA(0,0,0)(0,1,0)[365], floor(800/1095) = 0; el cuerpo de `auto.arima` trae `max.P <- min(max.P, floor(serieslength/3/m))` y la gemela de `max.Q`; `fourier(K = 6)` con m = 12: 11 columnas, rango 11; ajuste armónico = 11 indicadoras (3.6·10⁻¹⁵) |
| c5-m10-54, -09, -58 | armónicas K = 1..6: AICc −359.18 … −521.22 (K = 5) y −521.45 (K = 6), nobs 143; airline −483.21 con nobs 131; diferencia 38.01; `stlm`: ARIMA(1,1,1) con deriva |
| c5-m11-04, -85, -07, -84 | RMSE/MAE/MAPE: ETS log 19.43/16.12/3.55, armónica 19.51/14.69/3.15, STL 35.48/30.29/6.33, SARIMA y auto.arima 43.18/39.45/8.52, calendario 45.48/41.45/8.95, ETS cruda 72.55, naïve 76.99; 43.18/19.43 = 2.22; sesgo = MAE y todos los observados por encima; crecimientos 10.3 … 3.4 (1958) … 11.2; sin 1958, 6.2 a 21.8; pronosticado 4.7/6.9 (SARIMA), 9.4/12.8 (ETS log), 10.6/13.1 (armónica) |
| c5-m11-89 | AICc de entrenamiento K = 1..6: −298.84 … −434.30 (K = 5), −433.79; RMSE con K = 5: 19.58 |
| c5-m11-05, -06, -08, -85 | orígenes 1954-12 a 1959-12: 61 (h = 12) y 49 (h = 24); RMSE medio 16.81 / 21.42 / 21.85 / 22.38 / 26.38 / 41.24; le ganan al SARIMA en 0 / 8.2 / 8.2 / 9.8 / 14.8 / 11.5 %; 14 orígenes sin el SARIMA primero, 12 entre 1957-05 y 1959-01; h = 24: 26.00 / 26.61 / 27.80 / 28.30 / 34.84 / 59.53 y 49.0 % del ETS log; mes 12: 18.22 / 15.96 / 16.27 / 16.17 |
| c5-m11-02, -87 | ETS(M,A,M) 16 parámetros y ETS(M,Ad,M) 17; `xreg` no está en `formals(ets)` y sí en `auto.arima` |
| c5-m11-42, -45, -46, -49, -51, -92, -93, -91 | co2: airline AICc 178.209 (nobs 455), (0,1,1)(0,0,1) 988.10 (nobs 467), LB p < 10⁻⁴; armónicas K = 4 180.200 (LB 0.0439), K = 5 0.0516, K = 6 0.0515; airline LB 0.4081; USAccDeaths: camino (a) (0,0,1)(0,1,1) LB 5·10⁻⁵; `nsdiffs` seas 1, ocsb 0 |
| c5-m8-60, -10, c5-m9-54, c5-m11-29, -35, -41, -48, -86, -57 (lectura) | argumentos o lecturas del capítulo: correctos tal como se enuncian (el de c5-m9-54 en condicional, sin contraste posible con un solo origen) |
| Ciclo (`ensambla_cap5.py`, etapa «estacional») | `formals(nsdiffs)$max.D` = 1: «no propone más de una por defecto» es cierto |

El 21.06 del RMSE medio de la armónica con búsqueda exhaustiva (prosa sin marca del M11) no lo recalculé: lo leí en
`salidas/cap5_sarima.json` (`armonica_exhaustiva.rmse_medio_h12` 21.056).

## 5. Cambios de prosa revisados (M8–M11, `git diff HEAD -- ensamblado/`)

Revisé con `--word-diff` los de `templates_7_9.html` (desde el M8) y `templates_10_11.html`, y los de `ensambla_cap5.py`.
Ninguno introduce un error, cambia el sentido de algo correcto ni rompe la voz impersonal («habrías respondido» →
«se habría respondido»); los ejercicios conservan su imperativo al estudiante, como antes. Ninguna cifra nueva sin R. En
particular, correctos y comprobados:

- M8: «la estacionalidad concentra la mayor parte de la varianza» (0.80); «Primero $D$, después $d$» ya sin «siempre» y
  con sus dos citas; «nada impide ajustar…» en lugar de «el error más caro»; «no se hace en niveles» en lugar de
  «nunca»; los mercados eficientes con FPP3 §1.1 y sin la frase del volumen.
- M9: el MCO ingenuo da «pruebas incorrectas y, en la mayoría de los casos, valores $p$ demasiado pequeños» (FPP3 §10.1)
  en lugar de «su error estándar es mayor»; «no se distingue del que predice la aritmética, aunque…» en lugar de «es el
  que predice»; «no asegura» en lugar de «no es»; «conocer o pronosticar los regresores»; «la muestra de entrenamiento»
  en lugar de 131; el comentario del bloque ya no atribuye el algoritmo de Pascua a nadie (las fechas que produce
  coinciden con las de otro algoritmo, §4).
- M10: «y es rápido» fuera; «el SARIMA no basta» en el comentario del bloque, en lugar de «no hay alternativa».
- M11: «la misma para todos los métodos» en lugar de «la única en la que son comparables»; la tabla de alternativas
  reescrita celda a celda (§3); la nota de las cifras; la retirada de la historia de `nsdiffs()`; «tres evidencias de
  tipos distintos»; la convención de 2 puntos; las lecturas.
- Ciclo (`ensambla_cap5.py`): «`nsdiffs()` no propone más de una por defecto (`max.D = 1`)» (comprobado) en lugar de
  «$D = 2$ es rarísimo»; la regla de Ljung–Box con tope $n/5$ (véase el choque con el M8 en §3); «describe lo que hace
  cada operador, no decide» sobre la varianza: correcto, aunque más vago que el anterior «repite lo que dice la ACF».

## 6. Armazón

- `python3 precalculo/genera_referencias.py --comprobar`: «capitulo-5-sarima.html: 183 citas, sin cambios»; cap. 6, 0 citas
  (`v4B_genera_referencias.out`).
- `python3 ensamblado/ensambla_cap5.py` deja el HTML con la misma huella (`cd32f6f1…`); después `ensambla_cap6.py` deja el
  cap. 6 idéntico a HEAD (`d6a949f6…`, la de `git show HEAD:`). La sección 0 trasladada a `ensambla_cap6.py` es la del
  cap. 5 de HEAD con los nombres cambiados (`PIE_TECLEADO_CAP6`, «armazón de citas del capítulo 5») y su comprobación
  final pasó al cap. 6; en `ensambla_cap5.py` la sustituye la sección 9b, que llama a `genera_referencias.genera()` al
  final y comprueba que estén las marcas, las citas, las listas, el pie y el CSS.
- `python3 precalculo/audita_citas.py`: solo F08 (159, todas `verificado_por` del cap. 5), ningún otro código
  (`v4B_audita.out`). Ningún A02 del cap. 5.
- `MPLBACKEND=Agg python3 precalculo/verifica_bloques_cap6.py --html Htmls_Series/capitulo-5-sarima.html`: 17 bloques de
  R y 14 de Python, 1536 de 1536 cifras anunciadas en la salida real (`v4B_bloques_cap5.out`).
- Listas (`v4B_listas.out`): en los 12 módulos la lista de fuentes tiene exactamente las obras citadas en él (M12 no cita
  y no tiene lista); 0 enlaces rotos (cada cita apunta a `ref-mN-clave` de su módulo), 0 citas vacías, y el `title`
  de cada cita es la ficha de la lista. M8: FPP3, Hyndman y Khandakar, R; M9: FPP3, forecast, R; M10: Cryer y Chan, FPP3;
  M11: las cinco. La lista del capítulo tiene las cinco obras citadas, ni una más, en el orden del cap. 4 corregido
  (FPP3 2021 → forecast 2026 → Hyndman y Khandakar 2008). Formato APA como en el cap. 4.
- Pie: bibliografía básica generada (Box et al. 5.ª 2015, Brockwell y Davis 3.ª, FPP3, Shumway y Stoffer 4.ª); su HTML
  es idéntico byte a byte al pie del cap. 4.
- Shumway y Stoffer y Box et al. aparecen en la tabla de lecturas del M11 sin cita visible (una `pendiente`, la otra
  apoyada en FPP3 y en Cryer y Chan), así que no entran en la lista del módulo: correcto según la regla; los dos están en
  el pie.

## 7. Fuera del lote, pero sobre lo mismo

- **Deck del cap. 5** (`Htmls_Series/diapositivas/fuentes/capitulo_5.md:1291–1299`): conserva las filas «RNN / LSTM» y
  «Transformers», la frase de que la LSTM no está instalada y (l. 535) la historia de `nsdiffs()`. El capítulo ya no
  las tiene. Decide Javier, como con la presa en el cap. 4.
- **Autoevaluación del M9** (`chapter.js:1513`, sin cambios en la ronda): «$t = (1.0840 - 1)/0.4462 = 0.1883$», mientras el
  bloque imprime 0.1882 (la cuenta con los redondeados da 0.1883; con los coeficientes exactos, 0.1882). Para la R5.
- La regla de Ljung–Box: si las entradas del lote A (c5-m4-24, c5-m6-04) dicen otra cosa, igualar.

## 8. Lo que no pude comprobar

- El 21.06 de la armónica exhaustiva a 61 orígenes (lo leí en el JSON; no reejecuté el generador).
- Los bloques de Python del M10 y del M11 (los ejecutó `verifica_bloques_cap6.py`, que da 1536/1536; no los rehíce a mano).
- No hice recorrido visual por HTTP (citas a 375 px, KaTeX en las celdas con cita): no estaba en el encargo y no arranqué
  servidores que el otro verificador pudiera estar usando.
- Que el número de la sección o el capítulo de la 4.ª edición de Shumway y Stoffer coincida con la 3.ª: no hay texto.
- `sin_literales_diagnostico.py`: mis archivos no dan ninguna coincidencia (la salida de `v4B_listas.py` solo imprime
  autores y año de cada ficha, porque el título del artículo de Hyndman y Khandakar coincide con su portada). La única
  coincidencia que queda es de `comprobaciones/v4A_difprosa.out`, del verificador A, por la misma ficha: no lo toqué.

## 9. Comparación con `R4_cambios.md` (leído al terminar las secciones 1 a 8)

**Coincidimos** en: la tabla «dónde brilla / dónde falla» (cada celda con su fuente; fuera los *transformers*; NNAR en
lugar de RNN/LSTM); TBATS fuera de §12.1; la fila de Cryer y Chan; Shumway `pendiente` con la numeración de la 3.ª;
Box et al. sin año; la regla de 2 puntos como convención; Ljung–Box con tope $T/5$ como lectura de FPP3 §5.4; la
retirada de la historia de `nsdiffs()`; la TRM (`propia` el promedio, `pendiente` la procedencia); el «131» del M9
(entrena con 120); que el deck conserva lo retirado (su punto 4); el armazón (cap. 6 igual a HEAD, solo F08,
1536/1536); y todas las cifras de las `propia` de mi lote.

**Difiero o añado:**

1. **c5-m11-30** (§2). La reescritura de la nota («no resumen competencias ni estudios: cada celda recoge lo que dice la
   fuente que cita») se contradice con la celda del ETS que la propia ronda escribió para resolver la tensión con
   Hyndman y Khandakar (la de la M3), y con la celda sin cita de `ets()`. No lo menciona.
2. **Ljung–Box en el M8** (§3). Aplicó el tope $T/5$ al M6, al resumen, al ciclo y a la fila de 36 rezagos del M7, pero
   no al Ljung–Box($24$) de USAccDeaths, con $n = 72$ (tope 14). La conclusión no cambia ($p = 0.336$ con 14).
3. **c5-m10-09** (§3). «Doce puntos de datos distintos» presenta la no comparabilidad como una cuestión de cuántos
   datos y no de qué datos (FPP3 §9.6). No lo menciona; su fila del registro lo repite («doce datos distintos»).
4. **c5-m10-57** (§3). Cambió el «sigue ganando» del M11 y del deck, pero el del cierre del M10 («la respuesta del
   Módulo 11 es que el SARIMA sigue ganando») queda; la nota del registro lo sabe.
5. **Bajos que no menciona**: el 365.25 y el 336 bajo la cita de §10.5 (la nota sí); la cita de §10.5 sobre STL en el
   resumen (c5-m11-38); «punto de partida» frente al comentario del bloque del M1 (c5-m11-35); los intervalos
   estrechos como fallo propio del SARIMA (c5-m11-13); el supuesto de ruido blanco en «dónde falla» (c5-m11-16); el
   título de Cryer y Chan en las lecturas frente a la ficha; el 0.1883 de la autoevaluación del M9 frente al 0.1882 del
   bloque.
6. **c5-m9-08**: el 1.0844 de la nota solo sale con otro optimizador o arrancando en los coeficientes de R; con el
   L-BFGS por defecto, statsmodels para en 1.0764 (la verosimilitud es casi plana). No afecta a la prosa.

## 10. Reverificación (2026-11-26)

Volví a leer las 12 entradas de `comprobaciones/r4_reverificar_B.txt` con el mismo método, sobre el HTML de hoy
(md5 `60914cd4…`, tras el cambio de c5-m6-07 del lote A): `v4B_vuelca.py` → `_local/herramientas/cap5/verificacion/`
(`v4B_revuelca.out` y el volcado completo `v4B_vuelca_2.out`). Las 124 huellas de mi lote coinciden con `hash_texto`;
comparando con el primer volcado, solo cambiaron (texto, cita, nota o fuentes) exactamente estas 12, y las otras 112
siguen como las firmé. Ningún literal fuera de su sitio. **Firmo las 12**, c5-m11-30 incluida:
`v4_firmas_B.txt` tiene ahora los 124 ids del lote.

| id | veredicto | lectura |
|---|---|---|
| c5-m8-05 | `propia`, firmo | Añade «con 72 meses, el tope $T/5$ deja 14 rezagos, y Ljung–Box(14) da $p = 0.336$». Recalculado: 72/5 = 14.4; LB(14, fitdf 2) 0.336 (`v4B_lb14.out`). El bloque de R imprime ahora `lag = 14` → `#> [1] 0.336`, y el verificador de bloques lo confirma (abajo). El Ejercicio 2 conserva el 0.2477 (anotado para la R5) |
| c5-m9-08 | `propia`, firmo | Solo cambió la nota: con `method='bfgs'` statsmodels da 1.0844 y llf 250.6004; con el L-BFGS por defecto, 1.0764 y 250.6002 (`v4B_software_py.out`, ahora también con bfgs). Correcta |
| c5-m10-09 | `respaldada`, firmo | «No son solo doce puntos menos: son datos distintos, la serie diferenciada de otra manera (§9.6), y los números no viven en la misma escala (§9.9)». Cada cita respalda lo que tiene pegado; la fuente nueva (§9.6) tiene su literal en su sitio |
| c5-m10-50 | `respaldada`, firmo | Bajo la cita de §10.5 quedan 52, 365 y 48, los tres en la fuente; el 336 queda tras la cita, como aritmética del capítulo |
| c5-m10-57 | `propia`, firmo | «…sigue por delante en el RMSE medio, aunque no en cada origen ni en cada mes del horizonte»: cierto (16.81 frente a 21.42–41.24; le ganan en el 8.2–14.8 % de los orígenes; con el error del mes 12 queda cuarto) |
| c5-m11-13 | `respaldada`, firmo | «intervalos que, como casi todos, tienden a quedar estrechos»: es lo que dice FPP3 §9.8 |
| c5-m11-16 | `con-matiz`, firmo | «…se suponen ruido blanco: la autocorrelación que quede no tiene dónde ir»; el matiz de la nota (la consecuencia es lectura del capítulo) es el correcto |
| c5-m11-30 | `propia`, firmo | Con el texto propuesto: «no son un resumen propio… cada afirmación recoge lo que dice la fuente que cita —la única sin fuente, que `ets()` no admite regresores, se comprobó en R—». Comprobado sobre la tabla de hoy: es la única afirmación sin cita, y la celda de la M3 ya no contradice la nota |
| c5-m11-35 | `propia`, firmo | «modelo de referencia de este capítulo»: ya no choca con el «punto de partida» del bloque del M1 |
| c5-m11-36 | `con-matiz`, firmo | «o $T/5$ si este es menor», la notación de FPP3 §5.4; literales en su sitio |
| c5-m11-38 | `con-matiz`, firmo | «Fourier (§10.5) o STL (§12.1)»: cada cita sobre lo suyo; §12.1 respalda STL con varios periodos |
| c5-m11-90 | `respaldada`, firmo | El título de la fila es el de la ficha, *Time Series Analysis* (2.ª ed.); los cuatro títulos de sección del cap. 10 en sus páginas |

Armazón, de nuevo: reensamblar deja el cap. 5 con la misma huella (`60914cd4…`) y el cap. 6 idéntico a HEAD
(`d6a949f6…`); `genera_referencias.py --comprobar`: 185 citas en el 5, sin cambios (`v4B_genera_referencias_2.out`);
listas (`v4B_listas_2.out`): las 12 de módulo con exactamente sus obras, 0 enlaces rotos, `title` = ficha; la §9.6
nueva del M10 es de FPP3, que ya estaba en su lista; la del capítulo, las mismas cinco obras; `audita_citas.py`: solo
los 159 F08 (`v4B_audita_2.out`).
`verifica_bloques_cap6.py --html …capitulo-5…`: 1615 de 1615 cifras en la salida real, 0 bloques con discrepancias
(`v4B_bloques_cap5_2.out`): el `#> [1] 0.336` del bloque del M8 es la salida real. `sin_literales_diagnostico.py`: 0.
