# Capítulo 6 · R5 (práctica) · verificación independiente B

2026-12-03. Verificador B, de contexto limpio, que no redactó nada de la ronda. Lote: los ejercicios 1–3 del M12
(`c6e1`–`c6e3`), el quiz `AUTOEVALUACIONES['cap6']`, el taller del M11 (`AUTOEVALUACIONES['auditoria']`, el
análisis a la vista, la lista y el desplegable de comprobaciones), la guía del proyecto y su fuente, la portada y
el README, y el registro de fuentes de lo tocado. Base: `HEAD` = `888ecb5` más el árbol sin commit. Revisión propia
completa **antes** de leer `R5_cambios.md` y cualquier `r5_*`; después, el contraste (§7). No se editó ningún
archivo versionado: `git status` sin `??` es el mismo al empezar y al terminar.

**Veredicto: todas las cifras `#>` de E1–E3 y del análisis del taller salen de R tal cual, en proceso nuevo y en
carpeta vacía; las 10 claves del taller y las 10 del quiz son correctas y todas las cifras de sus retros se
reproducen; el taller ya no anuncia cuántos fallos hay ni los imprime debajo, cubre la partición única y el
`fitdf`, y el código corre sin un solo aviso. Pero la conclusión central del E1 —«no coinciden, y se invierte el
podio»— es falsa con el MASE, la métrica que el propio ejercicio preregistra y que su enunciado pide: con MASE la
partición y el origen móvil dan exactamente el mismo orden, y la guía del proyecto y su auditor se apoyan en esa
inversión (Alta). Además, un comentario del M11 sigue llamando «fallo 2» al AICc, que ahora es el paso 3 (el 2 es
correcto), el E2 es una sola partición contra lo que pide D11, y el Q2 contradice una frase del M2 (Media). Firmo
c6-m11-63 y c6-m11-64; no firmo c6-m11-62 tal como está.**

## 1 · Qué se corrió y qué dio

