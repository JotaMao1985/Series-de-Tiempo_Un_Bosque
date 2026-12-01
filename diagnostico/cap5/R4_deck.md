# Capítulo 5 · R4 · el deck alineado con el capítulo

Fecha: 2026-11-26. Alcance: que `Htmls_Series/diapositivas/fuentes/capitulo_5.md` diga lo mismo que
`Htmls_Series/capitulo-5-sarima.html` tras la ronda de fuentes (R4), ni más. Cada cambio remite a la afirmación del
registro (`bibliografia/contraste/cap5.yml`, fila de «Cambios de prosa» de `R4_cambios.md`) o a la línea del
capítulo que lo respalda. Ningún literal de libro en el deck ni aquí; ninguna cifra nueva sin claim.

Archivos tocados: `fuentes/capitulo_5.md`, `fuentes/verificacion/verifica_cifras_cap5.py`,
`fuentes/verificacion/verificacion_cifras_cap5.md` (lo reescribe el verificador) y el deck construido
`capitulo-5-sarima.html`. El capítulo y `ensamblado/cap5/` no se tocaron.

## Resultado

| comprobación | resultado |
|---|---|
| `construir.py fuentes/capitulo_5.md` | 84 diapositivas; los 4 avisos de ritmo son los de antes (no cambió la estructura) |
| `verifica_cifras_cap5.py` | **842 claims, 842 verificados** (61 definiciones o convenciones), 0 no coinciden, 3 `[SIN VERIFICAR]`; código R 4 bloques, 2/2, 4/4, 4/4, 2/2; «todo verificado y cubierto» (antes: 773 de 775) |
| `revisar.py … --capturas diagnostico/cap5/capturas/r4deck` | 84 diapositivas, todas ≥ 88 %; capturas y `hoja.png` en esa carpeta |
| `sin_literales_diagnostico.py` | 0 coincidencias |

## Diapositiva por diapositiva

