# Capítulo 6 · ronda R4 «fuentes» · verificación independiente, lote B (M7–M12 y armazón)

Fecha: 2026-12-03. Verificador independiente B (subagente, contexto limpio): no redactó nada de esta ronda.
Leyó `CLAUDE.md`, `bibliografia/README.md` y, como modelo, `diagnostico/cap5/R4_verificacion_B.md` y sus guiones
`v4B_*`. No leyó `diagnostico/cap6/R4_cambios.md` ni nada de `bibliografia/_local/herramientas/cap6/` hasta terminar
las secciones 1 a 8; la 9 es la comparación. Tampoco usó los guiones ni las salidas de los lectores (`r4_software/`):
todas las cifras de la §4 salen de código escrito aquí.

No toqué nada fuera de mis archivos: ni la prosa, ni `cap6.yml` (sin `verificado_por`: la firma está en
`comprobaciones/v4_firmas_B.txt`), ni `_local/citas/cap6.yml`. Sin commits. Reensamblé una vez para comprobar el
armazón (§6): el HTML del cap. 6 quedó con la misma huella md5 antes y después (`db0706bf…`) y los de los caps. 1–5
no se movieron. Ningún literal de fuente en este archivo: los pasajes se citan por su localizador.

Guiones y salidas (todos en `comprobaciones/`): `vR4B_vuelca.py` (vuelca cada entrada con su texto de hoy, su huella,
su párrafo, sus citas visibles, el literal y ±500 caracteres de la fuente en su sitio; la salida lleva texto de los
libros y quedó fuera del repo, en el scratchpad de la sesión), `vR4B_software.R` → `.out` (R 4.6.0, forecast 9.0.2),
`vR4B_trm_colas.R` → `.out`, `vR4B_ventana.R` → `.out`, `vR4B_listas.py` → `.out`, `vR4B_http.js` → `.out`,
`vR4B_audita.out`, `vR4B_genera_referencias.out`, `vR4B_prueba_audita.out`, `vR4B_ensambla.out`, `vR4B_bloques.out`.

## 1. Resultado

| | entradas |
|---|---|
| Lote B (`c6-m7-*` a `c6-m12-*`) | 114 (M7 18, M8 22, M9 22, M10 37, M11 3, M12 12) |
| Veredictos del registro | 15 `respaldada`, 30 `con-matiz`, 68 `propia`, 1 `pendiente` |
| **Firmadas** | **111** |
| **Sin firmar** | **3**: c6-m8-67 y c6-m8-69 (`propia`), c6-m9-08 (`con-matiz`) |

Las 114 huellas de prosa coinciden con `hash_texto`. Los 101 literales de mis entradas tienen la huella del registro
(`cita_sha256`) y están en la página (PDF) o en la sección que dice el localizador (FPP3 y ayudas de R, incluidas las
nuevas instantáneas de `dm.test`, `tsCV` y `accuracy.forecast`); ninguno cae fuera de su sitio ni sale de una
instantánea con otra huella. Qué significa la firma: leí el pasaje en su contexto; el veredicto, el localizador y la
nota son correctos; la cita visible no cubre nada que la fuente no diga; en las `propia` repetí la cuenta, la
simulación o la derivación con código propio (§4). En la `pendiente` (c6-m12-74) el motivo es cierto: de Shumway y
Stoffer solo hay en caché la 3.ª edición, parcial; comprobé que la p. 108 impresa (PDF 121) abre la sección 3.5
«Forecasting» y que la p. 141 (PDF 154) abre la 3.7 sobre modelos integrados, y la prosa ya dice que la numeración de
la 4.ª puede ser otra.

Diebold y Mariano (1995), Harvey, Leybourne y Newbold (1997) y Hyndman y Koehler (2006), sin texto en disco, quedan
bien tratados en la prosa: no se citan a la vista; lo que el capítulo dice de ellos (autores, año, título, revista,
volumen; que `dm.test` implementa la prueba modificada de HLN; que H&K introducen el MASE y recomiendan no usar el
sMAPE) lo dicen la ayuda de `dm.test` (§Details, §References), la de `accuracy` (§References) y FPP3 (§5.8, §5.12),
que es lo que se cita. Dos notas del registro sí les atribuyen algo no leído (§3, J8). Las Lecturas del M12 tienen
localizadores leídos: los títulos de §5.2, §5.8, §5.9 y §5.10 están en `toolbox.txt`, y la frase del MASE en §5.12.

## 2. Errores (algo que el estudiante lee mal o una cita pegada a lo que la fuente no dice)

