---
tipo: diagnostico
curso: 20948
capitulo: 6
fecha: 2026-12-08
estado: triado, sin aplicar
---

# Relectura de par del capítulo 6 (2026-12-08)

Pendiente de la §9 de [[PLAN_Mejora_Cap6]]: «una relectura completa del capítulo ya corregido por un par que no
haya visto ninguna ronda». Dos lectores de contexto limpio (subagentes, Opus 5.5), sin el plan ni las rondas:
**A** los módulos 1–6 y **B** los 7–12, sobre `Htmls_Series/capitulo-6-pronostico-evaluacion.html` tal como está
publicado (gh-pages `ac92b82`). Ninguno editó nada.

Los dos reejecutaron en R el código de sus módulos y cotejaron con `DATOS_CAP6`: **ninguna cifra mal, ninguna
fórmula mal, ningún bloque que no haga lo que dice la prosa** (B corrió además `verifica_bloques_cap6.py`, 833/833).
Lo que hallan es de **interpretación**: conclusiones más fuertes que lo que los datos muestran, comparaciones entre
cosas que no miden lo mismo, y unidades.

**24 hallazgos: 0 altos, 8 medios, 16 bajos.** «Confirmado» = lo comprobé yo en el capítulo o en su JSON; «R» =
la corrección necesita una cifra nueva de `genera_cap6.R` (ninguna cifra a mano); el resto se arregla en la prosa con
cifras que ya están en el capítulo.

## Medios

| # | Dónde | Qué está mal | Corrección propuesta | Triaje |
|---|---|---|---|---|
| A1 | M6, tabla del k-fold (columna «Bloque final (real)»), código y ejercicio de Japón | Para la regresión sobre rezagos y los vecinos, el «bloque final» se evalúa **a un paso con rezagos observados**; para el polinomio y las indicadoras, a 1–24 pasos. Los optimismos no son comparables entre filas, y «con la regresión no pasa» sale de comparar un error a un paso con otro a 24 meses. El lector estima, recursivo a 24 meses, RMSE 0.0855 en vez de 0.0391. | Calcular en el generador el pronóstico recursivo a 24 meses para los dos modelos con rezagos (o reetiquetar la columna «a un paso / a 1–24 pasos») y reescribir la conclusión. | **R**; el más serio: el M6 enseña la lección sobre esta tabla |
| A2 | M1, 10.155 frente a 18.92 («1.86 veces») y paso 5 de la derivación | El 1.86 mezcla dentro/fuera de muestra con horizonte. A igual horizonte (h = 1) el RMSE fuera de muestra es 10.35: razón 1.02, la que predice la fórmula del paso 4 (1.014). El resto es horizonte (22.61 a h = 12). Atribuirlo a «un régimen que cambia» no tiene respaldo. | Dar los dos números a h = 1 y presentar el 1.86 como efecto del horizonte. El mensaje del módulo se mantiene. | **Confirmado** (`origen_movil.ventanas.expansiva.rmse_h[0]` = 10.3506); prosa |
| A3 | M1, M2, M3 y eje del simulador | Dice «10.155 pasajeros», «18.9 pasajeros», «Error (pasajeros)»; AirPassengers está en **miles** (lo dice el M5 y la ficha del JSON). Además «sobre log(AirPassengers) … 10.155» confunde: el 10.155 está en la escala original. | «miles de pasajeros» en los nueve sitios y en el eje; aclarar «ajustado sobre el logaritmo y evaluado en la escala original». | **Confirmado** (`"unidad":"miles de pasajeros"`; 9 «pasajeros» + eje); prosa |
| B1 | M11, regla «comprobar que la columna del número de observaciones es constante» y fila de la lista de verificación | En statsmodels por defecto `nobs` vale 100 con d = 0, 1 y 2 aunque los AIC no sean comparables: la regla pasa justo cuando falla. Solo sirve con `simple_differencing=True` o en R. | «Comprobar que todos los modelos tienen el mismo d y D; en R lo delata el nobs, en statsmodels solo con `simple_differencing=True`». | Prosa (el propio código lo muestra) |
| B2 | M8 «el SARIMA se desploma al quinto puesto»; M9 «el mejor pronosticando es el peor calibrado» | Ordena coberturas al 95 % sin incertidumbre: con 61 orígenes solapados el error típico ronda 2.8 puntos o más; las desviaciones de 1–3 puntos no se distinguen. Lo robusto es el 80 % del SARIMA (91.7 %). El 94.3 % del ETS compensa horizontes (87 % a 100 %). | Una frase con el error típico de una cobertura y matizar: al 95 % no se distinguen; el desajuste claro del SARIMA es el del 80 %. | **R** para el error típico (y, si se quiere, por bloques); prosa |
| B3 | M9, cuadro del supuesto de normalidad | Los recuentos de cola son diminutos (TRM: 5 fuera de ±1.96 y 3 fuera de ±2.576 con n = 138); no sostienen «cubre de más» ni «lo que falla es el 99 %». El airline, que «aguanta», tiene los mismos porcentajes de cola (6.25 % y 2.08 %) y JB p = 0.0733. | Apoyar el contraste entre series en Shapiro, curtosis y asimetría; decir que los recuentos son demasiado pocos; matizar «aguanta». | **Confirmado** (`normalidad` del JSON); prosa |
| B4 | M8, simulación de DM en Python | Con sesgo 3 los MSE esperados difieren un 2 %: no hay diferencia real que DM «deje de detectar», y sin término común también rechaza poco (≈ 13 %, según el lector). La demostración mezcla un efecto minúsculo con la lección «el término común infla Var(d)». | Subir el sesgo (6 o 10) e imprimir en el mismo bucle las dos tasas, con y sin término común. | **R/Python**: cambia un bloque y sus salidas (verificador de bloques) |
| B5 | M11, quiz del taller, Paso 10 | El paso reajusta con el orden del Paso 3, que el taller invalida; la retro dice «nada en lo que hace» sin mencionar que hereda el error. Un estudiante atento puede defender «Corregirlo». | Añadir a la retro que el paso no introduce un error nuevo pero hereda el orden del Paso 3. | Prosa; **decisión de Javier** si la omisión era deliberada |

