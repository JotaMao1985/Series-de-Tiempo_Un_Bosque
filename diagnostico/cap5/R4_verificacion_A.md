# Capítulo 5 · ronda R4 «fuentes» · verificación independiente, lote A (M1–M7)

Fecha: 2026-11-24. Verificador independiente A (subagente, contexto limpio): no redactó nada de esta ronda. Leyó
`CLAUDE.md`, `bibliografia/README.md` y, como modelo, `diagnostico/cap4/R4_verificacion_A.md` y sus guiones
`v4A_*`. **No leyó `diagnostico/cap5/R4_cambios.md` ni nada de `bibliografia/_local/herramientas/cap5/` (salvo su
propia carpeta `verificacion/`) hasta terminar las secciones 1 a 6**; la 7 es la comparación. Tampoco abrió las
salidas de los lectores en `comprobaciones/r4_software/`: todas las cifras las repitió con guiones propios.

No tocó prosa, plantillas, `bibliografia/contraste/cap5.yml` (sin `verificado_por`: las firmas van en
`comprobaciones/v4_firmas_A.txt`) ni nada fuera de sus archivos. Sin commits. Reensambló los caps. 5 y 6: mismas
huellas md5 antes y después (`comprobaciones/v4A_cadena.out`).

## 1. Resultado

| | entradas |
|---|---|
| Lote (c5-m1-* a c5-m7-*) | 116: 38 `respaldada`, 41 `con-matiz`, 37 `propia`, 0 `pendiente` |
| **Firmadas** | **112**: 38 `respaldada`, 39 `con-matiz`, 35 `propia` |
| **Sin firmar** | **4**: c5-m1-01, c5-m6-53 (juicios de peso medio, §3), c5-m4-11 y c5-m1-09 (juicios menores, §3) |

No encontré ningún **error** en el sentido del §2: ninguna frase con cita visible enseña lo contrario de su fuente.
Los cuatro sin firmar son frases cuya fuente, o cuyo cálculo, dice menos que la prosa.

Método por entrada (`comprobaciones/v4A_vuelca.py`; su salida lleva texto de libros y está en
`bibliografia/_local/herramientas/cap5/verificacion/v4A_vuelca.out`, fuera de git): el texto de la afirmación **tal
como está hoy** en el HTML con su huella (**los 116 `hash_texto` coinciden**; las 116 marcas de M1–M7 tienen entrada y
ninguna entrada falta en el HTML), sus citas visibles, el literal de `_local/citas/cap5.yml` y ±500 caracteres de la
fuente alrededor, en la página del PDF indicada (o la siguiente) o en la sección acotada como la acota el auditor.
**Todos los literales están en su sitio**; los tres que caen en la página siguiente tienen localizador `pp. 230–231` o
`pp. 240–241`, que la cubre. Cada pasaje lo leí y lo comparé con la frase **en su párrafo**
(`comprobaciones/v4A_texto.py`). Comprobé el número impreso de todas las páginas citadas de Cryer y Chan, Shumway y
Stoffer (3.ª) y Hyndman y Khandakar: todas coinciden; la p. 109 de Cryer y Chan (apertura del cap. 6, sin número) cae
entre la 107 y la 110, con la 108 en blanco fuera del PDF.

Las 37 `propia`, y las cifras de R de las citables, las repetí con guiones propios: `comprobaciones/v4A_software.R` →
`.out` (R 4.6.0, forecast 9.0.2, tseries 0.10.62) y `v4A_software.py` → `v4A_software_py.out` (statsmodels 0.14.6).
Todo coincide (§4), con una salvedad de alcance en c5-m1-01 (§3).

## 2. Errores (la frase, con su cita visible, enseña algo que la fuente no dice)

Ninguno en M1–M7.

| id | qué dice | qué dice la fuente | qué falla | propuesta | Lo que hizo la sesión maestra |
|---|---|---|---|---|---|
| — | — | — | — | — | |

## 3. Juicios (el veredicto, el localizador, la nota o la prosa deberían cambiar)