| id o lugar | qué dice | qué dicen los datos o la fuente | qué falla | propuesta de texto | Lo que hizo la sesión maestra |
|---|---|---|---|---|---|
| **c6-m8-69** y **c6-m8-67** (M8, simulador de Diebold–Mariano y párrafo «Y `auto.arima` no es el mismo modelo…») · Medio | «en el RMSE de los doce horizontes de cada origen *solo* le gana en el $45.9\,\%$ de los orígenes» y «el SARIMA solo le gana en el $45.9\,\%$ de los orígenes —menos de la mitad—» | Recalculado: el SARIMA gana 28 orígenes, **empata 17** (exactamente los 17 en que `auto.arima` elige el *airline*: el pronóstico es el mismo) y pierde 16. Por horizonte, el SARIMA gana entre 17 y 28 de los 44 orígenes no empatados (`vR4B_software.out`). | Cierto al pie de la letra, pero el estudiante lee que `auto.arima` gana la mayoría de las veces, cuando gana 16 de 61. «Menos de la mitad» y «solo» ponen el énfasis en una cifra que mezcla empates con derrotas. La tabla del módulo pone el 45.9 % en negrita sin decir que hay empates. La conclusión (no se distinguen) no cambia. | c6-m8-69: «…pero en el RMSE de los doce horizontes de cada origen le gana en $28$ de los $61$ orígenes ($45.9\,\%$), pierde en $16$ y empata en $17$, y el contraste no rechaza a ningún horizonte (…)». c6-m8-67: «No hay diferencia significativa a ningún horizonte; en los $44$ orígenes en que `auto.arima` no elige el *airline*, el SARIMA gana $28$ y pierde $16$, y tarda…». En la tabla: «$45.9\,\%$ ($17$ empates)». Cifras de R (`vR4B_software.out`, y la cuenta de empates que ya hace el simulador). Cambian dos huellas; las firmaría. | |
| **c6-m9-08** (M9, «Primero: el sesgo…») · Medio | «La banda de $\pm 1.28\sigma$ se queda del lado equivocado y la de $\pm 1.96\sigma$ todavía alcanza» | Con el centro desplazado $1.22\sigma$, el borde de la banda del 80 % está en $1.28\sigma$: el valor típico queda **dentro**, a $0.06\sigma$ del borde, y cerca de la mitad de los valores cae fuera (cobertura medida 46.0 %). FPP3 §5.5 da los multiplicadores; la lectura geométrica es del capítulo. | «Del lado equivocado» describe mal la geometría (el centro de los errores no está al otro lado del borde, está casi encima) y el estudiante que lo dibuje con las cifras de la frase anterior verá que no cuadra. Es la misma imprecisión que la ronda anotó para la R5 en el quiz del M9 («no llega»), pero en la prosa expositiva. | «Con el centro desplazado $1.22\sigma$, el borde de la banda de $\pm 1.28\sigma$ queda casi encima del valor típico, así que cerca de la mitad de los valores cae fuera; la de $\pm 1.96\sigma$ todavía deja $0.74\sigma$ de margen (cita §5.5)». $0.74 = 1.96 - 1.22$, aritmética. Si se adopta J1 (1.2σ), «$0.76\sigma$». La firmaría con ese texto. | |

## 3. Juicios (firmadas; el veredicto se sostiene, pero algo debería cambiar)

| id o lugar | qué falla | propuesta | Lo que hizo la sesión maestra |
|---|---|---|---|
| **J1 · c6-m9-61** (M9) · Bajo | «desplazado $38.68$ … σ media ($31.84$): $1.22\sigma$». Con las dos cifras a la vista, $38.68/31.84 = 1.2148$, que se lee 1.21; el 1.22 sale de los valores sin redondear ($38.6831/31.8353 = 1.2151$). El estudiante que lo compruebe con la calculadora no lo reproduce. | «…unas $1.2$ veces esa $\sigma$» (y $0.76\sigma$ en el texto de c6-m9-08), o dar las dos cifras con más decimales. | |
| **J2 · c6-m8-12** (M8, aviso técnico) · Bajo | «…y cambia el $p$-valor sin que nadie se entere». `dm.test` emite un aviso («Variance is negative… Proceeding with horizon h=1») y la salida impresa dice «Forecast horizon = 1» (`vR4B_software.out`, sección del aviso). Que nadie se entere solo pasa si se ignoran las dos señales, y la frase siguiente pide precisamente mirarlas. | «…y cambia el $p$-valor: la única señal es el aviso y la línea `Forecast horizon = 1` de la salida». | |
| **J3 · c6-m8-64** (M8) · Bajo | «la varianza se estima con $11$ autocovarianzas»: el estimador por defecto usa las autocovarianzas de los rezagos 0 a 11, doce en total (11 rezagos más la varianza; la nota lo dice así). | «…se estima con las autocovarianzas hasta el rezago $11$». | |
| **J4 · c6-m7-64** (M7) · Bajo | «la diferencia se abre con el horizonte hasta un $10\,\%$ en $h = 12$»: el cociente deslizante/expansiva es 1.114 en $h = 11$ y 1.101 en $h = 12$; «hasta» se lee como máximo. La nota lo reconoce. | «…y la diferencia se abre con el horizonte: en $h = 12$ la deslizante ya es un $10\,\%$ peor». | |
| **J5 · c6-m7-07** (M7) · Bajo | «Tiene sentido: para acertar el mes que viene basta con el pasado reciente…» presenta como explicación lo que la tabla solo muestra como patrón (la propia nota lo dice y propone el cambio). | «Una explicación plausible: …», como sugiere la nota. | |
| **J6 · c6-m10-60** (M10) · Bajo | La cita visible a `?Nile` (§Description) va justo detrás de «con el escalón de 1899 que estudió el Capítulo 4»; la ayuda dice «cerca de 1898». El 1899 es la observación 29 que eligió el cap. 4 («una media hasta 1898 y otra desde 1899»): no es un error, pero quien siga el enlace leerá otro año pegado a la cita. | Llevar la cita tras «el caudal anual del Nilo» o escribir «con el cambio de nivel que la ayuda de R sitúa cerca de 1898 y que el Capítulo 4 modeló como un escalón desde 1899». | |
| **J7 · c6-m9-16 y c6-m9-14** (M9, normalidad de la TRM) · Bajo | El 3.62 % (5 de 138) sale de residuales **centrados** ($(r - \bar r)/s$); la banda del intervalo no se centra en la media de los residuales: con $r/s$ quedan fuera 6 de 138, el 4.35 % (`vR4B_trm_colas.out`). La conclusión no cambia (sigue por debajo del 5 %). La curtosis 5.05 y la asimetría 0.756 son las del estimador con $s$ de denominador $n-1$; con momentos poblacionales, 5.13 y 0.764. | Ninguna obligatoria. Si se quiere exactitud: «fuera de $\pm 1.96$ queda menos del $5\,\%$ nominal (entre el $3.6$ y el $4.3\,\%$, según se centren o no)». | |
| **J8 · notas del registro** de c6-m8-07 y c6-m10-09 · Bajo | Dos notas atribuyen a obras sin texto lo que nadie leyó: c6-m8-07 dice que la autocorrelación de los $d_i$ hasta $h-1$ «es el fundamento de Diebold y Mariano (1995)»; c6-m10-09, que la modificación de HLN es «de muestra pequeña». La prosa no lo dice, pero el registro es público y la norma 2 vale también para él. Lo segundo se puede sostener ejecutando: el cuerpo de `dm.test` multiplica el estadístico por un factor que depende de $n$ y $h$ (comprobado en `vR4B_software.out`). | Quitar «es el fundamento de Diebold y Mariano (1995)» de la nota de c6-m8-07, y en la de c6-m10-09 cambiar «de muestra pequeña» por «el factor de corrección que se ve en el código de `dm.test`, función de $n$ y $h$». | |