| diapositiva (título nuevo si cambió) | antes → después | por qué |
|---|---|---|
| Leyenda «Cada afirmación es un dato…», notas | La lista de lo no contrastado incluía quién acuñó *airline* y «el más usado», la tabla del M11 «resumida de M4 y M5» y los capítulos de Shumway y Box et al. → quedan solo el origen de la TRM y la numeración de Shumway en la 4.ª; el *airline* y la tabla dicen lo que el capítulo respalda | c5-m5-01, c5-m5-03 (retirada), c5-m11-25…-30, c5-m11-56 (`pendiente`), c5-m11-57 |
| Divisor del M1 | «toda la estructura que el mejor ARIMA no estacional no capturaba» → «la estructura sobrante más fuerte del ARIMA no estacional que se eligió allí» | c5-m1-01 (J1 del verificador A) |
| «El capítulo 4 dejó **la estructura sobrante más fuerte** en los múltiplos de 12» (antes «toda la estructura sobrante») | «El mejor ARIMA no estacional» → «el que eligió allí la búsqueda exhaustiva —dentro del tope de cinco términos ARMA de `auto.arima()`—»; «lo que falta… está en 12, 24, 36» → «lo más grande de lo que falta»; notas: «mejor con p + q ≤ 5» → elegido dentro del tope (p + q + P + Q), no el mejor sin tope, y no son las únicas barras fuera | c5-m1-01 |
| «La estacionalidad tiene un periodo fijado…» | «52 semanal» → «unos 52 (un año no tiene un número entero de semanas)»; «ciclo de duración variable y desconocida: los 11.22 años» → «duración que no es fija… pseudo-periodo ajustado de 11.22 años»; fuente con FPP3 §2.1 y §2.3 | c5-m1-04, c5-m1-05 |
| «Con datos mensuales la estacionalidad está en 12…» | «con 20 o 24 se ve un pico» → «con los de `acf()` en 144 meses solo el del 12, y con los de `Acf()`, el del 12 y el del 24» | c5-m1-09 (J4 del verificador A) |
| «Cuatro filas se parecen…» | «ρ̂ₖ grande en **todos** los rezagos» → «grandes que **decaen despacio**»; «se hace **después**» → «se hace mejor después» | c5-m1-11, c5-m1-50 |
| Pregunta «¿Es estacional una serie con ρ̂₁₂ = 0.636…?» | «la tendencia infla **todos** los ρ̂ₖ» → «hace grandes los ρ̂ₖ, que decaen despacio» | c5-m1-11 (coherencia) |
| Divisor del M2, notas | «Lo único genuinamente nuevo» → «Lo genuinamente nuevo» | c5-m2-10 |
| «Un SARIMA escribe el mismo modelo…» | «lo de los capítulos 3 y 4» → «siguen las mismas técnicas de los capítulos 3 y 4, aplicadas al polinomio ya multiplicado» | c5-m2-03 |
| «La varianza se pide a la serie diferenciada, **y con parte AR regular ya no se factoriza**» (antes «y solo se factoriza si el modelo es MA puro») | «no hay varianza finita» → «no es estacionario, no tiene una varianza constante» (también en notas); «parte AR» → «parte AR regular» (viñetas y notas) | c5-m2-15, c5-m2-20, c5-m2-21: con AR estacional y MA regular de orden 1 sí se factoriza, así que «solo si es MA puro» ya no es lo que dice el capítulo |
| «En R el periodo va en `seasonal`…» | «la forma no multiplicativa necesita 13 parámetros» → «sería un MA(13) con `fixed=`: 13 coeficientes, 10 fijos en cero y 3 libres en lugar de 2» | c5-m2-11 (comentario del bloque) |
| Pregunta «`ndiffs()` da 0… ¿qué significa?» | opción 3 «la estacionalidad tapa la tendencia» → «con la estacionalidad dentro, la prueba no ve la raíz unitaria regular»; nota que lo explica | c5-m11-47 y la explicación de la autoevaluación 4; el enunciado de esa pregunta en el capítulo conserva «tapa la tendencia» (anotado para la R5) |
| Idea «Primero D, después d» | «La estacionalidad domina la varianza y esconde la tendencia» → «Es el orden que se recomienda cuando la estacionalidad es fuerte, y el que sigue `auto.arima` al elegir las diferencias»; notas con FPP3 §9.1 y Hyndman y Khandakar (2008, p. 10), y que el mecanismo de la varianza es solo lo comprobado en R (M8) | c5-m3-53, c5-m8-51, c5-m8-02 |
| «`nsdiffs()` **usa por defecto la prueba `seas`**, y `seas` y `ocsb` no dan lo mismo» (antes «cambió de prueba por defecto») | Fuera «antes era `ocsb`… el cambio entró en forecast 8.3», la fuente `NEWS.md` y «la prueba antigua» de las notas; entra lo que dice la ayuda: `seas` con umbral 0.64, y `ocsb`, `ch` y `hegy` disponibles; la tabla de las pruebas se queda | c5-m3-21, c5-m3-22 (retirada), c5-m11-91; decisión D9 |
| Idea «Los satélites no piden parámetros» | «es el error de conteo más frecuente» → «Contarlas como parámetros propios es un error de conteo» | c5-m4-05, c5-m4-06 (retirada) |
| «En el *airline*, el producto es exacto; con parte AR **regular** solo se parece» | «Con parte AR» → «con parte AR regular» (título, texto y notas) | c5-m2-20 |
| Flujo «El protocolo tiene cinco etapas…» | etapa 5: «Ljung–Box con 2m rezagos» → «(sin pasar de T/5)» | texto del ciclo, etapa 5 (`ETAPAS_CICLO`) |
| «El *airline*: dos diferencias y dos MA…» | Fuera la opinión «punto de partida de casi cualquier serie mensual… “el SARIMA más usado del mundo” [SIN VERIFICAR]» y la nota «Box y Jenkins lo llamaron así»; entra solo lo de Cryer y Chan (se popularizó en el libro de Box y Jenkins y llegó a conocerse como *airline*), sin año; «∇∇₁₂ deja estacionaria a casi cualquier serie mensual» → «a las dos series de la tabla», con la cautela de Cryer y Chan (p. 232) | c5-m5-01, c5-m5-03 (retirada), c5-m5-04 |
| «Dos series sin nada en común…» | + «dos series no prueban que sirva para cualquier serie mensual, pero sí que es un candidato razonable con el que empezar» | c5-m5-06 |
| «Los pesos ψ suben en escalones…», notas | «el error de pronosticar el próximo julio se parece más…» → «dentro de cada año el error se acumula a ritmo constante y, al cruzar el rezago estacional, da un salto» | c5-m5-11 |
| «Frente a una caminata…» | «el primer año, los dos MA amortiguan» → «amortigua el MA regular (el estacional aún no interviene)» | c5-m5-09 |
| Cierre de la clase 1 | «Sobrediferenciar deja una señal» → «puede dejar»; «El *airline* es el punto de partida» → «el modelo de referencia del capítulo» | c5-m11-34, c5-m11-35 |
| «Lo que dejó la clase 1» | «La estructura que faltaba estaba entera en los múltiplos de 12» → «La estructura sobrante más fuerte estaba en los múltiplos de 12» | c5-m1-01 |
| «Dos hábitos nuevos…» | «Doce de diferencia pesan más que cualquier parámetro» → «Otros datos, y doce observaciones menos, mueven el AICc mucho más que lo que penaliza un parámetro»; Ljung–Box «con un tope en T/5»; la opinión ya no llama a las dos «reglas del capítulo»: la segunda es la que se sugiere (FPP3 §9.6 y §5.4 en la fuente); notas: 72 meses → 14 rezagos | c5-m6-03, c5-m6-04, c5-m8-05 |
| «En la rejilla de 36 modelos…» | «los rivales gastan parámetros sin mejorar el diagnóstico» → seis modelos a menos de 2 puntos (umbral de convención del curso), ninguno cambia el diagnóstico, cinco gastan más y el sexto, (1,1,0)(0,1,1)₁₂, tiene dos y deja Ljung–Box p = 0.0761 frente a 0.2330 | c5-m6-07, c5-m6-53, c5-m6-54 (J2 del verificador A) |
| «Etapas 1 a 3…», notas | «aditiva, que es la que un SARIMA sabe modelar» → «transformar para estabilizar la varianza es, cuando hace falta, uno de los primeros pasos para ajustar un ARIMA» | c5-m7-02 |
| «Etapa 5…» | Ljung–Box(36): «No rechaza» → «No rechaza (el de 36 pasa de T/5: solo complemento)» | c5-m7-61 |
| «Los satélites, comprobados…», notas | «no produce esos satélites» → «no produce el satélite del 13»; «el error de conteo más frecuente» → «error de conteo» | c5-m7-12, c5-m7-56 |
| «USAccDeaths vuelve a elegir el *airline*…» | + «con 72 meses el tope T/5 deja 14 rezagos, y Ljung–Box(14) da p = 0.336: la conclusión es la misma» | c5-m8-05 (Medio del verificador B) |
| «La TRM es mensual y no tiene estacionalidad…» | «Un precio de mercado no debería tener estación» → arbitraje + «coincide con la hipótesis de mercados eficientes tal como la presenta FPP3 (§1.1) para los tipos de cambio», con el matiz del promedio; notas: fuera «el volumen negociado o la volatilidad sí suelen tener patrón de calendario»; entra que las cuatro comprobaciones no son independientes | c5-m8-11, c5-m8-12 (retirada), y el párrafo del M8 tras la tabla |
| «El SARIMA no ve lo que el calendario…», notas | + la indicadora de Pascua no se reparte entre dos meses, como hace FPP3 §7.4 | c5-m9-03 |
| «SARIMAX es una regresión…» | «el error estándar de un MCO ingenuo… suele quedarse corto» → «da pruebas incorrectas y, en la mayoría de los casos, valores p demasiado pequeños» (FPP3 §10.1) | c5-m9-07 |
| «Ganar 7.5 puntos de AICc **no asegura** pronosticar mejor» (antes «no es») | «sobre 131 observaciones también añaden varianza» → «sobre la muestra de entrenamiento también pueden añadir varianza»; notas: «responden preguntas distintas» → «el AICc, aunque se recomienda para pronosticar, se calcula dentro de la muestra y no sustituye medir el error fuera de ella»; «conocer» → «conocer o pronosticar» los regresores | c5-m9-13 |
| «Con m grande el SARIMA falla por tres motivos» | «con datos diarios el periodo anual es 365.25» → + «con datos semanales, un año no tiene un número entero de semanas» | c5-m10-03 |
| «Hace falta K = 5…», notas | fuera «la sinusoide no representa bien el pico de verano»; queda que hasta K = 4 Ljung–Box rechaza, y que el simulador lo plantea como pregunta | c5-m10-08 (retirada en la R3/R4) |
| Pregunta «Regresión armónica con AICc −521.2…» | «no están en la misma escala» → + «no son solo doce puntos menos: son datos distintos, la serie diferenciada de otra manera» | c5-m10-09 (Medio del verificador B) |
| «SARIMA, Fourier o STL…», notas | «el SARIMA sigue ganando» → «desde 61 orígenes, sigue por delante en el RMSE medio, aunque no en cada origen ni en cada mes del horizonte» | c5-m10-57 |
| «Con una sola partición…» | «la única en que son comparables» → «la misma para todos los métodos» | c5-m11-01 |
| «El SARIMA frente a lo que se usa hoy…» | Tabla rehecha con las celdas del capítulo: fuera la fila de los *transformers*, «RNN / LSTM» → «Redes neuronales (NNAR)», fuera «n de decenas a cientos», «quiebres», «robusto, automático», «series de negocio», «intervalos mal calibrados», «miles de series», «con 144 puntos no hay con qué entrenar»; `Opinión [SIN VERIFICAR] Resumen… de M4 y M5` → `Interpretación`: cada celda dice lo que sostiene la fuente que cita el capítulo, y la única sin fuente (`ets()` sin regresores) se comprobó en R; fuente: FPP3 §8.5, §9.8, §10.5, §12.1, §12.2, §12.4 y Hyndman y Khandakar (2008, p. 12); notas: por qué estudiarlo (144 observaciones, ganó desde 61 orígenes), «no están instalados» → «aquí no se calcularon», y lo recortado para proyectar (§9.10 del ETS, la velocidad de Prophet) | c5-m11-10, c5-m11-11…-25, c5-m11-26…-28 (retiradas), c5-m11-29, c5-m11-30, c5-m11-87 |
| Cierre del capítulo | «El *airline* es el punto de partida; el diagnóstico (Ljung–Box con 2m) lo certifica» → «el modelo de referencia del capítulo; Ljung–Box con 2m rezagos, o T/5 si es menor» | c5-m11-35, c5-m11-36 |
| «Para seguir: tres ejercicios y las lecturas» | Lecturas como la tabla nueva del capítulo: FPP3 §9.9 (con H02) y §12.1 (STL y Fourier con varios periodos); §7.4 y §10.5; **entra** Cryer y Chan, Cap. 10; Shumway y Stoffer: «cap. 3.9 [SIN VERIFICAR]» → «en la 3.ª, § 3.9 del cap. 3; la numeración de la 4.ª, [SIN VERIFICAR]»; Box et al.: «cap. 9 [SIN VERIFICAR]» → «(5.ª ed.): el texto clásico que popularizó el modelado ARIMA», sin capítulo ni año; notas al día | c5-m11-53…-57, c5-m11-90 |

