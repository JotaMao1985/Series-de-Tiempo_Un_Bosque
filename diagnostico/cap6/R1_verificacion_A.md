# Capítulo 6 · R1 · verificación independiente A (lente: el capítulo como texto de estadística)

- **Objeto:** el diff sin commit sobre `911495b` en `ensamblado/cap6/`, `precalculo/genera_cap6.R`, `ensamblado/ensambla_cap6.py` y el HTML reensamblado. Las líneas son de la **fuente** (`T13` = `templates_1_3.html`, `T46`, `T79`, `T1012`, `JS` = `chapter.js`).
- **Método:** recálculo con código propio, sin reutilizar `genera_cap6.R` ni los `r1_*` (leídos solo al final, para comparar). Entorno: R 4.6.0, forecast 9.0.2; Python 3.10 (mambaforge), numpy 2.2.6, statsmodels 0.14.6, scikit-learn 1.7.2.
- **Guiones** (en `diagnostico/cap6/comprobaciones/`): `vA_comprobaciones.R` → `.out` (M1–M10: razones, `biasadj`, intervalos de `meanf`/`rwf`, sMAPE y MASE de la TRM, $Q$ por entrenamiento, los cinco montajes de la fuga con código propio, `auto.arima` en 61 orígenes, DM con los dos estimadores, $\sigma$ de los intervalos, TRM, Nilo con los modelos del escalón, año del quiebre por origen); `vA_comprobaciones.py` → `vA_comprobaciones_py.out` (DM en Python contra `dm.test` de R, potencia en 2000 réplicas, `TimeSeriesSplit`); `vA_m1_python.py` → `.out` (convergencia del bloque del M1); `vA_nilo_deriva.R` → `.out` (qué ganó la deriva en 1951–1970); `vA_meanf.R` → `.out` (forma del intervalo de `meanf`).
- No se revisó el render en el navegador ni se reejecutaron `verifica_todo.py` ni `verifica_bloques_cap6.py` (fuera de esta lente).

## 1. Hallazgos del par académico y de la tabla de §1

