# Capítulo 5 · ronda R5 «práctica» · cambios

Fecha: 2026-11-30. Un solo redactor (subagente redactor R5, Opus 5.5). **Sin commits ni push.**
Alcance: T5.1 y T5.2 del plan (`PLAN_Mejora_Cap5.md`), decisión **D10** y §7.4 (el Excel, solo anunciado).
Base: `52581fb`. Fuente: `diagnostico/cap5/ejercicios.md` (sobre `f807b40`), contrastado con el estado tras
R1–R4 (§0), y las 28 notas que la R4 dejó para esta ronda (§5).

Archivos tocados:

- `ensamblado/cap5/templates_1_3.html`, `templates_4_6.html`, `templates_7_9.html`, `templates_10_11.html`: diez
  bloques `.exercise` «Para practicar», uno al final de cada módulo del 1 al 10 (antes de la lista de fuentes);
  una frase con enlace al libro de Excel en el M3 y otra en el M7; en `templates_10_11.html`, además, los
  ejercicios 1, 2 y 3 rehechos y «Ocho preguntas» → «Once preguntas».
- `ensamblado/cap5/chapter.js`: `AUTOEVALUACIONES['cap5']` entero y `acfQuiz()` (Φ = −0.6 en vez de 0.7). Nada más:
  ni el simulacro ni el motor.
- `ensamblado/ensambla_cap5.py`: minutos de `courseData` y su comentario; la comprobación del número de
  ejercicios (3 → 13, con los paneles `c5mN-*`); el mensaje final (13 ejercicios · 11 preguntas).
- `Htmls_Series/capitulo-5-sarima.html`: reensamblado (807 KB).
- `Htmls_Series/index.html` y `Htmls_Series/README.md`: 61 → 64 preguntas y 49 → 59 ejercicios (`cuenta_sitio.py`).
- `bibliografia/contraste/cap5.yml` (lo escribe `r4_registro.py`), `cap5_inventario.tsv` (columna `r4`) y
  `bibliografia/uso_fuentes.json` (derivado: `audita_citas.py --uso`, sin él `verifica_todo` falla); fuera de git,
  `bibliografia/_local/herramientas/cap5/r4_entradas.json` y `_local/citas/cap5.yml` (copia previa en el
  scratchpad de la sesión).
- `diagnostico/cap5/comprobaciones/r5_*` (§10).

No se tocó: `simulacro.js`, el motor del quiz y de los ejercicios, los libros de Excel, el deck, el CSS, los
caps. 1–4 y 6 (el 6, reensamblado, sin diff). Ninguna clase nueva de Tailwind (los enlaces usan las clases de la
nota del M11). Ninguna atribución a autores en el texto nuevo; ningún `data-afirma` ni `<cite>` nuevo.

**Cómo está hecha la edición.** `r5_edita.py` parte de `git show 52581fb:…`, aplica cuatro pasos
(`r5_ediciones_cortos.py`, `_m11.py`, `_quiz.py`, `_minutos.py`) y comprueba que las marcas `data-afirma` son las
mismas byte a byte salvo las declaradas (8 retiradas, 1 que cambia). `--comprobar` confirma que los archivos de
trabajo son los que produce. El código de cada solución vive en `r5_bloques/<id>.R`; `r5_reprex.R` lo ejecuta y
escribe cada salida bajo su línea (`<id>.out`), y eso es lo que se pega. Las cifras que no están bajo un `#>` del
capítulo están en `r5_cifras.out` con etiqueta (citadas en comentarios de los guiones de edición).

---

## 0 · Lo que ya estaba resuelto al empezar

| Hallazgo (`ejercicios.md`) | Estado en `52581fb` |
|---|---|
| E1 y su pista usaban la varianza como criterio (D3) | Resuelto por la R1 (c5-m11-41 dice que no decide) |
| E3(b) describía mal el error («el armónico, por dos puntos») | Resuelto en parte por la R1: la solución ya decía lo que daban los números; seguía sin morder la trampa |
| Retro de Q4: «firma … θ̂ pegado a −1» como veredicto | Matizado por la R1/R4; la pregunta se rehace ahora |
| Regla de 2 puntos sin declarar convención (E3) | Resuelto por la R4 (c5-m11-49) |
| Ljung–Box «al menos 2m» en el resumen | Resuelto por la R4 (c5-m11-36) |
| TRM descargada en vivo en el E3 | Resuelto por la R1 (copia congelada) |
| Cosmético E3(a): −0.0024 y t 0.0147 | Resuelto por la R1 (−0.0025, 0.0146) |
| Simulacro (§6) | Fuera del repo; sin cambio (§9) |

Seguía vigente: 0 «Para practicar»; E2 y E3(a) resueltos en el M8; E1 y E3 con series de capítulos anteriores
(co2, USAccDeaths, TRM); en el quiz, la más larga acertaba 5 de 5, 8 pistas daban el criterio, 4 retros
resolvían ejercicios, sin ítems del M5, M7, M8 ni M10; el Excel anunciado solo al final del M11.

---

## 1 · T5.1 · Diez «Para practicar» (M1–M10)

Forma del cap. 4: `<div class="exercise">` con `.ejercicio-guiado`, tres entregables con letras, pista, solución
con R (solo R) y lectura por apartados. Ids `c5mN-pista`, `c5mN-sol`. Enunciados y pistas en segunda persona;
lecturas impersonales.