## Bajos

| # | Dónde | Qué está mal | Corrección propuesta | Triaje |
|---|---|---|---|---|
| A4 | M6, «lo que engaña no es el reparto al azar» | Generaliza desde una serie, un reparto y una semilla; el k-fold aleatorio sí es fuga por la definición del propio módulo. | «En AirPassengers y con estos cinco modelos, el origen móvil promete tanto de más; lo que domina es la extrapolación». | Prosa; enlaza con A1 |
| A5 | M5, «las que se quedan en 1 … se pueden comparar» | La invariancia a la escala es necesaria, no suficiente (el MAPE y el sMAPE fallan, M4). | «Invariantes a la escala, condición necesaria para comparar». | Prosa |
| A6 | M4, fila de la mediana de los \|pᵢ\| (116.73 %) | «Un solo dato arrastra la media», pero la mediana ya pasa de 100 %. | «El mes típico ya pasa de 100 %; un solo mes lleva el MAPE a cuatro cifras». | Prosa |
| A7 | M4, MASE 0.6062 | El bloque de código no la calcula. | Añadir el cálculo en R y Python. | **R/Python** (bloque nuevo, verificador) |
| A8 | M1, «1 de los 11 orígenes» | Los 11 son una muestra semestral de los 61 y no se dice; en los 61 pasa en 9 (cálculo del lector). | Decir de dónde salen los 11; si se quiere, el dato de los 61. | Prosa; **R** si se añade el 9 |
| A9 | M2, «confirma que la estacionalidad es la estructura dominante» | Inferencia fuerte para una partición. | «Es coherente con una estacionalidad fuerte». | Prosa (por confirmar) |
| B6 | M9, intro del simulador de cobertura | «con el que se abre» sin antecedente claro. | Reescribir con el nivel y los horizontes. | Prosa |
| B7 | M10, resumen, fila del M6 | Oración mal construida. | Reescribir. | Prosa |
| B8 | M9, tabla de intervalos | Negrita en 96.7 (STL) en la columna del ancho, pero el más estrecho es auto.arima (84.4), como dice la prosa. | Negrita donde corresponde o explicar el criterio. | **Confirmado**; marcado |
| B9 | M10, «seis métodos que empatan» | El mismo recuadro dice que el naïve gana a la media y al naïve estacional con p < 0.0001. | «cuatro métodos que empatan». | Prosa |
| B10 | M8, «deja de ganar a doce meses»; «lo único robusto es el agregado» | Confunde falta de significación con pérdida de ventaja; el agregado no tiene prueba, lo robusto son h = 1 y h = 6. | Reescribir con los p del JSON. | Prosa |
| B11 | M12, ejercicio 2, «MASE de 1.69» | Con h = 8 > m = 4 el 1 no es frontera (lo dicen el M5 y el M10). | Apoyar el «no es bueno» en la razón frente al naïve estacional. | Prosa |
| B12 | M8/M10/ejercicios/M12, estimador de DM | Las tablas usan el estimador por defecto sin declararlo; los ejercicios piden Bartlett; la definición del M8 no menciona HLN aunque el M10 la invoca. | Declarar el estimador bajo las tablas, mencionar HLN en la definición y dar una regla única. | Prosa; toca §7.5 (HLN 1997 sin leer: citar FPP3 o la ayuda de `dm.test`) |
| B13 | M8, «al promediar … las discrepancias se compensan»; cinco métricas frente a cuatro en la tabla | Promediar no garantiza acuerdo; el sMAPE no se ve. | «Coinciden porque las diferencias entre métodos son mucho mayores»; columna sMAPE o decirlo. | Prosa; columna = **R**/JSON |
| B14 | M10, ejercicio del oro, `na.interp(gold)` | Interpola con valores futuros dos objetivos del origen móvil (efecto despreciable, pero el módulo trata la fuga). | Una frase en el enunciado. | Prosa |
| B15 | M10/M11, la letra Q | Q es la escala del MASE y el orden MA estacional. | Nota de una línea o cambiar el símbolo de la escala. | Prosa; decisión de notación |

