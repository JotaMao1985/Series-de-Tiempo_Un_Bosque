# Capítulo 5 · R5 · verificación independiente A (los «Para practicar» c5m1–c5m10)

Fecha: 2026-11-30. Verificador A, sin haber redactado nada de la ronda. Base `52581fb` + el diff sin commit de la
R5. No se editó el capítulo ni sus fuentes. `R5_cambios.md` y `comprobaciones/r5_*` se leyeron **después** de
cerrar el juicio propio (la comparación va al final).

**Veredicto: aceptable con correcciones.** Los diez bloques corren solos, sin red y en carpeta vacía, y reproducen
su `#>` línea a línea (10/10). Las cifras de enunciados, pistas y lecturas coinciden con R. Cada práctica está en
su módulo, sobre una serie que no aparece en ningún otro sitio de `Htmls_Series/`, y lo que se dice de cada serie
está en su ayuda o en los datos. Hay **tres hallazgos de gravedad media**, los tres de lectura: el M1 explica el
$\hat\rho_{12}$ del precio con «una tendencia infla todos los $\hat\rho_k$», cuando la misma tabla muestra
$\hat\rho_{24} = 0.012$ y $\hat\rho_{36} = -0.286$; el M3 deja fuera la constante que $\nabla_{12}$ crea al quitar
la tendencia, y el AR la imita con $\hat\phi = 0.993$; el M9 da por robusta la conclusión sobre $\beta$ con un
segundo modelo del error que tampoco pasa Ljung–Box, y no lo dice. El resto son diez hallazgos **bajos**.

## Cómo se comprobó

| Qué | Resultado | Salida (`diagnostico/cap5/comprobaciones/`) |
|---|---|---|
| Cada bloque c5m1–c5m10 extraído de `ensamblado/cap5/`, ejecutado en un `Rscript --vanilla` nuevo, carpeta temporal vacía, proxies a `127.0.0.1:9` (sin red), comparado con lo que hay bajo `#>`; además, que el HTML ensamblado lleva el mismo bloque | **10/10 idénticos**, código 0, ningún archivo escrito en la carpeta; el HTML final lleva el mismo texto en los diez. stderr: solo el mensaje de carga de `fpp3` (M3, M6, M8, M9, M10) | `v5A_bloques.py`, `v5A_bloques.out`, `v5A_bloques/m*.R/.out` |
| Páginas de ayuda de las nueve series y de `monthdays()`, con `tools::Rd2txt` (sin «Source» ni «References», que citan libros) | todas respaldan lo que dicen los enunciados (salvo el comentario del hallazgo A12) | `v5A_ayuda.R`, `v5A_ayuda.out` |
| Cifras de prosa, pistas y lecturas fuera de `#>` (y las de este informe que no estaban ahí, en `v5A_cifras2.R/.out`), con código propio; comprobaciones de juicio (constante en el M3, φ̂ del M2, rejilla del M6 sin redondear, LB del segundo modelo del M9, `auto.arima` con regresor, fechas y NA de cada serie) | ver hallazgos | `v5A_cifras.R`, `v5A_cifras.out` |
| Frecuencia de lo que muestra la semilla del M4 (semillas 1–200), con la definición del redactor y con los rasgos que la lectura usa además | 109 (la del redactor), 108 si además la ACF decae, 93 si además la PACF alterna | `v5A_semillas.R`, `v5A_semillas.out` |
| Por HTTP (servidor 8771, Chrome sin ventana CDP 9281), 1200 y 375 px, pulsando Pista y Solución en los diez | los diez paneles abren; 0 errores de KaTeX, 0 «$» sueltos, 0 KaTeX dentro de `<pre>`, página = ancho fijado, Prism activo, consola sin errores ni avisos. Los «se salen» del M2 (nodos `.katex-mathml`, ocultos) y del M5 (el `path` del SVG de la raíz de KaTeX) son falsos positivos de la medida; las capturas lo confirman | `v5A_revisa.js`, `v5A_revisa.out`; capturas en `diagnostico/cap5/capturas/v5A/` |
| `sin_literales_diagnostico.py` | **0 coincidencias** (una primera versión de `v5A_ayuda.out` coincidía por la referencia de un libro en la ayuda de `Seatbelts`; se regeneró sin esas secciones) | `v5A_sin_literales.out` |
| `data-afirma` y `<cite>` nuevos en las diez prácticas | ninguno; ningún autor nombrado (los cinco añadidos del diff son del M11, parte de B) | `git diff` |