**Series.** Ninguna aparece en `Htmls_Series/` fuera de su módulo (grep de cada una; ninguna está en la lista
del §2 del plan ni en la exposición del cap. 5). Cada una en un solo módulo. Todo lo que el enunciado dice de
la serie sale de su ayuda (`r5_ayuda_datasets.out`, solo secciones descriptivas) o de los datos (`r5_cifras.out`
[FECHAS]). `sunspot.month` se descartó porque su ayuda dice que la serie se actualiza (no reproducible).

| Mód. | Serie | Por qué esa | Qué practica (hueco de §1.2) | Palabras del enunciado* |
|---|---|---|---|---|
| M1 | `Seatbelts[, "kms"]` y `[, "PetrolPrice"]` | Una estacional y otra con ρ̂₁₂ = 0.498 en niveles y nada en ∇y | Ver la firma en una serie nueva y **no verla** cuando no está; cuántos rezagos dan `acf()` (22) y `Acf()` (24) con 192 datos (nota 2 de la R4) | 42 |
| M2 | `Seatbelts[, "rear"]`, SARIMA(1,0,1)(0,1,1)₁₂ | Es lo que elige `auto.arima` y pasa LB; tiene satélite a los dos lados | Escribir el modelo con B, multiplicar, qué se estima y qué sale del producto, n efectivo | 25 |
| M3 | `ny_childcare` (fpp3) | `seas` 1 frente a `ocsb` 0; ACF de ∇y en 12/24/36 sin decaer; d = 0 tras D | Decidir D y luego d; la señal de Θ̂ en −1 con D = 2 (0.000 e.e.) frente a D = 1 (6.08 e.e.) | 44 |
| M4 | Simulada, SARIMA(0,0,1)(1,0,0)₁₂, θ = 0.5, Φ = 0.6, semilla 2026, n = 240 | Ninguna serie real limpia con SAR (diagnóstico §7) | Leer P y Q en m, 2m, 3m y no contar satélites; frecuencia de la lectura limpia: 109 de 200 semillas [M4-03] | 56 |
| M5 | `woolyrnq` (trimestral, m = 4) | El airline pasa LB(8); escalones cada 4 | Pesos ψ y σₕ a escalones (antes sin práctica); σ₄/σ₁ = 1.779 frente a 2 | 41 |
| M6 | `log(souvenirs)` (n = 84) | 2m = 24 supera el tope T/5 = 16; siete modelos a menos de 2 | La rejilla con d, D fijos; LB con tope T/5; la trampa del Hábito 1 con d (modelo con d = 0 y deriva, 4 puntos «mejor») | 55 |
| M7 | `wineind` con `lambda = 0` | Airline que pasa LB(24) (0.068); escala original | Pronóstico: intervalo asimétrico (21 % más largo arriba [M7-01]), mediana frente a media, biasadj frente a la exacta (antes sin práctica) | 51 |
| M8 | `us_employment`, «Coal Mining» | Encontrada en el barrido: nsdiffs 0/0, ∇y dentro de banda, SAR forzado t = 0.24 | Descartar la estacionalidad con las comprobaciones de la TRM, en otra serie | 44 |
| M9 | `canadian_gas` (log) | β̂ de log(días) estable con dos modelos del error (0.807 y 0.797) | Los dos contrastes de β; no rechazar no es confirmar (IC 0.413–1.202 [M9-01]); LB rechaza y lo dice | 61 |
| M10 | `us_gasoline` (semanal, m = 52.18) | Fourier K = 12 por AICc; SARIMA₅₂ pierde 53 datos | m grande (antes sin práctica): coste de ∇₅₂, K dentro de la familia, la trampa entre familias | 40 |

\* Medidas por `r5_recorrido.js` (`r5_recorrido.out`).

Cifras fuera de `#>`: [M4-01] a [M4-03], [M5-01], [M5-02], [M6-01], [M7-01], [M8-01], [M9-01], [M9-02], [M10-01],
[M10-02], [FECHAS].

---

## 2 · T5.2 · Ejercicios 1 a 3 (rehechos)

Los tres ganan entregables con letras; las soluciones, solo R.

- **E1 · ciclo completo sobre el coste mensual del grupo ATC2 «A10» de `PBS`** (la tabla lo describe como
  *antidiabetic therapy*; 204 meses desde julio de 1991). Transformación (λ de Box–Cox 0.131), D (las dos pruebas
  discrepan; la ACF decide), d = 0 con deriva, rejilla de 48 modelos con d, D fijos, tres a menos de 2 puntos
  (convención), se elige el ($3,0,0$)($0,1,1$)$_{12}$ (menos parámetros, mejor BIC, pasa LB), Θ̂ a 3.98 e.e. de −1;
  el *airline* (d = 1) no se compara por AICc y no pasa LB; pronóstico a 12 y 24 meses en dólares, con mediana,
  intervalo y media. Desaparece la parte «ajusta sin D» (la trampa de D va ahora al E3, donde muerde).
- **E2 · la trampa del orden con un airline simulado** (semilla 11, 96 meses; la trampa sale en 99 de 400
  semillas [E2-01], y el enunciado lo dice). ndiffs primero → d = 0, D = 1; nsdiffs primero → d = D = 1 (el modelo
  verdadero); LB(19) por el tope T/5 (nota 28 de la R4): 0.0000 frente a 0.9042; AICc no comparables (84 y 83 obs);
  la serie diferenciada no depende del orden (diferencia máxima 0). Quitada la estación con STL, `ndiffs()` pide
  la diferencia [E2-02]: la frase dice solo eso, sin el mecanismo «la varianza tapa…» (notas 6, 14, 22).
