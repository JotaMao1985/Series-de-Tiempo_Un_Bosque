# R2 · Registro de cambios · Capítulo 6 «Pronóstico y evaluación» · gráficas y simuladores

Ronda R2 del `PLAN_Mejora_Cap6.md` (tareas T2.1 y T2.2; decisión D6 y §7, pregunta 3). Fecha: 2026-12-02. Un solo redactor.
Especificación: `diagnostico/cap6/graficas.md` (37 problemas: 4 Altas, 17 Medias, 16 Bajas; causas comunes A–J). Base: `cbf405f`
(la R1 publicada y registrada). Sin commit ni push.

**Archivos tocados**

| archivo | qué |
|---|---|
| `Htmls_Series/capitulo-2-estacionariedad-acf-pacf.html` (a mano) | **T2.2**: en `crearGraficoBarras`, la opción `escalaEstricta` (con ella `min`/`max` son los límites reales del eje y lo que pasa se recorta; sin ella, `suggestedMin`/`suggestedMax` como siempre) y su comentario. Nada más |
| `Htmls_Series/capitulo-3-…`, `-4-…`, `-5-…` | reensamblados en cadena (`ensambla_cap3.py --escribir`, luego 4 y 5): cambian **solo** en esa función |
| `ensamblado/cap6/chapter.js` | ayudantes nuevos (`COLOR_METODO`/`colorDe`, `CORTO_METODO`, el plugin `marcaVertical`, `ariaLienzo`, `rangoDe`, `salidaDe`, `ejeY`, `ejeLogaritmico`, `aLaMedida`, `nombresEnEje`), `fmt()` con signo menos, los `pintar()` de los 14 simuladores, la descripción de la tabla `backtest`, y la `descripcionGrafico`, el `alto` y el dibujo del gráfico del quiz. Ni enunciados, ni opciones, ni orden, ni clave, ni retros del quiz |
| `ensamblado/cap6/templates_1_3.html`, `_4_6`, `_7_9`, `_10_12` | alto inicial de los 14 marcos; los dos iconos; las intros de M1, M2, M3, M4 (`mape-cero`), M5, M6 (las dos), M7 (`origen-movil`), M8 (`diebold-mariano`) y M9 (las dos) |
| `Htmls_Series/capitulo-6-pronostico-evaluacion.html` | reensamblado (`ensambla_cap6.py`), reproducible |
| `diagnostico/cap6/comprobaciones/r2_*` | guiones y salidas de la ronda |
| `diagnostico/cap6/capturas/r2/` | capturas (git las ignora) |

**No se tocó**: la plantilla y la guía del proyecto (su `crearGraficoBarras` es una versión anterior a la del cap. 2 —sin
`tituloY`, `marcasLegibles` ni la leyenda nueva— y la escala estricta no les hace falta), el cap. 1 (no tiene la función),
`preparcial-corte-*.html`, `taller-*.html`, `simulacro.js`, los bancos, `ensamblado/componentes/`, ningún bloque de código,
`genera_cap6.R` ni los datos. Ninguna clase nueva de Tailwind. Ninguna cita, autor, año ni fuente nuevos.

**Guiones** (`diagnostico/cap6/comprobaciones/`)

| guion | salida | qué hace |
|---|---|---|
| `r2_recorrido.js` | `r2_recorrido_{antes,despues}.json` y `.log` | el recorrido de la lectura de gráficas (`diag/graficas_revisa.js`) con el **mismo guion** para HEAD y para el árbol: los 14 simuladores en los estados de `graficas.md` (116 por ancho), el gráfico del quiz, las dos tablas ordenables por cada columna (de `diag/graficas_extra.js`) y los iconos vacíos, a 1200, 800 y 375 px; Chrome sin ventana en el 9278. Mide área de dibujo, ejes y sus rótulos (solapes, giro), leyenda, `aria-label`, colores de cada serie, datos fuera del eje, conjuntos que no dibujan nada, marcadores en el borde, guiones, desbordes y consola. Un estado nuevo (`acercar-i30`) no hace nada en HEAD, que no tiene ese control |
| `r2_resumen.py` | `r2_resumen.out` | el resumen comparado: por simulador y ancho, antes → después |
| `r2_caps.js` | `r2_caps_{antes,despues}.json` y `.log` | copia de `cap5/comprobaciones/r2_recorrido.js`: los caps. 2 a 5, todos los módulos, a 1200, 800 y 375 px |
| `r2_caps_compara.py` | `r2_caps_compara.out` | los caps. 2 a 5 antes y después, lienzo a lienzo |
| `r2_solo_armazon.py` | `r2_solo_armazon.out` | caps. 2 a 5 = HEAD + las dos sustituciones de T2.2, byte a byte; cap. 1, plantilla, guía, portada, preparciales, talleres y `ensamblado/componentes/` idénticos a HEAD; la función del cap. 6 = la del cap. 2 |
| `r2_cifras.py` | `r2_cifras.out` | lo que afirman las intros y lecturas nuevas, contra `DATOS_CAP6` (15 comprobaciones) |
| `r2_rapido.js` | — | la comprobación rápida que se usó mientras se editaba (estado inicial de los 12 módulos) |
| — | `r2_verifica_todo.out`, `r2_bloques.out`, `r2_tailwind.out`, `r2_audita_posicion.out`, `r2_sin_literales.out` | los verificadores al cerrar |

