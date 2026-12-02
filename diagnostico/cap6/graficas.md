# Capítulo 6 · revisión de gráficas y simuladores (dibujados)

Archivo: `Htmls_Series/capitulo-6-pronostico-evaluacion.html` (commit `c537b0a`, worktree `course-content-improvement-227f2c`,
árbol limpio salvo `diagnostico/cap6/`). Se levantó `python3 -m http.server 8769 --bind 127.0.0.1 --directory Htmls_Series`
y se comprobó que entregaba el mismo archivo (md5 `d6a949f65cee1941b5fb612e4fb2870f` en disco y por HTTP); se cerró al
terminar. Revisado el 2026-12-01 con Chrome sin ventana por CDP (puerto de depuración 9279, perfil temporal, borrado al
salir), con el cliente `chrome.js` copiado del cap. 5. No se tocó el capítulo.

- **Qué se miró**: los **14 simuladores** con `data-simulador` (no 15: la l. 5847 que aparece al buscar es el comentario
  `mi-id` del armazón, y el cap. 6 no tiene simulacro con figuras). Tienen **14 lienzos** de Chart.js, todos con lienzo.
  Además: las dos tablas ordenables `TABLAS_RANKING['backtest']` (M8) y `['nilo']` (M10), ordenadas por cada columna, y el
  **gráfico del quiz** (`AUTOEVALUACIONES['cap6']`, `tipo:'grafico'`, dibujado en el M12). El quiz `auditoria` (M11) no
  tiene gráfico. El cap. 6 **no usa** `.mapa-estacional`.
- **Anchos**: **1200 px** (lienzo 666 px), **800 px** (lienzo 282 px; la barra lateral sigue abierta) y **375 px**
  (`mobile:true`, dsf 2; lienzo 236 px).
- **Estados** (345 estados medidos en total, a los tres anchos), cada simulador en su estado inicial y en sus extremos:
  - **M1 `residual-vs-error`**: cortes 0, 2 (1955-12), 5 (inicial) y 10.
  - **M2 `benchmarks`**: las 4 métricas; bandas encendidas; todos los métodos apagados; solo la media con bandas.
  - **M3 `rmse-vs-mae`**: conflictos 0, 5, 9; los 61 orígenes en 0, 9, 30, 60; vuelta a conflictos.
  - **M4 `sesgo-mape`**: f = 80, 100, 150, 200, 220. **M4 `mape-cero`**: tope 100, 200, 400, 1000, 7800, 16 000, 16 200.
  - **M5 `cambio-escala`**: 10^−3, 10^−1, 10^0, 10^1, 10^3.
  - **M6 `fuga-cv`**: lineal y log. **M6 `seleccion-prueba`**: con y sin el ganador por AICc.
  - **M7 `origen-movil`**: orígenes 1, 31 y 61 en ventana expansiva y deslizante, con y sin banda.
    **M7 `error-por-horizonte`**: los 8 métodos; los 8 con la ventana deslizante; ninguno; SARIMA y su ventana deslizante.
  - **M8 `diebold-mariano`**: los **15** pares rival × horizonte.
  - **M9 `winkler`**: centro 60, 80, 100, 120, 140 × ancho 4, 40, 80, 120 (20 estados).
    **M9 `cobertura`**: 80 % y 95 %, los 8 métodos, ninguno, SARIMA con naïve estacional.
  - **M10 `tres-casos`**: las 12 combinaciones serie × métrica.
- **Cómo**: el método del cap. 5 (`Chart.defaults.animation = false`, `loadModule(n)`, `Runtime/Log.enable`, captura por
  elemento con la cabecera fija desactivada; las `mN-vistaK-800/375.png` son la pantalla real). Lo nuevo respecto del
  cap. 5:
  - Por conjunto de datos: cuántos valores quedan **fuera del eje** y qué conjuntos **no dibujan nada** (un solo punto
    con radio 0, barras a cero).
  - **Guiones** en el texto de cada lectura.
  - Las dos tablas ordenables, pulsando cada cabecera: orden, fila destacada, fila ganadora, celdas «mejor» y región de
    estado (`graficas_extra.js`).
  - Contraste de `DATOS_CAP6` (HTML l. 5452, extraído a `diag/datos_cap6.json`) con las intros, las lecturas, la prosa y
    las tablas (`graficas_datos.py`).