- **E3 · la trampa del AICc entre distintos D, mordiendo**, sobre `log` de los cafés y restaurantes de Australia
  Meridional (`aus_retail`): el mejor con D = 0, ($2,1,0$)($1,0,1$)$_{12}$, gana por 28.91 puntos [E3-01], pero no
  pasa LB(24) (0.0371; los tres mejores de D = 0 tampoco) y el de D = 1 sí (0.3135). Lo que dan los números fuera
  de muestra (entrenar hasta 2016, 24 meses): RMSE 15.46 (D = 0) frente a 15.54 (D = 1), casi iguales; la
  solución lo dice y remite al M11 (una partición no decide). El (a) ya no es la tabla del M8.

Nada del capítulo los resuelve de antemano: las tres series no aparecen en otro sitio, y las retros del quiz no
tratan esas series ni dan sus cifras.

---

## 3 · El quiz, ítem por ítem

Once preguntas (una por módulo, del 1 al 11), de los cuatro tipos; el texto del M11 dice «Once preguntas».
Posición de la correcta en las de una sola: 3 · 2 4 1 3 2 1 4 (P1, P4, P6–P11); la múltiple, {1, 3}.
`audita_posicion_correcta.py` en verde (`r5_posicion.out`).

| # | Mód. | Tipo | Antes | Ahora | Cifras |
|---|---|---|---|---|---|
| P1 | 1 | opción | TRM en niveles (fila de la tabla del M1) | Llegadas a Australia desde la India por «otros» motivos (`aus_inbound`): ρ̂₁₂ = 0.677 en niveles, nada en ∇y | [P1-01], [P1-02] |
| P2 | 2 | múltiple | El SARIMA(1,0,0)(1,0,0)₁₂ del módulo | SARIMA(1,0,0)(0,0,1)₁₂: sin término en 13 en la ecuación, pero con satélites en la ACF | [P2-01] |
| P3 | 3 | numérica | n efectivo, m = 12 (etiqueta M2) | n efectivo con m = 4 (75); la retro no dice nada del AICc | [P3-01] |
| P4 | 4 | gráfico | SAR(1) con Φ = 0.7 y las cifras del módulo en la correcta | SAR(1) con Φ = −0.6 (alterna); la correcta sin cifras | [P4-01] |
| P5 | 5 | numérica | — (nuevo) | σ₁₃/σ₁ de un airline con θ = −0.5, Θ = −0.6 (el escalón); 2.135 ± 0.0015 | [P5-01], [P5-02] |
| P6 | 6 | opción | Armónica frente a airline (tabla del M10) | Comida para llevar de Nueva Gales del Sur: D = 0 gana AICc por 34.5 y los dos pasan LB | [P6-01] |
| P7 | 7 | opción | — (nuevo) | e^μ es la mediana; la media e^{μ+σ²/2}; intervalo asimétrico | [P7-01] |
| P8 | 8 | opción | USAccDeaths, ndiffs 0 → 1 (resolvía el E2) | Ofensas contra la persona en NSW: ∇₁₂ impuesta, Θ̂ = −1.000, AICc «mejor» por 79 | [P8-01], [P8-02] |
| P9 | 9 | opción (antes numérica) | t de β = 1 con la cuenta hecha en el M9 (0.1883) | Cafés de Victoria: β̂ = 0.7026 (e.e. 0.3018): aporta, β = 1 no se rechaza, IC 0.11–1.29 | [P9-01] |
| P10 | 10 | opción | — (nuevo) | m semanal: Fourier cuesta 2K sea cual sea m; ∇₅₂ cuesta un año | [P10-01] |
| P11 | 11 | opción | Partición frente a 61 orígenes, la correcta 136 caracteres | Lo mismo (AirPassengers, no hay otra serie con la evaluación hecha), opciones parejas, retros sin repetir la explicación de 1958 | tabla del M11 |

**Longitudes** (`r5_longitudes.out`, caracteres visibles; ✔ = correcta):

| Ítem | Antes | Después |
|---|---|---|
| P1 | 79 · 72 · 70 · 127✔ | 71 · 84 · 76✔ · 83 |
| P2 (múltiple) | 70✔ · 26✔ · 45 · 44✔ | 58✔ · 58 · 58✔ · 66 |
| P4 | 64 · 56 · 73✔ · 60 | 61 · 61✔ · 68 · 58 |
| P6 | 74 · 106✔ · 76 · 67 | 96 · 85 · 85 · 88✔ |
| P7 | — | 70✔ · 65 · 65 · 71 |
| P8 | 94✔ · 70 · 52 · 54 | 83 · 96 · 84✔ · 72 |
| P9 | — | 72 · 79✔ · 83 · 81 |
| P10 | — | 82✔ · 80 · 92 · 79 |
| P11 | 136✔ · 63 · 74 · 71 | 85 · 84 · 84 · 84✔ |

La más larga acertaba 5 de 5; ahora 0 de 8. La más corta, 0 de 8. En la múltiple, ni las dos más largas ni las
dos más cortas son las correctas.

