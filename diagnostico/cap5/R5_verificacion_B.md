# Capítulo 5 · R5 (práctica) · verificación independiente B

2026-11-30. Verificador B, de contexto limpio, que no redactó nada de la ronda. Alcance: los ejercicios 1–3 del
M11 (`c5e1`–`c5e3`), el quiz `AUTOEVALUACIONES['cap5']`, el anuncio del Excel en el M3 y el M7, los minutos
declarados, la portada y el README, las reglas del ensamblado y el registro de fuentes de las frases marcadas que
la ronda tocó (los diez «Para practicar» son del verificador A). Base: `HEAD` = `52581fb` más el árbol de trabajo
sin commit. Comprobación propia completa **antes** de leer `R5_cambios.md`; después, el contraste (§6). No se editó
el capítulo, sus fuentes ni el registro; los verificadores que reescriben el HTML lo dejaron byte a byte igual.

**Veredicto: las claves de las once preguntas y todas las cifras de E1–E3 salen de R (52 de 52 líneas de `#>`,
en proceso nuevo y sin red); el E1 y el E2 demuestran lo que concluyen. Hay un error que enseña algo falso desde
un enlace nuevo (la hoja «M3 Diferenciar» del Excel, enlazada ahora desde el M3, sigue usando la varianza para
decidir $D$), una cifra que no es de la serie nombrada (P9) y un E3 cuya trampa muerde pero cuya solución deja
una expectativa que los datos no cumplen: desde muchos orígenes gana el modelo que se descarta, y el $d = 1$
impuesto contradice el orden del propio capítulo. Firmo las dos entradas del registro sin firma. Publicable tras
corregir 1–4; el resto, menor.**

## 1 · Qué se comprobó y cómo

| Comprobación | Resultado | Evidencia |
|---|---|---|
| Bloques de las soluciones de E1–E3, tal como los ve el estudiante, cada uno en un `Rscript --vanilla` nuevo, carpeta vacía y red cortada por proxy; comparación línea a línea con los `#>` | **52 de 52** líneas iguales (27 · 14 · 11); ningún archivo escrito en la carpeta | `v5B_bloques_ej.py` · `.out` |
| E1–E3 resueltos con código propio (otra forma de construir las series, rejillas con `ML` y con `CSS-ML`, pruebas `kpss`/`adf`/`pp`, raíces, media lognormal a mano) | Todas las cifras de la prosa coinciden; E2: la trampa sale en **99 de 400** semillas, como dice; la frase de STL es cierta (`ndiffs` 1 con `s.window = "periodic"` y con 7) | `v5B_ejercicios.R` · `.out` |
| E3 a fondo: orden del Módulo 3 sobre la serie, $\hat\Phi$ del ganador con $D = 0$, rejilla con $d = 0$ y $D = 1$, y comparación fuera de muestra desde 85–168 orígenes | Hallazgos 2 y 3 | `v5B_e3_extra.R` · `.out` |
| Las once preguntas, desde cero (ACF teóricas con `ARMAacf`, ψ con `ARMAtoMA`, las cuatro series reales) | **11 claves correctas**; todas las cifras de enunciados y retros salen; la P9 solo con otra industria (hallazgo 4) | `v5B_quiz.R` · `.out`, `v5B_p9.R` · `.out` |
| Ayuda de R de `PBS`, `aus_retail`, `aus_inbound`, `nsw_offences` | Lo que dicen los enunciados (unidades, fechas, descripción) está en la ayuda o en los datos | `v5B_ayuda.R` · `.out` |
| Frases marcadas y `<cite>` (BeautifulSoup sobre el HTML ensamblado, `HEAD` frente a ahora) | 240 → 232 ids: se van **exactamente** las ocho declaradas; solo c5-m11-92 cambia de texto; 185 → 180 `<cite>`, y los cinco que se van son los de las retiradas (R §Format; FPP3 §9.6 ×2; `nsdiffs` §Details; Cryer p. 233). Ninguna frase retirada sigue en la página sin marca | `v5B_afirma.py` · `.out` |
| `audita_citas.py` | Falla **solo** por F08 de c5-m11-46 y c5-m11-92 | `v5B_audita_citas.out` |
| `ensambla_cap5.py` dos veces; luego `ensambla_cap6.py` | md5 `37ff1801…` las tres veces (el del árbol); cap. 6 idéntico a `HEAD`; todos los HTML del sitio, el README y la plantilla con el md5 de antes | `v5B_ensamblado.out` |
| Comprobación nueva de `ensambla_cap5.py` (13 `.ejercicio-guiado`, paneles `c5e1-3` y `c5m1-10`) | Correcta y necesaria | lectura del diff |
| `verifica_todo.py` | 10 de 11; falla solo `audita_citas` (las dos firmas) | `v5B_verifica_todo.out` |
| `verifica_bloques_cap6.py --html` sobre el cap. 5 | **2039 de 2039**, 27 bloques de R (17 en `HEAD`: −3 + 3 + 10) y 14 de Python | `v5B_bloques_cap5.out` |
| `cuenta_sitio.py` | Al día: cap. 5 con 11 preguntas y 13 ejercicios; sitio 64 y 59, lo que dicen `index.html` y el README | `v5B_cuenta_sitio.out` |
| Minutos (`r3_minutos.py`, paneles abiertos) | Abierto/declarado entre 0.97 y 1.03 en M1–M11; diferencia máxima 0.5 min (M10: 14.5 frente a 15); quiz 24.3 min («unos 24» en el comentario) | `v5B_minutos.out` |
| `compila_tailwind.py --comprobar` | Al día (dentro de `verifica_todo`) | `v5B_verifica_todo.out` |
| `audita_posicion_correcta.py` | En verde: orden 3 2 4 1 3 2 1 4, reparto 2-2-2-2; la múltiple, {1, 3} | `v5B_posicion.out` |
| `simulacro.js` y los dos `.xlsx` | Idénticos a `HEAD` | `git diff --quiet` |
| `sin_literales_diagnostico.py` | 0 coincidencias en 581 archivos | `v5B_sin_literales.out` |
| Literales en lo añadido que iría a git (7-gramas contra `_local/texto`, `_local/web`, `_local/citas`) | Ninguno de un libro; solo el nombre de la industria de `aus_retail` y frases de ayudas de R | `v5B_literales.py` · `.out` |
| «varianza» para decidir, «regla» de 2 puntos, «tapa la tendencia» | Ninguna retro ni ejercicio: la P6 y el E1 dicen «convención»; la pista del E1 dice que la varianza «no decide nada». **Pero** sí el Excel enlazado desde el M3 (hallazgo 1) | `grep`; `openpyxl` |
| Por HTTP (`http.server` 8772, Chrome sin ventana en el CDP 9282), 1200 y 375 px | M3 y M7: los dos enlaces al Excel responden 200 con el tipo de hoja de cálculo; E1–E3 abiertos con sus botones: 138 fórmulas, 0 errores de KaTeX, 0 «$» sueltos, nada se sale, `pre` con barra; quiz en cuatro pasadas (11/11; fallo y acierto; dos fallos con desglose; bordes de las numéricas); consola limpia salvo el favicon. Servidor y Chrome cerrados | `v5B_recorrido.js` · `.out`; capturas en `capturas/v5B/` (ignoradas por git) |

