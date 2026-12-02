# Filas de los módulos 8 a 12 (con las autoevaluaciones y la tabla del JS). (Se ejecuta desde fuentes_construye.py.)
DM = 'ayuda y código de forecast::dm.test ejecutados (forecast 9.0.2; no están en _local/web/)'
# ---------------------------------------------------------------- M8 · Backtesting y Diebold–Mariano
R(8, 4196, 'atribucion', 'media', 'backtesting', 'A eso se le llama backtesting.', 'falta-obra: obra que defina backtesting en pronóstico; syllabus 20948 (institucional)',
  '[NO HALLADO] «Backtest» no aparece en FPP3 ni en Cryer, Shumway, Hamilton ni Hyndman y Khandakar (0 coincidencias en la caché). El término sí está en el ' + SIL + ' (Módulo IV y semana 15: «backtesting y validación de origen móvil»): es vocabulario del sílabo, sin obra.')
R(8, 4209, 'resultado', 'media', None, 'al promediar sobre $61$ orígenes las discrepancias se compensan.', 'falta-obra: ninguna necesaria; declarar propia',
  'Las cinco métricas coinciden en el orden: cifras de R (tabla de backtest). La explicación «las discrepancias se compensan» es del capítulo [NO HALLADO].')
R(8, 4216, 'dato', 'baja', None, '270 veces más lento', 'falta-obra: ninguna necesaria; la cifra sale de R',
  'Cociente de dos tiempos de cómputo de R (118.61/0.44 = 269.6: diag/fuentes_comprobaciones_r.out). Los segundos dependen de la máquina; el JSON los guarda como medidos.')
R(8, 4224, 'atribucion', 'alta', 'dm_atrib', 'Diebold–Mariano responde exactamente a eso.', 'diebold1995comparing; hyndman2026forecast',
  '[NO COMPROBABLE] diebold1995comparing está en la biblioteca (JBES 13(3), 253-263) sin texto en caché. La ayuda de dm.test (' + DM + ') cita a Diebold y Mariano (1995) y a Harvey, Leybourne y Newbold (1997) con esos datos y dice que la prueba compara la exactitud de dos métodos (H0: igual exactitud). FPP3 (caché) no menciona Diebold–Mariano (0 coincidencias).')
R(8, 4228, 'definicion', 'alta', 'dm_def', 'los errores de dos métodos sobre los mismos $n$ orígenes al mismo horizonte', 'diebold1995comparing; hyndman2026forecast',
  'Respaldada por ejecución (' + DM + '): d = |e1|^p − |e2|^p (p = 2 con power = 2), H0 de igual exactitud, H1 bilateral por defecto. [NO COMPROBABLE] el artículo original (sin texto): la formulación de Diebold y Mariano solo se contrasta contra la ayuda y el código.')
R(8, 4230, 'definicion', 'alta', None, 'La hipótesis nula es $H_0: \\mathbb{E}[d_i] = 0$ —los dos métodos', 'diebold1995comparing; hyndman2026forecast',
  'Respaldada por ejecución: ayuda de dm.test («la hipótesis nula es que los dos métodos tienen la misma exactitud»). Ver @@dm_def@@.')
R(8, 4233, 'definicion', 'alta', None, 'donde la varianza se estima teniendo en cuenta que a horizonte $h$ los $d_i$ están', 'diebold1995comparing; harvey1997testing; hyndman2026forecast',
  'Respaldada por ejecución: el código de dm.test calcula la varianza de largo plazo con autocovarianzas de d hasta el rezago h − 1 (acf(lag.max = h − 1); estimador «acf» o «bartlett», ambos de Diebold y Mariano según la ayuda). [NO COMPROBABLE] los dos artículos (sin texto).')
R(8, 4234, 'regla', 'alta', None, 'Un DM negativo favorece al primer método.', 'hyndman2026forecast',
  'Respaldada por el código de dm.test (ejecutado): d = |e1|^p − |e2|^p, así que un estadístico negativo indica menor pérdida del método 1. La ayuda: con alternative = «less» la alternativa es que el método 2 es menos exacto que el 1.')
R(8, 4243, 'dato', 'alta', 'auto_igual', 'Son el mismo modelo con distinto nombre.', 'falta-obra: ninguna necesaria; la cifra sale de R',
  '[SIN GENERADOR] Que auto.arima elija el mismo modelo que el airline en cada origen no consta en ningún generador: genera_cap6.R guarda el pronóstico y los errores de «auto» pero no el orden elegido en cada origen (el JSON no lo registra). Solo está medido que no hay diferencia significativa a h = 1, 6 y 12 (p = 0.9662, 0.4245 y 0.2744) y que el SARIMA gana en el 45.9 % de los orígenes. Se repite en @@auto_igual2@@, en el M10 y en la autoevaluación.')
R(8, 4275, 'regla', 'media', None, 'el signo positivo va en contra del primer método', 'hyndman2026forecast',
  'Respaldada por el código de dm.test (ver el signo de la fila anterior de la definición): DM > 0 significa mayor pérdida del método 1. Cifras de R (DM = 3.5558, p = 0.0007).')
R(8, 4278, 'dato', 'alta', 'auto_igual2', 'Y auto.arima es el mismo modelo con otro nombre.', 'falta-obra: ninguna necesaria; la cifra sale de R',
  '[SIN GENERADOR] [REPITE @@auto_igual@@]. «Tarda 118.61 segundos frente a 0.44» son tiempos medidos por R.')
R(8, 4285, 'resultado', 'alta', 'dm_aviso', 'entonces emite un aviso y continúa con $h = 1$', 'hyndman2026forecast',
  'Respaldada por el código de dm.test (ejecutado): si la varianza de largo plazo no es positiva y h > 1, avisa («Variance is negative…») y repite el cálculo con h = 1 (conservando varestimator), que es lo que el capítulo describe; con h = 1 y varianza nula, para con error. El estimador «acf» puede dar negativo (suma de autocovarianzas con signo).')
R(8, 4287, 'resultado', 'alta', None, 'está garantizado no negativo: conviene comprobar si hubo aviso antes', 'hyndman2026forecast',
  '[CON-MATIZ] La ayuda de dm.test dice que el estimador de Bartlett «asegura una estimación positiva»; en el caso degenerado (d ≡ 0) su varianza es exactamente cero y también avisa y recurre a h = 1 (diag/fuentes_comprobaciones_dm_trm.out). Ver @@hueco_dm@@. El generador (precalculo/genera_cap6.R, dm_de) repite la misma afirmación en un comentario.')