Servidor y Chrome cerrados (`lsof -i :8771 -i :9281` vacío).

## Hallazgos

| id | Gravedad | Mód. | Lugar en la fuente | Qué está mal | Evidencia | Propuesta | Lo que hizo la sesión maestra |
|---|---|---|---|---|---|---|---|
| A1 | **Medio** | M1 | `templates_1_3.html` 259, lectura (b) | «Su $\hat\rho_1 = 0.962$ dice que lo que domina es una tendencia, y una tendencia infla todos los $\hat\rho_k$, también el del $12$». La tabla que el estudiante tiene encima lo contradice: el precio en niveles da $\hat\rho_{24} = 0.012$ y $\hat\rho_{36} = -0.286$ (fuera de la banda, negativo). No es una tendencia que infle todo, sino una serie que sube y baja en ondas de varios años; el patrón de «grandes que decaen despacio» del módulo (fila de la TRM: $0.636$, $0.490$, $0.225$) no aparece. La lectura concluye más de lo que la salida muestra | `#>` del bloque (fila `precio`); `v5A_cifras.out` M1: $\hat\rho_k$ en $1, 6, \dots, 48$ = $0.962, 0.718, 0.498, 0.199, 0.012, -0.203, -0.286, -0.342, -0.254$; medias anuales que bajan a $0.0849$ en 1973, suben a $0.1193$ en 1975, bajan a $0.0851$ en 1978; $R^2$ de una recta $0.261$ | «La fila que engaña es la del precio en niveles. Su $\hat\rho_1 = 0.962$ dice que la serie se mueve despacio, en ondas de varios años, y esa persistencia empuja también al $\hat\rho_{12}$; pero no es una serie de picos que decae, como la de `kms`: en $24$ vale $0.012$ y en $36$, $-0.286$. Quitada con $\nabla$, en los múltiplos de $12$ no queda nada.» (todas las cifras ya están bajo `#>`) | corregido por el redactor a petición de la maestra: lectura (b) del M1 reescrita con $\hat\rho_{24} = 0.012$ y $\hat\rho_{36} = -0.286$ (ondas de varios años), sin «tendencia». |
| A2 | **Medio** | M3 | `templates_1_3.html` 1420 (lectura (b)) y 1410–1414 (bloque (c)) | (b) dice «La diferencia estacional ya se llevó la tendencia». No se la llevó: la convirtió en una constante —es lo que el propio módulo enseña con la tienda (l. 1004–1006: «La tendencia lineal se volvió una constante»)—, y el SARIMA($1,0,1$)($0,1,1$)$_{12}$ del bloque no la lleva (con $D = 1$, `Arima()` no pone media). El AR la imita con $\hat\phi = 0.9934$ (ee $0.0067$), una raíz casi unitaria escondida en un modelo con $d = 0$. Con la constante (`include.drift = TRUE`, que con $d + D = 1$ es la media de $\nabla_{12}y$), el AICc mejora $5.74$ (mismos $d$ y $D$: comparable) y es lo que elige `auto.arima()`. La conclusión del ejercicio sobre $\hat\Theta$ no cambia ($-0.8397$, a $6.01$ ee de $-1$) | `v5A_cifras.out` M3: media de $\nabla_{12}y$ = $0.8283$ (sd $2.1068$, $n = 400$); sin deriva $\hat\phi = 0.9934$, AICc $788.51$; con deriva $\hat\phi = 0.9504$, deriva $0.0662$ (ee $0.0106$), AICc $782.76$, $\hat\Theta = -0.8397$, distancia $6.008$; `auto.arima`: ($1,0,1$)($0,1,2$)$_{12}$ with drift; `v5A_cifras2.out`: mejora de AICc $5.74$ | En el bloque, tras `ndiffs(...)`, añadir `round(mean(diff(y, lag = 12)), 2)` (→ $0.83$) y en el bucle de (c) `include.drift = (D == 1)`; regenerar el `#>` con `r5_reprex.R`. Lectura (b): «Sobre $\nabla_{12}y$, `ndiffs()` devuelve $0$: $d = 0$. La diferencia estacional convirtió la tendencia en una constante —la media de $\nabla_{12}y$, unos $0.83$ miles de empleados por año, como las $12$ unidades de la tienda—, y el modelo la tiene que llevar: con $d = 0$ y $D = 1$, `include.drift = TRUE`.» La lectura (c) toma las cifras nuevas del `#>` | corregido por el redactor a petición de la maestra: el bloque del M3 imprime la media de $\nabla_{12}y$ (0.83) y ajusta con deriva cuando $D = 1$ ($\hat\Theta = -0.8397$, 6.01 e.e.); imprime también $\hat\phi$ con y sin deriva (0.9504 y 0.9934) y la mejora de AICc (5.74); el entregable (c) y las lecturas (b) y (c) dicen la deriva. |
| A3 | **Medio** | M9 | `templates_7_9.html` 958, lectura (c); pista 928 | «Con otro error, un SARIMA($2,1,1$)($2,1,1$)$_{12}$, $\hat\beta = 0.7967$ con error estándar $0.2019$: la conclusión no cambia.» Ese modelo **también** rechaza Ljung–Box($24$), con $p$ del orden de $10^{-9}$, y el texto no lo dice: la frase sugiere que el segundo modelo resuelve el problema que la anterior acaba de señalar («los errores estándar dependen de ese modelo»). Tampoco dice de dónde sale ese modelo (es el que elige `auto.arima()` con el regresor), y la pista solo dice «otro modelo para el error», así que el estudiante no puede reproducir la comparación. El redactor lo sabía (duda 5: «también rechazaría») | `v5A_cifras.out` M9: LB($24$) del ($2,1,1$)($2,1,1$)$_{12}$, `fitdf = 6`: $1.09 \times 10^{-9}$; `auto.arima(log(y), xreg = x)` → «Regression with ARIMA(2,1,1)(2,1,1)[12] errors», $\hat\beta = 0.7967$, ee $0.2019$ | Añadir al bloque `as.character(auto.arima(log(y), xreg = x))` y `signif(Box.test(residuals(g), lag = 24, type = "Ljung-Box", fitdf = 6)$p.value, 3)`. Lectura (c): «… Con el error que elige `auto.arima()` con el regresor, un SARIMA($2,1,1$)($2,1,1$)$_{12}$, $\hat\beta = 0.7967$ con error estándar $0.2019$: $\hat\beta$ apenas se mueve. Pero ese modelo tampoco pasa Ljung–Box ($p$ del orden de $10^{-9}$), así que los errores estándar de los dos son aproximados. Lo que se sostiene es que $\hat\beta$ ronda $0.8$ y que los datos no separan $0.8$ de $1$.» Pista: «… vuelve a estimar $\beta$ con el error que elija `auto.arima()`.» | corregido por el redactor a petición de la maestra: el bloque del M9 imprime el modelo de `auto.arima()` con el regresor y su Ljung–Box ($1.09\times10^{-9}$); lectura (c) y pista como la propuesta. |
| A4 | Bajo | M4 | `templates_4_6.html` 238, final de (c) | «con las semillas $1$ a $200$, todos los rasgos que usa (a) aparecen a la vez en $109$». El $109$ cuenta seis condiciones (r₁ fuera; r₂ y r₃ dentro; r₁₂ y r₂₄ fuera; PACF₁₂ fuera y PACF₂₄ dentro), no todos los rasgos que usa la lectura: esta usa además que la ACF decae en $12 > 24 > 36$ y que la PACF alterna de signo en $1, 2, 3$. Con esos dos, $93$ de $200$ | `v5A_semillas.out`: $109$ / $108$ / $93$; la semilla 2026 cumple todo | «… con las semillas $1$ a $200$, la ACF y la PACF salen como aquí en los rezagos $1$ a $3$, $12$ y $24$ en $109$, y con la alternancia de la PACF, en $93$.» (cifras a `r5_cifras.R` con etiqueta) | corregido por el redactor a petición de la maestra: «109» y «93» con sus rasgos ([M4-03] y [M4-04], nuevo, en `r5_cifras.out`). |
| A5 | Bajo | M4 | `templates_4_6.html` 237, lectura (a)–(b) | «Quedan el $11$ y el $13$: en la ACF, $0.129$ y $0.108$ […] y en la PACF el $-0.198$ del $13$.» Omite la PACF en $11$, $0.218$, que está fuera de la banda y es la mayor de las cuatro barras satélite; la PACF teórica también la tiene ($0.30$). Un estudiante que mire la tabla verá una barra fuera sin explicar | `#>` del bloque (PACF en 11 = $0.218$, banda $0.127$); `v5A_semillas.out`: PACF teórica en 11 y 13 = $0.30$ y $-0.23$ | «… y en la PACF el $0.218$ del $11$ y el $-0.198$ del $13$.» | corregido por el redactor a petición de la maestra: añadidas la PACF en 11 (0.218) y la PACF teórica 0.30 y −0.23 ([M4-02] ampliado). |
| A6 | Bajo | M2 | `templates_1_3.html` 870, lectura (a) | «No hay $(1 - B)$: el modelo tiene $d = 0$.» Con $\hat\phi = 0.9697$ (ee $0.0282$: a $1.07$ ee de $1$), el factor $(1 - 0.9697B)$ es casi un $(1 - B)$, y el *airline* sobre la misma serie pasa Ljung–Box ($p = 0.62$). No es una cancelación con $\hat\theta$ (raíces $1/0.9697$ y $1/0.8139$, lejos), sino una raíz casi unitaria, que es justo el asunto del Módulo 3. El ejercicio es de notación y no está mal, pero lo deja sin comentar | `v5A_cifras.out` M2: ee de ar1 $0.0282$, $(1-\hat\phi)/\text{ee} = 1.073$; `v5A_cifras2.out`: raíces $1.031$ y $1.229$; airline: LB($24$) $0.6184$; `auto.arima`: el mismo modelo con deriva (no significativa) | Al final de (a): «$\hat\phi = 0.9697$ está cerca de $1$: si eso pide una diferencia regular es la pregunta del Módulo 3.» | corregido por el redactor a petición de la maestra: el bloque imprime el e.e. de $\hat\phi$ (0.0282) y su distancia a 1 (1.07); frase al final de (a) que remite al Módulo 3. |
| A7 | Bajo | M2 | `templates_1_3.html` 872, lectura (c) | «Tres parámetros gobiernan seis coeficientes». De los seis coeficientes no nulos fuera del rezago 0, el $-1$ del rezago $12$ de la izquierda no lo gobierna ningún parámetro: lo fija la diferencia, como dice la propia lectura (b) | tabla del bloque; lectura (b) | «Tres parámetros gobiernan cinco coeficientes —el sexto, el $-1$ del rezago $12$, lo fija la diferencia—, y la ecuación llega al rezago $13$.» | corregido por el redactor a petición de la maestra: «cinco coeficientes —el sexto, el −1 del rezago 12, lo fija la diferencia—». |
| A8 | Bajo | M5 | `templates_4_6.html` 506, lectura (a) | El enunciado pide «dónde están los escalones y cuánto sube cada uno». La lectura responde con el pico ($\psi_4$ y $\psi_8$ sobresalen $1 + \hat\Theta = 0.2823$ sobre el peso anterior), pero no da cuánto sube la meseta de un año al siguiente ($0.8495 \to 1.0893$), que es lo que el módulo llama escalón (l. 323–326: «se instala en un nivel más alto») | `#>` del bloque (psi); `v5A_cifras.out` M5 | Añadir: «La meseta sube de $0.8495$ a $1.0893$: es el escalón del módulo; el pico de cada $\psi_{4k}$ va encima.» (cifras bajo `#>`) | corregido por el redactor a petición de la maestra: añadida la meseta 0.8495 → 1.0893. |
| A9 | Bajo | M6 | `templates_4_6.html` 749 (Respuesta) y 786 (lectura (a)) | «siete modelos quedan a menos de dos puntos». La cuenta del bloque (`sum(rej$AICc < min(rej$AICc) + 2)`) incluye al primero; la pregunta es cuántos quedan «a menos de dos puntos del primero»: son seis. Además, el octavo queda a $2.0002$: la cuenta depende de un redondeo | `v5A_cifras.out` M6: deltas $0, 0.444, 1.149, 1.166, 1.748, 1.801, 1.931, 2.0002$; «a menos de 2 sin contar el primero: 6» | «… pero otros seis quedan a menos de dos puntos» y, en la lectura, «hay otros seis modelos, entre ellos el *airline*»; o cambiar el comentario del bloque a «# modelos a menos de 2 puntos del mejor, contándolo a él» | corregido por el redactor a petición de la maestra: «otros seis» en la respuesta y en la lectura (a), con la aclaración de que el bloque cuenta al primero. |
| A10 | Bajo | M6, M10 | `templates_4_6.html` 746; `templates_10_11.html` 248 | Las pistas de los dos (c) dan el criterio: «vuelve al Hábito 1 y mira qué cambia entre los dos modelos además de los órdenes» (el título del Hábito 1 es la respuesta) y «vuelve a la tabla de armónicos del módulo y a lo que se dice debajo de ella» (lo de debajo es la respuesta). Además, los dos (c) son la misma trampa del compañero (AICc entre distintas diferencias) | lectura de las pistas y de l. 546 y 226–229 | M6: «Para (c), antes de comparar dos AICc, mira el `nobs` de cada uno.» M10: «Para (c), compara el `nobs` de los dos ajustes.» | corregido por el redactor a petición de la maestra: pistas de M6 (c) y M10 (c) como la propuesta (mirar el `nobs`). |
| A11 | Bajo | M9 | `templates_7_9.html` 957, lectura (b) | «El AICc pasa de $-2080.12$ a $-2093.89$: mejora $13.76$ puntos.» La resta de las dos cifras impresas da $13.77$; el $13.76$ sale de los valores sin redondear. Un estudiante que lo compruebe verá una discrepancia | `v5A_cifras.out` M9: $13.764$ sin redondear; $13.77$ con las cifras del `#>` | Imprimir la diferencia en el bloque (`round(f0$aicc - f1$aicc, 2)`) o escribir «mejora casi $14$ puntos» | corregido por el redactor a petición de la maestra: el bloque del M9 imprime la mejora (13.76) desde los valores sin redondear. |
| A12 | Bajo | M7 | `templates_7_9.html` 344, comentario del bloque | `# botellas de hasta un litro vendidas por mes` da a entender que la serie cuenta botellas. La ayuda dice solo «wine sales by wine makers in bottles <= 1 litre», sin unidad; el enunciado lo dice bien | `v5A_ayuda.out` (wineind) | `# ventas de vino en botellas de hasta un litro (la ayuda no da la unidad)` | corregido por el redactor a petición de la maestra: comentario del bloque del M7: «ventas de vino en botellas de hasta un litro (la ayuda no da la unidad)». |
| A13 | Bajo | M1–M2 | `templates_1_3.html` 213 y 824 | `Seatbelts` en dos módulos (M1: `kms` y `PetrolPrice`; M2: `rear`) y su columna `drivers` es `UKDriverDeaths`, de la práctica del cap. 2. Son series distintas y el M2 lo deja claro («La columna `rear` de `Seatbelts`»): **aceptable**. Se anota solo para que no se use una cuarta columna en otro módulo | `v5A_ayuda.out` (Seatbelts: «'drivers' same as 'UKDriverDeaths'») | Ninguna | corregido por el redactor a petición de la maestra: sin cambio (aceptable, como dice el hallazgo). |