## 2 · Hallazgos

Gravedad: **E** error que enseña algo falso o choca con su módulo · **C** cifra · **P** pedagogía · **m** menor.
Líneas de `ensamblado/cap5/templates_10_11.html` (T), `ensamblado/cap5/chapter.js` (J) y
`precalculo/genera_excel_cap5.py` (G).

| # | Grav. | Dónde (fuente) | Qué está mal | Evidencia | Propuesta | Lo que hizo la sesión maestra |
|---|---|---|---|---|---|---|
| 1 | **E** | `templates_1_3.html` 1157 (anuncio nuevo del M3) → hoja «M3 Diferenciar», celda A73 (G 1379–1381) | El M3 dice ahora «Las tres cuadrículas de la tienda están hechas con fórmulas en la hoja "M3 Diferenciar"» y enlaza el libro. Esa hoja, en su parte 2 (las cuatro combinaciones sobre AirPassengers), concluye: «La varianza mínima está en d = 1, D = 1 (0.002102)… Con D = 2 la varianza vuelve a subir: sobra una diferencia». Es la regla que D3 retiró y que el M3 niega dos párrafos más abajo (c5-m3-51: la varianza «no decide» $d$ ni $D$). El libro es anterior a la R1; la ronda no lo tocó, pero lo ha hecho alcanzable desde el módulo que lo contradice | `openpyxl` sobre `capitulo-5-sarima-solucion.xlsx`; `grep` en G | Ver §3.1 | corregido por el redactor a petición de la maestra: no se toca: el Excel lo arregla la maestra aparte; el anuncio del M3 queda como estaba. |
| 2 | **P** | T 845 (enunciado del E3) | «Trabaja con su logaritmo y con $d = 1$». Con $D = 1$, el orden que el capítulo enseña y que el E1, el E2 y la práctica del M3 aplican da **$d = 0$**: `ndiffs(diff(log y, 12))` vale 0 con `kpss`, `adf` y `pp` (KPSS 0.153, $p > 0.10$). El modelo «bueno» del E3, ($2,1,0$)($1,1,1$)$_{12}$, tiene así una diferencia regular que el procedimiento del curso no pondría (con $d = 0$, $D = 1$ y deriva, el mejor es ($1,0,2$)($1,1,1$)$_{12}$, AICc $-1403.56$, LB $0.256$). Quien acaba de hacer el E2 lo nota y el texto no lo explica | `v5B_e3_extra.out` §1–2 | §3.2 | corregido por el redactor a petición de la maestra: el E3 sigue ahora el orden del Módulo 3: con $D = 0$, $d = 1$; con $D = 1$, $d = 0$; las dos rejillas con deriva ($d + D = 1$). El bloque imprime los dos `ndiffs()`. Ganadores: (2,1,0)(1,0,1) y (1,0,2)(1,1,1); 0 de 36 con $D = 0$ pasan LB(24). |
| 3 | **P** | T 902 y 905 (lectura de (b) y (c) del E3) | La trampa muerde (la lectura ingenua elige el de $D = 0$, que no pasa Ljung–Box: $0.0371$; y **ninguno** de los 36 de $D = 0$ pasa), pero (c) deja una expectativa falsa: «decidir del todo entre ellos exige repetir la comparación desde muchos orígenes, que es el Capítulo 6». Hecho eso, gana el que se descarta: RMSE medio $10.00$ frente a $10.20$ (145 orígenes, $h \le 24$), $11.29$ frente a $11.31$ (85) y $8.22$ frente a $8.54$ (168, $h \le 12$); el de $D = 1$ solo gana en el 34–38 % de los orígenes. La razón, que la solución no da, está en el propio ganador de $D = 0$: $\hat\Phi = 0.9937$ (e.e. $0.0034$), a $1.86$ e.e. de 1, es casi una diferencia estacional escrita como AR, y por eso los dos pronostican casi igual. La lección del AICc entre $D$ se sostiene; la de «el de $D = 0$ no» solo en el sentido de que su modelo de la dependencia está incompleto, no en el de que pronostique peor | `v5B_ejercicios.out` (E3), `v5B_e3_extra.out` §4–5 | §3.3 | corregido por el redactor a petición de la maestra: (c) reescrito: el bloque imprime $\hat\Phi = 0.9936$ (e.e. 0.0035, a 1.85 e.e. de 1); la partición da 14.90 (D = 0) frente a 15.49 (D = 1), y desde 133 orígenes 8.16 frente a 7.94, cada uno ganando la mitad ([E3-02] en `r5_cifras.out`); la lectura dice que pronostican igual y que la elección se apoya en el diagnóstico, sin remitir al cap. 6 para desempatar. c5-m11-92 cambia de cifras otra vez (−1426.52, −1403.56, 22.96, 440 y 429): la firma de `v5_firmas_B.txt` ya no vale para ella. |
| 4 | **C** | J 1547 (enunciado de la P9) | «el logaritmo de la facturación mensual de cafés y restaurantes de Victoria»: en `aus_retail` hay dos industrias con ese nombre. Las cifras ($\hat\beta = 0.7026$, e.e. $0.3018$) son de «Cafes, restaurants **and takeaway food services**»; con «Cafes, restaurants **and catering services**», que es la que nombra la pregunta, sale $\hat\beta = 0.7105$, e.e. $0.4294$, $t = 1.65$ contra 0, y la clave (b, «los días aportan») sería falsa. El E3 usa la misma industria y la nombra en inglés | `v5B_p9.out`, `v5B_quiz.out` §P9 | §3.4 | corregido por el redactor a petición de la maestra: la P9 dice «cafés, restaurantes y comida para llevar de Victoria»; el E3 añade la traducción del nombre de la industria. |
| 5 | **P** | J 1469 (retro de la opción a de la P6) frente a T 902 (E3, b) | La P6 va antes que los ejercicios, y su retro responde el compañero del E3(b) con los mismos números: «Con $D = 0$ la verosimilitud se evalúa sobre $440$ observaciones y con $D = 1$ sobre $428$» (las dos series de `aus_retail` tienen 441 meses); la de la opción b da la otra mitad («Ljung–Box dice si queda estructura, no cuánta», que es c5-m11-94). Es además la cuarta vez que se practica la misma trampa (Hábito 1 del M6, práctica del M6 (c), práctica del M10 (c), P6). El redactor lo deja como duda 8 | lectura | §3.5 | corregido por el redactor a petición de la maestra: retro de la opción a de la P6 sin los 440 y 428 (texto de la propuesta). |
| 6 | **P** (m) | J 1343, 1454, 1520, 1548, 1576 (pistas de P1, P5, P8, P9, P10) | Dan el criterio, y el motor cuenta el segundo intento como acierto («11 de 11 · impecable» tras fallar las once, pasada B): P1 manda al recuadro «La trampa de la tabla», que dice que el diagnóstico se hace tras quitar la tendencia (la correcta); P5 dice que los pesos van de $\psi_0$ a $\psi_{12}$, lo que descarta dos de los tres tropiezos de su retro (2.247 y 1.936); P8 descarta la opción a y señala el significado de $\hat\Theta$; P9 manda mirar el intervalo de $\pm 1.96$ e.e., que es exactamente la opción correcta; P10 («qué crece con $m$ y qué no») es la correcta | `v5B_recorrido.out`, pasada B | §3.6 | corregido por el redactor a petición de la maestra: pistas de P1, P5, P8 y P9 como la propuesta; la de P10, nueva para la pregunta nueva. |
| 7 | m | J 1575–1601 (P10) | La correcta y dos distractores están en la solución de la práctica del M10 (`us_gasoline`): «Los términos son $2K$… sea cual sea $m$. Y el SARIMA necesita un periodo entero… $52.18$ semanas» (a), la trampa del AICc entre familias (c), la pérdida de 53 datos (d). Es recuerdo de una práctica, no transferencia | lectura de `templates_10_11.html` (c5m10) | Aceptarlo, o cambiar la opción correcta a una consecuencia que la práctica no dé (p. ej. qué pasa con $K$ al pasar de semanal a diaria) | corregido por el redactor a petición de la maestra: P10 rehecha: qué significa que `auto.arima()` devuelva ARIMA(0,0,0)(0,1,0)$_{365}$ con 800 datos (cifras de la prosa del M10, no de la práctica). |
| 8 | m | T 773 (E1, b) | «De los $48$ modelos, tres quedan a menos de dos puntos del mejor…: el ($3,0,0$)($1,1,1$)$_{12}$, …» cuenta al propio mejor entre los que están «a menos de dos puntos del mejor» | `v5B_ejercicios.out` («a menos de 2 del mejor: 3», incluido él) | «Además del mejor, el ($3,0,0$)($1,1,1$)$_{12}$, quedan a menos de dos puntos de él —…—: el ($3,0,1$)…» → ver §3.8 | corregido por el redactor a petición de la maestra: «el mejor es el (3,0,0)(1,1,1)$_{12}$, y otros dos quedan a menos de dos puntos de él». Además, el E1 remite al ciclo completo «como el Módulo 7» (visto por A). |
| 9 | m | T 822 (bloque del E2, `fa`) frente a T 698 (pista del E1) | El camino (a) del E2 tiene $d + D = 1$ y se ajusta sin deriva, justo después de una pista que manda `include.drift = TRUE` en ese caso. La conclusión no cambia: con deriva, Ljung–Box(19) da $8.7\times10^{-14}$ | `v5B_ejercicios.out` («fa con deriva») | Añadir al bloque un comentario: `# con deriva (d + D = 1) tampoco pasa: Ljung-Box(19) < 1e-10`, sacado de una línea ejecutada | corregido por el redactor a petición de la maestra: el bloque del E2 ajusta también el camino (a) con deriva y la lectura lo dice (LB(19) del orden de $10^{-13}$). |
| 10 | m | `cap5.yml` c5-m11-93 (nota) · `cap5_inventario.tsv` fila c5-m11-92 | La nota de c5-m11-93 remite a «la autoevaluación 7 (c5-m11-71)», que ya no existe (el redactor lo dice); la fila de c5-m11-92 del inventario conserva el texto viejo («$180.200$ y $178.209$ están a dos puntos… $467$… $455$») | lectura | Quitar la referencia de la nota en la próxima ronda que toque la entrada (retira la firma); actualizar la columna `texto` de la fila | corregido por el redactor a petición de la maestra: nota de c5-m11-93 sin la referencia a c5-m11-71 y columna `texto` del inventario de c5-m11-92 al día (`r5_registro_maestra.py`); c5-m11-93 pierde su firma. |
| 11 | m | quiz entero | La más larga ya no acierta ninguna (0 de 8; antes 5 de 5). Cumple el criterio, pero «nunca la más larga» es también una regla aprendible que descarta una opción por pregunta; el cociente máx./mín. llega a 1.31 (P8) | §4 | Opcional: alargar la correcta en una o dos (P8 o P10) hasta que sea la más larga en 1 de 8 | corregido por el redactor a petición de la maestra: la correcta de la P10 es ahora la más larga: la más larga acierta 1 de 8. |

