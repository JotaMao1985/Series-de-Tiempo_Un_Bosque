---
tipo: plan
curso: "[[20948 Series de Tiempo]]"
capitulo: "[[20948-05 Modelos SARIMA]]"
fecha: 2026-11-23
estado: CERRADO (2026-12-01) — R1–R5 publicadas · main 60159db · gh-pages 0c1428f
---

# Plan — Mejora del capítulo 5 · Modelos SARIMA (Fase 5)

**Objetivo:** dejar el capítulo 5 correcto y coherente con el 2, el 3 y el 4 recién revisados, con lo que
usa presentado antes de usarlo, con un M11 que no cargue con todo, con simuladores que digan lo que dice
la prosa, con sus fuentes contrastadas y con práctica en cada módulo. Es la quinta aplicación del molde de
[[PLAN_Mejora_Cap1]] a [[PLAN_Mejora_Cap4]]: cinco rondas, un redactor por ronda, verificadores
independientes sobre el diff y la sesión maestra volviendo a medir en R.

**Estado: CERRADO por Javier el 2026-12-01.** Aprobado el 2026-11-23 (D1–D11 y las recomendaciones de las
preguntas 1, 2, 3, 4 y 6 de §7); R1, R2 y R3 publicadas el 24 de noviembre, R4 y R5 el 30. Lo que sigue es el
diagnóstico y el plan; las rondas se registran en §4, y lo que la Fase 5 deja fuera está en §9.

## 1. El hueco — diagnóstico del 2026-11-23

Cinco lecturas independientes sobre `f807b40`, cada una con su lente y sin conocer las conclusiones de
las otras. El detalle, con línea y evidencia, está en `diagnostico/cap5/`; mis comprobaciones, en
`diagnostico/cap5/comprobaciones/maestra_diagnostico.R` (`.out`).

| # | Lente | Qué se encontró | Detalle |
|---|---|---|---|
| C1 | Corrección | **1 error, 1 cifra incorrecta, 7 imprecisiones, 9 menores y 2 dudosos.** Los 27 bloques corren; las 13 cifras que el verificador no halla (1199/1212) son 4 de un ajuste de statsmodels que **no converge** (el bloque silencia el aviso), 3 de una salida de R escrita a mano, 2 de formato, 1 de redondeo y 3 falsos positivos. El M11 se reproduce exacto (61 y 49 orígenes); las 8 claves del quiz y las 12 del simulacro, recalculadas, están bien. Error: el *airline* «acumula incertidumbre más despacio que una caminata» (M5). Imprecisiones de peso: la regla de la varianza atribuida al cap. 4, la ACF de un MA×SMA factorizada con $q < m$ (hace falta $2q < m$), el Ljung–Box de R presentado como «limpio» frente al de Python cuando R también cuenta 13 residuales de arranque, los errores estándar de Python atribuidos a la diferenciación de los regresores (es OPG frente a la hessiana) y el ARIMA$(0,0,0)(0,1,0)_{365}$ atribuido a $m$ y no a $n < 3m$ | `par_academico.md` |
| C2 | Fuentes | **281 afirmaciones exigen fuente**: 119 de prioridad alta, 121 media, 41 baja; 26 atribuciones. **Ninguna cita marcada** (la sección 0 lo impide). En la búsqueda, 85 respaldadas en lo leído, 37 parciales, 53 con matiz o tensión, 2 discrepan, 35 no halladas, 26 no comprobables (obra sin texto), 5 cifras sin generador y 38 propias; **70 repiten una afirmación ya registrada** en los caps. 1–4 (39 del 4). Lo que más pesa: la regla de la varianza (ninguna fuente la propone); la sobrediferenciación estacional, que las fuentes solo dan para la diferencia regular; «primero $D$, después $d$» está respaldado, pero su porqué y la historia de `nsdiffs` («antes OCSB»; el artículo de Hyndman y Khandakar usa Canova–Hansen) no; el *airline* («Box y Jenkins lo llamaron así», «el más usado del mundo», un año que Cryer y FPP3 dan distinto); la tabla «dónde brilla / dónde falla» del M11, atribuida a las competencias M4 y M5, que ninguna obra de la biblioteca nombra; la regla de 2 puntos de AICc sin declararla convención (el 4 sí lo hizo); Ljung–Box «al menos $2m$» (FPP3 pone tope en $T/5$). Las lecturas atribuyen TBATS a FPP3 §12.1, que no lo menciona ✔ | `fuentes.md`, `bibliografia/contraste/cap5_inventario.tsv` |
| C3 | Hilo | **El M11 hace cuatro cosas** (1 899 palabras, 2 469 con los plegados): usa ETS, «naïve estacional» y RMSE sin presentarlos, muestra tres veces la misma comparación de ocho métodos con un pie que ya revela «el SARIMA pasa a primero», y su clímax (unas 25 cifras) no tiene código aunque una nota dice que se reproduce con el del capítulo. **Minutos sin calibrar**: M1–M10 declaran 155 y miden 109.3 (M2 1.68 veces lo declarado; M5 0.37); el cap. 4 sale en 1.0. Solo el M1 y el M11 cierran apuntando al siguiente. **Cuatro remisiones rotas** (M1 → «Módulo 5» por el 6; M6 → manchas solares del cap. 3; M11 → «el código del capítulo»; cap. 6 → un `biasadj` que el 5 no nombra). El criterio «raíz MA sobre el círculo» del M3 lo desmiente el M7. 32 de 64 grupos de cifras de la prosa no salen de ningún bloque. El M2 explica cuatro veces el satélite; el M5, que define el *airline*, no tiene código | `lector_estudiante.md` |
| C4 | Gráficas | **42 problemas: 4 Altas**, 13 Medias, 25 Bajas. Ninguna excepción, NaN ni dato recortado; ningún dibujo depende de la red (la TRM va incrustada). Altas: M1 «dos barras» (son seis); M5 la intro del `airline-pesos` dice lo contrario de lo que dibuja; M9 con solo Semana Santa muestra las cifras de otro modelo; M11 con los 8 métodos la leyenda se corta a 800 y 375 px. Lo que el cap. 4 arregló en el armazón (muestra de línea, rótulos 12/24/36, signo menos) **llega bien**; `descripcionCorrelograma()` **no** llega, porque cada capítulo la llama desde su JS: los 15 `aria-label` son fijos. El componente `.mapa-estacional` (compartido con el cap. 1 y la plantilla) tiene cuatro defectos: contraste 2.24:1, solo enero–junio visibles a 800/375 px, guion por signo menos y una tabla sin filas para el lector de pantalla | `graficas.md`, `capturas/` (fuera de git) |
| C5 | Práctica | **Ninguna clave mal.** Pero **0 «Para practicar»** (el cap. 4 tiene 9): la primera tarea es el quiz, tras 9 912 palabras. E1 (`co2`, serie del cap. 2) se puede mejorar; **E2 hay que rehacerlo** (está resuelto en el M8 y las retros del quiz lo responden); **E3 hay que rehacerlo** (la parte (a) es la tabla del M8 y la solución de la (b) describe mal el error). Quiz: la más larga acierta 5 de 5, las 8 pistas dan el criterio, las 8 respuestas están en pantalla, 4 retros resuelven ejercicios, y no hay ítems del M5, M7, M8 ni M10. Las tres series de los ejercicios repiten capítulos anteriores. El Excel (77 fórmulas, 116 comprobaciones) se puede mejorar: no pide decisiones y se anuncia solo al final del M11 | `ejercicios.md` |

