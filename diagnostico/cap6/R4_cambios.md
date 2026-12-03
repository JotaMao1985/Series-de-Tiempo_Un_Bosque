# Capítulo 6 · ronda R4 «fuentes» · cambios

Fecha: 2026-12-03. Redactor único de la ronda: subagente redactor R4 (Opus 5.5), con seis lectores (subagentes de solo
lectura, uno por grupo de módulos: A = pie, JSON de datos y M1–M2; B = M3–M4; C = M5–M6; D = M7–M8 y el ciclo; E = M9 y
el cuerpo del M10; F = resumen del M10, M11 y M12 con las Lecturas) que propusieron marcas y citas; todo lo que hay en el
repo lo escribió el redactor. Sin commits ni push. Parte del commit `f433a99` (tras la R3), en el que el capítulo no
tenía ninguna cita marcada. Decisión D10 de `PLAN_Mejora_Cap6.md` (tareas T4.1–T4.2), hecha **con los textos que hay en
disco** («Sí, con lo que hay»): **ninguna obra nueva en la biblioteca**; sí cinco ayudas de forecast nuevas en la caché.

> **Estado tras los verificadores (2026-12-03).** Los dos verificadores independientes firmaron 225 de 231 entradas
> (`R4_verificacion_A.md`, 114 de 117; `R4_verificacion_B.md`, 111 de 114); la sesión maestra decidió las correcciones
> (sección «Correcciones tras los verificadores», al final). Tras ellas hay **230 entradas, 213 firmadas** y 17 por
> firmar (`comprobaciones/r4_por_firmar.txt`); `audita_citas.py` falla solo con 5 F08, los de las citables de esa lista.
> Las cifras de «Resultado» son las de la redacción; las tablas de recuentos, la fila por afirmación y los cambios de
> prosa son las de hoy.

## Resultado

- **231 afirmaciones marcadas y registradas** en la redacción (había 0; hoy 230, con c6-m1-24 fundida en c6-m1-25): **48 `respaldada`**, **68 `con-matiz`**, **114 `propia`**,
  **1 `pendiente`**. Las 116 citables llevan cita visible.
- **129 citas visibles**: 95 de FPP3, 19 de la ayuda de forecast (`dm.test`, `tsCV`, `accuracy.forecast`, `BoxCox`,
  `forecast.Arima`, `naive`…), 6 de Cryer y Chan (2008), 5 de Hyndman y Khandakar (2008), 3 de la ayuda de R (`?Nile`…)
  y 1 de Hamilton (1994). Shumway y Stoffer no se cita a la vista (solo hay la 3.ª edición): es fuente adicional del
  registro en 3 citas literales. **Diebold y Mariano (1995), Harvey, Leybourne y Newbold (1997) y Hyndman y Koehler
  (2006) no se citan a la vista** (sin texto): lo que el capítulo dice de ellos se apoya en FPP3 §5.8/§5.12 y en las
  ayudas de `dm.test` y `accuracy.forecast`.
- **241 citas literales** en el registro, todas copiadas de la caché por los lectores y comprobadas dos veces antes de
  escribir (`r4_comprueba_propuesta.py` de cada lector, y de las seis juntas, y `r4_registro.py`, con las funciones
  F04–F07 y F11 del auditor), y una tercera por el auditor (1624 con las de los caps. 1 a 5). Ningún literal en git:
  `r4_sin_literales.py` busca los 240 de cuatro o más palabras en 97 archivos (0) y `sin_literales_diagnostico.py`
  da 0 en 407.
- **56 cambios de prosa** (53 en las plantillas, por `r4_marca.py`: 47 de los lectores y 6 del redactor; y 3 en el
  texto del ciclo del M7, a mano en `ETAPAS_CICLO` de `ensambla_cap6.py`), todos porque la fuente leída decía otra
  cosa o no la decía, o porque al ejecutarla en R la frase resultó falsa (lista abajo). Dos son comentarios de bloques
  de código («estos cuatro metodos no tienen nada que estimar»; «No hay equivalente de tsCV»). **Ninguna cifra nueva**
  en la prosa. Ningún gráfico, simulador, dato, título, numeración ni código ejecutable tocado; `chapter.js` sin diff.
  El verificador de bloques da 509 de 509 (los bloques no cambian salvo dos comentarios).
- **Del inventario del diagnóstico (273 filas):** 174 quedan registradas (**97 de prioridad alta**, 65 de media, 12 de
  baja), 88 siguen sin marcar con su porqué (16 de alta, 36 de media, 36 de baja) y 11 salen (8 de alta, 3 de media:
  la frase ya no existe tras R1–R3). 70 afirmaciones son nuevas (texto de R1–R3, el resumen que la R3 llevó al final
  del M10, o que esta ronda separó). El inventario rehecho tiene 332 filas.
  **Las 121 de prioridad alta están resueltas**: 97 registradas, 8 fuera y 16 sin marcar por un motivo de sitio, no
  de fuente: 7 viven en el taller del M11 (su lista de verificación, su aviso y su quiz) y 2 en el quiz y el E2 del
  M12, que rehace la R5; 3 en el ciclo que genera el ensamblador (la de la etapa 4, corregida a mano); 3 son
  comentarios de bloques de código (comprobados ejecutando) y 1 es el JSON de datos (la procedencia de la TRM). **La media no queda cerrada entera**
  (36 sin marcar: comentarios de código, cadenas JS del quiz, del taller y de los simuladores, JSON de datos, pie,
  ciclo y remisiones internas), como en los caps. 4 y 5.
- **Las filas que repetían una afirmación de los caps. 1–5** se resolvieron con su propia entrada c6 (el literal se
  volvió a copiar y comprobar contra la caché) o, si viven en código, quiz o ciclo, sin marcar; 31 entradas nombran en
  su nota el id del capítulo anterior que reutilizan.
- **Decisiones D10 aplicadas**:
  - **La regla de la métrica «por el costo del error»** (MAE si el daño es lineal, RMSE si crece más que linealmente):
    no está en la caché. `c6-m3-12` queda `propia` y la prosa la rotula «Como criterio de este curso»; las celdas de
    costo de la tabla del M5 (`c6-m5-12`, `c6-m5-70`, `c6-m5-14`) la repiten como `propia`. Lo que sí dice FPP3 §5.8
    (el MAE lleva a la mediana, el RMSE a la media) se cita a FPP3; lo más cercano a la regla en la caché —que evaluar
    un pronóstico exige una función de pérdida— es Hamilton (p. 72), citado `con-matiz` solo en `c6-m3-11`.
  - **La tesis del M6 sobre la fuga** (la validación aleatoria promete de más cuando el bloque de prueba cae en niveles
    que el modelo no vio): `propia`, con los cinco montajes en R reproducidos por el lector C; FPP3 §5.10 se cita por la
    validación de origen móvil y la partición temporal. Fuera «la forma más habitual», «mucho más común» y «la solución
    estándar» (ninguna fuente lo mide), y «Una afirmación frecuente…» pasa a «Se plantea que…». El sílabo no se cita.
  - **El Nilo**: `?Nile` (`rcoreteam2026r`, §Description) solo en la presentación de la serie (`c6-m10-60`, `con-matiz`:
    la ayuda dice «cerca de 1898»; el 1899 es la observación que eligió el cap. 4) y en la nota «Una sola escala» del
    M5 (`c6-m5-71`). Ni Cobb ni Durbin y Koopman como cita visible.
  - **Diebold–Mariano, Harvey et al., Hyndman y Koehler**: ninguna entrada los cita. La corrección de Harvey et al., `h`,
    `power` y los dos estimadores de varianza se apoyan en la ayuda de `dm.test` (§Details); lo que la ayuda no dice
    (el aviso de varianza no positiva, que recalcula con `h = 1`; que con $d_i \equiv 0$ también Bartlett falla) es
    `propia` comprobada ejecutando. El M5 dice «Según Hyndman y Athanasopoulos (2021, §5.8), Hyndman y Koehler (2006)
    propusieron…»: la cita es a FPP3, que lo afirma.
  - **Las Lecturas del M12** (`c6-m12-70` a `c6-m12-74`): FPP3 con sus cuatro secciones comprobadas en `toolbox.txt`;
    Hyndman y Koehler, «el que recomienda no usar el sMAPE» (antes «argumenta contra el MAPE»), con FPP3 §5.8 y §5.12;
    Diebold y Mariano sin el «(3)» que la ayuda no da, con el §References de `dm.test`; Harvey et al., «cuya prueba
    modificada es la que aplica `dm.test`» (antes «corrección de muestra pequeña»), con su §Details; Shumway y Stoffer,
    `pendiente` (`c6-m12-74`: la 4.ª no se puede leer; la prosa ya decía la numeración de la 3.ª como tal).
  - **Winkler (1972)**: el puntaje se cita a FPP3 §5.9; la prosa no nombra el artículo. **El taller del M11, E1–E3 y el
    quiz**: sin marcar, «se rehace en la R5»; lo falso que vieron los lectores va a «Lo que no cierra». Lo que el M11
    expositivo decía de los asistentes de IA («escriben código razonable», «rápido y fiable», «falla donde falla un
    estudiante con prisa») se retiró; queda la regla del curso (lo que se delega se verifica ejecutando), `propia`.
- **Errores de fondo hallados al contrastar con R o con la fuente** (cada uno con su guion en `r4_software/`): la
  fórmula $\sigma^2(1+k/n)$ del M1 presentada como general (Cryer y Chan, pp. 203–204, dan un término que depende del
  diseño y del plazo; queda como aproximación con su condición, `con-matiz`); el recuadro del AICc («hace exactamente
  esta corrección», «anidados o no»); «los métodos de referencia no tienen parámetros» (la media y la deriva estiman
  uno, FPP3 §5.3; también en el cierre del M1, en un comentario de Python y en el ciclo); «$Q$ puede acercarse a cero»
  (se anula: una serie casi periódica da $Q = 0.001$); «ningún parámetro» del SARIMA$(0,1,0)(0,1,0)_{12}$ (estima
  $\sigma^2$); «por encima de cualquier valor anterior» en el M6 (solo 3 de los 6 meses superan a todo el bloque
  anterior); «el peor calibrado» en el M9 y el M10 (lo es de los cuatro modelos: la media cubre menos); «sale caro»
  (el Winkler de `auto.arima` es el segundo mejor de ocho); «busca entre decenas de modelos» (la búsqueda por pasos
  prueba entre 11 y 17 por origen en la TRM); «su error no depende de lo lejos que mire» del naïve estacional (solo
  dentro del primer año, FPP3 tabla 5.2); «hay sesgo» en la vuelta de la etapa 4 del ciclo (el patrón aparece también
  sin sesgo con errores no normales).
- **Armazón:** la sección 0 de `ensambla_cap6.py` ya no retira el CSS de las citas ni teclea el pie: el capítulo 6 los
  hereda del 5 y `genera_referencias.genera()` corre al final del ensamblado (sección 7b nueva, con sus
  comprobaciones, como la 9b de `ensambla_cap5.py`). La sección 0 comprueba que el 5 sigue trayendo el CSS y los
  marcadores del pie, y la sección 7 que ninguna marca de otro capítulo llega al 6. **Los caps. 1–5 no cambian**
  (`git diff --stat Htmls_Series/` solo el 6; `comprueba_ensamblados.py`: los caps. 4, 5 y 6 se reensamblan idénticos
  dos veces). Listas de fuentes al final de los once módulos que citan (todos menos el M11) y la del capítulo tras la
  nota de Lecturas del M12; el pie sale de la bibliografía básica del curso (FPP3, Shumway y Stoffer, Box et al.,
  Brockwell y Davis), como en los caps. 2–5.
- **Obras**: ninguna alta (Winkler 1972, Durbin y Koopman 2001: sin texto, sin alta). **Instantáneas nuevas**
  (`bibliografia/instantaneas.yml`, por `extrae_fuente.py --doc`, R 4.6.0 · forecast 9.0.2): las ayudas de `dm.test`,
  `tsCV`, `accuracy.forecast` (el tema `accuracy` a secas es una página de reexportación sin contenido: se extrajo y se
  retiró), `meanf` y `BoxCox`. La documentación de scikit-learn y statsmodels no se leyó de la web: lo que el capítulo
  dice de ellos es `propia` comprobada ejecutando (scikit-learn 1.7.2, statsmodels 0.14.6).
  `bibliografia/uso_fuentes.json` se regeneró con `audita_citas.py --uso` (lo exige `verifica_todo.py`).
- **Minutos**: con las citas, abierto/declarado entre 0.97 (M6) y 1.08 (M1); ningún módulo pasa de 3 min sobre lo
  declarado (el que más, el M12: 17.1 frente a 16). `courseData` no se tocó (`r4_minutos.out`).

### Por módulo (hoy)

| módulo | afirmaciones | respaldada | con-matiz | propia | pendiente | citas visibles |
|---|---:|---:|---:|---:|---:|---:|
| M1 | 29 | 8 | 14 | 7 | 0 | 25 |
| M2 | 15 | 7 | 5 | 3 | 0 | 14 |
| M3 | 14 | 4 | 4 | 6 | 0 | 10 |
| M4 | 18 | 5 | 6 | 7 | 0 | 12 |
| M5 | 24 | 7 | 6 | 11 | 0 | 14 |
| M6 | 16 | 1 | 3 | 12 | 0 | 4 |
| M7 | 18 | 0 | 8 | 10 | 0 | 8 |
| M8 | 22 | 0 | 7 | 15 | 0 | 7 |
| M9 | 22 | 5 | 1 | 16 | 0 | 6 |
| M10 | 37 | 7 | 10 | 20 | 0 | 17 |
| M11 | 3 | 0 | 0 | 3 | 0 | 0 |
| M12 | 12 | 4 | 3 | 4 | 1 | 12 |
| **total** | **230** | **48** | **67** | **114** | **1** | **129** |

### Citas visibles por obra (hoy)

| obra | citas visibles | citas literales en el registro |
|---|---:|---:|
| FPP3 | 94 | 167 |
| ayuda de forecast | 19 | 41 |
| Cryer y Chan (2008) | 7 | 16 |
| Hyndman y Khandakar (2008) | 5 | 7 |
| ayuda de R | 3 | 4 |
| Shumway y Stoffer 3.ª | 0 | 3 |
| Hamilton (1994) | 1 | 1 |
| **total** | **129** | **239** |

## Cómo se hizo (y cómo se rehace)

Guiones en `diagnostico/cap6/comprobaciones/`, copiados de los del cap. 5 y adaptados (los del cap. 5 no se
tocaron), reejecutables, en este orden:

| guion | qué hace |
|---|---|
| `bibliografia/_local/herramientas/cap6/brief_lectores.md` (fuera de git) | el encargo común de los seis lectores, con las decisiones D10 |
| `r4_comprueba_propuesta.py` | el comprobador que usaron los lectores sobre su JSON antes de entregarlo (las seis propuestas juntas: OK, 231 entradas, 0 fallos, 0 avisos) |
| `bibliografia/_local/herramientas/cap6/r4_reune.py` (fuera de git: lleva literales) | reúne las propuestas (`propuestas/prop_[A-F].json`), aplica las decisiones del redactor (dos comentarios de código, tres frases que decían más que los números o que la fuente, el paréntesis que repetía la cita del Winkler, los motivos de las filas del ciclo, las rutas de las comprobaciones) y escribe `r4_entradas.json` (fuera de git) y `r4_marcas.json` (en git, sin literales) |
| `r4_lib.py` | la notación de las marcas (la de los caps. 4 y 5), la sustitución que exige que cada texto aparezca exactamente una vez en el conjunto de las cuatro plantillas, y `comprueba_fuente()` |
| `r4_marca.py` | parte de las cuatro plantillas de `ensamblado/cap6/` **en el commit `f433a99`**, aplica los 53 cambios de prosa y las 231 piezas de marca, pone la lista de fuentes al final de cada módulo que cita y la del capítulo tras la nota de Lecturas del M12, y llama a `genera_referencias.genera()`. `--comprobar` no escribe |
| a mano: `ETAPAS_CICLO` y la frase del ciclo en `ensamblado/ensambla_cap6.py` | los tres cambios del texto del ciclo, que no vive en las plantillas; y las secciones 0, 7 y 7b |
| `python3 ensamblado/ensambla_cap6.py` (desde `ensamblado/`) | ensambla el capítulo |
| `r4_registro.py` | escribe `cap6.yml` (huella y palabras) y `_local/citas/cap6.yml` (literales) desde `r4_entradas.json`; antes comprueba cada cita contra la caché. Si algo no está, no escribe. Conserva los `verificado_por` mientras no cambie lo firmado |
| `r4_inventario.py` | rehace el inventario contra el texto de hoy, con la columna `r4`; sustituye por «[…]» un tramo de diez palabras que coincide con la caché (la referencia de Hyndman y Koehler tal como la lista FPP3, en dos filas de las Lecturas) |
| `r4_software/lector[A-F]/` | los guiones de R y Python con que los lectores comprobaron ejecutando (R 4.6.0, forecast 9.0.2; statsmodels 0.14.6, scikit-learn 1.7.2) lo que el capítulo dice del software y las cifras de las `propia`, con sus salidas `.out` (rutas absolutas quitadas al copiarlos; sin los `.rds` intermedios del lector D, que regeneran `d_dm.R` y `d_auto.R`). El redactor no los reejecutó |
| `r4_sin_literales.py` | busca los literales en los archivos de la ronda que van a git |
| `r4_resumen.py` | saca del registro las tablas de este documento |
| `r4_revisa.js`, `r4_capturas.js` | revisión por HTTP de los doce módulos a 1200 y 375 px, y capturas de cuatro sitios con citas nuevas (fuera de git) |
| `r4_firmas.py` | pone en `cap6.yml` las firmas de `v4_firmas_A.txt` (M1–M6) y `v4_firmas_B.txt` (M7–M12), una vez cada una (`r4_firmas_puestas.txt`); `r4_registro.py` las conserva mientras no cambie lo firmado |
| `r4_ediciones_maestra.py` | las correcciones tras los verificadores, sobre `r4_entradas.json` y `r4_marcas.json`; va entre `r4_reune.py` y `r4_marca.py`, y lee de los datos las cifras nuevas |
| `r4_por_firmar.txt` | los ids sin firma tras las correcciones, por lote |

