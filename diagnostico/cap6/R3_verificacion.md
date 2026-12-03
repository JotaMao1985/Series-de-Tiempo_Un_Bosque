# Capítulo 6 · R3 (estructura) · verificación independiente

Fecha: 2026-12-02 y 03. Objeto: el diff sin commit sobre `HEAD` (`72f968e`) en `ensamblado/cap6/*`, `ensamblado/ensambla_cap6.py`,
`precalculo/genera_cap6.R`, `precalculo/salidas/cap6_*` y `Htmls_Series/capitulo-6-pronostico-evaluacion.html`, frente a
`PLAN_Mejora_Cap6.md` §3 D5, D7, D8, D9 y §4 T3.1–T3.2, con `diagnostico/cap6/lector_estudiante.md` como especificación.
Lo revisé sin leer `R3_cambios.md` ni ningún `r3_*`. No edité ningún archivo versionado. Servidor HTTP en 127.0.0.1:8766 y
Chrome sin ventana en 9280; los dos quedaron cerrados (comprobado con `lsof` y `pgrep`).

## Lo que corrí

| Guion / orden | Salida | Resultado |
|---|---|---|
| `python3 precalculo/verifica_todo.py` | `comprobaciones/vR3_verifica_todo.out` | 12 verificadores en verde, incluidos «capítulos 4, 5 y 6 reproducibles» y Tailwind al día |
| `MPLBACKEND=Agg python3 precalculo/verifica_bloques_cap6.py --html …` (con red) | `vR3_bloques.out` | 14 bloques R y 11 Python; **507/507** cifras, 169/169 marcas `#>`, 0 avisos de convergencia |
| `python3 precalculo/audita_posicion_correcta.py` | `vR3_audita_posicion.out` | 17 quizzes, ninguno concentra las correctas |
| `python3 -I diagnostico/cap5/comprobaciones/r3_minutos.py <cap6>` | `vR3_minutos.out` | declarado = medido en los 12 módulos (abierto/declarado 0,97–1,04; total 147 / 147,2) |
| `Rscript comprobaciones/vR3_cifras.R` (código propio, no usa `genera_cap6.R`) | `vR3_cifras.out` | todas las cifras nuevas de MASE, TRM, Nilo, colas y media/mediana reproducen (detalle abajo) |
| `Rscript comprobaciones/vR3_condicion_h.R` | `vR3_condicion_h.out` | MASE del naïve estacional por horizonte en los 61 orígenes: refuta una frase del M5 (hallazgo M1) |
| `python3 -I comprobaciones/vR3_json.py` | `vR3_json.out` | orden del Nilo, cortes del M1, coberturas, sesgo, orígenes en conflicto del M3 |
| `python3 -I comprobaciones/vR3_cierres.py` | `vR3_cierres.out` | última frase y remisiones «Módulo N» de cada módulo |
| `node comprobaciones/vR3_revisa.js http://127.0.0.1:8766/…` | `vR3_revisa.out` | 1200 y 375 px, paneles abiertos: 0 `.katex-error`, 0 `$` sueltos, 0 `\text` roto (tabulador o «ext» pegado en la anotación TeX y en lo visible), 0 px de desborde, 14 simuladores; consola: solo el 404 de `favicon.ico`; `tres-casos` con MASE en las tres series |
| `git status` / `git diff --stat` | — | solo cambia el HTML del cap. 6 en `Htmls_Series/`; caps. 1–5 idénticos a `HEAD`; las autoevaluaciones (`AUTOEVALUACIONES['auditoria']` y `['cap6']`) sin cambios |

### Cifras recalculadas (lente 1)

- **M5, AirPassengers.** $Q_{12}$ = 23.0167 / 28.5741 / 30.45 con 72 / 120 / 132 meses (prosa: 23.02, 28.57, 30.45 ✓).
  Naïve estacional sobre 1959–1960: MASE 2.4935 ✓; por años, **1.6565** (h 1–12) y **3.3305** (h 13–24) ✓; los dos años
  repiten 1958 (comprobado), así que «el segundo repite 1958 dos años después» ✓ y «un 66 % más» ✓.
  `accuracy(fc, te)` 2.4935, con `as.numeric()` 3.2153, con `d = 1, D = 0` **3.2153** ✓ (forecast 9.0.2).
