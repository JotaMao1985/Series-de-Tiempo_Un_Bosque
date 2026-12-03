# Capítulo 6 · R2 (gráficas) · verificación independiente

Verificador independiente, 2026-12-02. Objetivo: **refutar** la R2, no confirmarla. Objeto: el diff sin commit sobre
`HEAD` (`cbf405f`) en `ensamblado/cap6/chapter.js`, `ensamblado/cap6/templates_*.html`, el armazón de
`crearGraficoBarras` en el cap. 2 y los HTML reensamblados de los caps. 3–6. Especificación: `PLAN_Mejora_Cap6.md` §3 D6
y §4 T2.1–T2.2, y `diagnostico/cap6/graficas.md`. **No se leyó `R2_cambios.md` ni ningún `r2_*`.** No se editó ningún
archivo versionado (el `git diff HEAD --stat` sigue en 10 archivos, +1234 −438, igual que al empezar).

Servidores: HTTP en **127.0.0.1:8766** sobre un directorio del scratchpad con `actual/` (enlace al `Htmls_Series/` del
árbol) y `head/` (`git archive HEAD Htmls_Series`); Chrome sin ventana por CDP en **9280** (cliente
`diagnostico/cap6/diag/chrome.js`). Los dos cerrados al acabar. El HTML servido es el del disco (md5
`44aca29c60a451fd7b7d8c5d5ec4eaf6` en los dos). Capturas en `diagnostico/cap6/capturas/vR2/` (ignorado por git).

## Lo que se corrió

| Guion | Salida | Resultado |
|---|---|---|
| `python3 precalculo/verifica_todo.py` | `comprobaciones/vR2_verifica_todo.out` | 12/12 en verde, entre ellos `compila_tailwind.py --comprobar` (105.7 s), «capítulos 4, 5 y 6 reproducibles» y `audita_proyecto.py` |
| `python3 precalculo/audita_posicion_correcta.py` | `vR2_audita_posicion.out` | 17 quizzes en 12 archivos, ninguno concentra las correctas |
| `vR2_recorrido.js` → `vR2_recorrido.json` | `vR2_recorrido.out`, `vR2_resumen.py` → `vR2_resumen.out` | 14 simuladores × 104 estados × 3 anchos (1200, 800, 375 con `mobile:true`), más el gráfico del quiz y las 2 tablas ordenadas por cada columna. 114 capturas |
| tabla de colores por conjunto (sobre `vR2_recorrido.json`) | `vR2_colores.out` | un color por método en todo el capítulo |
| `vR2_cifras.py` | `vR2_cifras.out` | 69 OK, 4 MAL (las cifras nuevas recalculadas con los datos de `precalculo/salidas/cap6_evaluacion.json`) |
| `vR2_redimensiona.js`, `vR2_redimensiona_nombres.js` | `.out` homónimos | cambio de ancho **sin recargar** (1200 → 375 → 1200) |
| `vR2_caps.js` | `vR2_caps.out` | caps. 2–5, HEAD frente a ahora: 170 lienzos (100 de barras), 0 diferencias |
| `vR2_sonda.js` (prueba del armazón) | `vR2_armazon.out` | `escalaEstricta` hace lo que dice; sin ella, igual que HEAD |
| `vR2_sonda.js` (quiz) | `vR2_quiz.out` | quiz `cap6` (8 ítems) y `auditoria` (1) idénticos a HEAD fuera de `descripcionGrafico` y `alto` |

### Cifras

- **Consola**: ni una excepción ni un `console.error/warn` en 3 anchos × 104 estados + quiz + tablas, ni al
  redimensionar; solo el 404 de `/favicon.ico` del servidor de pruebas.
- **Área de dibujo**: la menor de todo el recorrido es **164.8 px** (1200 px: `mape-cero`, `rmse-vs-mae`,
  `diebold-mariano`); a 375 px ninguna baja de 168.6 px (quiz). Antes: 53 px (`cobertura` a 375).
- **Desborde**: `docSw` igual al ancho de la ventana en los 312 estados; ningún simulador con `scrollWidth > clientWidth`.
- **Ejes**: 0 guiones (signo menos tipográfico en todos los ejes, lecturas y `aria-label`); todos los títulos verticales
  caben; ningún rótulo horizontal solapado al cargar (hueco mínimo ≥ 6.3 px). Giran 21–59° los nombres de `fuga-cv` y
  `tres-casos` a 800/375 y los de `cambio-escala` a 375 (todos los nombres presentes).