## Claims del verificador

- **Re-anclados (clave nueva por título nuevo):** «El capítulo 4 dejó toda la estructura» → «El capítulo 4 dejó la estructura sobrante»;
  «cambió de prueba por defecto» → «usa por defecto la prueba». Las claves de «La varianza se pide…» y «Ganar 7.5 puntos
  de AICc» siguen encajando con el título nuevo. **Clave nueva:** «Primero \(D\), después» (la idea no tenía claims y
  ahora lleva cifras en las notas).
- **Retirados (2):** «8.3» (NEWS de forecast) en la diapositiva de `nsdiffs()`, sustituido por la comprobación de que
  `formals(nsdiffs)$test` empieza por `seas`; «131» en «Ganar 7.5…», que ya no se muestra. Y dos `sin_verificar`: el
  del *airline* y el de la tabla del M11; el de las lecturas pasa a «Shumway y Stoffer: numeración en la 4.ª edición»
  y el de la leyenda, a «origen de la TRM · numeración de Shumway y Stoffer en la 4.ª edición». El `permite` del 20
  (rezagos por defecto) sale con la frase.
- **Ajustados sin relajar:** los dos claims `CH_` de las lecturas, que fallaban: «Cap. 3.9» → `CH_("3.ª ed.: cap. 3, § 3.9")`
  + `CH_("La numeración de la 4.ª puede ser otra")`; «§ 7.4, § 10.5 Regresores de calendario y regresión armónica
  dinámica» → `CH_("§ 7.4, § 10.5 Regresores de calendario")` + `CH_("y regresión armónica dinámica: términos de Fourier
  con errores ARIMA")` (la cita que el capítulo metió en medio partía la aguja vieja).