- **Consola**: ninguna excepción ni `console.error/warn` en 12 módulos × 3 anchos × 345 estados; solo el 404 de
  `/favicon.ico` del servidor de pruebas. Ningún dato NaN ni no finito. **Ningún guion** en las 345 lecturas ni en los
  ejes. `docSw` igual al ancho de la ventana en los tres anchos.
- **Red**: ningún dibujo depende de datos en vivo. La TRM y el Nilo van incrustados en `DATOS_CAP6`; el JS no hace
  ningún `fetch`.
- **Recuento**: **37 problemas: 4 Altas, 17 Medias, 16 Bajas** (una Media es la causa común B, contada una vez);
  10 causas comunes al final.
- **Gravedad** (la de los caps. 2–5): **Alta** = oculta contenido o hace que el gráfico diga otra cosa que la prosa o la
  lectura; **Media** = cuesta leerlo o deja fuera a alguien (lector de pantalla, teléfono, 800 px); **Baja** = acabado.

**Guiones y datos**, en `diagnostico/cap6/diag/`:

- `chrome.js`: cliente CDP (copia del cap. 5).
- `graficas_revisa.js` → `graficas_medidas.json`: el recorrido, adaptado de `cap5/diag/graficas_revisa.js`.
- `graficas_resumen.py` → `graficas_resumen.out`: todo, por estado.
- `graficas_tabla.py` → `graficas_tabla.out`: un renglón por lienzo y ancho.
- `graficas_datos.py` → `graficas_datos.out`: datos frente a prosa.
- `graficas_extra.js` → `graficas_extra.out`: iconos, tablas ordenables y gráfico del quiz.

Capturas en `diagnostico/cap6/capturas/` (348 PNG; abreviado `…/` abajo).

**Líneas**: «HTML l.» es el capítulo final; «fuente» es donde hay que corregir, porque el capítulo se reensambla:
- El JS sale de `ensamblado/cap6/chapter.js`: **fuente = HTML − 7644** en la zona del capítulo (HTML l. 7648–8931).
- Las intros y los lienzos salen de `ensamblado/cap6/templates_*.html`: M1–M3 `templates_1_3.html` (HTML − 2732); M4–M6
  `templates_4_6.html` (HTML − 3290); M7 `templates_7_9.html` (HTML − 3853); M8–M9 `templates_7_9.html` (HTML − 3972);
  M10 `templates_10_12.html` (HTML − 4600).
- El armazón de gráficos (HTML l. 5843–6652) y las tablas ordenables (l. 7454–7628) vienen del cap. 2 por la cadena
  2 → 6.
- Los datos, de `precalculo/genera_cap6.R` → `precalculo/salidas/cap6_evaluacion.json` / `cap6_datos.js`.

**Lo que funciona**:

- **Las cifras de las intros y de las tablas de prosa cuadran con los datos incrustados**: 7.7–9.0 y 6.8–32.0 del M1
  (7.7194–9.0329 y 6.8409–31.9634), la razón 0.845 en 1955-12 y «1 de los 11»; la tabla de los cuatro métodos (M2); los
  10 conflictos del M3, todos con el RMSE a favor del naïve estacional y el MAE a favor de la deriva, como dice la intro;
  25 / 37.5 / 50 % del MAPE (M4); 0.0476 / 0.0391 de la regresión sobre rezagos (M6); 16.20 → 75.21 y +364 % (M6);
  10.35 → 22.61 y 41.74 → 42.65 (M7); las p de Diebold–Mariano (M8); la tabla de sesgo y cobertura (M9); las tres series
  del M10 (el SARIMA primero en las cuatro métricas del selector, el naïve primero en la TRM y la deriva última en el
  Nilo, con todas las métricas).
- **Las tablas ordenables ordenan bien**: la fila destacada es la que dice el texto (SARIMA airline; Deriva). Por
  cobertura el SARIMA queda quinto y por segundos `auto.arima` último, como dice el pie. En el Nilo, la deriva es primera
  por partición y quinta (última) por origen móvil.
- **El arreglo de la leyenda llega bien** en los 13 lienzos que usan `crearGraficoLinea` / `crearGraficoBarras`: rayas
  con su discontinuidad para las líneas y cajas para las barras. Las rectas sin etiqueta no ensucian la leyenda.