- **`aria-label`**: cambia con el estado en los 14 simuladores (p. ej. 15 distintos en 16 estados del M8, 14 en 15 del
  Winkler; los estados repetidos dan el mismo texto, como debe). El quiz ya no dice «Gráfico de la pregunta».
- **Colores**: SARIMA naranja (`#FB6400`), naïve estacional violeta, ETS azul verdoso, deriva rosa, naive azul, media
  pizarra, STL ocre, auto.arima carmín: el mismo color en los 4–6 simuladores donde aparece cada uno y en el quiz.
- **Iconos**: `fa-bomb` (M4) y `fa-arrows-left-right` (M9) se dibujan (16 px de ancho, glifo presente).
- **Las dos Altas de `graficas.md`**: `mape-cero` cambia de verdad la escala (eje 0–100 con tope 100, 0–16 200 con el
  máximo; barras cortadas 16 / 3 / 2 / 2 / 1 / 1 / 0 con topes 100 / 200 / 400 / 1000 / 7800 / 16 000 / 16 100,
  recalculadas = lectura) y las cortadas van en `#9a3412`; `fuga-cv` abre en lineal, y el log es un eje logarítmico
  real (0.01–100, todos los RMSE dentro: 0.0337–12.8984): la barra más alta es el RMSE mayor.
- **Cifras recalculadas** (`vR2_cifras.out`): tope simétrico del M3 (200 en los conflictos, máx. |e| 153.76; 250 en los
  61, máx. 244.62) y ningún dato fuera; MAPE y mediana de `mape_cero`; los productos del M5 con 4 − e decimales frente
  al valor de R (`por_mil`), de 10⁻³ a 10³; RMSE del SARIMA en 4 orígenes (17.23, 31.97, 18.59, 21.64 deslizante);
  dᵢ < 0 en 4 pares DM; la segunda cuenta del M8 (28, 54, 56, 61 de 61) sale entera del porcentaje; el puntaje de
  Winkler del precálculo = ancho + (2/α)·distancia (máx. dif. 1.4·10⁻¹²), mínimo en el ancho 40 con el centro 80 y
  pendiente 19 a su izquierda; afirmaciones de cobertura de la intro (al 80 % el naïve estacional queda corto en los 12
  horizontes; al 95 % alcanza en h = 1–4; ningún método sobre la recta en todos); el eje de la cobertura (80, 40, 0 y
  90 a 100 en 4 estados); el rango del quiz (44.3–47.5); el orden de las barras del M10 en las 12 combinaciones; el
  máximo de los ejes del M6 (80) y «Los otros 34 modelos».
- **Datos**: el `DATOS_CAP6` incrustado en el HTML es idéntico a `precalculo/salidas/cap6_datos.js` y a
  `cap6_evaluacion.json`.
- **Lo que no debía cambiar**: el diff de los caps. 2, 3, 4 y 5 es el mismo en los cuatro (las mismas líneas `+/−`,
  md5 `cb660f09…`, 2 bloques: el comentario y el `...(escalaEstricta ? …)`), y nadie en los caps. 2–5 pasa
  `escalaEstricta`. En navegador, con `{min: −1, max: 1}` y datos de −2.5 a 3: sin la opción el eje va de −3 a 3 (ahora
  y en HEAD); con ella, de −1 a 1 (en HEAD, de −3 a 3: la ignora). Los 170 lienzos de los caps. 2–5 (estado inicial,
  todos los módulos, 1200 y 375 px) dan tipo, escalas, marcas, área y conjuntos idénticos a HEAD.

## Hallazgos

### Alta

1. **`mape-cero`: la intro nueva dice algo que el gráfico desmiente.** «Súbelo hasta el final para ver la escala
   completa: **un único mes hace invisibles a los otros veintitrés**» (`ensamblado/cap6/templates_4_6.html` l. 86–88;
   HTML l. 3395–3397). Con el tope en 16 200 se ven **dos** barras: el mes 9 (16 091.65 %) y el mes 14 (**7 733.86 %**,
   79 px de los 165 del área a 1200). Y en el estado inicial (tope 400) la lectura y el `aria-label` dicen bien «2 barras
   cortadas» mientras la frase anterior habla de «la barra que pasa de él». `graficas.md` ya contaba «los 22 meses
   normales». La frase siguiente sí es cierta: sin el mes del máximo el MAPE sería 441.19 (tres cifras).
   Captura `capturas/vR2/mape-cero-tope16200-1200.png`, `mape-cero-inicial-375.png`; `vR2_cifras.out`.
   **Estado:** abierto. **Propuesta:** «dos meses —uno de ellos a la mitad de la altura del otro— hacen invisibles a los
   otros veintidós», con las dos cifras leídas de `MC.ape` (mejor, que `genera_cap6.R` exporte cuántos meses pasan de,
   p. ej., 1000 %), y «las barras que pasan de él quedan cortadas».

