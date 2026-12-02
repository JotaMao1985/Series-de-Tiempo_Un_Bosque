# R1 del capítulo 6 · verificación B (maquinaria, reproducibilidad, lo que ve el estudiante)

Verificador independiente, 2026-12-02. Revisé el diff sin commit sobre `HEAD` (`911495b`) sin leer
`R1_cambios.md` ni ningún `r1_*`. No edité ningún archivo versionado: el reensamblado se hizo sobre una copia
del árbol en el scratchpad, y los casos fabricados sobre copias del HTML. Puertos usados: 8766 (HTTP) y 9280
(Chrome sin ventana), ya cerrados. Guiones y salidas: `diagnostico/cap6/comprobaciones/vB_*`; capturas en
`diagnostico/cap6/capturas/vB/` (ignorado por git).

## Lo que corrí, con cifras

### 1. Bloques solos, como los copia el estudiante (`vB_extrae_bloques.py`, `vB_corre_solos.py`)

- Extraje del HTML ensamblado los 25 bloques (14 de R y 11 de Python) con el texto que copia el botón
  (`textContent`). Cada uno corrió **solo**, en su propia carpeta vacía, con `Rscript --vanilla` o `python3 -I`,
  sin silenciar avisos.
- **25 de 25 terminan con código 0, ninguno emite un aviso.** Cifras de las marcas `#>` (de línea y en línea):
  **488 de 488** con el criterio del verificador del repo; **486 de 488** por ficha exacta. Las dos que faltan no
  son errores: `95` es comentario («95 veces», de `95.46`) y `7` es el `[7]` de una línea `#>` que no reproduce el
  corte real de R (ver P9).
- La TRM se lee de la carpeta de trabajo o, si no está, de la página del curso: en la carpeta vacía bajó por URL.
  El md5 de la copia publicada en GitHub Pages, la de `Htmls_Series/datos/` y la de `precalculo/` es el mismo
  (`735b11dd108eb259f92ed773203b3d73`, 138 meses). El Nilo sale de `datasets`; el bloque del taller (M11) carga
  `tseries` él mismo.
- statsmodels: todos los ajustes imprimen `converged`/`convergio` y dan `True`. Comprobé las dos afirmaciones
  de los comentarios con el optimizador por defecto (`vB_b01_lbfgs.py`, `vB_b13_lbfgs.py`, `vB_lbfgs.out`):
  L-BFGS no converge en el ajuste de toda la serie del M1 (con `ConvergenceWarning` visible) y deja **3 de 61**
  orígenes sin converger en el M7, como dicen.

### 2. El verificador de bloques (`precalculo/verifica_bloques_cap6.py`)

- Sobre los caps. 2 a 6 (`vB_verifica_bloques_caps2a6.out`): cap. 2 **487/487**, cap. 3 **1084/1084**,
  cap. 4 **1348/1348**, cap. 5 **2073/2073**, cap. 6 **488/488** (HTML y plantillas); las cinco sesiones con
  código 0. El verificador de `HEAD` sobre el cap. 6 contaba **455**: las 33 de diferencia son las marcas en línea.
- Casos fabricados sobre copias del HTML (`vB_fabrica.py`, `vB_fabrica.out`):

  | Caso | Alteración | Verificador nuevo | El de HEAD |
  |---|---|---|---|
  | A | marca en línea `#> maximo : 16091.6483` → `…6493` | **detecta** (487/488, rc 1) | no detecta (455/455) |
  | B | línea `#>` normal, `115.7035` → `115.7085` | **detecta** | — |
  | C | marca en línea `#> [1] 659.9` → `#> [1] 59.9` | **no detecta** (488/488, rc 0) | no detecta |
  | D | `#> origenes: 61 \| …` → `origenes: 12` | **no detecta** | — |
  | E | `#> convergio: True` → `convergio: False` | **no detecta** | — |
  | F | el bloque deja de converger de verdad (`maxiter=5`, L-BFGS) | detecta, por las cifras (483/488) | — |
  | G | `plot(Nile)` y `stop()` tras la última marca del M10 | detecta: rc 1, la sesión cae | — |