- **Signo menos tipográfico** en todos los ejes y en todas las lecturas, aunque el `fmt()` propio no lo pone (ver causa J).

---

## M1 · `residual-vs-error` — HTML l. 2791 (fuente `templates_1_3.html` l. 59) · JS HTML l. 7735 (fuente l. 91)

- **Pretende**: «A la izquierda de la **línea naranja** el modelo está describiendo datos que usó para estimarse; a la
  derecha está pronosticando».
- **Se ve**: la serie en verde hasta el corte, en gris después, y el pronóstico a 12 meses en naranja discontinuo. Las
  lecturas cuadran con `RVE.cortes`.
- **Problemas**
  1. **[Media]** **No hay ninguna línea naranja que marque el corte.** Lo único naranja es el pronóstico, que está a la
     derecha del corte y solo ocupa 12 de 144 meses. El corte se adivina por el cambio de verde a gris. Intro HTML
     l. 2793 (fuente l. 61); conjuntos JS HTML l. 7757–7771 (fuente l. 113–127). `…/m1-residual-vs-error-1200.png`
  2. **[Media]** El simulador pasa `scales: { x: { ticks: { maxTicksLimit: 12 } } }` (HTML l. 7776, fuente l. 132) y
     pierde `marcasLegibles`. A 1200 el eje rotula `AAAA-MM` crudo («1949-01…1960-01»). A 800 y 375 px rota los
     rótulos y elige meses irregulares: «1950-03, 1951-05…» a 800; «1950-05, 1951-09…» a 375. El área baja a 120–124 px.
     Común A y D. `…/m1-residual-vs-error-800.png`
  3. **[Baja]** La salida del deslizador muestra el índice («5»), no el corte («1957-06»), que solo aparece en la lectura.

## M2 · `benchmarks` — HTML l. 3008 (fuente l. 276) · JS HTML l. 7802 (fuente l. 158)

- **Se ve**: la media plana, el naïve plano, la deriva inclinada y el naïve estacional con forma de año, como dice la
  intro. El ranking de la lectura coincide con la tabla de la prosa en las cuatro métricas. El eje x rotula «1959 · mar ·
  may…».
- **Problemas**
  1. **[Media]** **«Bandas del 95 %»** dibuja **8 líneas de puntos sin nombre**: dos por método, del mismo color que su
     pronóstico, filtradas de la leyenda. No se sabe de quién es cada una. La banda inferior de la media (57) lleva el eje
     a 0, y lo observado (342–622) queda en la mitad de arriba. JS HTML l. 7825–7834 (fuente l. 181–190).
     `…/m2-benchmarks-bandas-1200.png`

## M3 · `rmse-vs-mae` — HTML l. 3184 (fuente l. 452) · JS HTML l. 7870 (fuente l. 226)

- **Se ve**: en los 10 orígenes en conflicto, la deriva con picos de 86–154 y el naïve estacional parejo, en 59–68, como
  dice la intro.
- **Problemas**
  1. **[Baja]** El deslizador cuenta índices (0–9 o 0–60) y conserva el índice al cambiar de lista: el mismo «9» pasa de
     1959-05 a 1955-09 al apagar «Solo los orígenes en conflicto». JS HTML l. 7914–7922 (fuente l. 270–278).
  2. **[Baja]** `min/max: ±140` son solo sugeridos (causa E). En el origen 61 el eje pasa a −150…250 y la escala deja
     de ser simétrica. `graficas_resumen.out`, estado `todos-i60`.

## M4 · `sesgo-mape` — HTML l. 3333 (fuente `templates_4_6.html` l. 43) · JS HTML l. 7931 (fuente l. 287)

- **Pretende**: «Mueve el deslizador y compara el MAPE en 100 (25 %) con el de 200 (50 %)».
- **Se ve**: las tres curvas normalizadas, con los mínimos donde dice la intro. La lectura cambia con el deslizador; el
  dibujo, no.