### Media

2. **Los nombres del eje no se reajustan al cambiar el ancho sin recargar.** Al pasar de 1200 a 375 px sin recargar
   (girar el teléfono, abrir la barra lateral a 800, estrechar la ventana), `fuga-cv` conserva los nombres largos sin
   girar y se montan **86 px**; `tres-casos`, **38 px**; `cambio-escala`, 1 px (`vR2_redimensiona_nombres.out`, captura
   `capturas/vR2/fuga-cv-redimensionado-375.png`: ilegible). Al cargar a 375 sí salen cortos y girados. El marco y la
   leyenda de `aLaMedida` sí se reajustan (`vR2_redimensiona.out`). Causa probable: `nombresEnEje` guarda
   `const x = grafico.options.scales.x` al crear el gráfico (`ensamblado/cap6/chapter.js` l. 235–236; HTML l. 8072) y lo
   que escribe después desde `onResize` no llega a las opciones vigentes (tras el cambio, `maxRotation` sigue en 0).
   **Estado:** abierto. **Propuesta:** leer `grafico.options.scales.x` dentro de la función devuelta en cada llamada,
   como hace `aLaMedida` con la leyenda, y repetir `vR2_redimensiona_nombres.js`.
3. **`origen-movil`: lo que la intro manda mirar no ocurre en el estado inicial.** «El interruptor cambia entre ventana
   expansiva y deslizante de 72 meses: fíjate en cómo los meses más viejos pasan a gris claro»
   (`templates_7_9.html` l. 57–58; HTML l. 3960–3961). El simulador abre en el origen 1 de 61 (1954-12, T = 72 = la
   ventana): con la deslizante no se descarta nada, el pronóstico es el mismo (`sarima == sarima_desl`) y el dibujo no
   cambia; solo aparece en la leyenda «Descartado por la ventana», vacío, y el `aria-label` dice «(lo anterior, en gris
   claro)» (`chapter.js` l. 886 y 918). Pasa lo mismo con «Acercar al origen» + ventana deslizante en **cualquier**
   origen (24 meses a la vista < 72): la entrada de la leyenda y el «gris claro» del `aria-label` nombran algo que no
   está. `vR2_cifras.out`, estados `acercar-desl-*` de `vR2_resumen.out`. **Estado:** abierto. **Propuesta:** que la
   intro diga «a partir del segundo origen» (o abrir en un origen posterior), y que la entrada de la leyenda y la frase
   del `aria-label` solo salgan cuando haya meses descartados a la vista.
4. **Winkler: «(la lectura da cuánto sube)» no se cumple al abrir y, cuando se cumple, va con el signo contrario.**
   (`templates_7_9.html` l. 505; HTML l. 4527.) En el estado inicial (centro 80, ancho 40, el mínimo) la lectura «cambio
   del puntaje por unidad de ancho, aquí» da **1.00**: es la pendiente hacia la derecha (`chapter.js` l. 1125–1126 toma
   el ancho siguiente). A la izquierda (ancho 36) da **−19.00**, mientras la intro dice que la curva «sube». La cifra 19
   es correcta (−1 + 40 · ½; recalculada en `vR2_cifras.out`), la afirmación de la intro también; lo que confunde es
   la lectura. **Estado:** abierto. **Propuesta:** una lectura que diga lo que anuncia la intro: «si se estrecha una
   unidad, el puntaje cambia en +19» (pendiente hacia la izquierda, con su signo explicado), o las dos pendientes.

### Baja

5. **`mape-cero`, `aria-label` con tope 100–116:** dice que la mediana (116.73 %) «va como recta discontinua», pero
   con el eje estricto la recta queda fuera y no se dibuja; la leyenda la sigue nombrando (`chapter.js` l. 577 y
   590–593). Propuesta: condicionar la frase a `MC.mape_mediano <= params.tope`.
6. **`sesgo-mape` a 1200 px:** el eje x rotula 80, 100, …, 220 de 20 en 20 y **no rotula el 150**, el mínimo del RMSE
   que nombra la intro (a 800 y 375 sí: 100, 150, 200). `chapter.js` l. 531. `graficas.md` pedía 100, 150 y 200.