- Sigue con dispositivo gráfico nulo (`plot()` del caso G no escribió `Rplots.pdf`) y falla si una sesión
  termina con error (líneas 170–173).

### 3. Generador y ensamblador

- **Salidas, HEAD frente al árbol, campo a campo** (`vB_compara_json.py`, `vB_compara_json.out`):
  `cap6_evaluacion.json` pasa de 12 827 a 13 092 hojas: **265 nuevas, 0 retiradas, 18 cambiadas**. De las 18: 12
  son tiempos (`segundos`/`tiempos` de los cinco métodos con modelo, y en `backtest.ordenes.segundos` el naïve y el
  naïve estacional intercambian puesto: 0.03 frente a 0.02 s), 5 son `casos.nilo.orden` (entran los dos escalones
  delante) y 1 la fecha. Ninguna otra cifra cambió. `cap6_pronostico.json`, idéntico. El `DATOS_CAP6` de
  `cap6_datos.js` es el mismo objeto que `cap6_evaluacion.json`.
- **El escalón, replicado por otro camino** (`vB_escalon.R`): con un bucle propio y con `tsCV`, RMSE en los 36
  orígenes **117.1427** (escalón) y **116.6520** (escalón + AR(1)), MAE y RMSE por horizonte idénticos al JSON; en la
  partición del cap. 4, **127.9934** y **128.3144**, que son las del cap. 4 (127.99). `auto.arima` elige
  ARIMA(1,1,1) en 33 de 36 orígenes.
- **Reensamblado en una copia del árbol** (`vB_reensambla.sh`, `vB_reensambla.out`): `ensambla_cap3…6.py`
  reproducen los seis HTML con el md5 del árbol; dos pasadas dan el mismo md5 del cap. 6
  (`3fa113202017ba7722c1171a9e2a1ed4`); los caps. 1–5 del árbol son idénticos a `HEAD`; **0 marcadores
  `<!--DATO` sin rellenar**. Una clave inexistente en una plantilla aborta con «marcadores sin valor» sin escribir
  el HTML; un JSON sin `auto` aborta con `KeyError`. Un marcador puesto en `chapter.js` pasa sin aviso (P5).
- **Tiempos de cómputo:** en la prosa solo entran por `<!--DATO:…-->` (M8 dos veces, M10 una) y en la Q7 del quiz
  por una plantilla de JS sobre `BT.tabla`; ni `110.94`, ni `123.96`, ni «264 veces» están escritos a mano en
  ningún HTML del sitio, ni en `proyecto/` ni en `plantilla/`.

### 4. Lo que ve el estudiante, por HTTP (`vB_revisa_http.js`, `vB_revisa_http.out`, `…_HEAD.out`)

Chrome sin ventana, 1200 y 375 px, doce módulos, con derivaciones, pistas, soluciones y bloques de código
abiertos; el mismo recorrido sobre el HTML de `HEAD` como control.

- **0** errores ni avisos de consola, **0** `.katex-error`, **0** `$` sin renderizar, **0** KaTeX dentro de
  `<pre>`/`<code>`, `scrollWidth` del documento igual al ancho en los 24 recorridos, **0** elementos fuera del ancho.
- A 375 px, cinco fórmulas en bloque (M3 ×2, M4, M5, M9) son más anchas que su caja, todas dentro de un
  contenedor `overflow-x: auto`; las mismas cinco que en `HEAD`.
- Tablas del M6 (1), M8 (2), M9 (1) y M10 (4): completas, sin celdas vacías ni errores de KaTeX; a 375 px
  desplazables con su indicador. La única novedad es el desborde de la del Nilo a 1200 px (P3).