- **Problemas**
  1. **[Media]** **La marca del pronóstico elegido no se dibuja.** Es un conjunto con un solo valor no nulo (2.2) y
     `pointRadius: 0` (JS HTML l. 7947 y 7953, fuente l. 303 y 309): ni punto ni segmento. En los 18 estados medidos el
     gráfico es idéntico. `graficas_resumen.out` («INVISIBLE … un solo punto con radio 0»);
     `…/m4-sesgo-mape-f200-1200.png`
  2. **[Media]** **El eje x no rotula 100, 150 ni 200**, los tres valores que nombra la intro. Rotula «80, 96, 112, 128,
     144, 160, 176, 192, 208», porque pasa `scales.x` con `maxTicksLimit: 10` (JS HTML l. 7959–7961) y pierde
     `marcasLegibles`. Común A.
  3. **[Baja]** Área de 142 / 88 / 91 px a 1200 / 800 / 375 px. A 375 los rótulos del eje x quedan a 1 px unos de
     otros. Común D.

## M4 · `mape-cero` — HTML l. 3374 (fuente l. 84) · JS HTML l. 7987 (fuente l. 343)

- **Pretende**: «**Ajusta el umbral de la escala para poder ver algo**: con la escala completa, un único mes hace
  invisibles a los otros veintitrés».
- **Se ve**: el mismo gráfico con cualquier tope. El eje llega siempre a 18 000, los 22 meses normales quedan como una
  raya en el 0, y la recta de la mediana (116.7 %) se confunde con el eje.
- **Problemas**
  1. **[Alta]** **El deslizador no cambia la escala.** El tope se pasa como `max` a `crearGraficoBarras`, que lo usa como
     `suggestedMax` (armazón HTML l. 6479–6480). El eje crece hasta contener la barra de 16 091.65 %. Con tope 100 la
     lectura dice «**barras que se salen del gráfico 16**»; el eje mide 0–18 000 y no se sale ninguna. El simulador no
     puede mostrar lo que la intro manda mirar. JS HTML l. 7999–8003 y 8005 (fuente l. 355–359, 361).
     `…/m4-mape-cero-tope100-1200.png`, `…-tope400-1200.png`, `…-tope16200-1200.png`; causa común E.
  2. **[Baja]** El icono del `<h4>`, `fa-explosion`, no existe en Font Awesome 6.0.0: hueco a la izquierda del título
     (HTML l. 3375, fuente l. 85). Común G.

## M5 · `cambio-escala` — HTML l. 3529 (fuente l. 239) · JS HTML l. 8029 (fuente l. 385)

- **Pretende**: «Las barras son cada métrica dividida por su valor original: **las que se quedan en 1** son las que se
  pueden comparar».
- **Se ve**: barras de log₁₀ de la razón. Las cuatro métricas intactas **no tienen barra** (log₁₀ 1 = 0), y el RMSE y el
  MAE suben o bajan 1–3 unidades.
- **Problemas**
  1. **[Media]** El dibujo no muestra «1» en ningún sitio:
     - la escala es log₁₀, el eje vertical no tiene título y solo la leyenda lo dice;
     - las métricas «que se quedan en 1» son justo las que no se dibujan;
     - con el factor ×1 el lienzo queda **vacío** (todas las barras a 0, `graficas_resumen.out`).

     JS HTML l. 8048–8054 (fuente l. 404–410). `…/m5-cambio-escala-1200.png`, `…-exp0-1200.png`
  2. **[Baja]** La lectura multiplica en el navegador y escribe «RMSE 76 994.6000», con cuatro decimales que no son de R.
     R da 76 994.5886 (`cambio_escala.por_mil.rmse`). JS HTML l. 8059 (fuente l. 415). El rótulo del deslizador escribe
     la potencia con acento circunflejo: «Factor de escala, 10^ 3».

## M6 · `fuga-cv` — HTML l. 3686 (fuente l. 396) · JS HTML l. 8075 (fuente l. 431)

- **Pretende**: «Cuando la barra del k-fold es mucho más baja que la del bloque final, el método está prometiendo un error
  que no va a ocurrir».
- **Se ve** (escala logarítmica, el estado inicial): **14 de las 15 barras son negativas** y cuelgan del 0. Cuanto menor
  es el RMSE, más larga es la barra.