«Antes» es HEAD servido desde `git archive` (`www/antes/` en el scratchpad) y «después», el árbol (enlace `www/despues/`), los dos por
un solo `http.server` en el 8765, cerrado al acabar. Capturas: `capturas/r2/{antes,despues}/mN-<simulador>[-<estado>]-<ancho>.png`,
`mN-vistaK-{800,375}.png` (pantalla real), `m8-tabla-backtest-*`, `m10-tabla-nilo-*`, `m12-quiz-grafico1-*`.

---

## 1. Los 37 problemas, uno por fila

Estados: **A** arreglado · **P** en parte · **R1** lo resolvió la ronda R1 (comprobado que dibujo y prosa casan) · **N** no tocado, con motivo.
«Antes» y «después», las medidas de `r2_resumen.out` (mínimo sobre todos los estados medidos).

| Ficha | Problema | Estado | Qué se hizo, o por qué no |
|---|---|---|---|
| M1 `residual-vs-error` | 1 [Media] no hay línea naranja que marque el corte | **A** | Línea vertical discontinua con el rótulo «corte», entre el último mes de entrenamiento y el primero pronosticado (plugin `marcaVertical` del capítulo). La intro dice ahora «a la izquierda de la línea vertical discontinua (el corte)» |
| | 2 [Media] `scales` propios: `AAAA-MM` crudo, rotado; área 120–124 px | **A** | Ejes del armazón: rotula los eneros con su año («1949 … 1960» a 1200; «1950 1953 1956 1959» a 800 y 375), sin giro. Área mínima 171.6 / 120.5 / 123.5 → 192.8 / 218.8 / 221.8 px (1200 / 800 / 375) |
| | 3 [Baja] la salida del deslizador dice el índice | **A** | La salida dice la fecha del corte («1957-06») |
| M2 `benchmarks` | 1 [Media] 8 líneas de puntos sin nombre; el eje baja a 0 | **A** | Cada banda va sombreada en el color de su método entre sus dos límites, y una sola entrada de leyenda, «Banda del 95 % (del color de su método)»; el `aria-label` da el tramo de cada banda. El eje sigue bajando hasta el límite inferior de la banda de la media (57), que es lo que hay que ver de la media: no se recorta |
| M3 `rmse-vs-mae` | 1 [Baja] el deslizador conserva el índice al cambiar de lista | **A** | Conserva el **origen**: al pasar a los 61, el mismo; al volver a los conflictos, el conflicto más cercano en el tiempo. La salida dice la fecha. La intro decía «marca la casilla» con la casilla ya marcada: ahora «se abre con la casilla marcada … (desmárcala para recorrer los 61)» |
| | 2 [Baja] ±140 sugerido; en el origen 61 el eje pasa a −150…250 | **A** | Escala estricta y simétrica, fija en cada lista: ±200 con los conflictos y ±250 con los 61 (la decena de 50 por encima del mayor error de la lista; ninguna barra recortada, `r2_cifras.out`) |
| M4 `sesgo-mape` | 1 [Media] la marca del pronóstico elegido no se dibuja | **A** | Línea vertical con «f = 150» y un punto sobre cada curva en el f elegido; el conjunto invisible desaparece (`r2_resumen.out`: «un solo punto con radio 0» → nada) |
| | 2 [Media] el eje x no rotula 100, 150 ni 200 | **A** | Ejes del armazón (`tituloX`/`tituloY`): «80, 100 … 220» a 1200 y «100, 150, 200» a 800 y 375 |
| | 3 [Baja] área 142 / 88 / 91 px | **A** | 142.4 / 88.2 / 91.2 → 183.6 / 203.6 / 206.6 px (mínimos a 1200 / 800 / 375) |
| M4 `mape-cero` | 1 **[Alta]** el deslizador no cambia la escala | **A** | `escalaEstricta: true` (T2.2): el tope es el máximo real del eje; las barras que pasan de él quedan cortadas y van en un naranja más oscuro (la muestra de la leyenda sigue en el naranja de las enteras). Medido: con tope 100 el eje va de 0 a 100 y 16 meses se cortan; 200 → 3; 400 → 2; 7800 → 1; 16 000 y 16 200 → 0 (antes, 0–18 000 en todos). Meses como números (el eje rotula 1, 3, 6 … 24). La lectura (R1) dice «meses por encima del tope (barra cortada, más oscura)». La intro se rehízo para el dibujo nuevo |
| | 2 [Baja] `fa-explosion` no existe en FA 6.0.0 | **A** | `fa-bomb`; medido: se dibuja (ningún icono vacío en los 12 módulos) |
| M5 `cambio-escala` | 1 [Media] el dibujo no muestra «1»; con ×1 el lienzo queda vacío | **A** | Las barras son la **razón**, en un eje logarítmico de verdad (0.0001 a 10 000, rotulado en potencias de 10, con título): crecen desde abajo y las métricas intactas llegan justo a la recta «Sin cambio (razón = 1)». Con ×1 las seis llegan a la recta; ningún conjunto queda sin dibujo (antes, «todas las barras a 0»). La intro dice «en un eje logarítmico … llegan justo a la recta discontinua» |
| | 2 [Baja] «76 994.6000» con decimales que no son de R; «10^ 3» | **A** | Con ×1000 se lee `cambio_escala.por_mil` (76 994.5886, la cifra de R); con otro factor, la original por 10^e con 4 − e decimales (los que trae). El rótulo es «Factor de escala (potencia de 10)» y la salida dice «×1000», «×0.001» |
| M6 `fuga-cv` | 1 **[Alta]** escala logarítmica al abrir y el dibujo se lee al revés | **A** | Se abre con el eje **lineal**. El interruptor ya no dibuja log₁₀ en un eje lineal (que colgaba del 0) sino un eje logarítmico (0.01–100) con las barras creciendo desde abajo: la barra más alta es siempre el RMSE mayor. Ejes con título. La intro y la lectura lo dicen |
| | 2 [Media] el eje x nombra 3 de 5 (800) y 2 de 5 (375) | **A** | Los cinco nombres, siempre (`nombresEnEje`): a 1200, el nombre del modelo partido en renglones («Tendencia lineal + / indicadoras de mes»); en el lienzo estrecho, la primera palabra («Regresión», «1 vecino», «3 vecinos», «Tendencia», «Polinomio»), girada si no cabe (22° a 800 y 28° a 375 px). Ningún solape |
| M6 `seleccion-prueba` | 1 [Baja] `new Chart` sin el armazón: leyenda de cajas; «36 modelos» rotula 34; marca «79.0» | **A** | Sigue siendo un `new Chart` (es un diagrama de dispersión con dos ejes numéricos; `crearGraficoLinea` tiene el x de categorías), pero con la muestra de leyenda del armazón (`etiquetasDeLeyendaLinea`: puntos para los puntos, raya discontinua para la diagonal) y el signo menos en los ejes; «Los otros 34 modelos» (contado); el eje acaba en la decena siguiente (80) |
| | 2 [Baja] «promete menos y cumple mejor» | **A** | «que en la validación promete un error mayor y en el bloque nuevo comete mucho menos» (28.77 > 16.20 y 43.18 < 75.21, `r2_cifras.out`) |
| M7 `origen-movil` | 1 **[Alta]** «zona sombreada» que no existe | **R1** | La intro ya no la nombra (dice «la línea verde oscura es el entrenamiento… los meses más viejos pasan a gris claro»), y es lo que se dibuja. Además ahora la banda del 95 % sí va sombreada, con su entrada de leyenda |
| | 2 [Media] 12 meses en 1/12 del eje; `AAAA-MM` crudo; área 108 / 90 px | **A** | Ejes del armazón (años); línea vertical «origen»; interruptor nuevo **«Acercar al origen»** (los dos años anteriores y el año pronosticado; apagado al abrir, para ver encogerse la ventana); marco de 320 / 380 px. Área mínima 181.6 / 86.5 / 76 → 212.8 / 252.8 / 239.8 px (1200 / 800 / 375) |
| | 3 [Baja] «Banda del 95 %» no hace nada con la deslizante; «1 de 61» con un deslizador 0–60 | **A** | Con la deslizante y la banda pedida, la lectura dice «banda del 95 %: solo con la ventana expansiva» (el precálculo no la guarda para la deslizante). La salida del deslizador dice la fecha |
| M7 `error-por-horizonte` | 1 [Media] los colores de los métodos cambian de un simulador a otro | **A** | Causa H: un color por método en todo el capítulo (`COLOR_METODO`). «SARIMA, ventana deslizante» va en el naranja del SARIMA, discontinuo |
| | 2 [Media] sin h = 12 a 800/375; área 83 / 64 px | **A** | Horizontes como números con el título «Horizonte h (meses)»: el armazón rotula 1, 2, 4, 6, 8, 10, 12 (el 1 y el 12 siempre). `beginAtZero` sin sustituir el eje. Área mínima 120.4 / 46.7 / 48.2 → 181.6 / 251.6 / 238.6 px (1200 / 800 / 375, con los nueve) |
| M8 tabla `backtest` | 1 **[Alta]** la prosa da otros segundos que la tabla | **R1** | La prosa los lee de los datos (`<!--DATO:…-->`): hoy «112.59 s frente a los 0.41 s … unas 275 veces», los mismos que la tabla ordenada por segundos (`r2_resumen.out`, tablas) |
| | 2 [Baja] «las cinco métricas puntuales» y la tabla tiene cuatro | **A** | «las cuatro métricas puntuales (RMSE, MAE, MAPE y MASE) dan el mismo orden» (comprobado en `r2_cifras.out`). Lo mismo en la nota de `tres-casos` |
| | 3 [Baja] a 375 px la tabla se desplaza y no se ven Winkler ni Segundos | **N** | Es el componente `.tabla-ranking` (cadena 2 → 6, también en los caps. 3–5 y en la guía), fuera de T2.2, y la tabla se puede desplazar. Ver dudas |
| M8 `diebold-mariano` | 1 [Media] el 45.9 % de la intro no aparece en ningún estado | **A** | La lectura da las dos cuentas con nombres distintos: «orígenes con dᵢ < 0 a h = 12 (gana el SARIMA a este horizonte) 23 de 61» y «orígenes que gana el SARIMA con los 12 horizontes juntos (los de la tabla) 28 de 61 (45.9 %)», esta de `gana_por_origen`. La intro lo anuncia |
| | 2 [Baja] barras de 1.4 / 1.1 px | **A** | `barPercentage` 0.9 y `categoryPercentage` 1 en este gráfico: ~3 px a 375 |
| M9 `winkler` | 1 [Media] la pendiente que anuncia la intro no es la del dibujo; el estado inicial no tiene borde | **A** | Se abre con el centro en 80 y el ancho 40: el borde y el mínimo de la curva (comprobado). La intro explica que el 40 es por unidad que el observado queda fuera y que, por unidad de **ancho**, la curva sube menos (estrechar una unidad aleja el extremo media unidad); la lectura da «cambio del puntaje por unidad de ancho, aquí» (−19.00 a la izquierda del borde, 1.00 a la derecha) y «penalización por unidad fuera del intervalo 2/α = 40» |
| | 2 [Baja] eje girado sin el 120; título cortado; marcador recortado; icono | **A** | Ejes del armazón (sin giro); título «Puntaje de Winkler» y «(menor es mejor)» en la leyenda; el marcador con `clip: false` (se dibuja entero; el arnés lo sigue contando «en el borde» porque mide la distancia al borde, no el recorte); `fa-arrows-left-right`, que 6.0.0 dibuja |
| M9 `cobertura` | 1 [Media] 0–105 aplasta las desviaciones; área 130 / 71 / 53 | **A** | El eje va de la decena por debajo del mínimo mostrado hasta 100 (80–100 al abrir; 10–100 con la media). Área mínima 130.4 / 51.7 / 53.2 → 181.6 / 267.6 / 254.6 px |
| | 2 [Media] al 95 % (estado inicial) la frase de la intro no se cumple | **A** | Intro reescrita: «al 80 %, el naïve estacional, en los doce horizontes; al 95 %, con el que se abre, su intervalo es más ancho y en los primeros horizontes todavía alcanza» (12 de 12 por debajo al 80 %; al 95 %, en h = 1–4 alcanza, `r2_cifras.out`) |
| | 3 [Baja] «línea de puntos» | **A** | «La recta discontinua gris» |
| M10 `tres-casos` | 1 [Media] el eje x nombra la mitad de las barras | **A** | Los ocho (siete en el Nilo) siempre: a 1200, nombres completos en renglones; en el estrecho, nombres cortos (`CORTO_METODO`: «N. estacional», «Escalón+AR(1)»…) girados lo que haga falta (41° a 800 y 59° a 375); marco de 300 / 390 px; área mínima 154.8 / 155.8 / 158.8 → 182.8 / 242.2 / 232.9 px |
| | 2 [Baja] «cinco métricas» | **A** | «primero en las cuatro métricas del selector» |
| M12 quiz | 1 [Media] sin `descripcionGrafico` | **A** | «Cobertura empírica del intervalo del 80 % del naïve estacional en los horizontes 1 a 12: entre 44.3 y 47.5 %, frente al nivel nominal del 80 %, dibujado como recta discontinua gris», calculada de `INTER` en el navegador. Dice lo que se ve, no el diagnóstico. Enunciado, opciones, orden, clave y retros, intactos |
| | 2 [Baja] área 90 / 93 px; «h=9» y «h=11» se tocan | **A** | `alto: 290`; ejes del armazón (1, 3, 6, 9, 12 a 375): 127.6 / 89.9 / 92.9 → 187.6 / 165.6 / 168.6 px |
| Común B | [Media] ningún `aria-label` cambia con el estado | **A** | `ariaLienzo()` en cada `pintar()`, con las cifras de la lectura y el signo menos. Distintos por simulador (a cada ancho): 4, 7, 7, 5, 7, 5, 2, 2, 7, 5, 15, 20, 6, 12 (antes, 1 en todos); el del quiz, fijo y descriptivo |

