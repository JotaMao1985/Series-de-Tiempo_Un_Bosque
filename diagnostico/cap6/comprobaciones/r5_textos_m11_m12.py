"""R5 del capitulo 6 · el texto nuevo del taller del Modulo 11 y de los ejercicios 1 a 3 del Modulo 12.

Lo lee `r5_edita.py`. El codigo y su salida salen de `r5_bloques/taller_todo.R.out`, `e1.R.out`, `e2.R.out` y
`e3.R.out`; las cifras de la prosa estan bajo un `#>` de esas salidas.
"""

# --------------------------------------------------------------------------------------------------------------
# Modulo 11
# --------------------------------------------------------------------------------------------------------------
OBJETIVO_M11_VIEJO = r"""que se aplica a un análisis ajeno —lo escriba una persona o un asistente— y practicarla sobre un caso
              con seis errores reales.</p>"""
OBJETIVO_M11_NUEVO = r"""que se aplica a un análisis ajeno —lo escriba una persona o un asistente— y practicarla sobre un
              análisis completo, paso a paso.</p>"""

NOTA_M11 = r"""      <div class="note">
        <p><strong>Cómo funciona el taller.</strong> El análisis de abajo está escrito para este taller, sobre una serie
          que el curso no ha usado: el gasto trimestral en cigarrillos y tabaco de los hogares de Victoria
          (<code>aus_tobacco</code>, del paquete <code>fpp3</code>), en miles de millones de dólares a precios constantes.
          Son diez pasos, cada uno con su código y, donde la hay, su salida y la conclusión que se saca de ella. <span data-afirma="c6-m11-64">El
          código corre sin errores ni avisos</span>. Algunos pasos están bien y otros no, y ninguno se delata al ejecutarse:
          todos se juzgan con lo que enseñan los módulos anteriores.</p>
      </div>

      <h3>El análisis que hay que auditar</h3>
"""

QUIZ_M11 = r"""      <div class="quiz" data-quiz="auditoria">
        <h4><i class="fas fa-magnifying-glass mr-2" aria-hidden="true"></i>Audita el análisis, paso a paso</h4>
        <p>Una pregunta por cada paso del análisis de arriba: decide si hay que corregirlo y por qué. Al primer fallo
          verás una pista y podrás reintentar; al segundo, la explicación. El marcador cuenta los pasos que juzgues
          bien.</p>
        <div class="quiz-progreso" role="presentation"><div class="quiz-progreso-barra"></div></div>
        <div class="quiz-preguntas"></div>
        <div class="quiz-resumen" role="status" hidden></div>
        <div class="quiz-marcador">
          <span class="quiz-conteo"></span>
          <button type="button" class="quiz-reiniciar">Reiniciar</button>
        </div>
      </div>
"""

LISTA_M11 = r"""      <h3>La lista de verificación</h3>

      <p>El taller recorre una lista que sirve para cualquier análisis de pronóstico, propio o ajeno. Cada fila remite al
        módulo donde se trató.</p>

      <div class="diagram">
        <table>
          <thead>
            <tr><th>Qué comprobar</th><th>Cómo</th><th>Dónde se trató</th></tr>
          </thead>
          <tbody>
            <tr><td>Que el error reportado sea de pronóstico y no residual</td><td>Buscar un conjunto de prueba que el modelo no vio</td><td>Módulo 1</td></tr>
            <tr><td>Que el AICc solo compare modelos con el mismo $d$ y $D$</td><td>Mirar el <code>nobs</code> de cada modelo de la tabla</td><td>Módulo 1 y Capítulo 4</td></tr>
            <tr><td>Que el Ljung–Box descuente solo los parámetros ARMA</td><td>Comparar <code>fitdf</code> con $p + q + P + Q$</td><td>Capítulo 4, Módulo 8</td></tr>
            <tr><td>Que el MAPE no se calcule sobre una serie que pasa por el cero</td><td>Mirar el mínimo absoluto del conjunto de prueba</td><td>Módulo 4</td></tr>
            <tr><td>Que el conjunto de prueba conserve su frecuencia</td><td>Buscar <code>as.numeric()</code> antes de <code>accuracy()</code></td><td>Módulo 5</td></tr>
            <tr><td>Que la validación respete el orden y llegue tan lejos como el pronóstico</td><td>Buscar <code>shuffle</code>, <code>sample</code> o <code>KFold</code>, y validaciones de un solo paso</td><td>Módulo 6</td></tr>
            <tr><td>Que la prueba no haya elegido el modelo</td><td>Buscar algo que se haya ajustado o elegido mirando la prueba</td><td>Módulo 6</td></tr>
            <tr><td>Que ninguna conclusión dependa de una sola partición</td><td>Contar cuántos orígenes hay detrás de cada cifra</td><td>Módulos 7 y 10</td></tr>
            <tr><td>Que el intervalo se compruebe a los dos niveles</td><td>Buscar la cobertura al $80$ y al $95\,\%$, y el Winkler</td><td>Módulo 9</td></tr>
            <tr><td>Que las cifras de los comentarios sean salida real</td><td>Ejecutar el bloque y comparar</td><td>Este módulo</td></tr>
          </tbody>
        </table>
      </div>

      <div class="warning">
        <p><strong>La última fila es la más importante y la más barata.</strong> <span data-afirma="c6-m11-63">Una cifra escrita como
          <code>#&gt; AICc = 1264.60</code> junto a una llamada, sin que nadie haya ejecutado el código, es una cifra
          supuesta, no leída. Por eso las cifras de los comentarios de este material se contrastan contra la salida
          real con un guion (<code>precalculo/verifica_bloques_cap6.py</code>), que lee también las marcas
          <code>#&gt;</code> puestas al final de una línea de código</span>.</p>
      </div>

      <div class="derivacion">
        <button type="button" class="derivacion-boton" aria-expanded="false" aria-controls="c6d11-panel">
          <i class="fas fa-list-check" aria-hidden="true"></i>
          Las comprobaciones del análisis, para después de responder
          <i class="fas fa-chevron-down" aria-hidden="true"></i>
        </button>
        <div class="derivacion-panel" id="c6d11-panel" hidden>
          <p>Con los objetos del análisis (la serie, el entrenamiento, la prueba, la rejilla, el modelo y su pronóstico),
            las comprobaciones de los pasos que había que corregir.</p>
@@COMPRUEBA@@
        </div>
      </div>
"""