| id | qué dice la frase | qué dicen la fuente o R | qué falla | propuesta | Lo que hizo la sesión maestra |
|---|---|---|---|---|---|
| J1 · **c5-m1-01** (`propia`, **Medio**, sin firmar) | «El mejor modelo ARIMA no estacional sobre log(AirPassengers), un ARIMA(0,1,5) elegido por búsqueda exhaustiva…» | R: `auto.arima(seasonal = FALSE, stepwise = FALSE, approximation = FALSE)` da el (0,1,5), **pero dentro de su tope `max.order = 5`** (p + q ≤ 5), que la nota menciona y la prosa no. Sin ese tope (`max.p = max.q = 5`, `max.order = 10`) elige un ARIMA(3,1,3) con deriva, AICc −288.41; el `Arima(ap, c(3,1,3))` sin deriva da −282.59; el (0,1,5), −261.45. El (3,1,3) también deja ρ̂12 = 0.717 y ρ̂24 = 0.620 | «El mejor» es falso sin el tope: hay ARIMA no estacionales con AICc 21 a 27 puntos mejor. La conclusión del párrafo (lo que sobra está en los múltiplos de 12) **no cambia**. La misma frase, sin marcar, está en el M7 (l. 5397: «Allí el mejor ARIMA no estacional sobre esta misma serie era un ARIMA(0,1,5)») | «El ARIMA no estacional que eligió el Capítulo 4 sobre log(AirPassengers) con búsqueda exhaustiva —dentro del tope de cinco términos ARMA de `auto.arima()`—, un ARIMA(0,1,5), dejaba…». En el M7: «Allí el ARIMA no estacional elegido era un ARIMA(0,1,5)». En la `afirmacion`, añadir «con su tope p + q ≤ 5» | corregido por el redactor a petición de la maestra: la propuesta: «El ARIMA no estacional que se eligió allí … con búsqueda exhaustiva —dentro del tope de cinco términos ARMA de `auto.arima()`—»; el M7, «el ARIMA no estacional elegido»; afirmación y nota con el tope y el (3,1,3). Reverificar |
| J2 · **c5-m6-53** (`con-matiz`, **Medio**, sin firmar) y c5-m6-07 (firmada) | «Los cuatro primeros están dentro de 1.7 puntos de AICc, por debajo de ese umbral, así que la evidencia no separa mucho; lo que decide en favor del más simple es que **los tres competidores** gastan uno o dos parámetros más para no mejorar el diagnóstico» | R (`v4A_software.out`, M6): en la rejilla de 36 hay **seis** modelos a menos de 2 puntos del airline: 1.42 (2,1,1)(0,1,1), 1.61 (0,1,1)(1,1,1), 1.63 (1,1,1)(0,1,1), **1.65 (1,1,2)(0,1,1)**, **1.91 (1,1,0)(0,1,1)** y 1.91 (0,1,2)(0,1,1). El (1,1,0)(0,1,1) tiene **k = 2**, como el airline (Ljung–Box(24) p = 0.076). Cryer y Chan p. 8 (parsimonia) está bien leído | La frase de c5-m6-07 es literalmente cierta, pero el quinto también está dentro de 1.7, y el simulador invita a buscar «qué modelos quedan a menos de 2 puntos»: el estudiante encuentra seis, no tres. Y el argumento de c5-m6-53 («gastan uno o dos parámetros más») no cubre al (1,1,0)(0,1,1), que no gasta ninguno más: a ese lo separan el AICc (1.91) y un Ljung–Box peor. Mismo patrón que J2 del cap. 4 (c4-m6-08) | «Los cuatro de la tabla están dentro de 1.7 puntos de AICc, y en la rejilla hay seis modelos a menos de 2 puntos del airline: la evidencia no los separa mucho. Lo que decide en favor del airline es que ninguno mejora el diagnóstico, y cinco de los seis gastan uno o dos parámetros más (el sexto, el (1,1,0)(0,1,1)$_{12}$, tiene dos, como el airline, y deja un Ljung–Box peor)». Ajustar la nota de c5-m6-53 (hoy solo k = 4, 3, 3) | corregido por el redactor a petición de la maestra: seis modelos a menos de 2 puntos, ninguno cambia el diagnóstico, cinco con uno o dos parámetros más (Cryer y Chan p. 8) y el (1,1,0)(0,1,1)₁₂ con dos y un Ljung–Box peor (0.0761 frente a 0.2330); el bloque de R del M6 imprime la lista (salida real). c5-m6-07 y c5-m6-53, reverificar |
| J3 · **c5-m4-11** (`con-matiz`, Bajo-Medio, sin firmar) | «Identificar un SARIMA sigue el ciclo de Box–Jenkins (Cryer y Chan, p. 109) del Capítulo 4, que tenía cuatro etapas: identificación, estimación, diagnóstico y uso **(Hyndman y Athanasopoulos, 2021, §9.9)**» | FPP3 §9.9: el procedimiento es casi el mismo que para datos no estacionales, salvo elegir además los términos estacionales. No enumera etapas. Las cuatro etapas son la organización del Capítulo 4 (lo comprobé en su M2), y la nota lo dice | La cita visible de FPP3 queda pegada a la lista de las cuatro etapas, que FPP3 no da; lo que FPP3 respalda es la primera mitad («sigue el ciclo… del Capítulo 4») | Mover la cita: «Identificar un SARIMA sigue el ciclo de Box–Jenkins (Cryer y Chan, 2008, p. 109) del Capítulo 4 (Hyndman y Athanasopoulos, 2021, §9.9), que tenía cuatro etapas: identificación, estimación, diagnóstico y uso.» Con eso, firmable tal cual | corregido por el redactor a petición de la maestra: la cita de FPP3 §9.9 tras «del Capítulo 4». Reverificar |
| J4 · **c5-m1-09** (`propia`, Bajo, sin firmar) | «con los [rezagos] que dan por defecto acf() y Acf() en una serie de 144 meses **se ve un pico** y no se sabe si decae» | R: `acf()` da 21 rezagos (solo el pico del 12) y `Acf()` 24 (los picos del 12 y del 24: 0.762 y 0.520) | Para `Acf()` la frase es inexacta: se ven dos rezagos estacionales | «con los 21 rezagos que da por defecto acf() en una serie de 144 meses solo se ve el pico del 12, y con los 24 de Acf(), dos: no basta para saber si decae» | corregido por el redactor a petición de la maestra: «con los que da por defecto acf() … solo se ve el pico del 12, y con los de Acf(), el del 12 y el del 24: no basta para saber si decae». Reverificar |
| c5-m5-01 (`respaldada`, firmada; Bajo) | La historia del nombre *airline* | Cryer y Chan pp. 240–241 la respaldan entera (popularizado en el libro de Box y Jenkins, logaritmos de una serie mensual de pasajeros, «conocido como» airline). La prosa no dice que Box y Jenkins lo bautizaran ni da año: bien. La fuente 3 (FPP3 §9.9: los términos estacionales se multiplican) **no respalda nada de la frase marcada** | Ruido en el registro de una entrada de `atribucion` | Quitar la fuente 3 de c5-m5-01 (la estructura multiplicativa ya la registran c5-m2-01/-02/-08). La nota (FPP3 §9.12 fecha en 1970 el texto clásico; Cryer da 1976 a la «primera edición») es correcta: lo comprobé en la caché | corregido por el redactor a petición de la maestra: fuera la fuente 3 (FPP3 §9.9) y su frase de la nota. Reverificar |
| c5-m7-10 (`con-matiz`, firmada; Bajo) | «…se lee en Θ̂ mismo: −0.5569, con e.e. 0.0731, a 6.06 errores estándar de −1 (Cryer y Chan, 2008, p. 229)» | p. 229: el MA estacional es invertible si las raíces de Θ(x) superan 1 en módulo | La cita queda pegada a la cifra 6.06, que es de R | Llevar la cita de la p. 229 tras «La invertibilidad» | corregido por el redactor a petición de la maestra: la cita de la p. 229 tras «La invertibilidad». Reverificar |
| c5-m6-02 y c5-m7-15 (firmadas; Bajo, forma) | «…entre distintos $D$.** (Hyndman y Athanasopoulos, 2021, §9.9) El Capítulo 4…» | — | La cita va **después** del punto final, fuera de la oración (en las dos el punto está dentro del `<strong>`) | Sacar el punto del `<strong>` y ponerlo tras la cita | corregido por el redactor a petición de la maestra: el punto fuera del `<strong>`, tras la cita. Reverificar |
| c5-m3-14 (firmada; Bajo, forma) | «es el orden que recomiendan (Hyndman y Athanasopoulos, 2021, §9.1) cuando… y el que siguen (Hyndman y Khandakar, 2008, p. 10)…» | Las dos fuentes dicen eso | Los verbos no tienen sujeto fuera del paréntesis | Modo narrativo: «es el orden que recomiendan Hyndman y Athanasopoulos (2021, §9.1)… y el que siguen Hyndman y Khandakar (2008, p. 10)…» | corregido por el redactor a petición de la maestra: sin cambio: las dos citas ya estaban en modo narrativo; el HTML se lee «recomiendan Hyndman y Athanasopoulos (2021, §9.1) … siguen Hyndman y Khandakar (2008, p. 10)». La firma se mantiene |
| c5-m2-17 y c5-m7-03 (firmadas; Bajo, registro) | — | — | Las notas remiten a ids que no existen en `cap5.yml`: `c5-m2-16` (el bloque de fórmulas) y `c5-m3-11` (salió del inventario, la sustituye c5-m3-51) | Cambiar por «el bloque de fórmulas que sigue» y por `c5-m3-51` | corregido por el redactor a petición de la maestra: «el bloque de fórmulas que la precede» y «c5-m3-51». Reverificar (solo la nota) |
| c5-m2-14 (`con-matiz`, firmada) | «…así que todo el Capítulo 3 sigue valiendo sin cambios» | Cryer y Chan p. 231 y p. 237 | La nota dice que «sin cambios» es más fuerte que la fuente; en contexto es correcto: las fórmulas del ARMA valen sin cambio sobre el polinomio multiplicado, y la frase siguiente aclara que lo que cambia es qué se puede simplificar | Nada; si acaso suavizar la nota | corregido por el redactor a petición de la maestra: sin cambio (el verificador no lo pedía) |