**Recuento:** 37 = **34 arreglados (A), 2 de la R1 (las Altas del M7 y del M8, comprobadas) y 1 no tocado (N: la tabla a 375 px)**, y
ninguno en parte. Por gravedad: Altas 2 A + 2 R1; Medias 17 A; Bajas 15 A + 1 N. (La tabla tiene 36 filas numeradas más la de la causa B.)

**Causas comunes**: A (ningún simulador pasa `scales`: `tituloX`/`tituloY`, y `ejeY()` para `beginAtZero` o un mínimo, que mezcla
claves en el eje del armazón sin sustituirlo); B (arriba); C (`seleccion-prueba` con la muestra del armazón); D (marcos y leyenda
compacta: **ninguna área por debajo de 144 px en ningún estado**; mínimas 164.8 / 165.6 / 168.6 px a 1200 / 800 / 375, antes 120.4 /
46.7 / 48.2, con 29 lienzo×ancho por debajo); E (T2.2, §2); F (`nombresEnEje`, en `fuga-cv`, `tres-casos` y `cambio-escala`, que a 375 px
también salteaba nombres); G (los dos iconos); H (`COLOR_METODO`, §3); I (las intros, §4); J (`fmt()` con signo menos y sin «−0.00»).

## 2. T2.2 · la escala estricta de `crearGraficoBarras` (armazón)