Comprobado y **sin problema** (para no repetir el trabajo): M1 periodo (`tsp` 1969–1984.917), $192$ datos, bandas
$0.141$/$0.142$, rezagos por defecto ($\lfloor 10\log_{10}192 \rfloor = 22$ y $\max(24, 22.8) = 24$), «dos picos no
bastan» coherente con el $3m$ del módulo; M2 el producto, la ecuación despejada (signos), $\hat\theta\hat\Theta =
0.6900$, $180 = 192 - 12$; M3 412 meses (enero de 1990 a abril de 2024, en miles: ayuda), las dos pruebas, la ACF
sin decaer, $\hat\Theta = -0.99999944$ con $D = 2$ sin aviso de `Arima()`, la lectura de (c) como señal y no como
veredicto; M4 la escritura multiplicada del SARIMA, $\rho_{11} = \rho_{13} = 0.24$ teóricos, «a menos de un error
estándar» en los dos coeficientes, LB($24$) con tope $T/5 = 48$; M5 ayuda (toneladas, marzo 1965 – septiembre 1994),
$n = 119$ y $T/5 = 23.8$, $\psi_4 - \psi_3 = \psi_8 - \psi_7 = 1 + \hat\Theta$ exacto, el salto de $\sigma_5/\sigma_4$
frente a la caída de los cocientes anteriores ($1.312, 1.191, 1.138, 1.185$); M6 84 meses desde enero de 1987, tope
$T/5 = 16$, 32 de 36 pasan, «unos 4 puntos» ($4.145$), el compañero da el mismo AICc con `method = "ML"`, la regla
de 2 puntos dicha como convención, la trampa con $d$ coherente con el Hábito 1 (que remite al cap. 4 para $d$); M7
fechas, LB $0.068$, el $21\,\%$ ($1.2111$ sin redondear), la media exacta y `biasadj` iguales a la unidad
($26\,207.00$ frente a $26\,206.70$; $26\,266.31$ frente a $26\,265.74$), y la remisión al cap. 6, que sí trata
media frente a mediana según la métrica; M8 552 NA todos antes de 1985 (los datos no NA son contiguos, así que el
`ts(start = c(1985, 1))` está bien alineado), $416$ observaciones en los dos ajustes, «no son independientes»;
M9 fechas y unidades (ayuda), $529$ observaciones en los dos ajustes, intervalo $0.413$–$1.2016$, mismos $d$ y $D$;
M10 ayuda (semana 6 de 1991 a semana 3 de 2017, millones de barriles por día), $1355$, $53$ y $1$ observaciones
perdidas, $2K$ términos, «unos 219» ($218.89$). Voz: enunciados y pistas en segunda persona, lecturas impersonales.
Ninguna serie aparece en otro módulo ni en otra página de `Htmls_Series/` (salvo A13); ninguna está en la lista del
§2 del plan.