Fuera del alcance, sin cambio en la ronda: el motor cuenta el segundo intento como acierto y dice a la vez
«impecable» y «Te costaron preguntas de estos módulos» (pasada B), como en los caps. 3 y 4.

Lo que está bien y conviene no tocar: el E1 demuestra lo que concluye (λ de Guerrero 0.131; `seas` 1 y `ocsb` 0,
la ACF de $\nabla\log y$ —$0.820$, $0.699$, $0.637$— desempata; $d = 0$ con las tres pruebas; los tres
mejores pasan Ljung–Box, el *airline* no: $p = 3.3\times10^{-5}$; intervalo más largo por arriba, $3.355$ frente a
$2.942$ millones; la media a mano, $\exp(\mu + s^2/2)$, da las mismas $23.92$ y $26.82$ que `biasadj`). El E2
muestra la trampa con la semilla y la frecuencia que declara, y la frase de STL es cierta. Las tolerancias de las
dos numéricas no castigan el redondeo (P5: acepta de 2.1335 a 2.1365 y rechaza 2.13, 2.14 y los cuatro
tropiezos; P3: de 74.6 a 75.4). Ninguna retro adelanta el E1 ni el E2.

## 3 · Correcciones propuestas

**3.1 (Excel, hoja M3).** Decisión de Javier, porque cambiar el libro obliga a regenerarlo y recalcularlo en
Excel (`genera_excel_cap5.py`, `verifica_excel_cap5.py`). En G 1379–1381:
«La varianza mínima está en d = 1, D = 1 (0.002102). ∇ sola divide la varianza por 17 y sube ρ̂₁₂ a 0.84: no toca
la estacionalidad. ∇₁₂ sola la reduce cincuenta veces y deja ρ̂₁ = 0.71, tendencia sin resolver. Con D = 2 la
varianza vuelve a subir: sobra una diferencia.»
→ «La tabla describe lo que hace cada operador, pero no decide d ni D (Módulo 3): ∇ sola divide la varianza por 17
y sube ρ̂₁₂ a 0.84, sin tocar la estacionalidad; ∇₁₂ sola la reduce cincuenta veces y deja ρ̂₁ = 0.71, tendencia
sin resolver.»
Si el libro no se regenera ahora, al menos el anuncio del M3 (`templates_1_3.html` 1157) puede añadir al final:
«La nota de esa hoja sobre la varianza es anterior a este módulo: la varianza describe, no decide.»