## 4. Propias repetidas (y cifras de R dentro de entradas citables)

Salidas: `comprobaciones/v4A_software.out` y `v4A_software_py.out`. Todas coinciden con lo impreso, salvo el alcance de
«el mejor» en c5-m1-01 (J1).

| entradas | lo que repetí | resultado |
|---|---|---|
| c5-m1-01 | `auto.arima` no estacional exhaustivo; ACF de residuales; Ljung–Box | (0,1,5), mismos coeficientes que `Arima`; ρ̂12, ρ̂24, ρ̂36 = 0.7245, 0.6727, 0.6146; fuera de ±0.1633: 2, 5, 7, 12, 14, 19, 24, 26, 29, 31, 36; Q(24) = 222.4. **Sin el tope p + q ≤ 5: (3,1,3) con deriva, AICc −288.41 (J1)** |
| c5-m1-02, c5-m7-13, -61, -09 | airline | θ̂ = −0.4018 (e.e. 0.0896), Θ̂ = −0.5569 (0.0731), σ̂² = 0.001371, nobs 131; ρ̂12 = −0.0515, ρ̂24 = 0.0124; LB p (10/20/24/36) = 0.3586/0.4764/0.2330/0.2969; sin los 13 de arranque 0.3515; Shapiro 0.1674; T/5 = 28.8 (144) y 26.2 (131) |
| c5-m1-09 | rezagos por defecto | `acf()` 21, `Acf()` 24 (J4) |
| tabla del M1, c5-m1-12, -50 | ACF 1/12/24/36 y fuerza estacional (`mstl`) | 0.954/0.762/0.520/0.319 (ap), 0.707/0.629/0.450/0.302 (uad), 0.991/0.928/0.855/0.783 (co2), 0.964/0.636/0.490/0.225 (TRM), 0.088/−0.002/−0.067/0.071 (∇TRM); fuerza 0.964, 0.945, 0.990 frente a 0.130 (TRM) y 0.173 (∇TRM): solo tres estacionales |
| c5-m2-06, c5-m4-50, -51 | `ARMAacf` AR(1)×SAR(1) | ρ1 0.6016229, ρ11 0.4229835, ρ12 0.7011085, ρ13 0.4218011, ρ1ρ12 0.4218029; con φ = 0.9: 0.7626 frente a 0.7668 |
| c5-m2-07, -11, -55 | polinomio AR expandido | no nulos solo en 1, 12, 13: 0.6, 0.7, −0.42 |
| c5-m2-20, -54, -21, c5-m4-51 | ψ12 = φ¹² + Φ; Σψ² con 20 000 pesos | 0.70218/0.76872/0.98243/1.24036; exacta 3.073/5.997/15.406/44.580 frente a 3.064/5.447/10.320/20.111: −0.3/−9.2/−33.0/−54.9 %. Sin AR regular (SAR(1)×MA(1)) la factorización es exacta (2.45098 = 2.45098; ρ13 = ρ1ρ12): el «regular» que añadió la ronda es necesario |
| c5-m2-18, -52 | MA×SMA aleatorios (otra semilla) | varianza factoriza con q = 3, 5, 7 (< 12); la ACF falla solo con q = 7, en los rezagos 5, 6 y 7; θ12 = 0.5, Θ = 0.6: 2.300 frente a 1.700; q = 7, θ = 0.3: ρ5 0.3681 frente a 0.2945 |
| c5-m2-19, -53 | γ0 del airline; ρ1 con cinco Θ | 1.5217; 0.002087 frente a 0.002102 (131 datos); ρ1 = −0.345949 con Θ = −0.9…0.9 |
| c5-m3-02, -03, -04 | raíces; factorización; tienda | (1−B)¹² una raíz (1); 1 − B¹² doce distintas de módulo 1, argumentos k·2π/12; factor (1 − B) exacto; ∇12 de un patrón de periodo 12 = 0; tienda: ∇12 = 12, ∇ en 2023 de −11 a 5, al acelerar ∇12 de 14 a 36 y ∇∇12 = 2 en 2024, marzo 128 − 121 − 110 + 105 = 2; medias anuales de ∇12 log AP de 0.032 (1958) a 0.201 (1951) |
| c5-m3-51, -12, -13, -53 | tabla de las cuatro combinaciones; `ndiffs` | varianzas 0.194884/0.011354/0.003800/0.002102; ρ̂ 0.8414 y 0.7137; cocientes 17.16 y 51.28; 2(1−r1) = 0.0926 frente a 0.0583; máx\|∇∇12 − ∇12∇\| = 0 en las dos series; USAccDeaths: `ndiffs` 0, `nsdiffs` 1, `ndiffs(∇12)` 1 |
| c5-m3-15, -56, c5-m7-10, -57 | airline con D = 0, 1, 2 | Θ̂ +0.7397/−0.5569/−0.9973, e.e. 0.0610/0.0731/0.0830, distancia 28.53/6.06/0.03; \|Θ̂\|^(1/12) 0.9752/0.9524/0.9998 |
| c5-m3-57 | simulación propia: airline con Θ = −0.9 verdadero y D = 1 bien puesta, n = 144, 200 réplicas | en el 83 % la distancia de Θ̂ a −1 es menor que 1.96 e.e. (mediana 0.39): un Θ cercano a −1 no se distingue de −1 aunque no sobre nada. La frase se sostiene |
| c5-m3-55 | lynx | 1.653 → 0.687 (−58.4 %); `ndiffs(log(lynx))` = 0 |
| c5-m3-21, -23, -58 | `nsdiffs` | `test = c("seas","ocsb","hegy","ch")`, `max.D = 1`; `seas.heuristic` llama a `mstl`; seas 1 y 1, ocsb 0 y 0 |
| c5-m4-03, -04, -08, -09 | ACF teóricas | SAR(1): 0.7/0.49/0.343, resto < 4e-16; SMA(1): −0.4412, resto 0; airline ρ11 = ρ13 = ρ1ρ12 = 0.14705 (con el bucle del módulo, ρ11 − ρ13 = 0 y ρ11 − ρ1ρ12 = −2.8e-17, dentro de la precisión de la máquina); AR(1)×SMA(1): −0.2345/−0.2348, ρ1ρ12 = −0.2348 |
| c5-m5-05, -06 | `auto.arima` exhaustivo en las dos series; amplitud | (0,1,1)(0,1,1) en las dos; −0.4018/−0.5569 y −0.4303/−0.5528; cor(media, recorrido anual) 0.99 (AirPassengers) y 0.25 (USAccDeaths) |
| c5-m5-52 | estacionariedad tras ∇∇12 | en las dos: `ndiffs` 0, `nsdiffs` 0, KPSS p ≥ 0.10 |
| c5-m5-07…-11, -51 | pesos ψ y σh | ψ1…11 = 0.5982, ψ12 = 1.0412, ψ13…23 = 0.8632; salto 0.4431 = 1 + Θ (1, 1, 1 con Θ = 0); subida anual 0.265; ψ240 = 6.08; σh/σ = 1, 2.222, 3.770, 53.98 (h = 1, 12, 24, 240) frente a √12 = 3.46 y √240 = 15.49; con Θ = 0, σ12/σ1 sigue en 2.222 (el estacional no interviene el primer año); supera a la caminata desde h = 42; pendiente log-log 2.66 (120–240) y 2.961 (1200–2400) |
| c5-m6-03, -50, -51, -06, -07, -53, -54 | rejilla de 36 (d = D = 1) con `forecast::Arima`; D = 0 | ver J2; mínimo de AICc y de BIC: el airline; nobs 131 en todos; (0,1,1)(0,0,1): AICc −332.76 con nobs 143; mejor con D = 0: −499.24, (2,1,1)(1,0,1); penalización de un parámetro ≈ 2.13; sin ARMA: Q* 31.8/71.8/82.6 (ℓ = 10/20/24), r12 = −0.3907 aporta 24.3 |
| c5-m6-12 | statsmodels | por defecto nobs 144, nobs_effective 131, burn 13; USAccDeaths θ̂ = −0.3924 (llf −423.53) con lbfgs, bfgs, nm y powell; con `simple_differencing=True` diferencias con R de 2e-5 a 7e-5 (< 1e-4); nobs 144 con (d, D) distintos y nobs_effective 143/131/130 |
| c5-m7-03, -04, -08, -12 | ciclo y ACF | `nsdiffs` 1, `ndiffs(∇12)` 1, ρ̂1(∇12) 0.714; ∇∇12: n 131, banda 0.171, fuera 1, 3, 9, 12, 23; satélites 0.064 y 0.152; en residuales solo el 23 (0.220), 3 → −0.125, 9 → 0.117; aditivo: ρ11 = 0.1521, ρ13 = 0 |
| c5-m7-16, -58, -60 | pronóstico | 525.46 [399.66, 690.85], 125.80 y 165.39; `biasadj` 530.58 = exp(μ)(1 + σh²/2); exacta 530.61; lognormal(1, 0.7): 3.473 y 2.718 |
| deducciones (c5-m1-06, -16, -50, c5-m3-24, c5-m2-21…) | — | se siguen de las entradas que las preceden; ninguna se atribuye a una obra |