## Lo que pide decidir a Javier

1. **Alcance:** solo los 8 medios, o medios y bajos. Los medios cambian conclusiones que se enseñan; los bajos son
   precisión.
2. **A1:** calcular el pronóstico recursivo a 24 meses (cambia la tabla y la lección del M6) o solo reetiquetar.
3. **B5:** si la retro del Paso 10 omitía a propósito la herencia del Paso 3.
4. **B15:** cambiar el símbolo de la escala del MASE (afecta a M5, M10, M11 y la guía del proyecto) o solo avisar.

## Aplicación (2026-12-08, «Medios y bajos»)

Javier eligió aplicar los 24. Las otras tres decisiones las tomó la sesión maestra por defecto, y quedan abiertas a
revisión:

- **A1:** se calculó el pronóstico recursivo (`genera_cap6.R`). La tabla del M6 tiene ahora dos columnas, «a un
  paso» y «a 1–24 meses (real)». La regresión sobre rezagos pasa de 0.0391 a 0.0855 y el optimismo se mide contra
  la segunda. El ejercicio de Japón se rehízo igual: 0.3964 de 1 a 16 trimestres.
- **B5:** la retro del Paso 10 dice ahora que el paso hereda el orden del Paso 3.
- **B15:** solo un aviso en la fila del Ljung–Box de la lista del M11. El símbolo de la escala no cambia.
- **B13:** el sMAPE se dice en prosa, sin columna nueva, para no ensanchar la tabla a 375 px.
- **B4:** la simulación usa un sesgo de 6 y compara con y sin término común. Con el término común rechaza 187 de
  2000; sin él, 1632. Sin sesgo, 93 y 99.

Un verificador independiente (subagente Opus 5.5, contexto limpio) hizo dos pasadas.

- **Primera pasada.** Rechazó el error estándar binomial con n = 61 como cota de la cobertura agregada: son 732
  intervalos de orígenes que se solapan. Se retiró el argumento del ruido. El fallo del SARIMA al 80 % se apoya
  ahora en su tamaño (11.7 puntos) y en que se repite en los doce horizontes (mínimo 86.9 %). Señaló además 12
  detalles: el «a 24 meses», el vecino más cercano, «el naïve tampoco vence a nadie», etc.
- **Segunda pasada.** Quedaban dos cosas («de uno a tres puntos» y el comentario del generador), corregidas.

Resultado:

- Registro: 23 afirmaciones (19 reescritas, 4 nuevas).
- `audita_citas.py` OK.
- `verifica_bloques_cap6.py` 838/838.
- `verifica_todo.py` 12/12.
- Commits `7d2aa76`, `42a6342`, `45013cc` y `c2f4ed1`. PUBLICADO el 2026-12-08: `main` `8984ff8` · gh-pages `e1c4dd7`.