- La Q7 muestra «uno tarda 0.45 s y el otro 123.96»; el M8 «123.96 s frente a 0.45 s… unas 275 veces» y el M10
  «unas 275 veces más».

### 5. Verificadores del repo

- `verifica_todo.py`: **11 de 11 en verde** (`vB_verifica_todo.out`).
- `audita_posicion_correcta.py`: OK; cap. 6 con 5 ítems, orden de la correcta 3-4-2-1-3, la peor posición con
  2 de 5 (40 %).
- `compila_tailwind.py --comprobar`: rc 0.

## Problemas, de más a menos grave

**P1 · Cifras nuevas en pantalla que no salen del precálculo (norma dura 1).** El rastreo de las 188 cifras de
las líneas añadidas fuera del código (`vB_rastrea_cifras.py`) deja cinco sin procedencia en
`cap6_evaluacion.json` ni en la salida de ningún bloque. Las recalculé y los valores son correctos, pero ninguna
la escribe `genera_cap6.R`:
- `ensamblado/cap6/templates_10_12.html:145` y `ensamblado/cap6/chapter.js:1281`: «$-2.91$ por año en la recta
  de 1871 a 1950; $-3.18$ en la tendencia de 1951–1970». **Además comparan dos pendientes distintas:** $-2.91$ es la
  de la deriva (extremos, $(y_{80}-y_1)/79$) y $-3.18$ la de MCO; la de MCO de 1871–1950 es $-4.26$ y la de los
  extremos de 1951–1970, $-0.21$ (`vB_cifras_m10.R`). El «ritmo parecido» depende de mezclar las dos definiciones.
- `ensamblado/cap6/chapter.js:1145`: «MAE $2.17$ frente a $5.48$» (media frente a naïve en los retornos de la TRM).
- `ensamblado/cap6/templates_4_6.html:243`: «$Q$ vale $23.02$ con los $72$ primeros meses» (el $30.45$ de la misma
  frase sí está en los datos).

*Propuesta:* añadirlas a `genera_cap6.R` (la pendiente con **una** definición en los dos tramos, y reescribir la
frase con lo que dé) o a un bloque `#>` visible.

**P2 · El verificador de bloques deja pasar cifras falsas** (`precalculo/verifica_bloques_cap6.py`).
- Línea 145, `e in vistos or e in salida`: basta que la cifra sea subcadena de la salida o aparezca en cualquier
  línea del bloque. Casos C (`59.9` por `659.9`) y D (`12` por `61`) pasan. Las marcas en línea agravan esto: los
  números del comentario que sigue a la marca también cuentan (`#> [1] 73    <- initial = 72 empieza en 73`).
- Solo mira números: `convergio: False` en la marca pasa (caso E). Con `warnings.filterwarnings('ignore')` en la
  cabecera de Python (línea 130), un `ConvergenceWarning` tampoco se vería; hoy la no convergencia solo se detecta
  si cambia alguna cifra (caso F).
- La cabecera de R carga `tseries` y `jsonlite` para todos (línea 122): un bloque que use `adf.test` sin
  `library(tseries)` pasaría aquí y fallaría al estudiante, que es justo lo que pedía D2. Hoy no ocurre porque el
  bloque del M11 lo carga; lo comprobé corriendo cada bloque solo.
- Python corre sin `-I` y con `cwd = precalculo/` (líneas 89–90), donde está la copia de la TRM: la descarga por
  URL nunca se prueba aquí.

*Propuesta:* comparar por ficha exacta y, para las líneas `#>`, contra la línea de salida que les corresponde;
comprobar también `True`/`False`; quitar `tseries`/`jsonlite` de la cabecera; convertir `ConvergenceWarning` en
error en vez de silenciarlo; correr Python con `-I` en una carpeta vacía. Además, `TMP = /tmp/verifica_cap6`
(línea 33) es fijo: dos sesiones a la vez se pisan.