### Observaciones sobre entradas firmadas (no impiden la firma)

- **c6-m7-01 y c6-m10-22** (H&K 2008, p. 8): el pasaje habla de seleccionar modelos con una muestra reservada (por eso
  prefieren el AIC); el capítulo lo aplica a la varianza de la partición única y a las 20 observaciones del Nilo. Bien
  marcadas `con-matiz`.
- **c6-m7-05**: el primer origen es 1954-12 y la serie acaba en 1960-12; el «modelo de 1954 usando 1960» es exacto. FPP3
  §5.3 y §5.10 sostienen el argumento; «fuga de información» es el término del capítulo.
- **c6-m7-08**: la tabla 5.2 de FPP3 da $\hat\sigma_h = \hat\sigma\sqrt{k+1}$ con $k = \lfloor (h-1)/m \rfloor$; «dentro
  del primer año» es exactamente la condición $k = 0$.
- **c6-m7-23**: la ayuda de `tsCV` define `initial` como el periodo sin validación y `window` como la longitud de la
  ventana; el desfase de uno sale de ejecutarlo (73 frente a 72, comprobado).
- **c6-m8-04 a c6-m8-08, c6-m8-13**: cada cita a la ayuda de `dm.test` sostiene lo que tiene pegado; el signo (DM
  negativo favorece al primero) lo comprobé con errores simulados (DM = −6.40 con el primer método más exacto).
  «Garantizado no negativo» es más exacto que la ayuda («positive»): con $d_i \equiv 0$ la varianza de Bartlett es 0 y
  `dm.test` se detiene con error, que es lo que pasa en el hueco de la TRM (c6-m10-10, comprobado).
- **c6-m8-62**: los «cuatro primeros rivales de la tabla» son, en el orden de la tabla del módulo, el naïve estacional,
  la deriva, el ETS y el STL; a $h = 1$ y $h = 6$ todos con $p \le 0.0038$.
- **c6-m9-63** (FPP3 §9.8, intervalos demasiado estrechos) y **c6-m9-66**: la prosa ya dice que esta serie no lo
  confirma sin más (al 80 % los cuatro modelos cubren de más). Bien resuelta la tensión con c4-m9-27.
- **c6-m10-05**: FPP3 §5.2 dice que el naïve es óptimo con una caminata aleatoria; «ningún método debería mejorarlo»
  vale con el proceso conocido, como dice la nota.
- **c6-m10-07**: la búsqueda escalonada prueba 11–17 modelos por origen en la TRM (mediana 11): «un espacio de muchos
  modelos» es correcto y ya no dice «decenas».
- **c6-m10-63**: la ayuda de `accuracy` dice «series estacionales»; ejecutándola, decide por la frecuencia: con la
  TRM mensual, MASE 2.6018 por defecto y 8.1050 con `d = 1, D = 0` (cociente 3.115, el «unas tres veces» de c6-m10-64).
- **c6-m10-16**: el cap. 4 (M8, «Y ahora la parte incómoda») da la tabla citada y deja expresamente al cap. 6 «la
  duda final, diferenciar o modelar el escalón»; la remisión es fiel.