**Pistas** (antes → ahora): P1 «Fíjate en qué vale ρ̂₁… y en qué le pasa a la ACF de cualquier serie con
tendencia» → «Vuelve a la tabla de autocorrelaciones del Módulo 1 y a lo que dice el recuadro que la sigue» ·
P2 «Expande… y cuenta… cuántos se estiman» → «Escribe los dos lados del igual por separado… y repasa qué rezagos
de la ACF alcanza cada parte» · P3 «la estacional cuesta D × m, no D» → «Piensa en la cuadrícula de la tienda…
con cuatro columnas» · P4 «Mira si los picos… decaen o se cortan» → «Mira el signo y el tamaño de cada pico… y
vuelve a la tabla del Módulo 4» · P5 (nueva) «Escribe los pesos… con la forma a escalones del Módulo 5…» · P6
«pregúntate sobre cuántas observaciones…» → «Repasa los dos hábitos del Módulo 6…» · P7 (nueva) «Busca en el
Módulo 7 qué le pasa al punto central…» · P8 «Los operadores conmutan…» → «Busca en el Módulo 3 qué significa un
Θ̂ en esa posición, y en el Módulo 6…» · P9 «el valor bajo la nula es 1» → «Haz los dos contrastes del Módulo 9…»
· P10 (nueva) «Vuelve a la tabla del principio del Módulo 10» · P11 «cuántos números independientes hay
detrás» → «Piensa en qué tiene de particular un solo corte…».

**Tolerancias** (por HTTP, `r5_recorrido.out`, pasada D): P3 acepta 75, 75.0, 74.6, 75.4 y rechaza 78, 76, 67,
74. P5 acepta 2.135, «2,135», 2.1354, 2.134, 2.136 y rechaza 2.13 y 2.14 (dos decimales, cuando se piden tres),
2.1, 2, 2.247, 1.936, 3.606 (los tropiezos que nombra la retro). En P5 no hay redondeo intermedio con pérdida:
los ψ son exactos (0.5 y 0.9).

---

## 4 · El Excel

Una frase con enlace a los dos libros publicados (`ejercicios/capitulo-5-sarima-ejercicio.xlsx` y `-solucion.xlsx`):
en el M3, antes de «Las cuatro combinaciones», remite a la hoja «M3 Diferenciar» (las tres cuadrículas de la
tienda); en el M7, antes del cierre, a la hoja «M7 Pronóstico» (la recursión del airline, las bandas y la vuelta
con exp). Los nombres de hoja y su contenido se leyeron con openpyxl. Los libros no se regeneraron.

---

## 5 · Las notas de la R4

| Nota | Qué pedía | Qué se hizo |
|---|---|---|
| 1 | Cuidado con «con parte AR no hay factorización» | Ningún ítem nuevo lo afirma; la P2 habla de la ecuación, no de factorizar |
| 2 | acf() 21 y Acf() 24 con 144 | El M1 practica el número con 192 datos (22 y 24, bajo `#>`) |
| 3 | «varianza infinita» | No aparece |
| 4, 14, 22 | P4 «tapa la tendencia»; la formulación del mecanismo | La P4 de USAccDeaths desaparece; el E2 nuevo dice solo lo que mide [E2-02] |
| 6 | E2: «Trampa de versión», «ocsb la antigua», «tapa la tendencia» | Desaparecen con el E2 nuevo |
| 8 | «doce observaciones menos cambian la log-verosimilitud…» | Retro reescrita (P6): «no están en la misma escala» |
| 9 | Airline mínimo de AICc y BIC | Ya no se afirma en el quiz |
| 10 | Resumen c5-m11-35/-36 | Ya resuelto en la R4; sin cambio |
| 12 | Primer año: solo θ | La P5 usa ψ₁…₁₁ = 1 + θ, coherente |
| 13, 24 | «confirmación fuerte» | Desaparece; la P9 dice «no rechazar no es confirmar» |
| 15 | «evidencias independientes» | El M8 practicar dice «no son independientes» |
| 16, 17 | Sin arrastres | Confirmado con grep: el quiz nuevo no dice «sigue ganando», «Prophet», M4/M5… |
| 18, 25 | P8 repetía la explicación de 1958; «afecta a la precisión, no la invalida» | La P11 remite al M11 sin repetirla; la retro del solape ya no dice «no la invalida» |
| 19 | «Cuándo elegir cuál» | La P10 se apoya en la tabla del M10 (2K frente a m) |
| 20 | «seas» no contrasta raíces | Ninguna retro lo dice; la P1 da los dos resultados sin interpretarlos así |
| 21 | «la referencia de ρ̂ⱼ ya no justifica la banda» | Retro de la P1: «la banda no se ensancha con la tendencia; lo que falla es leerla en niveles» |
| 23 | Parsimonia y Ljung–Box como argumentos | P6: la parsimonia solo entre modelos comparables; el p no ordena modelos |
| 27 | 0.1883 frente a 0.1882 | La pregunta desaparece |
| 28 | LB(24) del E2 con n = 72 | El E2 nuevo usa LB(19) (T/5 con n = 96) |
| 5, 7, 11, 26 | Simulacro y lecturas de simuladores | **[fuera del repo]** / no se tocan (§9) |

---

## 6 · Minutos

Convenio de la R3: lectura con pista y solución abiertas (`r3_minutos.py`, columna «abierto»).

| Módulo | Declarado antes | Medido antes | Medido ahora (abierto) | Declarado ahora |
|---|---|---|---|---|
| M1 | 9 | 9.9 | 14.0 | **14** |
| M2 | 21 | 21.7 | 25.2 | **25** |
| M3 | 21 | 21.7 | 25.6 | **26** |
| M4 | 12 | 12.4 | 16.4 | **16** |
| M5 | 8 | 8.6 | 12.4 | **12** |
| M6 | 9 | 9.2 | 13.2 | **13** |
| M7 | 12 | 12.9 | 16.8 | **17** |
| M8 | 9 | 9.9 | 13.3 | **13** |
| M9 | 10 | 10.3 | 13.9 | **14** |
| M10 | 10 | 10.6 | 14.5 | **15** |
| M11 | 31 | 31.1 | 32.4 | **32** |