- **Problemas**
  1. **[Alta]** **El dibujo se lee al revés.** En «3 vecinos», la barra naranja del k-fold (log₁₀ 0.0805 = −1.09) es
     **más larga** que la negra del error real (log₁₀ 0.1917 = −0.72). A la vista promete más error, cuando promete
     menos. Lo mismo en «1 vecino» y en «estacionales». El eje vertical (−2.0 … 1.5) no tiene título. Solo la lectura
     dice «log₁₀ del RMSE». «Más baja» es literalmente cierto (el extremo queda más abajo), pero quien compara longitudes
     de barra, que es como se lee un diagrama de barras, saca la conclusión contraria a la del módulo. JS HTML
     l. 8084–8096 (fuente l. 440–452). `…/m6-fuga-cv-1200.png`; `graficas_datos.out`.
  2. **[Media]** A 800 px el eje x rotula 3 de los 5 modelos («rezagos, vecinos3, polinomio»), y a 375 px, 2. Las
     barras de «vecinos1» y «estacionales» quedan sin nombre. Común F.

## M6 · `seleccion-prueba` — HTML l. 3736 (fuente l. 446) · JS HTML l. 8122 (fuente l. 478)

- **Se ve**: el ganador por validación en naranja en (16.20, 75.21), muy por encima de la diagonal; el ganador por AICc
  en (28.77, 43.18). Lo que dice la intro.
- **Problemas**
  1. **[Baja]** Es el único gráfico hecho con `new Chart` directamente (JS HTML l. 8167–8193, fuente l. 523–549), sin el
     armazón:
     - la leyenda pinta cajas (la diagonal es una caja punteada);
     - «Los 36 modelos» rotula **34** puntos (los dos ganadores van aparte);
     - el máximo de los ejes es `maxEje` (78.97), que sale como marca «79.0» pegada al 70.

     `…/m6-seleccion-prueba-aicc-1200.png`
  2. **[Baja]** «el que gana por AICc, que **promete menos** y cumple mejor»: promete un RMSE de 28.77, mayor que 16.20.
     Se lee bien solo si «menos» significa «menos rendimiento». Intro HTML l. 3742 (fuente l. 452).

## M7 · `origen-movil` — HTML l. 3905 (fuente `templates_7_9.html` l. 52) · JS HTML l. 8217 (fuente l. 573)

- **Pretende**: «**La zona sombreada** es el entrenamiento de ese origen […] fíjate en cómo se encoge la zona
  sombreada».
- **Se ve**: líneas sin relleno. El entrenamiento va en verde oscuro, lo descartado por la ventana en gris claro, y la
  banda del 95 % son dos rayas naranjas finas.
- **Problemas**
  1. **[Alta]** **No hay ninguna zona sombreada**: ningún conjunto lleva `fill`, ni hay plugin que la dibuje. La intro
     manda mirar un elemento que no existe, dos veces. Intro HTML l. 3907 y 3910 (fuente l. 54 y 57); conjuntos JS HTML
     l. 8242–8253 (fuente l. 598–609). `…/m7-origen-movil-desl-i60-1200.png`
  2. **[Media]** Los doce meses pronosticados ocupan 1/12 del eje: ~53 px a 1200 y ~17 px a 375. Allí se amontonan
     cuatro líneas y la banda. Con `scales.x` propio (l. 8258) las fechas salen `AAAA-MM`, rotadas y salteadas a 800/375,
     y la leyenda de 4–5 líneas deja el área en 108 / 90 px. Común A y D. `…/m7-origen-movil-375.png`
  3. **[Baja]** «Banda del 95 %» no hace nada con la ventana deslizante (`params.banda && !params.deslizante`, l. 8250),
     sin aviso. El deslizador va de 0 a 60 y la lectura dice «1 de 61 … 61 de 61».

## M7 · `error-por-horizonte` — HTML l. 3940 (fuente l. 87) · JS HTML l. 8288 (fuente l. 644)

- **Se ve**: SARIMA 10.35 → 22.61 y el naïve estacional plano en 41.6–43.4, como la intro.
- **Problemas**
  1. **[Media]** **Los colores de los métodos cambian respecto del simulador de al lado.**
     - En `origen-movil` el SARIMA es naranja, el naïve estacional violeta y el ETS azul verdoso.
     - Aquí el SARIMA es ocre (`#a16207`), el naïve estacional azul verdoso y el ETS rojo: `PALETA6[i]` va por la
       posición de la fila (l. 8305).
     - «SARIMA, ventana deslizante» va en el naranja del «Naive» (l. 8311).

     Causa H. `…/m7-error-por-horizonte-todos-desl-1200.png`
  2. **[Media]** A 800 y 375 px el eje x rota los rótulos y salta de dos en dos: «h=1, h=3 … h=11». **h = 12, el
     horizonte del que habla todo el módulo, queda sin rótulo.** El área mide 83 / 64 px. Común A y D.
     `…/m7-error-por-horizonte-800.png`