- **c6-m10-18**: en la partición, `auto.arima` elige el ARIMA(1,1,1) y empata con él (125.05), así que los dos del
  escalón son 5.º y 6.º, como dice la prosa.
- **c6-m10-80 a c6-m10-92** (las 13 viñetas del resumen): cada una repite lo que su módulo dice y registra; las cifras
  y el sentido coinciden (M3 media/mediana; M4 MAPE; M5 escala del primer entrenamiento y las dos condiciones; M6 la
  validación que no se aleja tanto como el pronóstico, con la misma frase que el cuerpo del M6; M7 a M9).
- **c6-m12-71**: «22(4)» y el título están en §5.12 de FPP3 y en §References de `accuracy`; el MASE «introducido» por
  H&K es la frase de §5.12. **c6-m12-72**: la ayuda de `dm.test` da el volumen 13 sin número de ejemplar; la prosa ya
  no escribe «13(3)».
- **c6-m11-60 a -62, c6-m12-65 y -66**: normas del curso, declaradas como tales. c6-m11-62 depende de la nota «Por qué
  estos seis errores» del M11, que hoy dice exactamente eso (corre sin errores, ningún aviso, número razonable).

## 4. Propias repetidas (`vR4B_software.R` → `.out`, código propio)

Todas las cifras de las 68 `propia` del lote, y las de las citables que llevan cifras, se reproducen con un bucle de
origen móvil escrito aquí (mismos métodos que declaran los bloques del capítulo):

| entradas | resultado |
|---|---|
| c6-m7-65 | RMSE fuera de muestra del airline desde los cortes 72, 78, …, 132: de 6.8409 a 31.9634 |
| c6-m8-68, -02, -65, -03, c6-m10-01 | AirPassengers, 61 orígenes desde 1954-12: RMSE SARIMA 18.9154, auto 20.6335, ETS 23.1706, STL 23.6322, snaive 42.5500; las cinco métricas dan el mismo orden (sarima, auto, ets, stl, snaive, deriva, naive, media); por $|$cob95 − 95$|$: ets, stl, snaive, auto, **sarima** (5.º); cob95 SARIMA 98.36, ETS 94.26; segundos: auto.arima el último (122 s en esta máquina frente a 0.47); MASE 0.6210 (1 − MASE = 0.379); gana al naïve estacional en 54 de 61 (88.52 %) |
| c6-m7-63, -64, -67, -07 | ventana de 72: RMSE 20.0956 frente a 18.9154; $h = 1$: 10.3105 frente a 10.3506 (0.0401); $h = 12$: 24.8919 frente a 22.6138 (1.1007; máximo 1.1136 en $h = 11$); naïve estacional 41.7408 → 42.6543; 72/12 = 6 |
| c6-m7-22, -66, -62, -23, -24 | `tsCV`: matriz 144 × 12, errores por columna 72, 71, …, 61; primer origen 72 (`initial = 71`), 73 (`initial = 72`), 72 (`window = 72`, con 72 observaciones en cada origen); filas completas 61 → 18.9154; con `initial = 72`, 60 → 18.9422 y 18.7674 sin filtrar; con `na.rm`, $h = 1$ 12.2589 sobre 72 errores; mis errores son idénticos a los de `tsCV`; media de los 61 RMSE por origen 16.8123 ≤ 18.9154 |
| c6-m7-06 | simulación propia (AR(1), salto de 4.6 desviaciones a mitad, 40 series, `w = 40`): con salto gana la deslizante en 40 de 40; sin salto la expansiva en 34 de 40 (`vR4B_ventana.out`) |
| c6-m8-61, -60, -69, -67 | órdenes de `auto.arima`: (0,1,1)(0,1,1) 17 veces, (2,0,0)(0,1,1) 44; SARIMA gana 28, empata 17, pierde 16 (empates = orígenes con el *airline*); DM contra auto.arima: $p$ 0.9662, 0.4245, 0.2744; mínimo de los 24 contrastes 0.2090 (Bartlett, $h = 12$) |
| c6-m8-62, -10, -63, -64 | DM del SARIMA: contra snaive 0.0000 / 0.0038 / 0.0600 (Bartlett 0.0380), deriva 0.0000 / 0.0000 / 0.7241, ETS 0.0012 / 0.0000 / 0.0007 (DM 3.5558; Bartlett 1.1576, $p$ 0.2516), STL 0.0013 / 0.0000 / 0.1039; RMSE a $h = 12$: deriva 20.34, SARIMA 22.61; 12 autocovarianzas (rezagos 0 a 11) |
| c6-m8-12, -66, -05, -08 | aviso: con una muestra simulada cuya varianza «acf» es negativa, `dm.test(h = 12)` avisa, devuelve lo mismo que con `h = 1` y su salida dice «Forecast horizon = 1»; con Bartlett, otro resultado; el cuerpo de `dm.test` lleva el factor de HLN |
| c6-m9-03, -04, -60, -05 | Winkler: 2/0.05 = 40; intervalo (95, 105) con $y = 106$ → 50; con $y = 100$ y centro 96, mínimo en ancho 8; +19 al estrechar una unidad, +1 al ensanchar |
| c6-m9-06, -07, -61, -62, -65, -09, -66, -64, -12 | cob80 / cob95: ETS 82.51 / 94.26, STL 81.15 / 93.58, SARIMA 91.67 / 98.36, auto 82.65 / 92.08, snaive 46.04 / 93.44, media 16.12, deriva 63.39; sesgo relativo ETS −0.11, STL −0.105, SARIMA −0.088, auto −0.235, media 0.923, snaive 0.909, deriva 0.070; snaive: sesgo 38.6831, σ media 31.8353 (1.2151), cob80 por horizonte 44.26–47.54, cob95 96.72, 96.72, 95.08, 95.08, … ; SARIMA por encima del nivel en los 12 horizontes (mín. 86.9 y 96.7); deriva RMSE 80.79, σ 61.99; Winkler95 SARIMA 104.14, auto 110.93, STL 117.45, ETS 119.98; ancho95 más pequeño auto.arima, 84.44 |
| c6-m9-14, -16 | Shapiro $p$: airline 0.1674, Nilo ARIMA(1,1,1) 0.7312, TRM ARIMA(0,1,0) 0.0006; colas de la TRM: ver J7 (`vR4B_trm_colas.out`) |
| c6-m10-04, -06, -65, -08, -13, -14, -62, -15, -63, -64 | TRM: 138 meses, primer origen 2022-06 ($T_0 = 90$), 37 orígenes; RMSE naïve 379.296, ETS 382.863 (1.0094), auto 444.528 (1.172); MASE 3.654, 3.702, 4.101, 4.270, 5.417, 8.663; $Q$ = 82.9657 (2015-01 a 2022-06) y 258.4537 estacional (3.115); MASE del naïve 1.3313 → 4.9963; en Winkler gana el ETS (1693 frente a 1709) |
| c6-m10-61, -10 | naïve estacional = naïve a $h = 12$ (diferencia 0) y no a $h = 1$; `dm.test` con «acf» y con «bartlett»: aviso y error «Variance of DM statistic is zero» |
| c6-m10-09 (tabla) | DM del naïve en la TRM: media 0.0000 / 0.0500 / 0.2112, snaive 0.0000 / 0.0899 / —, deriva 0.7210 / 0.3158 / 0.1083, ETS 0.3243 / 0.3091 / 0.2026, auto 0.2223 / 0.3468 / 0.2381 |
| c6-m10-60, -16, -18, -19, -20, -21 | Nilo 1871–1970, n = 100, 1899 = observación 29; partición 80 + 20: deriva 122.2814, naïve 123.0624, ARIMA(1,1,1) y auto 125.0452, escalones 127.9934 y 128.3144, media 133.3132; (123.0624 − 122.2814)/123.0624 = 0.6346 %; 36 orígenes desde 1930, $h = 5$: escalón+AR(1) 116.65, escalón 117.14, ARIMA 121.37, auto 123.91, media, naïve, deriva 161.27; Winkler 591.89 … 1171.24, mismo orden salvo ARIMA (631.16) y auto (629.64); cob95 100 en cinco y 97.22 en los escalones; auto.arima (1,1,1) en 33 de 36; DM del ARIMA(1,1,1): los 18 $p$ de la tabla, idénticos |