- **M10, TRM.** 138 filas, 2015-01 a 2026-06; $T_0 = 90$ es 2022-06; 37 orígenes completos ✓. $Q_1$ = **82.9657**,
  $Q_{12}$ = 258.4537, razón 3.115 («unas tres veces» ✓). Naïve: MAE 303.19, RMSE 379.30, **MASE 3.6544**; por horizonte
  1.3313 … 4.9963 («de 1.33 a 5.00» ✓). Los seis MASE de la tabla son MAE/$Q_1$ al cuarto decimal (3.654, 3.702, 4.101,
  4.270, 5.417, 8.663 ✓); los viejos eran MAE/$Q_{12}$.
- **M10, Nilo.** $Q_1$ con 60 años = 148.3898 ✓; $T_0 = 60$ es 1930 ✓; 36 orígenes con $h = 5$ ✓. La deriva es la última en
  RMSE, MAE, MASE y Winkler sobre los 36 orígenes: «la partición única corona al peor» ✓.
- **M9.** Curtosis 5.0532 y asimetría 0.7560 de los residuales del ARIMA(0,1,0) de la TRM ✓. Coberturas al 95 %: ETS 94.26,
  STL 93.58, `auto.arima` 92.08, SARIMA 98.36 ✓. Sesgo relativo de la deriva = 5.6648/80.7855 = +0.07 ✓.
- **M3.** `set.seed(2026)` y la rejilla dan 1.655 / 1.655 / 1.005 / 1.003 ✓; el Python da 1.645 y 1.000 (bloque verificado) ✓.
  Los 10 orígenes en conflicto: 7 entre 1955-01 y 1956-05 y 3 entre 1959-03 y 1959-05 ✓; la tabla trae los cuatro primeros ✓.
- **M1/M7.** RMSE fuera de muestra del simulador entre 6.84 y 31.96 («6.8 a 32.0» ✓); 18.92 sobre 61 orígenes ✓;
  8.84 / 43.18 / 4.89 ✓. **M6:** los tres tramos (1949-01–1956-12, 1957-01–1958-12, 1959-01–1960-12) salen del JSON y el
  generador reajusta con entrenamiento + validación antes de la prueba ✓; el 43.18 del *airline* es el mismo del M1 ✓.
- **M7/M8.** `tsCV` con `initial = 72`: 60 filas completas, 18.9422 / 18.7674 ✓. Segundos: 125.82 / 0.48 → «unas 262 veces» ✓.

### Remisiones nuevas comprobadas en su destino

Cap. 5 M11 trae el ETS (13 menciones) y el M10 el STL ✓; cap. 4 M7 es «Dentro de auto.arima» ✓; cap. 4 l. 5581 advierte que
los intervalos «tienden a quedar demasiado estrechos» por la estimación y la elección del modelo ✓; la TRM es la misma
copia en los caps. 2–5 ✓ y el cap. 5 dice que no tiene estacionalidad (l. 6071–6074) ✓; FPP3 es el primer texto de las
Lecturas del M12 y su 5.9 trata el Winkler ✓; los $e_{T+h}$ están en el M1 ✓; las etapas 1–5 del ciclo coinciden con los
módulos que les atribuye la intro del M7 ✓. Cada módulo del M1 al M9 cierra con una frase que nombra el siguiente, y el M10
nombra el M11 y el M12 ✓ (excepción en Baja 1).

## Hallazgos

### Alta

Ninguno. No encontré una cifra falsa, una remisión a un módulo equivocado ni un fallo de render.

### Media