- **Añadidos (69):** cada cifra nueva tiene el suyo (0.64 con la ayuda de `nsdiffs` y el capítulo; 0.0761 con J y el
  capítulo; 14 = ⌊72/5⌋ y 0.336 con el capítulo, que lo imprime de una salida real; 72 y 61 con J; secciones y páginas
  de las citas —§1.1, §2.1, §2.3, §5.4, §7.4, §8.5, §9.1, §9.6, §9.8, §9.10, §9.12, §10.1, §10.5, §12.1, §12.2, §12.4,
  2008, p. 10, p. 12, p. 232, pp. 240–241— con la cita tal como la imprime el capítulo), más comprobaciones de tipo
  «capítulo» que exigen el texto nuevo (y, con `BOOL_`, que ya no estén «Trampa de versión», «más usado», «lo llamaron
  así», «sabe modelar», «volatilidad», «pico de verano», «sigue ganando», «Transformers», «LSTM» ni «M4 y M5»), la
  cuenta de los seis modelos a menos de 2 puntos sobre la rejilla de J y una comprobación por cada celda de la tabla
  del M11. Total: 775 − 2 + 69 = **842**.
- Una observación nueva al principio de `OBSERVACIONES` remite a este registro.

## Lo que queda a la vista (no se tocó)

1. **El resumen del capítulo** sigue diciendo «la estacionalidad se ve en m, 2m, 3m, y **solo** sobre la serie sin
   tendencia», mientras el Módulo 1 dice ahora «de preferencia» (c5-m1-16, c5-m1-50). El cierre de la clase 1 copia el
   resumen y se dejó así; si el resumen cambia, el deck debe seguirlo.
