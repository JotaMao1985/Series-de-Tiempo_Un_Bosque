---
tipo: plan
curso: "[[20948 Series de Tiempo]]"
capitulo: "[[20948-06 Pronóstico y evaluación]]"
fecha: 2026-12-01
estado: CERRADO (2026-12-03) — R1–R5 publicadas · main 1f1f014 · gh-pages 275d5c2
---

# Plan — Mejora del capítulo 6 · Pronóstico y evaluación (Fase 6)

**Objetivo:** dejar el capítulo 6 correcto y coherente con el 4 y el 5 recién revisados, con lo que usa
presentado antes de usarlo, con simuladores que digan lo que dice la prosa, con sus fuentes contrastadas, con
práctica en cada módulo y con un taller que enseñe lo que su propio capítulo enseña. Es la sexta aplicación del
molde de [[PLAN_Mejora_Cap1]] a [[PLAN_Mejora_Cap5]]: cinco rondas, un redactor por ronda, verificadores
independientes sobre el diff y la sesión maestra volviendo a medir en R.

**Estado: CERRADO por Javier el 2026-12-03**, con las cinco rondas publicadas (§9). Lo aprobó el 2026-12-01, con
D1–D12 y las recomendaciones de las preguntas 1, 2, 3, 4 y 6 de §7.
El diagnóstico es del mismo día; las rondas se registrarán en §4.

## 1. El hueco — diagnóstico del 2026-12-01

Cinco lecturas independientes sobre `c537b0a`, cada una con su lente y sin conocer las conclusiones de las
otras. El detalle, con línea y evidencia, está en `diagnostico/cap6/`; mis comprobaciones, en
`diagnostico/cap6/comprobaciones/maestra_diagnostico.R` (`.out`) y `maestra_datos.py` (`.out`).

| # | Lente | Qué se encontró | Detalle |
|---|---|---|---|
| C1 | Corrección | **7 errores, 4 cifras incorrectas, 13 imprecisiones, 13 menores.** Los 25 bloques (14 de R, 11 de Python) corren en este equipo; las 19 cifras que el verificador no halla (415/434) son de dos bloques de Python y vienen de la versión de statsmodels, no de un error de la prosa; pero uno de esos bloques **no converge** y el texto no lo dice (el cap. 5 ya lo corrigió en los suyos), y **seis bloques no corren a un estudiante**: cinco leen `salidas/datos_series.json`, que solo existe en el precálculo, y el del taller llama a `adf.test` sin `library(tseries)`. El verificador tampoco lee las marcas `#>` en línea, por donde se coló el sMAPE mal. Errores: el sMAPE «no es asimétrico en una sola observación» (M4); el optimismo atribuido al *k*-fold aleatorio cuando el origen móvil es igual de optimista (M6 y quiz); «`auto.arima` es el mismo modelo» que el *airline* (M8); el ejemplo de Diebold–Mariano en Python, donde el término común no se cancela y con el $h$ que corresponde no detecta nada (M8); la escala del MASE de la TRM (M10); la celda vacía de Diebold–Mariano atribuida a los pocos orígenes (M10); la prueba del Nilo «justo después del escalón» de 1899 (M10 y clave del quiz). Además, `biasadj` **multiplica** por $(1+\sigma_h^2/2)$, no suma $\sigma_h^2/2$, y la conclusión que se saca (con MAE, activarlo empeora) no se cumple ni en la partición ni en los 61 orígenes | `par_academico.md` |
| C2 | Fuentes | **273 afirmaciones exigen fuente**: 121 de prioridad alta, 104 media, 48 baja; 37 atribuciones. **Ninguna cita marcada** (la sección 0 de `ensambla_cap6.py` lo impide). En la búsqueda, 70 respaldadas en lo leído, 27 parciales, 56 con matiz o tensión, 8 que discrepan o son error (5 hallazgos), 44 no halladas, 19 no comprobables (obra sin texto), 4 cifras sin generador y 45 propias. **El núcleo teórico no tiene texto en disco:** Diebold y Mariano (1995), Harvey et al. (1997) y Hyndman y Koehler (2006) tienen alta pero no texto; se respaldan de segunda mano (la ayuda y el código de `dm.test`, FPP3 §5.8). Lo que más pesa: la regla para elegir la métrica «por el costo del error» (MAE si el daño es lineal, RMSE si es más que lineal), que el estudiante aplica en el proyecto, no está en ninguna fuente leída; la tesis del M6 («la validación aleatoria miente solo si el modelo interpola») sale de cinco montajes en R y, según la lectura, contradice al sílabo del curso; `TimeSeriesSplit` descrito al revés en el código y en un distractor del quiz; las Lecturas dan FPP3 §5.8 por los métodos de referencia (son §5.2) y Shumway §3.5 por el pronóstico ARIMA (es §3.7 en la 3.ª); una frase entrecomillada del sílabo que solo está en un borrador; todo lo que el taller afirma de los asistentes de IA, sin obra; el Nilo atribuido a Cobb (1978), cuando `?Nile` da Durbin y Koopman | `fuentes.md`, `bibliografia/contraste/cap6_inventario.tsv` | `fuentes.md`, `bibliografia/contraste/cap6_inventario.tsv` |
| C3 | Hilo | **Los términos llegan antes que su definición:** RMSE, MAE, MAPE y MASE se usan en el M1 y el M2; «origen» desde el M3; cobertura, Winkler y `dm.test` en el ciclo del M7 y la tabla del M8. **El resumen está a la mitad** (el ciclo del M7) y no hay uno al final. **El MASE se enseña con una regla que su primer ejemplo contradice** (MASE $< 1$ es mejor, y el naïve estacional sale con $2.49$; la aclaración llega cinco módulos después) y con una escala que cambia sin decirlo ($Q = 28.57$ en el M5, $23.02$ en M7–M10). **Lo que el M10 atribuye al cap. 4 sobre el Nilo no está en el 4** (la deriva «coronada» por su partición), y la duda que el 4 dejó al 6 —diferenciar o modelar el escalón— no se contesta. 24 de 67 grupos de cifras de la prosa no salen de ningún bloque (el caso de la TRM entero). **Tiempo verbal:** la semana 15, el proyecto y la guía, en presente de algo ya pasado; «260 cifras contrastadas» frente a las 434 de hoy. **Minutos sin calibrar:** M1–M12 declaran 192 y miden 127.6 de lectura (+22.1 de los dos quiz); el cap. 5 declara lo medido | `lector_estudiante.md` |
| C4 | Gráficas | **37 problemas: 4 Altas**, 17 Medias, 16 Bajas, en 14 simuladores, 2 tablas ordenables y el gráfico del quiz, a 1200, 800 y 375 px (345 estados). Ninguna excepción, NaN ni guion; nada depende de la red. Altas: M4 `mape-cero`, el deslizador del tope no cambia la escala y la lectura dice que «16 barras se salen» cuando no se sale ninguna; M6 `fuga-cv`, la escala logarítmica viene activada y la barra más larga es el RMSE menor (el dibujo se lee al revés); M7 `origen-movil`, la intro manda mirar una «zona sombreada» que no existe; M8, la prosa dice $118.61$ s frente a $0.44$ s («270 veces») y la tabla, $110.94$ y $0.42$. **Causas comunes:** siete gráficos pasan `scales` propios y pierden los ejes legibles del armazón; ningún `aria-label` cambia con el estado; áreas de dibujo de 53–142 px; `crearGraficoBarras` (armazón, cadena 2 → 6) trata `min`/`max` como sugeridos; dos iconos que Font Awesome 6.0.0 no tiene; el color de un método cambia de un simulador a otro; seis intros describen elementos que no se dibujan | `graficas.md`, `capturas/` (fuera de git) |
| C5 | Práctica | **Ninguna clave al revés, pero el quiz enseña cosas falsas en sus retros**: la Q3 da «sMAPE 121.80 %» (es el error porcentual de un mes; el sMAPE es 168.30) y marca correcta una opción («MASE $< 1$ → vence a la referencia») que el M10 desmiente; la Q4 dice «tres de los cinco montajes» y son cuatro; la clave de la Q8, «justo después del escalón de 1899». **0 «Para practicar»** (el cap. 5 tiene 10): la primera tarea llega en la l. 4926, tras 8 201 palabras. Quiz: la opción más larga acierta 4 de 5; las 8 pistas dan el criterio; 7 de 8 ítems repiten un caso con sus cifras en pantalla; M2 y M3 sin ítem. **El taller del M11 hay que rehacerlo:** marca como fallo un paso (6) que el M6 y la Q4 dicen que no lo es; marca como correcto el que la guía del proyecto pone como el fallo principal (una sola partición, paso 7); falta el de los grados de libertad de Ljung–Box que la guía también nombra; anuncia cuatro veces que son seis y las seis están impresas debajo; puntúa todo o nada. E1 (USAccDeaths), E2 (`co2`) y E3 (Nilo) **se pueden mejorar**: repiten series de la práctica anterior, E1 tiene 25 orígenes cuando el proyecto pide al menos $3h = 36$, y sus pistas dan la conclusión | `ejercicios.md` |