### Lo que una lente vio y otra no

| Línea | Módulo | Qué dice | Qué es | Lo vio |
|---|---|---|---|---|
| 4590–4593 [`templates_4_6.html` 263–266] y diapositiva l. 678 | M5 | El *airline* «acumula incertidumbre más despacio que una sola caminata», por «el mismo mecanismo que el $\psi_\infty = 0.169$ del Nilo» | Solo hasta $h = 41$. La raíz unitaria en $B = 1$ es **doble**: los $\psi_j$ crecen sin límite ($\psi_{240} = 6.08$) y desde $h = 42$ el *airline* acumula **más** incertidumbre que una caminata con la misma $\sigma$ (en $h = 240$, 53.98 frente a 15.49) ✔ | par |
| Intro del `airline-pesos` y diapositiva l. 682 | M5 | Con $\Theta \to 0$ «el escalón del rezago 12 desaparece» | Al revés: con $\Theta = 0$ el salto $\psi_{12} - \psi_{11}$ es 1.000, el mayor; con $\Theta = -0.99$ es 0.010 ✔ | gráficas |
| 4067, 4404, 4408, 4829, 5926; diapositivas l. 435 y 508 | M3, M4, M7, E1 | «La regla de la varianza mínima —del Capítulo 4— señala $d=1, D=1$»; «Si la varianza sube al diferenciar, también [sobra la diferencia]» | El cap. 4 revisado dice que la varianza **no decide** $d$ (repite $r_1$), como el cap. 2 (`c2-m7-08`). Atribuirle la regla al 4 es falso ✔ | maestra, par |
| 6084 y siguientes [`templates_10_11.html`] | E3(b) | El error es responder «el armónico, por dos puntos» | El armónico $K = 4$ tiene el AICc **mayor** (180.200 frente a 178.209) y no pasa Ljung–Box(24) ($p = 0.0439$): la lectura ingenua elige el *airline*, que es lo correcto. La trampa del $n$ efectivo no muerde aquí ✔ | ejercicios (el par dio las soluciones por buenas) |
| 4693 y diapositiva l. 790 | M6 | «en el Capítulo 3 los dos criterios discrepaban sobre las manchas solares» | En el cap. 3 coinciden: el ARMA(2,1) gana por los dos (l. 5731) y, sobre la raíz cuadrada, el AR(2) también (l. 6011) ✔ | lector (el par no lo localizó) |
| 4085–4107, 4394, 5885 frente a 4900–4904 | M3, M4, M7 | El M3 enseña $\lvert\text{raíz MA}\rvert^{-1}$ cerca de 1 como firma de sobrediferenciar; el M7 lo matiza | Con un SMA(1), $\lvert\text{raíz}\rvert^{-1} = \lvert\Theta\rvert^{1/12}$: ya con $\Theta = -0.5569$ vale 0.9524 y con $\Theta = -0.9$, 0.9913, por encima del umbral de 0.99 que usa el simulador y que la prosa no da ✔ | lector |

✔ = comprobado por mí (`maestra_diagnostico.out`, o por lectura de la caché y del HTML).

Además, comprobado por mí:
- **Acentos rotos en los datos incrustados:** `SERIES_CAP5` (l. 6302) trae 4 secuencias literales `<c3><ad>` y
  `<c3><b3>` («aerol…neas», «Concentraci…n», «v…a datos.gov.co» dos veces); vienen de
  `precalculo/salidas/cap5_sarima.json`, así que el arreglo va al generador.
- **TBATS:** la tabla de lecturas lo atribuye a FPP3 §12.1; en las diez secciones de la caché no aparece y
  §12.1 trata la estacionalidad compleja con términos de Fourier.
- **El M12 habla en presente** del quiz del 11 de noviembre, ya aplicado.

## 2. Restricciones verificadas antes de planear

- **El capítulo 5 se ensambla** desde `ensamblado/cap5/` (`templates_1_3.html`, `templates_4_6.html`,
  `templates_7_9.html`, `templates_10_11.html`, `templates_12.html`, `chapter.js`, `simulacro.js`) con
  `ensambla_cap5.py`, **a partir del HTML del 4**; el 6 se ensambla a partir del 5. **Se edita la fuente,
  nunca el HTML final.** Cada ronda comprueba que el 6 sigue idéntico o cambia solo donde se quería.