**3.2 (E3, $d$).** T 845: «Trabaja con su logaritmo y con $d = 1$, y entrega:» → «Trabaja con su logaritmo y con
$d = 1$ en los dos modelos, para que solo cambie $D$ (con $D = 1$ el orden del Módulo 3 daría $d = 0$; aquí se
fija para aislar la comparación), y entrega:». Y en la solución, una línea en el bloque que lo muestre:
`ndiffs(diff(z, lag = 12))` → `#> [1] 0`.

**3.3 (E3, (c)).** Añadir al bloque, tras la rejilla, `f0 <- Arima(z, order = c(2, 1, 0), seasonal = list(order =
c(1, 0, 1), period = 12), method = "ML"); round(c(Phi = coef(f0)[["sar1"]], ee = sqrt(f0$var.coef["sar1",
"sar1"])), 4)` (da $0.9937$ y $0.0034$). T 905, el párrafo (c), →
«**(c)** Entrenando hasta 2016 y midiendo los $24$ meses de 2017 y 2018, el RMSE es de $15.46$ millones con
$D = 0$ y de $15.54$ con $D = 1$: casi lo mismo, y no por azar. El ganador con $D = 0$ estima $\hat\Phi = 0.9937$,
a menos de dos errores estándar de $1$: es casi una diferencia estacional escrita como AR, y los dos modelos
pronostican casi igual. Lo que añade la comparación fuera de muestra es una medida en la misma escala, que el AICc
no podía dar; lo que no hace es darle la razón a uno: el diagnóstico dice que al de $D = 0$ le queda estructura
por modelar, no que pronostique peor, y una partición de $24$ meses no basta para separar dos modelos tan
parecidos (Módulo 11).»
(Sin prometer que muchos orígenes vindiquen al de $D = 1$: no lo hacen, `v5B_e3_extra.out` §5.) La «Respuesta»
de la cabecera puede quedarse.