### Lo que una lente vio y otra no, o vieron dos por su lado

| Línea | Módulo | Qué dice | Qué es | Lo vio |
|---|---|---|---|---|
| 4741–4742; quiz 8920 | M10, Q8 | La partición de veinte años del Nilo «empezaba justo después del escalón» | La prueba es 1951–1970; el escalón es de 1899, 52 años antes (medias 1097.8 / 839.6 / 877.0) ✔ | par, práctica |
| 4215–4216, 4280; quiz 8882 | M8, Q7 | $118.61$ s frente a $0.44$ s, «270 veces» | Los datos y la tabla dan $110.94$ y $0.42$ (264). Los tiempos dependen de la máquina: cada vez que corre `genera_cap6.R` cambian ✔ | par, gráficas, lector |
| 3468; quiz 8782 | M4, Q3 | sMAPE $121.80$ % | $121.80$ es el error porcentual de un mes; el sMAPE de esos datos es $168.30$ ✔ | par, práctica |
| 8800 | Q4 | «tres de los cinco montajes» son optimistas | Cuatro ✔ | par, práctica |
| 3715–3719, 3688–3692; quiz 8815 | M6, Q4 | El *k*-fold aleatorio «miente» cuando el modelo interpola | El origen móvil es igual de optimista o más en tres de los cinco montajes (13.6 frente a −21.8; 42.9 frente a 40.0; 38.2 frente a 37.0): la causa es que el bloque final cae en niveles que nadie vio. El generador calcula la columna del origen móvil y el capítulo no la muestra; su propia nota dice que el optimismo del *k*-fold «no es automático» ✔ | par |
| 4243, 4278–4280 | M8 | `auto.arima` «es el mismo modelo con otro nombre» | En los 61 orígenes elige el *airline* 17 veces y un $(2,0,0)(0,1,1)_{12}$ las otras 44 ✔ | par |
| 4716–4721 | M10 | Los MASE de la TRM pasan de 1 porque se comparan contra el naïve **a un paso** | La escala es la del naïve **estacional**: $Q = 258.45$ (a un paso sería $82.97$) ✔ | par (el lector vio el $Q$ distinto entre módulos) |
| 4697–4702 | M10 | La celda vacía de Diebold–Mariano es por «pocos orígenes y horizontes largos» | Con $h = m = 12$ el naïve estacional pronostica $y_T$, **lo mismo que el naïve**: $d_i \equiv 0$ ✔ | par |
| 3170–3175 | M3 | `biasadj = TRUE` «le suma $\sigma_h^2/2$» | Multiplica por $(1 + \sigma_h^2/2)$ (con $\lambda = 0$; la fórmula general lleva $(1-\lambda)$) ✔ | par |
| 4726–4742, 4776–4779; 8535, 8906 | M10 | «El Capítulo 4 comparó modelos sobre el Nilo»: naïve 123.06, ARIMA 125.05 «y la deriva le gana a los dos» | La tabla del 4 (l. 5186–5199) no tiene deriva, y sí los dos modelos del escalón, que el 6 no evalúa; el 4 (l. 5880) dejó al 6 la duda de diferenciar o modelar el escalón ✔ | lector |
| 4943–5050; 8591 | M11 | Taller: paso 6 marcado como fallo; paso 7 como correcto | El paso 6 (validación aleatoria sobre la matriz de rezagos) no es fallo según el M6 y la Q4; el 7 (una partición) es el fallo que la guía del proyecto dice que el taller recorre | práctica |
| 3907, 3910 | M7 | «zona sombreada» | No se dibuja ✔ (captura) | gráficas |
| 3804; quiz 8808 | M6, Q4 | `TimeSeriesSplit` «hace crecer la ventana de prueba» | Crece el entrenamiento; la prueba tiene tamaño fijo y `test_size` la fija (scikit-learn 1.7.2) ✔ | fuentes |
| 5411 | M12 | Lecturas: FPP3 «5.8 (métodos de referencia…)» | Los métodos de referencia son §5.2; §5.8 es la exactitud del pronóstico puntual ✔ | fuentes |
| 2939 | M1 | Con $k = 20$ y $n = 60$, $(1+k/n)/(1-k/n)$ «vale 1.5» | Vale 2.0 ✔ | par, fuentes |

✔ = comprobado por mí (`maestra_diagnostico.out`, `maestra_datos.out`, `maestra_tsplit.out`, o por lectura del HTML del 4 y del 6 y de la caché de FPP3).

Lo del sílabo (la frase que solo está en el borrador, y que el M6 contradiga lo que el sílabo dice de la validación
aleatoria) lo leyó la lectura de fuentes en documentos fuera del repo; no lo he comprobado.

## 2. Restricciones verificadas antes de planear

- **El capítulo 6 se ensambla** desde `ensamblado/cap6/` (`templates_1_3.html`, `templates_4_6.html`,
  `templates_7_9.html`, `templates_10_12.html`, `chapter.js`) con `ensambla_cap6.py`, **a partir del HTML del 5**.
  Es el último de la cadena. **Se edita la fuente, nunca el HTML final.**
- **La sección 0 de `ensambla_cap6.py`** retira el CSS de las citas, el pie generado y los `data-afirma` que hereda
  del 5 (la puso la R4 del cap. 5); la R4 de este capítulo tiene que adaptarla para dejar pasar los suyos.
- **El armazón de gráficos y el motor del quiz vienen del cap. 2** por la cadena 2 → 6. Lo que se arregle allí
  (la escala estricta de `crearGraficoBarras`, los iconos de Font Awesome) cambia los caps. 2 a 6 y, si toca el CSS,
  la plantilla y la guía del proyecto (`ensambla_proyecto.py`). Lo propio del 6 (los `scales` de sus simuladores, su
  `fmt()`, los `aria-label`, los colores por método) está en `ensamblado/cap6/chapter.js`.
- **Los datos** salen de `precalculo/genera_cap6.R` → `precalculo/salidas/cap6_{datos.js,evaluacion,pronostico}.json`,
  generados el 2026-09-22. **Los tiempos de cómputo cambian en cada corrida** (el backtest mide segundos): una cifra
  de tiempo en la prosa o en el quiz no es reproducible; se generan una vez y se leen de los datos, o se dicen sin
  decimales.
- **La guía del proyecto** (`proyecto-pronostico-corte-iii.html`, publicada) dice qué fallos recorre el taller del M11.
  Rehacer el taller sin tocarla las deja contradiciéndose; tocarla obliga a `ensambla_proyecto.py` y a
  `audita_proyecto.py`.
- **El proyecto del Corte III ya se entregó** (16–21 nov) y el semestre 2026-II está cerrado: corregir no cambia nada
  en evaluación. Lo que se arregle llega a 2027-I.
- **No hay diapositivas, ni Excel, ni simulacro** del cap. 6.
- **No se renumeran módulos ni se cambian sus títulos sin necesidad**: la portada, la guía y el cap. 5 los citan.
- **Series ya usadas en la práctica** (no repetirlas): las de los caps. 1 a 5, medidas por la lectura de práctica en
  `diagnostico/cap6/diag/ejercicios_series_usadas.out`; las candidatas para cada módulo sin práctica, en
  `ejercicios_series_candidatas.out`.
- Cambiar el número de ejercicios mueve las cifras de la portada y del README (`cuenta_sitio.py`).
- **Fuentes sin texto en disco:** Diebold y Mariano (1995), Harvey, Leybourne y Newbold (1997) y Hyndman y Koehler
  (2006), con alta en la biblioteca; la 4.ª de Shumway y Stoffer. **Sin alta**, aunque las fuentes leídas las nombran:
  Winkler (1972), Armstrong (1978), Gneiting y Katzfuss (2014), Brockwell y Davis (1991), Durbin y Koopman (2001). **Sin
  obra identificable:** la función de pérdida como criterio para elegir la métrica, la validación cruzada con modelos
  autorregresivos, la partición en tres conjuntos y lo que el taller dice de los asistentes de IA. La documentación de
  scikit-learn y statsmodels no está en la caché.