En el cap. 2 (a mano), dentro de la función y nada más:

```js
              ...(opciones.escalaEstricta
                ? { min: opciones.min, max: opciones.max }
                : {
                    suggestedMin: opciones.min !== undefined ? opciones.min : -1,
                    suggestedMax: opciones.max !== undefined ? opciones.max : 1
                  }),
```

y un párrafo en su comentario. Sin `escalaEstricta` el objeto del eje tiene las mismas claves con los mismos valores que antes. El 3 se
reensambló con `ensambla_cap3.py --escribir` (en modo de verificación decía «difiere: +12 / −2», solo esas líneas) y luego el 4, el 5 y
el 6. Lo usan en el 6 `mape-cero` (el tope) y `rmse-vs-mae` (la escala simétrica).

- `r2_solo_armazon.py`: caps. 2, 3, 4 y 5 = HEAD + esas dos sustituciones, byte a byte; cap. 1, plantilla, guía, portada, los dos
  preparciales, los dos talleres y `ensamblado/componentes/` idénticos a HEAD; la función del cap. 6 = la del cap. 2.
- Que funciona: en `mape-cero` el eje mide exactamente el tope en los 8 estados (0–100, 0–200, 0–400, 0–1000, 0–7800, 0–16 000,
  0–16 200; antes 0–18 000 en todos) y el arnés cuenta las barras recortadas a propósito (51 valores fuera del eje entre los 8 estados).