| Id | Fuente | Veredicto | Evidencia (propia) |
|---|---|---|---|
| M1 paso 4, $k=20$, $n=60$ | T13:215 | corregido bien | $(1+1/3)/(1-1/3) = 2$ |
| M1 paso 5, RMSE frente a ECM | T13:217–221 | corregido bien | $\sqrt{1.0282} = 1.014$ |
| M1 nota del AICc | T13:231–236 | corregido bien | redacción coherente con la tabla del M1 (mismos datos, $d$, $D$ y transformación) |
| M1 bloque Python sin converger | T13:139–185 | corregido bien | L-BFGS: `converged False` en la serie completa (1 aviso); Nelder–Mead: `True/True`, coef. `[-0.4018 -0.5569]`, `10.7147`, `43.1861` (`vA_m1_python.out`). El ajuste 1949–58 sí converge con L-BFGS; «se detiene aquí» se refiere al de la serie completa, aceptable |
| M2 la media también es un ARIMA; la deriva tiene otro intervalo | T13:279–287 | corregido con problema (menor) | deriva: $302.91$ frente a $276.32$ ✓. Pero `meanf` **también** suma la incertidumbre de la media estimada: su semiancho es $t_{0.975,n-1}\,s\sqrt{1+1/n} = 188.78$ frente a $1.96\,\sigma = 186.08$ del ARIMA$(0,0,0)$ (`vA_meanf.out`). «La deriva es la excepción» es inexacto: la deriva es la única cuyo intervalo cambia de **forma** |
| M3 `biasadj` multiplica | T13:452–460 | corregido bien | $\max|f_1/f_0 - (1+\sigma_h^2/2)| = 2\cdot10^{-16}$; sumar daría hasta $5.26$ de diferencia |
| M3 conclusión MAE/RMSE | T13:455–460 | corregido bien | partición: MAE $39.45 \to 37.10$, RMSE $43.18 \to 40.59$; 61 orígenes: MAE $14.29 \to 14.33$, RMSE $18.92 \to 19.05$. La frase sobre la pérdida esperada es correcta |
| M4 sMAPE de los retornos | T46:188; JS:1140 | corregido bien | $168.2965$ (fórmula propia). $121.83$ es el APE de un mes |
| M4 asimetría en una observación | T46:191–200 | corregido bien | $y=100$: $\hat y=50 \to 66.67$, $\hat y=150 \to 40$; par intercambiado $66.67/66.67$ |
| M4 MASE $0.6062$ con $m=1$ | T46:79; JS:1006, 1143–1145 | corregido bien | $m=1$: $0.6062$; $m=12$: $0.6116$; MAE media $2.1698$, naïve fijo $5.4848$ |
| M4/M9 bloques que leían `salidas/datos_series.json` | T46:132–139, 169–175; T79:627–632, 663–668; T1012:264 | corregido (no ejecutado por mí) | ahora leen el CSV publicado (idéntico a la copia del precálculo, según el par) y el Nilo de `get_rdataset`. No verifiqué la URL de respaldo |
| M5 «$Q$ es constante» | T46:240–244 | corregido bien; cifras sin generador | $Q = 23.0167$ (72 meses) y $30.45$ (132) ✓; **no están en `cap6_evaluacion.json`** (véase §3) |
| M5 «salvo que la serie sea constante» | T46:224–225 | corregido bien | — |
| M6 optimismo atribuido al $k$-fold | T46:411–415, 423–448, 453–458; JS:1173 | **corregido con problema** | reproduzco la tabla entera con código propio: $k$-fold $-21.8/+40.0/+58.0/+37.0/+99.0\,\%$, origen móvil $+13.6/+42.9/+48.2/+38.2/+98.1\,\%$. «Cuatro de los cinco», «entre un 38 y un 98 %» y «en dos de ellos más que el $k$-fold» salen. Pero (a) «Con una regresión sobre rezagos el problema no aparece» (T46:446–448; retro de Q4, JS:1173) contradice la última columna de la misma tabla: el origen móvil promete $0.0337$ frente a $0.0391$, $+13.6\,\%$; (b) «el bloque final cae en niveles … que ningún entrenamiento había visto» (T46:443–444): solo **6 de los 24** meses del bloque final superan el máximo de $\log$ del desarrollo ($6.2246$); lo nuevo es que cada mes queda por encima de su estación anterior (extrapolar la tendencia), no el nivel en sí |
| M6 Q4 «tres de los cinco» | JS:1157 | corregido bien | cuatro |
| M6 dos definiciones de optimismo | T46:423–424, 472–473; JS:557 | corregido bien | $75.21/16.20 - 1 = 3.643$ |
| M6 `poly()` ortogonal | T46:571–572 | corregido bien | — |
| M6 `TimeSeriesSplit` | T46:535–540; JS:1167 | corregido bien | `n_splits=4`: entrenamiento 20→80, prueba fija 20; `test_size=12` fija la prueba (`vA_comprobaciones_py.out`) |
| M7 $71/60$ con `initial` | T79:107–109 | corregido bien | `tsCV(…, initial = 71)`: 72 errores en $h=1$, 61 en $h=12$, primer origen 72 |
| M7 bloque Python | T79:170–210 | corregido (no ejecutado por mí: 61 ajustes NM) | «coinciden en las cuatro primeras cifras» casa con $18.9153$/$18.9154$ y $16.8122$/$16.8123$ anunciados |
| M7 ciclo «vuelve a la etapa 2» | `ensambla_cap6.py`:307–309 | corregido bien | — |
| M8 `auto.arima` «el mismo modelo» | T79:277–280, 320–324 | corregido bien | mi recuento: $(2,0,0)(0,1,1)_{12}$ 44, airline 17; 45.9 %; $p = 0.9662, 0.4245, 0.2744$ |
| M8 ETS a $h=12$ según el estimador | T79:313–319, 370–378 | corregido bien | acf $\text{DM}=3.5558$, $p=0.0007$; Bartlett $1.1576$, $p=0.2516$; naïve estacional $0.0600$/$0.0380$ |
| M8 tiempos | T79:250–252, 323; T1012:40; JS:1240 | corregido bien | leídos de los datos (`ensambla_cap6.py`:366–378); HTML: $123.96$/$0.45$, «unas 275 veces»; mi máquina: 121.8 s para `auto.arima` |
| M8 DM en Python | T79:389–440 | corregido bien | $h=1$: $\text{DM}=-1.4415$, $p=0.1546$, idéntico a `dm.test` de R sobre los mismos vectores; $\operatorname{var}(d)$ $204\,654.0$/$9\,355.6$; 100 y 93 rechazos de 2000; potencia teórica $\approx 5.4\,\%$ ($z\approx0.19$). La lección («con pérdida cuadrática el término común no se cancela») es correcta: un $t$ sobre $e_1-e_2$ da $p=0.0007$. El retroceso a $h=1$ si $V\le 0$ imita a R |
| M8 «% de orígenes que gana» | T79:292, 278–279 | corregido bien | — |
| M8 «cuatro referencias» | T79:308 | corregido bien | $h=1,6$: los cuatro primeros rivales con $p\le0.0038$ |
| M9 «casi una desviación típica» | T79:544–548; JS:1200–1202 | corregido bien | sesgo $38.68$, $\sigma_{95}$ media $31.84$, $1.215\sigma$ |
| M9 «ocho métodos» con siete filas | T79:531 | corregido bien | fila de la deriva: $+0.07$, $63.4$, $79.5$, $243.0$, $485.5$ ✓; RMSE $80.79$, $\sigma$ $61.99$ ✓ |
| M9 colas gruesas y el 95 % | T79:572–577; T79:676–681 | corregido bien | residuales del ARIMA$(0,1,0)$ ($n=138$): $3.62\,\%$ y $2.17\,\%$. El bloque Python imprime $2.1898$ porque usa `diff` ($n=137$); la misma discrepancia ya existía con $3.62$/$3.6496$ |
| M9 Winkler «el más estrecho que acierta» | T79:495–499 | corregido bien | — |
| M10 escala del MASE de la TRM | T1012:118–126 | corregido bien | $Q_{12} = 258.4537$, $Q_1 = 82.9657$; MASE del naïve por $h$ $0.43 \ldots 1.60$, $>1$ desde $h=5$; entrenamiento hasta 2022-06; MAE de los cambios a 12 meses: $258.5$ en el entrenamiento y $414.5$ en los orígenes (lo de «la TRM se movió más» sale) |
| M10 celda vacía de DM | T1012:99–105 | corregido bien | pronósticos idénticos (máx. dif. 0); `dm.test` se detiene con «Variance of DM statistic is zero» con los dos estimadores |
| M10 fechas del Nilo | T1012:131–133, 142–143; JS:1265, 1278–1281 | corregido; el mecanismo nuevo es imprecisión | entrenamiento 1871–1950, prueba 1951–1970, 52 años; pendiente de la deriva $-2.9114$; MCO 1951–70 $-3.1827$ (véase §3) |
| M10 lo atribuido al cap. 4 | T1012:131–137, 194–198; JS:892 | corregido bien | cap. 4 l. 5186–5202 y 5857–5880: cinco modelos, naïve $123.06$ primero, escalones $127.99$/$128.31$, «no sobreinterpretarlo», la duda «diferenciar o modelar el escalón» se deja al cap. 6, $\hat\theta=-0.8741$ |
| M10 «solo a un mes vista» | T1012:89–93 | corregido bien | $0.0500$/$0.0246$ (JSON) |
| M11 «sin ningún aviso» | T1012:361–371; JS:952 | corregido bien | — |
| M11 «260 cifras contrastadas» | T1012:404–407 | corregido bien | el verificador lee ahora las marcas en línea (`verifica_bloques_cap6.py`:54–69) |
| M12 E1, empate airline/`auto` | T1012:606–608 | corregido bien | — |
| Lecturas: FPP3 §5.2; Shumway | T1012:852–862 | corregido con problema (menor) | 3.ª ed. en caché: §3.5 *Forecasting*, §3.7 *Integrated Models for Nonstationary Data* (con pronóstico de la caminata con deriva) ✓. Pero la cabecera del capítulo sigue citando la 4.ª ed. (2017) (`ensambla_cap6.py`:106): dos ediciones en la misma página |