- **La sección 0 de `ensambla_cap5.py`** retira el CSS de las citas y el pie generado que hereda del 4; se
  borra cuando este capítulo haga su R4, y la protección baja a `ensambla_cap6.py`.
- **El componente `.mapa-estacional`** vive en `ensamblado/componentes/mapa_estacional.{js,css}` y lo
  comparten el cap. 1 (editado a mano, publicado), la plantilla y el 5 (`retropropaga_mapa.py`). Arreglarlo
  toca el cap. 1 y la plantilla, y la plantilla obliga a `ensambla_proyecto.py`.
- **`descripcionCorrelograma()` está en el armazón**, pero cada capítulo la llama desde su `chapter.js`:
  el 5 tiene que adoptarla como hizo el 4.
- **Los bloques de la TRM descargan en vivo** de datos.gov.co (l. 3180, 5202, 5258, 6088); la copia
  congelada `Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv` es la que usan los caps. 2 a 4. Los
  simuladores ya llevan la TRM incrustada.
- **El simulacro del M12** lo escribe `exporta_simulacro.py` en `ensamblado/cap5/simulacro.js` desde el
  banco del quiz del capítulo, fuera del repo; es la variante de un quiz de Brightspace ya aplicado (11 nov).
  Lo que se halle en él (N7 acepta olvidar el satélite, N5 acepta dividir entre $n$, S11 con dos
  lecturas, «las noches» en la ruta de N2) se anota para el banco.
- **Las diapositivas del cap. 5** (84, publicadas) repiten cuatro de los hallazgos: la regla de la varianza
  (`fuentes/capitulo_5.md` l. 435 y 508), el *airline* frente a la caminata (título de la l. 678), $\Theta
  \to 0$ (l. 682) y las manchas solares (l. 790). Su verificador es `verificacion/verifica_directo_cap5.R`
  y el guion ancla por el título de la diapositiva.
- **Los libros de Excel** (`ejercicios/capitulo-5-sarima-{ejercicio,solucion}.xlsx`) los generan
  `genera_excel_cap5.py` y los verifica `verifica_excel_cap5.py` con Excel real: cambiar las series o las
  cifras del M11 obliga a regenerarlos y a recalcularlos en Excel.
- **La subsección de momentos del M2** entró por [[PLAN_Varianza_SARIMA]] (22 sep), con tu autorización;
  el lector dice que nada posterior la usa. No se retira sin preguntarte.
- **No se renumeran módulos ni se cambian sus títulos sin necesidad**: el banco, el simulacro, la portada
  («Clase 1» y «Clase 2») y el guion de las diapositivas los citan.
- **El quiz del capítulo ya se aplicó** (11 nov) y el Corte III se cierra con el proyecto: corregir no cambia
  nada en evaluación. Lo que se arregle llega a 2027-I.
- **Series ya usadas en la práctica** (no repetirlas): `EuStockMarkets`, `discoveries`, `LakeHuron`,
  `nhtemp`, `JohnsonJohnson`, `UKDriverDeaths`, `co2`, `USAccDeaths`, `UKgas` (cap. 2); `sunspot.year`,
  `lh`, la TRM, `WWWusage`, `treering`, `lynx` (cap. 3); `tcm`, las importaciones de Colombia de
  `global_economy`, `airmiles`, `gafa_stock`, `NelPlo`, `austres`, `pelt`, `BJsales` (cap. 4); `nottem`,
  `mdeaths`, `fdeaths` y el gas de `aus_production` (cap. 1). La lectura de práctica midió candidatas
  estacionales para cada módulo (`wineind`, `Seatbelts[, "kms"]` y `[, "PetrolPrice"]`, `souvenirs`,
  `aus_retail`, `us_gasoline`, `canadian_gas`, `aus_births`…); **la trampa del orden de las diferencias no
  aparece en ninguna de 420 series reales**: para ella hace falta una serie simulada.
- Cambiar el número de ejercicios mueve las cifras de la portada y del README (`cuenta_sitio.py`).
- **Fuentes sin texto en disco:** Box y Jenkins (1970, 1976) y la 5.ª ed. (el nombre del *airline* y su
  «Cap. 9»), la 4.ª de Shumway y Stoffer (la que se cita; la caché es la 3.ª), Brockwell y Davis (2016),
  Kwiatkowski et al. (1992), Ljung y Box (1978), Guerrero (1993), Wang et al. (2006) (la «fuerza estacional»
  de `nsdiffs`) y FPP2. **Sin alta en la biblioteca**, aunque las fuentes leídas las citan: Osborn, Chui,
  Smith y Birchenhall (OCSB), Canova y Hansen, Hylleberg et al. (HEGY), Taylor y Letham (Prophet), Holt y
  Winters, Brockwell y Davis (1991) (fuente de `?USAccDeaths`), la TRM de datos.gov.co y el software
  (`forecast`, `statsmodels`). **Sin obra identificable:** las competencias M4 y M5, el algoritmo de la
  fecha de Pascua y Box–Muller.

## 3. Decisiones propuestas

Cada una lleva mi recomendación; las decide Javier.

- **D1 · Las mismas cinco rondas, en el mismo orden:** R1 errores → R2 gráficas → R3 estructura →
  R4 fuentes → R5 práctica, cada una con `verifica_todo.py`, el verificador de bloques, revisión visual
  por HTTP, verificadores independientes sobre el diff, commit y tu visto bueno. *Recomendado: aquí, como
  en el 4, dos errores los vio una lente que no era la del par.*
- **D2 · La TRM, congelada como en los caps. 2 a 4:** los bloques leen la copia publicada. *Recomendado.*
- **D3 · La varianza deja de ser una regla para elegir $d$ y $D$**, alineada con los caps. 2 y 4: el M3
  muestra la tabla de las cuatro combinaciones por lo que hace cada operador (que es lo que ya explica bien)
  y no la atribuye al 4; el ciclo del M4 deja como herramientas `nsdiffs`, `ndiffs` sobre la serie ya
  diferenciada estacionalmente y la ACF, y como señal de vuelta $\hat\theta$ o $\hat\Theta$ pegados a $-1$;
  el M7 y la pista del E1, igual. *Recomendado. Ver §7, pregunta 1.*