Las citas literales viven en `bibliografia/_local/citas/cap6.yml` y en `bibliografia/_local/herramientas/cap6/`
(propuestas, `r4_entradas.json`, el encargo de los lectores, sus guiones originales): **no están en git y no se
regeneran desde nada que esté en git**.

## Una fila por afirmación

| id | tipo | veredicto | afirmación | fuentes (la visible, en negrita) |
|---|---|---|---|---|
| c6-m1-01 | resultado | respaldada | El intervalo de pronóstico de un ARIMA a h pasos se obtiene a partir de los pesos ψ: la varianza del error es σ² por la suma de los cuadrados de los h primeros pesos. | **Cryer y Chan (2008), p. 202**; Cryer y Chan (2008), p. 204 |
| c6-m1-02 | definicion | respaldada | El residual en el instante t es la diferencia entre lo observado y la predicción de un paso del modelo, cuyos coeficientes se estimaron usando toda la muestra, incluido y_t. | **FPP3, §5.3** |
| c6-m1-03 | definicion | con-matiz | El error de pronóstico a horizonte h es lo observado menos lo pronosticado, con una observación que no participó ni en la estimación de los coeficientes ni en la elección del modelo. | **FPP3, §5.8** |
| c6-m1-04 | regla | respaldada | Los residuales miden el ajuste a datos que el modelo ya vio, y el error de pronóstico mide la capacidad de anticipar datos que no vio; la exactitud del pronóstico solo se determina con datos nuevos que no se usaron al ajustar. | **FPP3, §5.8** |
| c6-m1-61 | regla | con-matiz | Un modelo con parámetros suficientes puede ajustar el entrenamiento casi a la perfección y aun así pronosticar mal. | **FPP3, §5.8** |
| c6-m1-05 | regla | respaldada | Llamar a accuracy() con solo el modelo devuelve una única fila «Training set», calculada con los residuales; con un conjunto de prueba aparece también la fila «Test set», que mide el pronóstico. | **ayuda de forecast, §Description**; ayuda de forecast, §Arguments |
| c6-m1-06 | regla | respaldada | Presentar las medidas de entrenamiento como si fueran de pronóstico es un error de evaluación, porque el tamaño de los residuales no es una indicación fiable de cuánto fallarán los pronósticos verdaderos. | **FPP3, §5.8** |
| c6-m1-60 | regla | propia | Llamar a accuracy() con el objeto del modelo y sin conjunto de prueba no emite ningún aviso ni mensaje. | — |
| c6-m1-65 | definicion | respaldada | El origen de un pronóstico es el instante hasta el cual el modelo conoce la serie al pronosticar. | **Cryer y Chan (2008), p. 191** |
| c6-m1-07 | resultado | con-matiz | Con pocas observaciones fuera de muestra suele no haber suficientes errores para sacar conclusiones fiables sobre un modelo. | **Hyndman y Khandakar (2008), p. 8** |
| c6-m1-08 | resultado | con-matiz | Si los residuales están autocorrelacionados, el modelo dejó estructura sin capturar y puede mejorarse. | **FPP3, §5.4** |
| c6-m1-10 | regla | respaldada | La pregunta de si el modelo capturó la estructura se responde con los residuales: la autocorrelación que queda, con el ACF de los residuales y la prueba de Ljung–Box, y la normalidad, con la prueba de Shapiro–Wilk. | **FPP3, §5.4**; **ayuda de R, §Description** |
| c6-m1-11 | regla | con-matiz | Para decidir si el modelo es el más simple que captura la estructura se usan criterios de información (AICc, BIC), que penalizan el ajuste por el número de parámetros y solo comparan modelos con el mismo orden de diferenciación. | **FPP3, §9.6**; FPP3, §7.5 |
| c6-m1-12 | regla | respaldada | Para saber si un modelo va a pronosticar bien se miden sus errores de pronóstico con validación cruzada de series de tiempo, también llamada evaluación con origen móvil. | **FPP3, §5.10** |
| c6-m1-13 | regla | con-matiz | Para saber si el intervalo de un pronóstico es fiable se miran los errores de pronóstico frente a las bandas, con la cobertura y el puntaje de Winkler. | **FPP3, §5.9** |
| c6-m1-14 | regla | con-matiz | Comprobar los residuales y minimizar un criterio de información no bastan para saber si un modelo pronosticará bien: eso se mide con los errores de pronóstico. | **FPP3, §5.4**; FPP3, §5.10; FPP3, §7.5 |
| c6-m1-15 | dato | propia | En el capítulo 5 el modelo airline pasaba la prueba de Ljung–Box, era el mínimo de AICc de su familia y aun así quedaba cuarto en la comparación sobre los últimos veinticuatro meses. | — |
| c6-m1-18 | resultado | propia | Con k parámetros estimados por mínimos cuadrados y errores no correlacionados de varianza σ², la media de los residuales al cuadrado es σ²(1 − k/n), menor que σ². | — |
| c6-m1-19 | resultado | con-matiz | La estimación de la varianza (o de la desviación típica residual) que corrige el sesgo divide la suma de cuadrados residual entre n − k, los grados de libertad, y no entre n. | **Cryer y Chan (2008), p. 41** |
| c6-m1-20 | resultado | con-matiz | El error esperado de predecir una observación nueva con un modelo de regresión de k parámetros estimados es, aproximadamente, σ²(1 + k/n) cuando los regresores de la observación nueva se parecen a los de la muestra; el factor exacto depende del diseño y del horizonte. | **Cryer y Chan (2008), p. 203**; Cryer y Chan (2008), p. 204 |
| c6-m1-21 | dato | propia | El cociente (1 + k/n)/(1 − k/n) crece con k y decrece con n, y vale 1.028 con k = 2 y n = 144 (alrededor de un 3 %) y 2 con k = 20 y n = 60. | — |
| c6-m1-22 | dato | propia | La razón del paso 4 es de errores cuadráticos: con k = 2 su raíz es 1.014, mientras que la razón medida entre los dos RMSE de AirPassengers es 1.86. | — |
| c6-m1-62 | resultado | con-matiz | Los residuales subestiman el error de pronóstico, incluso cuando el modelo es correcto. | **FPP3, §5.10** |
| c6-m1-23 | resultado | propia | La fórmula que cuantifica la diferencia entre el error de los residuales y el de una observación nueva solo vale si el modelo es el correcto. | — |
| c6-m1-63 | regla | con-matiz | El error de pronóstico no se corrige con una fórmula: se mide con datos reservados que no se usaron para ajustar. | **FPP3, §5.8** |
| c6-m1-25 | resultado | con-matiz | El término 2k del AIC penaliza el ajuste de los residuales con el número de parámetros estimados, en el mismo sentido que la corrección de los pasos 2 y 3 de la derivación. | **FPP3, §7.5**; Shumway y Stoffer 3.ª, p. 52 |
| c6-m1-26 | regla | con-matiz | El AICc sirve para ordenar modelos de la misma clase ajustados sobre los mismos datos (mismo orden de diferenciación, misma transformación). | **FPP3, §9.10**; **FPP3, §9.6** |
| c6-m1-64 | regla | propia | El AICc no estima cuánto error tendrá el pronóstico a doce meses vista: es un valor de verosimilitud penalizada calculado dentro de la muestra, no un error medido fuera de ella a ese horizonte. | — |
| c6-m1-27 | regla | con-matiz | El AICc no sirve para comparar un ARIMA con un ETS, porque son clases de modelo distintas con la verosimilitud calculada de otra manera, ni con una red neuronal, que no se basa en un modelo estocástico bien definido. | **FPP3, §9.10**; **FPP3, §12.4** |
| c6-m2-01 | regla | respaldada | Los métodos propios se comparan con los métodos simples de referencia para asegurar que los mejoran; si no los mejoran, no merecen considerarse. | **FPP3, §5.2** |
| c6-m2-02 | regla | respaldada | El naïve y el naïve estacional no estiman ningún parámetro, y la media y la deriva estiman uno solo cada una. | **FPP3, §5.3** |
| c6-m2-03 | definicion | respaldada | En el método de la media, todos los pronósticos futuros son iguales al promedio de los datos históricos. | **FPP3, §5.2** |
| c6-m2-04 | definicion | respaldada | En el método naïve, todos los pronósticos son el valor de la última observación. | **FPP3, §5.2** |
| c6-m2-05 | definicion | con-matiz | En el método naïve estacional, cada pronóstico es el último valor observado de la misma estación, es decir, el mismo mes del último año disponible. | **FPP3, §5.2**; ayuda de forecast, §Details |
| c6-m2-06 | definicion | respaldada | En el método de la deriva, el pronóstico es el último valor más h veces la pendiente media de la serie, (y_T − y_1)/(T − 1). | **FPP3, §5.2** |
| c6-m2-07 | resultado | con-matiz | Los cuatro métodos de referencia son casos particulares de un ARIMA: la media, un ARIMA(0,0,0) con constante; el naïve, un ARIMA(0,1,0); la deriva, un ARIMA(0,1,0) con constante; el naïve estacional, un ARIMA(0,0,0)(0,1,0)_m. | **FPP3, §9.5**; **ayuda de forecast, §Details**; ayuda de forecast, §Description |
| c6-m2-60 | resultado | propia | Los pronósticos puntuales de la media, el naïve, la deriva y el naïve estacional coinciden con los del ARIMA correspondiente. | — |
| c6-m2-09 | resultado | con-matiz | Los intervalos del naïve, del naïve estacional y de la media tienen la forma que da la fórmula del capítulo 4: en el naïve todos los pesos ψ valen 1 y el abanico crece como σ√h; en la media los pesos ψ son nulos desde j = 1 y el intervalo no se ensancha con h. | **FPP3, §5.5**; Cryer y Chan (2008), p. 202 |
| c6-m2-61 | resultado | con-matiz | En la media y en la deriva los errores estándar incluyen la incertidumbre de haber estimado su parámetro, de modo que sus intervalos son algo más anchos que los del ARIMA correspondiente; en la deriva el abanico se abre más deprisa que σ√h. | **ayuda de forecast, §Details**; **FPP3, §5.5** |
| c6-m2-12 | resultado | propia | En AirPassengers, que el naïve estacional gane por márgenes grandes indica que la estacionalidad es la estructura que más pesa. | — |
| c6-m2-13 | regla | propia | Comparar un SARIMA con la media en una serie estacional no demuestra nada, porque la media no modela la estacionalidad y se le gana con holgura. | — |
| c6-m2-14 | regla | con-matiz | La referencia honesta es el mejor de los métodos triviales para la serie: el naïve estacional en datos con estación y el naïve en series que se parecen a una caminata aleatoria. | **FPP3, §5.2** |
| c6-m2-15 | regla | respaldada | El MASE usa como escala el error del naïve (si la serie no es estacional) o del naïve estacional (si lo es) sobre el entrenamiento: la escala la fija la estacionalidad, no cuál sea el mejor método simple. | **FPP3, §5.8**; ayuda de forecast, §Details |
| c6-m2-62 | regla | respaldada | El RMSE y el MAE son las dos medidas de error con las unidades de la serie más usadas. | **FPP3, §5.8** |
| c6-m3-01 | definicion | respaldada | El MAE es la media de los errores de pronóstico en valor absoluto y el RMSE es la raíz de la media de los errores al cuadrado. | **FPP3, §5.8** |
| c6-m3-02 | definicion | respaldada | El MAE y el RMSE se llaman dependientes de la escala porque están en las unidades de la serie, y por eso no sirven para comparar entre series de unidades distintas (no se promedia el RMSE de una serie en pasajeros con el de otra en pesos). | **FPP3, §5.8** |
| c6-m3-03 | resultado | propia | Que el RMSE dé más peso a los errores grandes es cierto, pero el capítulo lo presenta como lo secundario frente a la diferencia de fondo entre las dos métricas (la media frente a la mediana). | — |
| c6-m3-04 | resultado | respaldada | El pronóstico que minimiza el error cuadrático esperado es la media de la distribución predictiva y el que minimiza el error absoluto esperado es su mediana. | **FPP3, §5.8**; Cryer y Chan (2008), p. 191; Cryer y Chan (2008), p. 211 |
| c6-m3-05 | resultado | propia | Evaluado con RMSE, el mejor pronóstico posible es la media de la distribución predictiva; evaluado con MAE, es la mediana. | — |
| c6-m3-06 | resultado | con-matiz | Una serie modelada en logaritmos con errores normales tiene, al deshacer la transformación, una predictiva lognormal, asimétrica, con cola larga a la derecha, y en una predictiva así la media y la mediana son números distintos. | **Cryer y Chan (2008), p. 211**; Cryer y Chan (2008), p. 210; FPP3, §5.6 |
| c6-m3-07 | resultado | con-matiz | Al deshacer un logaritmo, la exponencial de la media del pronóstico en la escala logarítmica es la mediana de la predictiva y no su media. | **FPP3, §5.6**; Cryer y Chan (2008), p. 211 |
| c6-m3-08 | resultado | con-matiz | forecast() devuelve la mediana al deshacer la transformación logarítmica, salvo que se pida biasadj = TRUE, que la multiplica por 1 + σ_h²/2 para aproximar la media. | **ayuda de forecast, §Arguments**; **FPP3, §5.6** |
| c6-m3-09 | resultado | respaldada | Si el modelo es el correcto, la mediana de la predictiva minimiza el error absoluto medio esperado y la media minimiza el error cuadrático medio esperado. | **Cryer y Chan (2008), p. 211**; **Cryer y Chan (2008), p. 191**; FPP3, §5.8 |
| c6-m3-60 | dato | propia | En AirPassengers, con un SARIMA en logaritmos, biasadj = TRUE mejora el MAE y el RMSE en la partición 1959–1960 y los empeora ligeramente sobre los 61 orígenes. | — |
| c6-m3-10 | dato | propia | Sobre los 61 orígenes de AirPassengers, el naïve estacional y la deriva se ordenan distinto por RMSE y por MAE en 10 (el 16 %): siete entre 1955-01 y 1956-05 y tres entre 1959-03 y 1959-05; y dos orígenes vecinos comparten once de sus doce meses de prueba. | — |
| c6-m3-11 | regla | con-matiz | Para evaluar un pronóstico hay que especificar cuánto importa un error de cada tamaño (una función de pérdida), de modo que la métrica se justifica con el problema. | **Hamilton (1994), p. 72** |
| c6-m3-12 | regla | propia | Criterio del curso: con un daño lineal en el tamaño del error (un inventario que se repone) la métrica es el MAE; con un daño que crece más que linealmente (una rotura de suministro, una penalización contractual), el RMSE. | — |
| c6-m3-13 | regla | propia | Escoger la métrica a posteriori, la que deja bien al modelo, es una versión pequeña de la fuga de información que define el Módulo 6: dejar que el resultado de la prueba decida el procedimiento. | — |
| c6-m4-01 | atribucion | respaldada | Dividir el error por el valor observado da errores porcentuales sin unidades, que se usan con frecuencia para comparar entre conjuntos de datos; la medida porcentual más usada es el MAPE. | **FPP3, §5.8** |
| c6-m4-02 | definicion | respaldada | El error porcentual es 100 veces el error de pronóstico dividido por el valor observado. | **FPP3, §5.8** |
| c6-m4-03 | definicion | con-matiz | El MAPE es la media de los errores porcentuales en valor absoluto y el MPE es la media de los errores porcentuales con signo. | **FPP3, §5.8**; **ayuda de forecast, §Details** |
| c6-m4-05 | definicion | con-matiz | El MAPE simétrico (sMAPE) divide el error absoluto por el promedio del valor observado y el pronosticado (en el capítulo, con valores absolutos en el denominador). | **FPP3, §5.8** |
| c6-m4-06 | regla | propia | El MPE, al no llevar valor absoluto, mide el sesgo (si el modelo se queda sistemáticamente corto o largo) y no la exactitud; es útil junto a las demás métricas, no en su lugar. | — |
| c6-m4-07 | resultado | con-matiz | El MAPE no es simétrico cuando el valor futuro es incierto: aunque para un valor observado fijo \|e\|/y no distingue el signo del error, penaliza más unos errores que otros. | **FPP3, §5.8** |
| c6-m4-08 | resultado | con-matiz | En el escenario de dos valores (100 o 200 con probabilidad 1/2), el RMSE esperado se minimiza en la media (150) y el MAE esperado es plano entre 100 y 200, porque todo punto del intervalo es una mediana. | **FPP3, §5.8** |
| c6-m4-60 | resultado | propia | En el escenario de dos valores el MAPE esperado tiene su mínimo en 100, el valor más bajo, y predecir 200 da un MAPE esperado del 50 % frente al 25 % de predecir 100. | — |
| c6-m4-09 | regla | propia | En el escenario de dos valores, un error de 50 pesa un 50 % si el valor real es 100 y un 25 % si es 200; como el MAPE da más peso a los escenarios de valor bajo, quien minimice el MAPE esperado queda por debajo de la media, en el valor más bajo. | — |
| c6-m4-10 | resultado | respaldada | Si algún valor observado es cero, el MAPE es infinito o no está definido; si es casi cero, el MAPE toma valores enormes. | **FPP3, §5.8** |
| c6-m4-11 | dato | propia | Las series de retornos, de variaciones o de saldos suelen cruzar el cero, y con ellas el MAPE falla. | — |
| c6-m4-12 | resultado | propia | Con el valor observado fijo, el sMAPE penaliza más la subpredicción que la sobrepredicción del mismo tamaño, así que no es simétrico pese a su nombre. | — |
| c6-m4-13 | resultado | propia | El sMAPE del capítulo (con valores absolutos en el denominador) está acotado entre 0 y 200 %, y esa cota comprime las diferencias entre métodos malos. | — |
| c6-m4-14 | resultado | con-matiz | El denominador del sMAPE del capítulo puede acercarse a cero cuando el valor observado y el pronosticado se acercan a cero a la vez, y entonces el cociente se vuelve inestable. | **FPP3, §5.8** |
| c6-m4-15 | atribucion | respaldada | El sMAPE se usó en la competencia M3 y está muy extendido, pero se recomienda no usarlo (según FPP3, así lo recomiendan Hyndman y Koehler). | **FPP3, §5.8** |
| c6-m4-16 | regla | respaldada | Como medida sin escala para el pronóstico puntual, suele ser preferible el MASE (o el RMSSE). | **FPP3, §5.9** |
| c6-m4-17 | regla | con-matiz | El MAPE es utilizable cuando la serie es estrictamente positiva y está lejos del cero. | **FPP3, §5.8** |
| c6-m4-18 | regla | propia | En AirPassengers, cuyo mínimo es 104, el MAPE es informativo y ordena a los métodos igual que el RMSE, el MAE y el MASE; la regla práctica es mirar el mínimo de la serie de prueba antes de calcularlo. | — |
| c6-m5-01 | atribucion | respaldada | Según Hyndman y Athanasopoulos, Hyndman y Koehler propusieron los errores escalados como alternativa a los porcentuales: dividir el error entre el error que un método simple de referencia comete sobre el entrenamiento, en lugar de dividirlo entre el valor observado, que puede ser cero. | **FPP3, §5.8**; ayuda de forecast, §Description |
| c6-m5-60 | resultado | respaldada | El error escalado conserva la propiedad de no tener unidades, porque numerador y denominador están en la escala de los datos originales. | **FPP3, §5.8** |
| c6-m5-02 | resultado | propia | El denominador del MASE (el MAE del naïve estacional en el entrenamiento) solo se anula si el entrenamiento se repite exactamente cada m periodos, y una serie constante es el caso extremo. | — |
| c6-m5-03 | definicion | respaldada | Q, la escala del MASE, es el MAE del naïve estacional dentro del entrenamiento (el promedio de \|y_t − y_{t−m}\|), con m el periodo estacional del entrenamiento. | **FPP3, §5.8** |
| c6-m5-04 | definicion | respaldada | El MASE es el MAE dividido por Q y el RMSSE es el RMSE dividido por la raíz de la media de los cuadrados de las diferencias estacionales del entrenamiento. | **FPP3, §5.8** |
| c6-m5-06 | regla | con-matiz | Q es el MAE del naïve estacional a un paso dentro del entrenamiento (cada mes, con el mismo mes del año anterior), de modo que un MASE menor que 1 significa menos error que esa referencia a un paso en el pasado. | **FPP3, §5.8**; FPP3, §5.3; FPP3, §5.2 |
| c6-m5-61 | regla | con-matiz | La lectura del MASE como «le gana a la referencia» exige que el horizonte no pase del que mide la escala: con la escala estacional, h ≤ m, porque hasta ahí el naïve estacional hace el mismo pronóstico que mide Q; con m = 1, solo h = 1, porque el error del naïve crece con el horizonte. | **FPP3, §5.2**; **FPP3, §5.5** |
| c6-m5-62 | regla | propia | Leer un MASE menor que 1 como «le gana a la referencia» exige además que el periodo de prueba no sea más difícil que el de entrenamiento, porque la escala se midió dentro de la muestra. | — |
| c6-m5-07 | regla | propia | Si Q se calculara sobre el conjunto de prueba cambiaría con cada partición y el MASE dejaría de ser comparable entre orígenes; con ventana expansiva Q crece con el entrenamiento: en AirPassengers vale 23.02 con los 72 primeros meses, 28.57 con 120 y 30.45 con 132. | — |
| c6-m5-63 | regla | propia | El capítulo calcula Q una sola vez, sobre el primer entrenamiento, igual para todos los métodos y todos los orígenes, con m = 12 en las series con estación y m = 1 (naïve a un paso) en las que no la tienen. | — |
| c6-m5-71 | dato | respaldada | El caudal del Nilo en Asuán es una serie anual (1871–1970). | **ayuda de R, §Description** |
| c6-m5-08 | regla | propia | Multiplicar la serie por mil es una prueba de si una métrica depende de las unidades: el RMSE y el MAE se multiplican por mil y el MAPE y el MASE no cambian. | — |
| c6-m5-09 | resultado | con-matiz | Con un cambio de unidades el RMSE y el MAE cambian con el factor; el MAPE, el sMAPE, el MASE y el RMSSE no se mueven, y las medidas que no se mueven son las que se pueden comparar entre series distintas. | **FPP3, §5.8** |
| c6-m5-10 | resultado | propia | accuracy() decide la escala del MASE con frequency() del conjunto de prueba: con un ts mensual usa el naïve estacional (Q = 28.5741, MASE 2.4935) y con el mismo vector sin frecuencia usa el naïve simple (Q = 22.1597, MASE 3.2153), un 28.9 % de diferencia sin ningún aviso. | — |
| c6-m5-64 | regla | con-matiz | La escala del MASE en accuracy() se puede fijar con los argumentos d y D; con d = 1 y D = 0 usa el naïve a un paso, y sin ellos una serie mensual recibe la escala del naïve estacional. | **ayuda de forecast, §Arguments**; ayuda de forecast, §Details |
| c6-m5-65 | resultado | propia | El MASE del naïve estacional sobre 1959–1960 es 2.4935, mayor que 1 aunque sea la propia referencia que define la escala; por años de prueba da 1.6565 el primero (la serie cambió un 66 % más que en un año típico del entrenamiento) y 3.3305 el segundo. | — |
| c6-m5-66 | regla | con-matiz | Mientras el horizonte no pasa del periodo estacional, el horizonte no cambia la escala del error del naïve estacional. | **FPP3, §5.5**; FPP3, §5.2 |
| c6-m5-67 | resultado | propia | Sobre los 61 orígenes completos, con la Q de los 72 primeros meses, el MASE del naïve estacional queda entre 1.645 y 1.711 de h = 1 a h = 12; lo que lo aleja de 1 no es el horizonte sino que la serie crece, y con ella sus cambios de un año a otro. | — |
| c6-m5-68 | regla | respaldada | El MASE sirve para comparar métodos entre sí y entre series, incluso con unidades distintas. | **FPP3, §5.8**; FPP3, §5.9 |
| c6-m5-12 | regla | propia | Se elige MAE cuando el costo del error es lineal. | — |
| c6-m5-70 | regla | propia | Se elige RMSE cuando el costo del error crece más que linealmente. | — |
| c6-m5-69 | regla | con-matiz | El sMAPE se conserva por compatibilidad con la competencia en que se usó, y no por sus méritos. | **FPP3, §5.8** |
| c6-m5-13 | regla | respaldada | El MASE y el RMSSE suelen ser preferibles como medidas sin escala para la exactitud del pronóstico puntual. | **FPP3, §5.9** |
| c6-m5-14 | regla | propia | El RMSSE sirve como el MASE cuando el costo del error es cuadrático. | — |
| c6-m6-01 | regla | propia | La validación cruzada estándar no siempre miente sobre una serie de tiempo: depende de que el bloque de prueba exija extrapolar. | — |
| c6-m6-02 | regla | respaldada | La partición básica para medir la exactitud de un pronóstico es temporal: entrenamiento con las observaciones y_1 a y_T y prueba con las siguientes, sin mezclarlas. | **FPP3, §5.8**; FPP3, §5.10 |
| c6-m6-04 | definicion | propia | Hay fuga de información (data leakage) cuando el procedimiento de evaluación deja que información no disponible en el momento del pronóstico influya en la predicción. | — |
| c6-m6-05 | regla | con-matiz | Una forma de fuga en series de tiempo es usar, directa o indirectamente, observaciones posteriores al origen del pronóstico; FPP3 exige lo contrario del entrenamiento de la validación de origen móvil. | **FPP3, §5.10** |
| c6-m6-06 | regla | propia | El módulo plantea, sin atribuirlo a una obra, que la validación cruzada aleatoria sobrestima el desempeño en series de tiempo, y la mide antes de aceptarlo. | — |
| c6-m6-61 | definicion | propia | El optimismo de un procedimiento de validación es 1 menos el cociente entre el RMSE estimado y el RMSE real del bloque final; es positivo cuando promete menos error del que hubo. | — |
| c6-m6-07 | resultado | propia | El k-fold aleatorio promete de más (optimismo positivo) en cuatro de los cinco modelos; el origen móvil de un paso promete de más también en esos cuatro, entre 38 % y 98 %, y en dos de ellos más que el k-fold. | — |
| c6-m6-60 | resultado | propia | Lo que engaña en el montaje es que el bloque final obliga a extrapolar: sus 24 meses superan el máximo de su mes en el desarrollo y 6 superan cualquier valor del desarrollo; los vecinos solo devuelven valores ya vistos y el polinomio se desploma, de modo que no llegan, y la tendencia con indicadoras extrapola una recta y se pasa en los 24 meses; las dos validaciones prueban cada punto a un paso de lo ya visto y no lo avisan. | — |
| c6-m6-08 | resultado | propia | Con una regresión sobre rezagos el k-fold se equivoca hacia el lado seguro (promete más error del que hubo) y el origen móvil promete de más solo un 13.6 %, porque el modelo pronostica desde el nivel reciente y lo sigue cuando sube. | — |
| c6-m6-09 | resultado | propia | Un polinomio de grado 8 en el tiempo da un RMSE de 0.1351 en validación cruzada y de 12.8984 sobre los 24 meses siguientes, casi cien veces peor, y el origen móvil de un paso promete 0.2511; interpolar un polinomio es fácil y extrapolarlo es catastrófico. | — |
| c6-m6-10 | regla | con-matiz | Elegir el modelo con el error sobre el conjunto de prueba hace que ese conjunto participe en la decisión y deje de servir como una prueba independiente. | **FPP3, §5.8** |
| c6-m6-11 | dato | propia | Los 36 modelos SARIMA de la rejilla del capítulo 5, todos con d = 1 y D = 1, se estiman con 1949-01 a 1956-12, se eligen por su RMSE sobre 1957-01 a 1958-12 y se comprueban sobre 1959-01 a 1960-12, tras reajustarlos con todo lo anterior. | — |
| c6-m6-12 | resultado | propia | El ganador de la validación es el SARIMA(0,1,0)(0,1,0)_12, que no estima ningún coeficiente, y acertó de casualidad en ese tramo de veinticuatro meses. | — |
| c6-m6-62 | resultado | propia | El ganador por AICc es el SARIMA(0,1,1)(0,1,1)_12 (el airline), que da 43.18 sobre el bloque nuevo, el mismo error de 1959–1960 que midió el Módulo 1, mejor que el promedio de los 36 modelos (47.60). | — |
| c6-m6-13 | regla | con-matiz | Elegir con un criterio que no mira el conjunto de prueba, además de honesto, resultó más acertado que elegir con el error de validación; con pocos errores fuera de muestra, un criterio penalizado según el ajuste dentro de muestra suele ser mejor. | **Hyndman y Khandakar (2008), p. 8** |
| c6-m6-14 | regla | propia | El material adopta tres conjuntos en lugar de dos: entrenamiento para estimar los coeficientes, validación para elegir entre modelos y prueba para reportar, usada una sola vez y al final, los tres en orden cronológico. | — |
| c6-m7-01 | resultado | con-matiz | Una partición única entre entrenamiento y prueba produce un solo valor de error que varía mucho según dónde caiga el origen, y los pocos errores fuera de muestra que deja no bastan para concluir con fiabilidad. | **Hyndman y Khandakar (2008), p. 8** |
| c6-m7-65 | dato | propia | En el simulador del Módulo 1, el modelo airline dio un RMSE fuera de muestra a doce meses de entre 6.8 y 32.0 según el origen (once orígenes, de 1954-12 a 1959-12). | — |
| c6-m7-60 | definicion | con-matiz | El procedimiento de evaluar con orígenes que avanzan en el tiempo se conoce como evaluación sobre un origen de pronóstico móvil y también como validación cruzada de series de tiempo. | **FPP3, §5.10** |
| c6-m7-03 | definicion | con-matiz | En la validación de origen móvil, en cada origen se ajusta el modelo con datos que solo llegan hasta ese origen, se pronostican h pasos y se guardan los h errores. | **FPP3, §5.10**; ayuda de forecast, §Details |
| c6-m7-04 | definicion | con-matiz | Con la ventana expansiva, cada origen reajusta el modelo con todo el pasado disponible, de modo que el entrenamiento crece de un origen al siguiente. | **FPP3, §5.10** |
| c6-m7-61 | definicion | con-matiz | Con la ventana deslizante de tamaño fijo w, cada origen reajusta el modelo con solo las w observaciones más recientes y descarta las más viejas. | **ayuda de forecast, §Arguments** |
| c6-m7-05 | regla | con-matiz | Estimar los coeficientes una vez con toda la serie y producir después pronósticos desde cada origen no da pronósticos verdaderos: el modelo del origen (1954 en el ejemplo) usaría información posterior (hasta 1960). | **FPP3, §5.10**; FPP3, §5.3 |
| c6-m7-06 | regla | propia | La ventana deslizante descarta el pasado lejano: ayuda si la serie cambió de régimen y desperdicia datos si no cambió. | — |
| c6-m7-63 | resultado | propia | Sobre AirPassengers, que el capítulo trata como una serie sin cambio de régimen, la ventana expansiva da mejor RMSE global, MAE y MASE que la deslizante de 72 meses (18.92 frente a 20.10; 14.29 frente a 15.26; 0.621 frente a 0.663). | — |
| c6-m7-64 | resultado | propia | A h = 1 las dos ventanas empatan (RMSE de 10.35 con la expansiva y 10.31 con la deslizante, 0.04 a favor de la deslizante); la diferencia se abre con el horizonte hasta un 11.4 % en h = 11, y en h = 12 es un 10 % (22.61 frente a 24.89). | — |
| c6-m7-07 | resultado | propia | A un mes vista basta el pasado reciente, pero a doce meses hace falta haber visto varios ciclos anuales completos y una ventana de 72 meses solo contiene seis: es la explicación del capítulo de por qué la deslizante pierde a h = 12. | — |
| c6-m7-67 | dato | propia | En AirPassengers, el RMSE del SARIMA airline crece de 10.35 a h = 1 hasta 22.61 a h = 12, mientras que el del naïve estacional queda casi plano, de 41.74 a 42.65. | — |
| c6-m7-08 | resultado | con-matiz | Con residuales incorrelados y datos mensuales, la desviación del error de pronóstico del naïve estacional no cambia con el horizonte dentro del primer año (h de 1 a 12) y solo crece a partir del segundo. | **FPP3, §5.5**; FPP3, §5.2 |
| c6-m7-22 | resultado | propia | Con tsCV(h = 12, initial = 71) sobre AirPassengers, la matriz de errores tiene 144 filas y la columna h = 1 trae 72 errores mientras que la h = 12 trae solo 61, porque los últimos orígenes no llegan a completar el horizonte. | — |
| c6-m7-66 | regla | propia | Calcular sqrt(colMeans(e^2, na.rm = TRUE)) sobre la matriz sin filtrar compara los horizontes sobre muestras de distinto tamaño (72 errores en h = 1, 61 en h = 12). | — |
| c6-m7-23 | resultado | con-matiz | En tsCV, initial y window no cuentan igual: con initial = 72 el primer origen es el 73, y con window = 72 es el 72. | **ayuda de forecast, §Arguments** |
| c6-m7-62 | dato | propia | Con initial = 71 y solo las filas completas, tsCV reproduce el RMSE de 18.9154 de la tabla; con initial = 72 da 18.9422 con las 60 filas completas y 18.7674 sin filtrarlas. | — |
| c6-m7-24 | resultado | propia | El promedio de los RMSE de cada origen es menor que el RMSE de todos los errores juntos porque la raíz cuadrada es cóncava (desigualdad de Jensen), y es el que citó el Módulo 11 del Capítulo 5. | — |
| c6-m8-01 | definicion | propia | En este capítulo se llama backtesting a aplicar a todos los métodos, sobre los mismos orígenes, el procedimiento de origen móvil. | — |
| c6-m8-70 | definicion | con-matiz | La cobertura del 95 % de un método es la proporción de valores observados que cayeron dentro de su intervalo del 95 %, y debería rondar ese 95 %. | **FPP3, §5.5** |
| c6-m8-68 | resultado | propia | Sobre los 61 orígenes, RMSE, MAE, MAPE, sMAPE y MASE ordenan igual a los ocho métodos: SARIMA primero, auto.arima segundo, luego ETS, STL, naïve estacional, deriva y naïve, y la media última. | — |
| c6-m8-02 | resultado | propia | Que las cinco métricas coincidan en el orden no está garantizado (en 10 de los 61 orígenes individuales RMSE y MAE se contradicen entre dos métodos), pero al promediar sobre los 61 orígenes las discrepancias se compensan. | — |
| c6-m8-65 | resultado | propia | Si se ordena por la cercanía de la cobertura del 95 % al nivel nominal, el SARIMA queda quinto (cubre el 98.4 %) y el ETS, aunque pronostica peor, queda primero (94.3 %). | — |
| c6-m8-03 | dato | propia | En el backtest de los 61 orígenes, auto.arima es el más lento de los ocho métodos y tarda cientos de veces más que el SARIMA airline, con un RMSE peor; los segundos son los medidos por R y cambian con la máquina. | — |
| c6-m8-04 | atribucion | con-matiz | La prueba de Diebold–Mariano contrasta si dos métodos de pronóstico tienen la misma exactitud, que es lo que se pregunta al ver si la diferencia de RMSE entre el SARIMA y auto.arima se distingue del azar. | **ayuda de forecast, §Description**; ayuda de forecast, §Details |
| c6-m8-05 | definicion | con-matiz | dm.test recibe los errores de pronóstico de dos métodos calculados al mismo horizonte h, con una función de pérdida de potencia 1 o 2 (en el capítulo, 2: el cuadrado del error). | **ayuda de forecast, §Arguments** |
| c6-m8-66 | definicion | propia | dm.test forma la diferencia de pérdidas d_i = \|e1_i\|^p − \|e2_i\|^p entre los errores de los dos métodos (p = 2 en el capítulo, es decir, d_i = e1_i² − e2_i²). | — |
| c6-m8-06 | definicion | con-matiz | La hipótesis nula de la prueba es que la diferencia esperada de pérdidas es cero, es decir, que los dos métodos pronostican igual de bien. | **ayuda de forecast, §Details** |
| c6-m8-07 | definicion | con-matiz | El estadístico divide la media de d_i por una desviación estimada con una varianza de largo plazo que, a horizonte h, incluye las autocovarianzas de d_i hasta el rezago h − 1. | **ayuda de forecast, §Details**; ayuda de forecast, §Arguments |
| c6-m8-08 | regla | con-matiz | Un estadístico DM negativo indica menor pérdida del primer método; la alternativa de cola izquierda es que el segundo método es menos exacto que el primero. | **ayuda de forecast, §Details** |
| c6-m8-69 | resultado | propia | Frente a auto.arima, el SARIMA gana en 28 de los 61 orígenes (45.9 %; RMSE de los doce horizontes de cada origen), pierde en 16 y empata en 17, y el contraste no rechaza a ningún horizonte: p = 0.9662, 0.4245 y 0.2744 en h = 1, 6 y 12. | — |
| c6-m8-61 | dato | propia | En los 61 orígenes, auto.arima no elige siempre el mismo modelo que el airline: elige el airline en 17 y un SARIMA(2,0,0)(0,1,1)_12 en los otros 44. | — |
| c6-m8-62 | resultado | propia | El SARIMA vence con holgura a los cuatro primeros rivales a h = 1 y h = 6; a h = 12 no se distingue con claridad del naïve estacional (p = 0.0600; con Bartlett, 0.0380), del STL (0.1039) ni de la deriva (0.7241), cuyo RMSE a ese horizonte (20.34) es menor que el suyo (22.61). | — |
| c6-m8-10 | regla | propia | Contra el ETS a h = 12, con el estimador de varianza por defecto el SARIMA pierde de forma significativa (DM = 3.5558, p = 0.0007; positivo, en contra del primer método), pues su RMSE a h = 12 es mayor que el del ETS. | — |
| c6-m8-63 | resultado | propia | Con el estimador de Bartlett, el mismo contraste del SARIMA con el ETS a h = 12 da DM = 1.1576 y p = 0.2516, no significativo. | — |
| c6-m8-64 | regla | propia | Con 61 orígenes y h = 12 la varianza de largo plazo se estima con las autocovarianzas hasta el rezago 11 y resulta poco fiable: los dos estimadores dan conclusiones distintas contra el ETS, y lo robusto es el agregado leído por horizontes (RMSE de 18.92 frente a 23.17, con la ventaja del SARIMA en los horizontes cortos). | — |
| c6-m8-60 | dato | propia | En los 61 orígenes, auto.arima elige el airline, ARIMA(0,1,1)(0,1,1)_12, en 17 y el ARIMA(2,0,0)(0,1,1)_12 en los otros 44. | — |
| c6-m8-67 | resultado | propia | Entre el SARIMA y auto.arima no hay diferencia significativa a ninguno de los doce horizontes; en los 44 orígenes en que auto.arima no elige el airline, el SARIMA gana 28 y pierde 16. | — |
| c6-m8-12 | resultado | propia | Con h > 1, el estimador de varianza por defecto de dm.test (acf) puede salir negativo; entonces la función avisa y repite el cálculo con h = 1, que no es lo que se pidió y cambia el p-valor; la única señal es el aviso y la línea «Forecast horizon = 1» de la salida. | — |
| c6-m8-13 | resultado | con-matiz | El estimador de Bartlett de la varianza de largo plazo no sale negativo, a diferencia del estimador por defecto, aunque puede valer exactamente cero si las pérdidas de los dos métodos coinciden en todos los orígenes. | **ayuda de forecast, §Details** |
| c6-m9-01 | definicion | propia | La cobertura empírica de un intervalo de nivel nominal 100(1−α) % es la proporción de las veces en que el valor observado cayó dentro del intervalo, estimada con los n pronósticos evaluados. | — |
| c6-m9-02 | definicion | respaldada | El puntaje de Winkler de un intervalo es su longitud más una penalización cuando la observación queda fuera, proporcional a la distancia a la que queda; con la fórmula por tramos (2/α veces la distancia al límite que cruza) que da FPP3. | **FPP3, §5.9** |
| c6-m9-03 | resultado | propia | La cobertura sola no basta para evaluar un intervalo, porque el intervalo (−∞, +∞) cubre el 100 % sin decir nada; el ancho solo tampoco, porque premiaría el intervalo vacío. | — |
| c6-m9-04 | resultado | respaldada | En el puntaje de Winkler, quedarse fuera del intervalo cuesta 2/α veces la distancia al borde, que con α = 0.05 son 40 veces. | **FPP3, §5.9** |
| c6-m9-60 | regla | propia | Con el valor observado fijo, estrechar un intervalo reduce el puntaje de Winkler solo mientras el observado siga dentro; una vez fuera, estrechar lo aumenta. | — |
| c6-m9-05 | regla | propia | Con el observado ya conocido y el centro fijo, el puntaje de Winkler mínimo corresponde al intervalo más estrecho que todavía lo alcanza; a su izquierda el puntaje sube menos de 40 por unidad de ancho, porque estrechar una unidad solo aleja un extremo media unidad. | — |
| c6-m9-06 | resultado | propia | En la cobertura por horizonte, ningún método queda sobre el nivel nominal en todos los horizontes; los métodos sesgados se quedan cortos (el naïve estacional al 80 % en los doce horizontes; al 95 % alcanza en los primeros horizontes) y los que sobrestiman su incertidumbre se pasan por arriba. | — |
| c6-m9-07 | resultado | propia | Entre los ocho métodos evaluados, los cuatro modelos con sesgo relativo pequeño (\|ē\|/RMSE < 0.25) cubren entre el 81 % y el 92 % al nivel nominal del 80 %, mientras que los dos con sesgo relativo mayor que 0.9 (la media y el naïve estacional) se hunden; de ahí que el sesgo arruine antes el intervalo estrecho que el ancho. | — |
| c6-m9-61 | resultado | propia | El naïve estacional cubre solo el 46.0 % al nivel del 80 % y un correcto 93.4 % al 95 %: su centro está desplazado 38.68 en promedio, algo más que la σ media de su propio intervalo (31.84), es decir, unas 1.2 veces esa σ. | — |
| c6-m9-08 | resultado | con-matiz | Con los multiplicadores de la normal (±1.28σ para el 80 % y ±1.96σ para el 95 %), un centro desplazado unas 1.2σ deja el borde de la banda del 80 % casi encima del valor típico, de modo que cerca de la mitad de los valores cae fuera, mientras la del 95 % todavía deja margen. | **FPP3, §5.5** |
| c6-m9-62 | resultado | propia | Comprobar solo el nivel del 95 % habría dado por bueno un intervalo que falla al 80 %; y no es cuestión de un horizonte: la cobertura al 80 % del naïve estacional queda entre el 44 % y el 48 % en los doce. | — |
| c6-m9-65 | resultado | propia | La deriva, con sesgo relativo pequeño (+0.07), cubre el 63.4 % al 80 %: no está descentrada sino que se queda corta, porque su error (RMSE 80.79) es mayor que la σ que supone su intervalo (61.99 de media). | — |
| c6-m9-09 | resultado | propia | Entre los cuatro modelos, el que mejor pronostica (el SARIMA, primero en las cinco métricas puntuales) es el peor calibrado: cubre el 98.4 % cuando promete el 95 % y el 91.7 % cuando promete el 80 %, es decir, sobrestima su incertidumbre; el mejor calibrado al 95 % es el ETS (94.3 %), que pronostica peor. | — |
| c6-m9-63 | regla | respaldada | Los intervalos de pronóstico de un ARIMA tienden a quedar demasiado estrechos porque solo contabilizan la variación de los errores, no la de los parámetros estimados ni la del orden del modelo (advertencia del Capítulo 4). | **FPP3, §9.8** |
| c6-m9-66 | resultado | propia | Entre los cuatro modelos, al 95 % tres cubren algo menos (ETS 94.3 %, STL + ARIMA 93.6 %, auto.arima 92.1 %) y el SARIMA se pasa (98.4 %); al 80 %, los cuatro cubren de más (82.5, 81.1, 82.7 y 91.7 %); la advertencia del Capítulo 4 dice hacia dónde puede fallar el intervalo, pero cuánto y en qué sentido solo lo dice la cobertura medida. | — |
| c6-m9-64 | resultado | propia | La cobertura y el puntaje de Winkler no dan el mismo ganador: por cobertura al 95 % el SARIMA es quinto y por Winkler es primero (104.1 frente a 110.9 de auto.arima y 120.0 del ETS). | — |
| c6-m9-11 | regla | respaldada | El puntaje de Winkler paga el ancho una vez y el fallo 2/α veces la distancia (con α = 0.05, cuarenta veces). | **FPP3, §5.9** |
| c6-m9-12 | regla | propia | Un intervalo algo ancho pero bien centrado sale barato en Winkler y uno estrecho que se sale sale más caro (auto.arima frente al SARIMA); si lo que importa es que el 95 % signifique 95 %, gana el ETS, y si importa el costo total de equivocarse, gana el SARIMA. | — |
| c6-m9-13 | resultado | respaldada | El intervalo de pronóstico del Capítulo 4 (el de un ARIMA) se apoya en el supuesto de que los residuales son normales (e incorrelacionados). | **FPP3, §9.8** |
| c6-m9-14 | dato | propia | Sobre los residuales del modelo airline la normalidad no se rechaza (Shapiro p = 0.1674) ni sobre los del ARIMA(1,1,1) del Nilo (p = 0.7312); sobre los de la TRM (ARIMA(0,1,0)) se rechaza (p = 0.0006), con curtosis 5.05 frente al 3 de una normal y asimetría 0.756. | — |
| c6-m9-16 | resultado | propia | Con colas gruesas (TRM), fuera de ±1.96 cae el 3.62 % de los residuales estandarizados (menos del 5 % nominal) y fuera de ±2.576 el 2.17 % (más del doble del 1 % de una normal): el nivel del 95 % cubre de más y lo que falla es el 99 %, sobre los sucesos extremos. | — |
| c6-m9-17 | regla | propia | Ante la normalidad que falla, la salida del capítulo no es abandonar el intervalo sino medir su cobertura. | — |
| c6-m10-60 | dato | respaldada | El Nilo es el caudal anual del río medido en Asuán (1871–1970), con un cambio de nivel aparente que la ayuda de R de la serie sitúa cerca de 1898. | **ayuda de R, §Description** |
| c6-m10-01 | resultado | propia | El SARIMA airline es primero en las cinco métricas puntuales de AirPassengers, con un MASE de 0.621 (un 38 % menos que la escala, el error del naïve estacional a un paso dentro del primer entrenamiento), y le gana al naïve estacional en el 88.5 % de los orígenes. | — |
| c6-m10-03 | dato | propia | Resumen de lo dicho en los Módulos 7 a 9 sobre AirPassengers: a h = 12 la ventaja del SARIMA deja de ser clara, sus intervalos son los peor calibrados de los cuatro modelos y auto.arima llega estadísticamente al mismo sitio, tardando unas N veces más (razón de los segundos medidos). | — |
| c6-m10-04 | resultado | propia | El Capítulo 5 concluyó que la TRM mensual no tiene estacionalidad y el Capítulo 4 que, en niveles, es compatible con una caminata aleatoria. | — |
| c6-m10-05 | resultado | con-matiz | Si la serie sigue una caminata aleatoria, el pronóstico naïve (el último valor) es el óptimo, de modo que ningún método debería mejorarlo. | **FPP3, §5.2** |
| c6-m10-06 | resultado | propia | Sobre la TRM el naïve gana en RMSE (379.30) y el ETS, que estima parámetros, queda a un 0.9 % de él (382.86). | — |
| c6-m10-07 | dato | respaldada | auto.arima no ajusta todos los modelos posibles sino que recorre por pasos un espacio grande de modelos (el algoritmo escalonado de Hyndman y Khandakar). | **Hyndman y Khandakar (2008), p. 10**; ayuda de forecast, §Details |
| c6-m10-65 | dato | propia | En la TRM auto.arima queda un 17 % por detrás del naïve en RMSE. | — |
| c6-m10-08 | resultado | propia | Sobre la TRM no hay estructura que explotar y todo lo que se estime añade varianza sin sesgo que reducir. | — |
| c6-m10-09 | atribucion | respaldada | Los p-valores de Diebold–Mariano de la tabla se calculan con la corrección de Harvey, Leybourne y Newbold, que es la prueba modificada que implementa dm.test. | **ayuda de forecast, §Details** |
| c6-m10-61 | regla | respaldada | A h = 12 con periodo 12, el naïve estacional pronostica el último valor, y_T, que es lo mismo que pronostica el naïve. | **FPP3, §5.2** |
| c6-m10-10 | resultado | propia | En la TRM, a h = 12 los errores del naïve y del naïve estacional son idénticos en los 37 orígenes, la diferencia de pérdidas es exactamente 0 y su varianza también, de modo que dm.test no puede calcular el estadístico con ningún estimador; no hay nada que contrastar. | — |
| c6-m10-13 | resultado | propia | Los MASE de la tabla de la TRM son todos mayores que 1 y eso no es una contradicción. | — |
| c6-m10-14 | regla | con-matiz | En una serie sin estación, la escala del MASE es el error medio del naïve a un paso en el entrenamiento (con m = 1); el capítulo fija la del primer entrenamiento. | **FPP3, §5.8** |
| c6-m10-62 | resultado | con-matiz | En una caminata aleatoria el error del naïve a h pasos es una diferencia a h pasos, así que su error (y su MASE, con escala fija) crece con el horizonte. | **FPP3, §5.5** |
| c6-m10-15 | regla | propia | Que el MASE del naïve a un mes vista ya pase de 1 indica que en los años evaluados la TRM se movió de un mes a otro más que en el entrenamiento; comparar MASE entre métodos sigue siendo válido (misma escala) y leer el 1 como frontera no. | — |
| c6-m10-63 | regla | con-matiz | accuracy() escala el MASE por defecto con el naïve estacional en una serie estacional y con el naïve en una no estacional; una serie mensual cuenta como estacional. | **ayuda de forecast, §Details** |
| c6-m10-64 | resultado | propia | Con la escala del naïve estacional Q sería 258.45 y los MASE de la tabla de la TRM serían unas tres veces menores. | — |
| c6-m10-16 | historica | propia | El Capítulo 4 comparó cinco modelos sobre el Nilo con una partición (entrenamiento hasta 1950, n = 80; prueba 1951–1970): ganó el naïve (123.06), por delante del ARIMA(1,1,1) (125.05) y de los dos modelos del escalón (127.99 y 128.31); advirtió de no sobreinterpretarlo y dejó para el Capítulo 6 la duda de diferenciar o modelar el escalón; el capítulo añade la deriva, que con esa partición queda primera (122.28). | — |
| c6-m10-18 | resultado | propia | En el Nilo, la deriva pasa del primer puesto de la partición única (1951–1970) al último con 36 orígenes; los dos modelos del escalón pasan del quinto y sexto a los dos primeros y el ARIMA(1,1,1) queda tercero; la partición empezaba en 1951, 52 años después del escalón, y la ventaja de la deriva sobre el naïve (0.63 %) no dice nada; con 36 orígenes la deriva queda última porque la caída fue un cambio de nivel y no una pendiente. | — |
| c6-m10-19 | dato | propia | Frente a la media, a auto.arima (que elige el mismo ARIMA(1,1,1) en 33 de los 36 orígenes) y a los dos modelos del escalón, el ARIMA(1,1,1) del Nilo no tiene una diferencia apreciable en Diebold–Mariano. | — |
| c6-m10-20 | resultado | propia | En el Nilo, con h = 5 y bandas anchas, cinco de los siete métodos cubren el 100 % y los dos del escalón el 97.2 %; Winkler los separa (de 591.89 a 1171.24) y los ordena como el RMSE salvo el ARIMA(1,1,1) y auto.arima; el intervalo de la deriva es peor por ancho, no por fallar. | — |
| c6-m10-21 | resultado | propia | Con la partición de 1951–1970 gana la deriva, y se habría concluido que para el Nilo lo mejor es extrapolar una tendencia lineal, el diagnóstico contrario al que soporta la serie. | — |
| c6-m10-22 | regla | con-matiz | Decidir con 20 observaciones de un solo tramo es el error del caso: el cálculo estaba bien; hay pocos errores fuera de muestra para concluir con fiabilidad. | **Hyndman y Khandakar (2008), p. 8** |
| c6-m10-80 | regla | respaldada | Los residuales se calculan sobre los datos de entrenamiento y su tamaño no es un indicio fiable del error de un pronóstico genuino; la exactitud de un pronóstico solo se juzga con datos nuevos, que no intervinieron en el ajuste del modelo. | **FPP3, §5.8** |
| c6-m10-81 | regla | respaldada | Un método nuevo se compara con los métodos simples de referencia, y si no los mejora no merece considerarse. | **FPP3, §5.2** |
| c6-m10-82 | resultado | con-matiz | El pronóstico que minimiza el RMSE es la media de la distribución predictiva y el que minimiza el MAE, su mediana. | **FPP3, §5.8** |
| c6-m10-83 | regla | propia | La métrica de evaluación se elige antes de mirar los resultados y por el costo que tiene el error. | — |
| c6-m10-84 | resultado | con-matiz | El MAPE penaliza más los errores negativos (los sobrepronósticos), lo que empuja el pronóstico hacia abajo; toma valores extremos cerca del cero, y el sMAPE sigue dividiendo por un número cercano a cero. | **FPP3, §5.8** |
| c6-m10-85 | definicion | con-matiz | El MASE escala el MAE de prueba con el error medio de entrenamiento de un método de referencia (el naïve de un paso si no hay estación, el naïve estacional si la hay), por lo que sirve para comparar métodos y series con unidades distintas. | **FPP3, §5.8** |
| c6-m10-86 | resultado | propia | El 1 del MASE solo funciona como frontera de «le gano a la referencia» si el horizonte no pasa del que mide la escala (h ≤ m, o h = 1 si m = 1) y el periodo de prueba no es más difícil que el de entrenamiento. | — |
| c6-m10-87 | resultado | propia | Una validación que no se aleja de los datos tanto como lo hará el pronóstico promete de más cuando el modelo tiene que extrapolar, y elegir el modelo mirando el conjunto de prueba convierte a este en una validación más. | — |
| c6-m10-88 | definicion | con-matiz | El origen móvil evalúa sobre una serie de conjuntos de prueba, cada uno con un entrenamiento que contiene solo observaciones anteriores a las de prueba; el método se aplica de nuevo en cada origen y el error puede leerse por horizonte. | **FPP3, §5.10**; ayuda de forecast, §Details |
| c6-m10-89 | definicion | propia | En el curso, hacer backtesting es evaluar todos los métodos sobre los mismos orígenes. | — |
| c6-m10-90 | regla | con-matiz | La prueba de Diebold–Mariano compara la exactitud de dos métodos de pronóstico con la hipótesis nula de igual exactitud; una diferencia de RMSE entre dos métodos solo se toma como resultado cuando esa prueba la distingue del azar. | **ayuda de forecast, §Details**; ayuda de forecast, §Description; ayuda de forecast, §Arguments |
| c6-m10-91 | definicion | respaldada | El puntaje de Winkler de un intervalo es su longitud más una penalización cuando la observación cae fuera, de modo que junta el ancho y el fallo. | **FPP3, §5.9** |
| c6-m10-92 | resultado | propia | Cuando el pronóstico está sesgado, la cobertura del nivel estrecho se hunde antes que la del nivel ancho. | — |
| c6-m11-60 | regla | propia | Un análisis de pronóstico hecho con ayuda de un asistente de IA debe quedar verificado, paso a paso, por quien lo firma. | — |
| c6-m11-61 | regla | propia | El andamiaje del código y la traducción entre R y Python se pueden delegar en un asistente siempre que quien firma ejecute el código y compare cada cifra. | — |
| c6-m11-62 | resultado | propia | Los fallos del taller están en decisiones que no producen error ni aviso y que dependen del contexto de los datos. | — |
| c6-m12-60 | regla | con-matiz | Como método de referencia se usa el naïve estacional si la serie tiene estación y el naïve si no. | **FPP3, §5.2**; FPP3, §5.9 |
| c6-m12-61 | regla | propia | La métrica del informe es el MASE por defecto, y RMSE o MAE cuando el costo del error lo justifique. | — |
| c6-m12-62 | regla | con-matiz | El MAPE solo conviene si la serie está lejos del cero. | **FPP3, §5.8** |
| c6-m12-63 | regla | propia | Una sola partición no basta para elegir un método: el Módulo 10 muestra con el Nilo un caso en que la partición única corona al método que el origen móvil deja último. | — |
| c6-m12-64 | regla | con-matiz | El diagnóstico del modelo final revisa los residuales con la prueba de Ljung–Box y su normalidad, y las raíces del modelo. | **FPP3, §5.4**; **FPP3, §9.7** |
| c6-m12-65 | regla | propia | El uso de asistentes de IA en el proyecto está permitido, con la declaración de uso que exige la guía del proyecto. | — |
| c6-m12-66 | regla | propia | Lo que no se delega a un asistente es la verificación: un informe con una salida numérica que su autor no ejecutó incumple la comprobación del Módulo 11 y se corrige ejecutando. | — |
| c6-m12-70 | atribucion | respaldada | FPP3 trata en §5.2 los métodos de referencia, en §5.8 la exactitud del pronóstico puntual, en §5.9 la exactitud de los pronósticos distribucionales (con el puntaje de Winkler para los intervalos) y en §5.10 la validación cruzada de series de tiempo. | **FPP3, §5.2**; **FPP3, §5.8**; **FPP3, §5.9**; **FPP3, §5.10** |
| c6-m12-71 | atribucion | respaldada | Hyndman y Koehler (2006), «Another look at measures of forecast accuracy», se publicó en International Journal of Forecasting 22(4); según FPP3 es el artículo que introdujo el MASE como medida general de exactitud, y recomienda no usar el sMAPE. | **FPP3, §5.12**; **FPP3, §5.8**; ayuda de forecast, §References |
| c6-m12-72 | atribucion | respaldada | El artículo de Diebold y Mariano (1995), «Comparing predictive accuracy», figura en el volumen 13 de la revista Journal of Business & Economic Statistics. | **ayuda de forecast, §References** |
| c6-m12-73 | atribucion | respaldada | La prueba modificada que proponen Harvey, Leybourne y Newbold (1997) es la que implementa dm.test, según su ayuda. | **ayuda de forecast, §Details** |
| c6-m12-74 | atribucion | pendiente | Shumway y Stoffer (4.ª ed., 2017) tratan el pronóstico con modelos ARMA y con modelos integrados para series no estacionarias; en la 3.ª edición (2011) son las secciones 3.5 y 3.7 del capítulo 3, y la numeración de la 4.ª puede ser otra. | Shumway y Stoffer 3.ª, p. 108; Shumway y Stoffer 3.ª, p. 141 |