## 5. Cambios de prosa revisados (M1–M7 y el ciclo)

`comprobaciones/v4A_difprosa.py` → `v4A_difprosa.out`: prosa de las plantillas en `HEAD` (`9cb8d3d`) contra la de hoy,
sin marcas ni citas, por líneas y por palabras; el ciclo, con `git diff HEAD -- ensamblado/ensambla_cap5.py`. Leí cada
cambio. Ninguno introduce un error ni cambia el sentido de algo correcto; no hay segunda persona nueva (la que queda —«mira
primero» en el M3, «Decides», «te devuelve» en el ciclo, las intros de simulador— es anterior); la única cifra nueva es
de documentación (0.64, `max.D = 1`, T/5).

Los cinco errores que el redactor dice haber corregido ejecutando, comprobados por mi cuenta:

- **«Con parte AR no hay factorización» → solo la AR regular**: correcto. Con SAR(1)×MA(1) la varianza y ρ13 = ρ1ρ12
  factorizan exactamente; con AR regular, no (ψ12 = φ¹² + Φ).
- **Amortiguamiento del primer año: solo θ**: correcto. ψ1…ψ11 = 1 + θ; σ12/σ1 = 2.222 con Θ̂ y con Θ = 0.
- **El satélite del modelo aditivo**: correcto. Con θ1 y θ12 sueltos, ρ11 = 0.1521 y ρ13 = 0: «no produce el satélite
  del 13» es lo exacto.