**3.4 (P9).** J 1547: «sobre el logaritmo de la facturación mensual de cafés y restaurantes de Victoria» →
«sobre el logaritmo de la facturación mensual de cafés, restaurantes y comida para llevar de Victoria». En el E3
(T 845), para que se lea igual: «del sector «Cafes, restaurants and takeaway food services» (cafés, restaurantes
y comida para llevar)».

**3.5 (P6 frente al E3).** J 1469, retro de a: «Es el error del Hábito 1. Con $D = 0$ la verosimilitud se evalúa
sobre $440$ observaciones y con $D = 1$ sobre $428$, de otra serie diferenciada: los dos AICc no están en la misma
escala, y su diferencia no mide nada.» → «Es el error del Hábito 1: con $D = 1$ la verosimilitud se evalúa sobre
otra serie, la diferenciada estacionalmente, y con un año menos de datos. Los dos AICc no están en la misma escala,
y su diferencia no mide nada.»

**3.6 (pistas).** J 1343 (P1): «Vuelve a la tabla de autocorrelaciones del Módulo 1 y a lo que dice el recuadro
que la sigue.» → «Además de una estación, ¿qué otra cosa puede hacer grande $\\hat\\rho_{12}$ en una serie?»
· J 1454 (P5): «Escribe los pesos $\\psi_0$ a $\\psi_{12}$ con la forma a escalones del Módulo 5 y usa…» →
«Escribe los pesos $\\psi_j$ con la forma a escalones del Módulo 5, decide cuántos entran a $13$ meses y usa…»
· J 1520 (P8): «Busca en el Módulo 3 qué significa un $\\hat\\Theta$ en esa posición, y en el Módulo 6, si esos dos
AICc se pueden poner uno junto al otro.» → «Lee por separado lo que dice cada cifra del enunciado: la prueba,
$\\hat\\Theta$ y la diferencia de AICc.» · J 1548 (P9): «…y mira, además, qué valores de $\\beta$ abarca un
intervalo de $\\pm 1.96$ errores estándar.» → «…y piensa qué dice, y qué no, no rechazar una hipótesis.»
· J 1576 (P10): «Vuelve a la tabla del principio del Módulo 10: qué crece con $m$ y qué no.» → «Para cada
afirmación, piensa qué le pasa al modelo cuando $m$ pasa de $12$ a $52$.»