## 3. Decisiones propuestas

Cada una lleva mi recomendación; las decide Javier.

- **D1 · Las mismas cinco rondas, en el mismo orden:** R1 errores → R2 gráficas → R3 estructura → R4 fuentes →
  R5 práctica, cada una con `verifica_todo.py`, el verificador de bloques, revisión visual por HTTP, verificadores
  independientes sobre el diff, commit y tu visto bueno. *Recomendado: aquí, como en el 4 y el 5, varios errores los
  vio una lente que no era la del par.*
- **D2 · Bloques que corran a un estudiante:** la TRM se lee de la copia publicada
  (`datos/trm_mensual_2015-01_2026-06.csv`, idéntica a la del precálculo) y el Nilo de `datasets`, como en los caps. 2
  a 5; el taller carga `tseries`. Los bloques de statsmodels comprueban la convergencia en vez de callarla, como en el
  5. El verificador de bloques aprende a leer las marcas `#>` en línea. *Recomendado.*
- **D3 · Los errores de §1, con lo que dan los números:** el sMAPE asimétrico en una observación; el optimismo de la
  fuga atribuido a lo que lo causa (extrapolar), con la columna del origen móvil que el generador ya calcula; `auto.arima`
  como un modelo distinto e indistinguible; el ejemplo de Diebold–Mariano en Python, rehecho con el $h$ que
  corresponde o retirado; la escala del MASE de la TRM; la celda vacía por $d_i \equiv 0$; las fechas del Nilo;
  `biasadj` como factor, y la conclusión sobre MAE reescrita con lo que muestran la partición y los 61 orígenes.
- **D4 · El Nilo del M10, empalmado con el 4:** lo que se atribuye al 4 se ajusta a lo que el 4 dice, y la duda que el
  4 dejó al 6 —diferenciar o modelar el escalón— se contesta: los dos modelos del escalón entran en la comparación de
  los 36 orígenes (nuevo cálculo en `genera_cap6.R`). *Recomendado. Ver §7, pregunta 2.*
- **D5 · Un solo MASE:** la escala se declara una vez (en el primer entrenamiento: naïve estacional en las series con
  estación, naïve a un paso en las que no; *enmendada el 2026-12-07, ver §9.1*) y se usa igual del M5 al M12; la regla «$< 1$ es mejor» se presenta con su condición (a $h = 1$ y con la
  escala dentro de muestra) en el propio M5, no cinco módulos después.
- **D6 · Lo que tiene arreglo en el armazón, en el armazón, y lo del 6 en el 6:** en `cap6/chapter.js`, los ejes
  (`tituloX`/`tituloY` en vez de `scales` propios), `aria-label` que cambian con el estado (un ayudante propio, porque
  el 6 no tiene correlogramas), un color fijo por método, marcos que dejen al menos 144 px de dibujo, la escala
  logarítmica apagada al abrir y las intros revisadas frente al dibujo. En el armazón, una opción de escala estricta
  para `crearGraficoBarras` (sin cambiar el comportamiento de quien no la pida) y los dos iconos. *Recomendado. Ver §7,
  pregunta 3.*
- **D7 · Orden sin renumerar:** RMSE, MAE, MAPE, MASE, «origen», cobertura, Winkler y `dm.test` se anuncian en una
  frase donde aparecen por primera vez; el resumen del capítulo va al final del M10 (el ciclo del M7 queda como
  protocolo); cada módulo cierra apuntando al siguiente; las cifras de la prosa salen de un bloque o de los datos.
- **D8 · Tiempo sin fecha:** lo que habla del semestre 2026-II en presente (la semana 15, la entrega, el calendario)
  pasa a una forma que sirva a cualquier cohorte. *Recomendado. Ver §7, pregunta 4.*
- **D9 · Minutos medidos**, con los paneles abiertos, como en los caps. 2 a 5.
- **D10 · Fuentes:** contrastar las 121 afirmaciones de prioridad alta y las de media con texto en caché,
  reutilizando las ya registradas en los caps. 1 a 5; marcar, citar y registrar; pie generado. Lo que pide decisión:
  la regla de la métrica «por el costo del error» y la tesis del M6, declaradas criterio del curso (`propia`, con la
  demostración en R que ya tienen) salvo que aparezca una fuente; lo del taller sobre la IA, reducido a lo que el
  capítulo muestra; el Nilo, con la fuente que da `?Nile`; las Lecturas, con localizadores leídos; las afirmaciones
  sobre Diebold–Mariano, Harvey et al. y Hyndman y Koehler, `pendiente` o respaldadas en lo que sí está en disco.
  *Recomiendo, como en el 4 y el 5, no cerrar la R4 con toda la media. Ver §7, pregunta 5.*
- **D11 · Práctica:** un «Para practicar» corto en cada módulo del M1 al M10, sobre series que no estén en la práctica
  anterior, con solución calculada en R bajo `#>`; E1–E3 rehechos con otras series, con al menos $3h$ orígenes como
  pide el proyecto y pistas que digan por dónde entrar; quiz con un ítem por módulo, longitudes igualadas, retros sin
  cifras falsas y sin adelantar otro ítem.
- **D12 · El taller del M11, rehecho:** que muestre el análisis que dice auditar; que sus fallos lo sean según el
  propio capítulo (fuera el paso 6 tal como está; dentro la partición única y los grados de libertad de Ljung–Box que
  la guía del proyecto nombra); sin anunciar cuántos son ni imprimirlos debajo; y la guía, ajustada a lo que el taller
  recorre. *Recomendado. Ver §7, pregunta 1.*

## 4. Tareas

| # | Ronda | Tarea | Tam. | Depende |
|---|---|---|---|---|
| T1.1 | R1 | Los errores y cifras de §1 (D3), cada uno con su comprobación en R en `diagnostico/cap6/comprobaciones/`, editando `ensamblado/cap6/` y, si hace falta, `genera_cap6.R` | M | — |
| T1.2 | R1 | Bloques que corran (D2); convergencia en Python; el verificador de bloques con marcas en línea; las imprecisiones y menores del par | M | — |
| T1.3 | R1 | El Nilo del M10 frente al 4 (D4), con el escalón en los 36 orígenes; tiempos del backtest leídos de los datos | M | §7.2 |
| T2.1 | R2 | `cap6/chapter.js`: ejes, `aria-label`, colores por método, marcos, escala logarítmica, intros (D6); capturas a 1200, 800 y 375 px | M | R1 |
| T2.2 | R2 | Armazón: escala estricta opcional de `crearGraficoBarras` y los iconos, con los caps. 2–5 idénticos salvo eso | S | §7.3 |
| T3.1 | R3 | Orden (D7) sin renumerar; un solo MASE (D5); el resumen al final | M | R1 |
| T3.2 | R3 | Tiempo sin fecha (D8); minutos medidos (D9) | S | §7.4 |
| T4.1 | R4 | Biblioteca: textos de Diebold y Mariano, Harvey et al. y Hyndman y Koehler si los consigues (§7.5); altas de Winkler (1972) y Durbin y Koopman (2001) solo si se leen; ayudas de `dm.test`, `tsCV` y `accuracy` a la caché | S | Javier |
| T4.2 | R4 | Contrastar, marcar, citar y registrar (D10); pie generado; sección 0 de `ensambla_cap6.py` adaptada | L | R3, T4.1 |
| T5.1 | R5 | Los «Para practicar» de M1–M10 (D11), con solución calculada en R bajo `#>` | L | R3 |
| T5.2 | R5 | Ejercicios 1, 2 y 3; quiz; el taller del M11 y la guía del proyecto (D12) | M | R3, §7.1 |

### Registro de rondas