7. **Bandas del M2:** con los cuatro métodos y «Bandas del 95 %», las cuatro bandas translúcidas se solapan en una masa
   violeta-gris donde no se distingue de quién es cada una; la leyenda tiene una sola muestra gris (`chapter.js`
   l. 347–372). Mejor que las 8 rayas sin nombre de antes; propuesta: menos opacidad y el borde de cada banda en su
   color, o bandas solo del método enfocado.
8. **Tonos cercanos:** deriva (`#db2777`) y auto.arima (`#be123c`) son rosa y carmín; con los 8 métodos en
   `error-por-horizonte` o `cobertura` las muestras de la leyenda cuestan de separar
   (`capturas/vR2/error-por-horizonte-todos-desl-1200.png`). La mediana del M4 (`#e05a00`, discontinua) sobre barras
   `#FB6400` también se distingue poco (`mape-cero-inicial-375.png`).
9. **`fuga-cv`:** abrir en lineal es lo que decidió el plan (D6) y la intro lo avisa, pero en ese estado las barras de 4
   de los 5 modelos miden menos de 2 px y la comparación que la misma intro pide («compara las dos primeras barras de
   cada modelo») solo se puede hacer tras pulsar el interruptor (`fuga-cv-inicial-1200.png`). El título del eje log
   repite «log» («RMSE (log de la serie), eje logarítmico», `chapter.js` l. 713). Solo nota.
10. **Deslizadores con fecha:** la salida muestra la fecha (M1, M3, M7) pero el `<input type=range>` sigue sin
    `aria-valuetext`: un lector de pantalla anuncia el índice («5»), no «1957-06». Ninguna aparición de
    `aria-valuetext` en el capítulo.
11. **DM (M8):** el eje vertical sigue sin título (dᵢ, en pasajeros²) (`chapter.js` l. 1033); solo lo dice la leyenda.
12. **La segunda cuenta del M8** se reconstruye en el navegador como `round(gana_sarima · n / 100)`
    (`chapter.js` l. 1044). Hoy es exacta (28.0000, 54.0000, 56.0000, 61.0000), pero depende de un porcentaje
    redondeado a 4 decimales; mejor que `genera_cap6.R` (l. 786–792) exporte el conteo.
13. **Copias del armazón:** `plantilla/plantilla-capitulo.html`, los preparciales, los talleres y la guía del proyecto
    conservan `crearGraficoBarras` sin `escalaEstricta`. No rompe nada (nadie la pide), pero el componente queda en dos
    versiones. Los iconos se arreglaron cambiando el nombre en las plantillas del cap. 6, no en el armazón (FA 6.0.0)
    como decía T2.2: el efecto es el pedido.
14. **Descripción de la tabla del M8:** «la cobertura y el tiempo lo cambian»: el Winkler también cambia el orden
    (STL delante de ETS, `backtest.ordenes.winkler95`). Incompleto, no falso.

## Lo que se comprobó y está bien

- Las dos Altas de `graficas.md` (`mape-cero`, `fuga-cv`), la «zona sombreada» del M7 (ahora banda sombreada con su
  entrada de leyenda, solo con la ventana expansiva, y la lectura lo dice con la deslizante), la «línea naranja» del M1
  (recta discontinua «corte»), la marca del M4 (`sesgo-mape`: recta «f = …» y un punto por curva), las barras «que se
  quedan en 1» del M5 (eje log de 10⁻⁴ a 10⁴, la recta de la razón 1; con ×1 ya no queda vacío), el 45.9 % del M8 (la
  lectura da las dos cuentas), la escala de la cobertura, los nombres del M10, la descripción del quiz y los iconos.
- Ninguna cifra a mano en lo nuevo: todo lo que escriben las intros y `aria-label` nuevos sale de `DATOS_CAP6` o de un
  cálculo sobre él, y lo recalculado coincide. No hay citas nuevas.
- Afirmaciones estadísticas nuevas revisadas y correctas: la definición de Winkler («a ese ancho se le suman 2/α = 40
  por cada unidad que el observado quede fuera»), la pendiente < 40 por unidad de ancho y su motivo, el mínimo en el
  borde, la cobertura del naïve estacional al 80 y al 95 %, el AICc «promete un error mayor y comete mucho menos»
  (28.77 frente a 16.20; 43.18 frente a 75.21).

## Lo que no se midió

- Tooltips, modo oscuro, zoom del navegador y un lector de pantalla real (solo `aria-label`).
- Barridos completos: 4–15 estados por simulador, no todos los orígenes ni las 510 parejas del Winkler.
- Los caps. 2–5 solo en su estado inicial (no se movieron sus controles), aunque el código que siguen es el mismo de
  antes salvo la rama de `escalaEstricta`, que no piden.