**M1 · El M5 dice que a horizontes largos «también la referencia» se equivoca más, y para la escala estacional es falso.**
`ensamblado/cap6/templates_4_6.html` l. 251–252: «solo vale con dos condiciones: que se pronostique a un paso ($h = 1$),
porque a horizontes más largos cualquier método, también la referencia, se equivoca más». Con $m = 12$ el naïve estacional
pronostica lo mismo de $h = 1$ a $h = 12$ ($y_{T+h-12}$), que es justo el pronóstico que mide $Q$. Medido sobre los 61
orígenes de AirPassengers con la $Q$ del primer origen, su MASE por horizonte es plano: **1.660, 1.667, 1.645, … 1.711,
1.677** (`vR3_condicion_h.out`); el del naïve simple sí crece (1.46 → 3.60). El propio M5, cuatro párrafos después (l. 305),
dice que el primer año «es el mismo tipo de pronóstico que mide $Q$», y el 1.6565 de ese año se explica por la segunda
condición, no por el horizonte. Así que la condición 1 es, para una escala estacional, $h \le m$, no $h = 1$; con $m = 1$
coinciden. El error se arrastra a la fila del M5 del resumen (`templates_10_12.html` l. 363: «el $1$ solo es frontera a un
paso», que además omite la segunda condición). Estado: abierto. Propuesta: «que el horizonte no pase del de la referencia
($h \le m$; $h = 1$ con $m = 1$), porque más allá cualquier método, también la referencia, se equivoca más»; y en el
resumen, «el $1$ solo es frontera dentro del horizonte de la referencia y si la prueba no es más difícil que el
entrenamiento».

**M2 · La escala de la TRM contradice el texto aprobado de D5.** `PLAN_Mejora_Cap6.md` l. 112–113 (aprobado el 1 dic):
«la escala se declara una vez (naïve estacional en el primer entrenamiento, para las series mensuales)». La R3 aplica
$m = 1$ a la TRM, que es mensual (`genera_cap6.R` l. 951–953 y 970–982; M5 l. 264–266; M10). Es la elección defendible
—la TRM no tiene estación, y el M5 ahora lo declara con una sola regla aplicada igual en M4, M5, M7, M8, M10, la tabla,
el simulador `tres-casos` (que dice la escala de cada serie) y el quiz—, pero cambia el criterio que Javier aprobó y
multiplica por 3.1 seis cifras ya publicadas. Estado: abierto, pide decisión. Propuesta: que Javier lo confirme y que
el registro de la ronda anote el cambio de regla frente a D5 (también frente a la R1, que dejó el naïve estacional).

**M3 · El capítulo remite a la portada para las fechas, y el calendario de la portada está vencido.**
`templates_10_12.html` l. 612: «las fechas de cada semestre, en esa guía y en la portada del curso». La portada
(`Htmls_Series/index.html` l. 538–554) solo tiene el calendario 2026-II, con el comentario de que «al terminar la semana 16
(sábado 21 de noviembre) sobra y se retira»; hoy es 3 de diciembre. Mientras siga, el estudiante encuentra fechas pasadas;
cuando se retire, la remisión apunta a nada. La guía también trae solo las de 2026-II (l. 3069–3096). Estado: abierto.
Propuesta: «las fechas, en la guía del proyecto del semestre en curso», sin nombrar la portada; o dejar la portada solo si
se acuerda que cada semestre llevará allí su calendario.

**M4 · El M9 confirma «en efecto» la advertencia del cap. 4 mirando solo el nivel del 95 %.**
`templates_7_9.html` l. 603–607: «Tres de los cuatro modelos quedan, en efecto, algo por debajo del $95\,\%$». Al $80\,\%$
los cuatro cubren *de más* (ETS 82.5, STL 81.1, `auto.arima` 82.7, SARIMA 91.7; `vR3_json.out`), lo contrario de «demasiado
estrechos», y diferencias de 1 a 3 puntos sobre 61 orígenes solapados no se distinguen del azar. La frase siguiente
(«cuánto falla en una serie concreta solo lo dice la cobertura medida») es buena, pero «en efecto» elige el nivel que
confirma. Estado: abierto. Propuesta: «Al $95\,\%$ tres de los cuatro quedan algo por debajo […]; al $80\,\%$ los cuatro
se pasan. La advertencia dice hacia dónde suele fallar; en esta serie no hay un sentido claro, y solo la cobertura medida
lo dice.»

### Baja

1. **El M11 no cierra apuntando al M12** (`templates_10_12.html` l. 456 en adelante): termina en «Lo que sí conviene
   delegar» y el bloque; `vR3_cierres.out` no encuentra ninguna remisión en su prosa. D7 pide que cada módulo cierre
   apuntando al siguiente. Propuesta: una frase final que lleve la lista al proyecto del M12.