- **D4 · El criterio de la raíz MA, con la escala correcta:** la firma de sobrediferenciar es $\hat\Theta$
  pegado a $-1$ (con su error estándar), no $\lvert\text{raíz}\rvert^{-1}$ cerca de 1, que en un SMA es
  $\lvert\Theta\rvert^{1/12}$; el umbral del simulador se dice o se cambia. *Recomendado.*
- **D5 · Lo que tiene arreglo en un componente, en el componente:** `.mapa-estacional` (contraste, señal de
  que hay más meses a la derecha, signo menos, filas para el lector de pantalla) se arregla en
  `ensamblado/componentes/` y se propaga al cap. 1 y a la plantilla en la misma ronda;
  `descripcionCorrelograma()`, el icono `fa-ranking-star`, los ejes del M9, `fmt()` sin signo menos y los
  marcos de alto fijo, en `cap5/chapter.js`. *Recomendado. Ver §7, pregunta 3.*
- **D6 · Orden sin renumerar:** ETS, el «naïve estacional» y el RMSE se presentan en una frase donde
  aparecen por primera vez; el *airline* ajustado se muestra antes de usarse en el M2; las cuatro remisiones
  rotas se arreglan (la del `biasadj`, nombrándolo en el 5 junto a la media lognormal del M7, que es donde
  el 6 lo busca); cada módulo cierra apuntando al siguiente; las intros de simulador dejan de describir un
  estado que no es el inicial.
- **D7 · El M11, ordenado:** la comparación de ocho métodos se muestra una vez, con un pie que no adelanta
  el resultado; su clímax (la partición frente a los 61 orígenes) gana un bloque de R y Python que lo
  reproduce, o la nota que lo promete se retira; el resumen es lo último antes de la evaluación. *Sin
  partir el módulo: partirlo renumera.*
- **D8 · Minutos medidos**, con los paneles abiertos, como en los caps. 2 a 4: el capítulo declara lo que
  mide.
- **D9 · Fuentes:** contrastar las 119 afirmaciones de prioridad alta y las de media con texto en caché,
  reutilizando las 70 ya registradas en los caps. 1 a 4; marcar, citar y registrar; pie generado y la
  sección 0 bajada a `ensambla_cap6.py`. La regla de 2 puntos, declarada convención como en el 4; el nombre
  y el año del *airline*, reescritos para decir solo lo que Cryer y FPP3 sostienen o `pendiente`; la tabla
  del M11 se reduce a lo que FPP3 respalda o se declara opinión del curso, sin atribuirla a M4 y M5; la
  historia de `nsdiffs`, comprobada en el NEWS de `forecast` o retirada; las lecturas, con localizadores
  leídos (TBATS fuera de §12.1). *Recomiendo, como en el 4, no cerrar la R4 con toda la media.*
- **D10 · Práctica:** un «Para practicar» corto en cada módulo del M1 al M10, sobre series nuevas (§2) y
  una simulada para la trampa del orden; el E2 y el E3 rehechos con otras series, y la solución del E3(b)
  con una serie en que la trampa del AICc entre distintos $D$ sí muerda (la lectura de práctica dio cuatro
  de `aus_retail`); el E1 con otra serie que no sea `co2`. Quiz: ítems del M5, M7, M8 y M10, longitudes
  igualadas, pistas que digan por dónde entrar, retros que no resuelvan ejercicios y otras series que
  AirPassengers. El Excel se anuncia donde se usa (M3 y M7), no solo al final del M11.
- **D11 · Python que se pueda reproducir:** los bloques de statsmodels comprueban la convergencia en vez de
  silenciar el aviso, y las explicaciones de las diferencias con R se corrigen (residuales de arranque en
  los dos; OPG frente a la hessiana en el M9).

## 4. Tareas

| # | Ronda | Tarea | Tam. | Depende |
|---|---|---|---|---|
| T1.1 | R1 | Los errores de §1 (M5 *airline* frente a la caminata, intro de $\Theta$, regla de la varianza D3, criterio de la raíz D4, E3(b), remisión de las manchas solares, «dos barras» del M1, salida de R escrita a mano del M7, lectura del M9 con Semana Santa sola), cada uno con su comprobación en R en `diagnostico/cap5/comprobaciones/`, editando `ensamblado/cap5/` | M | D3, D4 |
| T1.2 | R1 | Las imprecisiones y los menores del par; Python reproducible (D11); las cifras de la prosa sin generador, a `genera_cap5.R` o a un bloque | M | T1.1 |
| T1.3 | R1 | TRM congelada (D2); acentos de `cap5_sarima.json` desde el generador; el M12 en pasado; las diapositivas afectadas, si entran (§7, pregunta 2) | S | — |
| T2.1 | R2 | `.mapa-estacional` en el componente, propagado al cap. 1 y a la plantilla (D5) | M | R1 |
| T2.2 | R2 | `cap5/chapter.js`: `aria-label` con `descripcionCorrelograma()`, leyenda del M11, ejes del M9, icono, `fmt()`, marcos; capturas a 1200, 800 y 375 px | M | R1 |
| T3.1 | R3 | Orden (D6) sin renumerar y el M11 ordenado (D7) | M | R1 |
| T3.2 | R3 | El M2 sin repetir el satélite; notación (`n_t`/`n`, $\hat\rho_k$/$r_k$, bandas, «tres»/«cuatro» evidencias); minutos medidos (D8) | M | T3.1 |
| T4.1 | R4 | Biblioteca: altas de OCSB, Canova–Hansen, HEGY, Holt, Winters, Taylor–Letham, Brockwell–Davis (1991) y del software y los datos; texto de lo que consigas por acceso institucional (§7) | M | Javier |
| T4.2 | R4 | Contrastar, marcar, citar y registrar (D9); pie generado; sección 0 a `ensambla_cap6.py` | L | R3, T4.1 |
| T5.1 | R5 | Los «Para practicar» de M1–M10 (D10), con solución calculada en R bajo `#>` | L | R3 |
| T5.2 | R5 | Ejercicios 1, 2 y 3; quiz; aviso del Excel | M | R3 |