2. **La pregunta 4 de la autoevaluación** conserva en su enunciado «domina la varianza y tapa la tendencia» (arrastre
   para la R5). La opción del deck dice lo de la prosa y la explicación; la nota lo advierte.
3. **Etiquetas:** la historia del nombre *airline* va como `Dato`, igual que la línea de la ayuda de R que la acompaña;
   la leyenda del deck reserva `Dato` para cifras. La tabla del M11 va como `Interpretación` (lectura del capítulo de
   sus fuentes). Si se prefiere otra convención para las afirmaciones atribuidas, son dos diapositivas.
4. Se dejan como en el capítulo: «22 o 23 laborables» (abierto en `R4_cambios.md`), el divisor del M5 («aparece una y
   otra vez», como el objetivo del módulo) y el argumento del arbitraje de la TRM, que el capítulo conserva.
5. `verifica_directo_cap5.R` no se ejecutó: ningún claim nuevo lo necesita.

## R5 · el deck tras la ronda de práctica del capítulo (2026-11-30)

La R5 del capítulo (`R5_cambios.md`, con su §11) rehízo la autoevaluación (de 8 a 11 preguntas, una por módulo,
con otras series), los ejercicios 1 a 3 (PBS A10, un *airline* simulado, `aus_retail`) y añadió diez «Para
practicar». Antes de alinear, el verificador daba 837 de 842: cinco claims buscaban el quiz o el E2 antiguos.