## 2. Lo nuevo del M10: los modelos del escalón en 36 orígenes

| Pregunta | Veredicto | Evidencia |
|---|---|---|
| ¿Misma especificación que el cap. 4? | sí | `genera_cap4.R`:388–391 usa `Arima(ent, order = c(0,0,0) / c(1,0,0), xreg = escalón)` y `xreg = rep(1, h)`, el mismo método CSS-ML que `genera_cap6.R`:197–202. Con `method = "ML"` sale lo mismo ($117.1427$ y $116.6519$) |
| Cifras | salen | RMSE $117.1427$ y $116.6520$; a $h=5$, $119.96$ y $120.08$ frente a $130.43$; cobertura 95 % $97.2\,\%$; Winkler $592.30$ y $591.89$; DM contra el ARIMA $p$ de $0.3928$ a $0.8575$ (acf) y de $0.34$ a $0.86$ (Bartlett); `auto.arima` elige $(1,1,1)$ en 33 de 36 orígenes. Bloque R de T1012:248–259 consistente |
| ¿Fuga? | no | primer origen 1930, último 1965: el escalón está siempre dentro del entrenamiento; el regresor del pronóstico es 1, cosa que se sabe en el origen; el año 1899, estimado por MCO **con solo el entrenamiento de cada origen**, sale 1899 en los 36 |
| «La ventaja se concentra en los horizontes largos» | sale | a $h=1$ el escalón solo pierde ($114.03$ frente a $112.31$) |
| «Las dos superan con claridad al naïve y a la deriva» (T1012:153–154) | **no sale** | DM de los escalones frente al naïve: $p = 0.10, 0.13, 0.04$ ($h = 1, 3, 5$); frente a la deriva: $0.09, 0.10, 0.02$; solo a $h=5$ (y el AR(1) frente a la deriva a $h=1$, $0.047$). Quien sí los supera a los tres horizontes es el ARIMA$(1,1,1)$ |
| «Su banda no se ensancha» | sale para el escalón solo | el escalón + AR(1) pasa de $249.7$ a $252.8$ entre $h=1$ y $h=5$: prácticamente constante |