- **«Más que cualquier parámetro» → «más que lo que penaliza un parámetro»**: correcto (≈ 2.1 puntos de penalización
  frente a 150 de diferencia entre D = 0 y D = 1).
- **El «julio siguiente»**: la frase nueva («dentro de cada año el error se acumula a ritmo constante y, al cruzar el
  rezago estacional, da un salto») es lo que dan los ψ.

Otras observaciones sobre cambios:

- **Ciclo (`ETAPAS_CICLO`)**: los cuatro cambios son correctos. Bajo: la etapa 5 escribe «sin pasar de $n/5$» y el
  M6 «con un tope en $T/5$»; conviene una sola letra. «Casi siempre $D \in \{0,1\}$: `nsdiffs()` no propone más de una
  por defecto» justifica una regularidad con un valor por defecto; en la caché hay apoyo directo (Shumway y Stoffer,
  3.ª, p. 157: suele bastar D = 1), si se quiere.
- **M2, «no tiene una varianza constante»** (antes «finita»): mejor; un proceso con raíz unitaria que arranca en un
  instante dado tiene varianza finita pero creciente.
- **M5, «No es tradición: … parece darse con frecuencia en la práctica, quizá tras diferenciar»**: correcto y con la
  cautela de Cryer y Chan; el arranque rotundo («No es tradición») convive mal con el «parece» (estilo).