## 5. Cambios de prosa revisados (M7–M12, `git diff HEAD -- ensamblado/`)

Revisé con `--word-diff` los de `templates_7_9.html` (desde el M7) y `templates_10_12.html`, y los de
`ensambla_cap6.py`. Fuera de las marcas y las citas, los cambios son pocos y todos correctos; ninguna cifra nueva
tecleada:

- M7: «porque, dentro del primer año, su error…» (exacto, §5.2/§5.5); el comentario de Python «statsmodels no trae un
  equivalente de tsCV» (no lo comprobé, §8).
- M8: «En este capítulo, a eso se le llama *backtesting*» (ninguna fuente de la caché usa la palabra: lo comprobé);
  «Con estos 61 orígenes, su distancia en la tabla agregada no se distingue del ruido» en lugar de «cabe dentro del
  ruido». Los segundos siguen saliendo de los marcadores DATO.
- M9: «Ninguno comprobó, con pronósticos fuera de muestra, si…»; «el peor calibrado de los cuatro modelos»; «los
  intervalos de un ARIMA»; «sale más caro que el SARIMA»; la retirada de «FPP3, el primer texto de las Lecturas…»
  del paréntesis del Winkler (ahora va la cita).
- M10: «es compatible con una caminata aleatoria» en lugar de «se comporta como»; «recorre por pasos un espacio de
  muchos modelos» en lugar de «busca entre decenas»; «peor calibrados de los cuatro modelos».
- M11: fuera la valoración de los asistentes («rápido y fiable», «un estudiante con prisa»); la regla de delegar el
  andamiaje y verificar ejecutando.
- M12: «MAPE solo si…», la declaración de uso de IA que exige la guía; las Lecturas: «recomienda no usar el sMAPE»
  (antes «argumenta contra el MAPE», que FPP3 no dice), «13» sin «(3)», «cuya prueba modificada es la que aplica
  `dm.test`» (antes «corrección de muestra pequeña», no leída).