### Registro de rondas

- **R1 (errores) — hecha y PUBLICADA el 2026-11-24 (`main` `0fa12b9` · gh-pages `47b2072`).** La portada,
  los seis capítulos y el deck del cap. 5 en vivo, idénticos al commit. Redactor: `diagnostico/cap5/R1_cambios.md`. Dos
  verificadores independientes: `R1_verificacion_A.md` (el capítulo) y `R1_verificacion_B.md` (el deck, el
  generador, la reproducibilidad y el aspecto). Cada uno lleva lo que hizo la sesión maestra al final.
  - **Los errores de §1:**
    - M5, *airline* frente a la caminata: menos incertidumbre el primer año y más desde $h = 42$, por la raíz
      unitaria doble, con un bloque que lo imprime y la remisión a los momentos del M2 (§7.6).
    - Intro del simulador de pesos ψ: el salto vale $1+\Theta$.
    - Regla de la varianza retirada en el M3, el ciclo, el M7, el resumen y el E1.
    - Sobrediferenciar se lee en $\hat\Theta$ frente a $-1$, en errores estándar, como señal y no como
      veredicto.
    - E3(b), con lo que dan los números.
    - Remisión a las manchas solares, retirada.
  - **Lo demás del par:** las 7 imprecisiones, los 9 menores y los 2 dudosos.
    - Python sin silenciar la no convergencia (D11), y OPG frente a la hessiana.
    - La TRM leída de la copia congelada (D2).
    - Tildes de `SERIES_CAP5` arregladas en el generador, con una guarda.
    - El M12 en pasado.
    - 13 diapositivas del deck: 774 claims, 0 que no coinciden; 84 a escala ≥ 88 %.
  - **Los verificadores hallaron 3 imprecisiones y 18 menores**, ningún error. Las de más peso:
    - el criterio de $\pm 1.96$ e.e. avisaba como veredicto (con $\Theta = -0.85$ y nada de más, alarma en 137
      de 200);
    - la solución del E3(b) ordenaba modelos por el p-valor;
    - el M9 decía que statsmodels diferencia los datos, contra el M6.
    
    Todas corregidas, salvo dos que esperan: una retro del simulacro que usa la varianza (para el banco) y la
    TRM como fuente de datos sin alta (para la R4).
  - **`verifica_bloques_cap6.py`** usa ahora un dispositivo gráfico nulo y falla si una sesión de R o Python
    termina con error. El cap. 6 da 415/434, igual que antes del cambio: le toca a su R1.
  - **Verificaciones:**
    - Bloques: 1335/1335 (antes 1199/1212).
    - `verifica_todo.py`: 11 en verde.
    - Por HTTP, a 1200 y 375 px: sin errores.
    - Cap. 6: idéntico.
  - **Decisiones para Javier al publicar:** el deck se reconstruyó con la skill del 14 nov (la fuente en el pie,
    a 12.5 px), como el del cap. 4 ya publicado.

- **R2 (gráficas) — hecha y PUBLICADA el 2026-11-24 (`main` `caff7ea` · gh-pages `eb85cf5`).** La portada,
  los seis capítulos, la guía del proyecto y el deck en vivo, idénticos al commit. Redactor: `diagnostico/cap5/R2_cambios.md`; verificador
  independiente: `R2_verificacion.md`, con lo que se hizo con cada hallazgo.
  - **Componente `.mapa-estacional`**, arreglado en `ensamblado/componentes/` y llevado a los caps. 1, 5 y 6, a la
    plantilla y a la guía con `retropropaga_mapa.py --actualiza`; esos archivos cambian solo en el componente.
    - Contraste mínimo de 2.24 a 4.5:1.
    - Los doce meses a la vista. A 800 y 375 px, los mapas con decimales abren en color, con la rejilla navegable por
      teclado y un botón «Ver las cifras».
    - Signo menos y filas ARIA, con un `aria-label` que dice serie y transformación.
  - **De los 42 problemas:** 35 arreglados, 1 en parte (la escala del eje de ψ), 3 ya resueltos en la R1 y 3 no
    tocados (las figuras del simulacro, para el banco).
    - `aria-label` que cambian con el estado en los 15 lienzos.
    - Áreas de dibujo de al menos 144 px.
    - La leyenda del M11 entera.
    - `fa-trophy`.
    - `fmt()` con signo menos.
    - Ejes del M9.
    - Intros del M2, M4, M7 y M11 escritas para su estado inicial.
  - **El verificador halló 1 Alta, 2 Medias y 7 Bajas;** el redactor las corrigió a petición de la maestra. La Alta era
    una glosa nueva del M1 («negativo tras ∇₁₂: huella de la propia diferencia») falsa en las series estacionales:
    retirada.
  - **Verificaciones:** bloques 1335/1335, `verifica_todo` 11 en verde, Tailwind sin cambios, deck 774/774;
    reensamblado reproducible.