**P3 · La tabla de ranking del Nilo (M10) desborda a 1200 px.** `vB_mide_tabla.js`: marco de 730 px, tabla de
**742** (en `HEAD`, 730/730). La causa es la etiqueta «Escalón 1899 + AR(1)», que lleva la columna Método de 97 a
149 px: aparece barra horizontal y los últimos 12 px de «Winkler 95 %» quedan ocultos hasta desplazar.
*Propuesta:* una etiqueta más corta («Escalón + AR(1)») o permitir el salto de línea en esa columna
(`ensamblado/cap6/chapter.js:1049`, `TABLAS_RANKING['nilo']`, o el nombre del método en `genera_cap6.R`).

**P4 · El escalón + AR(1) no se puede reproducir desde el capítulo.** El bloque de R del M10
(`templates_10_12.html:251–259`) ajusta solo el escalón con $d = 0$; el de Python (`:290` y siguientes) no ajusta
ninguno de los dos. El mejor método de la tabla (116.65) y su fila de Diebold–Mariano (0.8575, 0.7751, 0.3970)
no tienen código. *Propuesta:* añadir el `order = c(1, 0, 0)` al bloque de R con su `#>`, y el escalón a Python o
decir que no está.

**P5 · El mecanismo `<!--DATO:…-->` cubre solo las plantillas** (`ensamblado/ensambla_cap6.py:368–379`). Un
marcador en `chapter.js` o en otra región termina en el HTML sin aviso (caso C de `vB_reensambla.out`: rc 0 y 1
marcador suelto). Además lee `cap6_evaluacion.json` mientras la tabla y la Q7 leen `cap6_datos.js`: si se
desincronizan, la prosa y la tabla dan segundos distintos (caso D: la prosa pasó a 200.00 s y el `DATOS_CAP6`
embebido siguió en 123.96). *Propuesta:* buscar marcadores sueltos en el `html` final antes de escribirlo y leer
los segundos del mismo `DATOS_CAP6`.

**P6 · `verifica_todo.py` no comprueba que el cap. 6 se reproduzca** (solo `ensambla_cap3.py`). La R1 añadió
lógica al ensamblador del 6 que ningún verificador vuelve a correr. *Propuesta:* añadir la reproducibilidad de los
caps. 4–6 (yo la comprobé en una copia: 6 de 6 idénticos).

**P7 · Una cifra impresa como literal, no calculada** (`templates_10_12.html:323`, anterior a la R1):
`print("deriva: puesto", 1, "->", 4)` imprime los números que escribe, y el verificador los da por buenos.
*Propuesta:* calcular el puesto como en el bloque de R.

**P8 · Matices menores de los tiempos.** La razón «unas 275» sale de dos segundos con dos decimales (0.45 s
admite de 272 a 279) y el M10 la da sin la salvedad «en esta medición» que sí lleva el M8. Cada vez que se
regenere el cap. 6 cambiará; es lo que se pidió, pero conviene que el M10 diga también que depende de la máquina.

**P9 · Cosmético.** `templates_1_3.html:536`: la línea `#>` corta el vector en `[7]`; R lo imprime en `[11]`
(10 por línea a 80 columnas). La cifra es correcta, el formato no es el que verá el estudiante.

## Lo que no hice

- No leí `R1_cambios.md` ni los `r1_*`, así que no sé si P1 está respaldado en `r1_comprobaciones.R`. Aun así, no
  saldría de `precalculo/genera_*.R`.
- No revisé la corrección conceptual del resto de la prosa ni las fuentes; solo las cifras nuevas del M10 que
  recalculé (`vB_cifras_m10.R`: $Q = 258.45$ y $82.97$, MASE del naïve de 0.43 a 1.60 y mayor que 1 desde $h = 5$,
  $p$ de 0.0500 y 0.0246, 37 orígenes, la celda vacía con $|d| = 0$; todo coincide con el JSON).
- No probé a 800 px.
