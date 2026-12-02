# Filas del pie, los metadatos del JS y los módulos 1 a 3. (Se ejecuta desde fuentes_construye.py.)
# ---------------------------------------------------------------- M0 · pie, metadatos y comentarios del JS
R(0, 2696, 'atribucion', 'media', None, 'Hyndman, R.J., & Athanasopoulos, G. (2021).', 'hyndman2021forecasting',
  'Respaldada la ficha: metadatos ✓ (referencias.json: 3.ª ed., OTexts, 2021). Es la obra de la que más se lee aquí (§5.2-5.10, §9.1, §9.5-9.6) y la que respalda las Lecturas (con un error de sección: @@lec_fpp3_58@@). El pie está tecleado a mano: el capítulo no tiene los marcadores PIE-REFERENCIAS ni data-afirma. [REPITE c5-m0-01] [= c5-m0-01]')
R(0, 2702, 'atribucion', 'media', None, 'Shumway, R.H., & Stoffer, D.S. (2017).', 'shumway2017time; shumway2011time',
  'Metadatos ✓ (shumway2017time, 4.ª ed., Springer). [EJEMPLAR] la caché es la 3.ª ed. (shumway2011time), parcial: trae §3.5 «Forecasting» (' + SS + 'p0121.txt:40, impr. 108) y §3.7 (p0154-p0156, impr. 141-143); ninguna cita a la 4.ª se puede contrastar aquí. Solo se la remite en las Lecturas (@@lec_ss@@). [REPITE c5-m0-02]')
R(0, 2707, 'atribucion', 'media', None, 'Box, G.E.P., Jenkins, G.M., Reinsel, G.C., & Ljung, G.M. (2015).', 'box2016time',
  'Metadatos ✓ (box2016time, 5.ª ed., Wiley, 2015: año fijado en el Checkpoint 0). [NO COMPROBABLE] sin texto en caché; ninguna afirmación del capítulo 6 la cita (no figura en las Lecturas): solo el pie. [REPITE c5-m0-03]')
R(0, 2712, 'atribucion', 'baja', None, 'Brockwell, P.J., & Davis, R.A. (2016).', 'brockwell2016introduction',
  'Metadatos ✓ (3.ª ed., Springer, 2016). [NO COMPROBABLE] sin texto en caché y sin cita en el capítulo: solo el pie (ni siquiera está en las Lecturas). [REPITE c5-m0-04]')
R(0, 5453, 'atribucion', 'baja', None, '"fuente":"Box, Jenkins & Reinsel (datasets de R)"', 'rcoreteam2026r; box1994time',
  'JSON de datos (SERIES_CAP6.airpassengers.fuente). Respaldada: ?AirPassengers cita a Box, Jenkins y Reinsel (1994), 3.ª ed., Prentice Hall (web/rcoreteam2026r/AirPassengers.txt:18-20); box1994time está en la biblioteca sin texto. [= c4-m0-08]')
R(0, 5453, 'atribucion', 'media', None, '"fuente":"Cobb (1978) (datasets de R)"', 'rcoreteam2026r; cobb1978problem',
  'JSON de datos (SERIES_CAP6.nilo.fuente). [CON-MATIZ] ?Nile da como fuente de la serie a Durbin y Koopman (2001) (web/rcoreteam2026r/Nile.txt:19-20) y cita a Cobb (1978, tabla 1, p. 249) solo para el «cambio aparente cerca de 1898» (Nile.txt:5-7 y 31-33). Cobb sin texto en caché [NO COMPROBABLE]. Durbin y Koopman (2001) no está en la biblioteca (falta-obra). [= c4-m0-05]')
R(0, 5453, 'atribucion', 'baja', None, '"fuente":"Scripps / Keeling (datasets de R)"', 'rcoreteam2026r',
  'JSON de datos (SERIES_CAP6.co2.fuente). Respaldada: ?co2 da como fuente a Keeling y Whorf, Scripps Institution of Oceanography (web/rcoreteam2026r/co2.txt:23-29) y avisa de que los datos pueden diferir de los publicados hoy (co2.txt:31-33).')
R(0, 5453, 'atribucion', 'baja', None, '"fuente":"datasets de R"', 'rcoreteam2026r; falta-obra: Brockwell y Davis (1991), Time Series: Theory and Methods (fuente de ?USAccDeaths)',
  'JSON de datos (SERIES_CAP6.usaccdeaths.fuente). ?USAccDeaths cita a Brockwell y Davis (1991), 2.ª ed., Springer (web/rcoreteam2026r/USAccDeaths.txt:15-17); esa obra no está en la biblioteca y el JSON no la nombra. [PARCIAL] [= c4-m8-09 (misma obra para ?lynx)]')
