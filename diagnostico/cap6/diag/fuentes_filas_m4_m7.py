# Filas de los módulos 4 a 7. (Se ejecuta desde fuentes_construye.py.)
# ---------------------------------------------------------------- M4 · MAPE y sMAPE
R(4, 3310, 'atribucion', 'alta', 'mape_mas_usado', 'Es la métrica más usada de la industria y la que más', 'hyndman2021forecasting; falta-obra: ninguna necesaria; declarar propia',
  '[PARCIAL] FPP3 §5.8 (' + F + ':751) dice que los errores porcentuales se usan con frecuencia para comparar entre series y que el MAPE es el más usado de ellos; «de la industria» y «la que más decisiones equivocadas ha producido» [NO HALLADO]: afirmaciones de estatus sin fuente.')
R(4, 3315, 'definicion', 'alta', None, 'El error porcentual es $p_i = 100\\,e_i / y_i$.', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':751), p_t = 100 e_t / y_t.')
R(4, 3316, 'definicion', 'alta', None, '\\text{MAPE} = \\frac{100}{n}\\sum_{i=1}^{n}\\left|\\frac{e_i}{y_i}\\right|', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':751), MAPE = media de |p_t|.')
R(4, 3317, 'definicion', 'media', 'mpe', '\\text{MPE} = \\frac{100}{n}\\sum_{i=1}^{n}\\frac{e_i}{y_i}.', 'hyndman2026forecast',
  '[PARCIAL] La ayuda de accuracy.forecast (ejecutada) lista el MPE («error porcentual medio») entre las medidas que devuelve; la fórmula no está en FPP3 ni en ninguna fuente leída (solo el nombre).')
R(4, 3318, 'definicion', 'alta', 'smape_def', 'El MAPE simétrico pone en el denominador el promedio de lo observado y lo predicho:', 'hyndman2021forecasting',
  '[CON-MATIZ] FPP3 §5.8 (' + F + ':753) define sMAPE = media de 200|y − ŷ|/(y + ŷ), sin valores absolutos en el denominador, y avisa de que puede ser negativo; el capítulo usa |y| + |ŷ| (acotado entre 0 y 200 %). Proviene de Armstrong (1978, p. 348), que FPP3 cita; esa obra no está en la biblioteca (falta-obra).')
R(4, 3323, 'regla', 'media', None, 'El MPE, sin valor absoluto, no es una métrica de exactitud sino de sesgo: dice si el modelo', 'hyndman2026forecast',
  '[NO HALLADO] Ninguna fuente leída interpreta el MPE como medida de sesgo (la ayuda de accuracy solo lo lista junto al error medio). Interpretación estándar, sin obra. Ver @@mpe@@.')
R(4, 3328, 'atribucion', 'media', None, 'La afirmación que se lee a menudo', 'hyndman2021forecasting',
  '[NO HALLADO] «Se lee a menudo» sin decir dónde. FPP3 §5.8 (' + F + ':753) dice lo contrario de esa afirmación (el MAPE pone una penalización mayor a los errores negativos que a los positivos), de modo que la tesis del capítulo sí está respaldada; la atribución a «lo que se lee» no.')
R(4, 3337, 'resultado', 'alta', None, 'cualquier punto del intervalo es una mediana válida.', 'hyndman2021forecasting',
  '[PARCIAL] RMSE → media y MAE → mediana: FPP3 §5.8 (' + F + ':747). Que el MAPE esperado se minimice en el valor bajo (100) es un cálculo propio sobre el escenario de dos valores (los números salen de R); ninguna fuente leída da el mínimo del MAPE.')