## Cambios de prosa

### En las plantillas (68, por `r4_marca.py`: 53 de la redacción y 15 tras los verificadores)

El motivo de cada uno es el que dio su lector (con la fuente o el guion), el redactor o la maestra tras los verificadores. Además, tras los verificadores, la retro de la opción correcta y la pista de la pregunta del M8 del quiz, a mano en `ensamblado/cap6/chapter.js` (B2).

| # | afirmación | antes | después | motivo |
|---:|---|---|---|---|
| 1 | c6-m1-04 | y entender por qué la primera nunca puede usarse para elegir un modelo de pronóstico. | y entender por qué la primera no es una guía fiable para elegir un modelo de pronóstico. | Objetivo del módulo. «Nunca puede usarse» no se sostiene: FPP3 §5.8 dice que el tamaño de los residuales no es una indicación fiable del error de pronóstico verdadero (no que no pueda usarse), y Hyndman y Khandakar (2008, p. 8) dicen que, como suele haber pocos errores fuera de muestra, un método penalizado basado en el ajuste dentro de la muestra suele ser mejor: el propio capítulo elige con AICc (calculado dentro de la muestra) entre modelos de la misma clase. |
| 2 | c6-m1-04 | una confusión de vocabulario que arruina más evaluaciones que cualquier error de cálculo. | una confusión de vocabulario. | maestra (tras los verificadores), verificador A (§3): «arruina más evaluaciones que cualquier error de cálculo» es una comparación de frecuencia sin fuente, del mismo tipo que «el error más común» que la ronda retiró en c6-m1-06 |
| 3 | c6-m1-06 | Reportar la primera como si fuera la segunda es el error más común de los informes de pronóstico, y no produce ningún mensaje de aviso. | Reportar la primera como si fuera la segunda es un error de evaluación, porque el tamaño de los residuales no indica de forma fiable cuánto fallarán los pronósticos verdaderos, y accuracy() no produce ningún mensaje de aviso. | «El error más común de los informes de pronóstico» es una afirmación de frecuencia que ninguna fuente leída sostiene (FPP3 §5.8 solo dice que el tamaño de los residuales no es una indicación fiable de los errores de pronóstico verdaderos). Se sustituye por lo que dice la fuente; lo de «ningún mensaje de aviso» se comprobó ejecutando (c6-m1-60). |
| 4 | c6-m1-07 | el error de pronóstico es una variable aleatoria y con doce observaciones su varianza es enorme. | el error de pronóstico es una variable aleatoria y con doce observaciones fuera de muestra suele haber demasiado pocos errores para concluir con fiabilidad. | «Su varianza es enorme» es un juicio sobre las cifras del simulador que ninguna fuente leída sostiene; Hyndman y Khandakar (2008, p. 8) dicen que suele haber muy pocos errores fuera de muestra para sacar conclusiones fiables, que es lo que la frase necesita. |
| 5 | c6-m1-10 | Ljung–Box, ACF de residuales, Shapiro | Ljung–Box y ACF de residuales; Shapiro–Wilk, solo para la normalidad | Shapiro–Wilk contrasta la normalidad (ayuda de shapiro.test, §Description), que FPP3 §5.4 llama una propiedad útil pero no necesaria de los residuales; no responde a si el modelo capturó la estructura, que lo hacen la autocorrelación (ACF, Ljung–Box). Se separa en la celda. |
| 6 | c6-m1-14 | Las dos primeras preguntas no responden la tercera. | Las dos primeras preguntas no bastan para responder la tercera. | FPP3 §7.5 recomienda el AICc porque tiene el pronóstico por objetivo y dice que su mínimo suele ser el mejor modelo para pronosticar: «no responden» era más fuerte que eso; «no bastan» es lo que sostienen FPP3 §5.4 (comprobar los residuales no es una buena forma de elegir método) y §5.10 (la validación cruzada de series de tiempo). Misma lectura que c5-m9-13. |
| 7 | c6-m1-18 | Un resultado clásico da | Con errores no correlacionados, se obtiene | «Un resultado clásico» es una atribución de estatus sin obra: ninguna fuente leída enuncia la identidad (Cryer y Chan, p. 41, solo dan el divisor n − p de la desviación típica residual). Se sustituye por la condición con que se cumple, que se comprobó (traza de I − H igual a n − k y simulación). |
| 8 | c6-m1-20 | bajo los supuestos habituales: a la varianza irreducible se le suma la incertidumbre de haber estimado $\hat\beta$, en vez de restarse. | aproximadamente, si $x_{n+1}$ se parece a los regresores de la muestra (el factor exacto depende del diseño y del horizonte): a la varianza irreducible se le suma la incertidumbre de haber estimado $\hat\beta$, en vez de restarse. | Cryer y Chan (pp. 203–204) dicen que, con parámetros de regresión estimados, la varianza correcta del error de pronóstico es γ0[1 + 1/n + c(n,l)], con c una función del tamaño muestral y del plazo l, y que depende de la tendencia: con la coseno de periodo 12 el total es 1 + 3/n (= 1 + k/n con k = 3) y con la lineal, 1 + 4/n, no 1 + 2/n. «Bajo los supuestos habituales» da por general una fórmula que solo vale para ciertos diseños. |
| 9 | c6-m1-21 | La razón entre los dos es $\dfrac{1 + k/n}{1 - k/n}$, | Con esa aproximación, la razón entre los dos es $\dfrac{1 + k/n}{1 - k/n}$, | Los pasos 2 y 3 dan σ²(1 − k/n) y, aproximadamente, σ²(1 + k/n) (c6-m1-18 y c6-m1-20): el cociente hereda la aproximación. |
| 10 | c6-m1-25 | El AICc hace exactamente esta corrección, y por eso tampoco basta. El término $2k$ del AIC estima la distancia entre el error de una observación nueva (paso 3) y el de los residuales (paso 2), deducida bajo el supuesto de que el modelo es correcto y para $h = 1$. Sirve para ordenar modelos ajustados sobre los mismos datos —mismo $d$, mismo $D$, misma transformación—, anidados o no, que es para lo que lo usaron los Capítulos 3, 4 y 5. No sirve para estimar cuánto error habrá a doce meses vista, ni para comparar un ARIMA con un ETS o con una red neuronal. | El AICc penaliza el número de parámetros, pero tampoco basta. El término $2k$ del AIC penaliza el ajuste de los residuales con el número de parámetros estimados, una corrección de la misma naturaleza que la de los pasos 2 y 3. Sirve para ordenar modelos de la misma clase ajustados sobre los mismos datos —mismo $d$, mismo $D$, misma transformación—, que es para lo que lo usaron los Capítulos 3, 4 y 5. No sirve para estimar cuánto error habrá a doce meses vista, ni para comparar un ARIMA con un ETS, ni con una red neuronal, que no se basa en un modelo estocástico bien definido. | Ninguna fuente leída dice que el AICc haga «exactamente» la corrección de los pasos 2 y 3, ni que el término 2k «estime la distancia» entre ambos errores «para h = 1»; FPP3 §7.5 y §9.6 presentan el AIC como el ajuste penalizado por el número de parámetros (y el AICc como su corrección de muestra pequeña). Se deja lo que sí consta: penaliza el número de parámetros; «una corrección de la misma naturaleza» es la lectura del capítulo (c6-m1-25, comprobada numéricamente). «Anidados o no» se retira (FPP3 §9.10 dice «de la misma clase»). «Con una red neuronal» se reescribe con lo que dice FPP3 §12.4 (c6-m1-27). Misma lectura que c5-m9-13: el AICc suele elegir bien para pronosticar y no basta para sustituir el error medido fuera de muestra. |
| 11 | c6-m2-62 | El Módulo 3 abre las métricas por las dos más usadas, el RMSE y el MAE, | El Módulo 3 abre las métricas por las dos más usadas entre las que conservan las unidades de la serie, el RMSE y el MAE, | FPP3 §5.8 dice que las dos medidas de error con escala más usadas son el MAE y el RMSE; «las dos más usadas» sin más choca con el Módulo 4, que llama al MAPE la métrica más usada (c6-m4-01). |
| 12 | c6-m2-02 | no tienen parámetros que estimar, se calculan en una línea, y proporcionan la escala en la que leer cualquier otro número. | apenas estiman nada —el naïve y el naïve estacional ningún parámetro, la media y la deriva uno solo—, se calculan en una línea, y proporcionan la escala en la que leer cualquier otro número. | FPP3 §5.3 dice que la media y la deriva sí tienen un parámetro que se estima con los datos (la media; la pendiente), y que solo el naïve y el naïve estacional no involucran ningún parámetro. «No tienen parámetros que estimar» era cierto de dos de los cuatro. Se repite en un comentario del bloque de Python (c6-m2-18, ver observaciones). |
| 13 | c6-m2-02 | # Coinciden con R hasta el ultimo decimal impreso: estos cuatro metodos no # tienen nada que estimar, asi que no hay optimizador que pueda discrepar. | # Coinciden con R hasta el ultimo decimal impreso: estos cuatro metodos se # calculan en forma cerrada (la media y la deriva estiman un numero), asi que no # hay optimizador que pueda discrepar. | redactor, c6-m2-18 (comentario de código, observación del lector A): la media y la deriva sí estiman un parámetro (FPP3 §5.3, como c6-m2-02), aunque en forma cerrada y sin optimizador, que es lo que explica la coincidencia entre R y Python |
| 14 | c6-m2-02 | Módulo 2 empieza por lo más simple: los métodos que no estiman nada y que cualquier modelo debería batir. | Módulo 2 empieza por lo más simple: los métodos que apenas estiman nada y que cualquier modelo debería batir. | redactor, arrastre de c6-m2-02 (cierre del M1, visto en la revisión por HTTP): la media y la deriva estiman un parámetro (FPP3 §5.3); el M2 dice ya «apenas estiman nada» |
| 15 | c6-m2-15 | , y es justo la que el MASE del Módulo 5 pone en el denominador. | , y es la que el MASE del Módulo 5 pone en el denominador según la estacionalidad de la serie: el naïve estacional si la tiene, el naïve si no. | FPP3 §5.8 define el MASE con el naïve para una serie no estacional y con el naïve estacional para una estacional (la ayuda de accuracy, §Details, escala por defecto igual). La escala la fija la estacionalidad, no el método que mejor rinda: «es justo la que» igualaba las dos cosas. |
| 16 | c6-m3-02 | Eso las hace fáciles de interpretar —$18.9$ pasajeros— y inservibles para comparar entre series distintas | Eso permite leerlas en esas unidades —$18.9$ pasajeros— y las hace inservibles para comparar entre series de unidades distintas | FPP3 §5.8: las medidas basadas solo en el error no sirven para comparar entre series con unidades distintas, y dice expresamente que con series de las mismas unidades el MAE sirve; «entre series distintas» sin más era demasiado. Además dice que el MAE es fácil de entender y que el RMSE es más difícil de interpretar: «fáciles de interpretar» para las dos no se sostiene; lo que las dos tienen en común es estar en las unidades de la serie. |
| 17 | c6-m3-02 | y por eso no sirven para comparar entre series. | y por eso no sirven para comparar entre series de unidades distintas. | Misma precisión (FPP3 §5.8) en la frase de cierre del módulo. |
| 18 | c6-m3-02 | y eso impide comparar entre series. | y eso impide comparar entre series de unidades distintas. | Misma precisión (FPP3 §5.8) en la frase de apertura del Módulo 4 (módulo propio de este lector). |
| 19 | c6-m3-06 | En una asimétrica —y toda serie a la que se le aplica un logaritmo tiene predictiva asimétrica al deshacer la transformación— son números diferentes | En una asimétrica —y una serie modelada en logaritmos, con errores normales, tiene al deshacer la transformación una predictiva lognormal, asimétrica— son números diferentes | Cryer y Chan (p. 211) dicen que, si Z es normal, Y = exp(Z) es lognormal, asimétrica y de cola larga a la derecha; no que toda serie a la que se aplique un logaritmo tenga predictiva asimétrica (el «toda» pasa por la hipótesis de normalidad de los errores, que es la del modelo). Cryer y Chan (p. 210) añaden que la media de Y supera a exp de la media de Z salvo en casos triviales. |
| 20 | c6-m3-12 | Si un error del doble de tamaño hace el doble de daño | Como criterio de este curso, si un error del doble de tamaño hace el doble de daño | Decisión D10 del plan: la regla es criterio del curso. Ninguna fuente leída la da (FPP3 §5.8 solo trae las razones de uso del MAE y del RMSE y que minimizan la mediana y la media; Hamilton p. 72 solo habla de la función de pérdida en general); la frase la presentaba sin decir de quién era. |
| 21 | c6-m4-01 | Es la métrica más usada de la industria y la que más decisiones equivocadas ha producido. | La medida porcentual más usada es el MAPE, y falla de dos maneras, que este módulo muestra con números. | FPP3 §5.8 dice que los errores porcentuales se usan con frecuencia para comparar entre conjuntos de datos y que el MAPE es la medida más usada de ellos. «De la industria» y «la que más decisiones equivocadas ha producido» no están en ninguna fuente leída: se retiran las dos afirmaciones de estatus y queda lo que sí se sostiene, con el anuncio de los dos fallos que el módulo desarrolla. |
| 22 | c6-m4-07 | La afirmación que se lee a menudo | La lectura inmediata | «Se lee a menudo» no tiene dónde apoyarse (ninguna fuente leída lo dice, y FPP3 §5.8 dice lo contrario de la afirmación: que el MAPE penaliza más los errores negativos que los positivos). La frase queda como lo que es, una lectura inmediata que el escenario siguiente refuta; misma salida que el Módulo 6 («una afirmación frecuente»), sin atribuir a nadie. |
| 23 | c6-m4-09 | Un equipo evaluado por MAPE aprende a subpronosticar, y lo hace sin saberlo. | En este escenario, un equipo que minimice el MAPE esperado subpronostica: se queda en el valor más bajo, no en la media. | Que un equipo evaluado por MAPE «aprende» a subpronosticar «sin saberlo» es una afirmación de conducta que ninguna fuente leída sostiene (FPP3 §5.8 solo respalda la asimetría, c6-m4-07). La frase pasa a decir lo que el cálculo demuestra: en el escenario de dos valores, quien minimiza el MAPE esperado queda en 100 y no en la media, 150. |
| 24 | c6-m4-10 | el MAPE es infinito; si vale poco, es enorme | el MAPE es infinito o no está definido; si vale poco, es enorme | FPP3 §5.8 dice «infinito o no definido» con un cero (0/0 si además el error es cero) y valores extremos cerca de cero. |
| 25 | c6-m4-11 | cualquier serie de retornos, de variaciones o de saldos cruza el cero constantemente | una serie de retornos, de variaciones o de saldos suele cruzar el cero | «Cualquier … constantemente» es una generalización que ninguna fuente leída da (FPP3 §5.8 solo da la condición: el cero tiene que tener sentido y ningún valor puede estar cerca de cero) y que es falsa en general: una serie de variaciones siempre positivas no cruza el cero. Queda lo que el caso del capítulo muestra. |
| 26 | c6-m4-12 | sigue penalizando más la subpredicción que la sobrepredicción, su cota | con el valor observado fijo —donde el MAPE sí era simétrico— penaliza más la subpredicción que la sobrepredicción del mismo tamaño, su cota | La asimetría vale para errores absolutos iguales con el valor observado fijo; el par intercambiado (real 100 y pronóstico 200, o al revés) da el mismo sMAPE, como dice el comentario del bloque. FPP3 §5.8 presenta el sMAPE como respuesta a la asimetría del MAPE y no afirma que la conserve; el cálculo sí (b_comprueba.R).. maestra (tras los verificadores), J2 del verificador A: «sigue» atribuía al MAPE un castigo mayor a la subpredicción, lo contrario de lo que muestra el módulo (con el pronóstico fijo el MAPE castiga más la sobrepredicción; con el observado fijo es simétrico) |
| 27 | c6-m4-14 | puede acercarse a cero igual que el del MAPE | puede acercarse a cero cuando $y$ y $\hat y$ lo hacen a la vez | FPP3 §5.8 razona que, si y está cerca de cero, ŷ probablemente también, y el sMAPE sigue dividiendo por algo cercano a cero. El denominador \|y\| + \|ŷ\| solo se acerca a cero si lo hacen los dos; en el ejemplo de la TRM (pronóstico de la media, constante en 0.4643) su mínimo es 0.4672, frente a 0.0029 del \|y\| del MAPE: «igual que el del MAPE» no se sostiene. |
| 28 | c6-m4-15 | Se usa en algunas competiciones por costumbre; para decidir algo, la respuesta es el MASE del módulo siguiente. | Se usó en la competencia M3 y está muy extendido, pero Hyndman y Koehler (2006) recomiendan no usarlo; como medida sin escala, suele ser preferible el MASE del módulo siguiente. | FPP3 §5.8 dice que el sMAPE se usó en la competencia M3, que se incluye solo porque está muy extendido y que Hyndman y Koehler (2006) recomiendan no usarlo: «en algunas competiciones por costumbre» era una interpretación de los motivos. FPP3 §5.9 dice que el MASE o el RMSSE suelen ser preferibles como medidas sin escala: «la respuesta es el MASE» era más categórico (el nombre de Hyndman y Koehler solo se da porque FPP3 lo da; se cita a FPP3, no al artículo, que no está en la caché). |
| 29 | c6-m5-01 | Hyndman y Koehler (2006) propusieron dividir el error | Según, Hyndman y Koehler (2006) propusieron dividir el error | La frase atribuía en voz propia al artículo de 2006 (sin texto en la caché) lo que FPP3 §5.8 cuenta que propusieron; se deja la atribución con FPP3 como fuente, citado de forma narrativa («Según Hyndman y Athanasopoulos (2021, §5.8), …»), y no se cita el artículo (D10). |
| 30 | c6-m5-02 | ya no puede acercarse a cero salvo que el entrenamiento se repita exactamente cada $m$ periodos | ya no puede anularse salvo que el entrenamiento se repita exactamente cada $m$ periodos | Al ejecutarlo en R una serie casi periódica (ruido de desviación 0.001) da Q = 0.001, es decir, el denominador SÍ puede acercarse a cero sin que el entrenamiento se repita exactamente: la frase era falsa con «acercarse». Lo cierto es que solo se anula con repetición exacta (c_m5.R, sección [m5-02]). |
| 31 | c6-m5-13 | Por defecto | Suele preferirse | FPP3 §5.9 dice que MASE o RMSSE suelen ser preferibles como medidas sin escala; «Por defecto» es más fuerte que la fuente. Que el curso use el MASE como medida por defecto es una decisión de diseño (c6-m5-63), no algo que FPP3 diga. |
| 32 | c6-m6-05 | En series de tiempo la forma más habitual es la fuga temporal: | En series de tiempo una forma de fuga es la fuga temporal: | Ninguna fuente leída da la frecuencia relativa de las formas de fuga («la más habitual»): se retira la comparación y queda «una forma». La regla que FPP3 §5.10 impone (ninguna observación futura en el pronóstico) respalda lo que esa forma consiste en violar. |
| 33 | c6-m6-06 | Una afirmación frecuente es que la validación cruzada aleatoria sobrestima el desempeño en series de tiempo. Antes de repetirla conviene medirla. | Se plantea que la validación cruzada aleatoria sobrestima el desempeño en series de tiempo. Antes de aceptarlo conviene medirlo. | «Una afirmación frecuente» atribuía una frecuencia que ninguna fuente leída da (FPP3 §5.10 no trata la validación aleatoria). Se deja como hipótesis que el módulo pone a prueba; «el eslogan» de los párrafos siguientes sigue refiriéndose a ella. |
| 34 | c6-m6-07 | El patrón no es el del eslogan. | El patrón no es el que se plantea. | maestra (tras los verificadores), verificador A (§3): «eslogan» supone una afirmación muy repetida, la misma frecuencia sin fuente que se retiró en c6-m6-06 («Una afirmación frecuente» → «Se plantea»). El título del <h3> no se toca (títulos fuera de alcance) |
| 35 | c6-m6-60 | ($6$ de ellos, por encima de cualquier valor anterior) | ($6$ de ellos, por encima de cualquier valor del desarrollo) | Al ejecutarlo en R (c_m6.R, sección [m6-07]): los 6 meses superan el máximo del desarrollo, pero solo 3 de ellos superan además a todos los meses anteriores del propio bloque final; «cualquier valor anterior» se leía como lo segundo. Se escribe lo que se midió. |
| 36 | c6-m6-60 | ), y un modelo que solo sabe interpolar —vecinos en el espacio de los rezagos, una tendencia con indicadoras, un polinomio— no sabe llegar hasta ahí. | ). Los vecinos solo devuelven valores ya vistos y el polinomio se desploma fuera del tramo en que se ajustó: ninguno llega hasta ahí. La tendencia con indicadoras sí extrapola, pero prolonga una recta y se pasa en los $24$ meses. | maestra (tras los verificadores), J1 del verificador A: una tendencia con indicadoras sí extrapola (es lo que hace una recta) y sobrepronostica los 24 meses del bloque final (error medio −0.0841 en log; 8 de sus 24 pronósticos superan el máximo del desarrollo): vR4A_tendencia.out. Los vecinos no pasan del máximo visto y el polinomio se desploma |
| 37 | c6-m6-08 | el $k$-fold se queda corto y el origen móvil promete | el $k$-fold se equivoca hacia el lado seguro —promete más error del que hubo— y el origen móvil promete | maestra (tras los verificadores), J3 del verificador A: «se queda corto», dicho de una estimación del error, se lee como «subestima», lo contrario de lo que pasa; como la intro del simulador |
| 38 | c6-m6-10 | Es más sutil y mucho más común. Se prueban muchos modelos, | Es más sutil. Se prueban muchos modelos, | Ninguna fuente leída da la frecuencia de esta práctica («mucho más común»): se retira. FPP3 §5.8 no la califica; el matiz de la entrada dice qué sí dice. |
| 39 | c6-m6-12 | —el que no estima ningún parámetro—, | —el que no estima ningún coeficiente—, | FPP3 §9.6 cuenta la varianza σ² entre los parámetros del modelo, y al ejecutarlo en R el ARIMA(0,1,0)(0,1,0)_12 estima σ² (el logLik tiene 1 grado de libertad) aunque no estima ningún coeficiente (c_m6.R, sección [m6-12]): «ningún parámetro» era impreciso. |
| 40 | c6-m6-14 | La solución estándar son tres conjuntos, no dos. | La solución que adopta este material son tres conjuntos, no dos. | Ninguna fuente leída llama «estándar» a esta partición: FPP3 §5.8 describe la práctica de separar dos porciones (entrenamiento y prueba) y §5.10 usa la validación cruzada de series para elegir; ninguna presenta un tercer conjunto. Se declara la decisión del material (D10). |
| 41 | c6-m7-08 | porque su error no depende de lo lejos que mire | porque, dentro del primer año, su error no depende de lo lejos que mire | FPP3 (tabla 5.2, en §5.5; y §5.2) da la desviación del error del naïve estacional como σ̂ por la raíz de (k + 1), con k la parte entera de (h − 1)/m: es constante mientras h ≤ m y crece después. «No depende de lo lejos que mire» solo vale dentro del primer año; los doce horizontes del capítulo lo son. |
| 42 | c6-m7-64 | hasta un $10\,\%$ en $h = 12$. | hasta un $11.4\,\%$ en $h = 11$ —en $h = 12$, la columna de la tabla, es un $10\,\%$—. | maestra (tras los verificadores), B4 (J4 del verificador B): el cociente deslizante/expansiva es 1.114 en h = 11 y 1.101 en h = 12; «hasta» se lee como máximo. Cifras leídas de cap6_evaluacion.json (origen_movil.ventanas.*.rmse_h) |
| 43 | c6-m7-07 | Tiene sentido: para acertar | Una explicación plausible: para acertar | maestra (tras los verificadores), B4 (J5 del verificador B): la tabla muestra un patrón, no la causa (la nota del lector ya lo proponía) |
| 44 | c6-m7-23 | # No hay equivalente de tsCV: el bucle se escribe a mano, y eso es bueno | # statsmodels no trae un equivalente de tsCV: el bucle se escribe a mano, y eso es bueno | redactor, c6-m7-25 (comentario de código, observación del lector D): «no hay equivalente» sin decir dónde se lee como general; lo comprobado es que statsmodels 0.14.6 no trae validación de origen móvil (diagnostico/cap6/comprobaciones/r4_software/lectorD/d_statsmodels.out), y el M6 usa TimeSeriesSplit de scikit-learn, que solo reparte índices |
| 45 | c6-m8-01 | A eso se le llama backtesting. | En este capítulo, a eso se le llama backtesting. | Ninguna fuente de la caché trae el término (0 apariciones de «backtest» en FPP3, Cryer y Chan, Hamilton, Shumway, Hyndman y Khandakar ni en las ayudas de forecast y de R): solo el sílabo, que no es obra de la biblioteca. La frase lo daba como nombre general («se le llama»); pasa a ser el nombre que usa el capítulo. |
| 46 | c6-m8-69 | en el RMSE de los doce horizontes de cada origen solo le gana en el $45.9\,\%$ de los orígenes, y | en el RMSE de los doce horizontes de cada origen le gana en $28$ de los $61$ orígenes ($45.9\,\%$), pierde en $16$ y empata en $17$, y | maestra (tras los verificadores), B1 (Medio, verificador B): «solo» y «menos de la mitad» mezclaban empates con derrotas; con los datos (backtest.tabla, RMSE por origen) el SARIMA gana 28, empata 17 (los orígenes en que auto.arima elige el airline) y pierde 16 |
| 47 | c6-m8-69 | $\mathbf{45.9\,\%}$ | $\mathbf{45.9\,\%}$ ($17$ empates) | maestra (tras los verificadores), B1: la tabla ponía el 45.9 % en negrita sin decir que en 17 orígenes los dos hacen el mismo pronóstico |
| 48 | c6-m8-64 | la varianza se estima con $11$ autocovarianzas y es poco fiable | la varianza se estima con las autocovarianzas hasta el rezago $11$ y es poco fiable | maestra (tras los verificadores), B4 (J3 del verificador B): el estimador usa las autocovarianzas de los rezagos 0 a 11, doce en total |
| 49 | c6-m8-67 | Toda su distancia en la tabla agregada cabe dentro del ruido. | Con estos $61$ orígenes, su distancia en la tabla agregada no se distingue del ruido. | redactor, observación del lector D: un contraste que no rechaza no demuestra que la diferencia «quepa» en el ruido; lo exacto es que, con estos orígenes, no se distingue de él (los $p$ de los doce horizontes son ≥ 0.209: r4_software/lectorD/d_dm.out). Sin cifra nueva |
| 50 | c6-m8-67 | ningún horizonte, el SARIMA solo le gana en el $45.9\,\%$ de los orígenes —menos de la mitad— y tarda | ningún horizonte; en los $44$ orígenes en que auto.arima no elige el airline, el SARIMA gana $28$ y pierde $16$, y tarda | maestra (tras los verificadores), B1 (Medio, verificador B): el estudiante leía que auto.arima gana la mayoría de las veces; gana 16 de 61 y empata 17 |
| 51 | c6-m8-12 | pidió y cambia el $p$-valor sin que nadie se entere. | pidió y cambia el $p$-valor: la única señal es el aviso y la línea Forecast horizon = 1 de la salida. | maestra (tras los verificadores), B4 (J2 del verificador B): dm.test emite un aviso y su salida impresa dice «Forecast horizon = 1» (vR4B_software.out); «sin que nadie se entere» solo es cierto si se ignoran las dos señales |
| 52 | c6-m9-01 | Ninguno preguntó si un intervalo del $95\,\%$ contiene | Ninguno comprobó, con pronósticos fuera de muestra, si un intervalo del $95\,\%$ contiene | redactor, observación del lector E: el Capítulo 4 sí midió una cobertura, la del intervalo del 80 % a un mes de la TRM sobre los cambios de la propia muestra (c4-m9-26); lo que ninguno hizo es contarla con pronósticos fuera de muestra, que es lo que hace este módulo |
| 53 | c6-m9-02 | (Winkler score; FPP3, el primer texto de las Lecturas del Módulo 12, secc. 5.9) | (Winkler score) | redactor, observación del lector E: la cita visible (Hyndman y Athanasopoulos, 2021, §5.9) ya dice obra y sección; el paréntesis tecleado lo repetía |
| 54 | c6-m9-61 | ($31.84$): $1.22\sigma$. | ($31.84$): unas $1.2$ veces esa $\sigma$. | maestra (tras los verificadores), B4 (J1 del verificador B): 38.68 / 31.84 da 1.2148, que se lee 1.21; el 1.22 salía de las cifras sin redondear (1.2151). Se dice «unas 1.2 veces», que vale con las dos |
| 55 | c6-m9-08 | La banda de $\pm 1.28\sigma$ se queda del lado equivocado y la de $\pm 1.96\sigma$ todavía alcanza. | Con el centro tan desplazado, el borde de la banda de $\pm 1.28\sigma$ queda casi encima del valor típico, así que cerca de la mitad de los valores cae fuera, y la de $\pm 1.96\sigma$ todavía deja margen. | maestra (tras los verificadores), B3 (Medio, verificador B): con el centro desplazado unas 1.2σ el borde de la banda del 80 % está casi encima del valor típico, no «del lado equivocado»; la cobertura medida es 46.0 % |
| 56 | c6-m9-09 | Segundo: el mejor pronosticando es el peor calibrado. | Segundo: el mejor pronosticando es el peor calibrado de los cuatro modelos. | Sin el acotamiento, el titular es falso con las cifras de la propia tabla (R): la media cubre el 59.4 % al 95 % y el naïve estacional el 46.0 % al 80 %, peor calibrados que el SARIMA; entre los cuatro modelos, en cambio, el SARIMA es el más desajustado a los dos niveles (e_json.out). |
| 57 | c6-m9-63 | El Capítulo 4 advirtió que estos intervalos tienden a quedar demasiado estrechos, | El Capítulo 4 advirtió que los intervalos de un ARIMA tienden a quedar demasiado estrechos, | FPP3 §9.8 (y el Capítulo 4, c4-m9-27) lo dicen de los intervalos de un ARIMA; «estos intervalos» incluía al ETS, que no es un ARIMA. |
| 58 | c6-m9-12 | con el ancho más pequeño, $84.4$— sale caro. | con el ancho más pequeño, $84.4$— sale más caro que el SARIMA. | Con las cifras de R, el Winkler del auto.arima (110.9) es el segundo mejor de los ocho: «sale caro» solo es cierto frente al SARIMA (104.1); su penalización media es 26.5 contra 2.6 del SARIMA (e_json.out). |
| 59 | c6-m9-16 | de los residuales estandarizados, menos del $5\,\%$ nominal, | de los residuales estandarizados, menos del $5\,\%$ nominal —también sin restarles la media, como se construye la banda—, | maestra (tras los verificadores), B4 (J7 del verificador B): el 3.62 % es de residuales centrados, como los calcula el bloque del módulo; con la banda tal como se construye (sin centrar) quedan fuera 6 de 138, el 4.35 %, que sigue por debajo del 5 % (vR4B_trm_colas.out). Sin cifra nueva en la prosa |
| 60 | c6-m10-60 | con el escalón de 1899 que estudió el Capítulo 4. | con el cambio de nivel que la ayuda de R sitúa cerca de 1898 y que el Capítulo 4 modeló como un escalón desde 1899. | maestra (tras los verificadores), B4 (J6 del verificador B): la ayuda de Nile dice «cerca de 1898»; el 1899 es la observación que eligió el Capítulo 4. La cita queda pegada a lo que la ayuda dice |
| 61 | c6-m10-03 | sus intervalos son los peor calibrados, y | sus intervalos son los peor calibrados de los cuatro modelos, y | Sin acotar es falso con la tabla del Módulo 9 (R): la media, el naïve, la deriva y el naïve estacional cubren peor que el SARIMA; entre los cuatro modelos, el SARIMA es el más desajustado a los dos niveles (e_json.out). |
| 62 | c6-m10-04 | que en niveles se comporta como una caminata aleatoria. Si eso es cierto | que en niveles es compatible con una caminata aleatoria. Si eso es cierto | El Capítulo 4 (Módulo 10, c4-m10-114) dice «la TRM es compatible con una caminata aleatoria», no que se comporte como una. |
| 63 | c6-m10-07 | auto.arima, que busca entre decenas de modelos, queda | auto.arima, que recorre por pasos un espacio de muchos modelos, queda | «Decenas» es falso con la búsqueda por defecto (escalonada): ejecutándola en los 37 orígenes de la TRM prueba entre 11 y 17 modelos por origen (e_comprueba.out); la no escalonada probaría 192 en el primero. Hyndman y Khandakar (2008, p. 10) describen el espacio de modelos (480 en su ejemplo estacional) y el recorrido escalonado. |
| 64 | c6-m11-60 | No trata sobre si conviene usar asistentes —conviene, y escriben código de series de tiempo razonable— sino sobre qué hay que comprobar antes de firmar el resultado. | No trata sobre si conviene usar asistentes sino sobre qué hay que comprobar antes de firmar el resultado. | Ninguna obra de la biblioteca trata modelos de lenguaje ni asistentes de IA: «conviene» y «escriben código de series de tiempo razonable» son valoraciones del desempeño de los asistentes sin fuente (decisión D10: lo del taller sobre la IA se reduce a lo que el capítulo muestra). El módulo sigue diciendo qué hay que comprobar antes de firmar. |
| 65 | c6-m11-61 | La conclusión del taller no es desconfiar de todo. Un asistente es rápido y fiable escribiendo el andamiaje —recorrer orígenes, montar tablas, dibujar—, traduciendo entre R y Python, y explicando qué hace una función. Donde falla es exactamente donde falla un estudiante con prisa: en las decisiones que no dan error y que dependen del contexto de los datos. | La conclusión del taller no es desconfiar de todo: el andamiaje —recorrer orígenes, montar tablas, dibujar— y la traducción entre R y Python se pueden delegar, siempre que quien firma ejecute el código y compare cada cifra. Los fallos del taller están en las decisiones que no dan error y que dependen del contexto de los datos. | Ninguna obra de la biblioteca trata asistentes de IA, y el sílabo no se cita: «rápido y fiable escribiendo el andamiaje… y explicando qué hace una función» y «donde falla es exactamente donde falla un estudiante con prisa» son valoraciones del desempeño de los asistentes sin fuente (decisión D10: reducir a lo que el capítulo muestra). Queda la regla del curso (lo que se delega se verifica ejecutando) y lo que muestra el módulo: los fallos no dan error. |
| 66 | c6-m12-65 | Está permitido y es razonable: sirven para el andamiaje, la traducción entre lenguajes y la explicación de funciones. Lo que no se delega es la verificación. | Está permitido, con la declaración de uso que exige la guía del proyecto. Lo que no se delega es la verificación. | «Es razonable: sirven para el andamiaje, la traducción… y la explicación de funciones» es una valoración del desempeño de los asistentes sin fuente (decisión D10: reducir a lo que el capítulo muestra; el sílabo no se cita). Lo que queda es la regla del proyecto, tal como la fija su guía (Htmls_Series/proyecto-pronostico-corte-iii.html: la caja «Puedes usar IA» y la sección «La declaración de uso de IA»), que además exige declarar el uso. |
| 67 | c6-m12-71 | Es el artículo que introduce el MASE y el que argumenta contra el MAPE. | Es el artículo que introduce el MASE y el que recomienda no usar el sMAPE. | El artículo no tiene texto en la caché: lo que se afirma de él es lo que dicen FPP3 y la ayuda de accuracy(). FPP3 §5.12 dice que introdujo el MASE y que revisa las fortalezas y debilidades de los métodos de evaluación (sin decir qué concluye del MAPE); FPP3 §5.8 solo le atribuye la recomendación de no usar el sMAPE y no atribuye al artículo las críticas al MAPE. «Argumenta contra el MAPE» no se sostiene con lo leído. |
| 68 | c6-m12-72 | Diebold &amp; Mariano (1995), «Comparing predictive accuracy», Journal of Business &amp; Economic Statistics 13(3); y Harvey, Leybourne &amp; Newbold (1997) para la corrección de muestra pequeña que aplica dm.test. | Diebold &amp; Mariano (1995), «Comparing predictive accuracy», Journal of Business &amp; Economic Statistics 13; y Harvey, Leybourne &amp; Newbold (1997), cuya prueba modificada es la que aplica dm.test. | §References de la ayuda de dm.test da el volumen 13 y las páginas 253–263 de Diebold y Mariano, sin número de ejemplar: se quita el «(3)», que la ayuda no sostiene (sí lo trae referencias.json, vía Crossref). Para Harvey, Leybourne y Newbold la ayuda solo dice que dm.test implementa «la prueba modificada» que proponen; que esa modificación sea una «corrección de muestra pequeña» no lo dice ninguna fuente leída (el artículo no tiene texto en la caché). |