**3.8 (E1, b).** T 773: «De los $48$ modelos, tres quedan a menos de dos puntos del mejor —la distancia que el
curso toma por convención como indistinguible—: el ($3,0,0$)($1,1,1$)$_{12}$, el ($3,0,1$)($1,1,1$)$_{12}$ y el
($3,0,0$)($0,1,1$)$_{12}$, este a $1.24$ puntos del primero.» → «De los $48$ modelos, el mejor es el
($3,0,0$)($1,1,1$)$_{12}$, y otros dos quedan a menos de dos puntos de él —la distancia que el curso toma por
convención como indistinguible—: el ($3,0,1$)($1,1,1$)$_{12}$ y el ($3,0,0$)($0,1,1$)$_{12}$, este a $1.24$
puntos.»

Tras corregir: reensamblar (5 y 6), `verifica_bloques_cap6.py`, `verifica_todo.py`, la P9 por HTTP (no cambia
la clave) y, si se toca el Excel, `verifica_excel_cap5.py` con Excel real.

## 4 · Longitudes del quiz

Caracteres visibles en la página (cada fórmula contada por lo que pinta KaTeX, sin espacios), medidos en el
navegador; ✔ = correcta. El redactor mide de otro modo y obtiene cifras algo distintas con el mismo orden.

| Ítem | a | b | c | d | Más larga | ¿Acierta? | Máx./mín. |
|---|---|---|---|---|---|---|---|
| P1 | 75 | 86 | 83 ✔ | 85 | b | no | 1.15 |
| P2 (múltiple) | 59 ✔ | 58 | 58 ✔ | 69 | d | no (de las dos más largas, una correcta) | 1.19 |
| P4 | 64 | 64 ✔ | 71 | 61 | c | no | 1.16 |
| P6 | 96 | 87 | 87 | 90 ✔ | a | no | 1.10 |
| P7 | 66 ✔ | 71 | 66 | 74 | d | no | 1.12 |
| P8 | 85 | 98 | 88 ✔ | 75 | b | no | 1.31 |
| P9 | 74 | 83 ✔ | 89 | 85 | c | no | 1.20 |
| P10 | 82 ✔ | 80 | 94 | 84 | c | no | 1.18 |
| P11 | 87 | 86 | 86 | 86 ✔ | a | no | 1.01 |

La más larga acierta **0 de 8** (criterio: ≤ 1); la más corta única, 0 de 8 (empata con la correcta en P7 y P11).
P3 y P5 son numéricas.

## 5 · Registro de fuentes: veredicto por entrada tocada

| id | Qué hizo la ronda | ¿Desaparece de la prosa? | Veredicto |
|---|---|---|---|
| c5-m11-40 | retirada | Sí: ni el id ni ningún fragmento de ≥ 5 palabras de su frase; su `<cite>` (R §Format) se va | Bien retirada (era de `co2`) |
| c5-m11-42 | retirada | Sí; se va un `<cite>` FPP3 §9.6 | Bien |
| c5-m11-45 | retirada | Sí; se van FPP3 §9.6 y Cryer p. 233 | Bien |
| c5-m11-47 | retirada | Sí. Su sucesora sin marca («con la estacionalidad dentro, `ndiffs()` devuelve 0…; quitada la estación —con $\nabla_{12}$, o desestacionalizando con STL—, la misma prueba pide una diferencia») ya no da el mecanismo «la varianza impide ver», solo lo medido; comprobado (`ndiffs` 1 sobre STL periódica y con `s.window = 7`) | Bien; `propia` sin marcar es aceptable |
| c5-m11-48 | retirada | Sí | Bien (la TRM salió del E3) |
| c5-m11-49 | retirada | Sí. La convención reaparece sin marca en el E1 («la distancia que el curso toma por convención como indistinguible»), que repite c5-m6-54 | Bien |
| c5-m11-51 | retirada | Sí | Bien |
| c5-m11-91 | retirada | Sí; se va su `<cite>` (`nsdiffs` §Details). Lo mismo sigue en c5-m3-21 | Bien |
| c5-m11-46 | texto intacto; **nota nueva** | — | **Respaldada; firmo.** Leí `_local/web/hyndman2021forecasting/arima.txt` l. 404 (§9.6: la diferenciación cambia los datos de la verosimilitud y los AIC entre distintos órdenes no son comparables) y l. 851 (§9.9: al comparar por AICc todos los modelos deben tener los mismos órdenes de diferenciación); los dos literales de `_local/citas/cap5.yml` están en esos pasajes. En la serie nueva los dos modelos tienen $d = 0$ y $d = 1$ (84 y 83 observaciones): la frase sigue diciendo lo que la fuente respalda. Las cifras de la nota (Ljung–Box(19) $0.0000$ y $0.9042$; $n$ 84 y 83) coinciden con `v5B_ejercicios.out` |
| c5-m11-92 | **texto y nota nuevos** | — | **Respaldada; firmo.** FPP3 §9.9 (l. 851) respalda rechazar la comparación; §9.6 (l. 404), el porqué; Cryer y Chan, p. 233 (`_local/texto/cryer2008time/p0243.txt` l. 13: con una diferencia estacional se pierden $s$ datos), que 440 y 428 difieran en 12. Las cifras ($-1428.35$, $-1399.44$, $28.91$, 440, 428) salen de mi rejilla propia ($28.90783$). Los tres literales están en esos pasajes |
| c5-m11-41 | intacta | Sigue, en la pista del E1 | Sigue siendo cierta y sigue sin fuente que la proponga (`propia`); el contexto (A10) no la cambia |
| c5-m11-93 | intacta | Sigue, en la lectura del E3 | Sigue siendo cierta en el contexto nuevo (dos SARIMA con distinto $D$); nota con referencia rota (hallazgo 10) |
| c5-m11-94 | intacta | Sigue | Sigue respaldada (FPP3 §5.4, «not a good way to select a forecasting method»), y el E3 la usa bien |