| comprobación | resultado |
|---|---|
| `construir.py` | 84 diapositivas; avisos de ritmo y de palabras solo orientativos (ninguna lámina nueva) |
| `verifica_cifras_cap5.py` | **849 claims, 849 verificados**, 0 no coinciden, 3 `[SIN VERIFICAR]`; código R 2/2, 4/4, 4/4, 2/2 |
| `revisar.py … --capturas diagnostico/cap5/capturas/r5deck` | 84 diapositivas, todas ≥ 88 % |
| `sin_literales_diagnostico.py` | 0 |

Criterio: las preguntas del deck que copiaban el quiz antiguo siguen siendo buenas preguntas sobre la materia de
su módulo (sus cifras siguen en la prosa), así que se quedan como **preguntas propias de la presentación**, con el
módulo como fuente; las notas remiten a la pregunta nueva de la autoevaluación que trata lo mismo, sin copiar sus
cifras.

| diapositiva | antes → después | respaldo en el capítulo |
|---|---|---|
| «Cuatro series conducen el capítulo…» | co2, «Qué ilustra»: «Los ejercicios» → «Una tendencia que aplasta todo» (ya no sale en los ejercicios) | tabla del M1; ejercicios nuevos del M11 |
| Pregunta «¿Es estacional una serie con ρ̂₁₂ = 0.636…?» | «C autoevaluación, pregunta 1» → «C Módulo 1»; notas: pregunta propia (la P1 nueva usa las llegadas desde la India) | prosa del M1 («la TRM tiene ρ̂₁₂ = 0.636…»); P1 |
| Pregunta «En un SARIMA(1,0,0)(1,0,0)₁₂…» | fuente → «C Módulo 2»; notas: pregunta propia (la P2 nueva es un (1,0,0)(0,0,1)₁₂); fuera la referencia a «ρ₂ = ρ₁² ≈ 0.36» de la explicación antigua | M2; P2 |
| Pregunta «`ndiffs()` da 0… ¿qué significa?» | opción 3 y respuesta: «la varianza estacional impide ver la raíz unitaria regular» (frase del E2 antiguo, que ya no existe) → lo que dice la prosa del M8: la estacionalidad concentra la mayor parte de la varianza y la prueba no ve la tendencia por debajo; fuente → «C Módulos 3 y 8»; notas: el quiz ya no trae USAccDeaths | prosa del M8 (c5-m8-02) |
| Idea «Primero D, después d», notas | «el ejercicio 2 la pone a prueba resolviendo la serie por los dos caminos» → «con un *airline* simulado, decidiendo d y D en los dos órdenes» | E2 nuevo |
| Pregunta «Picos de 0.80, 0.64 y 0.51…» | fuente «C autoevaluación, pregunta 5 (Φ = 0.8 en lugar de 0.7)» → «C Módulo 4 (tabla de identificación)»; notas: la P4 nueva hace la lectura con un gráfico y Φ negativo | M4; P4 |
| Pregunta «Un *airline* sobre 96 meses…» | fuente «C autoevaluación, pregunta 3 (respuesta numérica: 83)» → «C Módulos 2 y 3»; notas: la P3 nueva hace la cuenta con una serie trimestral | M3; P3 |
| «Para la próxima clase» | + «Los “Para practicar” de los Módulos 1 a 5»; «ejercicio 2: USAccDeaths por los dos caminos» → «un *airline* simulado, decidiendo d y D en los dos órdenes»; fuente al día | «Para practicar» c5m1–c5m5; E2 nuevo |
| «USAccDeaths vuelve a elegir el *airline*…», notas | «por el camino “d primero” se llega a (0,0,1)(0,1,1)₁₂, que no pasa Ljung–Box (ejercicio 2)» → «`ndiffs()` sobre la serie cruda habría dado d = 0 (tabla del Módulo 3)» | el E2 antiguo, que lo resolvía, ya no existe |
| Pregunta «¿Cuánto vale el t de H₀: β = 1?» | fuente «C autoevaluación, pregunta 7» → «C Módulo 9»; notas: pregunta propia (la P9 nueva hace los dos contrastes con los cafés de Victoria), 0.1883 y 0.1882 como cuenta de la diapositiva | M9; P9 |
| Pregunta «Regresión armónica con AICc −521.2…» | fuente «C autoevaluación, pregunta 6» → «C Módulo 10, “La trampa de esta tabla”»; notas: la P6 nueva plantea la misma trampa con otra serie | M10; P6 |
| Pregunta «Con los últimos 24 meses como prueba…», notas | «así lo plantea también la pregunta 8» → la pregunta 11 parte de este cuarto puesto (43.18) frente al primero desde 61 orígenes (16.81) | P11 |
| «Con 61 orígenes…», notas | «como en el capítulo y en su autoevaluación» → «como en el capítulo» | prosa del M11 |
| «Para seguir: tres ejercicios y las lecturas» | E1 «co2…» → «PBS, grupo A10 (antidiabéticos): el ciclo completo, hasta el pronóstico en dólares»; E2 «USAccDeaths por los dos caminos» → «Un *airline* simulado: d y D en los dos órdenes; ¿cuál es el bueno, sin el AICc?»; E3 «TRM… y la armónica de co2» → «Cafés y restaurantes de Australia Meridional: D = 0 frente a D = 1, y un compañero que elige por AICc»; notas: series nuevas y los diez «Para practicar» | ejercicios 1–3 del M11 |