### En el texto del ciclo (3, a mano en `ensambla_cap6.py`)

| dónde | antes | después | motivo |
|---|---|---|---|
| etapa 2 · Con qué | Cuestan una línea y no estiman nada. | Cuestan una línea y, para el pronóstico puntual, estiman como mucho un parámetro (la media o la deriva). | FPP3 §5.3: la media y la deriva estiman un parámetro; el naïve y el naïve estacional, ninguno (lector D; mismo cambio que `c6-m2-02`) |
| etapa 4 · vuelta | …falla y la del 95 % no, hay **sesgo** y el problema está en el modelo… | …falla y la del 95 % no, puede haber **sesgo**, y entonces el problema está en el modelo… | ninguna fuente leída da la regla; simulando, el patrón aparece también sin sesgo con errores uniformes (74 % y 100 %) (`r4_software/lectorD/d_cobertura.out`) |
| frase que presenta el ciclo | una cobertura que falla solo en el nivel estrecho no se arregla tocando el intervalo, se arregla volviendo al modelo. | una cobertura que falla solo en el nivel estrecho puede señalar un sesgo del modelo, y entonces no se arregla tocando el intervalo, sino volviendo al modelo. | mismo motivo; FPP3 §5.5 ofrece intervalos por remuestreo cuando la normalidad no es razonable, así que un fallo de forma sí se trata en el intervalo |