- **Tabla del M6** (sin marcar): con `stats::arima` y `forecast::Arima` dos celdas bailan en la 4.ª cifra
  (r12 −0.03075 → −0.0307/−0.0308; LB 0.22707/0.22717 → 0.2271/0.2272): es el optimizador, no un error.

## 6. Comprobaciones globales

- `python3 precalculo/audita_citas.py` (`v4A_audita.out`, `v4A_audita_avisos.out`): **159 hallazgos, todos F08**; 79
  son de M1–M7 (las 38 + 41 citables). 1392 citas literales comprobadas, 0 sin caché, 0 sin literal local. En M1–M7 los
  A01 son solo las listas de fuentes: ninguna atribución sin marca en la prosa.
- **Citas visibles, estático** (`v4A_enlaces.py` → `.out`): 89 en M1–M7, todas con texto y el loc de su `data-loc`,
  todas enlazadas a la lista «Fuentes citadas en este módulo» de su módulo; cada lista tiene exactamente las obras
  citadas en él; 0 espacios antes de puntuación. Dos citas seguidas del mismo autor o de dos obras salen como dos
  paréntesis (c5-m2-02: «(Hyndman…, §9.9) (Cryer…, p. 234):»; c5-m4-03 repite «p. 229»): forma del generador.
- **Cadena** (`v4A_cadena.out`): `ensambla_cap5.py` y `ensambla_cap6.py`; md5 de los caps. 5 y 6 idénticos antes y
  después.