- **Ciclo** (`ETAPAS_CICLO`): «para el pronóstico puntual, estiman como mucho un parámetro (la media o la deriva)»
  (cierto: `meanf` y `rwf(drift = TRUE)` estiman uno; `naive` y `snaive`, ninguno); «puede haber sesgo» y «puede
  señalar un sesgo» en lugar de afirmarlo (correcto: la deriva falla al 80 % con sesgo +0.07, c6-m9-65).

Las 13 viñetas del resumen del M10 repiten bien sus módulos (§3, observaciones).

## 6. Armazón

- **Sección 0 de `ensambla_cap6.py`**: ya no retira del cap. 5 ni el CSS de las citas ni el pie generado; solo
  comprueba que los tres marcadores estén una vez. Lo propio del 5 (marcas, citas, listas) vive en sus plantillas de
  módulo y en su ciclo, que se sustituyen enteros. La comprobación final cambió a «ninguna marca de otro capítulo».
- **Sección 7b**: llama a `genera_referencias.genera()` sobre el HTML ensamblado y comprueba marcas, citas, listas,
  pie, el CSS `.cita`, una sola lista del capítulo y ninguna cita vacía. `re` y `sys` están importados.
- **F12 / reensamblar**: `python3 ensamblado/ensambla_cap6.py` termina bien (`vR4B_ensambla.out`: 14 simuladores, 12
  módulos, 2 tablas, 2 quizzes, 3 ejercicios, ciclo de 5 etapas) y deja el HTML idéntico (md5 `db0706bf…` antes y
  después). `git diff HEAD --stat -- Htmls_Series/` solo muestra el cap. 6: los caps. 1–5 no cambian.
- `python3 precalculo/audita_citas.py` (`vR4B_audita.out`): falla **solo con F08 del cap. 6** (116 = todas las
  citables del capítulo, 45 de ellas de mi lote; la `pendiente` no la exige). Ningún A02 del cap. 6.
- `python3 precalculo/genera_referencias.py --comprobar`: los seis capítulos «sin cambios»; el 6 con 129 citas.
- `python3 precalculo/prueba_audita_citas.py`: 29 inyecciones, todas detectadas con su código.
- **Listas** (`vR4B_listas.out`): en los doce módulos la lista tiene exactamente las obras citadas en él; 0 enlaces
  rotos, 0 citas vacías, `title` = ficha. M7: FPP3, forecast, H&K 2008; M8: FPP3, forecast; M9: FPP3; M10: H&K 2008,
  FPP3, forecast, R; M11 no cita y no lleva lista; M12: FPP3, forecast. La lista del capítulo tiene las seis obras
  citadas (Cryer y Chan, Hamilton, FPP3, forecast, H&K 2008, R), ni una más. El pie es idéntico byte a byte al del
  cap. 5 (Box et al. 2015, Brockwell y Davis, FPP3, Shumway y Stoffer). Ninguna marca de otro capítulo; 0
  `katex-error` en el HTML.
- **Por HTTP** (`vR4B_http.js`, servidor propio en 8767 y Chrome sin ventana en 9281, los dos cerrados al terminar):
  M7–M12 a 1200 y 375 px: 50 citas, todas con su `<li>` de destino existente y visible; el clic en la primera cita de
  cada módulo deja la entrada en pantalla; las listas de fuentes se ven (M11 no tiene); la del capítulo con 6 obras;
  0 `katex-error`, 0 «$» sin renderizar, sin desborde horizontal (375 px de ancho de página) y 0 errores o avisos de
  consola.

## 7. Fuera del lote, pero sobre lo mismo

- **Quiz del M8** (`ensamblado/cap6/chapter.js`, l. 1648–1656; sin cambios en la ronda) · **Alto**: la retro de la
  opción correcta dice que `auto.arima` «gana en más orígenes de los que pierde» — **falso**: gana 16 y pierde 28 (17
  empates). Y la pista pide fijarse en que el porcentaje «está por debajo del 50 %» como si contradijera la tabla
  agregada. Es el mismo malentendido del §2, en lo que el estudiante contesta. Propuesta de retro: «…cabe dentro del
  ruido: el SARIMA gana en $28$ orígenes, `auto.arima` en $16$, y en los $17$ restantes eligen el mismo modelo. Cuando
  dos métodos empatan estadísticamente…»; pista: «Fíjate en los tres $p$-valores y en cuántos orígenes los dos hacen el
  mismo pronóstico». Si espera a la R5, que no se publique antes con el texto de hoy sin decidirlo Javier.
- **Párrafo sin marca del M10** («La duda que dejó el Capítulo 4 tiene aquí su respuesta…»): lleva cifras (120.08,
  119.96, 130.43 a $h = 5$; $p$ del escalón frente al naïve y la deriva) que no recalculé (§8).
- La frase sin marca «El ARIMA le gana a la deriva y al naïve de forma significativa a los tres horizontes, y la
  ventaja se agranda al alejarse»: los $p$ no decrecen con el horizonte (0.0176, 0.0278, 0.0013 con la deriva); si
  «ventaja» es la diferencia de RMSE, conviene decirlo.

## 8. Lo que no pude comprobar