## Pendientes

- **c6-m12-74** · Shumway y Stoffer (4.ª ed., 2017) tratan el pronóstico con modelos ARMA y con modelos integrados para series no estacionarias; en la 3.ª edición (2011) son las secciones 3.5 y 3.7 del capítulo 3, y la numeración de la 4.ª puede ser otra.
  - motivo: La 4.ª edición (2017), la que cita el curso, no está en la caché: no puede comprobarse qué trata ni cómo numera sus capítulos. De la 3.ª (parcial, 2011) se leyeron la sección 3.5, que titula «Forecasting» y supone un proceso estacionario con parámetros conocidos, y la 3.7, que titula «Integrated Models for Nonstationary Data» y da el pronóstico de los modelos integrados (pp. 108 y 141–143 impresas). La prosa ya dice la numeración de la 3.ª como tal y que la de la 4.ª puede ser otra; Shumway (3.ª) no se cita a la vista. Mismo patrón que c5-m11-56 y c4-m10-77.

## Filas del diagnóstico que salen del inventario

| id | por qué |
|---|---|
| c6-m4-20 | La R1 reescribió ese comentario del bloque Python (E1 de R1_cambios.md): ya no dice que la asimetría del sMAPE «aparece al promediar»; ahora la muestra en una sola observación con el valor real fijo (66.6667 frente a 40.0) y explica que el par intercambiado empata. Lo que dice la prosa queda registrado en c6-m4-12 (propia, comprobada en R). |
| c6-m6-03 | La R1 retiró la frase: el Módulo 6 ya no habla del sílabo ni de «el reparto que menciona el syllabus del curso»; la plantilla actual no contiene «sílabo» ni «syllabus» (comprobado en templates_4_6.html). |
| c6-m7-02 | la R3 retiró la atribución al sílabo: la frase dice hoy «la alternativa temporal a la validación cruzada aleatoria del Módulo 6» (remisión interna, sin atribuir); los nombres del procedimiento los cubre c6-m7-60 |
| c6-m7-11 | la R3 sacó la regla del «doble de daño» del ciclo (la etapa 1 ya no la repite): vive en el M3 (c6-m3-12) y sigue siendo criterio del curso (D10) |
| c6-m8-16 | la R1 rehízo el bloque Python y ya no dice que el término común «se cancele»: ahora explica por qué la pérdida cuadrática NO lo cancela, d = (e1 − e2)(e1 + e2), una identidad algebraica dentro de comentarios de código (sin marcar; comprobada en r1_comprobaciones.py) |
| c6-m10-12 | La R1 retiró la frase («con pocos orígenes y horizontes largos, Diebold–Mariano también se queda sin datos», que era falsa para este caso): la nota del hueco explica ahora que a h = 12 con m = 12 los dos pronósticos son el mismo (c6-m10-61 y c6-m10-10). |
| c6-m11-01 | La R3 retiró «La semana 15 del curso es un taller de pronóstico asistido por IA» y la cita del borrador del sílabo; la frase que la sustituyó («Un análisis de pronóstico hecho con ayuda de un asistente de IA tiene que quedar verificado…») está registrada como propia en c6-m11-60. |
| c6-m11-11 | La R1 quitó «las 260 cifras contrastadas»; el aviso dice ahora que las cifras de los comentarios se contrastan con un script, sin número. |
| c6-m12-33 | La R1/R2 corrigieron la retro: ahora dice «cuatro de los cinco» montajes con optimismo, de acuerdo con la tabla del M6. |
| c6-m12-34 | La retro del distractor de TimeSeriesSplit se corrigió: ahora dice que el entrenamiento crece y que cada bloque de prueba es contiguo, posterior y de tamaño fijo (la frase «su ventana de prueba crece de tamaño y no fija el horizonte» ya no existe). |
| c6-m12-40 | La R1 corrigió las fechas del Nilo: la frase «ese tramo empieza justo después del escalón de 1899» ya no existe en el quiz. |