## Respuestas a las dudas del redactor que caen en esta parte

- **2 (M3 con $d = 0$ tras $D = 1$; ¿lo enseñó la exposición?).** Sí lo enseñó: el desarrollo del M3 dice que a
  veces basta $D = 1$ con $d = 0$ y la tienda muestra que la tendencia queda como constante. El problema no es
  $d = 0$, sino que la práctica olvida la constante que esa misma tienda enseña (A2). La deriva con $d = 0$ y
  $D = 1$ no la presenta la exposición del cap. 5, pero el cap. 4 enseñó la deriva y la propuesta la nombra en una
  frase.
- **3 (M2, φ̂ = 0.97 «cerca de cancelarse» con θ̂).** No hay cancelación: las raíces AR y MA están en $1.031$ y
  $1.229$, y la diferencia entre $\hat\phi$ y $-\hat\theta$ ($0.156$) es más del doble de cualquiera de sus
  errores estándar. Lo que hay es un $\hat\phi$ a un error estándar de $1$ (A6). Para un ejercicio de notación
  basta una frase que lo deje para el M3.
- **5 (M9, Ljung–Box rechaza).** Que el *airline* no pase está dicho y está bien dicho. Lo que falta es decir que
  el segundo modelo tampoco pasa (A3): con eso, «la conclusión no cambia» sobre-afirma.