- **R3 (estructura) — hecha y PUBLICADA el 2026-11-24 (`main` `40be846` · gh-pages `326f161`).** La portada,
  los seis capítulos, la guía y el deck en vivo, idénticos al commit. Redactor: `diagnostico/cap5/R3_cambios.md`; verificador
  independiente: `R3_verificacion.md`, con lo que se hizo con cada hallazgo.
  - **Orden (D6), sin renumerar ni cambiar títulos:**
    - el *airline* ajustado, al principio del M2;
    - RMSE y «fuera de muestra», presentados en el M9;
    - ETS, naïve estacional, MAE y MAPE, en la entrada del M11;
    - `biasadj` en el M7, junto a la media lognormal;
    - cada módulo, del M2 al M10, cierra apuntando al siguiente;
    - las intros de simulador describen su estado inicial.
  - **M11 (D7):**
    - la comparación de ocho métodos se muestra una sola vez (la tabla ordenable; el simulador da el sesgo medio);
    - un apartado con un bloque de R y otro de Python reproduce los 61 orígenes;
    - se arregla un doble redondeo (16.12 y 76.99).
  - **Notación (T3.2):** $\eta_t$, $\hat\rho_k$/$r_k$ y la banda, fijados una vez. «Cuatro comprobaciones de tres
    tipos», que no son independientes.
  - **Minutos (D8):** los declarados son los medidos (M1–M11, de 175 a 149 min, sumados de `courseData` antes y después), con una distancia máxima de 0.5 min.
  - **El verificador halló 2 Altos, 3 Medios y 10 Bajos;** los corrigió el redactor a petición de la maestra.
    - Un `\text` convertido en tabulador.
    - El +1 de la cuenta de parámetros, que es la deriva y no σ².
    - En los orígenes, la armónica se busca por pasos; con la búsqueda exhaustiva queda por delante del ETS-log
      (21.06 frente a 21.42). Se declara y se reescribe la conclusión.
  - **Queda en parte:** el satélite del M2 se sigue contando dos veces.
  - **Verificaciones:** bloques 1536/1536, `verifica_todo` 11 en verde, Tailwind sin cambios, deck 775/775, cap. 6
    idéntico.

- **R4 (fuentes) — hecha el 2026-11-26 y PUBLICADA el 2026-11-30 (`main` `1195a2e` · gh-pages `0b347e6`), con
  los textos en disco** (Javier: «Sí, con lo que hay»). Portada, caps. 1–6, guía y deck
  en vivo, idénticos al commit; `_local/` del cap. 5 copiado a la copia principal. Redactor: `diagnostico/cap5/R4_cambios.md`. Dos verificadores independientes: `R4_verificacion_A.md` (M1–M7) y
  `R4_verificacion_B.md` (M8–M11 y armazón). Deck alineado: `R4_deck.md`.
  - **Registro:** 240 afirmaciones en `bibliografia/contraste/cap5.yml`, **240 firmadas**: 91 respaldadas, 68 con
    matiz, 79 propias y 2 pendientes (la procedencia de la TRM y Shumway 4.ª). 185 citas visibles; 327 literales,
    todos fuera de git. De las 119 de prioridad alta: 90 registradas, 7 fuera y 22 sin marcar con motivo (ciclo,
    quiz, simulacro, comentarios de código). La media no queda cerrada: 46 filas sin marcar.
  - **Armazón:** la sección 0 pasa de `ensambla_cap5.py` a `ensambla_cap6.py` (el cap. 6, idéntico); hay pie
    generado y listas de fuentes por módulo y del capítulo.
  - **Lo que D9 pedía:**
    - el *airline* dice solo lo que Cryer y Chan (pp. 240–241) sostienen;
    - la tabla del M11 cita FPP3 o Hyndman y Khandakar celda a celda, sin las competencias M4/M5 ni la fila de los
      *transformers*;
    - la regla de 2 puntos de AICc queda declarada convención;
    - Ljung–Box «2m con tope T/5», como en FPP3 §5.4;
    - la historia de `nsdiffs()` se retira (el NEWS no la sostiene);
    - TBATS sale de §12.1.
  - **Errores hallados al ejecutar y corregidos:**
    - la factorización falla solo con AR *regular*;
    - en el primer año solo amortigua θ;
    - el satélite del modelo aditivo;
    - el «131» del M9 (entrena con 120).
  - **Lo que hallaron los verificadores, todo corregido:**
    - A: el ARIMA(0,1,5) es el mejor solo dentro del tope de `auto.arima`; en la rejilla hay seis modelos a menos de
      2 puntos;
    - B: Ljung–Box(14) con n = 72 en el M8; la razón de FPP3 §9.6 en el M10.
    - Además, unos veinte bajos.
  - **Minutos:** el M11 sube a 31 (las citas alargan la lectura).
  - **Verificaciones:** bloques 1615/1615, `verifica_todo` 11 en verde, `audita_citas` OK, deck 842/842, HTTP sin
    errores.
  - **Para la R5:** el 0.1883 del quiz frente al 0.1882 del bloque, el Ljung–Box(24) del E2, «tapa la tendencia»
    en la pregunta 4 y 26 notas en `para_r5`.

- **R5 (práctica) — hecha y PUBLICADA el 2026-11-30 (`main` `60159db` · gh-pages `0c1428f`).** La portada,
  los seis capítulos, la guía, el deck, los dos libros de Excel y el README en vivo, idénticos al commit. Redactor: `diagnostico/cap5/R5_cambios.md`.
  Verificadores independientes: `R5_verificacion_A.md` (los diez «Para practicar») y `R5_verificacion_B.md`
  (ejercicios, quiz, portada y registro). Deck: sección «R5» de `R4_deck.md`.
  - **Diez «Para practicar», uno por módulo del M1 al M10**, sobre series que no salen en ningún otro sitio
    (`Seatbelts`, `ny_childcare`, una simulada, `woolyrnq`, `souvenirs`, `wineind`, el carbón de `us_employment`,
    `canadian_gas`, `us_gasoline`), cada uno con su solución en R bajo `#>`.
  - **Ejercicios:**
    - E1, el ciclo completo con A10 de `PBS`;
    - E2, la trampa del orden con un *airline* simulado;
    - E3, los cafés de Australia Meridional, donde la trampa del AICc entre distintos $D$ muerde; fuera de muestra,
      los dos modelos pronostican igual y se elige por el diagnóstico.
  - **Quiz:** de 8 a 11 preguntas, una por módulo; la más larga acierta 1 de 8.
  - **Excel:** se anuncia en M3 y M7. Su generador se corrige donde decidía con la varianza.
  - **Minutos y portada:** minutos medidos; portada y README con 64 preguntas y 59 ejercicios.
  - **Registro:** se retiran 8 entradas (las frases desaparecieron con los ejercicios viejos) y se vuelven a firmar 3;
    232/232 firmadas.
  - **Lo que hallaron los verificadores:**
    - A: 3 medios y 10 bajos;
    - B: un error (el anuncio del Excel enlazaba una hoja que decidía con la varianza), una clave del quiz (la P9
      nombraba otra industria), 4 de peso medio y 5 menores.

    Se corrigió todo salvo un menor: la P10 repite el ejemplo del M10.
  - **Verificaciones:** bloques 2073/2073, `verifica_todo` 11 en verde, deck 849/849, HTTP sin errores.
  - **Pendiente:** el Excel con Excel real (no se pudo).