## Correcciones tras los verificadores (2026-12-03)

Los dos verificadores independientes no hallaron **ningún error con cita visible** que enseñe lo contrario de su
fuente. `R4_verificacion_A.md` (M1–M6) firmó 114 de 117: dejó sin firmar tres `propia` (J1–J3, dos Medios).
`R4_verificacion_B.md` (M7–M12 y armazón) firmó 111 de 114: dejó sin firmar dos Medios (empates del M8, banda del M9).
Los dos anotaron además una docena de Bajos. La sesión maestra decidió las correcciones y el redactor las aplicó.

**Firmas.** `comprobaciones/r4_firmas.py`, adaptado del cap. 5 (lotes A y B, sin retiradas), puso las 225 firmas
sobre el contenido que se leyó. Después vinieron las correcciones, que siguen esta cadena reejecutable:
`r4_reune.py` → **`r4_ediciones_maestra.py`** (nuevo) → `r4_marca.py` → `ensambla_cap6.py` → `r4_registro.py`.
`r4_ediciones_maestra.py` edita `r4_entradas.json` (fuera de git) y `r4_marcas.json` sin escribir ningún literal ni
añadir ninguna fuente. Las cifras nuevas de la prosa (28, 17, 16 y 44 del M8; 11.4 % en h = 11 y 10 % en h = 12 del
M7) las lee de `cap6_datos.js` y `cap6_evaluacion.json`, y aborta si no son las esperadas. La retro y la pista del quiz
del M8 se corrigieron a mano en `ensamblado/cap6/chapter.js`.

