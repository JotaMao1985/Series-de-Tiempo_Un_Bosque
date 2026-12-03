"""R5 del capitulo 6 · el texto de los diez «Para practicar» (M1–M10).

Lo lee `r5_edita.py`, que monta cada bloque con el codigo y la salida REAL de `r5_bloques/mN.R.out` y
`r5_bloques/mN.py.out` (escritas por `r5_reprex.R` y `r5_reprex.py`). Toda cifra de estos textos esta bajo
un `#>` de esas salidas; ninguna se escribe aqui por su cuenta.

Enunciados y pistas en segunda persona; lecturas impersonales.
"""

PRACTICAR = {
    1: dict(
        serie="gas (forecast)",
        enunciado=r"""<code>gas</code>, del paquete <code>forecast</code>, es la producción mensual de gas en Australia de
            1956 a 1995. Ajusta sobre su logaritmo el modelo <em>airline</em>, el mismo que el módulo usa con
            AirPassengers. Entrega:""",
        items=[
            r"""El RMSE de los residuales del modelo ajustado con toda la serie, en las unidades de la serie (ajusta con
              <code>lambda = 0</code>, como el módulo).""",
            r"""Para tres orígenes —diciembre de 1985, de 1989 y de 1993—, el RMSE de los residuales del modelo
              entrenado hasta ese origen, el de su pronóstico de los doce meses siguientes y la razón entre los
              dos.""",
            r"""Qué cifra pondrías en un informe como «error de pronóstico a un año», y por qué no la de (a).""",
        ],
        pista=r"""<code>accuracy(forecast(fit, h = 12), prueba)</code> devuelve las dos filas de una vez, y con
            <code>window()</code> separas cada entrenamiento de su año siguiente.""",
        respuesta=r"""Ninguna de las de (a) o (b) por sí sola. En los tres orígenes los residuales se quedan por
            debajo del error de pronóstico, por un factor que va de $1.29$ a $5.32$; lo que se reporta es el error de
            pronóstico repetido desde muchos orígenes.""",
        lecturas=[
            r"""<strong>(a)</strong> Con toda la serie, el RMSE de los residuales es $1527.03$. Es un error a un paso
              sobre datos que el modelo usó para estimarse, promediado sobre los cuarenta años.""",
            r"""<strong>(b)</strong> En los tres orígenes el error fuera de muestra supera al de dentro: $1165.70$
              frente a $901.79$ con el origen en 1985 (razón $1.29$), $6016.21$ frente a $1131.78$ en 1989 ($5.32$) y
              $2670.26$ frente a $1456.81$ en 1993 ($1.83$). La razón no es una constante: depende del año que toque
              pronosticar, como en el simulador del módulo.""",
            r"""<strong>(c)</strong> La de (a) no es un error de pronóstico, y cada una de (b) resume un solo año: van
              de $1165.70$ a $6016.21$. Lo que corresponde es repetir (b) desde muchos orígenes y promediar, que es lo
              que construye el Módulo 7. Python da los mismos errores de pronóstico con diferencias de décimas, y otros
              RMSE de residuales porque deja fuera los $13$ primeros, el arranque del filtro que el bloque del módulo
              explica.""",
        ],
    ),
    2: dict(
        serie="aus_livestock, terneros y corderos de Victoria (tsibbledata)",
        enunciado=r"""<code>aus_livestock</code>, del paquete <code>tsibbledata</code>, cuenta cada mes los animales
            sacrificados para consumo en cada estado de Australia. Toma dos series de Victoria, la de terneros
            (<code>Calves</code>) y la de corderos (<code>Lambs</code>), y reserva sus últimos $24$ meses como
            prueba. Entrega:""",
        items=[
            r"""El RMSE y el MAE de las cuatro referencias en cada serie.""",
            r"""Cuál es la referencia honesta de cada una y qué dice el orden sobre la serie.""",
            r"""Por qué comparar un modelo de los corderos contra la media no demostraría nada.""",
        ],
        pista=r"""Escribe una función que reciba la serie y devuelva la tabla de las cuatro: así la aplicas a las
            dos sin repetir código. Para (b), mira también cuánta estación tiene cada serie con las herramientas
            del Capítulo 5.""",
        respuesta=r"""En los terneros, el naïve estacional, con mucha diferencia. En los corderos, en esta partición, el
            naïve, con la deriva casi empatada y el naïve estacional tercero: un orden de un solo tramo, que no basta
            para decidir la referencia de la serie.""",
        lecturas=[
            r"""<strong>(a)</strong> En los terneros el naïve estacional gana con mucha diferencia (RMSE $9184$ frente
              a $26505$ del naïve); en los corderos gana el naïve ($112566$), la deriva queda a la par ($113227$) y el
              naïve estacional, tercero ($149004$). Las dos métricas dan el mismo orden en las dos series.""",
            r"""<strong>(b)</strong> La referencia honesta es la mejor de las cuatro para cada serie. En los
              terneros, donde la autocorrelación de la serie diferenciada en el rezago $12$ vale $0.927$ y
              <code>nsdiffs()</code> pide una diferencia estacional, es el naïve estacional: la estación es la
              estructura que más pesa. En los corderos ese rezago vale $0.413$ y <code>nsdiffs()</code> no pide
              diferencia estacional: hay estación, pero pesa menos, y en estos $24$ meses el último valor anticipó
              mejor. Eso es lo que dice un solo tramo, no un diagnóstico de la serie: con dos referencias a la par y una serie con
              estación, qué tramo toque puede cambiar el orden, y el Módulo 7 enseña a medirlo desde muchos orígenes.""",
            r"""<strong>(c)</strong> La media de los corderos tiene un RMSE de $372222$, más del triple que el naïve.
              Un modelo que le ganara a la media no habría demostrado nada; tiene que ganarles a las tres que compiten
              —naïve, deriva y naïve estacional—, y cuál de ellas es la referencia lo
              decide una evaluación desde muchos orígenes (Módulo 7), no esta partición. Python da las mismas cifras:
              los cuatro métodos se calculan en forma cerrada.""",
        ],
    ),
    3: dict(
        serie="aus_vehicle_sales, turismos (fpp3)",
        enunciado=r"""<code>aus_vehicle_sales</code>, del paquete <code>fpp3</code>, cuenta los vehículos nuevos
            vendidos cada mes en Australia de 1994 a 2017. Con la serie de turismos (<code>Passenger</code>),
            compara la media y el naïve desde $60$ orígenes con $h = 12$: en cada origen se entrena con todo lo
            anterior y se pronostican los doce meses siguientes. Entrega:""",
        items=[
            r"""El RMSE y el MAE de cada método sobre los $720$ errores, y cuál gana con cada métrica.""",
            r"""En cuántos de los $60$ orígenes las dos métricas nombran ganadores distintos.""",
            r"""Qué tienen los errores de cada método que explica el desacuerdo.""",
        ],
        pista=r"""Los dos métodos se calculan en una línea, así que basta un bucle sobre los orígenes que guarde los
            doce errores de cada uno en una fila de una matriz. Para (c), mira varios cuantiles del error absoluto,
            no solo su media.""",
        respuesta=r"""Con el RMSE gana la media ($6174$ frente a $6487$); con el MAE, el naïve ($4975$ frente a
            $5135$).""",
        lecturas=[
            r"""<strong>(a)</strong> Las dos métricas resumen los mismos $720$ errores y nombran ganadores
              distintos.""",
            r"""<strong>(b)</strong> Origen por origen discrepan solo en $3$ de los $60$: el desacuerdo del agregado
              no viene de muchos orígenes dudosos, sino de cómo pesa cada métrica unos pocos errores.""",
            r"""<strong>(c)</strong> El error absoluto del naïve tiene una mediana menor ($3930$ frente a $4587$), un
              percentil $90$ casi igual ($10830$ frente a $10920$) y un máximo mucho mayor ($21685$ frente a $14100$).
              El MAE promedia valores absolutos y premia al que se equivoca poco más a menudo; el RMSE eleva al
              cuadrado y castiga sus picos. Es el patrón del módulo con la deriva y el naïve estacional, en otros dos
              métodos. Python da las mismas cifras de (a) y (b).""",
        ],
    ),
    4: dict(
        serie="aus_migration, Australia Occidental (fpp3)",
        enunciado=r"""<code>aus_migration</code>, del paquete <code>fpp3</code>, es la ganancia o pérdida neta de
            población de cada estado de Australia por migración internacional, por trimestres, desde el segundo de
            1981. Con la de Australia Occidental (<code>WA</code>) y sus últimos $12$ trimestres como prueba,
            pronostica con la media, el naïve y el naïve estacional. Entrega:""",
        items=[
            r"""El MAPE de la media, la mediana de sus errores porcentuales absolutos y el mayor de ellos, con el
              valor observado en ese trimestre.""",
            r"""Los tres métodos ordenados por MAPE y por MAE.""",
            r"""Qué métrica pondrías en el informe, y en qué unidades.""",
        ],
        pista=r"""Imprime primero los doce valores de la prueba y míralos antes de calcular nada. El MAPE calcúlalo a
            mano desde los errores porcentuales, para poder ver cada uno.""",
        respuesta=r"""El MAPE de la media vale $3713.72\,\%$ y lo arrastra un trimestre en que la migración neta fue de
            $12$ personas; además ordena los métodos al revés que el MAE en el primer puesto. Lo que se reporta es el
            MAE, en personas.""",
        lecturas=[
            r"""<strong>(a)</strong> La mediana de los errores porcentuales de la media es $75.59\,\%$ y el mayor,
              $38155.80\,\%$, en el trimestre en que se observaron $12$: un solo dato hace el MAPE. La prueba tiene
              además tres trimestres negativos, porque la serie cruza el cero: es el Fallo 2 del módulo.""",
            r"""<strong>(b)</strong> Por MAPE gana el naïve estacional ($1074.56$), luego el naïve ($1912.40$) y la
              media queda última ($3713.72$). Por MAE gana la media ($7707.55$ personas), luego el naïve estacional
              ($9299.58$) y el naïve ($10228.50$). El MAPE pondera cada error por el inverso del valor observado, así
              que mandan los trimestres cercanos a cero, no el tamaño de los errores.""",
            r"""<strong>(c)</strong> El MAE o el RMSE, en personas, que se leen en las unidades de la serie; o el MASE,
              que presenta el Módulo 5 y que no divide por el valor observado. El MAPE no: su denominador pasa por el
              cero. Python da las mismas cifras de (a) y (b), salvo la mediana, que no calcula.""",
        ],
    ),
    5: dict(
        serie="aus_accommodation, ACT y NSW (fpp3)",
        enunciado=r"""<code>aus_accommodation</code>, del paquete <code>fpp3</code>, recoge los ingresos trimestrales de
            los alojamientos turísticos de cada estado de Australia, en millones de dólares australianos, de 1998 a
            mediados de 2016. Compara el Territorio de la Capital Australiana (ACT) con Nueva Gales del Sur (NSW),
            cuyos ingresos son de otro orden de magnitud, con los últimos $8$ trimestres como prueba y dos métodos,
            el naïve estacional y la deriva. Entrega:""",
        items=[
            r"""La escala $Q$ de cada serie, calculada a mano sobre el entrenamiento, y el MAE y el MASE de los dos
              métodos en las dos series.""",
            r"""El MASE del naïve estacional de NSW con <code>accuracy()</code>, una vez con la prueba como
              <code>ts</code> y otra como vector.""",
            r"""El MASE del naïve estacional separado por años de prueba ($h$ de $1$ a $4$ y de $5$ a $8$), y por
              qué el del primer año tampoco queda por debajo de $1$.""",
        ],
        pista=r"""La escala sale del naïve estacional dentro del entrenamiento: diferencias a distancia $m = 4$. Para
            (c), compara qué pronostica el naïve estacional en cada uno de los dos años de prueba con lo que mide
            $Q$.""",
        respuesta=r"""Los MAE no se comparan entre las dos series ($11.841$ frente a $104.198$ en el naïve estacional);
            los MASE sí: el naïve estacional queda en $3.521$ en ACT y en $2.694$ en NSW, y la deriva por encima en
            las dos.""",
        lecturas=[
            r"""<strong>(a)</strong> $Q$ vale $3.363$ en ACT y $38.675$ en NSW. Con esa escala, el naïve estacional
              comete $3.521$ y $2.694$ veces el error de su escala, y la deriva $4.064$ y $3.683$: el naïve estacional
              es mejor en las dos, y en proporción se equivoca más en ACT.""",
            r"""<strong>(b)</strong> $2.694$ con la prueba como <code>ts</code> y $2.149$ como vector:
              <code>as.numeric()</code> pasa la escala al naïve a un paso sin ningún aviso, la trampa del
              módulo.""",
            r"""<strong>(c)</strong> El primer año da $2.717$ en ACT y $1.869$ en NSW; el segundo, $4.325$ y $3.520$.
              El segundo pasa de $h \le m$: repite el último año observado dos años después. El primero cumple esa
              condición y aun así pasa de $1$, porque falla la otra: dentro de $h \le m$ ese MASE es el cambio
              interanual medio del año de prueba dividido por el típico del entrenamiento, y en esos años los
              ingresos cambiaron más de un año a otro que antes. Python da las mismas cifras de (a) y (c); (b) es
              propio de <code>accuracy()</code> de R.""",
        ],
    ),
    6: dict(
        serie="aus_arrivals, llegadas desde Japón (fpp3)",
        enunciado=r"""<code>aus_arrivals</code>, del paquete <code>fpp3</code>, son las llegadas trimestrales a Australia
            desde cuatro países de 1981 a 2012. Con el logaritmo de las de Japón, monta lo del módulo con dos
            modelos —una regresión sobre los rezagos $1$ a $5$ y un polinomio de grado $8$ en $t$— y guarda los
            últimos $16$ trimestres como bloque final. Entrega:""",
        items=[
            r"""Para cada modelo, el RMSE que estiman cinco pliegues aleatorios y el origen móvil de un paso sobre el
              desarrollo, y el real en el bloque final.""",
            r"""Cuál de los dos engaña a las dos validaciones, y por qué.""",
            r"""El RMSE de una tercera validación que entrena hasta cada fila del desarrollo y evalúa las $16$
              siguientes, como hace el bloque final, y qué avisa que las otras dos no.""",
        ],
        pista=r"""Parte de la función <code>evalua()</code> del bloque del módulo y añádele las validaciones que
            faltan con dos bucles sobre las filas del desarrollo, por ejemplo desde la fila $40$.""",
        respuesta=r"""El polinomio: las dos validaciones le prometen $0.1911$ y $0.2439$, y en el bloque final da
            $4.7643$. La regresión sobre rezagos queda entre $0.12$ y $0.15$ con las cuatro medidas.""",
        lecturas=[
            r"""<strong>(a)</strong> Regresión sobre rezagos: $0.1317$ con el $k$-fold, $0.1248$ con el origen móvil
              de un paso, $0.1451$ en el bloque final. Polinomio: $0.1911$, $0.2439$ y $4.7643$.""",
            r"""<strong>(b)</strong> El polinomio solo sabe interpolar. Las dos validaciones lo prueban a un paso de
              datos que ya vio, y el bloque final le pide salir del tramo en que se ajustó. La regresión pronostica
              desde el nivel reciente y lo sigue: sus dos validaciones prometen algo menos del error real, pero del
              mismo orden. Aquí, a diferencia de AirPassengers, su $k$-fold no se equivoca hacia el lado seguro: lo que
              el módulo mide es que la promesa grande aparece al extrapolar, no que el $k$-fold sea siempre
              prudente.""",
            r"""<strong>(c)</strong> Evaluando $16$ filas por delante, la validación da $31.1276$ al polinomio: esa sí
              avisa, porque lo prueba tan lejos como se le va a pedir. A la regresión le da $0.1376$, cerca de su
              bloque final. En Python el $k$-fold usa otro reparto aleatorio y da $0.1271$ y $0.1985$; las otras tres
              columnas coinciden con R.""",
        ],
    ),
    7: dict(
        serie="aus_outbound, vacaciones en Fiyi (fpp3)",
        enunciado=r"""<code>aus_outbound</code>, del paquete <code>fpp3</code>, cuenta cada mes las personas que salen de
            Australia, por destino y motivo del viaje, de enero de 2005 a junio de 2017.
            Con el logaritmo de los viajes de vacaciones a Fiyi, evalúa por origen móvil una regresión con tendencia e
            indicadoras de mes, <code>tslm(y ~ trend + season)</code>, con $h = 12$ y $36$ orígenes: primero con
            ventana expansiva y después deslizante de $48$ meses. Entrega:""",
        items=[
            r"""El RMSE global y en $h = 1$, $6$ y $12$ de cada ventana.""",
            r"""El valor de <code>initial</code> con que <code>tsCV()</code> reproduce tu primer origen, comprobado
              contra tu bucle.""",
            r"""Por qué aquí gana la deslizante, al revés que en AirPassengers.""",
        ],
        pista=r"""Escribe el bucle con el inicio del entrenamiento como argumento: $1$ para la expansiva y
            $T - w + 1$ para la deslizante. Al recortar la serie, conserva su mes de inicio con
            <code>start = time(y)[a]</code>, o las indicadoras de mes quedarán corridas.""",
        respuesta=r"""La deslizante: RMSE de $0.0894$ frente a $0.2483$ de la expansiva, y gana en los tres
            horizontes.""",
        lecturas=[
            r"""<strong>(a)</strong> Expansiva: $0.2483$ global, $0.2041$ a un mes, $0.2394$ a seis y $0.2891$ a doce.
              Deslizante: $0.0894$, $0.0743$, $0.0856$ y $0.1034$. Las dos empeoran con el horizonte, y en los tres la
              expansiva da más del doble que la deslizante: su problema no es de horizonte.""",
            r"""<strong>(b)</strong> Con $T_0 = 103$, <code>initial = 102</code>: <code>tsCV()</code> pronostica desde la
              observación siguiente a <code>initial</code>. Salen las mismas $36$ filas completas, con una diferencia
              máxima de $0$ con el bucle.""",
            r"""<strong>(c)</strong> La regresión estima una sola pendiente con el pasado que ve. Con ventana
              expansiva esa pendiente promedia desde 2005; con la deslizante, solo los últimos cuatro años. Que la
              deslizante gane por tanto en los tres horizontes dice que la pendiente de la serie cambió: es la ventaja
              que el módulo anticipa para una serie que cambia de régimen. AirPassengers no cambia, y allí ganaba la
              expansiva. Python da las mismas cifras de (a), porque la regresión tiene solución cerrada; (b) es propio
              de <code>tsCV()</code>.""",
        ],
    ),
    8: dict(
        serie="aus_births, Queensland (fpp3)",
        enunciado=r"""<code>aus_births</code>, del paquete <code>fpp3</code>, son los nacimientos mensuales en cada
            estado de Australia de 1975 a 2021. Con los de Queensland (<code>QLD</code>), compara tres métodos desde
            $60$ orígenes con $h = 12$: el naïve estacional, la regresión con tendencia e indicadoras de mes ajustada
            con todo el pasado, y la misma regresión con solo los últimos $60$ meses. Entrega:""",
        items=[
            r"""El RMSE y el MAE de cada uno, y el porcentaje de orígenes en que le gana al naïve estacional (con el
              RMSE de los doce horizontes de cada origen).""",
            r"""El $p$-valor de Diebold–Mariano de la regresión de $60$ meses contra el naïve estacional en
              $h = 1$, $6$ y $12$, con pérdida cuadrática y el estimador de Bartlett.""",
            r"""Qué se reporta.""",
        ],
        pista=r"""Guarda los errores de cada método en una matriz de $60 \times 12$, una fila por origen: la columna
            $k$ es lo que <code>dm.test()</code> necesita a horizonte $k$, con su argumento <code>h = k</code>.""",
        respuesta=r"""La regresión de $60$ meses es la mejor en las tres columnas de (a) y le gana al naïve estacional en
            el $83.3\,\%$ de los orígenes, pero la diferencia solo es significativa a un mes vista ($p = 0.0009$); a
            seis y doce meses no se distingue de él.""",
        lecturas=[
            r"""<strong>(a)</strong> La regresión con todo el pasado es la peor (RMSE $467.8$) y no le gana al naïve
              estacional en ningún origen. La de $60$ meses mejora a la referencia en RMSE ($186.1$ frente a $202.7$) y
              en MAE ($134.2$ frente a $164.4$). La misma regresión, con distinta ventana, pasa de última a
              primera.""",
            r"""<strong>(b)</strong> $p = 0.0009$ a un mes, $0.2661$ a seis y $0.9803$ a doce.""",
            r"""<strong>(c)</strong> Que la regresión de $60$ meses mejora al naïve estacional a corto plazo y que a
              seis y doce meses no se distingue de él. Ganar en el $83.3\,\%$ de los orígenes no lo contradice: ese
              porcentaje mezcla los doce horizontes y no dice por cuánto se gana. Python da los mismos $p$ con la
              fórmula de <code>dm.test()</code> escrita a mano.""",
        ],
    ),
    9: dict(
        serie="aus_vehicle_sales, otros vehículos (fpp3)",
        enunciado=r"""Con la serie de los otros vehículos de <code>aus_vehicle_sales</code> (<code>Other</code>: ni
            turismos ni SUV), evalúa desde $60$ orígenes, con $h = 12$, los intervalos del $80$ y del $95\,\%$ del
            naïve estacional y de la regresión con tendencia e indicadoras de mes. Entrega:""",
        items=[
            r"""La cobertura de cada método a los dos niveles.""",
            r"""El ancho medio y el puntaje de Winkler del intervalo del $95\,\%$, y el sesgo medio de cada
              método.""",
            r"""Cuál de los dos intervalos se prefiere, y qué habría dicho mirar solo el $95\,\%$.""",
        ],
        pista=r"""Los dos objetos de pronóstico traen <code>lower</code> y <code>upper</code> con una columna por
            nivel, en el orden de <code>level</code>. El puntaje de Winkler se escribe en una línea con la fórmula del
            módulo.""",
        respuesta=r"""La regresión: su intervalo del $95\,\%$ es más estrecho ($6234.6$ frente a $7198.2$) y su Winkler
            menor ($7088.6$ frente a $9130.8$), aunque cubra el $97.1\,\%$ y el naïve estacional el $94.2\,\%$. Al
            $80\,\%$ los dos se quedan cortos.""",
        lecturas=[
            r"""<strong>(a)</strong> Al $80\,\%$, $74.2\,\%$ el naïve estacional y $73.5\,\%$ la regresión; al
              $95\,\%$, $94.2\,\%$ y $97.1\,\%$.""",
            r"""<strong>(b)</strong> La regresión tiene el intervalo más estrecho y el menor Winkler. Los sesgos tienen
              signo contrario: el naïve estacional se queda corto en $775.3$ vehículos de media y la regresión se pasa
              en $703.2$.""",
            r"""<strong>(c)</strong> Mirando solo la cobertura del $95\,\%$ se habría elegido el naïve estacional, el
              más cercano al nominal. El Winkler, que suma el ancho y castiga cada salida, prefiere la regresión. Y al
              $80\,\%$ ninguno de los dos cubre lo que promete: comprobar un solo nivel lo habría escondido. Python da
              las mismas cifras.""",
        ],
    ),
    10: dict(
        serie="gold (forecast)",
        enunciado=r"""<code>gold</code>, del paquete <code>forecast</code>, es el precio diario del oro por la mañana,
            en dólares, de enero de 1985 a marzo de 1989, con días sin dato. Aplica el procedimiento del capítulo:
            rellena los huecos, fija $h = 5$, el MASE con la escala del naïve a un paso y $60$ orígenes, y compara
            el naïve, la deriva, la media y un ARIMA$(0,1,1)$. Entrega:""",
        items=[
            r"""El orden de los cuatro métodos con una sola partición (los últimos $5$ días).""",
            r"""El RMSE y el MASE de cada uno por origen móvil.""",
            r"""El $p$-valor de Diebold–Mariano del ARIMA contra el naïve en $h = 1$ y $h = 5$, con la pérdida del
              MASE, y qué desenlaces del módulo aparecen aquí.""",
        ],
        pista=r"""<code>na.interp()</code> rellena los huecos. Con $T_0 = n - h - 59$ salen los $60$ orígenes, y la
            escala se calcula una vez, con el primer entrenamiento, como fija el Módulo 5.""",
        respuesta=r"""Dos desenlaces a la vez. Nadie vence al naïve, como en la TRM: es primero por origen móvil y el
            ARIMA no se distingue de él. Y la partición única corona a la media, que por origen móvil es la última,
            como en el Nilo.""",
        lecturas=[
            r"""<strong>(a)</strong> En los últimos $5$ días, con el MASE fijado, la media es primera ($1.964$), por
              delante del naïve ($2.503$), la deriva ($2.581$) y el ARIMA ($2.587$); con el RMSE, el ARIMA y la deriva
              se cambian el puesto ($9.074$ y $9.108$).""",
            r"""<strong>(b)</strong> Por origen móvil, con el MASE fijado, el naïve es primero ($1.296$), la deriva
              segunda ($1.317$), el ARIMA tercero ($1.330$) y la media última ($2.073$); con el RMSE, el ARIMA pasa
              delante de la deriva ($5.215$ frente a $5.249$), sin que cambie nada de lo que se reporta. Todos los MASE
              pasan de $1$: el horizonte llega a $5$ con la escala de un paso, fuera de la primera condición del
              Módulo 5.""",
            r"""<strong>(c)</strong> $p = 0.4398$ a un día y $0.9985$ a cinco: el ARIMA no se distingue del naïve, y
              lo que se reporta es eso, como en la TRM. La partición de cinco días puso primera a la que es última
              desde $60$ orígenes, como en el Nilo. Python, con la interpolación lineal de pandas y el ARIMA de
              statsmodels, da las mismas cifras de (b).""",
        ],
    ),
}