Ninguna otra frase marcada ni ningún otro `<cite>` cambió de texto (`v5B_afirma.out`); `audita_citas.py` solo
falla por F08 de c5-m11-46 y -92. Firmas en `comprobaciones/v5_firmas_B.txt`: c5-m11-46 y c5-m11-92. Falta que la
sesión maestra las aplique y regenere `uso_fuentes.json`.

## 6 · Comparación con `R5_cambios.md` (leído después de lo anterior)

- **Coincidimos** en cifras, claves, minutos (máxima distancia 0.5, M10), ensamblado reproducible, cap. 6 sin
  diff, 2039/2039, `audita_citas` con solo las dos F08, posición en verde, longitudes (0 de 8) y en que ninguna
  retro trata las series del E1 ni del E2.
- **Duda 1 (E3(c)).** Fundada, y peor de lo que dice: no es solo esta partición; desde muchos orígenes también gana
  el de $D = 0$, y la solución remite al Capítulo 6 como si fuera a desempatar a favor del otro. La explicación
  que falta es $\hat\Phi = 0.994$. Hallazgo 3.
- **Duda 2 ($d = 0$ tras $D = 1$).** En el M3 y el E1 está bien; el problema está en el E3, que fija $d = 1$
  cuando el mismo orden daría $d = 0$. Hallazgo 2; el redactor no lo vio.
- **Duda 4 (E2, $\hat\theta = -0.66$).** Aceptable con 96 datos; lo único que añadiría es la deriva (hallazgo 9).
- **Duda 8 (P6 y E3).** La retro de la P6 da también los $440$ y $428$ del E3: hallazgo 5.
- **Duda 9 (pistas).** Además de P1, P6 y P8, dan el criterio P5, P9 y P10 (hallazgo 6); la de la P6 no me lo
  parece.
- **§4 (el Excel).** «Los nombres de hoja y su contenido se leyeron con openpyxl», pero la nota A73 de la hoja que
  el M3 enlaza sigue con la regla de la varianza: hallazgo 1, que el redactor no menciona.
- **§3, P9 «Cafés de Victoria».** La industria de las cifras no es la que nombra el enunciado: hallazgo 4, no
  señalado.
- **§8, c5-m11-93.** De acuerdo con dejar la nota para no retirar una firma; lo anoto (hallazgo 10), junto con la
  fila de c5-m11-92 del inventario, que el redactor no actualizó.
- **§9, «Para el deck».** No es de mi parte, pero confirma un riesgo del plan (§6): 5 afirmaciones del deck
  publicado reproducen la autoevaluación y el E2 antiguos. Conviene decidir con Javier si esas diapositivas se
  rehacen antes de publicar esta ronda.
- **Duda 12 (`ensambla_cap5.py`).** La comprobación nueva es correcta; el mensaje final «11 preguntas» está escrito
  a mano y no se comprueba (no hace falta: lo cuenta `cuenta_sitio.py`).

## 7 · Guiones de esta verificación (`diagnostico/cap5/comprobaciones/`)

`v5B_bloques_ej.py` · `.out` (E1–E3 como los ve el estudiante, sin red) · `v5B_ejercicios.R` · `.out`
(resolución propia; semillas del E2) · `v5B_e3_extra.R` · `.out` (orden del M3, $\hat\Phi$, muchos orígenes) ·
`v5B_quiz.R` · `.out` · `v5B_p9.R` · `.out` · `v5B_ayuda.R` · `.out` · `v5B_afirma.py` · `.out` ·
`v5B_audita_citas.out` · `v5B_ensamblado.out` · `v5B_verifica_todo.out` · `v5B_bloques_cap5.out` ·
`v5B_cuenta_sitio.out` · `v5B_minutos.out` · `v5B_posicion.out` · `v5B_sin_literales.out` · `v5B_literales.py` ·
`.out` · `v5B_recorrido.js` · `.out` · `v5_firmas_B.txt`. Capturas (ignoradas por git): `diagnostico/cap5/capturas/v5B/`.

## 8 · Reverificación (2026-11-30, tras la §11 de `R5_cambios.md`)