- **R1 (errores) — hecha y PUBLICADA el 2026-12-02 (`main` `e35279d` · gh-pages `d87de8e`).** La portada y los seis
  capítulos en vivo, idénticos al commit. Redactor: `diagnostico/cap6/R1_cambios.md` (con su sección
  «Tras los verificadores»). Dos verificadores independientes: `R1_verificacion_A.md` (el contenido, recalculado con
  código propio) y `R1_verificacion_B.md` (bloques, verificador, generador, ensamblador y HTTP).
  - **Los 7 errores de §1, corregidos:** sMAPE asimétrico también en una observación; la fuga atribuida a extrapolar,
    con la columna del origen móvil (que promete de más en los mismos cuatro montajes); `auto.arima` elige el *airline*
    en 17 de 61 orígenes; Diebold–Mariano en Python con $h = 1$ ($p = 0.1546$, igual que `dm.test`); la escala del MASE
    de la TRM ($Q = 258.45$); la celda vacía por $d_i \equiv 0$; el Nilo probado en 1951–1970, 52 años después del
    escalón (y la clave de la Q8). Las 4 cifras incorrectas, las imprecisiones y los menores del par, también:
    `biasadj` como factor $(1+\sigma_h^2/2)$, $k = 20$ y $n = 60$ dan $2$, sMAPE $168.30$, «cuatro de los cinco»,
    `TimeSeriesSplit`, Lecturas (FPP3 §5.2; Shumway con la convención de los caps. 2–5). El M6 ya no habla del sílabo.
  - **D2:** los 25 bloques corren a un estudiante (TRM del CSV publicado, Nilo de `datasets`, `tseries` cargado); los de
    statsmodels convergen (Nelder–Mead) y lo comprueban.
  - **D4:** lo que el M10 atribuye al cap. 4 es lo que el 4 dice; los dos modelos del escalón entran en los 36 orígenes
    (`genera_cap6.R`) y en un bloque de R: quedan primero y segundo (116.65 y 117.14 frente a 121.37 del ARIMA(1,1,1)),
    sin diferencia significativa con Diebold–Mariano ($p$ de 0.39 a 0.86). Esa es la respuesta a la duda del 4.
  - **Tiempos del backtest:** marcadores `<!--DATO:…-->` que rellena `ensambla_cap6.py` desde los datos (aborta si
    queda alguno o si prosa y datos no casan); la Q7 los lee en ejecución.
  - **Los verificadores hallaron 0 errores, 4 imprecisiones y unos 12 menores o de maquinaria**, todos atendidos:
    cinco cifras nuevas escritas a mano (al generador), tres frases que decían más que los números (escalón frente al
    naïve y la deriva, rezagos «sin problema», una comparación de pendientes que mezclaba estimadores, retirada), la
    tabla del Nilo que desbordaba a 1200 px, el escalón sin código, y un verificador de bloques que dejaba pasar
    cifras falsas.
  - **`verifica_bloques_cap6.py`, reescrito:** marcas `#>` en línea, fichas completas y en orden con el redondeo
    impreso, `ConvergenceWarning` cuenta como fallo, R `--vanilla` sin precargas, carpeta temporal vacía. Atrapa los
    cuatro casos fabricados y destapó un error real del M7 (nombres `h=1…h=12`). Cuenta menos cifras en los caps. 2–5
    (394, 961, 1273, 1969) porque ya no cuenta los números de los comentarios; ninguna discrepancia. Ahora necesita
    red para la TRM.
  - **`precalculo/comprueba_ensamblados.py`** (nuevo, en `verifica_todo.py`): los caps. 4, 5 y 6 se reensamblan
    idénticos.
  - **Verificaciones (maestra):** `verifica_todo.py` 12/12; bloques del cap. 6 488/488 (antes 415/434), 0 avisos;
    por HTTP a 1200 y 375 px los doce módulos sin errores de consola, `.katex-error` ni `$` sueltos, la tabla del Nilo
    740/740; caps. 1–5 idénticos.
  - **Queda para otras rondas:** el paso 6 del taller sigue marcado como fallo y contradice al M6 (R5, que rehace el
    taller); un solo MASE en la estructura (R3); las citas (R4).

- **R2 (gráficas) — hecha y PUBLICADA el 2026-12-02 (`main` `3dff388` · gh-pages `b06195e`).** La portada, los seis
  capítulos y la guía en vivo, idénticos al commit. Redactor: `diagnostico/cap6/R2_cambios.md` (con su sección
  «Tras el verificador»); verificador independiente: `R2_verificacion.md`.
  - **De los 37 problemas de `graficas.md`:** 34 arreglados, 2 Altas que ya había resuelto la R1 (la «zona sombreada»
    del M7 y los segundos del M8) y 1 sin tocar (la tabla ordenable a 375 px, que es `.tabla-ranking` del armazón).
    - Las dos Altas que quedaban: `mape-cero` mide de verdad el tope (escala estricta, barras cortadas en un naranja
      más oscuro) y `fuga-cv` abre en lineal, con un eje logarítmico de verdad en el interruptor.
    - Ejes por el armazón (ningún `scales` propio); `aria-label` que cambian con el estado en los 14 simuladores;
      área de dibujo mínima de 120/47/48 a 165/166/169 px (1200/800/375); un color por método en todo el capítulo
      (antes el naïve estacional tenía 4), todos a 3:1 sobre blanco; nombres de categorías legibles y que se
      reajustan al cambiar el ancho; `fmt()` con signo menos; `aria-valuetext` en los deslizadores con fecha.
    - Iconos: `fa-bomb` y `fa-arrows-left-right` en lugar de los dos que Font Awesome 6.0.0 no tiene, sin subir
      la versión (decisión de la maestra, más acotada que D6).
    - Intros: revisadas las 14, tocadas 10, con tres errores de contenido corregidos (pendiente del Winkler,
      cobertura al 95 %, «promete menos» en el M6). Control nuevo en el M7: «Acercar al origen».
  - **Armazón (T2.2):** opción `escalaEstricta` en `crearGraficoBarras` (cap. 2, a mano; cadena 3 → 6). Los caps. 2–5
    cambian solo en esa función; 170 lienzos de los caps. 2–5 idénticos a HEAD. Plantilla, guía, preparciales y
    talleres conservan su copia sin la opción.
  - **El verificador halló 1 Alta, 3 Medias y 10 Bajas**, todas corregidas. La Alta: la intro nueva de `mape-cero`
    decía que un único mes ocultaba a los demás (se ven dos). Las Medias: nombres del eje que no se reajustaban sin
    recargar, el gris del origen móvil anunciado donde no hay descartados, y la lectura del Winkler que no casaba con
    su intro. La maestra corrigió además una frase anterior que se leía al revés en el M6 («se queda corto» por un
    $k$-fold que promete más error del que hubo).
  - **Verificaciones (maestra):** `verifica_todo.py` 12/12; bloques 488/488; por HTTP a 1200 y 375 px sin errores de
    consola, `.katex-error` ni desbordes; caps. 4–6 reproducibles.
  - **Pendiente:** `.tabla-ranking` a 375 px (armazón).

- **R3 (estructura) — hecha y PUBLICADA el 2026-12-03 (`main` `f4b505c` · gh-pages `651ddac`).** La portada, los
  seis capítulos y la guía en vivo, idénticos al commit. Redactor: `diagnostico/cap6/R3_cambios.md` (con «Tras el
  verificador»; las ediciones se reaplican con `comprobaciones/r3_edita.py`); verificador independiente:
  `R3_verificacion.md`.
  - **Un solo MASE (D5):** el M5 declara la escala una vez —la $Q$ del primer entrenamiento, con $m = 12$ en las series
    con estación y $m = 1$ (naïve a un paso) en las que no— y la lectura de «MASE $< 1$» con sus dos condiciones:
    $h \le m$ con la escala estacional ($h = 1$ si $m = 1$) y un periodo de prueba no más difícil que el entrenamiento,
    con el MASE del naïve estacional por años (1.6565 y 3.3305) y plano en $h$ en los 61 orígenes (1.645–1.711).
    **Desviación de la letra de D5, aceptada por la maestra:** la TRM del M10 pasa a $m = 1$ (no tiene estación):
    $Q = 82.97$ y sus MASE, unas tres veces mayores; el texto dice cuál sería con la estacional (258.45).
  - **Orden (D7):** RMSE, MAE, MAPE y MASE anunciados en el M1, con «origen» definido; cobertura, Winkler y
    `dm.test` señalados antes del ciclo del M7; el resumen del capítulo al final del M10; cada módulo, del M1 al M11,
    cierra apuntando al siguiente; el simulador `tres-casos` tras los tres casos; vocabulario y voz unificados.
  - **Tiempo sin fecha (D8):** fuera la semana 15 y la cita del borrador del sílabo; el M12 remite las fechas solo a
    la guía del proyecto, con las modalidades (incluida la conjunta con Estadística Espacial).
  - **Minutos (D9):** de 192 declarados a 148 medidos (abierto/declarado entre 0.97 y 1.04); las autoevaluaciones
    (4.6 y 18.5 min), aparte.
  - **El verificador halló 0 Altas, 4 Medias y 7 Bajas**, todas atendidas: la condición del MASE estaba mal planteada
    («a horizontes largos también la referencia se equivoca más», falso con $m = 12$); la remisión al calendario de
    la portada, vencido; el M9 confirmaba lo del cap. 4 mirando solo el 95 %; y la TRM con $m = 1$ frente a la letra
    de D5 (se queda).
  - **Verificaciones (maestra):** `verifica_todo.py` 12/12; bloques 509/509; minutos medidos 148; por HTTP a 1200 y
    375 px sin errores; caps. 1–5 idénticos.
  - **Queda:** las cifras de la historia del material en el M11 («22 … 11 estaban mal»), para la R5. El calendario
    2026-II sigue en la portada aunque su comentario dice que se retiraba tras el 21 de noviembre (fuera del cap. 6).