2. **El simulador trasladado parte el caso del Nilo.** Queda entre el párrafo del Winkler del Nilo y el aviso «Qué habría
   pasado si se hubiera decidido con una partición», que es del Nilo, seguido del bloque que empieza por «Caso 3»
   (`vR3_revisa.out`, «orden M10»). La intro del M10 (l. 24) lo anuncia como «el simulador del final», y no es lo último.
   La intro del simulador («Los tres casos, juntos…», l. 195) es coherente en sí. Propuesta: moverlo después del bloque,
   justo antes de «Resumen del capítulo».
3. **Restos de «corte».** El quiz conserva «en los once cortes medidos» (`chapter.js` l. 1503) y el `aria-label` estático
   del lienzo del M1 dice «el corte de entrenamiento» (`templates_1_3.html` l. 76; el JS lo sustituye al dibujar). El M1
   ahora dice «origen». Propuesta: «orígenes» en la retro (no es una cifra: si el quiz no se toca en esta ronda, anotarlo
   para la R5) y en el `aria-label`.
4. **El M2 y el M3 dicen lo mismo seguidos.** Cierre del M2 (l. 425): «muestra que no premian el mismo pronóstico»;
   apertura del M3 (l. 447): «muestra que elegir entre ellos es elegir qué pronóstico gana». Propuesta: quitar la segunda
   mitad de una de las dos.
5. **Dos filas del resumen sin sujeto** (`templates_10_12.html` l. 362–363): «Empuja el pronóstico hacia abajo…» y «Divide
   el MAE…» no nombran el MAPE ni el MASE; la columna «Dónde queda» solo da el módulo. Propuesta: «El MAPE empuja…», «El
   MASE divide…».
6. **Se perdió del capítulo la mención del proyecto conjunto con Estadística Espacial.** El *tip-box* del M12 la quitó;
   sigue en la guía (l. 3055 y su módulo 8), a la que el capítulo enlaza, así que la información no se pierde, solo el
   aviso. Si la opción sigue vigente para otras cohortes, una frase sin fecha la conserva.
7. **Sin cambio, para la §9:** el M11 conserva la historia del material («se escribieron a mano $22$ cifras … $11$ estaban
   mal») y el M12 «Con esto termina el material. El siguiente paso es el proyecto»; ninguna de las dos depende del
   semestre, así que no las cuento contra D8, pero el lector las había señalado (§2 M11–M12, recomendación 7).

## Lo que no pude refutar

Las cifras nuevas (todas recalculadas con código propio), las remisiones nuevas, los minutos (iguales a lo medido), el
render (0 errores en las dos anchuras), la reproducibilidad del ensamblado, los bloques (507/507), la intactitud de los
caps. 1–5 y del quiz, y la ausencia de fechas, semanas y «2026-II» en presente en el capítulo (búsquedas de «semana»,
«2026-II», «Corte III», «noviembre», «syllabus», «sílabo»: 0 en prosa). La regla de la escala del M5 se aplica igual en
todos los sitios donde aparece un MASE (M1, M2, M4, M5, M7, M8, M10, simulador `tres-casos`, ejercicios del M12 y quiz),
salvo el reparo de fondo de M1 y la discrepancia con el plan de M2.

## Después de la revisión: frente a `R3_cambios.md`

Leído solo al terminar lo anterior. La ronda ya declara la escala de la TRM como «decisión que conviene mirar primero»
(l. 37–46 y 241), así que M2 no es una omisión del registro sino la misma decisión pendiente vista desde el plan; la
mantengo en Media porque contradice el texto aprobado de D5. Sobre el simulador, el registro dice que «pasa tras los tres
casos» (l. 15): pasa tras el texto del caso 3, pero antes de su aviso y de su bloque (Baja 2). La salida de la opción con
Estadística Espacial está razonada como propia de 2026-II (l. 123), lo que deja la Baja 6 en una comprobación con Javier.
Ninguno de M1, M3 y M4 aparece en el registro.