- **6 (Seatbelts en dos módulos).** Aceptable (A13).
- **9 (pistas que remiten a un módulo).** Las del M6 (c) y el M10 (c) sí dan el criterio (A10); las demás de esta
  parte (M1, M3, M4, M7, M8) dicen por dónde entrar sin dar el resultado.

## Comparación con `R5_cambios.md` (leído después)

- **Coincide** con lo medido: 10/10 bloques en su sitio (el informe dice 13/13 contando los tres ejercicios, que son
  de B); ninguna serie repetida fuera de su módulo ni en la lista del plan; ninguna atribución ni marca nueva en
  las prácticas; 0 literales; las cifras etiquetadas [M4-01] a [M10-02] y [FECHAS] reproducen con código propio
  (incluido el $109$ de [M4-03] con la definición del guion).
- **El informe sabe y el capítulo no dice**: duda 5, «también rechazaría» el segundo modelo del M9 → A3. Duda 2,
  la deriva con $d = 0$ → A2, que además no es solo pedagógico: sin la constante el AR la absorbe.
- **El informe dice algo que no es exacto**: la tabla del §1 llama al modelo del M2 «lo que elige `auto.arima`»;
  `auto.arima()` elige ese modelo **con deriva** (no significativa: $-0.0335$, ee $0.3523$). Y la duda 3 habla de
  cancelación AR–MA donde no la hay (ver arriba). Ninguna de las dos está en el capítulo.