## 5. Criterios de aceptación

*Medidos al cerrar, el 2026-12-01, sobre `b52de26`.*

- [x] Los errores de §1 tienen su comprobación en R y dejan de reproducirse; el cap. 5 no contradice al 2 ni
      al 4 (R1: la varianza ya no decide $d$ ni $D$, y sobrediferenciar se lee en $\hat\Theta$ frente a $-1$, como
      señal; la R5 lo llevó también al libro de Excel).
- [x] `verifica_bloques_cap6.py --html` sobre el capítulo 5 da 0 discrepancias: de 1199/1212 en el diagnóstico a
      2073/2073 al cerrar la R5. Los bloques de statsmodels ya no silencian la no convergencia (D11), y
      `verifica_cap5_python.py` pasa todas sus comprobaciones.
- [x] ETS, el «naïve estacional», el RMSE y el *airline* ajustado se presentan donde se usan por primera vez; las
      cuatro remisiones rotas, arregladas (R3, revisado por su verificador); ninguna cifra de la prosa sin un bloque
      o un generador (R1). Nadie ha releído el capítulo entero después de la R4 y la R5.
- [x] Los lienzos y el mapa estacional se leen a 1200, 800 y 375 px; las intros y lecturas que el dibujo
      contradecía, corregidas; los 15 `aria-label` cambian con el estado (R2). De los 42 problemas, 35 arreglados,
      3 que cerró la R1, 1 en parte (la escala del eje de ψ) y 3 sin tocar (las figuras del simulacro).
- [ ] `audita_citas.py --cierre` en verde para lo registrado, con las afirmaciones de prioridad alta registradas.
      **Falla** por las 2 `pendiente` del capítulo: la procedencia de la TRM (`c5-m8-55`, sin alta en «4 Datos y
      software») y la 4.ª de Shumway y Stoffer (`c5-m11-56`); en el sitio quedan 18, las otras 16 de los caps. 1–4.
      De las 119 filas de alta del inventario, 90 se registraron, 7 ya no existían y 22 quedan sin marcar con un
      motivo de sitio (ciclo, quiz, simulacro, comentarios de código); de la media, 46 siguen sin marcar. Al cerrar:
      232 afirmaciones (la R5 retiró 8), las 232 firmadas, con 180 citas visibles.
- [x] Cada módulo del M1 al M10 tiene al menos una práctica (diez «Para practicar»); la opción más larga acierta
      1 de 8 preguntas (antes, 5 de 5); ninguna retro adelanta un ejercicio ni ningún ejercicio se responde leyendo
      un módulo, tras las correcciones de los dos verificadores de la R5. Queda un menor: la P10 repite el ejemplo
      del M10 y su pista apunta a la correcta.
- [x] La duración declarada de cada módulo dista menos de 3 min de la medida: como mucho 0.5 min, con los paneles
      abiertos (`r3_minutos.py`).
- [x] `verifica_todo.py` en verde (11 verificadores), el capítulo 5 reproducible byte a byte y el 6 idéntico en
      todas las rondas salvo el componente del mapa (R2); el cap. 1 y la plantilla, solo con ese componente.

## 6. Riesgos

- **Editar el HTML final en vez de la fuente**: el siguiente reensamblado lo borra. Cada encargo lo dice
  y la comprobación de reproducibilidad lo atrapa.
- **El componente compartido**: un arreglo del mapa estacional que no se propague deja el cap. 1 y la
  plantilla con otro aspecto; `audita_proyecto.py` falla si la plantilla cambia sin reensamblar la guía.
- **Las diapositivas y el Excel**: si el capítulo se corrige y ellos no, el curso enseña dos cosas
  distintas. El Excel solo se verifica con Excel real.
- **Los instrumentos del banco** comparten página con lo que se corrige; una ronda que tocara
  `simulacro.js` cambiaría algo ya aplicado.
- **Sesiones concurrentes**: commits por archivo y fusión probada antes de cada publicación.

## 7. Preguntas abiertas

Resueltas el 2026-11-23: Javier aprobó D1–D11 y las recomendaciones de las preguntas 1, 2, 3, 4 y 6 (la
regla de la varianza se retira; las cuatro correcciones del deck entran en la R1; el mapa estacional se
arregla en el componente y llega al cap. 1 y a la plantilla; el Excel se anuncia donde se usa y su
rediseño queda para después; la subsección de momentos del M2 se conecta con el M5). La 5 sigue abierta:
mientras no estén esos textos, lo que dependa de ellos queda `pendiente` o se reescribe.

1. **La regla de la varianza (D3).** Los caps. 2 y 4 dicen que la varianza no decide $d$; el 5 la usa
   como regla «del Capítulo 4» en el M3, en el ciclo, en el M7, en el E1 y en dos diapositivas. ¿La retiro?
   *Recomiendo que sí, igual que en el 4.*
2. **Las diapositivas del cap. 5.** Repiten cuatro hallazgos (varianza, *airline* frente a la caminata,
   $\Theta \to 0$, manchas solares). ¿Entran en la R1 con su verificador o se anotan para después?
   *Recomiendo que entren: son cuatro cambios puntuales en un deck publicado, como hicimos con el del 4.*