## M8 · `TABLAS_RANKING['backtest']` — HTML l. 4199 · JS HTML l. 8663 (fuente l. 1019)

- **Se ve**: la tabla ordena bien por las 7 columnas (`graficas_extra.out`).
- **Problemas**
  1. **[Alta]** **La prosa manda ordenar la tabla y da otras cifras.** «Ordena por *segundos* y `auto.arima` queda
     último con **118.61 s** frente a los **0.44 s** del airline —**270 veces más lento**—» (HTML l. 4215–4216, fuente
     `templates_7_9.html` l. 243–244). Al ordenar, la tabla da **110.94 s y 0.42 s**, una razón de 264. Son los
     valores de `precalculo/salidas/cap6_evaluacion.json` (l. 1408 y 2318). Las mismas cifras viejas se repiten en
     HTML l. 4280 (fuente l. 308) y en el quiz, l. 8882 (fuente `chapter.js` l. 1238). `…/m8-tabla-backtest-segundos-1200.png`
  2. **[Baja]** La descripción dice «las **cinco** métricas puntuales dan el mismo orden», pero la tabla tiene cuatro
     (RMSE, MAE, MAPE, MASE). JS HTML l. 8667 (fuente l. 1023). Lo mismo en la nota de `tres-casos` (l. 8527).
  3. **[Baja]** A 375 px la tabla se desplaza dentro de su marco (301 de 541 px): sin desplazar no se ven Winkler ni
     Segundos, que son las columnas que la prosa manda pulsar.

## M8 · `diebold-mariano` — HTML l. 4237 (fuente l. 265) · JS HTML l. 8349 (fuente l. 705)

- **Se ve**: los 15 pares con su estadístico y su p, idénticos a la tabla de la prosa.
- **Problemas**
  1. **[Media]** **El 45.9 % de la intro no aparece en ningún estado.** El renglón «orígenes con dᵢ < 0 (gana el
     SARIMA)» cuenta a un horizonte: contra auto.arima da 20, 23 y 23 de 61 (32.8–37.7 %). El 45.9 % de la intro
     (l. 4242) y de la tabla es otra cuenta (`gana_por_origen`, el error de los 12 horizontes juntos). Lo mismo con el
     naïve estacional: 88.5 % en la tabla y 49/61 = 80.3 % en la lectura a h = 12. Las dos cuentas usan las mismas
     palabras. JS HTML l. 8371 y 8376 (fuente l. 727, 732). `graficas_datos.out`
  2. **[Baja]** A 800 y 375 px las 61 barras miden 1.4 y 1.1 px de ancho.

## M9 · `winkler` — HTML l. 4421 (fuente l. 449) · JS HTML l. 8404 (fuente l. 760)

- **Pretende**: «en cuanto se sale, el puntaje se dispara **con pendiente 2/α = 40**. El mínimo está justo en el borde».
- **Se ve**: la curva puntaje–ancho para el centro elegido. Con el centro inicial (100) el observado nunca se sale, y la
  curva es la recta puntaje = ancho con el mínimo en el ancho 4.