- **No lo vio el informe**: A1 (la lectura del precio contradice su tabla), A4 (el $109$ no cuenta «todos los
  rasgos»), A5 (PACF en 11), A7, A8, A9 («siete» cuenta al primero; el informe repite «siete modelos a menos de
  2»), A11 (la resta), A12.
- **Fuera de mi parte, visto de paso** (para B): el enunciado del E1 (`templates_10_11.html` 682) dice «Recorre el
  ciclo completo del Módulo 4»; el ciclo completo es el del Módulo 7.

## Reverificación (2026-11-30, tras la §11 de `R5_cambios.md`)

Método igual al de arriba. Los diez bloques corrieron otra vez en un proceso nuevo, en una carpeta vacía y sin red:
**10/10 idénticos** a su `#>`, y el HTML ensamblado lleva el mismo texto (`v5A_r_bloques.py`, `v5A_r_bloques.out`,
`v5A_r_bloques/`). Por HTTP (8771, CDP 9281), a 1200 y 375 px, los diez paneles abren, sin errores de KaTeX, sin «$»
sueltos y con la consola limpia; solo aparecen los mismos falsos positivos del M2 y del M5 (`v5A_r_revisa.out`).
`sin_literales_diagnostico.py`: **0** (`v5A_r_sin_literales.out`). Las cifras nuevas que no están bajo `#>` coinciden
con mis salidas: 109 y 93 (`v5A_semillas.out`), PACF teórica 0.30 y −0.23 (`v5A_semillas.out`), 0.413–1.202
(`v5A_cifras.out`). Todas las demás ya salen en un `#>`.