3. **El mapa estacional (D5).** Arreglarlo en el componente cambia también el cap. 1 y la plantilla, ya
   cerrados. ¿Lo hago así, o lo arreglo solo en el 5? *Recomiendo el componente: un arreglo en una copia
   no llega a las otras.*
4. **El Excel.** ¿Lo dejo como está y lo anuncio donde se usa, o lo rehago para que pida decisiones (lo que
   obliga a regenerarlo y recalcularlo en Excel)? *Recomiendo anunciarlo y dejar el rediseño para después.*
5. **Los textos que solo consigues tú**, con el acceso institucional: Box y Jenkins (1970 o la 5.ª ed.),
   la 4.ª de Shumway y Stoffer, Wang et al. (2006) y Ljung y Box (1978). Sin ellos, el nombre del *airline*,
   el «caso birth» y la fuerza estacional de `nsdiffs` quedan `pendiente` o se reescriben. *Sigue abierta al
   cerrar la fase (§9).*
6. **La subsección de momentos del M2**, que entró por [[PLAN_Varianza_SARIMA]] con tu visto bueno. ¿La
   conecto con el M5 (los $\sigma_h$ del *airline* la usan de hecho) o la pliego? *Recomiendo conectarla.*

## 8. Enlaces

- Plan del curso: [[PLAN_Material_Series_de_Tiempo]]
- Fase 0: [[PLAN_Gestion_Documental]] · Fases 1–4: [[PLAN_Mejora_Cap1]] · [[PLAN_Mejora_Cap2]] · [[PLAN_Mejora_Cap3]] · [[PLAN_Mejora_Cap4]]
- Antes, sobre este capítulo: [[PLAN_Varianza_SARIMA]]
- Capítulo: [[20948-05 Modelos SARIMA]]
- Criterio: [[Criterio de contenido]] · [[Capa de fuentes]]
- Bitácora: [[2026-11-23]] · [[2026-11-24]] · [[2026-11-26]] · [[2026-11-30]] · [[2026-12-01]]

## 9. Cierre (2026-12-01)

Javier cerró la Fase 5 con las cinco rondas publicadas. De los ocho criterios de §5 se cumplen siete; el de las
fuentes no, y queda con lo demás **fuera de esta fase**, sin plan:

- **Las 2 afirmaciones `pendiente`** y la pregunta 5 de §7: dar de alta la serie de datos.gov.co en «4 Datos y
  software» con su URL y la fecha de la copia (cierra también `c4-m10-09` y `c2-m4-14`), y el texto de la 4.ª de
  Shumway y Stoffer (que cierra pendientes de los caps. 2 a 4). Box y Jenkins, Wang et al. (2006) y Ljung y Box
  (1978) siguen sin texto; las frases que dependían de ellos se reescribieron para no necesitarlos.
- **La biblioteca no creció en esta fase** (30 obras antes y después): las altas de T4.1 (OCSB, Canova–Hansen,
  HEGY, Taylor y Letham, Holt, Winters, Brockwell y Davis, `statsmodels`) no se hicieron, porque la R4 retiró o
  reescribió lo que las necesitaba.
- **El inventario sin cerrar:** 22 filas de alta y 46 de media sin marcar, cada una con su motivo en
  `bibliografia/contraste/cap5_inventario.tsv`.
- **Una relectura completa del capítulo ya corregido** por un par que no haya visto ninguna ronda.
- **Lo que anotaron las rondas sin resolver:**
  - la P10 del quiz repite el ejemplo del M10, y su pista apunta a la correcta;
  - el satélite del M2 se sigue contando dos veces (R3);
  - la escala del eje del simulador de pesos ψ, arreglada en parte (R2);
  - las lecturas de los simuladores `sobrediferenciacion-estacional` y `cuatro-combinaciones` (nota 7 de la R4);
  - las dudas que el redactor de la R5 dejó a los verificadores (§9 de `R5_cambios.md`) y que no se tocaron;
    entre ellas, el E3(c), donde fuera de muestra gana por poco el modelo que se descarta;
  - la nota de `c5-m11-93` menciona una autoevaluación que ya no existe (no se cambió para no retirar su firma);
  - las soluciones de los ejercicios y de los «Para practicar», solo en R.
- **El Excel:** la verificación con Excel real (`verifica_excel_cap5.py`) no se pudo hacer; la que no abre Excel
  pasa, y las dos celdas que cambió la R5 son texto. El rediseño para que pida decisiones (§7.4) sigue para después.
- **Lo que no es del capítulo, sino del sistema o de otra página:**
  - El cap. 6: su verificador de bloques da 415/434 y dice que `biasadj` «suma σ²/2»; los dos, para su R1.
  - El motor del quiz llama «impecable» a un 11 de 11 logrado al segundo intento (igual que en los caps. 3 y 4).
  - [fuera del repo] El simulacro del M12: la retro de la pregunta 1 con la varianza, «2m» sin el tope $T/5$ en la
    5, N5 y N7 con tolerancias que aceptan los errores que quieren detectar, la ambigüedad de S11, «las noches» en
    N2 y sus figuras (R2).
  - El aviso A02 de `audita_citas.py` (10 notas que repiten un literal) viene de entradas del cap. 1.
  - El deck se reconstruyó con la skill del 14 de noviembre (la fuente en el pie, a 12.5 px), como el del cap. 4.
  - Una copia de `bibliografia/_local/` fuera de este equipo.

En la fase, el capítulo pasó de 175 a 201 minutos declarados en M1–M11, ahora medidos con todo abierto; de 3
ejercicios y ninguna práctica a 3 ejercicios rehechos y 10 «Para practicar»; el quiz, de 8 a 11 preguntas, una por
módulo; de 0 a 232 afirmaciones registradas, todas firmadas, con 180 citas visibles; y el verificador de bloques,
de 1199/1212 a 2073/2073. El molde se mantuvo: un solo redactor por ronda, verificadores independientes de contexto
limpio sobre el diff (dos en paralelo en la R1, la R4 y la R5) y la sesión maestra volviendo a medir en R.