- Que lo que no la pide se ve igual: `r2_caps.js` recorrió los caps. 2, 3, 4 y 5 enteros, antes (HEAD) y después, a 1200, 800 y
  375 px: **255 lienzos (150 de barras)**, con su `aria-label`, área, leyenda, ejes (mínimo, máximo, rótulos pintados), conjuntos,
  tablas, recortes y consola. `r2_caps_compara.py` → **idénticos** (`r2_caps_compara.out`), salvo 52 medidas de maquetación que
  oscilan una décima de píxel (o 1 px en un `scrollWidth`) entre dos cargas cualesquiera —anchos de tabla y huecos entre rótulos—, que
  el guion tolera y cuenta; ningún eje de barras cambia de mínimo, máximo ni rótulos. Consola limpia en los dos.

## 3. Lo propio del capítulo 6 (`chapter.js`)

- **Colores** (H): `COLOR_METODO` por id — SARIMA (y el ARIMA(1,1,1) del Nilo) naranja `#FB6400`, auto.arima carmín, ETS azul verdoso,
  STL ocre, naïve estacional violeta, deriva rosa, naïve azul, media pizarra, los dos escalones verde azulado y oliva; lo observado
  sigue en verde oscuro y lo posterior al origen en gris. Medido en todos los lienzos y estados: **un solo color por método** (antes, el
  naïve estacional tenía 4, la deriva 3 y el naïve, la media y el ETS 2). Los métodos del M2, que vienen por nombre, se traducen a id.
- **Ayudantes**: el plugin `marcaVertical` (registrado en esta página, dibuja solo si el gráfico lo pide), `aLaMedida` (leyenda
  compacta y alto de teléfono por debajo de 420 px de lienzo, y lo que haya que reajustar con el ancho, en `onResize`),
  `nombresEnEje`, `ejeY`, `ejeLogaritmico`, `ariaLienzo`, `rangoDe`, `salidaDe`. Las opciones de un gráfico ya creado se cambian clave a
  clave: copiar su objeto de opciones arrastraba claves internas y Chart.js fallaba («t.startsWith is not a function», visto y
  corregido durante la ronda).
- **Horizontes** como números («1» … «12») con el título «Horizonte h (meses)» en M3, M7, M9 y el quiz: el armazón rotula siempre el 1
  y el 12.

## 4. Intros revisadas frente al dibujo y al estado inicial (causa I)

Se leyeron las 14 frente a `params` y a lo dibujado. Se tocaron diez: M1 (la línea), M2 (la banda sombreada), M3 (la casilla ya
marcada), M4 `mape-cero` (el tope), M5 (el eje logarítmico y la recta), M6 `fuga-cv` (se abre lineal), M6 `seleccion-prueba`
(«promete un error mayor»), M7 `origen-movil` (la línea del origen y «Acercar»), M8 `diebold-mariano` (las dos cuentas) y M9 las dos
(`winkler`: el 40 por unidad fuera, el borde y el nuevo estado inicial; `cobertura`: la frase que fallaba al 95 % y «la recta
discontinua gris»). **Errores de contenido** corregidos al hacerlo: la pendiente de 40 del Winkler, la frase de la cobertura al 95 %, y
«promete menos» del M6; las cifras que sostienen las frases nuevas están en `r2_cifras.out` (15/15). Las demás intros (M4
`sesgo-mape`, M7 `error-por-horizonte`, M10) ya casaban con el dibujo.

## 5. Verificación al cierre