| Comprobación | Resultado | Evidencia |
|---|---|---|
| Bloques de solución de E1, E2, E3 y el análisis del taller (y análisis + comprobaciones juntos), copiados del HTML **ensamblado**, cada uno solo en carpeta vacía con `Rscript --vanilla` | **Todas las líneas `#>` idénticas**: E1 (198; 2019 2; −2.28 2.32; T0 131, 60; MA(3); 0.3263/0.3273/0.3474/0.3476; 0.4930/0.5235/0.5403/0.5494; 0.5545/0.5839/0.6387/0.6487; DM 0.0024/0.0898/0.3351), E2 (tabla MAE/MAPE/MASE; 374.0/491.0/424.3/27.6), E3 (37.9/63.2/77.9 · 8501.1/18394.0; 82.8/95.6/99.3 · 10527.6/15572.6; σ 0.0350/0.0998, RMSE 0.0668/0.1682, sesgo −0.0018/0.0006), taller (154 · 1.218 · 5.868; 146 8; fila 45 (2,0,1)(0,1,1) −581.3428; 0.3962; 0.111; 0.1391/0.3000; fila 22 0.04054433; 9.69; 0.6488) y comprobaciones (−581.3428/−578.3032; 142 141; 1; 0.5628; 0.1671/0.2628/0.1668; 0.8154). Ningún aviso ni error en la salida de errores | `vR5B_extrae.py`; `vR5B_bloques/*/salida.txt` |
| Análisis del taller bajo `withCallingHandlers` (cuenta avisos y mensajes) | **0 avisos, 0 mensajes** | `vR5B_cifras.R` · `.out` §1 |
| Inicio, fin y huecos de las cuatro series (de los datos, no de la ayuda) | `aus_tobacco` VIC 1985 Q3–2023 Q4, 154; `us_change` 1970 Q1–2019 Q2, 198; `aus_production` 1956 Q1–2010 Q2, 218, sin NA en Beer; `nsw_offences` Theft 1995 ene–2023 dic, 348; sin huecos. Los `start =` del código son los correctos | `vR5B_cifras.out` §0 |
| Cifras de las retros del taller, con código propio | Todas: `nobs` 142/141; `ndiffs` 1; coeficientes ar1 ar2 ma1 sma1 drift; `fitdf` 5 → 0.3962, 4 → 0.5628; `checkresiduals` df 4, p 0.5628; 40 orígenes (T0 107): 0.1671 frente a 0.2628, el modelo gana en el **95.0 %**; razón 0.1671/0.1110 = 1.5055; particiones con entrenamiento hasta 2013/2015/2017/2019 Q4: 0.1764/**0.0504**/0.1349/**0.2549**; el (0,1,0)(1,1,0) es el **24.º** de 36 por AICc; mínimo de la serie y de la prueba 1.218 (2023 Q4); MASE con escala de lag 1 = 0.6488 y de lag 4 = 0.8154; `accuracy(fit)` en escala original (0.1110 frente a 0.0293 de los residuales en log); `biasadj` cambia la media y no el intervalo | `vR5B_cifras.out` §2–5 y cola |
| Cifras del quiz | Q3 (2.380/3.719; 2.333/1.833), Q4 (10 °C → 50 °F, 12 → 53.6; 20 % y 7.2 %), Q5 (Q = 2; lag 1: 8.7273 → 0.3438; invertida 0.6667), Q7 (`initial` 59: primera fila 60, completas 60–112 = **53**; con 60, 52), Q8 (`aus_births` VIC, 60 orígenes: 232.56/225.88; 43.3 %; h = 1 154.35/208.18; Bartlett 0.0207/0.3356/0.5435), Q9 (220; 120; 200) | `vR5B_cifras.out` §6–7; a mano |
| **E1: la partición por MASE** (el enunciado la pide; la solución no la imprime) | **modelo 0.4573 < media 0.4677 = naïve 0.4677 < deriva 0.4678** (escala del primer entrenamiento; con la de la partición, 0.5358/0.5481/0.5481/0.5482): el mismo orden que el origen móvil por MASE. Hallazgo A1 | `vR5B_cifras.out` §8 |
| E2 desde muchos orígenes (D11 pide ≥ 3h) | h = 8, 24 orígenes: media MAPE 6.08 %, MASE 1.69; naïve estacional 3.22 %, 0.86. h = 16, 48 orígenes: 6.94 %/1.96 frente a 3.03 %/0.79. La lección se sostiene | `vR5B_e2_movil.R` · `.out` |
| Recorrido por HTTP (8768, Chrome sin ventana por CDP en 9282): taller y quiz en tres pasadas (todo bien; un fallo y la correcta; dos fallos) | Las tres pasadas funcionan: «10 de 10» al primero; «0 al primer intento, 10 al segundo»; «0 de 10». 0 `.katex-error`, 0 `$` sueltos, pista al primer fallo, retro de la opción elegida al segundo; el desplegable de comprobaciones está **cerrado**; ninguna mención de «N fallos». Consola: solo el 404 de `favicon.ico` | `vR5B_recorrido.js` · `.out` |
| Longitudes (texto visible) | Taller: correcta/media de incorrectas entre 0.95 y 1.03; la más larga **nunca** acierta en solitario (empata en los pasos 6 y 9). Quiz: 0.96–1.10; la más larga acierta 1 de 7 (la múltiple, empatada) | `vR5B_longitudes.py` · `.out` |
| `audita_posicion_correcta.py` | En verde. Taller 2 4 1 3 2 4 1 3 4 2 (hallazgo B1); quiz 3 1 4 2 1 3; múltiple {1, 3} | consola |
| `ensambla_proyecto.py --revisar`; `proyecto/audita_proyecto.py` | igual · **303 comprobaciones, 0 fallos** | consola |
| `cuenta_sitio.py` | cap. 6: 12 módulos, 14 simuladores, **20 preguntas, 13 ejercicios**; sitio **75 y 69**, lo que dicen `index.html` y el README | consola |
| `audita_citas.py` | **OK** (1075 afirmaciones; ningún F08: las tres entradas son `propia`) | consola |
| `verifica_todo.py` | **12 de 12 en verde** (capítulos 4–6 reproducibles: el HTML es lo que dan las plantillas) | `vR5B_verifica_todo.out` |
| `verifica_bloques_cap6.py --html` (con red) | **824 de 824** cifras, 290 marcas, 35 bloques R y 21 Python, 0 discrepancias | `vR5B_bloques_cap6.out` |
| Ayudas de R de `aus_tobacco`, `us_change`, `aus_production`, `nsw_offences`, `aus_births` (leídas en esta sesión) | Lo que dicen los enunciados (gasto de los hogares, precios constantes en miles de millones; variación porcentual del consumo; cerveza en megalitros; delitos denunciados al mes; nacimientos por estado) está en la ayuda. La ayuda de `nsw_offences` fecha el inicio en abril de 1995; los datos empiezan en enero, y el código usa enero (correcto) | volcado en el scratchpad, no en el repo |

## 2 · Hallazgos

### Alta

**A1 · E1: «no coinciden, y se invierte el podio» es falso con el MASE, la métrica del propio ejercicio.**
`ensamblado/cap6/templates_10_12.html` 823–824 (enunciado (b): «por RMSE y por MASE. ¿Coinciden?»), 841–843
(Respuesta), 871–873 (solo imprime el RMSE de la partición), 897–900 (lectura de (b)). El preregistro de la
solución (891) elige el MASE. Por MASE, la partición de ocho trimestres ordena modelo 0.4573, media 0.4677, naïve
0.4677, deriva 0.4678, exactamente el orden del origen móvil (0.5545, 0.5839, 0.6387, 0.6487). La inversión solo
existe por RMSE, y por 0.0010. Quien haga lo que pide el enunciado con su métrica preregistrada contestará «sí
coinciden» y la solución le dirá que no. Arrastra dos cosas fuera del capítulo: la guía dice en
`proyecto/modulos/m7-informe.html` 68–70 («El orden de los modelos puede invertirse con otra, como pasa en el
ejercicio 1 del módulo 6.12») y `proyecto/audita_proyecto.py` 601–602 exige la frase «se invierte el podio». Con
el MASE «por defecto» que fija la propia guía (c6-m12-61), el E1 no muestra ninguna inversión.

*Propuesta.* (1) En el bloque, tras la línea 873, imprimir también el MASE de la partición (con la misma `Q`):
`round(sort(sapply(metodos, function(f) mean(abs(te - as.numeric(f(subset(y, end = n - h))))) / Q)), 4)` →
`#> modelo  media  naive deriva` / `#> 0.4573 0.4677 0.4677 0.4678`. (2) Respuesta: «Con una sola partición, el
ganador depende de la métrica y de una milésima: por RMSE la media ($0.3263$) queda por delante del modelo
($0.3273$); por MASE, el modelo ($0.4573$ frente a $0.4677$). Desde $60$ orígenes el modelo es primero por las dos.
Diebold–Mariano dice que esa ventaja solo es significativa a un trimestre vista.» (3) (b): «La partición de ocho
trimestres deja a la media y al modelo a una milésima por RMSE, y en orden inverso por MASE: un tramo tan corto no
permite elegir. Desde $60$ orígenes …». (4) Guía, `m7-informe.html` 69–70: remitir al caso del Nilo, «como pasa con
el Nilo en el <a …#modulo-10>módulo 6.10</a>, donde la deriva es primera con una partición y última con treinta y
seis», y en `audita_proyecto.py` 601 comprobar el M10 en lugar del M12, p. ej.
`"la partición única corona al método que resulta ser el peor" in texto_visible(c6.get(10, ""))`, con el mensaje
«una sola partición: en el Nilo del 6.10 se invierte el orden». Tocar la guía se consulta con Javier (§10.2 de
`R5_cambios.md` ya lo deja abierto). Alternativa sin tocar la guía: otra serie para el E1 donde la inversión
aguante con MASE (`nsw_offences` Theft lo hacía según `ejercicios.md` §7, pero está en el E3).

### Media

**M1 · El comentario de Python del M11 llama «fallo 2» al AICc entre distintos d.** `templates_10_12.html` 698
(HTML 6804): «# El equivalente del fallo 2 en Python es PEOR…». En el taller nuevo el AICc es el **paso 3**, y el
paso 2 (la partición) es correcto: el comentario contradice la clave del paso 2. La R5 tocó el párrafo de encima
(689) y dejó este. *Propuesta:* «# El equivalente del paso 3 del taller en Python es PEOR, porque el n efectivo no
baja:», y en 708 «En R el nobs del Nilo baja a 100, 99 y 98».

**M2 · El E2 es una sola partición; D11 pide «E1–E3 … con al menos $3h$ orígenes».** `templates_10_12.html` 910
(«Reserva los últimos $16$ trimestres»), 941–952. La lección se sostiene desde muchos orígenes
(`vR5B_e2_movil.out`): con h = 8 y 24 orígenes la media tiene MAPE 6.08 % y MASE 1.69; con h = 16 y 48, 6.94 % y
1.96. *Propuesta:* rehacer (a) por origen móvil (h = 8, $T_0 = n - h - 23$, ventana expansiva, MASE con la escala
del primer entrenamiento) con las cifras de un bloque nuevo ejecutado; o, si se mantiene la partición porque el
ejercicio es de métricas, decirlo en el enunciado y anotarlo como excepción a D11 para Javier.

**M3 · Q2 contradice la frase c6-m2-15 del M2.** `chapter.js` 1731–1757. El M2 (HTML 3262–3263) dice que la
referencia honesta es «el naïve estacional en datos con estación» y que «es la que el MASE … pone en el
denominador»; Q2 marca como falsa «Contra el naïve estacional, porque la serie tiene estación, y con esa misma
escala» y su retro dice «No tienen por qué coincidir». La clave es defendible (el M2 abre con «la mejor de las
triviales» y su «Para practicar» de los corderos es este mismo orden), pero quien leyó c6-m2-15 tiene base para
elegir b o d. *Propuesta* (retro de a): «… La escala del MASE la fija el capítulo una vez por la estacionalidad:
con estación, el naïve estacional del entrenamiento. En el caso habitual coinciden, como dice el Módulo 2; cuando
el naïve le gana al estacional, como aquí, se separan: la referencia sigue a la serie y la escala no se mueve.» O
matizar c6-m2-15 en el M2 (fuera de mi lote).

**M4 · c6-m11-62 no se sostiene entera; no la firmo.** `templates_10_12.html` 686: «Los fallos del taller están en
las decisiones que no dan error y que dependen del contexto de los datos». Lo primero es cierto (0 avisos). Lo
segundo no describe el paso 4 (`length(coef(fit))` cuenta la deriva) ni el 9 (`as.numeric()` antes de
`accuracy()`): son descuidos de código, no decisiones que dependan de los datos. *Propuesta:* «Los fallos del
taller están en decisiones que no dan error ni aviso: el código corre y la cifra parece razonable.», con su
`hash_texto` nuevo y la nota ajustada.

**M5 · Pistas que dan el criterio, y un comentario del código que dice lo contrario de lo que hay.** Taller
(`chapter.js`): paso 6 (1495, «en qué otro procedimiento del capítulo las repetiría» = el origen móvil, la clave),
paso 8 (1551, «cuánto vale el mínimo de la serie» = el criterio), paso 9 (1579, «qué le pasa a la prueba al
convertirla» = `as.numeric`, la clave); pasos 5 y 7 rozan lo mismo. Quiz: Q2 (1734, «Son dos decisiones
distintas» descarta b y d), Q6 (1830, «a lo que dice de las dos validaciones que no avisaron» lleva a la frase del
M6 que es la clave: «hay que probar el modelo tan lejos como se le va a pedir»), Q10 (1908, «cuál de los tres casos
termina así»: recuerdo del M10). Como el resumen cuenta como acierto el segundo intento, el «X de 10» se infla.
Además el comentario de `chapter.js` 1698–1700 dice que «ninguna es de un caso que el capítulo … resuelvan en
pantalla», y Q6 es el polinomio del M6 con sus cifras (0.2511, 12.8984) y Q10 el desenlace de la TRM.
*Propuesta:* paso 6: «Piensa en cuántos números independientes hay detrás de esas dos cifras.»; paso 8: «Repasa en
qué condiciones el Módulo 4 da el MAPE por bueno.»; paso 9: «Vuelve al recuadro sobre <code>accuracy()</code> del
Módulo 5.»; Q2: «Repasa qué decide el Módulo 2 y qué decide el Módulo 5.»; Q6: «Pregúntate a qué distancia del
último dato visto prueba cada validación.»; y el comentario: «… salvo Q6 y Q10, que remiten al caso de su módulo».

**M6 · La guía atribuye a los asistentes lo que el taller no muestra.** `proyecto/modulos/m1-como-funciona.html`
100–105 (y la guía publicada, 3181–3186): «Los asistentes fallan en este curso de formas muy concretas, y el taller
del módulo 6.11 recorre varias». El M11 dice ahora que el análisis «está escrito para este taller»: no muestra a
ningún asistente fallando (D10: «lo del taller sobre la IA, reducido a lo que el capítulo muestra»). La primera
frase es anterior a la R5, pero la R5 reescribió la que la continúa. *Propuesta:* «Hay fallos que no dan error ni
aviso, los cometa una persona o un asistente, y el taller del módulo 6.11 recorre varios: …». En la misma línea, el
título del M11, «Taller: auditar un análisis asistido por IA», ya no describe lo que audita (Baja; «auditar un
análisis de pronóstico» bastaría, y el objetivo ya dice «lo escriba una persona o un asistente»).

### Baja

- **B1 · Patrón periódico en las claves del taller.** 2 4 1 3 | 2 4 1 3 | 4 2: los pasos 1–8 repiten un ciclo de
  cuatro. El auditor no lo ve. *Propuesta:* permutar las opciones de los pasos 5 y 6 (correcta en 3 y en 1).
- **B2 · El resumen del taller siempre manda al Módulo 11** (todas con `modulo: 11`, `chapter.js` 1353–1605).
  *Propuesta:* el módulo donde se enseña cada paso (2 → 6, 3 → 1, 5 → 1, 6 → 7, 7 → 6, 8 → 4, 9 → 5, 10 → 9; 1 y 4,
  que remiten a otros capítulos, en 11).
- **B3 · La nota del M11 promete más de lo que hay.** `templates_10_12.html` 530: «cada uno con su código, su salida
  y, en un comentario, la conclusión». Los pasos 1 y 10 no imprimen nada y solo los pasos 4, 5, 6 y 7 traen la
  conclusión en comentario. *Propuesta:* «cada uno con su código y, donde la hay, su salida y la conclusión que se
  saca de ella».
- **B4 · `ndiffs(log(tr))` en la retro del paso 3 y en el desplegable** (1416; `templates_10_12.html` 657): el orden
  del cap. 5 es `nsdiffs` y luego `ndiffs` sobre la serie con la diferencia estacional. Da lo mismo con KPSS
  (`ndiffs(diff(log(tr), 4))` = 1; con ADF y PP, 0). *Propuesta:* escribir la llamada del cap. 5, con el mismo 1.
- **B5 · Paso 1:** el correlograma es de `log(y)` en niveles, con una tendencia fuerte (5.87 → 1.22); el cap. 5
  (HTML 3459) lo prefiere sobre la serie sin tendencia. La clave «Nada» se sostiene (no sale ninguna cifra que
  engañe); la retro podría añadirlo.
- **B6 · La frase nueva de la guía sobre el M8** (`m2-que-serie-vale.html` 54–56): «a doce meses vista el SARIMA
  *airline* ya no se distingue con claridad de él». Es lo que dice el M8 con el estimador de defecto ($p = 0.0600$);
  con Bartlett, el que prescribe el preregistro de la guía, el M8 da $0.0380$. *Propuesta:* «a doce meses vista la
  ventaja del SARIMA *airline* sobre él queda en el borde de la significación».
- **B7 · Las comprobaciones nuevas de `audita_proyecto.py`** (629–635). `1 + 1 * 12 == 13 and 20 < 6 * 12 // 2 -
  13 < 25` es aritmética constante, siempre cierta: no comprueba nada del texto. Y `que_vale.split("La razón")[1]`
  revienta con `IndexError` (no falla con mensaje) si la frase desaparece. *Propuesta:* quitar la aritmética y
  `partes = que_vale.split("La razón", 1)`; `… and len(partes) == 2 and "ejercicio 1" not in partes[1][:300]`. La
  del `tsCV` (initial 102, T₀ 103 en el «Para practicar» del 6.7, que es el módulo que cita `m5-preregistro.html`
  86–87) es correcta y mínima.
- **B8 · Registro.** `redactado_por` de c6-m11-63 y c6-m11-64 dice «ronda R4»; las escribió la R5. La nota de
  c6-m12-66 remite a «c6-m11-08, que la R5 rehace»: la fila sigue en la lista, pero la nota ya no está al día. Las
  filas c6-m11-05/-06/-08 del inventario apuntan a líneas del HTML anterior (4949–4955).
- **B9 · Q8 es el «Para practicar» del M8 con otro estado.** Mismo objeto (`aus_births`; QLD en el M8, VIC en Q8),
  mismo diseño (60 orígenes, h = 12, DM con Bartlett en 1, 6 y 12, porcentaje de orígenes ganados) y mismo
  desenlace; el E1 (c) lo repite una tercera vez. No filtra cifras, pero «ninguna serie del quiz sale en otra
  práctica» (`R5_cambios.md` §3) solo es cierto al nivel del estado.
- **B10 · El enunciado del E3 (c) da la respuesta de (a)**: «Por qué el *airline* cubre de menos». *Propuesta:*
  «(c) Explica la cobertura del *airline*: compara …».
- **B11 · Retros que adelantan un poco:** la del paso 2 («la tratan los pasos siguientes») avisa de que hay pasos
  posteriores con la prueba mal usada; la del paso 5 trae ya el RMSE desde 40 orígenes que el paso 6 pide buscar; la
  del paso 9 contiene la mitad de Q2 (la escala del MASE con estación).
- **B12 · Q4 enseña algo que el M4 no trata** (Celsius y Fahrenheit, «el porcentaje necesita un cero con
  sentido»). Es cierto y la propia retro lo demuestra con la cuenta; sin marca, como dice `R5_cambios.md` §7. Lo
  acepto.

## 3 · Fichas de los ejercicios

| Ej. | Serie nueva | Orígenes | Cifras | Conclusiones | Pista | Veredicto |
|---|---|---|---|---|---|---|
| E1 `us_change` Consumption | Sí (solo en el cap. 6) | 60 ≥ 3h = 24 | todas salen | **(b) falla con MASE (A1)**; (a) y (c) correctas: el modelo mejora a la media solo a h = 1 | dice por dónde entrar (sin estación → referencias y escala; ≥ 24 orígenes); no da la conclusión | se puede mejorar (A1 obligado) |
| E2 `aus_production` Beer | Sí la columna (el conjunto lo usa el quiz del cap. 1 con Gas) | **1 partición (M2)** | todas salen | correctas: MAPE 6.36 % con MASE 1.77; el recorrido del 27.6 % del nivel; la media de entrenamiento (414.7) está cerca del nivel de la prueba | pide poner mínimo, máximo y media junto a la tabla: entrada, no conclusión | se puede mejorar (M2) |
| E3 `nsw_offences` Theft | Sí en la práctica de ejercicios (otra categoría en el quiz del cap. 5) | 60 ≥ 36 | todas salen | correctas: el *airline* subcubre y el naïve sobrecubre; el Winkler cambia de ganador (80 %: 8501.1 < 10527.6; 95 %: 18394.0 > 15572.6) y la explicación por 2/α (40 frente a 10) es la buena; σ del modelo la mitad del error real, sin sesgo | da el método para (c) (la mitad superior entre `qnorm(0.975)`), no la conclusión | sirve (B10) |

## 4 · Fichas del quiz (`chapter.js` 1701–1932)

| # | Mód. | Clave | Retros | Pista | Nota |
|---|---|---|---|---|---|
| 1 | 1 | c, correcta | ciertas; la de b (fila Training de `accuracy(fc, te)`) es fina y correcta | remite al M1 | sirve |
| 2 | 2 | a, defendible | ciertas | da el criterio (M5) | **M3** |
| 3 | 3 | d, correcta (A gana por RMSE, B por MAE) | cifras exactas | «calcula», sin criterio | sirve; c y d de igual longitud |
| 4 | 4 | {1, 3}, correcta | sMAPE (denominador |y|+|ŷ| como en el M4) y Fahrenheit ciertos | apunta a «unidades u origen de la escala»: casi da la d | B12 |
| 5 | 5 | 1.5 ± 0.01, correcta | 0.3438 y 0.6667 ciertos | da el procedimiento (diferencias de la definición), no el número | sirve |
| 6 | 6 | b, correcta | 0.2511/12.8984 del M6 | lleva a la frase clave del M6 | **M5** (recuerdo) |
| 7 | 7 | 59 ± 0.5, correcta (comprobada con `tsCV`) | 53 y 52 orígenes ciertos | experimento, sin regla | sirve; practica lo del M7 (b) a propósito |
| 8 | 8 | a, correcta | todas las cifras salen; la de d (autocovarianzas hasta h − 1) repite c6-m8-04 | «Lee cada p con su horizonte» casi descarta b | B9 |
| 9 | 9 | 220 ± 0.5, correcta | 120 y 200 ciertos | da la fórmula, que es lo que se practica | sirve |
| 10 | 10 | c, correcta | «Es el desenlace de la TRM»: allí el primero por RMSE era el naïve, no el modelo; el desenlace (empate) sí es el mismo | recuerdo del M10 | **M5** |

Una pregunta por módulo del 1 al 10. Longitudes parejas (§1). Ninguna retro trae una cifra falsa ni la cifra de
otro ítem; las de Q8 y Q10 adelantan la lectura del E1 (c) (B9).

## 5 · Fichas del taller (`chapter.js` 1350–1631; análisis en `templates_10_12.html` 535–589)

| Paso | Clave | ¿Lo es según el capítulo? | Cifras de la retro | Pista |
|---|---|---|---|---|
| 1 Serie y ACF(log) hasta 16 | Nada | sí (cap. 5: ≥ 3m = 12) | — | correcta (B5) |
| 2 Prueba de 8 trimestres | Nada | sí (M6: prueba $y_{T+1..T+h}$, temporal) | — | correcta |
| 3 AICc con d ∈ {0, 1} | Corregir | sí (M1, tabla: «con el mismo d y D»; cap. 4 M6) | 142/141, −581.34/−578.30, `ndiffs` 1: salen | entrada (B4) |
| 4 `fitdf = length(coef(fit))` | Corregir | sí (cap. 4: `fitdf = p + q`; `checkresiduals` da df 4) | 0.3962 → 0.5628: salen | entrada |
| 5 RMSE de `accuracy(fit)` | Corregir | sí (M1) | 0.1671, 1.51: salen | roza el criterio |
| 6 Una partición | Corregir | sí (M7, M10, guía) | 95 %, 0.0504–0.2549: salen | **da la clave (M5)** |
| 7 Elegir mirando la prueba | Corregir | sí (M6, «la otra fuga») | 24.º de 36, 0.1668: salen | roza el criterio |
| 8 MAPE de la prueba | Nada | sí (M4: serie positiva y lejos del cero) | 1.218: sale | **da el criterio (M5)** |
| 9 `as.numeric()` | Corregir | sí (M5) | 0.8154/0.6488: salen | **da la clave (M5)** |
| 10 Reajuste y abanico | Nada | sí; queda la cobertura (M9) | `biasadj` no cambia el intervalo: cierto | correcta |

La partición única (6) y los grados de libertad (4) están; el paso 6 viejo, que contradecía al M6, salió; nadie
anuncia cuántos fallos hay; la lista de verificación va detrás del taller y las comprobaciones, en un desplegable
cerrado. Sobre la IA, el M11 se limita a la regla del curso (c6-m11-60, -61); el título y la guía, no (M6).

## 6 · Guía del proyecto, portada y registro

- **Guía.** El párrafo nuevo de `m1-como-funciona.html` nombra cinco de los seis fallos del taller (falta
  `as.numeric`, cubierto por «varias»): cierto. Las dos frases de `m2-que-serie-vale.html`: la cuenta de las 13
  observaciones es correcta (6 años, T₀ = 36, 36 − 13 = 23, «poco más de veinte»); la del M8, B6. Las dos
  comprobaciones nuevas de `audita_proyecto.py`: la de `tsCV`, correcta; la de la longitud mínima, B7. Ni fechas,
  ni rúbrica, ni calendario cambiaron (el diff son esos tres párrafos). **Pero la guía conserva otra remisión al E1
  (`m7-informe.html` 69–70) que la ronda no revisó, y es la que A1 deja sin apoyo.**
- **Portada y README:** 75 preguntas y 69 ejercicios, lo que cuenta `cuenta_sitio.py`.
- **Registro.** c6-m11-63 (`propia`): cierto; `marcas()` de `verifica_bloques_cap6.py` lee la marca tras el código, y
  el verificador da 824/824. **Firmo.** c6-m11-64 (`propia`): cierto, 0 avisos y 0 mensajes con código propio.
  **Firmo.** c6-m11-62: **no firmo** (M4). En el quiz, el taller y los ejercicios no queda afirmación que exija obra
  sin marcar salvo las reglas que repiten entradas ya registradas (`fitdf` = c4, sMAPE = c6-m4, `dm.test` =
  c6-m8-04, `biasadj` = c6-m3-07/-08) y la de Fahrenheit (B12). `audita_citas.py` en verde.

Firmas: `diagnostico/cap6/comprobaciones/v5_firmas_B.txt` (c6-m11-63, c6-m11-64).

## 7 · Comparación con `R5_cambios.md` (leído después de lo anterior)

| `R5_cambios.md` | Lo que encontré |
|---|---|
| §2 E1: «no coinciden, y se invierte el podio (lo que exige `audita_proyecto.py`)»; §10.4: la inversión es «por un margen mínimo; la lectura lo dice» | Más que mínima: **con MASE no hay inversión** (A1). La frase se conservó para satisfacer al auditor, y la guía se apoya en ella |
| §2 E2 | Cifras correctas; no menciona que es una sola partición frente a D11 (M2) |
| §3 «Ninguna retro trae una cifra de otro ítem ni de un ejercicio posterior; ninguna serie del quiz sale en otra práctica» | Cifras: cierto. Series: Q8 usa el objeto y el diseño del «Para practicar» del M8 (B9) |
| §3 longitudes: «la más larga acierta 1 de 10 en el taller» | Yo mido 0 en solitario (empates en 6 y 9); igual de sano |
| §4 «cada paso un bloque con su salida y, en comentario, la conclusión» | No todos (B3) |
| §4 taller y fallos; «sobre la IA queda solo la regla del curso» | Confirmado en el M11; no en el título ni en la guía (M6). No se menciona el «fallo 2» del comentario de Python (M1) |
| §5 guía | Confirmado; falta `m7-informe.html` (A1); B6, B7 |
| §7 registro; §10.7 `redactado_por` | Confirmado (B8). c6-m11-62: no firmo (M4) |
| §9: 824/824, 12/12, recorrido 10/10 · 10 al segundo · 0/10 | Reproducido en 8768/9282 |
| §10.6 paso 4: el p no cambia la conclusión | Cierto (0.3962 y 0.5628), y la retro lo dice |

## 8 · Guiones de esta verificación (`diagnostico/cap6/comprobaciones/`)

`vR5B_extrae.py` (copia los bloques del HTML ensamblado a carpetas vacías) · `vR5B_bloques/` (cada bloque y su
`salida.txt`) · `vR5B_cifras.R` · `.out` (series, avisos, retros del taller y del quiz, E1 por MASE) ·
`vR5B_e2_movil.R` · `.out` · `vR5B_longitudes.py` · `.out` · `vR5B_recorrido.js` · `.out` (HTTP 8768, CDP 9282,
cerrados al terminar) · `vR5B_verifica_todo.out` · `vR5B_bloques_cap6.out` · `v5_firmas_B.txt`. Ningún literal de
libro; las ayudas de R se leyeron en el scratchpad.

## Segunda lectura (2026-12-03)

Tras la §11 de `R5_cambios.md`. Los mismos guiones, vueltos a correr sobre el árbol corregido: bloques copiados del
HTML ensamblado a carpetas vacías (`vR5B_bloques_2/`), recorrido por HTTP en 8768 con CDP en 9282, los dos cerrados
(`vR5B_recorrido.out`; la primera pasada queda en `vR5B_recorrido_1.out`), longitudes (`vR5B_longitudes.out`; antes
`_1`), posición, auditores y verificadores (`vR5B_verifica_todo_2.out`, `vR5B_bloques_cap6_2.out`).

| Hallazgo | Estado | Comprobación |
|---|---|---|
| **A1** E1 | **Resuelto.** El bloque imprime el MASE de la partición (0.4573 · 0.4677 · 0.4677 · 0.4678), y la respuesta y la lectura (b) dicen lo que dan los datos: con el MASE preregistrado coinciden; solo el RMSE pone a la media delante, por una milésima; un tramo de ocho trimestres no separa métodos | 17 de 17 `#>` idénticas en carpeta vacía. «el mismo orden» con media y naïve empatados es aceptable: la frase dice «empatados» |
| A1 guía | **Resuelto.** `m7-informe.html` remite al Nilo del 6.10 («la deriva pasa del primer puesto con una partición al último con treinta y seis orígenes»), que es lo que dice el M10 (c6-m10-18). `audita_proyecto.py` comprueba esa frase en el M10 y en la guía; `CITADOS` añade «6.10: Tres casos», título real del módulo. Ninguna otra remisión de la guía al E1 | `ensambla_proyecto.py --revisar` igual; `audita_proyecto.py` 304 comprobaciones, 0 fallos |
| **M1** comentario del M11 | **Resuelto**: «el paso 3 del taller», «el nobs del Nilo» | `templates_10_12.html` 706, 716 |
| **M2** E2 | **Resuelto.** Origen móvil, h = 8, 24 orígenes (3h), expansiva, MASE con la escala estacional del primer entrenamiento: media MAPE 6.08 %, MASE 1.69; naïve estacional 3.22 %, 0.86. Coincide con mi cálculo independiente (`vR5B_e2_movil.out`). (b) mide el tramo evaluado (374–506, media 427.3, 30.9 %) | 9 marcas: las cifras son idénticas; en `Rscript` a 80 columnas la última salida se parte en dos líneas, en una consola ancha sale en una (cosmético, el verificador de bloques la acepta) |
| **M3** Q2 | **Resuelto** sin contradecir c6-m2-14/-15: serie mensual sin estación y parecida a una caminata → naïve y escala del naïve a un paso; los distractores son la escala por defecto de `accuracy()` con un `ts` mensual y el naïve estacional «por ser mensual», los dos con retro cierta. El ítem es ahora más fácil (el enunciado da las dos propiedades), pero mide la distinción que el M5 enseña (la TRM del M5, l. 82) | recorrido: correcta marcada, retros a la vista |
| **M4** c6-m11-62 | **Resuelto**: «decisiones que no dan error ni aviso: el código corre y la cifra parece razonable». Cierto para los seis pasos a corregir (0 avisos medidos; cada cifra plausible). **Firmo** | `vR5B_cifras.out` §1 |
| **M5** pistas y comentario | **Resuelto.** Pasos 5–9 remiten al módulo sin nombrar la propiedad; Q2, Q6 y Q10, ídem (la de Q10, «separa lo que dice el RMSE agregado de lo que dice el contraste», orienta sin dar la opción). El comentario de `chapter.js` dice ya que Q6 y Q10 remiten al caso de su módulo | lectura |
| **M6** guía y asistentes | **Resuelto**: «Hay fallos que no dan error ni aviso, los cometa una persona o un asistente». El título del M11 sigue «asistido por IA» (era Baja; no se tocó, lo dejo así) | diff |
| B1 claves del taller | **Resuelto**: 2 4 1 3 1 3 2 4 4 1; con el quiz, 5-3-4-4 de 16, racha 2; auditor en verde | `audita_posicion_correcta.py` |
| B2 módulo por paso | **Resuelto**: el resumen manda a los módulos 1, 4, 5, 6, 7, 9 y 11 | recorrido, pasada con fallos |
| B3–B5, B6, B7, B8, B10, B11 | **Resueltos.** Paso 3: `nsdiffs()` y luego `ndiffs()` sobre la diferencia estacional, 1 y 1 (comprobado); paso 1, la salvedad del cap. 5; paso 2 ya no anuncia lo que viene; paso 5 usa el 0.1391 que está a la vista en el paso 6; guía M8 «en el borde de la significación»; auditor sin aritmética constante y sin `IndexError` (lee el texto tras «La razón:»); `redactado_por` de la R5; E3 (c) «Explica la cobertura» | lectura y reejecución |
| B9, B12 | Aceptados por la maestra; sin objeción | — |

**Nada nuevo roto.** Recorrido por HTTP del taller y del quiz en las tres pasadas: «10 de 10» al primero, «0 al
primer intento, 10 al segundo», «0 de 10»; 0 `.katex-error`, 0 `$` sueltos, desplegable cerrado, ninguna mención de
cuántos fallos hay; consola, solo el 404 de `favicon.ico`. Longitudes: en el taller la más larga no acierta nunca
en solitario (0.95–1.03); en el quiz acierta 2 de 7, las dos por empate (Q2 81 = 81; la múltiple). Taller y E1–E3:
todas las líneas `#>` salen. `audita_citas.py` OK; `cuenta_sitio.py`: 75 y 69, lo escrito.

**Registro.** c6-m11-62 (prosa y nota nuevas): cierta tal como queda. **Firmo.** c6-m12-66 (nota al día): la regla
es del curso, la fila «Que las cifras de los comentarios sean salida real» sigue en la lista del M11 con el mismo
texto y c6-m11-63 la explica; la remisión es correcta. **Firmo.** Añadidas al final de `v5_firmas_B.txt` (quedan
c6-m11-63, c6-m11-64, c6-m11-62, c6-m12-66).

**Verificadores:** `verifica_todo.py` **12 de 12 en verde** (capítulos 4–6 y guía reproducibles); 
`verifica_bloques_cap6.py --html` **833 de 833** cifras, 293 marcas, 0 discrepancias.

**Veredicto de la segunda lectura:** los hallazgos A1, M1–M6 y las Bajas corregidas quedan resueltos y no veo
ninguno nuevo. Queda solo lo aceptado (B9, B12) y el título del M11, que no cambié de opinión en dejar como Baja.