R(4, 3349, 'regla', 'alta', 'mape_sesgo_abajo', 'Un equipo evaluado por MAPE', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.8 (' + F + ':753) respalda la asimetría (pesa más el error negativo, es decir, pronosticar por encima de lo observado). Que el equipo evaluado por MAPE «aprende a subpronosticar» es una consecuencia de conducta que ninguna fuente leída sostiene [NO HALLADO].')
R(4, 3354, 'regla', 'alta', None, 'Si algún $y_i$ vale cero, el MAPE es infinito; si vale poco, es enorme.', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':751): infinito o no definido si y_t = 0 y valores extremos si y_t está cerca de cero. Junto con la advertencia de que los porcentajes suponen un cero con sentido (:751).')
R(4, 3355, 'dato', 'media', None, 'serie de retornos, de variaciones o de saldos cruza el cero constantemente.', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.8 (' + F + ':751) da la condición (cero con sentido; riesgo si hay y cerca de cero); «cualquier serie… constantemente» es generalización del capítulo. Los log-retornos de la TRM sí cruzan el cero (6 meses con |retorno| < 0.1 %: R).')
R(4, 3388, 'resultado', 'alta', 'smape_asimetria', 'El sMAPE tampoco lo arregla. Su nombre promete simetría y no la tiene: sigue penalizando', 'hyndman2021forecasting',
  '[CON-MATIZ] FPP3 §5.8 (' + F + ':753-755) presenta el sMAPE como respuesta a la penalización asimétrica del MAPE, dice que sigue dividiendo por algo cercano a cero y que puede ser negativo, y que Hyndman y Koehler (2006) recomiendan no usarlo; no afirma que penalice más la subpredicción. Esa asimetría vale para errores absolutos iguales; el propio bloque Python muestra un empate para el cociente 2 (66.67 y 66.67, ver @@smape_empata@@).')
R(4, 3389, 'resultado', 'media', None, 'más la subpredicción que la sobrepredicción, su cota superior es $200\\,\\%$ —lo que comprime artificialmente', 'hyndman2021forecasting',
  '[CON-MATIZ] La cota de 200 % vale con el denominador |y| + |ŷ| del capítulo; con la forma de FPP3 (' + F + ':753, sin valores absolutos) el sMAPE puede ser negativo. «Comprime artificialmente las diferencias entre métodos malos» es juicio del capítulo.')
R(4, 3390, 'resultado', 'media', None, 'las diferencias entre métodos malos— y con valores que pueden ser negativos el denominador $|y|+|\\hat y|$', 'hyndman2021forecasting',
  '[CON-MATIZ] FPP3 §5.8 (' + F + ':753): si y_t está cerca de cero, ŷ_t también y la medida es inestable. El denominador del capítulo (con valores absolutos) solo se acerca a cero si ambos se acercan a cero; FPP3 habla de la forma sin valores absolutos.')
R(4, 3391, 'atribucion', 'media', None, 'puede acercarse a cero igual que el del MAPE. Se usa en algunas competiciones por costumbre; para decidir', 'hyndman2021forecasting; hyndman2008automatic',
  '[PARCIAL] FPP3 §5.8 (' + F + ':753-755): el sMAPE se usó en la competencia M3 (propuesto por Armstrong, 1978) y se incluye solo porque está muy extendido; Hyndman y Khandakar (2008, ' + HK + 'p0009.txt:18, p0012.txt:20) mencionan la competencia M3. «Por costumbre» ≈ «muy extendido». La competencia M3 (Makridakis y Hibon, 2000) no está en la biblioteca.')
R(4, 3392, 'regla', 'alta', None, 'algo, la respuesta es el MASE del módulo siguiente.', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.9 (' + F + ':929) dice que el MASE o el RMSSE suelen ser preferibles como medidas sin escala; el capítulo lo convierte en «la respuesta» (por defecto en la tabla del M5). Ver @@mase_defecto@@.')
R(4, 3396, 'regla', 'media', None, 'Cuándo sí usar el MAPE. Cuando la serie es estrictamente positiva, está lejos del cero, y', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.8 (' + F + ':751): el MAPE necesita un cero con sentido y falla cerca de cero; «quien recibe el informe piensa en porcentajes» es criterio del capítulo [NO HALLADO].')
R(4, 3398, 'regla', 'baja', None, 'y coincide en el orden con las demás métricas. La regla es sencilla: mira el mínimo de la serie de prueba', 'falta-obra: ninguna necesaria; declarar propia',
  'Regla práctica propia (el mínimo de AirPassengers es 104: R).')
R(4, 3408, 'resultado', 'baja', None, '# Fallo 1: el MAPE esperado se minimiza en el valor BAJO, no en la media', 'falta-obra: ninguna necesaria; declarar propia',
  'Comentario del bloque R. [REPITE @@mape_sesgo_abajo@@] Cifras de R (mínimo en 100; MAPE 25, 37.5 y 50).')
R(4, 3476, 'resultado', 'media', 'smape_empata', 'Aqui si empatan; la asimetria del sMAPE aparece al PROMEDIAR sobre una', 'falta-obra: ninguna necesaria; declarar propia',
  '[TENSIÓN] El comentario reconoce que en el escenario del Fallo 1 el sMAPE empata (66.67 y 66.67) y que la asimetría «aparece al promediar sobre una distribución»; la prosa (@@smape_asimetria@@) la presenta como propiedad del sMAPE sin esa salvedad ni cálculo que la muestre [NO HALLADO].')

# ---------------------------------------------------------------- M5 · MASE
R(5, 3501, 'atribucion', 'alta', 'hk_mase', 'Hyndman y Koehler (2006) propusieron dividir el error no por el valor observado —que puede ser cero— sino por', 'hyndman2006another; hyndman2021forecasting; hyndman2026forecast',
  'Respaldada en segunda mano: FPP3 §5.8 (' + F + ':759) atribuye a Hyndman y Koehler (2006) la propuesta de escalar el error con el MAE de entrenamiento de un método simple, y §5.12 (:1131) dice que ese artículo introdujo el MASE; la ayuda de accuracy (ejecutada) remite a él para todas las medidas. Metadatos ✓ (referencias.json: IJF 22(4), 679-688). [NO COMPROBABLE] el artículo no tiene texto en caché: no se puede leer qué propuso exactamente ni con qué denominador.')
R(5, 3503, 'resultado', 'media', None, 'pero el denominador ya no puede acercarse a cero salvo que la serie sea', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Ninguna fuente leída lo afirma; es una propiedad del denominador (en la forma estacional se anula si y_t = y_{t−m} para todo t, no solo si la serie es constante). Propia.')
R(5, 3509, 'definicion', 'alta', 'q_def', 'Q = \\frac{1}{T-m}\\sum_{t=m+1}^{T} |y_t - y_{t-m}|', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':763), error escalado con el naïve estacional del entrenamiento, 1/(T − m) Σ |y_t − y_{t−m}|.')
R(5, 3511, 'definicion', 'alta', None, '\\text{MASE} = \\frac{\\text{MAE}}{Q}', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':765), MASE = media de |q_j| (equivale a MAE/Q).')
R(5, 3512, 'definicion', 'alta', None, '\\text{RMSSE} = \\frac{\\text{RMSE}}{\\sqrt{\\dfrac{1}{T-m}\\sum_{t=m+1}^{T}(y_t - y_{t-m})^2}}', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':765), RMSSE = raíz de la media de q_j², con denominador 1/(T − m) Σ (y_t − y_{t−m})², y m = 1 si no hay estacionalidad.')
R(5, 3514, 'regla', 'alta', 'mase_lt1', 'pronosticando el futuro del que comete el naïve estacional prediciendo un paso dentro del pasado.', 'hyndman2021forecasting',
  'FPP3 §5.8 (' + F + ':761) da la lectura para la forma no estacional: error escalado menor que 1 si el pronóstico es mejor que el naïve de un paso promediado sobre el entrenamiento. [CON-MATIZ] Con estacionalidad la definición usa el naïve estacional (:763) y FPP3 no repite la lectura; «un paso» solo describe m = 1 (con m = 12 el naïve estacional predice a doce pasos dentro del entrenamiento).')
R(5, 3519, 'regla', 'media', None, 'sobre el conjunto de prueba, cambiaría con cada partición y el MASE dejaría de ser comparable entre orígenes:', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.8 (' + F + ':759) dice que el escalamiento usa el MAE de entrenamiento; la razón (comparabilidad entre orígenes) es del capítulo.')
R(5, 3526, 'regla', 'baja', None, 'La prueba definitiva de que una métrica es adimensional es multiplicar la serie por mil y ver qué pasa.', 'falta-obra: ninguna necesaria; declarar propia',
  'Criterio propio; los resultados salen de R (RMSE y MAE × 1000; MAPE y MASE × 1).')
R(5, 3533, 'resultado', 'media', None, '$1$ son las que se pueden comparar entre series distintas. El RMSE y el MAE se van con el factor; el MAPE,', 'hyndman2021forecasting',
  'Respaldada en lo esencial: FPP3 §5.8 (' + F + ':745 dependientes de la escala; :751 el MAPE no tiene unidades; :759 el error escalado es independiente de la escala). Para el sMAPE y el RMSSE no hay frase en FPP3; resultado de R.')
R(5, 3544, 'resultado', 'alta', 'acc_freq', 'MASE según la clase del conjunto de prueba. Internamente decide la escala con', 'hyndman2026forecast',
  'Respaldada por el código ejecutado (accuracy.forecast, forecast 9.0.2): con prueba, d = (frequency(x) == 1) y D = (frequency(x) > 1) deciden el denominador; con as.numeric(te) la frecuencia es 1 y el MASE pasa de 2.4935 a 3.2153 (razón 1.2895; diag/fuentes_comprobaciones_r.out). [CON-MATIZ] La ayuda solo dice que por defecto se escala con el naïve estacional en series estacionales y permite fijar d y D (con d = 1, D = 0 da 3.2153); no habla de la «clase» sino de frequency(x).')
R(5, 3548, 'dato', 'baja', None, 'Un $28.9\\,\\%$ de diferencia, sin ningún aviso', 'hyndman2026forecast',
  'Propia: cifra de R (3.2153/2.4935 − 1 = 28.9 %: diag/fuentes_comprobaciones_r.out); «sin ningún aviso» comprobado ejecutando. [= @@acc_freq@@]')
R(5, 3558, 'regla', 'media', None, 'MAEDe la serie—NoCosto lineal del error', 'falta-obra: obra sobre la función de pérdida y la elección de la medida de error',
  'Columna «Cuándo usarla» de la tabla: «costo lineal / creciente del error» [REPITE @@costo_lineal@@]; «informe a quien piensa en %» [REPITE @@mape_mas_usado@@]. [NO HALLADO]')
R(5, 3562, 'regla', 'media', 'mase_defecto', 'MASENingunaNoSíPor defecto', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.9 (' + F + ':929): MASE o RMSSE «suelen ser preferibles» como medidas sin escala para pronósticos puntuales; «por defecto» es más fuerte. [= @@hk_mase@@]')
R(5, 3563, 'regla', 'baja', None, 'RMSSENingunaNoSíComo MASE, si el costo es cuadrático', 'hyndman2021forecasting',
  '[PARCIAL] RMSSE definido en FPP3 §5.8 (' + F + ':765); la regla del «costo cuadrático» es del capítulo [REPITE @@costo_lineal@@].')
R(5, 3636, 'dato', 'baja', None, '# La trampa de R no existe aqui porque el periodo es un argumento explicito,', 'hyndman2026forecast',
  'Comentario del bloque Python: en el código del capítulo m es un argumento explícito (comprobado: da 2.4935 con m = 12 y 3.2153 con m = 1). Propia (comprobada por ejecución).')

# ---------------------------------------------------------------- M6 · Partición temporal y fuga de información
R(6, 3659, 'regla', 'alta', 'kfold_miente', 'miente sobre una serie de tiempo —no siempre lo hace—', 'falta-obra: obra sobre la validez de la validación cruzada estándar con modelos autorregresivos',
  '[NO HALLADO] La tesis del módulo (la validación cruzada aleatoria miente solo cuando el modelo interpola en el tiempo) no está en ninguna fuente leída: FPP3 §5.10 no trata la validación cruzada aleatoria (' + F + ':931-1010), y el registro del capítulo 2 ya marcó con matiz la frase gemela [= c2-m9-12]. Falta en la biblioteca una obra que la sostenga (sobre la validez de la validación cruzada con modelos autorregresivos). Es lo que el estudiante aplicaría para decidir cuándo usar k-fold.')
R(6, 3665, 'regla', 'alta', None, 'La partición mínima honesta es la temporal: entrenamiento $y_1,\\dots,y_T$, prueba', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':696, :694) separa entrenamiento y prueba y §5.10 (:933) exige que el entrenamiento solo contenga observaciones anteriores a la de prueba.')
R(6, 3668, 'atribucion', 'alta', 'silabo_cv', 'y por qué ese reparto es el que menciona el syllabus del curso como', 'falta-obra: syllabus 20948 (institucional, fuera de bibliografia/)',
  'Respaldada en el ' + SIL + ': Módulo IV, «Conexión con ciencia de datos» (texto extraído, l. 106) contrapone la validación de origen móvil a la validación cruzada estándar «que mezcla pasado y futuro»; semana 15 (l. 222) «por qué la validación cruzada aleatoria no es válida en series de tiempo». [NO COMPROBABLE] desde bibliografia/ (el sílabo no es obra de la biblioteca): se leyó el .docx. El capítulo dice «k pliegues al azar»; el sílabo, «estándar/aleatoria».')
R(6, 3673, 'definicion', 'alta', 'def_fuga', 'Hay fuga de información (data leakage) cuando el', 'hyndman2021forecasting; falta-obra: obra de ciencia de datos que defina la fuga de información (data leakage)',
  '[NO HALLADO] Ni FPP3, ni Cryer, ni Shumway, ni Hamilton, ni Hyndman y Khandakar usan «fuga»/«data leakage» (0 coincidencias en la caché). La idea sí está en FPP3 §5.10 (' + F + ':933): no se pueden usar observaciones futuras al construir el pronóstico. Definición presentada sin obra.')
R(6, 3675, 'regla', 'media', None, 'predicción. En series de tiempo la forma más habitual es la fuga temporal: usar, directa o', 'falta-obra: obra de ciencia de datos que defina la fuga de información (data leakage)',
  '[NO HALLADO] «La forma más habitual» (frecuencia) sin fuente. Ver @@def_fuga@@.')
R(6, 3681, 'atribucion', 'alta', 'manual', 'La afirmación de manual es que la validación cruzada aleatoria «sobrestima el desempeño» en series de tiempo.', 'hyndman2021forecasting; falta-obra: syllabus 20948 (institucional, fuera de bibliografia/)',
  '[NO HALLADO] como «manual»: ninguna obra de la biblioteca ni FPP3 afirma que la validación cruzada aleatoria «sobrestima el desempeño» (FPP3 §5.10 no la menciona). Sí lo dice el ' + SIL + ' (Módulo IV, «Conexión con ciencia de datos»: la validación cruzada estándar «sobrestima el desempeño del modelo»): la «afirmación de manual» es la del sílabo del propio curso, y el capítulo la refuta a continuación (l. 3715) y en la autoevaluación (retro «siempre»). [TENSIÓN con el sílabo] [= c2-m9-12]')
R(6, 3715, 'resultado', 'alta', None, 'El patrón es nítido y no es el del eslogan.', 'falta-obra: obra sobre la validez de la validación cruzada estándar con modelos autorregresivos',
  'Resultado de cinco montajes de R (cifras propias): el optimismo del k-fold es positivo en cuatro de los cinco (+40.0, +58.0, +37.0, +99.0 %) y negativo en la regresión sobre rezagos (−21.8 %). La explicación general (interpolar frente a rezagos) es [NO HALLADO] (ver @@kfold_miente@@). [TENSIÓN interna] la autoevaluación dice «solo tres de los cinco montajes muestran optimismo» (@@quiz_tres_de_cinco@@).')
R(6, 3719, 'resultado', 'alta', None, 'ya contienen a los vecinos, así que el reparto aleatorio no regala nada nuevo.', 'falta-obra: obra sobre la validez de la validación cruzada estándar con modelos autorregresivos',
  '[NO HALLADO] Explicación del capítulo sin obra: con rezagos como predictores el reparto aleatorio no filtra información. Ver @@kfold_miente@@. [REPITE @@kfold_miente@@]')
R(6, 3725, 'resultado', 'media', None, 'un polinomio es fácil y extrapolarlo es catastrófico', 'falta-obra: ninguna necesaria; declarar propia',
  'Generalización del capítulo a partir del caso del polinomio de grado 8 (R: 0.1351 frente a 12.8984). Sin fuente leída. Propia.')
R(6, 3731, 'regla', 'alta', 'otra_fuga', 'Es más sutil y mucho más común.', 'hyndman2021forecasting; hyndman2008automatic',
  '[PARCIAL] FPP3 §5.8 (' + F + ':694-696) y Hyndman y Khandakar (2008, ' + HK + 'p0007.txt:46-49, p0008.txt:1-6) respaldan que el error de elegir sobre el mismo conjunto de reserva no es un error fuera de muestra; «mucho más común» [NO HALLADO].')
R(6, 3733, 'dato', 'baja', None, 'Con los $36$ modelos SARIMA de la rejilla del Capítulo 5, todos con', 'falta-obra: ninguna necesaria; declarar propia',
  'La rejilla de 36 modelos viene del capítulo 5 [= c5-m6-06] (cifras de R; el AICc solo compara dentro del mismo d y D).')
R(6, 3750, 'resultado', 'media', None, 'el que no estima ningún parámetro', 'falta-obra: ninguna necesaria; declarar propia',
  'Cifras de R. «El que no estima ningún parámetro» describe el SARIMA(0,1,0)(0,1,0)_12 (no estima coeficientes, sí σ²); «acertó de casualidad» es interpretación del capítulo.')
R(6, 3753, 'regla', 'media', None, 'Elegir con un criterio que no mira la prueba fue, además de honesto, más', 'hyndman2008automatic',
  '[PARCIAL] Hyndman y Khandakar (2008, ' + HK + 'p0008.txt:1-6, impr. 8) dicen que, con pocos errores fuera de muestra, un método penalizado dentro de muestra suele ser mejor; la generalización a partir de un caso (36 modelos, un tramo) es del capítulo.')
R(6, 3757, 'regla', 'alta', 'tres_conjuntos', 'La solución estándar son tres conjuntos, no dos. Entrenamiento para estimar los', 'hyndman2021forecasting; falta-obra: obra que enseñe la partición en entrenamiento, validación y prueba',
  '[NO HALLADO] «Estándar» sin obra. [TENSIÓN suave] FPP3 §5.8 (' + F + ':696) presenta como práctica común separar en dos porciones (entrenamiento y prueba) y §5.10 (:988) usa la validación cruzada para elegir; no habla de un tercer conjunto.')
R(6, 3804, 'resultado', 'alta', 'sklearn_ts', '# TimeSeriesSplit si respeta el orden, pero su ventana de prueba crece de', 'falta-obra: documentación de scikit-learn (sin obra en la biblioteca)',
  '[ERROR] Comprobado con scikit-learn 1.7.2 (diag/fuentes_comprobaciones_sklearn.out): en TimeSeriesSplit crece la ventana de ENTRENAMIENTO (expansiva); el tamaño de la prueba es fijo (n/(n_splits + 1) por defecto, 24 con n = 144) y se fija con test_size, de modo que sí permite fijar el horizonte h = 12. Se repite en la autoevaluación (@@quiz_tss@@). Aviso sobre una biblioteca sin documentación en la biblioteca del curso.')
R(6, 3837, 'dato', 'baja', None, '# Polinomio de grado 8 en t, centrado y escalado como hace poly() de R', 'rcoreteam2026r',
  '[CON-MATIZ] ?poly (ejecutada) devuelve polinomios ortogonales; potencias centradas y escaladas son otra base del mismo espacio (correlación máxima entre columnas 0.92 frente a 2e-16: diag/fuentes_comprobaciones_r.out). Las predicciones por mínimos cuadrados coinciden; la descripción «como hace poly()» no es exacta.')
R(6, 3847, 'resultado', 'baja', None, '# el numero que promete el k-fold aleatorio depende de la semilla, y el', 'falta-obra: ninguna necesaria; declarar propia',
  'Comentario del bloque Python (0.2186 frente a 0.1351 de R con otro reparto de pliegues; el bloque final 12.8984 coincide). Propia; cifras de R.')

# ---------------------------------------------------------------- M7 · Validación de origen móvil
R(7, 3872, 'resultado', 'media', None, 'Una partición única produce un número con una varianza enorme.', 'hyndman2008automatic; hyndman2021forecasting',
  '[PARCIAL] Hyndman y Khandakar (2008, ' + HK + 'p0008.txt:1-6, impr. 8): suele haber muy pocos errores fuera de muestra para concluir con fiabilidad; FPP3 §5.10 (' + F + ':933-935) generaliza el conjunto de prueba a una serie de ellos. «Varianza enorme» es el juicio del capítulo (los once cortes del M1 la muestran con cifras de R).')
R(7, 3876, 'atribucion', 'alta', 'rolling', 'y es lo que el syllabus del curso contrapone a la validación cruzada estándar.', 'hyndman2021forecasting; falta-obra: syllabus 20948 (institucional, fuera de bibliografia/); falta-obra: obra que defina la evaluación con origen móvil (rolling origin)',
  'Respaldada: FPP3 §5.10 (' + F + ':939) nombra el procedimiento «evaluación sobre un origen de pronóstico móvil» y «validación cruzada de series de tiempo»; y el ' + SIL + ' (Módulo IV y semana 15) lo contrapone a la validación cruzada estándar. [NO HALLADO] una obra que atribuya el término (FPP3 lo describe sin atribuir). [= c2-m9-12] [= c3-m10-33]')
R(7, 3883, 'definicion', 'alta', None, 'se ajusta el modelo con $y_{a},\\dots,y_{T}$;', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.10 (' + F + ':933-941, :945) describe el procedimiento (entrenamientos que crecen, errores a varios pasos); la forma general con primer origen T0 y ventana a es del capítulo.')
R(7, 3888, 'definicion', 'media', 'ventana', 'Con $a = T - w + 1$ es deslizante (sliding, o', 'hyndman2021forecasting; hyndman2026forecast',
  '[CON-MATIZ] FPP3 §5.10 solo trata el entrenamiento que crece (stretch_tsibble, ' + F + ':945; ejercicio con «stretching data window»: web/hyndman2021forecasting/exponential-smoothing.txt:767); la ventana deslizante de tamaño fijo no aparece en FPP3 [NO HALLADO]. La ayuda de tsCV (ejecutada) sí ofrece el argumento window para una ventana móvil. FPP3 llama «rolling forecasting origin» al origen que avanza, no a la ventana fija.')
R(7, 3894, 'regla', 'alta', None, 'serie y luego producir pronósticos desde cada origen es fuga de información del Módulo 6', 'hyndman2021forecasting',
  'Respaldada en lo esencial: FPP3 §5.10 (' + F + ':933) exige que el entrenamiento solo tenga observaciones anteriores, y §5.3 (:250) y §5.10 (:986) explican que un modelo ajustado a toda la muestra no produce pronósticos verdaderos.')
R(7, 3920, 'regla', 'media', None, 'La ventana deslizante olvida el pasado lejano. Eso es una ventaja si la serie cambió de régimen y un', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Ventaja de la ventana deslizante ante cambios de régimen: sin fuente leída. Ver @@ventana@@.')
R(7, 3937, 'resultado', 'media', None, 'para acertar el mes que viene basta con el pasado reciente', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Explicación causal (h = 1 frente a h = 12 y seis ciclos anuales en 72 meses) del capítulo; las cifras de las dos ventanas salen de R.')
R(7, 3944, 'resultado', 'media', None, 'porque su error no depende de lo lejos que mire.', 'hyndman2021forecasting',
  'Respaldada en parte: FPP3 Tabla 5.2 (' + F + ':455-460) da la desviación del naïve estacional σ̂√(k+1), constante dentro del primer año (k = parte entera de (h − 1)/m), y §5.10 (:994-996) muestra que el error crece con el horizonte. Cifras de R (41.74 a 42.65).')
R(7, 3999, 'regla', 'media', None, 'una cobertura que falla solo en el nivel estrecho no se arregla tocando el intervalo', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Regla del ciclo («cobertura que falla solo en el nivel estrecho → volver al modelo») sin fuente. Ver @@sesgo_cobertura@@.')
R(7, 4003, 'regla', 'alta', 'etapa1_metrica', 'El MASE por defecto; RMSE o MAE si el costo del error lo justifica; MAPE solo si la serie está lejos del cero.', 'hyndman2021forecasting',
  '[PARCIAL] [REPITE @@mase_defecto@@] [REPITE @@costo_lineal@@] [REPITE @@mape_mas_usado@@]. Vuelve en el M12 (@@exigencia_metrica@@).')
R(7, 4007, 'regla', 'alta', 'etapa1_costo', 'Si un error del doble de tamaño hace el doble de daño, MAE; si hace más del doble, RMSE.', 'falta-obra: obra sobre la función de pérdida y la elección de la medida de error',
  '[NO HALLADO] [REPITE @@costo_lineal@@]')
R(7, 4011, 'regla', 'media', None, 'Si acabas eligiendo la métrica con la que gana tu modelo, todo lo demás sobra: es la versión pequeña de la fuga del Módulo 6.', 'falta-obra: ninguna necesaria; declarar propia',
  '[REPITE @@metrica_ex_ante@@] [NO HALLADO]')
R(7, 4017, 'regla', 'media', None, 'naïve estacional si hay estación, naïve si la serie se parece a una caminata', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.2 (' + F + ':147-157) recomienda el naïve para series económicas y financieras (óptimo bajo caminata aleatoria, :153) y el estacional para series muy estacionales; §5.8 (:761-763) escala el MASE con uno u otro. [REPITE @@honesta@@]')
R(7, 4021, 'dato', 'media', 'no_estima_naive', 'Cuestan una línea y no estiman nada.', 'hyndman2026forecast; hyndman2021forecasting',
  'Los nombres snaive(), naive(), rwf() y meanf() existen (web/hyndman2026forecast/naive.txt:7-9, 28-61; ?meanf ejecutada). [CON-MATIZ] rwf con deriva y meanf estiman un parámetro (' + NV + ':127-128; FPP3 ' + F + ':250). [REPITE @@sin_parametros@@]')
R(7, 4025, 'regla', 'media', None, 'o acepta la referencia como respuesta, que en la TRM es lo correcto', 'hyndman2021forecasting',
  'Respaldada en lo general: FPP3 §5.2 (' + F + ':242-243, :153): si el método nuevo no mejora a los simples no vale la pena, y el naïve es óptimo bajo caminata aleatoria. «En la TRM es lo correcto» [= c4-m10-114] (propia, de R).')
R(7, 4035, 'dato', 'media', None, 'comprobando que initial empieza donde crees', 'hyndman2026forecast',
  'Respaldada por ejecución: tsCV(initial = 72) empieza en el origen 73 y window = 72 en el 72 (diag/fuentes_comprobaciones_r.out). La ayuda de tsCV (ejecutada) solo define initial como el periodo inicial sin validación cruzada y window como la longitud de la ventana móvil.')
R(7, 4039, 'regla', 'baja', None, 'un ajuste con veinte observaciones efectivas contamina el promedio', 'hyndman2021forecasting',
  'Respaldada en lo general: FPP3 §5.10 (' + F + ':933) no usa como prueba las primeras observaciones porque con poco entrenamiento no hay un pronóstico fiable.')
R(7, 4049, 'regla', 'media', None, 'Declara siempre si el promedio es sobre todos los errores o sobre los RMSE de cada origen: no dan lo mismo.', 'falta-obra: ninguna necesaria; declarar propia',
  'Regla propia (ver @@jensen@@). Cifras de R (18.92 y 16.81).')
R(7, 4053, 'regla', 'alta', 'sesgo_cobertura', 'hay sesgo y el problema está en el modelo, no en el intervalo', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Ninguna fuente leída da esa regla de diagnóstico (80 % falla y 95 % no → sesgo). [CON-MATIZ] El caso del naïve estacional (M9) la ilustra con cifras de R (sesgo relativo 0.909), pero un 80 % que falla con un 95 % correcto también puede venir de colas distintas de las normales [= c4-m9-25].')
R(7, 4063, 'regla', 'alta', 'dm_h_bartlett', 'vigilando que no avise de varianza negativa', 'hyndman2026forecast',
  'Respaldada por ejecución (ayuda y código de forecast::dm.test): con h > 1 y varianza de largo plazo no positiva avisa («la varianza es negativa; pruebe varestimator = bartlett») y continúa con h = 1; el estimador de Bartlett «asegura una estimación positiva» según la ayuda. Ver @@dm_aviso@@.')
R(7, 4067, 'regla', 'media', 'elige_costo', 'elige por costo, simplicidad e interpretabilidad', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] Criterio de decisión del capítulo sin fuente leída.')
R(7, 4073, 'resultado', 'alta', None, 'Su matriz de errores es', 'hyndman2026forecast',
  'Respaldada por ejecución: ?tsCV (ejecutada) devuelve una matriz con la columna h = errores a horizonte h y avisa de que los primeros errores pueden faltar; no documenta el desbalance de las últimas filas. [TENSIÓN interna] la prosa dice 71 errores en h = 1 y 60 en h = 12; la salida del bloque R de abajo (colSums) da 72 y 61.')
R(7, 4077, 'resultado', 'alta', None, 'igual: initial = 72 hace que el primer origen sea el $73$, mientras que', 'hyndman2026forecast',
  'Respaldada por ejecución (diag/fuentes_comprobaciones_r.out): primer origen 73 con initial = 72 y 72 con window = 72. La ayuda de tsCV no lo dice; es comportamiento.')
R(7, 4086, 'resultado', 'media', 'jensen', 'desigualdad de Jensen —la raíz es cóncava—', 'falta-obra: ninguna necesaria; declarar propia',
  'La desigualdad de Jensen no aparece en ninguna fuente leída (0 coincidencias en la caché); es un hecho matemático que se declara propio. Remite al capítulo 5 [= c5-m11-05].')
R(7, 4143, 'dato', 'baja', None, '# No hay equivalente de tsCV: el bucle se escribe a mano, y eso es bueno', 'falta-obra: documentación de statsmodels (sin obra en la biblioteca)',
  'Comprobado en el código de statsmodels 0.14.6 (diag/fuentes_comprobaciones_statsmodels.out): sin TimeSeriesSplit ni validación de origen móvil. Propia (comprobada por ejecución). [REPITE @@sm_ref@@]')