- `sin_literales_diagnostico.py`: 0 (al cierre).

## Lo que no pude comprobar

- **Recorrido visual por HTTP** (KaTeX, 375 px): no lo hice; lo de las citas es estático.
- No repetí los bloques de Python del M1 (ARIMA(0,1,5) en statsmodels: 0.7218, 0.6676, 219.3) ni el verificador de
  bloques.
- La tabla 3.3 de Shumway y Stoffer y sus páginas son de la 3.ª edición (la que hay en disco); el registro la usa solo
  como fuente adicional, sin cita visible.

## 7. Comparación con `R4_cambios.md` (leído después de lo anterior)

- El registro de cambios dice que el redactor miró a mano los 99 cambios de prosa y seis entradas contra sus literales
  (en mi lote, c5-m3-14, c5-m5-01 y c5-m6-04), y que el resto es la lectura de los lectores comprobada mecánicamente.
  En M1–M7 la lectura una a una da 0 errores, 4 entradas sin firmar y observaciones menores; firmo 112 de 116 tras
  leer cada pasaje y repetir cada cifra.
- **c5-m5-01**: el registro avisa de que la fuente 3 (FPP3 §9.9) respalda la notación, no la historia del nombre. Lo
  confirmo: la propuesta es quitarla de la entrada (§3). La prosa queda bien: sin bautizo ni año.
- **c5-m1-01** (cambio 1: «toda» → «más fuerte»): el cambio es correcto, pero el registro no trata el «el mejor» del
  inicio de la frase; el tope de `auto.arima` está en la nota y no en la prosa (J1). Tampoco se ve en la lista la
  frase gemela del M7.
- **c5-m6-07** (cambio 42: «por debajo de ese umbral»): el registro lo justifica por la convención de 2 puntos, pero no
  cuenta cuántos modelos caen bajo el umbral; son seis, uno de ellos con los mismos dos parámetros que el airline (J2).
- **c5-m1-09** (cambio 6): retiró bien el «20», pero la frase sigue diciendo «un pico» también para `Acf()`, que da 24
  rezagos (J4).
- **c5-m4-11**: el registro la anota como atribución `con-matiz` con FPP3 §9.9 en negrita; la posición de esa cita, al
  final de la lista de las cuatro etapas, no se discute (J3).
- **«Errores de fondo hallados al contrastar con R»**: los cinco de M1–M7 los confirmo con guiones propios (§5). El
  «hasta el cuarto decimal» de USAccDeaths (c5-m6-12) también: con `simple_differencing=True` las diferencias quedan
  por debajo de 1e-4.
- **Comprobaciones**: coinciden con las mías (159 F08 y ningún otro código; cadena byte a byte).

## 8. Guiones y salidas

En `comprobaciones/`: `v4A_vuelca.py` · `v4A_texto.py` · `v4A_difprosa.py` / `.out` · `v4A_software.R` / `.out` ·
`v4A_software.py` / `v4A_software_py.out` · `v4A_enlaces.py` / `.out` · `v4A_audita.out`, `v4A_audita_avisos.out` ·
`v4A_cadena.out` · `v4_firmas_A.txt` (112 ids). Con texto de libros, fuera de git:
`bibliografia/_local/herramientas/cap5/verificacion/v4A_vuelca.out`.

## Reverificación (2026-11-24)