| hallazgo | gravedad | lo hecho |
|---|---|---|
| A1 · J1 · c6-m6-60 | Medio (A) | La tendencia con indicadoras «solo sabe interpolar» era falso: sí extrapola y sobrepronostica los 24 meses del bloque final. La frase dice ahora: «Los vecinos solo devuelven valores ya vistos y el polinomio se desploma fuera del tramo en que se ajustó: ninguno llega hasta ahí. La tendencia con indicadoras sí extrapola, pero prolonga una recta y se pasa en los 24 meses» (redacción de A; `vR4A_tendencia.out`). Afirmación y nota, con las cifras |
| A2 · J2 · c6-m4-12 | Medio (A) | El «sigue» atribuía al MAPE un castigo mayor a la subpredicción. Ahora dice: «con el valor observado fijo —donde el MAPE sí era simétrico— penaliza más la subpredicción que la sobrepredicción del mismo tamaño» |
| A3 · J3 · c6-m6-08 | Bajo (A) | «el k-fold se queda corto» pasa a «se equivoca hacia el lado seguro —promete más error del que hubo—», como la intro del simulador |
| A4 · c6-m1-24 | Bajo (A) | La cita del título en negrita del recuadro del AICc repetía la de la frase siguiente. **Se fundió:** el título queda sin marca; la fila c6-m1-24 del inventario la cubre c6-m1-25 (§7.5, firmada), y los cambios de prosa del recuadro viajan con c6-m1-25. La cita del «Objetivo» del M2 se queda |
| A4 · c6-m3-09 | Bajo (A) | Cada mitad lleva su cita visible: el MAE con Cryer y Chan p. 211 y el RMSE con la p. 191, que A leyó y lo sostiene. Las dos fuentes ya estaban en el registro |
| A4 · M1, frase sin marca | Bajo (A) | Fuera «que arruina más evaluaciones que cualquier error de cálculo» (comparación de frecuencia sin fuente) |
| A4 · c6-m6-07 | Bajo (A) | «El patrón no es el del eslogan» pasa a «El patrón no es el que se plantea». El título `<h3>` («…más fina que el eslogan») no está en prosa marcada y no se tocó; la retro del quiz del M6 también dice «eslogan» (anotado para la R5) |
| B1 · c6-m8-69, c6-m8-67 y la tabla del M8 | Medio (B) | Frente a `auto.arima`, el SARIMA gana 28 de los 61 orígenes (45.9 %), pierde 16 y empata 17. Los 17 empates son los orígenes en que `auto.arima` elige el *airline*. El párrafo dice que en esos 44 orígenes el SARIMA gana 28 y pierde 16. La tabla dice «45.9 % (17 empates)». Las cifras se leen de `backtest.tabla` (RMSE por origen), con la cuenta que ya hace el simulador |
| B2 · quiz del M8 (`chapter.js`) | Alto (B, fuera del lote) | La retro de la opción correcta decía que `auto.arima` «gana en más orígenes de los que pierde», y era falso. Ahora calcula en ejecución, de los datos, cuántos orígenes gana cada uno y en cuántos dan el mismo pronóstico (28, 16 y 17). La pista ya no dice que el 45.9 % contradice la tabla: pide mirar los tres $p$-valores y los empates. No se movieron opciones ni clave: la correcta sigue siendo la primera (por HTTP) y `audita_posicion_correcta.py` sigue en verde. La retro de la última opción («diseñado precisamente para errores autocorrelacionados») queda para la R5 |
| B3 · c6-m9-08 | Medio (B) | Antes decía que la banda de ±1.28σ «se queda del lado equivocado». Ahora: «Con el centro tan desplazado, el borde de la banda de ±1.28σ queda casi encima del valor típico, así que cerca de la mitad de los valores cae fuera, y la de ±1.96σ todavía deja margen» (FPP3 §5.5, `con-matiz`). Sin cifra nueva |
| B4 · c6-m9-61 | Bajo (B) | «$1.22\sigma$» pasa a «unas $1.2$ veces esa $\sigma$»: 38.68 / 31.84 da 1.21, y el 1.22 salía de las cifras sin redondear |
| B4 · c6-m8-12 | Bajo (B) | «sin que nadie se entere» pasa a «la única señal es el aviso y la línea `Forecast horizon = 1` de la salida» (`vR4B_software.out`) |
| B4 · c6-m8-64 | Bajo (B) | «con 11 autocovarianzas» pasa a «con las autocovarianzas hasta el rezago 11» (son doce, de los rezagos 0 a 11) |
| B4 · c6-m7-64 | Bajo (B) | Ahora: «hasta un 11.4 % en h = 11 —en h = 12, la columna de la tabla, es un 10 %—». Las dos cifras se leen de `origen_movil.ventanas.*.rmse_h` |
| B4 · c6-m7-07 | Bajo (B) | «Tiene sentido:» pasa a «Una explicación plausible:» (la tabla muestra un patrón, no una causa) |
| B4 · c6-m10-60 | Bajo (B) | Antes la cita de `?Nile` iba pegada a «el escalón de 1899». Ahora la frase dice «con el cambio de nivel que la ayuda de R sitúa cerca de 1898 [cita] y que el Capítulo 4 modeló como un escalón desde 1899». La marca acaba en la cita y el veredicto pasa de `con-matiz` a `respaldada` |
| B4 · c6-m9-16 | Bajo (B) | El 3.62 % de la frase es de residuales centrados, como los calcula el bloque del módulo: se queda. La frase añade que «también sin restarles la media, como se construye la banda» queda menos del 5 % fuera (4.35 %, `vR4B_trm_colas.out`; sin cifra nueva en la prosa) |
| B4 · J8 · notas de c6-m8-07 y c6-m10-09 | Bajo (B) | Fuera «es el fundamento de Diebold y Mariano (1995)» y «de muestra pequeña». La segunda nota describe ahora el factor del código de `dm.test`, que depende de $n$ y $h$ (comprobado por B) |