- `python3 precalculo/verifica_todo.py` → **12 verificadores en verde**, código 0 (`r2_verifica_todo.out`): entre ellos, el cap. 3 y los
  caps. 4, 5 y 6 reproducibles, la guía del proyecto reproducible y auditada (`ensambla_proyecto.py --revisar`, `audita_proyecto.py`),
  Tailwind al día y el reparto de la opción correcta.
- `MPLBACKEND=Agg python3 precalculo/verifica_bloques_cap6.py --html …capitulo-6…` → **488 de 488 cifras, 161 de 161 marcas `#>`, 0 avisos
  de convergencia, 0 bloques con discrepancias**, código 0 (`r2_bloques.out`; ningún bloque se tocó).
- `compila_tailwind.py --comprobar` → código 0 (`r2_tailwind.out`): ninguna clase nueva.
- `audita_posicion_correcta.py` → «Ningún instrumento concentra las correctas» (`r2_audita_posicion.out`).
- `python3 -I diagnostico/cap6/comprobaciones/sin_literales_diagnostico.py` → 252 archivos, **0 coincidencias** (`r2_sin_literales.out`).
- `ensambla_cap6.py` dos veces seguidas: md5 `44aca29c60a451fd7b7d8c5d5ec4eaf6` las dos; `ensambla_cap3.py` (modo de verificación) →
  «reproducible byte a byte».
- `r2_solo_armazon.py` → «solo el armazón fuera del cap. 6» (`r2_solo_armazon.out`).
- `r2_cifras.py` → 15 de 15 (`r2_cifras.out`).
- **Por HTTP** (`r2_recorrido.js`, antes y después con el mismo guion; 116 estados por ancho más el quiz, a 1200, 800 y 375 px;
  `r2_resumen.out`):
  - Consola: solo el 404 del favicon, antes y después; ningún lienzo sin gráfico; `docSw` igual al ancho a los tres anchos.
  - Ninguna área de dibujo por debajo de 144 px en ningún estado (antes, 29 lienzo×ancho; mínimas 164.8 / 165.6 / 168.6 px).
  - `aria-label`: todos los simuladores cambian con el estado (antes, uno fijo por simulador); el quiz tiene su descripción.
  - Ningún solape ni rótulo fuera en los ejes horizontales, antes ni después; pero antes Chart.js los giraba 50° en seis simuladores
    (fechas y horizontes, a 800 y 375 px, y el Winkler a los tres anchos), y ahora solo giran los nombres de `fuga-cv`, `tres-casos` y
    `cambio-escala` en el lienzo estrecho. Ningún guion en ejes, lecturas ni `aria-label`.
  - Colores: un color por método en todos los lienzos y estados.
  - Iconos: ninguno vacío en los 12 módulos (antes, `fa-explosion` y `fa-arrows-left-right-to-line`).
  - Las dos tablas ordenables: mismo orden, misma fila destacada y mismo estado por cada columna antes y después; solo cambia la
    descripción de `backtest` («cuatro métricas»).
- Capturas miradas: M1, M2 (bandas), M4 `mape-cero` (tope 200 a 800 px), M5 (×0.1 a 375 px), M6 `fuga-cv` (log, 1200), M6 selección
  (800), M7 `origen-movil` (375), M7 horizonte (los nueve, 800), M8 (375), M9 `winkler` (1200), M9 cobertura (80 % con los ocho, 800),
  M10 (800). El resto se juzgó por las medidas.

## 6. Lo que no se pudo comprobar, y lo que queda

- **Lector de pantalla real**: no; se leyeron los `aria-label` (todos, en todos los estados).
- Tooltips, giro del teléfono, modo oscuro, zoom: no. Los tooltips del eje de horizontes dicen ahora «1»…«12» en vez de «h=1»; el
  título del eje lo aclara en el dibujo.
- **El arnés y el borde**: los «marcadores en el borde» del M4 `sesgo-mape` (13) y del M9 `winkler` (10) miden la distancia del punto al
  borde, no el recorte: los dos conjuntos llevan `clip: false` y se dibujan enteros (capturas `m4-sesgo-mape-f80-*`, `m9-winkler-c60-a4-*`).
- **Barras a cero** que siguen en el resumen («17 barras a 0» en `diebold-mariano`, «1 barra a 0» en `rmse-vs-mae`) son datos: dᵢ = 0
  exacto y un error de pronóstico nulo.
- **Nombres girados**: en el lienzo estrecho `tres-casos` gira sus nombres cortos 41° (800) y 59° (375), `fuga-cv` 22° y 28°, y
  `cambio-escala` 38° (a 375). Se leen, pero no son horizontales.
- Las prosas nuevas (diez intros, rótulos de lectura) no pasaron por el par académico.

## Dudas para la sesión maestra

1. **La tabla ordenable a 375 px** (M8-3): ¿se toca el componente `.tabla-ranking` (cadena 2 → 6, caps. 3–5 y guía) para fijar la
   columna del método o avisar de que hay más columnas, o se deja el desplazamiento? No lo hice: es otra función del armazón.
2. **«Acercar al origen»** es un control nuevo en el M7. Si se prefiere no añadir controles, lo que resuelve M7-2 sin él es la línea del
   origen y el marco más alto; la R3 puede decidir.