PYTHON_M11_ANTES = r"""      <p>En Python, el fallo del AICc entre distintos $d$ es más difícil de ver, porque <code>statsmodels</code> no
        descuenta por defecto las observaciones que cuesta cada diferencia:</p>

"""

# --------------------------------------------------------------------------------------------------------------
# Modulo 12 · ejercicios
# --------------------------------------------------------------------------------------------------------------
EJERCICIOS = [
    dict(
        n=1,
        enunciado=r"""<code>us_change</code>, del paquete <code>fpp3</code>, trae la variación porcentual trimestral del
          consumo personal de Estados Unidos (<code>Consumption</code>), entre otras series. Antes de calcular nada,
          escribe el preregistro del proyecto: horizonte, métrica, primer origen, ventana y referencia. Después,
          entrega:""",
        items=[
            r"""El preregistro, con una razón para cada decisión. El orden del modelo se elige con el primer
              entrenamiento y no se toca después.""",
            r"""El orden de la media, el naïve, la deriva y el modelo con una sola partición (los últimos $8$
              trimestres) y por origen móvil desde $60$ orígenes, por RMSE y por MASE. ¿Coinciden?""",
            r"""Diebold–Mariano del modelo contra la mejor referencia en $h = 1$, $4$ y $8$, con la pérdida de tu
              métrica, y qué se reporta.""",
        ],
        pista=r"""La serie es una variación porcentual sin estación: piensa qué referencias y qué escala del MASE le
          corresponden. Con $h = 8$ el proyecto pide al menos $3h = 24$ orígenes, y hay datos para más.""",
        respuesta=r"""Con el MASE preregistrado coinciden: el modelo es primero en la partición ($0.4573$ frente a
            $0.4677$ de la media) y desde $60$ orígenes ($0.5545$ frente a $0.5839$). Pero en la partición los
            márgenes son de centésimas o menos, y con el RMSE la media queda delante del modelo por una milésima: un
            tramo de ocho trimestres no separa los métodos. Diebold–Mariano dice que la ventaja del modelo solo es
            significativa a un trimestre vista.""",
        lecturas=[
            r"""<strong>(a)</strong> Un preregistro posible: $h = 8$, dos años; el MASE como métrica, con la escala del
              naïve a un paso porque la serie no tiene estación; el primer origen en $T_0 = 131$, que deja $60$
              orígenes; ventana expansiva, porque nada indica de antemano un cambio de régimen; y como referencias,
              las tres sin estación —media, naïve y deriva—, de las que la honesta será la mejor. El orden del modelo
              lo da <code>auto.arima()</code> con el primer entrenamiento: un MA$(3)$ con media, que se reajusta en cada
              origen sin cambiar de orden.""",
            r"""<strong>(b)</strong> Con la métrica preregistrada, la partición de ocho trimestres ordena modelo
              ($0.4573$), media y naïve empatados ($0.4677$) y deriva ($0.4678$): el mismo orden que el origen móvil
              ($0.5545$, $0.5839$, $0.6387$ y $0.6487$). Con el RMSE, en cambio, la partición pone a la media
              ($0.3263$) delante del modelo ($0.3273$), y el origen móvil no ($0.4930$ frente a $0.5235$). Que el
              primer puesto de una partición cambie con la métrica y por una milésima es lo que dice que ese tramo no
              basta para elegir; lo que la sostiene es la evaluación desde $60$ orígenes, y fijar la métrica antes es
              lo que evita escoger la que convenga.""",
            r"""<strong>(c)</strong> Con la pérdida absoluta del MASE y el estimador de Bartlett, $p = 0.0024$ a un
              trimestre, $0.0898$ a cuatro y $0.3351$ a ocho. Lo que se reporta es que el modelo mejora a la media a
              un trimestre vista y que a cuatro y ocho no se distingue de ella: para pronosticar dos años, la media
              hace el mismo papel.""",
        ],
    ),
    dict(
        n=2,
        enunciado=r"""<code>aus_production</code>, del paquete <code>tsibbledata</code>, trae la producción trimestral de
          cerveza de Australia en megalitros (<code>Beer</code>). Evalúa por origen móvil las cuatro referencias, con
          $h = 8$, $24$ orígenes ($3h$) y ventana expansiva, y calcula su MAE, su MAPE y su MASE. Entrega:""",
        items=[
            r"""La tabla, y si el MAPE de la media es un buen resultado.""",
            r"""Qué propiedad de la serie hace que el MAPE de la media parezca bueno, medida sobre el tramo
              evaluado.""",
            r"""Qué métrica pondrías en un informe que compare esta serie con otras.""",
        ],
        pista=r"""La escala del MASE es la del naïve estacional en el primer entrenamiento. Pon junto a la tabla el
          mínimo, el máximo y la media de lo evaluado, y compáralos con los errores de cada método.""",
        respuesta=r"""No es un buen resultado. El MAPE de la media, $6.08\,\%$, parece pequeño, pero su MASE de $1.69$
            dice que se equivoca más que la escala, el naïve estacional a un paso dentro del entrenamiento; el naïve
            estacional deja el MAPE en $3.22\,\%$ y el MASE en $0.86$.""",
        lecturas=[
            r"""<strong>(a)</strong> El naïve estacional es el mejor en las tres métricas (MAE $13.78$, MAPE
              $3.22\,\%$, MASE $0.86$); la media queda segunda (MAE $27.16$), por delante del naïve y de la deriva. Un
              MAPE de un dígito no dice nada sin la referencia al lado.""",
            r"""<strong>(b)</strong> La serie se mueve poco respecto de su nivel: en el tramo evaluado va de $374$ a
              $506$ megalitros alrededor de $427.3$, un recorrido del $30.9\,\%$ de su nivel. Un pronóstico cercano a ese
              nivel, como la media, comete errores que son un porcentaje pequeño de lo observado aunque no capture nada
              de la estación.""",
            r"""<strong>(c)</strong> El MASE: no depende de las unidades ni del nivel, y dice cuánto se gana a la
              escala. El MAPE aquí está definido, porque la serie no se acerca al cero, pero al comparar entre series
              mezcla la calidad del pronóstico con cuánto varía cada serie respecto de su nivel.""",
        ],
    ),
    dict(
        n=3,
        enunciado=r"""<code>nsw_offences</code>, del paquete <code>fpp3</code>, cuenta los delitos denunciados cada mes
          en Nueva Gales del Sur. Con los hurtos (<code>Theft</code>), evalúa desde $60$ orígenes, con $h = 12$, los
          intervalos del $50$, del $80$ y del $95\,\%$ del <em>airline</em> sobre el logaritmo y del naïve.
          Entrega:""",
        items=[
            r"""La cobertura de los dos métodos a los tres niveles.""",
            r"""El puntaje de Winkler del $80$ y del $95\,\%$, y cuál de los dos intervalos se prefiere.""",
            r"""Explica la cobertura del <em>airline</em>: compara, en logaritmos, la $\sigma_h$ que supone el modelo
              con su error real en $h = 1$ y $h = 12$, y mira su sesgo.""",
        ],
        pista=r"""Con <code>lambda = 0</code>, <code>forecast()</code> devuelve el intervalo ya en la escala original.
          Para (c), llévalo a logaritmos: la mitad superior del intervalo del $95\,\%$ dividida entre
          <code>qnorm(0.975)</code> es la $\sigma_h$ del modelo.""",
        respuesta=r"""El <em>airline</em> cubre de menos a los tres niveles ($37.9$, $63.2$ y $77.9\,\%$) y el naïve, de
            más ($82.8$, $95.6$ y $99.3\,\%$). El Winkler no elige al mismo en los dos niveles: al $80\,\%$ prefiere el
            <em>airline</em> y al $95\,\%$, el naïve.""",
        lecturas=[
            r"""<strong>(a)</strong> Ninguno de los dos está calibrado, y fallan en direcciones opuestas.""",
            r"""<strong>(b)</strong> Al $80\,\%$, $8501.1$ el <em>airline</em> frente a $10527.6$ el naïve; al
              $95\,\%$, $18394.0$ frente a $15572.6$. Con $\alpha = 0.05$ cada salida cuesta $40$ veces la distancia
              y el <em>airline</em> se sale demasiado; con $\alpha = 0.2$ cuesta $10$, y pesa más el ancho del naïve.
              Cuál se prefiere depende del nivel que importe en el problema, y por eso el proyecto pide los dos.""",
            r"""<strong>(c)</strong> El modelo supone en logaritmos una $\sigma_h$ de $0.0350$ a un mes y de $0.0998$ a
              doce, y su error real es de $0.0668$ y $0.1682$, sin sesgo que cuente ($-0.0018$ y $0.0006$). Su banda
              es demasiado estrecha porque subestima su propia incertidumbre, no porque el centro esté desplazado,
              que era el caso del naïve estacional en el Módulo 9.""",
        ],
    ),
]