Distancia máxima 0.5 (M10). M1–M11: 152 → 197 declarados. La autoevaluación pasa de 16.7 a 24.3 min de lectura
(el comentario de `courseData` dice «unos 24»).

---

## 7 · Verificación

| Qué | Resultado | Salida |
|---|---|---|
| Verificador de bloques del cap. 5 | **2039 de 2039**, 0 discrepancias, código 0 (antes 1615/1615); 27 bloques de R y 14 de Python | `r5_bloques_cap5.out` |
| Cada bloque nuevo solo, proceso nuevo, carpeta vacía, sin red (proxies a un puerto cerrado) | 13 de 13, todas las cifras de `#>` en su salida | `r5_bloques_sueltos.out` |
| `verifica_todo.py` | 10 de 11 en verde; falla solo `audita_citas` por **F08 de c5-m11-46 y c5-m11-92** (sin firma) | `r5_verifica_todo.out` |
| `audita_posicion_correcta.py` | en verde | `r5_posicion.out` |
| `cuenta_sitio.py` | al día (64 preguntas, 59 ejercicios) | dentro de `verifica_todo` |
| `compila_tailwind.py --comprobar` | al día | dentro de `verifica_todo` |
| `ensambla_cap5.py` dos veces | mismo md5 (`37ff1801…`) | — |
| Cap. 6 | reensamblado; `git status` no lo muestra | — |
| `r5_edita.py --comprobar`, `r5_registro_maestra.py --comprobar` | OK, nada que cambiar | `r5_edita.out` |
| `sin_literales_diagnostico.py` y `r4_sin_literales.py` | 0 coincidencias · 0 hallados (la ayuda de R se guarda sin «Source/References», que coincidían con una referencia bibliográfica de la caché) | `r5_sin_literales.out` |
| `verifica_cifras_cap5.py` (deck) | **837 de 842**: 5 claims del deck citan textos de la autoevaluación o del E2 antiguos (ver §9). El informe que escribe el guion se devolvió a su contenido de `HEAD` | `r5_verifica_cifras_cap5.out` |
| Por HTTP (8765, Chrome sin ventana en el CDP 9278), 1200 y 375 px | M1–M11 sin errores de KaTeX, sin «$» sueltos, sin desborde, lienzos pintados; los 13 ejercicios con los dos paneles a la vista y el código coloreado; quiz en cuatro pasadas (todo bien 11/11, fallo y acierto, dos fallos con desglose en la múltiple, bordes de las dos numéricas). Único evento: el 404 del favicon. Servidor y Chrome cerrados | `r5_recorrido.out`, `.json`; capturas en `capturas/r5/` (ignoradas por git) |
| `node --check chapter.js` | limpio | — |

Una primera pasada por HTTP encontró que la pista de la P5 no se componía (`\sum_{j<h}`: el `<` abría una
etiqueta); se escribió `\sum_{j=0}^{h-1}` y la segunda pasada la compone.

---

## 8 · Frases marcadas

| id | Qué | Antes | Después |
|---|---|---|---|
| c5-m11-41 | **intacta**, misma pista del E1 (ahora sobre A10) | «La varianza de las cuatro combinaciones no decide nada.» | igual |
| c5-m11-46 | **intacta**, respuesta del E2 | «Sus AICc no se pueden comparar porque tienen distinto $d$ (FPP3 §9.6)» (USAccDeaths) | igual, sobre la serie simulada; **nota nueva** → firma retirada |
| c5-m11-93, -94 | **intactas**, lectura del E3 | el diagnóstico no depende del n efectivo; el p-valor no ordena modelos (co2) | igual, sobre los cafés de Australia Meridional; notas sin cambio, firma conservada |
| c5-m11-92 | **cambia de texto** | «…rechazarla: $180.200$ y $178.209$ están a dos puntos, pero uno se calcula sobre $467$ observaciones y el otro sobre $455$» | «…rechazarla: $-1428.35$ y $-1399.44$ están a $28.91$ puntos, pero uno se calcula sobre $440$ observaciones y el otro sobre $428$» (mismas dos citas: FPP3 §9.9, Cryer y Chan p. 233); **afirmación y nota nuevas** → firma retirada |
| c5-m11-40 | retirada | «$n = 468$ meses» (co2) | — |
| c5-m11-42 | retirada | «El modelo sin diferencia estacional tiene un AICc de otro planeta… no es comparable» | — |
| c5-m11-45 | retirada | «Sigue siendo inválida: … 467 … 455» | — |
| c5-m11-47 | retirada | «ndiffs() sobre la serie cruda ve 0 porque la varianza estacional impide ver la raíz unitaria regular» | sustituida por una frase sin marca que dice lo medido [E2-02] |
| c5-m11-91 | retirada | «"seas" mide la fuerza estacional y pide diferenciar si pasa de 0.64» | — (lo mismo está en c5-m3-21) |
| c5-m11-48 | retirada | «tres evidencias de tipos distintos de que la TRM mensual no tiene estacionalidad» | — |
| c5-m11-49 | retirada | «El mejor armónico y el airline quedan a menos de dos puntos… convención» | — (la convención sigue en c5-m6-07) |
| c5-m11-51 | retirada | «esa concordancia es lo que hace sólida la conclusión» | — |