- Las cifras del párrafo sin marca del M10 sobre el escalón a $h = 5$ y sus contrastes con el naïve y la deriva.
- Que `statsmodels` no tenga un equivalente de `tsCV` (comentario de Python del M7): es una afirmación negativa
  sobre un paquete; no busqué en su documentación.
- La 4.ª edición de Shumway y Stoffer (no hay texto).
- Los bloques de código no los rehíce a mano: `MPLBACKEND=Agg python3 precalculo/verifica_bloques_cap6.py --html
  Htmls_Series/capitulo-6-pronostico-evaluacion.html` da 14 bloques de R y 11 de Python, 509 de 509 cifras anunciadas
  en la salida real, 0 bloques con discrepancias (`vR4B_bloques.out`).

## 9. Comparación con `R4_cambios.md` (leído al terminar las secciones 1 a 8)

**Coincidimos** en: el armazón (sección 0 reducida, 7b, cap. 6 idéntico al reensamblar, solo F08); todas las cifras
de las `propia` de mi lote; el tratamiento de D&M, HLN y H&K 2006 a través de la ayuda de `dm.test`, la de `accuracy` y
FPP3; Shumway `pendiente` con la numeración de la 3.ª; el 1899 frente al «cerca de 1898» de `?Nile` (c6-m10-60, que
ellos dejan en la nota y yo propongo también mover la cita, J6); los cambios del ciclo; y, en «Lo que no cierra», dos
cosas que yo también encontré: los empates del M8 («menos de la mitad») y el 1.22 frente al 1.21 del M9. También
anotan para la R5 la retro falsa del quiz del M8.

**Difiero o añado:**

1. **M8, empates** (§2): ellos lo dejan como «decisión abierta, ninguna introduce un error» y para la maestra. Para mí
   es un error de lectura (Medio): el estudiante entiende que `auto.arima` gana la mayoría, y el quiz del mismo módulo
   lo afirma con todas las letras («gana en más orígenes de los que pierde», falso). No firmo c6-m8-67 ni c6-m8-69 con
   el texto de hoy, y propongo arreglar la retro del quiz a la vez, no en la R5.
2. **M9, «la banda de ±1.28σ se queda del lado equivocado»** (c6-m9-08, §2): anotan la imprecisión del quiz del M9
   («no llega») para la R5, pero no la misma imprecisión en la prosa expositiva, que esta ronda marcó y citó.
3. **«Sin que nadie se entere»** (J2), **«11 autocovarianzas»** (J3; su propia fila del inventario lo repite), **«hasta
   un 10 %»** (J4) y **«Tiene sentido»** (J5): no los mencionan (las notas de J4 y J5 sí lo saben).
4. **Colas de la TRM** (J7): el 3.62 % es de residuales centrados; con la banda tal como se construye, 4.35 %. No lo
   mencionan; la conclusión no cambia.
5. **Notas del registro con atribuciones no leídas** (J8): «el fundamento de Diebold y Mariano (1995)» (c6-m8-07) y
   «de muestra pequeña» (c6-m10-09). La ronda quitó «corrección de muestra pequeña» de la prosa del M12 por no estar
   leída, pero la dejó en una nota.
6. Su punto 6 dice que no se reejecutaron los guiones de `r4_software/`; los míos son independientes y reproducen todo.

## 10. Guiones

| guion | salida | qué hace |
|---|---|---|
| `vR4B_vuelca.py` | (scratchpad, fuera del repo: lleva literales) | entrada por entrada: texto de hoy y huella, párrafo, citas visibles, literal y su contexto en el localizador |
| `vR4B_software.R` | `vR4B_software.out` | backtest de AirPassengers (8 métodos, 61 orígenes), ventana de 72, `tsCV`, DM, aviso de `dm.test`, normalidad, Winkler, TRM (6 métodos, 37 orígenes), Nilo (partición y 36 orígenes) |
| `vR4B_trm_colas.R` | `vR4B_trm_colas.out` | variantes de la normalidad y las colas de los residuales de la TRM |
| `vR4B_ventana.R` | `vR4B_ventana.out` | ventana deslizante frente a expansiva con y sin cambio de nivel (simulado) |
| `vR4B_listas.py` | `vR4B_listas.out` | listas de fuentes por módulo, lista del capítulo, pie frente al del cap. 5, marcas ajenas |
| `vR4B_http.js` | `vR4B_http.out` | M7–M12 por HTTP a 1200 y 375 px (8767 / 9281) |
| `vR4B_sin_literales.py` | `vR4B_sin_literales.out` | ninguna secuencia de 10 palabras de la caché en mis archivos: 0 coincidencias |
| — | `vR4B_audita.out`, `vR4B_genera_referencias.out`, `vR4B_prueba_audita.out`, `vR4B_ensambla.out`, `vR4B_bloques.out` | salidas de los guiones del repo |

## 11. Segunda lectura (2026-12-03)