Releí las 11 entradas de `comprobaciones/r4_reverificar_A.txt` con el mismo método: volcado nuevo
(`bibliografia/_local/herramientas/cap5/verificacion/v4A2_vuelca.out`, fuera de git), huella contra `hash_texto`
(**coincide en las 11**), cada frase en su párrafo (`v4A_texto.py`), literales en su página o sección (todos en su
sitio) y cifras repetidas por mí. `comprobaciones/v4A2_software.R` → `.out` ejecuta el bloque de la rejilla del M6
**tal como está hoy en la plantilla** (`method = "ML"`). Su salida es idéntica a la que imprime el bloque:
seis modelos a menos de 2 puntos, con deltas 1.4178, 1.6144, 1.6281, 1.6468, 1.9095 y 1.9110 y Ljung–Box p
0.1371, 0.2271, 0.2453, 0.1849, 0.0761 y 0.2254. Todos pasan al 5 %, y solo el (1,1,0)(0,1,1) tiene k = 2.
`formals(auto.arima)$max.order` = 5, y la ayuda lo define como el máximo de p+q+P+Q fuera de la búsqueda por pasos.
También volví a volcar el lote entero: los 116 `hash_texto` coinciden, así que las 105 entradas fuera de la lista
no cambiaron.

| id | qué cambió | veredicto |
|---|---|---|
| c5-m1-01 | «El ARIMA no estacional que se eligió allí… —dentro del tope de cinco términos ARMA de auto.arima()—»; la nota cita el (3,1,3) | J1 resuelto (tope = `max.order = 5`, comprobado). **Firmo** |
| frase gemela del M7 (l. 5415, sin marcar) | «Allí el ARIMA no estacional elegido sobre esta misma serie era un ARIMA(0,1,5)» | Correcta |
| c5-m1-09 | «solo se ve el pico del 12, y con los de Acf(), el del 12 y el del 24: no basta para saber si decae» | J4 resuelto (21 y 24 rezagos). **Firmo** |
| c5-m2-17 | nota: «el bloque de fórmulas que la precede» | Prosa sin cambio. **Firmo** |
| c5-m4-11 | la cita de FPP3 §9.9 va tras «del Capítulo 4»; la lista de etapas queda sin cita | J3 resuelto. **Firmo** |
| c5-m5-01 | fuera la fuente 3 (FPP3 §9.9) y su frase de la nota | Quedan las dos citas de Cryer y Chan, pp. 240–241. **Firmo** |
| c5-m6-02 | el punto va tras la cita | **Firmo** |
| c5-m6-07 | «**Los cuatro de la tabla** están dentro de 1.7 puntos de AICc, y en la rejilla hay seis modelos a menos de 2 puntos del airline —el bloque de código los lista—…» | Las seis y el umbral, bien. **No firmo (Bajo, regresión de una palabra)**: la tabla tiene **cinco** filas; la quinta, el (0,1,0)(0,1,0), está a 48.4 puntos. «Los cuatro primeros de la tabla» (como decía antes) lo deja exacto |
| c5-m6-53 | «ninguno cambia el diagnóstico —todos pasan Ljung–Box— y cinco de los seis gastan uno o dos parámetros más (Cryer y Chan, p. 8); el sexto, el (1,1,0)(0,1,1)12, tiene dos… y deja un Ljung–Box peor (p = 0.0761 frente a 0.2330)» | J2 resuelto; la cita de la parsimonia está pegada a lo que respalda, y la nota declara lo propio. **Firmo** |
| c5-m7-03 | nota: `c5-m3-11` → `c5-m3-51` | **Firmo** |
| c5-m7-10 | la cita de la p. 229 va tras «La invertibilidad» | **Firmo** |
| c5-m7-15 | el punto va tras la cita | **Firmo** |
| Ciclo, etapa 5 | «sin pasar de $T/5$» (plantilla del ensamblador y HTML) | Coherente con el M6. Correcto |
| c5-m3-14 (sin cambio) | — | **Queda bien.** El HTML la escribe en modo narrativo («recomiendan Hyndman y Athanasopoulos (2021, §9.1)… siguen Hyndman y Khandakar (2008, p. 10)»). Mi observación venía de `v4A_texto.py`, que sustituía la cita por su clave: retiro esa observación |

`comprobaciones/v4_firmas_A.txt` lleva ahora **115 ids**: todo el lote menos c5-m6-07. `sin_literales_diagnostico.py`
da 0.

Segunda reverificación de c5-m6-07 (2026-11-26): la prosa dice ahora «Los cuatro primeros de la tabla están dentro de
1.7 puntos de AICc…». La huella `672c34cc3c492494` coincide con el `hash_texto`. Las cifras están comprobadas en
`v4A2_software.out` (deltas 0, 1.4178, 1.6144 y 1.6281, todos por debajo de 1.7; seis modelos a menos de 2 puntos) y la
frase es exacta en su párrafo. **Firmo.** Queda un detalle de redacción en el registro, no en la prosa: la `afirmacion` sigue
diciendo «Los cuatro modelos de la tabla». `v4_firmas_A.txt` queda con los **116 ids** del lote. Los 116 `hash_texto`
coinciden.