Mismo método, sin editar el capítulo ni sus fuentes. HTML en `05865cee…`: `ensambla_cap5.py` dos veces y
`ensambla_cap6.py` lo dejan idéntico, y el cap. 6 = `HEAD`. Bloques de E1–E3 como los ve el estudiante, sin red:
**59 de 59** líneas (`v5B_bloques_ej_2.out`); verificador de bloques **2073/2073** (`v5B_bloques_cap5_2.out`);
minutos abierto/declarado entre 0.96 y 1.03, quiz 24.5 min (`v5B_minutos_2.out`); posición en verde (3 2 4 1 3 2
1 4); `cuenta_sitio` al día; `sin_literales_diagnostico.py` 0. Por HTTP (8772/9282), 1200 y 375 px: 0 errores de
KaTeX, 0 «$» sueltos, nada se sale; quiz en cuatro pasadas, 11/11; bordes de P3 y P5 como antes; consola limpia
(`v5B_recorrido_2.out`). E3 rehecho con código propio (`v5B_e3_2.R` · `.out`): $d$ = 1 1 1 con $D = 0$ y 0 0 0
con $D = 1$ (kpss/adf/pp); ganadores $-1426.52$ (440, LB 0.0367; 0 de 36 pasan) y $-1403.56$ (429, LB 0.2564);
diferencia 22.956; $\hat\Phi = 0.9936$ (e.e. 0.0035, a 1.85 de 1); partición 14.90 frente a 15.49; 133 orígenes
(dic. 2006–dic. 2017, $h = 12$): RMSE medio 8.16 frente a 7.94, 66 y 67 victorias. Todo coincide.

| # | Veredicto |
|---|---|
| 1 · Excel M3 | **Resuelto** (maestra). A73 de los dos libros: «La varianza describe… pero no decide d ni D… la señal de que sobra una diferencia es un MA estimado pegado a −1»; la otra frase («tapa la tendencia») también se fue. Ninguna celda de texto decide con la varianza; los enlaces del M3 y el M7 responden 200 |
| 2 · E3, $d$ | **Resuelto**: el E3 sigue el orden del M3 y lo imprime (`d_si_D0 1`, `d_si_D1 0`); rejillas con deriva |
| 3 · E3, (c) | **Resuelto**: $\hat\Phi$ en el bloque y en la lectura; (c) dice que en la partición gana por poco el descartado, que desde 133 orígenes pronostican igual y que la elección se apoya en el diagnóstico. Las cifras de los orígenes no están bajo un `#>` (las da [E3-02]); las reproduzco |
| 4 · P9 | **Resuelto**: «cafés, restaurantes y comida para llevar de Victoria» = la industria de $\hat\beta = 0.7026$ (`v5B_p9.out`); el E3 traduce su industria |
| 5 · retro P6 | **Resuelto**: sin 440 ni 428 |
| 6 · pistas | **Resuelto** en P1, P5, P8 y P9. La de la P10 nueva («qué modelos llegó a probar la búsqueda») apunta a la correcta: m |
| 7 · P10 | **Cambia de forma, sigue siendo recuerdo (m)**. La nueva es correcta (en `auto.arima`, `max.P <- min(max.P, floor(serieslength/3/m))`: con 800 y 365, 0), pero repite el ejemplo de la prosa del M10 (l. 39–43: $n = 800$, $m = 365$, $\lfloor n/(3m)\rfloor = 0$) con sus mismas cifras. Opcional: otras cifras que el M10 no da (p. ej. $m = 365$ con $1000$ datos, donde $\lfloor n/(3m)\rfloor$ también vale $0$) |
| 8 · E1 (b) | **Resuelto** |
| 9 · E2, deriva | **Resuelto**: `fa2` con deriva, LB(19) $2.22\times10^{-13}$ bajo `#>` |
| 10 · registro | **Resuelto**: nota de c5-m11-93 sin la referencia rota; fila de c5-m11-92 del inventario con el texto nuevo |
| 11 · longitudes | **Resuelto**: la más larga acierta 1 de 8 (P10: 101 frente a 86–88); la más corta, 0 |

**Registro.** Solo c5-m11-92 cambia de texto respecto a `HEAD` (`v5B_afirma_2.out`); `audita_citas.py` falla solo por
F08 de c5-m11-46, -92 y -93.
- **c5-m11-92 (respaldada; firmo).** FPP3 §9.9 (`arima.txt` l. 851) respalda rechazar la comparación; §9.6 (l. 404),
  el porqué; Cryer y Chan p. 233 (`p0243.txt` l. 13), que $D = 1$ cueste 12 datos (441 − 12 = 429). Las cifras
  ($-1426.52$, $-1403.56$, 22.96, 440, 429) son las de mi rejilla. Los tres literales están en los pasajes.
- **c5-m11-93 (con-matiz; firmo).** FPP3 §5.4 (`toolbox.txt` l. 290 y 295) da las propiedades de los residuales
  para cualquier método; que no dependa del $n$ efectivo es lectura del capítulo, y la nota lo dice. La nota nueva
  («dos SARIMA de aus_retail con distinto d y distinto D») es exacta.
- **c5-m11-46**: sin cambio desde mi firma.

`v5_firmas_B.txt` queda con c5-m11-46, c5-m11-92 y c5-m11-93, una vez cada una: **quité la línea de c5-m11-92 de
la primera lectura**, que firmaba un texto que ya no existe y, repetida, se habría contado como segunda firma.