R(8, 4340, 'dato', 'baja', None, '# statsmodels no trae Diebold-Mariano: son ocho lineas, y escribirlas', 'falta-obra: documentación de statsmodels (sin obra en la biblioteca)',
  'Comprobado en el código de statsmodels 0.14.6 (diag/fuentes_comprobaciones_statsmodels.out): 0 coincidencias con «diebold». Propia (comprobada por ejecución). [REPITE @@sm_ref@@]')
R(8, 4350, 'atribucion', 'alta', 'hln', 'correccion de muestra finita de Harvey, Leybourne y Newbold (1997)', 'harvey1997testing; hyndman2026forecast',
  '[NO COMPROBABLE] harvey1997testing está en la biblioteca (IJF 13(2), 281-291) sin texto en caché. Respaldada en segunda mano por la ayuda de dm.test (' + DM + '): «implementa la prueba modificada propuesta por Harvey, Leybourne y Newbold (1997)», y el código usa el factor √((n + 1 − 2h + h(h − 1)/n)/n) con p-valor de t(n − 1), que es el del bloque Python. El capítulo no da la revista (la da en las Lecturas).')
R(8, 4367, 'resultado', 'media', None, 'trabaja con la DIFERENCIA de perdidas y el termino comun se cancela.', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Lección de un montaje simulado (cifras de Python): el emparejamiento de errores como ventaja de DM no está en ninguna fuente leída; es consecuencia de la definición (@@dm_def@@).')

# ---------------------------------------------------------------- M9 · Cobertura y Winkler
R(9, 4402, 'definicion', 'alta', 'cobertura_def', 'La cobertura empírica (empirical coverage) de un intervalo de nivel nominal', 'hyndman2021forecasting; falta-obra: Gneiting y Katzfuss (2014), Probabilistic forecasting (citado en FPP3 §5.12)',
  '[PARCIAL] FPP3 §5.9 (' + F + ':857) solo dice qué proporción cabe esperar del valor observado bajo un cuantil (alrededor del 10 % por debajo del cuantil 0.10); no define «cobertura empírica» de un intervalo. FPP3 §5.12 (:1133-1137) remite a Gneiting y Katzfuss (2014) para la evaluación de pronósticos distribucionales; esa obra no está en la biblioteca.')
R(9, 4405, 'definicion', 'alta', 'winkler_def', 'El puntaje de Winkler (Winkler score, FPP3 secc. 5.9) penaliza a la vez el ancho', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.9 (' + F + ':874-878) define el puntaje de Winkler con la misma fórmula (longitud del intervalo más 2/α veces la distancia a la que queda fuera) y lo atribuye a Winkler (1972); esa obra no está en la biblioteca (falta-obra). La sección 5.9 es la que cita el capítulo. Con α = 0.05, 2/α = 40.')
R(9, 4415, 'resultado', 'media', None, 'La cobertura sola premia el intervalo', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.9 (' + F + ':876): puntaje bajo = intervalos estrechos, con penalización proporcional a la distancia fuera del intervalo. Que la cobertura sola premie (−∞, +∞) y el ancho solo el intervalo vacío es el razonamiento del capítulo.')
R(9, 4417, 'resultado', 'media', None, 'hace que quedarse fuera cueste $40$ veces la distancia al borde con $\\alpha = 0.05$', 'hyndman2021forecasting',
  'Respaldada: 2/α con α = 0.05 (FPP3 §5.9, ' + F + ':876). Cifra aritmética (la salida Python del bloque da 10 de ancho + 40 de penalización).')
R(9, 4426, 'regla', 'baja', None, 'esa es toda la intuición: el intervalo óptimo es el más estrecho que todavía acierta.', 'hyndman2021forecasting',
  '[CON-MATIZ] FPP3 §5.9 (' + F + ':878) relaciona el puntaje de Winkler con la suma de dos puntuaciones de cuantil (α/2 y 1 − α/2), cuyo óptimo esperado son esos cuantiles; «el más estrecho que todavía acierta» es la lectura sobre un solo valor fijo.')
R(9, 4440, 'resultado', 'media', None, 'los métodos sesgados se quedan cortos a todos los horizontes', 'falta-obra: ninguna necesaria; declarar propia',
  'Lectura de cifras de R (cobertura al 80 %: media 16.1 %, naïve estacional 46.0 %). La dicotomía «sesgados se quedan cortos / los que sobrestiman se pasan» es del capítulo.')
R(9, 4468, 'resultado', 'alta', None, 'Primero: el sesgo destruye el intervalo estrecho antes que el ancho.', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Ninguna fuente leída da ese resultado general; es la lectura de los ocho métodos (cifras de R: sesgo relativo |e|/RMSE < 0.25 cubre 81-92 % al 80 %; > 0.9 se hunde). Los cuantiles 1.28 y 1.96 de las bandas del 80 y el 95 % están en FPP3 Tabla 5.1 (' + F + ':418-433) [= c4-m9-23].')
R(9, 4472, 'resultado', 'media', None, 'Con un centro desplazado casi una desviación típica', 'hyndman2021forecasting',
  'Respaldada en los multiplicadores (±1.28σ y ±1.96σ, FPP3 Tabla 5.1, ' + F + ':418-433); la explicación geométrica (banda estrecha del lado equivocado, ancha todavía alcanza) es propia.')
R(9, 4478, 'resultado', 'alta', None, 'Segundo: el mejor pronosticando es el peor calibrado.', 'falta-obra: ninguna necesaria; declarar propia',
  'Cifras de R (el SARIMA cubre 98.4 % al 95 % y 91.7 % al 80 %; el ETS 94.3 %). [TENSIÓN suave] con lo registrado en el capítulo 4 [= c4-m9-27] (los intervalos de un ARIMA no recogen la incertidumbre de los parámetros y tienden a quedar estrechos): aquí quedan anchos; es un resultado de esta serie, pero conviene decirlo.')
R(9, 4480, 'resultado', 'media', None, 'Sobrestima su propia incertidumbre.', 'falta-obra: ninguna necesaria; declarar propia',
  'Interpretación de las cifras de cobertura (98.4 % frente a 95 %); sin fuente. Ver la fila anterior.')
R(9, 4485, 'regla', 'media', None, 'Winkler paga el ancho una vez y el fallo', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.9 (' + F + ':876), longitud más penalización proporcional a la distancia fuera, con factor 2/α.')
R(9, 4488, 'regla', 'media', None, 'gana el ETS; si lo que importa es el costo total de equivocarse', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] La distinción «calibración frente a costo total» es del capítulo; ninguna fuente leída la hace.')
R(9, 4492, 'resultado', 'alta', None, 'El intervalo del Capítulo 4 supone errores normales.', 'hyndman2021forecasting; cryer2008time',
  'Respaldada: FPP3 §5.5 (' + F + ':410, :414, :449-453: los intervalos usuales suponen distribución normal y residuales incorrelacionados) y Cryer §9.4 (' + CR + 'p0213.txt:16-35, impr. 203). [= c4-m2-12] [= c3-m9-16] [= c4-m10-38]')
R(9, 4493, 'dato', 'media', None, 'Sobre los residuales del airline el supuesto aguanta (Shapiro $p = 0.1674$) y sobre el Nilo también', 'falta-obra: ninguna necesaria; la cifra sale de R',
  'Cifras de R. [= c5-m7-09] [= c4-m8-02] [= c4-m9-65]')
R(9, 4495, 'dato', 'baja', None, 'frente al $3$ de una normal', 'falta-obra: ninguna necesaria; declarar propia',
  'La curtosis de una normal es 3 (hecho estándar, sin obra leída). Cifra 5.05 de R; el bloque Python da 5.0152 por usar 137 diferencias (R usa 138 residuales).')
R(9, 4496, 'resultado', 'alta', 'colas', 'nominal calculado con $1.96$ es optimista justo sobre los sucesos extremos', 'hyndman2021forecasting',
  '[CON-MATIZ] [TENSIÓN interna] FPP3 §5.5 (' + F + ':499) solo dice que, si la normalidad es poco razonable, se puede recurrir al bootstrap; no fija el sentido del error. El registro del capítulo 4 ya lo marcó con matiz [= c4-m9-25]. El propio bloque Python (l. 4587-4590) muestra que solo el 3.65 % de los residuos estandarizados sale de ±1.96 (menos del 5 %), es decir, el 95 % nominal sobrecubre en la muestra; «optimista» solo vale para la magnitud de los que salen.')
R(9, 4497, 'regla', 'baja', None, 'salida no es abandonar el intervalo sino medir su cobertura', 'falta-obra: ninguna necesaria; declarar propia',
  'Recomendación del capítulo. FPP3 §5.5 (' + F + ':499-541) ofrece como salida los intervalos por bootstrap, que el capítulo no menciona [= c4-m10-38].')
R(9, 4513, 'dato', 'media', None, '# tsCV solo devuelve errores puntuales: para el intervalo hay que recorrer', 'hyndman2026forecast',
  'Respaldada por ejecución: ?tsCV (ejecutada) devuelve los errores de pronóstico (vector o matriz por horizonte), no las bandas.')
R(9, 4539, 'resultado', 'baja', None, '# El naive estacional: catastrofico al 80 %, correcto al 95 %. La causa es', 'falta-obra: ninguna necesaria; declarar propia',
  'Comentario del bloque R. [REPITE @@sesgo_cobertura@@] Cifras de R (46.04 % y 93.44 %).')
R(9, 4589, 'resultado', 'baja', None, '# Menos del 5 % se sale, pero los que se salen se salen MUCHO:', 'falta-obra: ninguna necesaria; declarar propia',
  'Comentario del bloque Python (3.65 % fuera de ±1.96; |z| máximo 3.80). [TENSIÓN con @@colas@@] [= c4-m9-25]')

# ---------------------------------------------------------------- M10 · Tres casos
R(10, 4638, 'resultado', 'alta', 'mase38', 'comete un $38\\,\\%$ menos de error que el naïve estacional dentro de la muestra', 'hyndman2021forecasting',
  '[CON-MATIZ] [TENSIÓN interna] Un MASE de 0.621 compara el MAE de los pronósticos a doce meses con el MAE del naïve estacional dentro del entrenamiento (FPP3 §5.8, ' + F + ':761-765), no con el error de pronóstico del naïve estacional; el propio módulo lo explica más abajo (l. 4717-4721: el MASE no es «peor que el naïve», es relativo a pronosticar a un mes vista). Se repite en la tabla ordenable (pie, JS).')
R(10, 4639, 'dato', 'baja', None, 'gana al naïve estacional en el $88.5\\,\\%$ de los orígenes.', 'falta-obra: ninguna necesaria; la cifra sale de R',
  'Cifra de R (genera_cap6.R, gana_por_origen).')
R(10, 4641, 'dato', 'media', None, 'estadísticamente al mismo sitio tardando $270$ veces más.', 'falta-obra: ninguna necesaria; la cifra sale de R',
  '[SIN GENERADOR] [REPITE @@auto_igual@@] La cifra 270 sale de los tiempos medidos (269.6).')
R(10, 4645, 'resultado', 'alta', 'trm_estac', 'El Capítulo 5 concluyó que la TRM no tiene estacionalidad', 'falta-obra: ninguna necesaria; declarar propia',
  'Remisión a los capítulos 4 y 5: la TRM sin estacionalidad [= c5-m8-07] y compatible con una caminata aleatoria con ARIMA(0,1,0) [= c4-m10-114]; cifras de R. Ver @@opt_naive@@.')
R(10, 4646, 'resultado', 'alta', 'opt_naive', 'Si eso es cierto, el pronóstico óptimo es el último valor y ningún método debería', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.2 (' + F + ':153) dice que el naïve es óptimo cuando los datos siguen una caminata aleatoria. [CON-MATIZ] «Ningún método debería mejorarlo» vale con parámetros conocidos; con estimados los métodos que estiman pierden algo (el capítulo lo muestra con cifras).')
R(10, 4665, 'resultado', 'alta', None, 'El naïve gana, y el ETS —que estima parámetros— se queda a un $0.9\\,\\%$ de él.', 'falta-obra: ninguna necesaria; la cifra sale de R',
  'Cifras de R (RMSE 379.30 y 382.86).')
R(10, 4666, 'dato', 'media', None, 'busca entre decenas de modelos', 'hyndman2008automatic',
  '[PARCIAL] Hyndman y Khandakar (2008, ' + HK + 'p0010.txt:39-48 y p0011.txt:1-20, impr. 10-11): 480 modelos posibles en el ejemplo estacional y un algoritmo escalonado que parte de cuatro modelos y prueba hasta trece variaciones por paso; «decenas» no se puede contrastar (el generador no guarda cuántos ajustó). [= c4-m7-01]')
R(10, 4668, 'resultado', 'alta', 'varianza_anadida', 'lo que se estime es varianza añadida sin sesgo que reducir.', 'hyndman2008automatic',
  '[PARCIAL] Hyndman y Khandakar (2008, ' + HK + 'p0012.txt:15-24, impr. 12) recogen la conjetura de Hyndman (2001) de que el espacio de modelos ARIMA, mayor que el de ETS, perjudica el pronóstico por la incertidumbre adicional; respalda la idea, no la formulación «varianza añadida sin sesgo que reducir» [NO HALLADO].')
R(10, 4674, 'atribucion', 'media', None, 'con la corrección de Harvey–Leybourne–Newbold', 'harvey1997testing; hyndman2026forecast',
  '[REPITE @@hln@@] La ayuda de dm.test (ejecutada) la describe como la prueba modificada de HLN (1997).')
R(10, 4699, 'resultado', 'alta', 'hueco_dm', 'sale negativa con el estimador', 'hyndman2026forecast',
  '[ERROR] Comprobado ejecutando (diag/fuentes_comprobaciones_dm_trm.out; forecast 9.0.2): a h = 12 con m = 12 el naïve estacional y el naïve dan el mismo pronóstico (ambos y_T), así que sus errores son idénticos y la diferencia de pérdidas es 0 en los 37 orígenes: la varianza es exactamente 0 con el estimador por defecto (no negativa) y con el de Bartlett. dm.test avisa («negativa», porque solo mira si no es positiva), reintenta con h = 1 y para con el error de varianza nula. Es decir, la causa del hueco no es la escasez de orígenes sino que a ese horizonte los dos métodos son el mismo.')
R(10, 4700, 'resultado', 'alta', None, 'por defecto y exactamente cero con el de Bartlett', 'hyndman2026forecast',
  '[ERROR] Ver @@hueco_dm@@: lo de Bartlett (exactamente cero) es cierto; lo de «negativa» con el de defecto no (también es cero).')
R(10, 4701, 'regla', 'media', None, 'Con pocos orígenes y horizontes largos, Diebold–Mariano también se', 'hyndman2026forecast',
  '[ERROR] Explicación general falsa en este caso (ver @@hueco_dm@@): la prueba no se puede calcular porque las dos series de errores coinciden, no por tener pocos orígenes. Con pocos orígenes y h grande la varianza puede salir no positiva, pero aquí no es la causa.')
R(10, 4717, 'resultado', 'alta', 'mase_gt1', 'Los MASE de esta tabla son todos mayores que $1$, y no es una contradicción.', 'hyndman2021forecasting',
  'Respaldada en lo esencial: FPP3 §5.8 (' + F + ':761) define el denominador como el error del naïve de un paso promediado sobre el entrenamiento y dice que >1 es peor que ese promedio; la lectura para h > 1 («peor que pronosticar a un mes vista») la hace el capítulo [CON-MATIZ]; la σ√h de la caminata, FPP3 Tabla 5.2 (' + F + ':455-460) [= c3-m4-32].')
R(10, 4718, 'resultado', 'alta', None, 'compara el error a $h$ pasos contra el error a un paso del naïve dentro del entrenamiento.', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':761). [CON-MATIZ] vale para m = 1; en una serie estacional el denominador es el naïve estacional dentro del entrenamiento (:763) [= @@mase_lt1@@].')
R(10, 4721, 'regla', 'alta', None, 'otra cosa. Comparar MASE entre sí sigue siendo válido; leer el $1$ como frontera solo lo es a $h = 1$.', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Regla del capítulo sin fuente; FPP3 §5.8 (' + F + ':761) no distingue horizontes.')
R(10, 4726, 'historica', 'media', None, 'El Capítulo 4 comparó modelos sobre el Nilo con una partición: entrenamiento hasta 1950 ($n = 80$), prueba', 'falta-obra: ninguna necesaria; declarar propia',
  'Remisión al capítulo 4 (cifras de R: 122.28, 123.06 y 125.05). Serie: caudal anual del Nilo en Asuán, 1871-1970, 10^8 m³ (web/rcoreteam2026r/Nile.txt:5-7) [= c4-m1-15].')
R(10, 4740, 'resultado', 'alta', 'nilo_escalon', 'el escalón de 1899 describe mejor la serie que una tendencia lineal', 'cobb1978problem; rcoreteam2026r',
  '[CON-MATIZ] ?Nile (web/rcoreteam2026r/Nile.txt:5-7) dice «cambio aparente cerca de 1898» (Cobb 1978, tabla 1, p. 249), no 1899; el 1899 es la observación 29 del propio capítulo 4 [= c4-m1-16] [= c4-m8-12]. Cobb sin texto en caché [NO COMPROBABLE]. «Describe mejor» es la tesis del capítulo 4 (propia). «Porque la caída fue un cambio de nivel y no una pendiente»: causal, ver c4-m8-13.')
R(10, 4741, 'resultado', 'alta', None, 'La partición de veinte años empezaba justo después del escalón', 'falta-obra: ninguna necesaria; declarar propia',
  '[TENSIÓN interna] La prueba de la partición son los 20 años siguientes a 1950 (1951-1970, l. 4726-4727), medio siglo después del escalón de 1899 (que cae dentro del entrenamiento, observaciones 1-80). Las fechas del capítulo no cuadran; se repite en la autoevaluación (@@quiz_nilo_tramo@@).')
R(10, 4763, 'dato', 'media', None, 'que acaba eligiendo un modelo muy parecido', 'falta-obra: ninguna necesaria; la cifra sale de R',
  '[SIN GENERADOR] El orden que auto.arima elige en el Nilo no está guardado en ningún generador (ver @@auto_igual@@).')
R(10, 4773, 'resultado', 'media', None, 'fallar: es peor por ser innecesariamente ancho sobre un pronóstico que apunta en la dirección equivocada.', 'falta-obra: ninguna necesaria; declarar propia',
  'Lectura de cifras de R (Winkler 629.64 a 1171.24; cobertura 100 % en los cinco). La cobertura que no distingue: ver @@cobertura_def@@.')
R(10, 4777, 'resultado', 'media', None, 'para el Nilo lo mejor es extrapolar una tendencia lineal', 'falta-obra: ninguna necesaria; declarar propia',
  'Contrafáctico del capítulo (qué habría concluido el capítulo 4 con su partición); propia. [= c4-m8-12]')
R(10, 4779, 'regla', 'media', None, 'ningún error de cálculo que detectar: el error es haber decidido con $20$ observaciones de un solo tramo.', 'hyndman2008automatic',
  '[PARCIAL] Respaldada en espíritu por Hyndman y Khandakar (2008, ' + HK + 'p0008.txt:1-6): pocos errores fuera de muestra no permiten concluir con fiabilidad.')
R(10, 4864, 'dato', 'media', None, 'la autocovarianza divide entre n y NO entre', 'hyndman2026forecast',
  'Respaldada por el código de dm.test (ejecutado): usa acf(type = «covariance»), que divide entre n. Las cifras (0.0011 con n − k) son de Python.')
R(10, 8527, 'resultado', 'baja', None, 'Gana el modelo: el SARIMA es primero en las cinco métricas puntuales.', 'falta-obra: ninguna necesaria; la cifra sale de R',
  'Nota del simulador (JS). [REPITE @@mase38@@] Cifras de R.')
R(10, 8531, 'resultado', 'baja', None, 'Nadie vence al naive: no hay estructura que explotar.', 'hyndman2021forecasting',
  'Nota del simulador (JS). [REPITE @@opt_naive@@] [REPITE @@varianza_anadida@@]')

# ---------------------------------------------------------------- M11 · Taller: auditar un análisis asistido por IA
R(11, 4913, 'atribucion', 'alta', 'silabo_sem15', 'La semana 15 del curso es un taller de pronóstico asistido por IA', 'falta-obra: syllabus 20948 (institucional, fuera de bibliografia/)',
  '[CON-MATIZ] La frase entrecomillada «cada paso verificado formalmente por el estudiante» está en el borrador del sílabo Syllabus/6_Series_de_Tiempo_2026-II.docx (cronograma, semana 15, «AI-assisted forecasting workshop») y NO en el sílabo vigente (' + SIL + ', del 7 de septiembre), cuya semana 15 reúne la validación temporal (backtesting y origen móvil) y el uso de asistentes de IA «para proponer modelos y verificación crítica de la estacionariedad y del diagnóstico de residuales», con el Taller 5. [NO COMPROBABLE] desde bibliografia/. Hay que decidir qué texto rige y citarlo.')
R(11, 4915, 'regla', 'media', None, 'conviene, y escriben código de series de tiempo razonable', 'falta-obra: syllabus 20948 (institucional, fuera de bibliografia/)',
  '[NO HALLADO] Valoración del desempeño de los asistentes de IA sin fuente. [CON-MATIZ] El sílabo vigente (Metodología) dice lo contrario en un punto: los modelos de lenguaje «fallan de forma característica» al proponer órdenes (p, d, q) sin comprobar la estacionariedad y al omitir el diagnóstico de residuales.')
R(11, 4920, 'historica', 'media', 'seis_errores', 'son los seis que la construcción de este material encontró auditando su propio código', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO COMPROBABLE] Afirmación sobre el proceso de construcción del propio material («documentados en los Capítulos 2, 4, 5 y…»): solo se puede contrastar con los registros de auditoría del repo (PLAN_Auditoria_*, PLAN_Mejora_*), no con una obra. Historia propia.')
R(11, 4928, 'atribucion', 'baja', None, 'del tipo que produce un asistente cuando se le pide', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] El flujo de diez pasos lo escribió el autor del material; no consta que lo haya producido un asistente concreto con ese mensaje. Atribución de origen sin registro.')
R(11, 4949, 'regla', 'alta', None, 'Que el error reportado sea de pronóstico y no residual', 'hyndman2021forecasting',
  'Respaldada: [REPITE @@acc_training@@]; FPP3 §5.8 (' + F + ':694, :739).')
R(11, 4950, 'regla', 'alta', 'aicc_check', 'Que el AICc solo compare modelos con el mismo $d$ y $D$', 'hyndman2021forecasting',
  'Respaldada: FPP3 §9.6 (' + A + ':404) y §9.10 (:887). [= c4-m6-06] [= c3-m8-07]; el «mirar el nobs» es práctica del capítulo (ver @@regla_nobs@@).')
R(11, 4951, 'regla', 'alta', 'regla_adf', 'Que las pruebas de raíz unitaria no se apliquen a una serie estacional cruda', 'trapletti2026tseries',
  '[CON-MATIZ] La ayuda de adf.test (web/trapletti2026tseries/adf.test.txt:25-31) fija k por defecto en trunc((n − 1)^(1/3)) y lo presenta como cota sugerida para el crecimiento de k en el caso ARMA general, con regresión con constante y tendencia; no dice nada de series estacionales ni de comparar k con el periodo m. Es regla del capítulo [= c2-m6-10] [NO HALLADO].')
R(11, 4955, 'regla', 'alta', None, 'Que las cifras de los comentarios sean salida real', 'falta-obra: ninguna necesaria; declarar propia',
  'Regla propia (norma 1 del repo). Ver @@cifras_mano@@.')
R(11, 4962, 'resultado', 'alta', 'asistente_predice', 'junto a una llamada está prediciendo la salida, no leyéndola, salvo que', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Afirmación sobre cómo funcionan los asistentes de IA (predicen la salida) sin fuente leída; ninguna obra de la biblioteca trata modelos de lenguaje.')
R(11, 4963, 'dato', 'alta', 'cifras_mano', 'Al construir este capítulo se escribieron a mano $22$ cifras en los', 'falta-obra: ninguna necesaria; declarar propia',
  '[SIN GENERADOR] [NO COMPROBABLE] Las 22 cifras tecleadas y las 11 erróneas (l. 4964) no salen de ningún registro del repo: son una cuenta histórica. Si se mantienen, se anotan en el registro de la construcción (PLAN_Material_Series_de_Tiempo.md) o se quitan.')
R(11, 4965, 'dato', 'alta', None, 'El material se publica con las $260$ cifras contrastadas contra la salida real por un script', 'falta-obra: ninguna necesaria; la cifra sale del verificador',
  '[ERROR] [SIN GENERADOR] «260» no coincide con lo que cuenta el verificador (diagnostico/cap6/comprobaciones/linea_base_bloques.out): 434 cifras anunciadas, 415 en la salida real, 19 sin aparecer (2 bloques con discrepancias) y código de salida 1. El script citado existe (precalculo/verifica_bloques_cap6.py).')
R(11, 4971, 'regla', 'alta', 'andamiaje', 'Un asistente es rápido y fiable escribiendo el andamiaje', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Juicio sobre el desempeño de los asistentes de IA («fiable» en andamiaje, traducción y explicación) sin fuente leída. El sílabo vigente habla de uso crítico y verificado, sin esa valoración.')
R(11, 4973, 'regla', 'alta', None, 'Donde falla es exactamente donde falla un estudiante con prisa', 'falta-obra: syllabus 20948 (institucional, fuera de bibliografia/)',
  '[NO HALLADO] Sin fuente; el sílabo vigente (Metodología) señala dos fallos característicos de los modelos de lenguaje (órdenes (p, d, q) sin comprobar estacionariedad; omitir el diagnóstico de residuales): respalda la idea general, no la equivalencia con «un estudiante con prisa».')
R(11, 4998, 'regla', 'media', None, 'calculado sobre 98 observaciones: no es comparable con los otros dos.', 'hyndman2021forecasting',
  'Respaldada: FPP3 §9.6 (' + A + ':404). Cifras de R (AICc 1264.6024). [REPITE @@aicc_check@@] [= c4-m6-06]')
R(11, 5006, 'resultado', 'alta', 'adf_k', '(el defecto, menor que m = 12)', 'trapletti2026tseries',
  '[CON-MATIZ] El valor por defecto k = trunc((144 − 1)^(1/3)) = 5 está en la ayuda de adf.test (web/trapletti2026tseries/adf.test.txt:10-11, 28-31) [= c2-m6-10]. La causalidad «rechaza la raíz unitaria porque k < m» no la dice ninguna fuente leída [NO HALLADO]; el p = 0.01 es el extremo de la tabla de interpolación (la ayuda avisa de que fuera de la tabla emite aviso).')
R(11, 5027, 'dato', 'media', None, '# El equivalente del fallo 2 en Python es PEOR, porque el n efectivo no baja:', 'falta-obra: documentación de statsmodels (sin obra en la biblioteca)',
  'Aviso sobre statsmodels sin documentación en la biblioteca; Propia (se reprodujo ejecutando statsmodels 0.14.6 en el capítulo 5: nobs = 144 —aquí 100— para todo d con el valor por defecto). [= c5-m6-12]')
R(11, 5038, 'dato', 'baja', None, 'Con simple_differencing=True si lo descuenta', 'falta-obra: documentación de statsmodels (sin obra en la biblioteca)',
  'Propia (reproducido ejecutando statsmodels en el capítulo 5: nobs baja con simple_differencing = True). [= c5-m9-58] [= c5-m6-12]')
R(11, 5046, 'regla', 'media', 'regla_nobs', '# Regla practica, valida en los dos lenguajes: antes de leer una tabla de', 'hyndman2021forecasting',
  'Respaldada en lo esencial: FPP3 §9.6 (' + A + ':404): la diferenciación cambia los datos sobre los que se calcula la verosimilitud. La regla «comprobar que nobs es constante» es práctica del capítulo [= c5-m6-12].')
R(11, 8609, 'atribucion', 'media', None, 'es el primer paso del ciclo de Box–Jenkins del Capítulo 4', 'box2016time; cryer2008time; hyndman2021forecasting',
  '[CON-MATIZ] Cryer y FPP3 hablan de una estrategia de varios pasos asociada a Box y Jenkins (el «primer paso» es mirar la serie); Box et al. sin texto en caché. [= c4-m2-02]')
R(11, 8644, 'resultado', 'alta', None, 'le quita la frecuencia al conjunto de prueba y entonces', 'hyndman2026forecast',
  '[REPITE @@acc_freq@@] (as.numeric() quita la frecuencia y accuracy escala el MASE con el naïve simple).')
R(11, 8640, 'resultado', 'media', None, 'menos que el periodo estacional $m = 12$', 'trapletti2026tseries',
  '[REPITE @@adf_k@@] (la retro de la pregunta de la auditoría).')

# ---------------------------------------------------------------- M12 · El proyecto y cierre del curso
R(12, 5080, 'atribucion', 'baja', None, '1 · Componentes¿De qué está hecha la serie?Tendencia, estación, ciclo y residuo; STL', 'cleveland1990stl',
  '[PARCIAL] STL nombrado sin autor ni año: Cleveland et al. (1990) tiene texto en la caché (texto/cleveland1990stl, OCR) y alta en la biblioteca; no se cita en el capítulo 6. [= c1-m7-01] [= c1-m7-24]')
R(12, 5083, 'atribucion', 'media', None, '4 · ARIMA¿Cómo se elige el modelo completo?Box–Jenkins, $d$, AICc, el intervalo de pronóstico', 'box2016time; cryer2008time',
  '[CON-MATIZ] «Box–Jenkins» como metodología de varios pasos: Cryer §1.2 y §6 la llaman así (texto/cryer2008time/p0021.txt:10-16; p0120.txt:21-23); Box et al. sin texto [NO COMPROBABLE]. [= c4-m2-02]')
R(12, 5100, 'regla', 'media', None, 'Naïve estacional si hay estación, naïve si no.', 'hyndman2021forecasting',
  'Respaldada en lo general: FPP3 §5.2 (' + F + ':242-243, :147-157). [REPITE @@honesta@@]. «Es un resultado, no un fracaso» es la lectura del capítulo.')
R(12, 5103, 'regla', 'alta', 'exigencia_metrica', 'RMSE o MAE si el costo del error lo justifica; MAPE solo si la serie está lejos del cero.', 'falta-obra: obra sobre la función de pérdida y la elección de la medida de error',
  '[REPITE @@etapa1_metrica@@] [NO HALLADO] Es una exigencia del informe del proyecto: conviene que la guía del proyecto (proyecto-pronostico-corte-iii.html) diga lo mismo; no se comprobó aquí.')
R(12, 5105, 'regla', 'alta', None, 'Una sola partición no basta, y el Módulo 10 muestra qué pasa cuando se usa.', 'hyndman2021forecasting',
  '[PARCIAL] Respaldada por FPP3 §5.10 (' + F + ':933-939, :988), que presenta la validación cruzada como versión más sofisticada de la partición única; «no basta» es el juicio del capítulo. [= c2-m9-12]')
R(12, 5107, 'regla', 'media', None, 'esconde el fallo del naïve estacional del Módulo 9.', 'falta-obra: ninguna necesaria; declarar propia',
  '[REPITE @@sesgo_cobertura@@]')
R(12, 5108, 'regla', 'media', None, 'Ljung–Box, normalidad, raíces.', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.4 (' + F + ':288-363). [= c4-m8-01] [= c4-m2-21]')
R(12, 5114, 'atribucion', 'alta', 'ia_permitido', 'Está permitido y es razonable: sirven para', 'falta-obra: syllabus 20948 (institucional, fuera de bibliografia/)',
  '[CON-MATIZ] El sílabo vigente permite el uso crítico y ético de asistentes de IA «siempre verificado por el estudiante» y pide «uso responsable y citado» (Metodología; RAC); el capítulo omite la exigencia de citar el uso. Política institucional, no obra. [NO COMPROBABLE] desde bibliografia/.')
R(12, 5116, 'regla', 'media', None, 'Un informe que incluya una salida numérica que su autor no haya ejecutado', 'falta-obra: ninguna necesaria; declarar propia',
  'Regla del curso (norma 1 del repo); ver @@cifras_mano@@.')
R(12, 5123, 'dato', 'baja', None, 'informe y la opción de presentar un solo proyecto con Estadística Espacial.', 'falta-obra: ninguna necesaria; declarar propia',
  'Respaldada por la guía del proyecto (Htmls_Series/proyecto-pronostico-corte-iii.html: «un solo proyecto» y la plantilla proyecto-pronostico-plantilla.Rmd). Propia.')
R(12, 5161, 'dato', 'baja', None, 'observaciones en las diferencias, así que en los primeros orígenes está estimando dos', 'falta-obra: ninguna necesaria; declarar propia',
  'Aritmética del propio capítulo (d + D·m = 13 observaciones); el ejercicio 1 usa cifras de R.')
R(12, 5168, 'regla', 'media', None, 'que lo honesto es quedarse con el método más simple.', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Criterio del capítulo (si DM no separa, elegir el más simple); FPP3 §5.2 (' + F + ':242) respalda comparar con los simples. [REPITE @@elige_costo@@]')
R(12, 5222, 'resultado', 'media', None, 'Con una serie de seis años el airline no tiene datos suficientes para que sus dos parámetros', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Interpretación (la serie de seis años no sostiene dos parámetros) sin fuente; las cifras son de R.')
R(12, 5223, 'resultado', 'media', None, 'y el naïve estacional —que no estima nada— hace el mismo trabajo.', 'hyndman2021forecasting',
  '[CON-MATIZ] [REPITE @@sin_parametros@@] (el naïve estacional no estima ningún parámetro; sí σ² para el intervalo).')
R(12, 5225, 'historica', 'baja', None, 'absorbe la caída de 1974', 'falta-obra: ninguna necesaria; la cifra sale de R',
  'Observación sobre las diferencias estacionales medias de USAccDeaths (933.2 en 1974; R). [NO HALLADO] ninguna fuente leída explica la caída de 1974; ?USAccDeaths (web/rcoreteam2026r/USAccDeaths.txt) no la menciona.')
R(12, 5256, 'regla', 'media', None, 'en una serie casi plana, cualquier error es un porcentaje pequeño del', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.8 (' + F + ':751): los errores porcentuales dependen de que el cero tenga sentido; el efecto de una serie casi plana sobre el MAPE es una consecuencia propia (cifras de R: variación 17.13 %).')
R(12, 5288, 'regla', 'alta', None, 'series con MAPE no significa nada: depende de cuánto varíe cada una respecto de su nivel.', 'hyndman2021forecasting; hyndman2006another',
  '[CON-MATIZ] FPP3 §5.8 (' + F + ':751) presenta lo contrario como ventaja: los errores porcentuales no tienen unidades y por eso se usan para comparar entre series; la crítica (cero con sentido, extremos) no llega a «no significa nada». El artículo de Hyndman y Koehler (2006) no tiene texto [NO COMPROBABLE]. [= @@hk_mase@@]')
R(12, 5289, 'regla', 'media', None, 'resuelve porque su denominador es la dificultad de esa serie', 'hyndman2021forecasting',
  'Respaldada en lo esencial: FPP3 §5.8 (' + F + ':759-761) escala con el error de un método simple sobre el entrenamiento, independiente de la escala. «Dificultad de esa serie» es la lectura del capítulo.')
R(12, 5392, 'resultado', 'media', None, 'La segunda es solo del naïve, y crece con el horizonte: su varianza aumenta como', 'hyndman2021forecasting',
  'Respaldada: FPP3 Tabla 5.2 (' + F + ':455-460, naïve σ̂√h) [= c3-m4-32]; los números son de R.')
R(12, 5393, 'resultado', 'media', None, 'suponiendo que cada año trae un choque nuevo y permanente', 'hyndman2021forecasting',
  'Respaldada: [= c2-m5-04] (en la caminata aleatoria un choque tiene efecto permanente) y [= c3-m4-14]. «El Nilo no se comporta así» es la lectura de las cifras de R.')
R(12, 5395, 'resultado', 'media', None, 'que cancela buena parte de la integración', 'falta-obra: ninguna necesaria; declarar propia',
  'Remite al hallazgo del Módulo 1 del Capítulo 4 [= c4-m9-16] (θ̂ = −0.874 cancela casi toda la integración).')
R(12, 5400, 'resultado', 'baja', None, 'su puntaje de Winkler coincide con el ancho', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.9 (' + F + ':876): dentro del intervalo el puntaje es su longitud.')
R(12, 5411, 'atribucion', 'alta', 'lec_fpp3_58', '5.8 (métodos de referencia y errores de pronóstico)', 'hyndman2021forecasting',
  '[ERROR] En FPP3 3.ª ed. los métodos de referencia están en §5.2 «Some simple forecasting methods» (' + F + ':127); §5.8 es «Evaluating point forecast accuracy» (:690: errores de pronóstico y medidas MAE, RMSE, MAPE y MASE). La etiqueta «métodos de referencia» no corresponde a §5.8. El mismo rango «5.8-5.10» aparece en el sílabo y en PLAN_Material_Series_de_Tiempo.md (l. 150).')
R(12, 5411, 'atribucion', 'media', None, '5.9 (evaluación de', 'hyndman2021forecasting',
  'Respaldada: §5.9 «Evaluating distributional forecast accuracy» (' + F + ':842) trata puntuaciones de cuantil, Winkler y CRPS. «Evaluación de intervalos y puntaje de Winkler» es una descripción parcial (no menciona los cuantiles ni el CRPS).')
R(12, 5412, 'atribucion', 'media', None, 'y 5.10 (validación cruzada de series de tiempo)', 'hyndman2021forecasting',
  'Respaldada: §5.10 «Time series cross-validation» (' + F + ':931). Acceso abierto en otexts.com/fpp3 (instantaneas.yml).')
R(12, 5414, 'atribucion', 'alta', 'lec_hk', 'Hyndman & Koehler (2006), «Another look at measures of forecast accuracy»', 'hyndman2006another',
  'Metadatos ✓ (referencias.json: IJF 22(4), 679-688; el capítulo da el volumen y número, no las páginas). [NO COMPROBABLE] sin texto en caché.')
R(12, 5415, 'atribucion', 'alta', None, 'Es el artículo que introduce el MASE y el que argumenta contra el MAPE.', 'hyndman2006another; hyndman2021forecasting',
  'Primera parte respaldada en segunda mano: FPP3 §5.12 (' + F + ':1131) dice que ese artículo introdujo el MASE y revisa las fortalezas y debilidades de los métodos de evaluación. «Argumenta contra el MAPE» [PARCIAL]: FPP3 §5.8 (:755) solo atribuye a H&K la recomendación de no usar el sMAPE; las críticas al MAPE (:751-753) no se atribuyen. [NO COMPROBABLE] el artículo. [= @@hk_mase@@]')
R(12, 5416, 'atribucion', 'alta', 'lec_dm', 'Diebold & Mariano (1995), «Comparing predictive accuracy»', 'diebold1995comparing',
  'Metadatos ✓ (referencias.json: JBES 13(3), 253-263; hay otro registro homónimo de 2002 que no es el citado). La ayuda de dm.test (ejecutada) cita los mismos datos. [NO COMPROBABLE] sin texto en caché.')
R(12, 5417, 'atribucion', 'alta', None, 'y Harvey, Leybourne & Newbold (1997) para la corrección de muestra pequeña que', 'harvey1997testing',
  'Metadatos ✓ (referencias.json: IJF 13(2), 281-291; el capítulo no da revista ni volumen). Respaldada en segunda mano por la ayuda de dm.test (ejecutada): implementa la prueba modificada de HLN. [NO COMPROBABLE] sin texto en caché. [REPITE @@hln@@]')
R(12, 5419, 'atribucion', 'alta', 'lec_ss', '(4.ª ed.), sección 3.5 sobre', 'shumway2017time; shumway2011time',
  '[CON-MATIZ] [EJEMPLAR] En la 3.ª ed. (caché), §3.5 «Forecasting» (' + SS + 'p0121.txt:40-45, impr. 108) supone un proceso estacionario y parámetros conocidos; el pronóstico de ARIMA (no estacionario) está en §3.7 «Integrated Models» (p0155.txt:3-13, impr. 142). La 4.ª ed. no se puede leer: el número 3.5 no se puede dar por válido para «pronóstico con ARIMA». [= c4-m10-77] [REPITE c5-m0-02]')
R(12, 8760, 'regla', 'media', 'quiz_unica', 'Es la única de las métricas del capítulo cuyo valor se puede leer sin saber nada de las unidades de la serie.', 'hyndman2021forecasting',
  '[TENSIÓN interna] El propio M5 (tabla de «Qué sobrevive a un cambio de unidades») dice que el MAPE, el sMAPE, el MASE y el RMSSE no dependen de las unidades; «la única» contradice esa tabla. FPP3 §5.8 (' + F + ':751, :759): también el MAPE no tiene unidades.')
R(12, 8782, 'resultado', 'media', None, 'un número más cómodo pero igual de arbitrario', 'hyndman2021forecasting',
  '[REPITE @@smape_asimetria@@] FPP3 §5.8 (' + F + ':753). Cifra de R/Python (121.80 %).')
R(12, 8800, 'resultado', 'alta', 'quiz_tres_de_cinco', 'los cinco montajes del simulador se evalúan con el mismo código y solo tres de los cinco muestran optimismo', 'falta-obra: ninguna necesaria; declarar propia',
  '[TENSIÓN interna] La tabla del M6 da optimismo positivo en cuatro de los cinco montajes (+40.0, +58.0, +37.0, +99.0 %) y negativo en uno (−21.8 %). Cifra tecleada sin generador.')
R(12, 8810, 'resultado', 'alta', 'quiz_tss', 'su ventana de prueba crece de tamaño y no fija el horizonte', 'falta-obra: documentación de scikit-learn (sin obra en la biblioteca)',
  '[ERROR] [REPITE @@sklearn_ts@@] Distractor de una pregunta de la autoevaluación: la afirmación es falsa (crece el entrenamiento; test_size fija la prueba), de modo que el estudiante que descarta TimeSeriesSplit por ese motivo aprende algo incorrecto.')
R(12, 8849, 'resultado', 'media', None, 'niveles altos, que son los que dependen de las colas', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] [CON-MATIZ] Sin fuente leída; el registro del capítulo 4 ya marcó con matiz que con colas pesadas la cobertura real se separa de la nominal [= c4-m9-25]. Ver @@colas@@.')
R(12, 8894, 'regla', 'baja', None, 'Eso es buscar la significancia hasta encontrarla', 'falta-obra: ninguna necesaria; declarar propia',
  'Advertencia metodológica del capítulo (buscar significancia); sin obra en la biblioteca. Propia.')
R(12, 8899, 'atribucion', 'alta', None, 'Diebold–Mariano está diseñado precisamente para errores autocorrelacionados', 'diebold1995comparing; hyndman2026forecast',
  '[NO COMPROBABLE] el artículo original. La ayuda y el código de dm.test (ejecutados) respaldan que usa el argumento h y la varianza de largo plazo con autocovarianzas hasta h − 1. [= @@dm_def@@]')
R(12, 8912, 'regla', 'media', None, 'extrapolar una tendencia se vuelve', 'hyndman2021forecasting',
  'Respaldada en lo general: FPP3 §5.5 (' + F + ':449) dice que σ_h suele crecer con h.')
R(12, 8917, 'regla', 'media', None, 'Un modelo sobreajustado gana', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':700-704), el sobreajuste ajusta bien el entrenamiento y pronostica mal.')
R(12, 8920, 'resultado', 'alta', 'quiz_nilo_tramo', 'ese tramo empieza justo después del escalón de 1899', 'cobb1978problem; rcoreteam2026r',
  '[TENSIÓN interna] [REPITE @@nilo_escalon@@] La prueba de la partición es 1951-1970 (l. 4726-4727): no empieza justo después del escalón de 1899. [CON-MATIZ] ?Nile dice «cerca de 1898».')