| id | Veredicto | Qué se comprobó |
|---|---|---|
| A1 | **cerrado** | La lectura (b) usa $\hat\rho_{24} = 0.012$ y $\hat\rho_{36} = -0.286$ y ya no habla de tendencia: «persistencia… en ondas de varios años». Concluye lo que muestra la tabla |
| A2 | **cerrado** | El bloque imprime la media de $\nabla_{12}y$ (0.83) y ajusta con `include.drift = (D == 1)`. Da $\hat\Theta = -0.8397$ a 6.0075 errores estándar; $\hat\phi$ es 0.9504 con deriva y 0.9934 sin ella; el AICc mejora 5.7420. Las cuatro coinciden con `v5A_cifras.out` y `v5A_cifras2.out`. El enunciado (c) da la deriva, porque la exposición del cap. 5 no la enseña con $d = 0$ |
| A3 | **cerrado** | El bloque imprime el modelo que elige `auto.arima()` y su LB, $1.09\times10^{-9}$. La lectura dice que tampoco pasa y concluye solo que $\hat\beta$ ronda 0.8 sin que los datos lo separen de 1. La pista nombra `auto.arima()` |
| A4 | **cerrado** | Dice qué rasgos cuenta: 109 de 200, y 93 si además la ACF decae y la PACF alterna. Reproducido |
| A5 | **cerrado** | La PACF en 11 (0.218) y sus valores teóricos están en la lectura |
| A6 | **cerrado** | El bloque imprime el error estándar de $\hat\phi$ y su distancia a 1 (1.07); una frase remite al M3 |
| A7 | **cerrado** | «Tres parámetros gobiernan cinco coeficientes —el sexto… lo fija la diferencia—» |
| A8 | **cerrado** | La meseta sube «de 0.8495 a 1.0893», cifras bajo `#>` |
| A9 | **cerrado** | «otros seis», y la lectura aclara que el bloque cuenta siete porque incluye al primero |
| A10 | **cerrado** | Las dos pistas dicen ahora «mira / compara el `$nobs`»: indican por dónde entrar sin nombrar la regla |
| A11 | **cerrado** | El bloque imprime la mejora (13.76) y la lectura dice que la resta usa los valores sin redondear |
| A12 | **cerrado** | Comentario nuevo: «ventas de vino en botellas de hasta un litro (la ayuda no da la unidad)» |
| A13 | sin cambio, como se propuso | — |

**Lo nuevo:** ningún hallazgo nuevo en los diez «Para practicar». El E1 ya dice «como el Módulo 7» (se anotó de paso
para B).