3. **El estado inicial del Winkler** pasó del centro 100 al 80 (para que el borde esté a la vista al abrir). La prosa de debajo no
   dependía del estado inicial, pero conviene que el par lo lea.
4. **El eje de la cobertura se ajusta** a lo que se muestra: al encender la media pasa de 80–100 a 10–100. Es lo que pide M9-1, pero el
   eje se mueve con los interruptores; la alternativa era fijarlo en 40–100 y dejar fuera la media.
5. **Plantilla y guía**: su `crearGraficoBarras` es anterior a la del cap. 2 (sin `tituloY`, `marcasLegibles` ni la leyenda nueva). No la
   toqué (no la necesitan y el encargo pedía no cambiar nada para quien no pide la opción); si algún día se sincroniza, la opción va con ella.

## Tras el verificador

Un verificador independiente revisó la ronda (`R2_verificacion.md`, guiones `comprobaciones/vR2_*`); la sesión maestra decidió lo que
sigue y se aplicó con las mismas reglas (solo la fuente de `ensamblado/cap6/`, reensamblado del 6; el armazón no se volvió a tocar).
**Donde esta sección contradice a las de arriba, manda ella** (los colores de la deriva y del escalón con AR(1), las bandas del M2, la
lectura del Winkler, la segunda cuenta del M8 y las cifras de cierre).

| # | grav. | lo que dijo el verificador | lo que se hizo | comprobación |
|---|---|---|---|---|
| 1 | **Alta** | `mape-cero`: la intro decía que «un único mes hace invisibles a los otros veintitrés»; con el tope al final se ven dos (16 091.65 y 7733.86 %), y al abrir hay dos cortadas | Intro reescrita sin contar a mano: «las barras que pasan de él quedan cortadas … (la lectura dice cuántas son). Súbelo hasta el final …: unos pocos meses enormes dejan a todos los demás como rayas pegadas al cero. Bájalo y aparecen. El mayor de todos tuvo un retorno de −0.0029 % … y basta para llevar el MAPE de la serie a cuatro cifras» | `r2_cifras.out`: con el tope 16 200 solo 2 meses pasan del 5 % de la altura y el resto queda por debajo del 1.5 % (el mayor, 218.34 %); sin el mes del máximo el MAPE sería 441.19 (tres cifras) |
| 2 | Media | los nombres del eje no se reajustan al cambiar el ancho sin recargar | `nombresEnEje` lee `grafico.options.scales.x` en cada llamada (guardarlo al crear el gráfico dejaba fuera lo que escribía `onResize`) | `r2b_redimensiona_nombres.js` (copia del guion del verificador en 8765/9278) → `.out`: de 1200 a 375 px sin recargar, `fuga-cv`, `tres-casos` y `cambio-escala` pasan a los nombres cortos y girados (26°, 59°, 38°), igual que al cargar a 375; captura `capturas/r2/tres-casos-redimensionado-375.png` |
| 3 | Media | `origen-movil`: en el primer origen (T = 72 = ventana) y con «Acercar» la deslizante no descarta nada a la vista, pero intro, leyenda y `aria-label` hablaban del gris | La entrada «Descartado por la ventana» y el «gris claro» del `aria-label` solo salen si hay meses descartados **a la vista**; si no, el `aria-label` dice «que en este origen son todos» o «los N meses anteriores, descartados, fuera de la vista». La lectura da cuántos descarta. La intro: «en el primer origen las dos coinciden, porque la ventana abarca todo lo observado; desde el segundo, los meses más viejos pasan a gris claro … —con «Acercar al origen» quedan a la izquierda, fuera de la vista—». «Acercar» se queda | `r2_cifras.out` (T = ventana = 72 y el mismo pronóstico en el primer origen; 1 descartado en el segundo; con «Acercar» nunca a la vista); `r2_resumen.out`, estados `desl-i0` y `acercar-i30` |
| 4 | Media | Winkler: «(la lectura da cuánto sube)» y la lectura daba 1.00 o −19.00 | Dos renglones con nombre y signo: «si se estrecha, el puntaje cambia por unidad de ancho» y «si se ensancha, …» (al abrir, +19.00 y +1.00; en un extremo, «—»). La intro: «(la lectura da cuánto cambia el puntaje al estrecharlo y al ensancharlo)» | `r2_cifras.out`: con el centro en 80 y el ancho 40, +19 y +1 |
| 5a | Baja | `mape-cero`: el `aria-label` y la leyenda nombran la mediana aunque el tope la deje fuera | La recta solo se dibuja (y la leyenda y el `aria-label` solo la nombran) si cae dentro del eje; si no, el `aria-label` dice que «queda por encima del tope y no se dibuja». Además va en gris oscuro: en naranja no se distinguía de las barras (hallazgo 8) | tope 100 frente a la mediana 116.73 (`r2_cifras.out`) |
| 5b | Baja | `sesgo-mape` a 1200 px no rotula el 150 | Marcas propias del simulador: múltiplos de 10 si caben (80, 90 … 220 a 1200) y si no, de 50 (100, 150, 200 a 800 y 375), sin el aclarado de Chart.js | `r2_resumen.out` |
| 5c | Baja | bandas del M2 indistinguibles con las cuatro | Cada banda con sus dos límites en trazo continuo de su color (el pronóstico va discontinuo), sombreado al 6 % y **su entrada en la leyenda** («Banda 95 % · Media», …); marco de 340 / 400 px con las bandas | captura `capturas/r2/despues/m2-benchmarks-bandas-*.png` |
| 5d | Baja | deriva (rosa) y auto.arima (carmín) se confunden | Deriva en oliva `#4d7c0f` (el escalón con AR(1), que no va en ninguna línea, pasa a verde `#15803d`) | `r2_cifras.out`: los 8 métodos de las líneas con ≥ 3:1 sobre blanco (el menor, el naranja del SARIMA, 3.03); deriva–auto.arima ΔE 99.5 (antes 26.5); el par más cercano de toda la paleta, ETS–media, ΔE 20.9 (azul verdoso frente a pizarra) |
| 5e | Baja | DM sin título en el eje y | «dᵢ (pasajeros²)» | — |
| 5f | Baja | la segunda cuenta del M8 sale de un porcentaje redondeado | Se cuenta en el navegador, origen a origen, con el RMSE de cada origen de la tabla (`rmse_origenes`, la regla estricta del generador); el porcentaje es el del generador; con auto.arima añade «empatan en 17» (los orígenes en que elige el *airline*) | `r2_cifras.out`: la cuenta coincide con `gana_por_origen` en los 7 rivales |
| 5g | Baja | deslizadores con fecha sin `aria-valuetext` | `rotulaDeslizador()` pone la fecha (M1, M3, M7) o el factor (M5) en la salida y en `aria-valuetext` del `<input>`, desde el capítulo, sin tocar `crearControles()` del armazón | `r2_resumen.out` (salidas) |
| 9 | — | (nota) título del eje log de `fuga-cv` repite «log» | «RMSE (serie en logaritmos), escala log.» | — |
| 14 | — | la descripción de la tabla del M8 olvida que el Winkler también cambia el orden | «… y la cobertura, el puntaje de Winkler y el tiempo lo cambian» | `r2_cifras.out` |