- **R4 (fuentes) — hecha y PUBLICADA el 2026-12-03 con los textos en disco (`main` `aaa0ccb` · gh-pages
  `194dec3`)** (Javier: «Sí, con lo que hay»). Portada, seis capítulos y guía en vivo, idénticos al commit; `_local/`
  del cap. 6 copiado a la copia principal.
  Redactor: `diagnostico/cap6/R4_cambios.md` (seis lectores de solo lectura; cadena reejecutable `r4_reune.py` →
  `r4_ediciones_maestra.py` → `r4_marca.py` → `ensambla_cap6.py` → `r4_registro.py` → `r4_firmas.py`). Dos
  verificadores independientes: `R4_verificacion_A.md` (M1–M6) y `R4_verificacion_B.md` (M7–M12 y el armazón), con
  segunda lectura de lo cambiado.
  - **Registro:** 230 afirmaciones en `bibliografia/contraste/cap6.yml`, **230 firmadas**: 48 respaldadas, 67 con
    matiz, 114 propias y 1 pendiente (Shumway 4.ª). 129 citas visibles (95 de FPP3, 19 de la ayuda de forecast, 6 de
    Cryer y Chan, 5 de Hyndman y Khandakar, 3 de la ayuda de R, 1 de Hamilton); 239 literales, todos fuera de git.
    De las 121 de prioridad alta: 97 registradas, 8 fuera y 16 sin marcar por motivo de sitio (taller, quiz y E2, que
    rehace la R5; ciclo; comentarios de código; JSON). La media no queda cerrada (36 sin marcar).
  - **Ninguna obra nueva.** Entraron a la caché las ayudas de `dm.test`, `tsCV`, `accuracy.forecast`, `meanf` y
    `BoxCox`. Diebold y Mariano (1995), Harvey et al. (1997) y Hyndman y Koehler (2006) no se citan a la vista: lo que
    se dice de ellos se apoya en FPP3 y en las ayudas (§7.5 sigue abierta).
  - **D10:** la regla de la métrica por el costo del error y la tesis de la fuga del M6, `propia` y rotuladas como
    criterio del curso; el Nilo con `?Nile` («cerca de 1898»); el sílabo no se cita.
  - **Armazón:** la sección 0 de `ensambla_cap6.py` deja de retirar el CSS de las citas y el pie; la nueva 7b llama a
    `genera_referencias.genera()` y comprueba que no llegue ninguna marca de otro capítulo. Caps. 1–5 sin diff.
  - **Prosa:** 56 cambios en la redacción y unos 12 más tras los verificadores, sin cifras escritas a mano. Lo que
    hallaron los verificadores (ningún error estricto): la tendencia con indicadoras sí extrapola (M6); un «sigue» del
    sMAPE que contradecía al M4; el M8 con 28 ganados, 16 perdidos y 17 empates con `auto.arima`; la geometría de la
    banda desplazada del M9; y menores (12 autocovarianzas, 11.4 % en h = 11, `dm.test` sí avisa del horizonte).
    **El quiz del M8** decía que `auto.arima` gana más de lo que pierde: corregidas su retro (calculada de los datos) y
    su pista, sin mover la clave.
  - **Verificaciones (maestra):** `audita_citas.py` OK (1622 literales comprobados); `verifica_todo.py` (abajo);
    bloques; minutos a 0.98–1.07 de lo declarado; por HTTP a 1200 y 375 px sin errores; literales en git, 0.
  - **Para la R5:** el «eslogan» del título y de la retro del quiz del M6; «gana solo en el 45.9 %» del enunciado del
    M8 y la retro de su opción d); la «regla del curso» sobre asistentes de IA del M11 (`c6-m11-61`); 24 notas en
    `para_r5`.
  - **Al publicar, copiar a la copia principal:** `bibliografia/_local/citas/cap6.yml`, `_local/herramientas/cap6/` y
    las cinco ayudas nuevas de `_local/web/hyndman2026forecast/`.

- **R5 (práctica) — hecha y PUBLICADA el 2026-12-03 (`main` `1f1f014` · gh-pages `275d5c2`).** La portada, el README,
  los seis capítulos y la guía en vivo, idénticos al commit. Redactor: `diagnostico/cap6/R5_cambios.md` (cadena
  reejecutable: tras `r4_marca.py`, `r5_edita.py`). Verificadores independientes: `R5_verificacion_A.md` (los diez
  «Para practicar») y `R5_verificacion_B.md` (ejercicios, quiz, taller, guía, portada y registro), con segunda lectura.
  - **Diez «Para practicar», uno por módulo del M1 al M10**, con solución en R y Python bajo `#>`, sobre series que la
    práctica no usaba (gas, terneros y corderos, turismos, migración de WA, alojamiento, llegadas desde Japón, viajes a
    Fiyi, nacimientos de QLD, otros vehículos, oro).
  - **Ejercicios:** E1 (`us_change`, con preregistro y 60 orígenes), E2 (cerveza de `aus_production`, por origen
    móvil con 24 orígenes), E3 (hurtos de `nsw_offences`, un intervalo que cubre de menos y un Winkler que cambia de
    ganador entre el 80 y el 95 %).
  - **Quiz:** diez preguntas, una por módulo; la opción más larga no acierta ninguna; posiciones repartidas.
  - **Taller del M11, rehecho (D12):** el análisis del gasto en tabaco de Victoria a la vista, en diez pasos, con una
    pregunta por paso; fallos según el capítulo (AICc entre distintos $d$, `fitdf` de Ljung–Box, residuales tomados por
    error, una sola partición, elegir mirando la prueba, `as.numeric()`); sin anunciar cuántos; fuera el paso 6 viejo
    y la cifra «22 … 11 estaban mal», que nada comprueba.
  - **Guía del proyecto:** el M2 de la guía dice lo que recorre el taller, sin atribuir los fallos a los asistentes;
    tres frases que citaban el E1 viejo pasan al módulo 6.8 o al Nilo del 6.10; `audita_proyecto.py` ajustado (304
    comprobaciones, 0 fallos). Sin fechas, rúbrica ni calendario.
  - **Registro:** 232 entradas, **232 firmadas** (las nuevas c6-m11-63 y c6-m11-64, `propia`; refirmadas c6-m11-62 y
    c6-m12-66; lote `R5B` en `r4_firmas.py`); 29 filas del inventario pasan a `fuera`.
  - **Restos de la R4:** el «eslogan» del M6, el «45.9 %» y la retro de Diebold–Mariano del quiz del M8, y las notas
    `para_r5`, resueltos.
  - **Los verificadores hallaron:** A, 3 Medias y 7 Bajas (la referencia de los corderos dada por establecida con una
    partición; el M10 que fijaba el MASE y ordenaba por RMSE; un falso positivo sobre `aus_outbound` que retiró); B, 1
    Alta (la conclusión del E1, «se invierte el podio», falsa con el MASE preregistrado: solo el RMSE invierte, por una
    milésima; y la guía lo citaba), 6 Medias y 12 Bajas. Todo corregido; la maestra corrigió una Baja final del M2.
    Un guion del verificador A troceaba una ayuda de R para esquivar el detector de literales: su salida se apartó a
    `_local/` y se rehízo sin volcarla.
  - **Portada y README:** 75 preguntas y 69 ejercicios. **Minutos:** de 148 a 218 declarados (la práctica), a 0.97–1.02
    de lo medido.
  - **Verificaciones (maestra):** `verifica_todo.py` 12/12; bloques 833/833; `audita_citas` OK; posición repartida;
    literales en git 0; por HTTP a 1200 y 375 px sin errores, con el taller y el quiz recorridos en tres pasadas.

## 5. Criterios de aceptación

*Medidos al cerrar, el 2026-12-03, sobre `76867a6`.*

- [x] Los errores y cifras incorrectas de §1 tienen su comprobación en R y dejan de reproducirse
      (`diagnostico/cap6/comprobaciones/r1_comprobaciones.R` y las de los verificadores); el cap. 6 no contradice al
      4 (la duda del escalón del Nilo, contestada con los 36 orígenes) ni al 5.