Encargo: las 12 entradas de `comprobaciones/r4_por_firmar.txt` del lote B, tras las correcciones de la sesión maestra
(«Correcciones tras los verificadores» de `R4_cambios.md`; cadena `r4_ediciones_maestra.py`), y el quiz del M8.
Las leí de nuevo con `vR4B_vuelca.py` sobre el HTML de hoy y comparé con el primer volcado. Las 114 huellas de mi lote
coinciden con el registro. Ningún literal está fuera de su sitio. Solo cambiaron en su texto, nota o fuentes estas
12. Las demás conservan su texto: lo único distinto es el párrafo vecino, por las ediciones de al lado (c6-m8-61,
-10, -63, -60, -13, c6-m9-07, -62, -13, -14, -17), y siguen como las firmé. **Firmo las 12**, que están añadidas al
final de `v4_firmas_B.txt`. Ahora están firmadas las 114 del lote.

| id | veredicto | lectura |
|---|---|---|
| c6-m7-64 | `propia`, firmo | «hasta un $11.4\,\%$ en $h = 11$ —en $h = 12$, la columna de la tabla, es un $10\,\%$—»: cocientes 1.1136 y 1.1007 (`vR4B_software.out`) |
| c6-m7-07 | `propia`, firmo | «Una explicación plausible:». La nota conserva la sugerencia ya aplicada («si el redactor prefiere…»): sobra, pero no es falsa |
| c6-m8-07 | `con-matiz`, firmo | La nota ya no atribuye nada a Diebold y Mariano (1995). La prosa y las dos citas no cambian |
| c6-m8-69 | `propia`, firmo | Gana en 28 de 61 (45.9 %), pierde en 16 y empata en 17: es mi recuento |
| c6-m8-67 | `propia`, firmo | «en los $44$ orígenes en que `auto.arima` no elige el *airline*, el SARIMA gana $28$ y pierde $16$»: cierto (28 + 16 = 44; los 17 empates son exactamente los orígenes con el *airline*) |
| c6-m8-64 | `propia`, firmo | «con las autocovarianzas hasta el rezago $11$»: exacto |
| c6-m8-12 | `propia`, firmo | «la única señal es el aviso y la línea `Forecast horizon = 1` de la salida»: es lo que imprime `dm.test` (`vR4B_software.out`). Observación: la nota conserva la frase sobre «sin que nadie se entere», que ya no está en la prosa |
| c6-m9-61 | `propia`, firmo | «unas $1.2$ veces esa $\sigma$»: se reproduce con las cifras de la frase (1.2148) y sin redondear (1.2151) |
| c6-m9-08 | `con-matiz`, firmo | «el borde de la banda de $\pm 1.28\sigma$ queda casi encima del valor típico, así que cerca de la mitad de los valores cae fuera, y la de $\pm 1.96\sigma$ todavía deja margen»: describe bien la geometría (1.2σ frente a 1.28σ; cobertura medida del 46.0 % al 80 %). La cita a §5.5 cubre solo los multiplicadores, y el matiz de la nota es el justo |
| c6-m9-16 | `propia`, firmo | «—también sin restarles la media, como se construye la banda—»: queda fuera el 4.35 %, por debajo del 5 % (`vR4B_trm_colas.out`) |
| c6-m10-60 | `respaldada`, firmo | La frase «con el cambio de nivel que la ayuda de R sitúa cerca de 1898» y la cita dicen lo mismo que §Description de `?Nile`. El 1899 del cap. 4 queda fuera de la marca. `respaldada` es justo |
| c6-m10-09 | `respaldada`, firmo | La nota describe la modificación por el factor del código (depende de $n$ y $h$), que yo comprobé. Ya no dice «de muestra pequeña» |

**El M8 por HTTP** (`vR4B_quiz.js` → `.out`; servidor 8767 y Chrome 9281, los dos cerrados):
- La fila de `auto.arima` de la tabla dice «45.9 % (17 empates)».
- Los dos párrafos dan 28, 16 y 17.

**El quiz del M8: cierto ahora, y la opción marcada sigue siendo la correcta.**
- Pulsar la opción a) (marcada correcta) muestra «Correcto.» y la retro calculada de los datos: diferencia de 1.72 (20.6335 − 18.9154), el SARIMA gana en 28 orígenes, `auto.arima` en 16, y en los 17 restantes hacen el mismo pronóstico. Recontado desde `BT.tabla` en la página, coincide con mi R.
- La pista ya no sugiere que el 45.9 % contradiga la tabla.
- Las opciones b–d siguen siendo incorrectas por la razón que dan sus retros.
- Sin `katex-error` y sin errores de consola.

Quedan dos Bajos, ninguno falso:
- El enunciado mantiene «el SARIMA gana **solo** en el $45.9\,\%$ de los orígenes». Es cierto, pero el «solo» repite el énfasis que se quitó de la prosa. Propongo: «gana en $28$ orígenes, pierde en $16$ y empata en $17$».
- La retro de la opción d) atribuye un propósito al artículo de Diebold y Mariano, sin texto. Está anotado para la R5.

**Armazón, de nuevo:**
- `audita_citas.py` (`vR4B_audita_2.out`) falla solo con F08 en las cinco citables aún sin `verificado_por`: c6-m3-09 del lote A y c6-m8-07, c6-m9-08, c6-m10-60 y c6-m10-09 de este, que firmo ahora.
- `genera_referencias.py --comprobar`: cap. 6 con 129 citas, sin cambios.
- Reensamblar deja el HTML idéntico (md5 `5d87c765…` antes y después) y solo cambia el cap. 6 frente a HEAD.