- **Problemas**
  1. **[Media]** **El dibujo no muestra la pendiente que anuncia la intro.** En el eje horizontal va el ancho. Al
     salirse, el puntaje sube **19** por unidad de ancho que se estrecha (`1 − 2/α · ½`; de 1524 a 80 entre los anchos
     4 y 80 con el centro en 60), no 40. El 40 es por unidad de distancia fuera del intervalo, que el gráfico no tiene
     como eje. En el estado inicial no hay «borde»: hay que mover el centro para verlo. Intro HTML l. 4425 (fuente
     l. 453). `…/m9-winkler-c60-a4-1200.png`; `graficas_datos.out`.
  2. **[Baja]** Acabado:
     - el eje x rota a 45° y rotula 4, 12 … 116 (sin el 120), por los `scales` propios (l. 8427–8430);
     - el título del eje y se corta («Puntaje de Winkler (menor es mejor») a los tres anchos;
     - el marcador queda medio recortado en los anchos 4 y 120;
     - el icono `fa-arrows-left-right-to-line` no existe en FA 6.0.0 (HTML l. 4422, fuente l. 450; común G).

## M9 · `cobertura` — HTML l. 4436 (fuente l. 464) · JS HTML l. 8459 (fuente l. 815)

- **Pretende**: «los métodos **sesgados** se quedan cortos **a todos los horizontes**, y los que sobrestiman su propia
  incertidumbre se pasan por arriba».
- **Se ve**: con el eje de 0 a 105, todas las líneas en una franja de ~20 px por encima de la raya de 80–95.
- **Problemas**
  1. **[Media]** **La escala aplasta lo que se quiere ver.** `min: 0, max: 105` (JS HTML l. 8492) da las marcas
     «0, 20, 40, 60, 80, **105**». Las desviaciones de 1–5 puntos, que son el mensaje del simulador, no se distinguen.
     El área mide 130 / 71 / 53 px a 1200 / 800 / 375. `…/m9-cobertura-1200.png`, `…/m9-cobertura-375.png`
  2. **[Media]** **En el estado inicial (95 %) la frase de la intro no se cumple.** El naïve estacional, sesgado (+0.91),
     queda **por encima** del nominal en 4 de 12 horizontes (96.7 % en h = 1–2, 95.1 % en h = 3–4). Al 95 % el naïve y
     la deriva también lo superan en 2–3 horizontes largos. La frase solo vale al 80 %. Intro HTML l. 4440 (fuente
     l. 468); `graficas_datos.out`.
  3. **[Baja]** «La **línea de puntos** es el nivel prometido»: es una raya discontinua gris (`borderDash: [6, 4]`).

## M10 · `tres-casos` — HTML l. 4623 (fuente `templates_10_12.html` l. 23) · JS HTML l. 8523 (fuente l. 879)

- **Se ve**: en las 12 combinaciones, el ranking de la lectura y la nota fija de cada serie se cumplen con todas las
  métricas.
- **Problemas**
  1. **[Media]** **El eje x nombra la mitad de las barras**: a 1200, «SARIMA airline, ETS sobre log, Naive estacional,
     Naive» (4 de 8); a 800/375, 2 de 8. Las barras de auto.arima, STL, Deriva y Media no tienen nombre en el dibujo.
     Común F. `…/m10-tres-casos-1200.png`, `…-375.png`
  2. **[Baja]** La nota de AirPassengers dice «primero en las **cinco** métricas puntuales» y el selector ofrece cuatro
     (l. 8527).

## M12 · gráfico del quiz (`AUTOEVALUACIONES['cap6']`, pregunta 6) — JS HTML l. 8857 (fuente l. 1213)

- **Se ve**: la cobertura al 80 % del naïve estacional, plana en 44–48 % frente a la raya del 80 %, como dicen la
  pregunta y las retros.
- **Problemas**
  1. **[Media]** **Sin `descripcionGrafico`**: el lienzo se anuncia como «Gráfico de la pregunta» (armazón HTML l. 6830).
     La pregunta se responde mirando. Es el mismo defecto que el cap. 5.
  2. **[Baja]** Área de 90 / 93 px a 800 / 375; a 375, «h=9» y «h=11» se tocan. `…/m12-quiz-grafico1-375.png`

---

## Causas comunes

- **A. Un simulador que pasa `scales` propios pierde los ejes del armazón** (`crearGraficoLinea`, `Object.assign`
  superficial; lo advierte el armazón, HTML l. 6157–6164). En el cap. 6 lo hacen siete gráficos:
  - `residual-vs-error` y `origen-movil` (`x`): fechas `AAAA-MM` crudas, rotadas y salteadas a 800/375;
  - `sesgo-mape` (`x`): sin 100, 150 ni 200;
  - `error-por-horizonte` y `cobertura` (`x` e `y`): sin h = 12 a 800/375;
  - `winkler` (`x` e `y`): rotación a 45°;
  - el quiz (`y`).

  Con el `y` propio pierden también `rotuloVertical` (signo menos) y la línea del 0, sin efecto visible hoy porque todos
  esos ejes son positivos. El arreglo es del cap. 6 (fuente `chapter.js`): `tituloX`/`tituloY` en lugar de `scales`.
- **B. Ningún `aria-label` cambia con el estado [Media].** Los 14 lienzos llevan la descripción fija del HTML: una sola
  por simulador en los 345 estados. El cap. 6 no tiene correlogramas, así que `descripcionCorrelograma()` no le sirve.
  Necesita su propio ayudante (cifras de la lectura en el `aria-label`). El quiz cae en el «Gráfico de la pregunta» del
  armazón (M12).
- **C. Muestra de la leyenda: arreglo heredado que llega bien**, salvo en `seleccion-prueba`, que crea el gráfico con
  `new Chart` y no pasa por `etiquetasDeLeyendaLinea`.
- **D. Áreas de dibujo por debajo de 144 px.**
  - 1200: `sesgo-mape` 142, `error-por-horizonte` 142, `winkler` 132, `cobertura` 130, quiz 128.
  - 800: `cobertura` 71, `error-por-horizonte` 83, `sesgo-mape` 88, quiz 90, `origen-movil` 108, `residual-vs-error`
    120, `mape-cero` 125, `winkler` 132, `fuga-cv` 135, `cambio-escala` 136.
  - 375: `cobertura` 53, `error-por-horizonte` 64, `origen-movil` 90, `sesgo-mape` 91, quiz 93, `residual-vs-error` 124.

  Son marcos de altura fija (`grafico-wrapper` 240–290 px) con leyendas que a 800/375 ocupan 3–5 líneas (76–120 px).
- **E. `crearGraficoBarras` trata `min`/`max` como sugeridos** (armazón HTML l. 6479–6480, cadena 2 → 6). Un simulador
  no puede fijar una escala más corta que sus datos. Es la causa de la Alta del M4 (`mape-cero`) y de la asimetría del
  M3. Hace falta una opción de escala estricta (`min`/`max` reales, con las barras recortadas a propósito), o que el
  simulador recorte sus datos.
- **F. Ejes de categorías con nombres largos**: `marcasLegibles` no los toca («cualquier otra cosa: no se toca») y el
  salto automático de Chart.js se come la mitad de los nombres: `tres-casos` (4 de 8 a 1200, 2 de 8 a 800/375) y
  `fuga-cv` (3 y 2 de 5). Del armazón, aunque en el cap. 6 es donde se nota.
- **G. Font Awesome 6.0.0** (HTML l. 18; cadena 2 → 6): dos iconos vacíos, `fa-explosion` (M4) y
  `fa-arrows-left-right-to-line` (M9). Los demás se dibujan (`graficas_extra.out`).
- **H. `PALETA6` por posición de fila** (JS HTML l. 7660, fuente l. 16): el color de un método depende de su lugar en la
  tabla de cada simulador. El SARIMA es naranja en M1/M7 `origen-movil` y ocre en M7 `error-por-horizonte` y M9
  `cobertura`; el naïve estacional es violeta, azul verdoso o el primario según el gráfico. Conviene un color fijo por
  método.
- **I. Intros que describen elementos que no se dibujan** (cap. 6): la «línea naranja» (M1), la «zona sombreada» (M7),
  la marca del deslizador (M4 `sesgo-mape`), la «línea de puntos» (M9), las barras que «se quedan en 1» (M5) y el tope
  que deja «ver algo» (M4 `mape-cero`). Conviene revisar cada intro frente al dibujo real y frente al estado inicial,
  como ya pasó en el cap. 5 (causa H allí).
- **J. `fmt()` del cap. 6 no pone signo menos** (JS HTML l. 7673, fuente l. 29). Sin efecto visible hoy: todo lo que
  escribe pasa por `actualizarLectura` → `conSignoMenos`, y las tablas ordenables no tienen negativos (0 guiones en 345
  lecturas). Es un riesgo latente para la próxima columna o etiqueta con negativos.

## Lo que no se midió

- Barridos completos de los deslizadores: se tomaron los extremos y 3–5 puntos intermedios (los 61 orígenes de M3/M7
  no se recorrieron uno a uno; del Winkler, 20 de las 510 parejas).
- Tooltips (no se pasó el ratón), el giro del teléfono, el modo oscuro y el zoom del navegador.
- Un lector de pantalla real: solo se leyeron `aria-label`, `role` y la región viva común.
- Los quiz más allá del gráfico (respuestas y retros): son de la revisión de ejercicios. Las tablas de prosa que se
  desplazan a 800/375 (p. ej. la del M1): fuera de esta lente.