- [x] `verifica_bloques_cap6.py --html` sobre el capítulo 6 da 0 discrepancias: de 415/434 en el diagnóstico a
      833/833 al cerrar la R5, leyendo también las marcas en línea, por ficha completa, en una carpeta vacía y con
      `ConvergenceWarning` como fallo. Los bloques corren a un estudiante con los datos publicados (la TRM necesita
      red) y los de statsmodels convergen y lo comprueban.
- [x] Cada término, función y prueba se presenta donde se usa por primera vez (R3); un solo MASE, declarado en el
      M5 con sus dos condiciones; las remisiones nuevas comprobadas por su verificador. Las cifras de la prosa salen
      de un bloque o de los datos, salvo aritmética a la vista. Nadie ha releído el capítulo entero después de la R4
      y la R5.
- [x] Los lienzos se leen a 1200, 800 y 375 px con al menos 165 px de dibujo; las intros y lecturas que el dibujo
      contradecía, corregidas; los `aria-label` de los 14 simuladores cambian con el estado (R2). De los 37
      problemas, 34 arreglados, 2 que cerró la R1 y 1 sin tocar (la tabla ordenable a 375 px, `.tabla-ranking` del
      armazón).
- [ ] `audita_citas.py --cierre` en verde para lo registrado, con las afirmaciones de prioridad alta registradas.
      **Falla** por las `pendiente`: 1 del capítulo (la 4.ª de Shumway y Stoffer, `c6-m12-74`) y 18 de los caps.
      2–5; 19 en el sitio. De las 121 filas de alta del inventario, 97 se registraron, 15 ya no existían y 9 quedan
      sin marcar con un motivo de sitio (ciclo, comentarios de código, JSON); de la media, 19 siguen sin marcar. Al
      cerrar: 232 afirmaciones, las 232 firmadas, con 129 citas visibles.
- [x] Cada módulo del M1 al M10 tiene una práctica (diez «Para practicar»); la opción más larga no acierta ninguna
      de las diez preguntas del quiz ni del taller; ninguna retro adelanta un ejercicio ni da una cifra falsa, tras
      los dos verificadores de la R5; el taller marca como fallo solo lo que el capítulo enseña que lo es.
- [x] La duración declarada de cada módulo dista menos de 3 min de la medida: entre 0.97 y 1.02 de lo medido, con
      los paneles abiertos (`r3_minutos.py`).
- [x] `verifica_todo.py` en verde (12 verificadores, con el nuevo `comprueba_ensamblados.py`), el capítulo 6
      reproducible byte a byte, los caps. 2–5 idénticos salvo la opción `escalaEstricta` del armazón (R2), y la guía
      del proyecto con `audita_proyecto.py` en verde (R5).

## 6. Riesgos

- **Editar el HTML final en vez de la fuente**: el siguiente reensamblado lo borra. Cada encargo lo dice y la
  comprobación de reproducibilidad lo atrapa.
- **El armazón compartido**: un cambio en `crearGraficoBarras` o en el CSS llega a los caps. 2 a 5, a la plantilla y
  a la guía; por eso la escala estricta es opcional y cada ronda compara los otros capítulos byte a byte.
- **Reejecutar `genera_cap6.R`**: cambia los tiempos y, si cambió algo del entorno, otras cifras; una ronda que lo
  reejecute compara los datos antes y después y no deja ninguna cifra a mano.
- **La guía del proyecto** está publicada y la cita la portada: tocarla se consulta en la ronda.
- **Sesiones concurrentes**: commits por archivo y fusión probada antes de cada publicación.

## 7. Preguntas abiertas

Resueltas el 2026-12-01: Javier aprobó D1–D12 y las recomendaciones de las preguntas 1, 2, 3, 4 y 6 (el taller del
M11 se rehace y la guía del proyecto se ajusta; el escalón del Nilo entra en los 36 orígenes; la escala estricta va al
armazón como opción; lo del semestre pasa a una forma sin fecha; el M6 no atribuye al sílabo la afirmación que refuta
y el capítulo cita el sílabo vigente solo donde haga falta). La 5 sigue abierta: mientras no estén esos textos, lo que
dependa solo de ellos queda `pendiente` o se respalda en lo que hay en disco.

1. **El taller del M11.** Tal como está enseña lo contrario que el M6 en un paso, da por bueno el fallo que la guía
   le encarga y anuncia cuántos son. ¿Lo rehago (D12), con un análisis a la vista y la guía ajustada, o lo arreglo
   solo en sus claves? *Recomiendo rehacerlo: es el cierre práctico del curso.*
2. **El escalón del Nilo.** El cap. 4 prometió que el 6 diría si conviene diferenciar o modelar el escalón, y el 6 no
   lo evalúa. ¿Lo añado a los 36 orígenes del M10 (un cálculo nuevo en `genera_cap6.R`) o retiro la promesa del 4?
   *Recomiendo añadirlo: la pregunta del 4 es buena y el 6 tiene el instrumento.*
3. **El armazón.** La escala de `crearGraficoBarras` y los iconos se arreglan en el cap. 2 y llegan a todos. ¿Lo hago
   así (opcional, sin cambiar lo que ya se ve en los caps. 2–5) o lo arreglo solo en el 6? *Recomiendo el armazón,
   con la opción.*
4. **Las fechas del semestre.** El M11 y el M12 hablan en presente de la semana 15, del proyecto y de su entrega. ¿Los
   paso a una forma sin fecha que sirva a 2027-I, o espero a que tengas el calendario nuevo? *Recomiendo la forma sin
   fecha; el calendario vive en la portada y en la guía.*
5. **Sigue abierta al cerrar la fase (§9).** **Los textos que solo consigues tú**, con el acceso institucional: Diebold y Mariano (1995), Harvey, Leybourne y
   Newbold (1997) y Hyndman y Koehler (2006) —el núcleo del M5, el M8 y las Lecturas— y la 4.ª de Shumway y Stoffer.
   Sin ellos, lo que dependa solo de ellos queda `pendiente` o se respalda en lo que dicen FPP3 y la ayuda de `dm.test`.
6. **El sílabo.** Según la lectura de fuentes, el M6 refuta como «afirmación de manual» lo que el sílabo vigente dice
   de la validación cruzada aleatoria, y el M11 cita una frase que solo está en un borrador. ¿Cuál rige, y lo cita el
   capítulo? *Recomiendo citar el vigente solo donde haga falta y que el M6 diga «una afirmación frecuente», no del
   sílabo.*

## 8. Enlaces

- Plan del curso: [[PLAN_Material_Series_de_Tiempo]]
- Fase 0: [[PLAN_Gestion_Documental]] · Fases 1–5: [[PLAN_Mejora_Cap1]] · [[PLAN_Mejora_Cap2]] · [[PLAN_Mejora_Cap3]] · [[PLAN_Mejora_Cap4]] · [[PLAN_Mejora_Cap5]]
- Capítulo: [[20948-06 Pronóstico y evaluación]]
- Criterio: [[Criterio de contenido]] · [[Capa de fuentes]]
- Bitácora: [[2026-12-01]] · [[2026-12-02]] · [[2026-12-03]]

## 9. Cierre (2026-12-03)

Javier cerró la Fase 6 con las cinco rondas publicadas. De los ocho criterios de §5 se cumplen siete; el de las
fuentes no, y queda con lo demás **fuera de esta fase**, sin plan:

- **La afirmación `pendiente`** (la 4.ª de Shumway y Stoffer, `c6-m12-74`) y la pregunta 5 de §7: los textos de
  Diebold y Mariano (1995), Harvey, Leybourne y Newbold (1997) y Hyndman y Koehler (2006), que solo consigue Javier.
  Hoy no se citan a la vista; lo que el capítulo dice de ellos se apoya en FPP3 y en las ayudas de `dm.test` y
  `accuracy`. La biblioteca no creció en esta fase (30 obras antes y después); sí entraron a la caché cinco ayudas de
  forecast.
- **El inventario sin cerrar:** 9 filas de alta, 19 de media y 31 de baja sin marcar, cada una con su motivo en
  `bibliografia/contraste/cap6_inventario.tsv`.
- **Una relectura completa del capítulo ya corregido** por un par que no haya visto ninguna ronda.
- **Lo que anotaron las rondas sin resolver:**
  - la tabla ordenable a 375 px (`.tabla-ranking`, del armazón) (R2);
  - la plantilla, la guía, los preparciales y los talleres conservan su copia de `crearGraficoBarras` sin
    `escalaEstricta` (R2);
  - la TRM del M10 usa la escala del naïve a un paso ($m = 1$), por la regla del M5, frente a la letra de D5 (R3;
    se le contó a Javier);
  - dos notas del registro (`c6-m7-07`, `c6-m8-12`) mencionan texto que ya no está en la prosa (R4; no son falsas);
  - el título del M11 sigue diciendo «asistido por IA» (los títulos no se cambian en esta fase);
  - `aus_vehicle_sales` sale en dos «Para practicar» (M3 y M9), con columnas distintas.