**Las dudas, resueltas por la sesión maestra:** (1) `.tabla-ranking` a 375 px: **pendiente**, no se toca en esta ronda (M8-3 sigue N);
(2) «Acercar al origen» se queda, con el punto 3; (3) el Winkler centrado en 80, bien; (4) el eje de cobertura que pasa a 10–100 al
encender la media, bien: el título del eje («Cobertura empírica (%)») y el `aria-label` («eje de 10 a 100 %») lo dicen; (5) la
plantilla, la guía del proyecto y las copias de preparciales y talleres se quedan **sin `escalaEstricta`** (anotado; el hallazgo 13 del
verificador, también: los iconos se cambiaron en las plantillas del cap. 6, no en el armazón).

**Recuento tras el verificador:** sigue siendo 34 A, 2 R1 y 1 N (M8-3, pendiente por decisión de la sesión maestra).

Además, la intro del M2 dice ahora lo que se dibuja con las bandas («cada método lleva los dos límites de su banda en su color, con un
sombreado tenue entre ellos»).

**Verificación al cierre, tras las correcciones** (sustituye a las cifras de §5 donde difieran):

- `verifica_todo.py` → **12 en verde**, código 0 (`r2_verifica_todo.out`, de la última pasada, con el capítulo final).
- Bloques del cap. 6 → **488 / 488 cifras, 161 / 161 marcas, 0 avisos, 0 bloques con discrepancias** (`r2_bloques.out`).
- `compila_tailwind.py --comprobar` → 0 (`r2_tailwind.out`); `audita_posicion_correcta.py` → «Ningún instrumento concentra las
  correctas»; `sin_literales_diagnostico.py` → 0 coincidencias; `r2_solo_armazon.py` → «solo el armazón fuera del cap. 6» (los caps.
  2–5 siguen siendo HEAD + la función).
- `ensambla_cap6.py` dos veces: md5 `4761c0216496cceb0974acb52b5fbfa6` las dos.
- `r2_cifras.py` → **26 / 26** (las 15 de antes y 11 nuevas: las de esta tabla y la paleta).
- Recorrido por HTTP con el mismo guion (`r2_recorrido_despues.json` rehecho; el «antes» es el de HEAD; `r2_resumen.out`): consola
  limpia salvo el favicon; **ninguna área por debajo de 144 px** (mínima 164.8 px); un color por método en todos los lienzos (la deriva,
  `#4d7c0f` en sus cuatro simuladores); `origen-movil` sin «Descartado por la ventana» en `desl-i0` ni en `acercar-i30` y con él en
  `desl-i60` («los 60 meses anteriores, descartados, en gris claro»); `mape-cero` con tope 100 sin la recta ni su entrada de leyenda;
  M2 con nueve entradas de leyenda y área mínima 224.8 / 244.8 / 247.8 px; el Winkler al abrir da +19.00 y +1.00; el M8 da «28 de 61
  (45.9 %); empatan en 17». El cambio posterior a ese recorrido es solo la frase de la intro del M2.
- `r2b_redimensiona_nombres.js` → `.out`: los nombres se reajustan al estrechar sin recargar (§ punto 2).
- HTTP 8765 y Chrome 9278 cerrados al acabar.