Claims (842 → 849):

- **Sustituidos** (los cinco que fallaban): «0.636» con `CHQ_` del quiz viejo → `CH_` de la prosa del M1;
  «raíz regular» → «concentra la varianza», con la prosa del M8 y la comprobación de que el quiz ya no trae
  USAccDeaths; «0.1883» queda con su `CALC_` (fuera el `CHQ_` del quiz viejo); «pregunta 8» → «pregunta 11», con el
  enunciado de la P11; «22.38» queda con `CH_("$22.38$")` (fuera el `CHQ_` del quiz viejo).
- **Retirados por vacíos:** `CHQ_("0.36")` y `CH_("83")`, que casaban con cualquier aparición de esas cifras en el
  HTML; el 0.36 ya no se muestra y el 83 queda con su `CALC_` (96 − 1 − 12).
- **Añadidos:** el enunciado de las preguntas nuevas a las que remiten las notas (P1, P3, P9, P11), 61 y 16.81 en
  la diapositiva de la partición, co2 con la tabla del M1, los diez «Para practicar» (ids `c5m1-sol` … `c5m10-sol`)
  y el E2 en «Para la próxima clase», y los tres ejercicios y las «Once preguntas» en «Para seguir».
- Ninguna clave cambió: no se tocó ningún título. `OBSERVACIONES`: una entrada nueva de la R5, y las de las
  antiguas preguntas 2 y 6 pasan a «Resuelta en la R5».