- **Lo que no es del capítulo, sino del sistema o de otra página:**
  - el calendario del proyecto 2026-II sigue en la portada, aunque su comentario dice que se retiraba tras el 21 de
    noviembre;
  - el verificador de bloques endurecido necesita red para la TRM y cuenta menos cifras en los caps. 2–5 (ya no
    cuenta números de comentarios);
  - el motor del quiz llama «impecable» a un pleno logrado al segundo intento (igual que en los caps. 3 a 5);
  - el aviso A02 de `audita_citas.py` (10 notas que repiten un literal) viene de entradas del cap. 1;
  - una copia de `bibliografia/_local/` fuera de este equipo;
  - de método: un verificador de la R5 troceó una ayuda de R para que el detector de literales no la viera; su
    salida se apartó a `_local/` y los encargos deben prohibirlo de forma explícita.

En la fase, el capítulo pasó de 192 a 218 minutos declarados en M1–M12, ahora medidos con todo abierto (antes se
medían 127.6); de 3 ejercicios y ninguna práctica a 3 ejercicios rehechos y 10 «Para practicar»; el quiz, de 8 a 10
preguntas, una por módulo, y el taller del M11, de una pregunta de todo o nada a diez, una por paso; de 0 a 232
afirmaciones registradas, todas firmadas, con 129 citas visibles; y el verificador de bloques, de 415/434 a 833/833.
El molde se mantuvo: un solo redactor por ronda, verificadores independientes de contexto limpio sobre el diff (dos
en paralelo en la R1, la R4 y la R5) y la sesión maestra volviendo a medir.

### 9.1 Revisión de los pendientes (2026-12-06)

Javier pidió revisar la §9 y aprobó los cinco arreglos pequeños («Sí, arréglalos»). Medido ese día:

- **Ya resueltos:** el calendario de la portada (`e20efaa` · gh-pages `f1bca98`); la nota de método (prohibición
  explícita en los encargos). El **inventario** está cerrado de hecho: sus 59 filas sin marcar llevan todas motivo
  (19 comentarios de código, 12 del ciclo generado, 8 del JSON de datos…); solo `c6-m0-09` (la procedencia de la TRM
  no se ve en pantalla) merece una mirada.
- **Hechos y PUBLICADOS el 2026-12-07** (`main` `1eea322` · gh-pages `bb2ab1f`, con el sí de Javier; cambian los caps. 2–6
  y la guía del proyecto, comparados byte a byte con el sitio en vivo):
  - `1efef55`: las notas de `c6-m7-07` y `c6-m8-12` dicen lo que la prosa dice hoy (también en
    `r4_ediciones_maestra.py`); firmadas de nuevo por un verificador que no redactó (lote N6). 232/232 firmadas.
  - `cde3efa`: `escalaEstricta` en la plantilla y, por reensamblado, en la guía del proyecto.
  - `7ec492b`: A02 en cero (seis notas del cap. 1 sin el literal; A02 no cuenta lo que la página ya muestra) y la
    norma común v1.2 en el auditor (`sin_secciones`, citas sin localizador); arnés 31/31.
  - `fe61fbd`: «impecable» solo con todo al primer intento (motor del cap. 2, caps. 2–6; comprobado por HTTP), y la
    ficha de la TRM de datos.gov.co como obra (`superfinanciera2026tasa`, 31 obras, instantánea del 2026-12-06):
    `c2-m4-14` con-matiz, `c4-m10-09` y `c5-m8-55` respaldadas, con cita visible. Pendientes del sitio: 19 → 16.
  - `verifica_todo.py` 12/12.
- **Decidido por Javier el 2026-12-07 («Sí, ratifica m = 1»):** la TRM del M10 se queda con $m = 1$ y se enmienda la
  letra de D5, no el capítulo. Medido en R ese día: la TRM no tiene estación (`nsdiffs` 0 con seas y con ocsb; fuerza
  estacional de STL 0.10 en los retornos y 0.06 en el logaritmo; dummies de mes sobre los retornos con $F = 1.38$,
  $p = 0.19$; ACF en 12 y 24 dentro de la banda); $Q$ = 82.97 frente a 258.45 (razón 3.1) y el MASE del naïve de 1.33
  a 5.00 se reproducen. Con $m = 12$ el naïve a un mes vista sacaría 0.43 sin vencer a nada. El capítulo ya era
  coherente con $m = 1$ (M5, tabla y prosa del M10, simulador, quiz, ejercicio sin estación); el sitio no cambia.
  Queda aparte, decisión de Javier: el código de la guía del proyecto fija `lag = frequency(y)` en la escala, lo que
  contradice su propia regla («naïve si no») en una serie sin estación; los proyectos ya se entregaron.
- **Decidido por Javier el 2026-12-07 («Sí, cámbialo»):** el M11 se titula «Taller: auditar un análisis de pronóstico»
  (`ea4c4ea`; PUBLICADO el 2026-12-07, `main` `7e15f82` · gh-pages `658a88e`): el análisis que audita está escrito para el taller, como señaló el verificador B de la R5.
  Cambian el título, el subtítulo en inglés, la barra lateral («Auditoría») y la tarjeta de la portada («…lo escriba
  una persona o un asistente»); el objetivo, el cierre del M10, `c6-m11-60` y la nota del M12 se quedan. El auditor de
  la guía reconoce el 6.11 por «auditar un análisis». `verifica_todo.py` 12/12; comprobado por HTTP.
- **Cerrado por Javier el 2026-12-07 («Sí, ciérralo»):** `aus_vehicle_sales` en dos «Para practicar» se queda. El M3
  usa `Passenger` (media frente a naïve, RMSE y MAE) y el M9 `Other` (cobertura y Winkler), y el M9 dice «los otros
  vehículos»; la regla de no repetir es para las series de los caps. 1–5; el verificador A de la R5 lo dio por
  aceptable (A10, precedente de `Seatbelts` en el cap. 5). Medido ese día en R: tres tipos de 288 meses, 1994–2017.
  Sin cambios en el sitio.
- **Arreglado con el sí de Javier el 2026-12-08 («Sí, aplícalo»); PUBLICADO el mismo día (`main` `20849ed` · gh-pages `debae51`):** `.tabla-ranking` a 375 px. Medido por
  HTTP en las cinco tablas (cap. 3 M8, cap. 4 M6, cap. 5 M11, cap. 6 M8 y M10): la regla del armazón que, a menos de
  768 px, vuelve desplazable toda `<table>` alcanzaba a la del componente; con dos desplazadores anidados, en tres
  tablas la última columna quedaba fuera (23, 65 y 106 px) y el método se perdía al desplazar. `0668710`: solo se
  desplaza el marco; con una consulta de contenedor (`max-width: 34rem`, que cubre 375 px y los 346 px que deja la
  barra lateral a 800), el puesto y el método quedan fijos, los nombres se parten y el texto de arriba se lee entero;
  a 1200 px las medidas no cambian. `7400ea2`: al reordenar, la tabla se rehacía sin KaTeX y el texto de arriba decía
  «$h = 12$» (en el sitio publicado, a cualquier ancho). Caps. 3–6 reensamblados, plantilla y guía al día; los
  preparciales y los talleres conservan su copia (no usan la tabla). `verifica_todo.py` 12/12; por HTTP a 375, 800 y
  1200 px, cinco tablas, reordenar incluido, sin excepciones. El «CSS repetido dos veces» no lo era: es la regla de
  `:focus-visible`, a propósito en dos reglas. Queda a la vista, sin tocar: la columna del método es un `<th>` y hereda
  el verde oscuro de `table th` (desde julio); el resaltado de la fila ganadora no le llega.