R(0, 5453, 'dato', 'alta', None, 'Superintendencia Financiera de Colombia vía datos.gov.co (consulta: 2026-07-26)', 'falta-obra: TRM de datos.gov.co (conjunto 32sa-8pi3)',
  'JSON de datos (SERIES_CAP6.trm.fuente). [NO COMPROBABLE] No está en la biblioteca ni en instantaneas.yml. [= c4-m0-07] [REPITE c5-m0-10]. La fecha de consulta (2026-07-26) es la del capítulo 4 y no la del 5 (2026-07-24); el CSV del repo (precalculo/trm_mensual_2015-01_2026-06.csv) tiene 138 meses, hasta 2026-06.')
R(0, 5452, 'dato', 'baja', None, 'métricas implementadas a mano y verificadas contra forecast::accuracy', 'falta-obra: ninguna necesaria; declarar propia',
  'JSON de datos (DATOS_CAP6.descripcion, escrito por precalculo/genera_cap6.R el 2026-09-22). Afirmación sobre el propio generador: se comprueba contra precalculo/genera_cap6.R (bloque verificacion_metricas), no contra una obra. Propia.')
R(0, 5452, 'resultado', 'media', 'json_kfold', '"nota":"El optimismo del k-fold aleatorio NO es automático', 'falta-obra: obra sobre la validez de la validación cruzada estándar con modelos autorregresivos',
  'JSON de datos (DATOS_CAP6.fuga.cv.nota; no se ve en pantalla). Es la tesis del M6 (@@kfold_miente@@): [NO HALLADO] en ninguna fuente leída. [REPITE @@kfold_miente@@]')
R(0, 5452, 'regla', 'baja', None, 'Los 36 modelos comparten d = 1 y D = 1: el AICc solo es comparable dentro del mismo orden de diferenciación.', 'hyndman2021forecasting',
  'JSON de datos (DATOS_CAP6.fuga.seleccion.nota). Respaldada: FPP3 §9.6 (' + A + ':404) dice que el AICc no guía la elección de d porque la diferenciación cambia los datos sobre los que se calcula la verosimilitud. [= c3-m8-07] [= c4-m6-06]')
R(0, 6240, 'atribucion', 'baja', None, 'Generador congruencial mulberry32 + Box-Muller', 'falta-obra: transformación de Box–Muller y generador mulberry32 (obras no identificadas)',
  'Comentario del JS del simulador (no se ve en pantalla). Dos epónimos de algoritmos sin cita ni obra; ninguna fuente en disco los trata. [NO HALLADO] Detalle de implementación: se declara propia o se quita el nombre. [= c5-m0-11]')
R(0, 6556, 'atribucion', 'baja', None, 'Coeficiente de variación de Guerrero (1993)', 'guerrero1993timeseries; hyndman2026forecast',
  'Comentario del JS (no se ve en pantalla). ?BoxCox.lambda (ejecutada; web/hyndman2026forecast/BoxCox.lambda.txt) dice que con method = «guerrero» el λ minimiza el coeficiente de variación de las subseries: respalda la descripción. El artículo de 1993 está en la biblioteca sin texto [NO COMPROBABLE]; «coincide en 1e-14» es del propio material. [= c5-m0-13] [= c2-m8-04]')

# ---------------------------------------------------------------- M1 · Residual no es error de pronóstico
R(1, 2753, 'resultado', 'media', None, '$\\sigma_h^2 = \\sigma^2\\sum_{j<h}\\psi_j^2$', 'cryer2008time; hyndman2021forecasting',
  'Respaldada: la varianza del error de pronóstico a h pasos de un ARIMA es σ² por la suma de los h primeros ψ² (Cryer §9.4, ' + CR + 'p0214.txt:11-16, impr. 204). Remite al capítulo 4 y al 5. [= c3-m4-12] [= c4-m9-11]')