**Registro.** `r5_registro_maestra.py` (idempotente) pasa las ocho retiradas de `entradas` a `fuera` con su
motivo, reescribe la nota y el `software` de c5-m11-46 y la afirmación, la nota y el `software` de c5-m11-92, y
pone «retirada en la R5» en la columna `r4` del inventario para esas ocho, para las cadenas de la autoevaluación
antigua (c5-m11-61 a -73 y -75) y para dos comentarios de código del E1 antiguo (c5-m11-43, -44). Después,
`r4_registro.py`: **232 entradas, 230 firmas conservadas, 2 retiradas** (c5-m11-46: nota; c5-m11-92: prosa y
nota). `audita_citas.py`: verde salvo F08 de esas dos. `uso_fuentes.json` regenerado.

Frases nuevas sin marca que quizá pidan registro: las descripciones de cada serie (ayuda de R); «quitada la
estación con STL, la misma prueba pide una diferencia» (E2, comprobada [E2-02]); en la P2, que el factor AR y el
MA no se multiplican entre sí (álgebra de la definición); en la P7, mediana frente a media (repite c5-m7-15); en
la P10, «K = m/2 es el máximo útil, no el recomendado» (repite el M10).

---

## 9 · Lo que más dudas me deja (para los verificadores) y lo que dejé

**Dudas, de más a menos:**

1. **E3(c), el resultado fuera de muestra favorece (por poco) al modelo que se descarta**: RMSE 15.46 con D = 0
   frente a 15.54 con D = 1. La solución elige D = 1 por el diagnóstico y dice que una partición no separa dos
   modelos tan cercanos. Es coherente con el M11, pero un lector puede leerlo como «el diagnóstico se equivocó».
2. **M3 y E1 tienen d = 0 tras D = 1**, y el E1 lleva deriva (`include.drift`, que se da en la pista). El
   capítulo solo lo anuncia en el desarrollo del M3 («a veces basta D = 1 con d = 0»); en la exposición todos
   los modelos tienen d = D = 1.
3. **M2: el modelo de `rear` tiene φ̂ = 0.9697 y θ̂ = −0.8139**, cerca de cancelarse y φ cerca de 1. Es lo que
   elige `auto.arima` y pasa LB(24); el ejercicio es de notación y no lo comenta.
4. **E2: θ̂ = −0.66 frente a −0.4 verdadero** con 96 datos; el texto lo da sin comentario. La semilla se eligió
   para que salga la trampa, y se dice (99 de 400).
5. **M9: Ljung–Box rechaza** el airline en `canadian_gas` (p ≈ 10⁻¹³). La lectura lo dice y comprueba β con un
   SARIMA(2,1,1)(2,1,1)₁₂ (también rechazaría: n = 542). La conclusión sobre β es robusta; el modelo del error no
   es bueno.
6. **Seatbelts en dos módulos** (M1: `kms` y `PetrolPrice`; M2: `rear`): son series distintas, pero el mismo
   objeto de R.
7. **P11 sigue sobre AirPassengers**: no hay otra serie con la evaluación desde muchos orígenes en el capítulo.
8. **P6 y E3 comparten fuente** (`aus_retail`, otro estado y otra industria). La retro de la P6 dice que el p de
   Ljung–Box no ordena modelos, que es una pieza de la lectura del E3 (en la P6 los dos pasan; en el E3, no).
9. **Pistas que remiten a un módulo** (P1, P6, P8, P10, M6 (c), M10 (c)): pueden leerse como media respuesta.
10. **Retros de la P1 y la P8** dan las cifras de ∇y que confirman; son de series que no se usan en otro sitio.
11. **`us_employment`, `nsw_offences`**: sus ayudas dan fechas que no coinciden con los datos (la ayuda dice
    junio de 2019 y abril de 1995; los datos llegan a septiembre de 2019 y empiezan en enero de 1995). Los
    enunciados solo dan lo que imprime el bloque (o el número de meses).
12. **`ensambla_cap5.py`**: además de los minutos, toqué la comprobación del número de ejercicios y el mensaje
    final; sin ello el ensamblado aborta.

**Lo que dejé:**