**Con esto** quedan 230 entradas: 48 `respaldada`, 67 `con-matiz`, 114 `propia` y 1 `pendiente`. Hay 129 citas
visibles: sale la del título del AICc y entra la de la p. 191. En el registro quedan 239 literales (salen los dos de
c6-m1-24), y en las plantillas, 68 cambios de prosa. **Firmas: 213 de 230.** Quedan **17 por firmar**
(`comprobaciones/r4_por_firmar.txt`): las 6 que no se firmaron y 11 cuya firma retiró `r4_registro.py` porque cambió
lo firmado (prosa o nota).
- **Lote A (5):** c6-m3-09, c6-m4-12, c6-m6-07, c6-m6-60, c6-m6-08.
- **Lote B (12):** c6-m7-64, c6-m7-07, c6-m8-07, c6-m8-69, c6-m8-64, c6-m8-67, c6-m8-12, c6-m9-61, c6-m9-08,
  c6-m9-16, c6-m10-60, c6-m10-09.

`audita_citas.py` falla solo con los 5 F08 de las citables de esa lista (c6-m3-09, c6-m8-07, c6-m9-08, c6-m10-60 y
c6-m10-09). Esta sección sustituye lo dicho en «Lo que no cierra» (puntos 1 y 2: los empates del M8, el 1.22σ y las
citas del AICc) y en las dudas 1 a 4.

## Lo que no cierra

1. **Sin firmar en el registro.** Las 116 entradas citables esperan `verificado_por` (F08); las 114 `propia` y la
   `pendiente` también deben leerlas los verificadores. El redactor no leyó cada pasaje: miró a mano los cambios de
   prosa sobre la plantilla y la página por HTTP; el resto es la lectura de los lectores, comprobada mecánicamente (el
   literal está en su página o sección). `r4_firmas.py` está copiado del cap. 5 sin adaptar.
2. **Lo que los lectores señalaron y no se tocó** (decisiones abiertas, ninguna introduce un error):
   - M8, «el SARIMA solo le gana en el 45.9 % de los orígenes —menos de la mitad—» (dos veces): es cierto, pero sugiere
     que `auto.arima` gana la mayoría; con los datos, el SARIMA gana 28, empatan 17 (cuando `auto.arima` elige el
     *airline*) y `auto.arima` gana 16 (`d_empates.out`). El lector D propone un texto con el 17 que ya está en el
     párrafo; se dejó para la maestra porque cambia la lectura del simulador (cadena JS) y la retro del quiz.
   - M9, «desplazado 38.68 … σ media 31.84: 1.22σ»: con las dos cifras a la vista el cociente es 1.21 (el 1.22 sale
     del JSON sin redondear). Es una cifra del generador: no se tocó a mano.
   - Etapa 5 del ciclo: «si avisa, `varestimator = "bartlett"`» no cubre el caso $d_i \equiv 0$ (Bartlett también
     falla); el M10 lo explica. Opcional, no se añadió.
   - Comentario del bloque R del M3 («sus cuatro ultimos, mucho mayores»): el cuarto (55.56) cae dentro del rango del
     naïve estacional; defendible frente al menor (32). Sin cambio.
   - Comentario de `TimeSeriesSplit` (M6): cierto; con `test_size=1, gap=h-1` scikit-learn daría un horizonte $h$ por
     origen. Mejora opcional.
   - La celda «Interpretable» de las filas MAE y RMSE de la tabla de la TRM (M4): FPP3 §5.8 dice que el RMSE es más
     difícil de interpretar; vale en el sentido «en las unidades de la serie».
   - FPP3 §5.5/§9.8 ofrecen el intervalo por remuestreo (`c6-m9-17` no lo menciona).
   - Una cita visible en el cuadro «Objetivo» del M2 (`c6-m2-01`; ningún objetivo de los caps. 1–5 lleva cita) y otra
     en el título en negrita del recuadro del AICc (`c6-m1-24`). Se ven bien a 1200 y 375 px (capturas `m2-objetivo-*`,
     `m1-aicc-*`); el lector A deja la alternativa de quitarlas.
   - Las viñetas del resumen del M10 (`c6-m10-80` a `c6-m10-92`) repiten afirmaciones registradas en sus módulos con
     el mismo pasaje: se marcaron porque es lo que el estudiante lee al cerrar; se pueden desmarcar sin perder
     cobertura.
   - Las Lecturas de FPP3 llevan cuatro citas visibles a FPP3 seguidas, redundantes con el texto (como la tabla de
     lecturas del cap. 5).
   - Una sola marca por id: el comprobador rechaza dos `data-afirma` iguales (el encargo decía lo contrario), así que la
     fórmula en bloque del sMAPE (M4) y la del puntaje de Winkler (M9) quedan sin marca, y la primera frase del
     recuadro del M3.
3. **Datos (no se ven):** `SERIES_CAP6.nilo.fuente` dice «Cobb (1978) (datasets de R)», cuando `?Nile` da como fuente a
   Durbin y Koopman (2001) (§Source) y a Cobb solo para el cambio aparente (`precalculo/genera_datos.R`, l. 71; el cap. 4
   igual, `c4-m0-05`). La fecha de consulta de la TRM del JSON es la del cap. 4. No se regeneraron datos.
4. **Para la R5** (24 anotaciones en `para_r5` de `r4_entradas.json`). Lo falso o impreciso que vieron en lo que esta
   ronda no toca:
   - **Quiz del M8**: la retro de la opción correcta dice que `auto.arima` «gana en más orígenes de los que pierde»; con
     los datos gana 16, pierde 28 y empata 17 (lector D, `d_empates.out`; el lector E lo leyó con el 45.9 % sin ver los
     empates y no lo halló falso). Y «Diebold–Mariano está diseñado precisamente para errores autocorrelacionados»
     atribuye un propósito al artículo sin texto.
   - **Quiz del M5**: el MASE, «la única» métrica que se lee sin unidades (MAPE, sMAPE y RMSSE tampoco las tienen).
   - **Quiz del M4 (Q3)**: el denominador del sMAPE «también se acerca a cero»; en el ejemplo de la TRM no (mínimo 0.4672
     frente a 0.0029).
   - **Quiz del M9**: «la banda de ±1.28σ no llega» es impreciso (cubre el 46.0 %).
   - **Taller del M11**: el aviso de las «22 cifras … 11 mal» sin registro y lo que dice de los asistentes («están
     prediciendo la salida») sin obra; la retro del paso 3 atribuye el rechazo de la raíz unitaria a $k < m$ sin fuente;
     la retro del paso 2 da para el AICc con distinto $d$ una razón (el $n$ efectivo) distinta de la de FPP3 §9.6; la
     nota «Por qué estos seis errores» es historia del material.
   - **E1 y E2**: «el naïve estacional, que no estima nada» (para el intervalo estima $\sigma^2$); «la comparación entre
     series con MAPE no significa nada» es más fuerte que FPP3 §5.8.
   - La nota de `tres-casos` dice «las cuatro métricas del selector» y la prosa del M10 «las cinco métricas puntuales».
5. **La `pendiente`** (`c6-m12-74`, Shumway 4.ª) impide `audita_citas.py --cierre`, como en los caps. 2–5.
6. **No se hizo**: no se reejecutaron los guiones de `r4_software/`; el puerto 8765 lo ocupaba otra sesión (un
   servidor de otro curso, «Material html»): la revisión por HTTP se corrió en el **8766** (`PUERTO_HTTP=8766`), con el
   Chrome sin ventana en el 9278; los dos se cerraron.

## Comprobaciones

Tras las correcciones de los verificadores (salidas reescritas):

| qué | resultado | salida |
|---|---|---|
| `python3 precalculo/verifica_todo.py` | 11 de 12; falla solo «ninguna cita de memoria», por los 5 F08 | `r4_verifica_todo.out` |
| `python3 precalculo/audita_citas.py` | 5 hallazgos, los 5 F08 de las citables por firmar (c6-m3-09, c6-m8-07, c6-m9-08, c6-m10-60, c6-m10-09); ningún otro código. A02: las 10 notas del cap. 1, anteriores | `r4_audita.out` |
| `python3 precalculo/genera_referencias.py --comprobar` | 6 capítulos sin cambios (129 citas en el 6) | `r4_referencias.out` |
| `python3 precalculo/prueba_audita_citas.py` | 29 inyecciones, todas detectadas con su código | `r4_prueba_audita.out` |
| `audita_citas.py --uso-comprobar` | `uso_fuentes.json` al día (regenerado con `--uso`) | (en `r4_verifica_todo.out`) |
| `MPLBACKEND=Agg python3 precalculo/verifica_bloques_cap6.py --html …capitulo-6…` | 509 de 509 cifras (170 de 170 marcas `#>`), 0 avisos de convergencia, 0 bloques con discrepancias | `r4_bloques.out` |
| `audita_posicion_correcta.py` | ningún instrumento concentra las correctas (también tras tocar la pregunta del M8) | `r4_audita_posicion.out` |
| `compila_tailwind.py --comprobar` | al día (dentro de `verifica_todo.py`) | `r4_verifica_todo.out` |
| cadena entera (`r4_reune` → `r4_ediciones_maestra` → `r4_marca --comprobar` → `ensambla_cap6`) y `comprueba_ensamblados.py` | misma huella antes y después; plantillas iguales a las que escribe el guion; caps. 4, 5 y 6 idénticos dos veces; `git diff --stat Htmls_Series/` solo el cap. 6 | `r4_cadena.out` |
| `r4_registro.py` | 230 entradas, 239 citas comprobadas contra la caché; 213 firmas conservadas, 11 retiradas | (en este documento) |
| `r4_inventario.py` | 332 filas (273 − 11 + 70 nuevas); c6-m1-24, registrada en c6-m1-25 | `r4_inventario.out` |
| `r4_sin_literales.py` / `sin_literales_diagnostico.py` | 0 (238 literales en 101 archivos) / 0 (449 archivos) | `r4_sin_literales.out`, `r4_sin_literales_diagnostico.out` |
| `r3_minutos.py` | abierto/declarado entre 0.98 y 1.07; ninguno a 3 min de lo declarado; `courseData` sin tocar | `r4_minutos.out` |
| por HTTP (`r4_revisa.js`, puerto 8766, CDP 9278, cerrados) | los 12 módulos a 1200 y 375 px: 0 errores de consola, 0 `.katex-error`, 0 «$» sueltos, nada que desborde; 230 marcas y 129 citas, ninguna vacía, sin enlace ni con el enlace roto; listas de fuentes visibles en los 11 módulos que citan; la del capítulo (6 obras) en el M12; el pie generado (4 obras). La pregunta del M8 del quiz: una sola correcta, la primera, y su retro dice 28, 16 y 17 | `r4_revisa.out` |
| capturas (`r4_capturas.js`) | recuadro del AICc (ya sin cita en el título), objetivo del M2, tabla del M5, Lecturas y lista del capítulo, a 1200 y 375 px | `diagnostico/cap6/capturas/r4/` (fuera de git) |

## Qué hay que copiar a la copia principal al publicar

`bibliografia/_local/` no está en git y no se regenera desde git. Al fusionar a `main`, copiar desde esta worktree:

- `bibliografia/_local/citas/cap6.yml` (los 241 literales: sin él, F05 «no comprobable aquí»);
- `bibliografia/_local/herramientas/cap6/` (encargo, propuestas, `r4_reune.py`, `r4_entradas.json`, guiones originales
  de los lectores con los `.rds` del lector D);
- las cinco ayudas nuevas de `bibliografia/_local/web/hyndman2026forecast/`: `dm.test.txt`, `tsCV.txt`,
  `accuracy.forecast.txt`, `meanf.txt` y `BoxCox.txt` (sus huellas están en `instantaneas.yml`; también se pueden
  regenerar con `extrae_fuente.py --doc hyndman2026forecast forecast::<tema>` si el forecast instalado es el 9.0.2).

## Dudas para la sesión maestra

1. **Verificadores**: dos, como en el cap. 5 (p. ej. A = M1–M6 y B = M7–M12 y el armazón), sobre las 231 entradas;
   después, adaptar `r4_firmas.py` (copiado sin tocar) y volver a correr `r4_registro.py`.
2. **M8, empates con `auto.arima`**: ¿se reescribe el «menos de la mitad» con los 17 empates (texto del lector D en
   `observaciones` de `r4_entradas.json`), o se deja para la R5 junto con la retro falsa del quiz?
3. **Citas en el cuadro «Objetivo» del M2 y en el título del recuadro del AICc del M1**: ¿se aceptan o se mueven?
4. **El 1.22σ del M9** y la fuente del Nilo en el JSON de datos: ¿al generador en la R5, o ahora?
5. **El resumen del M10**: ¿se quedan marcadas sus viñetas (13 entradas) o se desmarcan por repetir los módulos?
6. **Las tres afirmaciones sobre los asistentes de IA** que quedan en el taller (R5) y la «regla del curso» que las
   sustituye en el M11 expositivo (`c6-m11-61`, `propia`): ¿es esa la redacción que quiere Javier?