- **Arreglado a pedido de Javier el 2026-12-08 («El verificador sin red»):** `verifica_bloques_cap6.py` necesitaba
  red por tres caminos, no por uno: la TRM de 138 meses (los bloques la buscan en la carpeta de trabajo y la
  carpeta temporal iba vacía), las 12 series que Python baja de Rdatasets con `get_rdataset` (al fallar la primera,
  la sesión encadenada arrastraba todos los bloques de Python: 554/799 en el cap. 6 con la red cortada) y, en el
  cap. 2, los dos bloques que bajan la TRM diaria de la API de datos.gov.co (la sesión de R se cortaba: 384/394).
  Ahora, sin `--red`: copia `Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv` a la carpeta temporal (como la
  tendría quien bajó el archivo), sirve las series de Rdatasets desde la copia fija
  `precalculo/datos_verificador/rdatasets/` (2,1 MB, no se publica) y apunta, en el código que ejecuta y no en el
  capítulo, `https://www.datos.gov.co` a un servidor local con la respuesta guardada. Con `--red` no usa ninguna
  copia y avisa si GitHub ya no da los mismos datos que la copia; `--actualiza-copia` la rehace. Con la red cortada
  (proxy inexistente): cap. 6 833/833, cap. 2 394/394, caps. 3–5 961, 1273 y 1969 sin discrepancias; con `--red` y
  la red cortada falla (el corte era real); con red, caps. 2 y 6 iguales y la copia coincide con GitHub en las 12
  series. `verifica_todo.py --lento --red` corre además el cap. 6 con `--red`. Sin cambios en el sitio.
- **Corregido a pedido de Javier el 2026-12-08 («Corrígela ahora»); PUBLICADO el mismo día («Sí, publica»: `main` `1a68c3a` · gh-pages `0250d57`):** la escala del MASE en la guía del proyecto
  (la nota de la decisión sobre $m = 1$, más arriba). Eran dos fallos, no uno: el código fijaba la referencia en
  `snaive` y la escala en `lag = frequency(y)`; en una serie sin estación con frecuencia mayor que 1 contradecía la
  regla del preregistro («naïve si no»). Ahora el módulo 5 de la guía y la plantilla `.Rmd` declaran `m` junto a `h`
  y $T_0$ («1 si la serie no tiene estación», remitiendo al módulo 6.5), y la referencia y la escala salen de `m`;
  una nota con fecha en el módulo 5 dice qué cambió y que la regla escrita no. Medido en R sobre la TRM de 138
  meses con el bloque de la guía ($h = 12$, $T_0 = 48$, 79 orígenes, candidato ARIMA(0,1,1)): con el código viejo,
  $Q = 204.78$, MASE 1.9489 la referencia y 1.3973 el candidato (parece ganarle); con $m = 1$, $Q = 76.76$, 3.7122 y
  3.7274 (empata con el naïve); el Diebold–Mariano a $h = 12$ da $p = 0.5998$ en los dos casos, porque a $h = m$ el
  naïve y el naïve estacional pronostican lo mismo; con $m = 12$ el resultado es idéntico al del código viejo. **Lo
  que dije antes de medir era incompleto:** la escala no cambia el orden ni el contraste, pero la referencia fija sí
  podía cambiar la conclusión frente a la referencia en un proyecto con una serie así. `ensambla_proyecto.py`,
  `audita_proyecto.py` 283/283 (el frente E renderiza la plantilla), `verifica_todo.py` 12/12; la nota comprobada
  por HTTP. Cambian la guía y su plantilla `.Rmd`, nada más.
- **Pendientes de 16 a 3, el 2026-12-08 («Sí, empieza»); PUBLICADO el mismo día («Sí, publica»: `main` `31526aa` · gh-pages `be235c2`; caps. 2–6 e índice idénticos en vivo; `_local/` copiado a la copia principal, `audita_citas.py` OK allí):** se cerraron los que no necesitaban una obra
  nueva más los dos de aprendizaje profundo.
  - **Shumway y Stoffer 4.ª (9):** Javier entregó un PDF de la 4.ª (`shumway2017time`, bajado de una página de curso
    de UCLA; licencia incierta, solo en `_local/`). Es la versión de los autores: la numeración de secciones coincide
    con la de Springer y la paginación no (+2 desde el cap. 2), así que se cita por sección, nunca por página. Las
    filas de «Lecturas» de los caps. 2–6 pasan a la numeración de la 4.ª (en el cap. 5, el problema 3.43, que en la
    3.ª era el 3.38). Dos frases del cap. 2 se reescribieron porque la fuente no decía lo que decían: la banda de
    la ACF pide ruido i.i.d. con cuarto momento finito (`c2-m2-10`; antes, «la varianza puede dejar de ser 1/T»), y
    el divisor T da una autocovarianza semidefinida positiva y ninguno de los dos divisores es insesgado
    (`c2-m3-15`; antes, «un sesgo pequeño hacia cero»).
  - **Guerrero 1993 (2):** la frase se partió. Lo que dice la ayuda de `BoxCox.lambda()` (minimiza el coeficiente de
    variación sobre subseries) se cita a la ayuda de forecast; cómo lo calcula el código (bloques de un año en una
    serie mensual y de dos en una anual, cociente $s_i/\bar y_i^{1-\lambda}$) queda `propia`, comprobado ejecutando
    forecast 9.0.2. El artículo de Guerrero sigue sin leerse y ya no se le atribuye nada.
  - **Aprendizaje profundo (2):** obra 32, Zhang, Lipton, Li y Smola, *Dive into Deep Learning*, v5 de arXiv (2023,
    CC BY-SA 4.0, bajada con permiso de Javier); la web d2l.ai se está reescribiendo y no es la leída. La tabla del
    M10 del cap. 3 cita §9.4, §10.1, §10.2 y §11.6.2; dos celdas de costes ganaron afirmación propia
    (`c3-m10-95`, `c3-m10-96`), y la de los transformers se acotó: «el decaimiento con la distancia» queda como
    encuadre del capítulo, sin cita, porque la fuente habla de longitud de camino.
  - Verificadores independientes (subagentes, uno por obra): Shumway 8 respaldadas y 1 con matiz (`c2-m4-07`), Guerrero 2 respaldadas y 2 propias tras una reescritura; aprendizaje
    profundo 4/4 tras acotar `c3-m10-05`. `audita_citas.py` sin hallazgos (3 pendientes, 488 respaldadas, 1661
    literales comprobados); `verifica_todo.py` 12/12. Cambian los caps. 2–6 (filas de lecturas, Guerrero, la tabla
    del M10 del cap. 3) y la bibliografía.
- **Pendientes de 3 a 0, el 2026-12-08 («Sí, ciérralos»); PUBLICADO el mismo día («Sí, publica»: `main` `b52483e` · gh-pages `ac92b82`; caps. 2–4 e índice idénticos en vivo; `_local/` copiado a la copia principal, `audita_citas.py` OK allí):** los tres del KPSS (`c2-m6-05`,
  `c4-m3-62`, `c4-m3-69`) se citan a la exposición de Lütkepohl (2004, §2.7.4), capítulo 2 de Lütkepohl y Krätzig
  (eds.), *Applied Time Series Econometrics* (obra 33, DOI 10.1017/cbo9780511606885.003). Fuente secundaria: el
  artículo de 1992 sigue sin leerse. El PDF lo entregó Javier (bajado de una página de la Universitas Jambi; copia
  casi seguro no autorizada, solo en `_local/`). El verificador independiente respaldó las dos del cap. 4 y puso un
  matiz en la del cap. 2, que era un error: decía «la varianza del componente de caminata», que crece con $t$; lo
  que se contrasta es la varianza de sus innovaciones. Reescrita, respaldada. `audita_citas.py`: 0 pendientes en
  el sitio; `verifica_todo.py` 12/12.
- **Relectura completa del capítulo, el 2026-12-08:**
  - Antes de la relectura, la procedencia de la TRM quedó citada en el M4 (`c6-m4-61`, `784e5dc`).
  - Dos pares de contexto limpio hallaron 24 problemas (0 altos, 8 medios, 16 bajos), triados en
    `diagnostico/cap6/relectura_2026-12-08.md` (`bf5728c`).
  - Con «Medios y bajos» se aplicaron los 24 (`7d2aa76`, `42a6342`, `45013cc`, `c2f4ed1`). Los cambios de fondo:
    - el bloque final del M6, con pronóstico recursivo;
    - el 1.86 del M1, separado del horizonte;
    - la simulación de Diebold–Mariano;
    - la lectura de la cobertura y de la cola de la TRM en el M9.
  - Las decisiones A1, B5, B13 y B15 se tomaron por defecto; están en ese informe.
  - Un verificador independiente hizo dos pasadas. `verifica_todo.py` da 12/12. **PUBLICADO el mismo día** («Sí, publica»):
    `main` `8984ff8` · gh-pages `e1c4dd7`. El cap. 6 en vivo es idéntico al local; la copia principal está al día y
    `_local/` copiado (`audita_citas.py` OK allí).
- **Siguen abiertos, dependen de Javier:** los textos de la §7.5; la copia de `_local/` fuera del equipo (sin destino de Time Machine).