## 3. Errores nuevos o cosas que no casan

| Id | Fuente | Clase | Qué | Evidencia |
|---|---|---|---|---|
| N1 | T1012:153–154 | imprecisión | «las dos superan con claridad al naïve y a la deriva» | §2: solo significativo a $h=5$ |
| N2 | T46:446–448; JS:1173 | imprecisión | «con una regresión sobre rezagos el problema no aparece» junto a una columna nueva que da $+13.6\,\%$ para ese mismo modelo | §1, M6 |
| N3 | T1012:142–147; JS:1278–1281 | imprecisión | «allí la recta acertó por coincidencia»: en 1951–1970 la deriva gana al naïve por un $0.63\,\%$ ($122.28$ frente a $123.06$; DM ilustrativo $p=0.93$), y en retrospectiva la mejor constante da $122.38$ y la mejor recta MCO $121.00$. Los siete métodos quedan dentro del ruido de un tramo de 20 años, que es la lección que pide la pista de Q8; la coincidencia de pendientes explica a lo sumo por qué la deriva **no perdió**, no que acertara. Además, la comparación pone una pendiente de extremos ($-2.91$) junto a una de MCO ($-3.18$); con el mismo estimador en los dos tramos serían $-4.26$ frente a $-3.18$ (MCO) o $-2.91$ frente a $-0.21$ (extremos) | `vA_nilo_deriva.out`; `vA_comprobaciones.out` § Nilo |
| N4 | T46:243; T1012:145; T79:567; JS:1145, 1281 | imprecisión (norma dura 1) | cifras nuevas de la prosa **sin generador ni bloque**: $23.02$ y $30.45$ (M5), $-2.91$ y $-3.18$ (M10 y Q8), $5.48$ (retro de Q3). No están en `cap6_evaluacion.json`. Las de la deriva en el M9 ($80.79$, $61.99$) y las de la TRM sí lo están | grep del JSON |
| N5 | T46:443–444 | menor | «niveles que ningún entrenamiento había visto»: 6 de 24 meses | §1, M6 |
| N6 | T13:285–287 | menor | `meanf` también suma la incertidumbre de estimar la media | `vA_meanf.out` |
| N7 | T1012:39–40 | menor | «a $h = 12$ la ventaja deja de ser significativa», cuando el M8 dice ahora que contra el naïve estacional con Bartlett $p=0.038$; mejor «deja de ser clara» | JSON `backtest.dm` |
| N8 | `ensambla_cap6.py`:106 frente a T1012:861 | menor | Shumway, 4.ª ed. (2017) en la cabecera y 3.ª en Lecturas | — |
| N9 | JS:990–992, 953–960 | menor (para la R5) | el paso 6 del taller (pliegues aleatorios sobre **la matriz de rezagos**) sigue marcado como fallo, ahora con una retro que cita el polinomio en $t$; el M6 y la Q4 dicen que con rezagos el $k$-fold no promete de más. La retro se reescribió en esta ronda sin resolver la contradicción | — |
| N10 | JS:1243 | menor (preexistente, en `ejercicios.md`) | Q7: «diferencia de $1.71$»; $20.6335 - 18.9154 = 1.7181 \to 1.72$ | `vA_comprobaciones.out` § M8 |