R(1, 2761, 'definicion', 'alta', 'def_residual', 'El residual (residual) en el instante $t \\le T$ es', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.3 (' + F + ':250-256) define el residual como observado menos ajustado de un paso y avisa de que los valores ajustados no son pronósticos verdaderos si los parámetros se estiman con toda la muestra; §5.8 (' + F + ':739) los distingue del error de pronóstico en dos puntos (se calculan sobre el entrenamiento y son de un paso). [CON-MATIZ] FPP3 llama «de innovación» al residual en la escala transformada (:254-256); el capítulo lo usa en la escala original.')
R(1, 2767, 'definicion', 'alta', 'def_error', 'no participó ni en la estimación de los coeficientes ni en la elección del', 'hyndman2021forecasting; hyndman2008automatic',
  'FPP3 §5.8 (' + F + ':737, :694-696): el error de pronóstico es observado menos pronosticado sobre datos que no se usaron para ajustar el modelo. [PARCIAL] «ni en la elección del modelo» añade un requisito que FPP3 no dice en ese punto; lo respalda Hyndman y Khandakar (2008, ' + HK + 'p0007.txt:46-49, p0008.txt:1-6, impr. 7-8): los errores de un conjunto de reserva solo sirven para elegir modelo si no salen de los datos de estimación.')
R(1, 2773, 'regla', 'alta', None, 'pronóstico mide lo bien que anticipa datos que no vio', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':700-704): un modelo que ajusta bien el entrenamiento no necesariamente pronostica bien, un ajuste perfecto se obtiene con parámetros suficientes y el sobreajuste es tan malo como no ver un patrón; y :694 (el tamaño de los residuales no indica el error de pronóstico).')
R(1, 2778, 'regla', 'alta', 'acc_training', 'devuelve una única fila Training set: son residuales.', 'hyndman2026forecast',
  'Respaldada por ejecución (' + EXEC + '): accuracy(fit) sin conjunto de prueba devuelve una sola fila «Training set», calculada con las diferencias entre observado y ajustado; con prueba, dos filas (Training y Test). La ayuda de accuracy.forecast dice lo mismo (sin x, solo medidas del entrenamiento). FPP3 §5.10 (' + F + ':986) llama «residuales» a esa exactitud.')
R(1, 2781, 'regla', 'alta', None, 'error más común de los informes de pronóstico, y no produce ningún mensaje de aviso.', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] «el error más común» es una afirmación de frecuencia sin fuente (FPP3 §5.8, ' + F + ':694, solo dice que el tamaño de los residuales no es fiable). «No produce ningún mensaje de aviso» sí se comprobó ejecutando accuracy(fit): no avisa.')
R(1, 2807, 'resultado', 'media', None, 'el error de pronóstico es una variable aleatoria y con doce observaciones su varianza es enorme.', 'hyndman2008automatic',
  '[PARCIAL] Hyndman y Khandakar (2008, ' + HK + 'p0008.txt:1-6, impr. 8) dicen que suele haber muy pocos errores fuera de muestra para concluir con fiabilidad; la «varianza enorme» con doce observaciones es el comentario del capítulo sobre sus cifras (R).')
R(1, 2815, 'regla', 'alta', 'resid_diag', 'está autocorrelacionado, el modelo dejó estructura sin capturar', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.4 (' + F + ':290-296): residuales de innovación correlacionados dejan información sin usar; y comprobar esas propiedades «no es una buena forma de elegir» un método (:295). [= c3-m8-34] [= c4-m2-21]')
R(1, 2816, 'historica', 'baja', None, 'Es lo que hicieron los Capítulos 3, 4 y 5 con Ljung–Box y los', 'falta-obra: ninguna necesaria; declarar propia',
  'Remisión a los capítulos anteriores (propia). Ljung–Box: FPP3 §5.4 (' + F + ':357-363; ℓ = 2m con tope T/5). [= c3-m8-08] [= c5-m4-24]')
R(1, 2825, 'regla', 'media', None, '¿El modelo capturó la estructura?ResidualesLjung–Box, ACF de residuales, Shapiro', 'hyndman2021forecasting; rcoreteam2026r',
  'Respaldada: Ljung–Box como prueba de grupo, FPP3 §5.4 (' + F + ':357-363); Shapiro–Wilk en R (web/rcoreteam2026r/shapiro.test.txt). [= c3-m9-14] [= c2-m3-17]')
R(1, 2826, 'regla', 'media', None, '¿Es el modelo más simple que la captura?Verosimilitud penalizadaAICc, BIC (con el mismo $d$ y $D$)', 'hyndman2021forecasting; shumway2011time',
  'Respaldada: criterios de información comparables solo con los mismos datos (FPP3 §9.6, ' + A + ':404; §9.10 ' + A + ':887); Shumway §2.2 (' + SS + 'p0065.txt:26-53, impr. 52) define el AIC. «Más simple que la captura» es la lectura parsimoniosa del capítulo. [= c4-m6-06] [= c3-m8-07]')
R(1, 2827, 'regla', 'alta', None, '¿Va a pronosticar bien?Errores de pronósticoOrigen móvil (Módulo 7)', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.10 (' + F + ':988) propone elegir el modelo con el menor RMSE de la validación cruzada de series de tiempo, y §9.10 (' + A + ':891) la usa para comparar ARIMA y ETS.')
R(1, 2828, 'regla', 'media', None, '¿Es fiable su intervalo?Errores de pronóstico y bandasCobertura y Winkler (Módulo 9)', 'hyndman2021forecasting',
  '[PARCIAL] El puntaje de Winkler está en FPP3 §5.9 (' + F + ':874-880). «Cobertura» empírica como criterio de fiabilidad no se define en ninguna fuente leída (FPP3 solo dice qué proporción cabe esperar bajo un cuantil, ' + F + ':857): ver @@cobertura_def@@.')
R(1, 2833, 'regla', 'media', None, 'Las tres primeras preguntas no implican la tercera.', 'hyndman2021forecasting',
  'Respaldada en lo esencial: FPP3 §5.4 (' + F + ':295) advierte de que varios métodos pueden cumplir las propiedades de los residuales y aun así mejorarse, y que no sirve para elegir.')
R(1, 2833, 'dato', 'media', None, 'En el Capítulo 5 el airline pasaba Ljung–Box y era', 'falta-obra: ninguna necesaria; declarar propia',
  'Cifras de R registradas en el capítulo 5: el airline cuarto en la partición de 24 meses [= c5-m11-04] y Ljung–Box con 24 rezagos p = 0.233 [= c5-m1-02]; el mínimo de AICc de su familia [= c5-m6-06].')
R(1, 2893, 'dato', 'baja', None, 'Los 13 primeros (d + D*m) son el arranque del filtro, no residuales', 'falta-obra: ninguna necesaria; declarar propia',
  'Comentario del bloque Python. Comprobado ejecutando (diag/fuentes_comprobaciones_r.out): residuals(fit) de R devuelve los 144 valores sin NA, el RMSE de accuracy() los promedia todos (10.1550) y sin los 13 primeros da 10.6455. La naturaleza de esos 13 («arranque del filtro») es del propio material; statsmodels aparte [= c5-m6-12].')
R(1, 2909, 'dato', 'baja', None, 'accuracy() de R promedia los 144, incluidos los 13', 'hyndman2026forecast',
  'Respaldada por ejecución (diag/fuentes_comprobaciones_r.out: 144 residuales, RMSE 10.1550; sin los 13 primeros 10.6455). La ayuda no habla del arranque del filtro.')
R(1, 2929, 'resultado', 'alta', 'clasico', 'Un resultado clásico da', 'cryer2008time; falta-obra: obra de regresión (esperanza de la suma de cuadrados residual)',
  '[NO HALLADO] como tal: «resultado clásico» sin obra (atribución de estatus). Cryer §3.5 (' + CR + 'p0054.txt:8-16, impr. 44) define el error típico residual con n − p grados de libertad (lo respalda el final de la frase, @@insesgada@@), pero la identidad E[Σε̂²/n] = σ²(1 − k/n) no está en ninguna fuente leída.')
R(1, 2931, 'resultado', 'media', 'insesgada', 'Por eso la estimación insesgada divide por $n-k$ y no por $n$.', 'cryer2008time',
  'Respaldada: Cryer (' + CR + 'p0054.txt:8-16, impr. 44, ec. 3.5.1) divide la suma de cuadrados residual entre n − p (grados de libertad de s).')
R(1, 2934, 'resultado', 'alta', 'k_n', '\\sigma^2\\left(1 + \\tfrac{k}{n}\\right)', 'cryer2008time',
  '[CON-MATIZ] Cryer §9.4 (' + CR + 'p0213.txt:43-47 y p0214.txt:1-5, impr. 203-204): con parámetros de regresión estimados la varianza correcta del error de pronóstico es γ0[1 + 1/n + c(n,l)], con c ≈ 2/n para la tendencia coseno de periodo 12 (total 1 + 3/n, que coincide con 1 + k/n con k = 3) y c ≈ 3/n para la tendencia lineal (1 + 4/n, no 1 + 2/n): depende del diseño y del plazo; y lo da como aproximación de muestras grandes. El capítulo la presenta general («bajo los supuestos habituales»). La parte de «supuestos habituales» sin obra [NO HALLADO].')
R(1, 2939, 'dato', 'media', 'razon15', 'Con $k = 20$ y $n = 60$ vale $1.5$.', 'falta-obra: ninguna necesaria; la cifra sale de R',
  '[ERROR] [SIN GENERADOR] Cifra tecleada a mano (norma 1): (1 + k/n)/(1 − k/n) con k = 20 y n = 60 vale 2.0000, no 1.5 (comprobado: diag/fuentes_comprobaciones_r.out). El 1.028 de k = 2, n = 144 sí cuadra (1.0282). Ningún generador la produce.')
R(1, 2942, 'dato', 'media', None, 'En AirPassengers la razón medida es $1.86$, muy por encima del $1.03$ que', 'falta-obra: ninguna necesaria; la cifra sale de R',
  'La razón 1.86 es de RMSE (18.92/10.155); el 1.03 de la fórmula es una razón de cuadrados medios (1.028; su raíz es 1.014): se comparan dos cantidades distintas. Cifras de R; observación, no de fuente.')
R(1, 2947, 'resultado', 'media', None, 'fórmula que cuantifica cuánto solo vale si el modelo es correcto.', 'cryer2008time',
  '[PARCIAL] Cryer (' + CR + 'p0201.txt:11-14, impr. 191) dice que se supone el modelo conocido y que usar parámetros estimados en muestras grandes no altera mucho los resultados; la salvedad «solo vale si el modelo es correcto» es del capítulo.')
R(1, 2953, 'resultado', 'alta', 'aicc_corrige', 'El AICc hace exactamente esta corrección', 'shumway2011time',
  '[PARCIAL] [CON-MATIZ] Shumway §2.2 (' + SS + 'p0065.txt:26-53, impr. 52) define el AIC como log de la varianza de error más (n + 2k)/n y, en nota, como estimador de la discrepancia de Kullback–Leibler; no lo describe como corrección del «optimismo» del error de pronóstico a un paso. «Exactamente» no se sostiene en ninguna fuente leída. Hyndman y Khandakar (2008, ' + HK + 'p0008.txt:1-6) dicen que un criterio penalizado suele ser mejor que los pocos errores fuera de muestra: matiza el «tampoco basta».')
R(1, 2954, 'resultado', 'alta', None, 'es una estimación del optimismo del paso 2 de la derivación', 'shumway2011time',
  '[NO HALLADO] Ninguna fuente leída interpreta el término 2k como estimación del optimismo del error de ajuste; Shumway §2.2 lo introduce como penalización y como estimador de la distancia de Kullback–Leibler (' + SS + 'p0065.txt:26-53). Es la lectura del capítulo. «Deducida bajo el supuesto de que el modelo es correcto y para h = 1»: tampoco consta.')
R(1, 2955, 'regla', 'alta', 'aicc_clase', 'Sirve para ordenar modelos anidados de la misma familia', 'hyndman2021forecasting',
  'Respaldada en lo esencial: FPP3 §9.10 (' + A + ':887) dice que el AICc sirve para elegir entre modelos de la misma clase (ARIMA entre ARIMA, ETS entre ETS) y no entre ETS y ARIMA. [CON-MATIZ] FPP3 dice «misma clase», no «anidados». [= c4-m6-06]')
R(1, 2957, 'regla', 'alta', None, 'comparar un ARIMA con un ETS o con una red neuronal.', 'hyndman2021forecasting',
  'ARIMA frente a ETS: respaldada por FPP3 §9.10 (' + A + ':887-891: no se pueden comparar con AICc; se compara con validación cruzada). «Red neuronal»: [NO HALLADO] FPP3 §12.4 solo usa el AIC para elegir por defecto el número de rezagos p de un AR lineal en NNETAR (web/hyndman2021forecasting/advanced.txt:394); no compara redes con ARIMA o ETS por AICc.')

# ---------------------------------------------------------------- M2 · Los métodos de referencia
R(2, 2975, 'regla', 'alta', 'regla_incomoda', 'regla incómoda: un modelo que no les gana no vale la pena.', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.2 (' + F + ':242) dice que los métodos propios se comparan con los simples para asegurar que los mejoran y que, si no, no vale la pena considerarlos.')
R(2, 2982, 'regla', 'media', 'sin_parametros', 'no tienen parámetros que estimar, se calculan en una línea', 'hyndman2021forecasting; hyndman2026forecast',
  '[CON-MATIZ] FPP3 §5.3 (' + F + ':250) dice que el método de la media y el de la deriva sí tienen un parámetro que se estima con los datos (la media; la deriva); la ayuda de rwf (' + NV + ':127-128) estima c como la media de las diferencias. Solo el naïve y el naïve estacional no estiman nada. Se repite en @@no_estiman@@ y @@no_estima_naive@@.')
R(2, 2989, 'definicion', 'alta', None, '\\hat y_{T+h\\mid T} = \\bar y = \\frac{1}{T}\\sum_{t=1}^{T} y_t.', 'hyndman2021forecasting',
  'Respaldada: método de la media, FPP3 §5.2 (' + F + ':139).')
R(2, 2991, 'definicion', 'alta', None, '\\hat y_{T+h\\mid T} = y_T.', 'hyndman2021forecasting',
  'Respaldada: método naïve, FPP3 §5.2 (' + F + ':147).')
R(2, 2994, 'definicion', 'alta', None, 'y_{T+h-m\\lceil h/m\\rceil}', 'hyndman2021forecasting; hyndman2026forecast',
  'Respaldada: FPP3 §5.2 (' + F + ':157) lo escribe y_{T+h−m(k+1)} con k = parte entera de (h − 1)/m; es equivalente porque ⌈h/m⌉ = k + 1 (la ayuda de rwf, ' + NV + ':136-138, usa la misma forma). Distinta notación, mismo resultado.')
R(2, 2997, 'definicion', 'alta', None, 'y_T + h\\left(\\frac{y_T - y_1}{T-1}\\right)', 'hyndman2021forecasting',
  'Respaldada: método de la deriva, FPP3 §5.2 (' + F + ':167: línea entre la primera y la última observación).')
R(2, 3001, 'resultado', 'alta', 'casos_arima', 'tres de ellos son casos particulares de un ARIMA', 'hyndman2026forecast; hyndman2021forecasting',
  'Respaldada: ayuda de rwf (' + NV + ':129-132): con lag 1 equivale a un ARIMA(0,1,0) con deriva opcional y con lag m a un ARIMA(0,0,0)(0,1,0)_m; FPP3 §9.5 (' + A + ':265-266: caminata aleatoria = ARIMA(0,1,0) sin constante; con deriva, con constante) y §9.1 (' + A + ':79: la serie diferenciada estacionalmente que es ruido blanco da el pronóstico naïve estacional). Comprobado por ejecución: los pronósticos coinciden (diag/fuentes_comprobaciones_r.out).')
R(2, 3002, 'resultado', 'alta', None, 'exactamente un ARIMA$(0,1,0)$; la deriva, un ARIMA$(0,1,0)$ con constante; el naïve estacional, un', 'hyndman2026forecast; hyndman2021forecasting',
  'Ver @@casos_arima@@. [CON-MATIZ] «Exactamente»: los pronósticos puntuales coinciden, pero la ayuda de rwf (' + NV + ':140-143) avisa de que sus errores estándar incluyen la incertidumbre de estimar la deriva, a diferencia de ajustar el ARIMA directamente.')
R(2, 3004, 'resultado', 'alta', None, 'para el naïve todos los $\\psi_j$ valen $1$ y el abanico crece como $\\sigma\\sqrt{h}$', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.5 (' + F + ':455-460, Tabla 5.2: naïve σ̂√h). [= c3-m4-14] [= c4-m9-64] [= c3-m4-32]. [CON-MATIZ] «la misma fórmula del Capítulo 4» solo vale para el naïve y el estacional: la Tabla 5.2 da fórmulas propias para la media σ̂√(1+1/T) y la deriva σ̂√(h(1+h/(T−1))).')
R(2, 3005, 'resultado', 'media', None, 'su intervalo no se ensancha con $h$, porque el método no admite que el nivel pueda cambiar.', 'hyndman2021forecasting; hyndman2026forecast',
  'Lo primero está respaldado: FPP3 Tabla 5.2 (' + F + ':457: media σ̂√(1+1/T), constante en h). [CON-MATIZ] «La media es el único que no encaja»: la ayuda de meanf (ejecutada) la describe como un modelo gaussiano iid, es decir un ARIMA(0,0,0) con media (se estima); la causa («no admite que el nivel cambie») es interpretación del capítulo.')
R(2, 3031, 'resultado', 'baja', None, 'Que la tendencia media continúa, sin estación', 'falta-obra: ninguna necesaria; declarar propia',
  'Columna «Qué supone del futuro» (media, naïve, naïve estacional, deriva): lectura del capítulo; los supuestos de cada método están en FPP3 §5.2 (' + F + ':139-167).')
R(2, 3037, 'resultado', 'baja', None, 'confirma que la estacionalidad es la estructura dominante de AirPassengers', 'falta-obra: ninguna necesaria; declarar propia',
  'Lectura propia de las cifras de R (naïve estacional 76.99 frente a 137.33 del naïve y 219.44 de la media); remite al mapa mes × año y la ACF del capítulo 5.')
R(2, 3043, 'regla', 'alta', 'honesta', 'Comparar un SARIMA contra la media en una serie estacional es hacer trampa: se gana por goleada sin', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.2 (' + F + ':242) pide que el método nuevo mejore a los simples; el naïve estacional se recomienda para datos muy estacionales (:157). Que comparar con la media sea «hacer trampa» es el juicio del capítulo [NO HALLADO].')
R(2, 3044, 'regla', 'alta', None, 'La referencia honesta es la mejor de las triviales para esa serie', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 no dice «la mejor de las triviales»: recomienda el naïve para series económicas y financieras (' + F + ':147) y el estacional para series muy estacionales (:157). [CON-MATIZ] El MASE (§5.8, ' + F + ':761-763) divide por el naïve (no estacional) o el naïve estacional según haya o no estacionalidad, no por «la mejor».')
R(2, 3045, 'regla', 'media', None, 'y es justo la que el MASE del', 'hyndman2021forecasting',
  '[PARCIAL] Ver @@honesta@@. FPP3 §5.8 (' + F + ':761-763): el denominador es el naïve (m = 1) o el naïve estacional, fijado por la estacionalidad, no por cuál rinda mejor.')
R(2, 3075, 'resultado', 'baja', None, 'El naive es un ARIMA(0,1,0) y la deriva, el mismo con constante', 'hyndman2026forecast',
  'Comentario del bloque R. [REPITE @@casos_arima@@]')
R(2, 3094, 'dato', 'baja', 'sm_ref', '# statsmodels no trae los metodos de referencia: son cuatro lineas', 'falta-obra: documentación de statsmodels (sin obra en la biblioteca)',
  'Aviso sobre statsmodels sin documentación en la biblioteca. Comprobado en el código del paquete instalado (0.14.6; diag/fuentes_comprobaciones_statsmodels.out): sin pronosticador «naive» ni MASE. Propia (comprobada por ejecución). [= c5-m2-25]')
R(2, 3119, 'regla', 'baja', 'no_estiman', 'tienen nada que estimar, asi que no hay optimizador que pueda discrepar.', 'hyndman2021forecasting',
  '[CON-MATIZ] La media y la deriva sí estiman un parámetro, pero sin optimizador (forma cerrada), que es lo que importa para la coincidencia R/Python. [REPITE @@sin_parametros@@]')

# ---------------------------------------------------------------- M3 · RMSE y MAE
R(3, 3146, 'definicion', 'alta', None, '\\text{MAE} = \\frac{1}{n}\\sum_{i=1}^{n} |e_i|', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':747), MAE = media de |e| y RMSE = raíz de la media de e².')
R(3, 3150, 'regla', 'alta', None, 'inservibles para comparar entre series distintas: no se puede promediar el RMSE de una serie', 'hyndman2021forecasting',
  'Respaldada: FPP3 §5.8 (' + F + ':745): las medidas basadas solo en e_t dependen de la escala y no sirven para comparar series con unidades distintas.')
R(3, 3156, 'regla', 'media', None, 'La diferencia de fondo no es que el RMSE «castigue más los errores grandes», aunque sea cierto.', 'hyndman2021forecasting',
  '[PARCIAL] FPP3 §5.8 (' + F + ':747) da la diferencia de fondo (mediana frente a media) y dice que el RMSE es más difícil de interpretar; «castiga más los errores grandes» es cierto por construcción, no lo dice ninguna fuente leída.')
R(3, 3160, 'resultado', 'alta', 'argmin', '\\arg\\min_{f}\\ \\mathbb{E}\\left[(Y - f)^2\\right] = \\mathbb{E}[Y]', 'hyndman2021forecasting; cryer2008time; shumway2011time',
  'Respaldada: FPP3 §5.8 (' + F + ':747: minimizar el MAE da la mediana y el RMSE la media); el pronóstico de menor error cuadrático medio es la esperanza condicional (Cryer §9.1, ' + CR + 'p0201.txt:18-24, impr. 191; Shumway §3.5, ' + SS + 'p0121.txt:44-60, impr. 108).')
R(3, 3164, 'resultado', 'alta', None, 'Si se evalúa con RMSE, el mejor pronóstico posible es la media de la distribución predictiva;', 'hyndman2021forecasting; cryer2008time',
  'Respaldada: ver @@argmin@@; y para el MAE, Cryer §9.8 (' + CR + 'p0221.txt:3-12, impr. 211): con una distribución asimétrica un criterio de error absoluto es más apropiado y su pronóstico óptimo es la mediana.')
R(3, 3166, 'resultado', 'media', None, 'En una asimétrica —y toda serie a la que se le aplica un logaritmo tiene predictiva asimétrica al', 'hyndman2021forecasting; cryer2008time',
  'Respaldada: Cryer §9.8 (' + CR + 'p0221.txt:3-9, impr. 211: lognormal asimétrica con cola derecha larga) y FPP3 §5.6 (' + F + ':609-626: la distribución sesgada separa media y mediana). [= c5-m7-15] [= c5-m7-58]')
R(3, 3170, 'resultado', 'alta', None, 'Esto explica el biasadj del Capítulo 5. Al deshacer un logaritmo,', 'hyndman2021forecasting; hyndman2026forecast; cryer2008time',
  'Respaldada: FPP3 §5.6 (' + F + ':609: el pronóstico retrotransformado es en general la mediana) y ?rwf (' + NV + ':97-102: sin biasadj, mediana; con biasadj, media); Cryer §9.8 (' + CR + 'p0220.txt:16-48, impr. 210) da exp(Ẑ) como mediana y exp{Ẑ + ½Var} como media. [= c5-m7-60] [= c3-m9-12]')
R(3, 3172, 'resultado', 'alta', None, 'que le suma $\\sigma_h^2/2$ para dar la media.', 'hyndman2021forecasting; cryer2008time',
  '[CON-MATIZ] FPP3 eq. 5.3 (' + F + ':611) multiplica por (1 + σ_h²/2), aproximación de la media; Cryer eq. 9.8.6 (' + CR + 'p0220.txt:44-48, impr. 210) da exp{Ẑ + ½Var} exacta bajo normalidad. «Le suma» no es la forma de ninguna de las dos. [= c5-m7-60]')
R(3, 3173, 'regla', 'alta', 'mae_mediana', 'a evaluar con MAE, la mediana es la respuesta correcta y activar biasadj empeora', 'cryer2008time; hyndman2021forecasting',
  'Respaldada: Cryer §9.8 (' + CR + 'p0221.txt:3-12, impr. 211): bajo un criterio de error absoluto el pronóstico óptimo es la mediana y exp(Ẑ) lo es; y bajo error cuadrático, exp{Ẑ + ½Var} (p0220.txt:44-48). «Empeora el resultado» es el corolario empírico.')
R(3, 3182, 'dato', 'baja', None, 'No es un caso patológico fabricado', 'falta-obra: ninguna necesaria; declarar propia',
  'Los 10 de 61 orígenes en que RMSE y MAE nombran ganadores distintos salen de R (16.4 %: diag/fuentes_comprobaciones_r.out); la frase sobre «caso fabricado» es retórica.')
R(3, 3216, 'regla', 'alta', 'metrica_ex_ante', 'hay que justificarla con el problema, no con el número que sale', 'hyndman2021forecasting; falta-obra: obra sobre la función de pérdida y la elección de la medida de error',
  '[PARCIAL] FPP3 §5.8 (' + F + ':747) solo da razones de uso (MAE fácil de entender y de calcular; RMSE muy usado y difícil de interpretar); la regla de fijar la métrica antes de ver los resultados y justificarla con el problema no está en ninguna fuente leída [NO HALLADO].')
R(3, 3217, 'regla', 'alta', 'costo_lineal', 'tamaño hace el doble de daño —costo lineal, como un inventario que se repone—, el MAE.', 'falta-obra: obra sobre la función de pérdida y la elección de la medida de error',
  '[NO HALLADO] La regla «daño lineal → MAE; más que lineal → RMSE» no está en FPP3 (' + F + ':747) ni en ninguna otra fuente leída; se repite en @@etapa1_costo@@ y en la guía del proyecto del M12. Es el criterio de elección que el estudiante aplicaría en el examen.')
R(3, 3219, 'atribucion', 'media', None, 'gana tu modelo tiene nombre propio y es el hermano pequeño de la fuga de información del Módulo 6.', 'falta-obra: ninguna necesaria; declarar propia',
  '[NO HALLADO] «Tiene nombre propio» sin decir cuál; ninguna fuente leída lo nombra. Hay que nombrarlo (con obra) o quitar la frase.')
R(3, 3273, 'resultado', 'baja', None, 'La media minimiza el error cuadratico y la mediana el absoluto', 'hyndman2021forecasting',
  'Comentario del bloque Python. [REPITE @@argmin@@]')
R(3, 3284, 'dato', 'baja', None, 'En una lognormal la media y la mediana estan a un 65 % de distancia', 'falta-obra: ninguna necesaria; declarar propia',
  'Cifra tecleada en un comentario: exp(0.5) = 1.6487 frente a 1, un 64.9 % de distancia (propia; la salida del bloque da 1.647 y 1.002).')