- **Para el deck** (no tocado): `verifica_cifras_cap5.py` da 5 claims de tipo «capítulo» que ya no se cumplen,
  porque el deck reproduce la autoevaluación o el E2 antiguos: «Es estacional una serie con…» (0.636 de la TRM),
  «da 0 en la serie cruda y 1 tras…» (la frase de c5-m11-47), «Cuánto vale el t de…» (0.1883), «Con los últimos
  24 meses como prueba» («segunda por RMSE ($19.51$»), «Con 61 orígenes» («frente a $22.38$» en la
  autoevaluación). Esas diapositivas tendrían que pasar a las preguntas nuevas o retirarse.
- **[fuera del repo]** Simulacro: la retro de la pregunta 1 con la varianza y «dejaría un θ̂ pegado a −1»
  (notas 5 y 26: «podría dejar»), «2m» sin el tope T/5 en la pregunta 5 (notas 5, 11, 26; con n = 167 el tope es
  33.4 y 24 vale), N5 y N7 con tolerancias que aceptan los errores que quieren detectar, la ambigüedad de S11, «las
  noches» en la ruta de N2 (`ejercicios.md` §6).
- Las lecturas de los simuladores `sobrediferenciacion-estacional` y `cuatro-combinaciones` (nota 7): no se tocan.
- El motor: «Resultado: 11 de 11 · impecable» tras acertar todo al segundo intento (pasada B), como en los caps. 3 y 4.
- El rediseño del Excel (que pida decisiones): queda para después (§7.4 del plan).
- c5-m11-93: su nota menciona la «autoevaluación 7 (c5-m11-71)», que ya no existe; no la cambié para no retirar
  una firma por una referencia cruzada.

---

## 10 · Guiones y salidas (`diagnostico/cap5/comprobaciones/`)

| Archivo | Qué es |
|---|---|
| `r5_edita.py` · `.out` | aplica la ronda sobre `52581fb`; `--comprobar` |
| `r5_ediciones_cortos.py`, `_m11.py`, `_quiz.py`, `_minutos.py` | el texto de cada tanda |
| `r5_reprex.R` | ejecuta un bloque y escribe cada salida bajo su línea, tras `#> ` |
| `r5_bloques/{m1…m10,e1,e2,e3}.R` y `.out` | el código de cada solución y su ejecución |
| `r5_cifras.R` · `.out` | cifras de prosa, pistas, retros y claves, con etiqueta |
| `r5_explora.R` | exploración previa de candidatas (no es fuente de cifras; sus salidas no se guardaron) |
| `r5_ayuda_datasets.R` · `.out` | la ayuda de R de cada serie nombrada (secciones descriptivas) |
| `r5_registro_maestra.py` | el registro: retiradas, notas e inventario |
| `r5_longitudes.py` · `.out` | la opción más larga y más corta, antes y después |
| `r5_posicion.out` | `audita_posicion_correcta.py` |
| `r5_minutos_antes.out` · `r5_minutos_despues.out` | `r3_minutos.py` antes y después |
| `r5_bloques_cap5.out` | el verificador de bloques |
| `r5_bloques_sueltos.py` · `.out` | cada bloque nuevo, solo y sin red |
| `r5_recorrido.js` · `.out` · `.json` | recorrido por HTTP a 1200 y 375 px y el quiz hecho a mano |
| `r5_verifica_todo.out`, `r5_verifica_cifras_cap5.out`, `r5_sin_literales.out` | las pasadas completas |

---

## 11 · Correcciones tras los verificadores (2026-11-30)

Tras `R5_verificacion_A.md` y `R5_verificacion_B.md`, a petición de la sesión maestra. Todo se aplicó en los guiones
(`r5_ediciones_*.py`, `r5_bloques/*.R`, `r5_cifras.R`, `r5_registro_maestra.py`): `r5_edita.py` sigue
reproduciendo la ronda desde `52581fb` (`--comprobar` en OK). **Lo que sigue sustituye a lo dicho arriba** donde
difiera: el E3 (§2), la P6, P9 y P10 y las pistas (§3), las longitudes, los minutos (§6), la verificación (§7) y
las marcas por firmar (§8). Lo que se hizo con cada hallazgo está en la última columna de cada informe.

| Hallazgo | Qué se hizo |
|---|---|
| **A1** · M1, el precio «tendencia» | Lectura (b) con $\hat\rho_{24} = 0.012$ y $\hat\rho_{36} = -0.286$: persistencia en ondas de varios años, no una fila de picos que decaen |
| **A2** · M3, la constante de $\nabla_{12}$ | El bloque imprime la media de $\nabla_{12}y$ ($0.83$), ajusta con deriva cuando $D = 1$ ($\hat\Theta = -0.8397$, a $6.01$ e.e.) e imprime $\hat\phi$ con y sin deriva ($0.9504$ y $0.9934$) y la mejora de AICc ($5.74$, mismos $d$ y $D$). Entregable (c), respuesta y lecturas (b) y (c), al día |
| **A3** · M9, el segundo modelo | El bloque imprime el modelo que elige `auto.arima()` con el regresor y su Ljung–Box ($1.09\times10^{-9}$); la lectura lo dice y concluye solo que $\hat\beta$ ronda $0.8$ y no se separa de $1$; la pista nombra `auto.arima()` |
| **A4, A5** · M4 | $109$ y $93$ de $200$ con sus rasgos ([M4-04] nuevo); PACF en 11 ($0.218$) y teórica ($0.30$, $-0.23$; [M4-02] ampliado) |
| **A6, A7** · M2 | El bloque imprime el e.e. de $\hat\phi$ y su distancia a $1$ ($1.07$); frase que remite al M3; «cinco coeficientes» |
| **A8** · M5 | La meseta: $0.8495 \to 1.0893$ |
| **A9** · M6 | «otros seis» |
| **A10** · pistas de M6 (c) y M10 (c) | «mira el `$nobs`» |
| **A11** · M9 | El bloque imprime la mejora ($13.76$) |
| **A12** · M7 | Comentario: la ayuda no da la unidad |
| **B1** · Excel | No se toca (lo arregla la maestra) |
| **B2, B3** · E3 | El E3 sigue el orden del M3: $D = 0$ con $d = 1$, $D = 1$ con $d = 0$, las dos rejillas con deriva. Ganadores ($2,1,0$)($1,0,1$)$_{12}$ (AICc $-1426.52$, 440 obs, LB $0.0367$; 0 de 36 pasan) y ($1,0,2$)($1,1,1$)$_{12}$ ($-1403.56$, 429 obs, LB $0.2564$). El bloque imprime $\hat\Phi = 0.9936$ (a $1.85$ e.e. de 1). (c): partición $14.90$ frente a $15.49$; desde 133 orígenes, $8.16$ frente a $7.94$ y cada uno gana la mitad ([E3-02]). La lectura dice que pronostican igual porque son casi el mismo modelo y que la elección del de $D = 1$ se apoya en el diagnóstico, no en que pronostique mejor; ya no remite al cap. 6 para desempatar. El compañero gana «unos 23 puntos» ([E3-01]: $22.96$) |
| **B4** · P9 | «cafés, restaurantes y comida para llevar de Victoria» (la industria de las cifras); el E3 traduce el nombre de su industria |
| **B5** · P6 | Retro de a sin los 440 y 428 |
| **B6** · pistas | P1, P5, P8 y P9 como la propuesta; P10, nueva |
| **B7** · P10 | Pregunta nueva: qué dice un ARIMA(0,0,0)(0,1,0)$_{365}$ de `auto.arima()` con 800 datos (cifras de la prosa del M10) |
| **B8** · E1 (b) | «el mejor es…, y otros dos quedan a menos de dos puntos de él» |
| **B9** · E2 | El camino (a) también con deriva: LB(19) $2.22\times10^{-13}$, bajo `#>` |
| (A, fuera de su parte) · E1 | «Recorre el ciclo completo, como el Módulo 7» |
| **B10** · registro | Nota de c5-m11-93 sin la referencia rota; afirmación, nota y `software` de c5-m11-92 con las cifras nuevas; columna `texto` del inventario de c5-m11-92 al día |
| **B11** · longitudes | La correcta de la P10 es la más larga: la más larga acierta 1 de 8, la más corta 0 |

**Marcas que hay que volver a firmar** (F08 en `audita_citas.py`): **c5-m11-46** (nota de la R5; la firma de B en
`v5_firmas_B.txt` sigue valiendo: no cambió desde que la leyó), **c5-m11-92** (texto y nota cambian otra vez:
la firma de B ya no vale) y **c5-m11-93** (nota). `r4_registro.py`: 232 entradas, 229 firmas.

**Minutos** (medido abierto → declarado): M1 14.2 → 14 · M2 25.5 → 26 · M3 26.1 → 26 · M4 16.7 → 17 · M5 12.5 → 13 ·
M6 13.2 → 13 · M7 16.8 → 17 · M8 13.3 → 13 · M9 14.2 → 14 · M10 14.4 → 14 · M11 33.6 → 34. Distancia máxima 0.5.
Quiz: 24.5 min («unos 24»).

**Verificación tras las correcciones:** bloques **2073 de 2073**, 0 discrepancias, código 0; los 13 bloques nuevos
solos y sin red, bien; `verifica_todo.py` 10 de 11 (solo F08 de c5-m11-46, -92 y -93); `audita_posicion_correcta`
en verde (3 · 2 4 1 3 2 1 4; múltiple {1, 3}); `cuenta_sitio` al día; Tailwind al día; `ensambla_cap5.py` dos veces
con el mismo md5 (`05865cee…`), cap. 6 sin diff; literales 0 y 0; por HTTP (8765, CDP 9278) a 1200 y 375 px, M1–M11
sin errores de KaTeX ni desborde, los 13 ejercicios abiertos, quiz en cuatro pasadas (11/11; P3 y P5 en sus
bordes como antes), único evento el favicon. Servidor y Chrome cerrados. Los `.xlsx` aparecen modificados en
`git status`: no son de esta ronda (los arregla la maestra).

## Cierre de la sesión maestra

- **Verificadores, segunda lectura:**
  - A cierra sus 12 hallazgos (A13, `Seatbelts` en dos módulos con columnas distintas, lo juzgó aceptable).
  - B cierra 10 de 11. Queda como menor la P10: es correcta, pero repite el ejemplo de la prosa del M10 con las
    mismas cifras, y su pista apunta a la correcta. Se anota para después.
- **Firmas:**
  - B firmó c5-m11-46, -92 y -93, y `r4_firmas.py` tiene un lote `R5B` (`v5_firmas_B.txt`).
  - Las 8 entradas retiradas van en `RETIRADAS`.
  - Registro: 232 entradas, 232 firmadas. `audita_citas.py`: OK.
- **Excel**, corregido por la maestra en `precalculo/genera_excel_cap5.py` y regenerado:
  - la hoja «M3 Diferenciar» (A73) ya no decide con la varianza («Con D = 2 la varianza vuelve a subir: sobra una
    diferencia»);
  - la del M8 ya no dice «tapa la tendencia».
  
  Sin cifras nuevas. `verifica_excel_cap5.py --sin-excel`: todo en orden (`r5_maestra_excel.out`), tras corregir en el
  verificador una comprobación que fallaba **desde la R1**: exigía que el capítulo mostrara la varianza con D = 2,
  que la R1 retiró; ahora la contrasta solo con J. **La verificación con Excel real no se pudo hacer:** el guion
  se colgó (tope de 15 min, sin salida), probablemente por un diálogo de Excel, y el acceso a Excel no se concedió
  a tiempo. Queda pendiente. Las dos celdas cambiadas son texto, no fórmulas.
- **Deck** alineado con la R5 (sección «R5» de `R4_deck.md`): `verifica_cifras_cap5.py` da 849/849 y `revisar.py`
  deja las 84 láminas a ≥ 88 %.
- **Comprobaciones al cerrar:**
  - Reensamblado con el mismo md5 dos veces; cap. 6 idéntico.
  - `verifica_todo.py`: 11 en verde.
  - Tailwind sin cambios.
  - Bloques: 2073/2073, código 0.
  - `audita_posicion_correcta.py` y `cuenta_sitio.py`: verde.
  - Literales: 0 y 0.
  - Minutos: entre 0.96 y 1.03 de lo medido.
  - Por HTTP (`r5_recorrido.js`): 11 módulos a 1200 y 375 px, 0 errores de KaTeX, 0 lienzos sin pintar, sin
    desbordes. El quiz acepta y rechaza lo que debe. En consola, solo el 404 del favicon.