Coherencia comprobada sin problema: resumen del caso 1 (T1012:36–41) y ciclo (`ensambla_cap6.py`), salvo N7; ningún resto de «el mismo modelo», «270», «118.61», «se cancela», «justo después», «121.8», «tres de los cinco», «vecinos temporales» ni «le suma» en el HTML; el `<!--DATO:…-->` no queda sin sustituir; la nota del aviso de `dm.test` (T79:327–333) casa con el nuevo `dm_test` de Python.

## 4. Problemas, por gravedad

**Error:** ninguno. Todos los errores del par quedaron corregidos y sus cifras se reproducen con código propio.

**Imprecisión**
1. **T1012:153–154 (N1).** «Las dos superan con claridad al naïve y a la deriva». Propongo: «las dos tienen menos error que el naïve y la deriva, aunque frente a ellos el contraste solo es significativo a $h = 5$», o retirar «con claridad»; y que `genera_cap6.R` guarde esos DM.
2. **T46:446–448 y JS:1173 (N2).** Propongo: «con una regresión sobre rezagos el $k$-fold se queda corto, y el origen móvil promete de más solo un $13.6\,\%$: el modelo pronostica desde el nivel reciente y lo sigue cuando sube».
3. **T1012:142–147 y JS:1278–1281 (N3).** Cambiar «acertó» por algo que diga el tamaño real: en la partición los métodos quedan a menos de un $2.5\,\%$ entre sí y ni la mejor recta en retrospectiva bajaría de $121$; la pendiente parecida solo explica que la deriva no perdiera. O decir con qué estimador está cada pendiente.
4. **N4.** Sacar de `genera_cap6.R` $Q$ con 72 y con 132 meses, las dos pendientes del Nilo y el MAE del naïve fijo de los retornos ($5.48$), y comprobarlas con el verificador.

**Menor:** N5 (T46:443–444, decir «por encima de lo que cada mes había alcanzado»), N6 (T13:285–287, la media también suma $\sqrt{1+1/n}$; la deriva es la única que cambia de forma), N7 (T1012:39–40, «deja de ser clara»), N8 (`ensambla_cap6.py`:106, unificar la edición de Shumway, R4), N9 (JS:990–992, R5), N10 (JS:1243, $1.72$).

## 5. Comparación con `R1_cambios.md` (leído después)

El registro dice lo mismo que encontré en cifras (E1–E7 y la tabla de imprecisiones). No menciona N1 (lo presenta como hecho en su l. 180), N2, N3, N4 (en su l. 130 da las cifras del M5 como medidas en `r1_comprobaciones`, no en el generador), N7 ni N10. N9 lo deja para la R5 a sabiendas (sus l. 225–229 y 263).
