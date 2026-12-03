"""R3 · Módulos 10 a 12 (`templates_10_12.html`).

D7: el M10 presenta las tres series antes de usarlas y su simulador pasa al final de los casos (ya no abre el módulo
con tres series sin presentar); la TRM y el Nilo dicen cómo se evaluaron; ✓ con leyenda; el resumen del capítulo va
al final del M10, que cierra apuntando al M11. D5: la TRM usa el MASE con el naïve a un paso (la regla del M5), y
la nota de los MASE mayores que 1 se reduce a lo propio de la TRM, con remisión al M5.
D8: el M11 (el taller, que rehace la R5) solo pierde la semana 15 y la frase del enunciado; el M12 habla del
proyecto sin fecha y remite el calendario a la portada y a la guía; la autoevaluación no promete «los doce módulos»."""


def registra(c, mover, entre, despues, esc, T1012, **_):
    # ================================================================ M10
    c("M10 · las tres series, presentadas antes de usarse", T1012,
      r'''      <p>Un capítulo de evaluación que solo enseñara casos donde el modelo elaborado gana estaría enseñando lo
        contrario de lo que pretende. Estos tres se eligieron porque terminan distinto.</p>''',
      r'''      <p>Un capítulo de evaluación que solo enseñara casos donde el modelo elaborado gana estaría enseñando lo
        contrario de lo que pretende. Estos tres se eligieron porque terminan distinto: AirPassengers, el caso de los
        Módulos 7 a 9; la TRM mensual, que el Capítulo 4 trató como una caminata aleatoria; y el caudal anual del Nilo,
        con el escalón de 1899 que estudió el Capítulo 4. Los tres se evalúan con el mismo procedimiento, el origen
        móvil con ventana expansiva, y el simulador del final los junta.</p>''')
    c("M10 · intro del simulador, que ahora va tras los tres casos", T1012,
      r'''        <p class="simulador-intro">Elige la serie y la métrica. Las barras son el resultado de la evaluación por
          origen móvil de cada método. Cambiar de serie cambia el ganador y cambia la lección, con el mismo código
          y el mismo procedimiento en los tres casos.</p>''',
      r'''        <p class="simulador-intro">Los tres casos, juntos. Elige la serie y la métrica. Las barras son el resultado
          de la evaluación por origen móvil de cada método. Cambiar de serie cambia el ganador y cambia la lección, con
          el mismo código y el mismo procedimiento en los tres casos. Con el MASE, la recta del $1$ marca el error de la
          referencia a un paso dentro del entrenamiento (Módulo 5), no una frontera.</p>''')
    mover("M10 · el simulador pasa al final de los tres casos", T1012,
          '      <div class="simulador" data-simulador="tres-casos">',
          '      <h3>Caso 1 · AirPassengers: gana el modelo, con matices</h3>',
          '      <h3>Resumen del capítulo</h3>')
    c("M10 · caso 1: qué dice el 0.621, con la escala del M5", T1012,
      r'''      <p>Es el caso desarrollado en los Módulos 7 a 9. El SARIMA <em>airline</em> gana en las cinco métricas puntuales
        con un MASE de $0.621$ —comete un $38\,\%$ menos de error que el naïve estacional dentro de la muestra— y le''',
      r'''      <p>Es el caso desarrollado en los Módulos 7 a 9. El SARIMA <em>airline</em> gana en las cinco métricas puntuales
        con un MASE de $0.621$ —su error medio en los doce horizontes es un $38\,\%$ menor que el del naïve estacional
        a un paso dentro del primer entrenamiento, la escala del Módulo 5— y le''')
    c("M10 · caso 2: cómo se evaluó la TRM", T1012,
      r'''        caminata aleatoria. Si eso es cierto, el pronóstico óptimo <em>es</em> el último valor y ningún método debería
        mejorarlo. Con $37$ orígenes y $h = 12$:</p>''',
      r'''        caminata aleatoria. Si eso es cierto, el pronóstico óptimo <em>es</em> el último valor y ningún método debería
        mejorarlo. La serie es la de los Capítulos 2 a 5, de enero de 2015 a junio de 2026 ($138$ meses); el primer
        origen, junio de 2022 ($T_0 = 90$), con $h = 12$ salen $37$ orígenes, y el MASE usa el naïve a un paso, porque
        la serie no tiene estación:</p>''')
    c("M10 · TRM: la cabecera dice la escala del MASE", T1012,
      r'''            <tr><th>Método</th><th>RMSE</th><th>MAE</th><th>MASE</th><th>Cobertura al $95\,\%$</th><th>Winkler $95\,\%$</th></tr>''',
      r'''            <tr><th>Método</th><th>RMSE</th><th>MAE</th><th>MASE (naïve a un paso)</th><th>Cobertura al $95\,\%$</th><th>Winkler $95\,\%$</th></tr>''')
    for metodo, antes, nuevo in [
        (r'''<td><strong>Naïve</strong></td><td>$\mathbf{379.30}$</td><td>$\mathbf{303.19}$</td><td>$\mathbf{1.173}$</td>''',
         None, r'''<td><strong>Naïve</strong></td><td>$\mathbf{379.30}$</td><td>$\mathbf{303.19}$</td><td>$\mathbf{3.654}$</td>'''),
        (r'''<td>ETS</td><td>$382.86$</td><td>$307.10$</td><td>$1.188$</td>''', None,
         r'''<td>ETS</td><td>$382.86$</td><td>$307.10$</td><td>$3.702$</td>'''),
        (r'''<td><code>auto.arima</code></td><td>$444.53$</td><td>$340.21$</td><td>$1.316$</td>''', None,
         r'''<td><code>auto.arima</code></td><td>$444.53$</td><td>$340.21$</td><td>$4.101$</td>'''),
        (r'''<td>Deriva</td><td>$456.81$</td><td>$354.25$</td><td>$1.371$</td>''', None,
         r'''<td>Deriva</td><td>$456.81$</td><td>$354.25$</td><td>$4.270$</td>'''),
        (r'''<td>Naïve estacional</td><td>$534.66$</td><td>$449.44$</td><td>$1.739$</td>''', None,
         r'''<td>Naïve estacional</td><td>$534.66$</td><td>$449.44$</td><td>$5.417$</td>'''),
        (r'''<td>Media</td><td>$792.46$</td><td>$718.74$</td><td>$2.781$</td>''', None,
         r'''<td>Media</td><td>$792.46$</td><td>$718.74$</td><td>$8.663$</td>'''),
    ]:
        c("M10 · TRM: MASE con el naïve a un paso · " + metodo[:30], T1012, metodo, nuevo)
    c("M10 · TRM: leyenda de ✓", T1012,
      r'''          orígenes y con la corrección de Harvey–Leybourne–Newbold, los $p$-valores son:</p>''',
      r'''          orígenes y con la corrección de Harvey–Leybourne–Newbold, los $p$-valores son (✓: el naïve gana con
          $p < 0.05$):</p>''')
    c("M10 · TRM: la nota de los MASE, con la escala de un paso y remisión al M5", T1012,
      r'''        <p><strong>Los MASE de esta tabla son todos mayores que $1$, y no es una contradicción.</strong> La escala
          es la del naïve <em>estacional</em> dentro del primer entrenamiento, como en el resto del capítulo: el MAE
          de las diferencias a doce meses dentro del entrenamiento (enero de 2015 a junio de 2022), $Q = 258.45$ (la del naïve a un paso
          sería $82.97$). En una caminata aleatoria el error del naïve a $h$ meses es una diferencia a $h$ meses, así
          que su MASE crece con el horizonte: aquí va de $0.43$ en $h = 1$ a $1.60$ en $h = 12$, y pasa de $1$ desde
          $h = 5$. Que a doce meses llegue a $1.60$ y no ronde el $1$ dice además que en los años evaluados la TRM se
          movió más que en el entrenamiento. Ninguna de las dos cosas significa «peor que el naïve»: comparar MASE
          entre métodos sigue siendo válido; leer el $1$ como frontera, no.</p>''',
      r'''        <p><strong>Los MASE de esta tabla pasan todos de $1$, y no es una contradicción</strong> (Módulo 5). La
          escala es la del naïve a un paso dentro del primer entrenamiento (enero de 2015 a junio de 2022),
          $Q = 82.97$, porque la TRM no tiene estación. En una caminata aleatoria el error del naïve a $h$ meses es
          una diferencia a $h$ meses, así que su MASE crece con el horizonte: aquí va de $1.33$ en $h = 1$ a $5.00$ en
          $h = 12$. Y que pase de $1$ ya a un mes vista dice que en los años evaluados la TRM se movió de un mes a otro
          más que en el entrenamiento: es la segunda condición del Módulo 5. Comparar MASE entre métodos sigue siendo
          válido; leer el $1$ como frontera, no. Con la escala del naïve estacional, la que <code>accuracy()</code>
          aplica por defecto a una serie mensual, $Q$ sería $258.45$ y todos los MASE de la tabla, unas tres veces
          menores: por eso hay que decir siempre cuál se usa.</p>''')
    c("M10 · Nilo: cómo se evaluó", T1012,
      r'''        ($122.28$). Repitiendo la evaluación sobre $36$ orígenes con $h = 5$, el orden se deshace. Pulsa las cabeceras
        de la tabla para verlo:</p>''',
      r'''        ($122.28$). Repitiendo la evaluación sobre $36$ orígenes, desde un primer origen en 1930 ($T_0 = 60$) y con
        $h = 5$, el orden se deshace (el MASE de la tabla usa el naïve a un paso: la serie es anual). Pulsa las
        cabeceras de la tabla para verlo:</p>''')
    c("M10 · Nilo: leyenda de ✓", T1012,
      r'''          $36$ orígenes, enfrentando el ARIMA$(1,1,1)$ a cada rival:</p>''',
      r'''          $36$ orígenes, enfrentando el ARIMA$(1,1,1)$ a cada rival (✓: el ARIMA gana con $p < 0.05$):</p>''')
    c("M10 · el resumen del capítulo, y el cierre hacia el M11", T1012,
      r'''#&gt; deriva: puesto 1 -> 4
print("ajustes del ARIMA que no convergieron:", len(no_convergen))
#&gt; ajustes del ARIMA que no convergieron: 0</code></pre>
        </div>
      </div>
    </div>
  </template>''',
      r'''#&gt; deriva: puesto 1 -> 4
print("ajustes del ARIMA que no convergieron:", len(no_convergen))
#&gt; ajustes del ARIMA que no convergieron: 0</code></pre>
        </div>
      </div>

      <h3>Resumen del capítulo</h3>

      <div class="diagram">
        <table>
          <thead>
            <tr><th>Idea</th><th>Dónde queda</th></tr>
          </thead>
          <tbody>
            <tr><td>Los residuales miden cómo describe el modelo lo que ya vio; para elegir hace falta el error de pronóstico, sobre datos que no participaron en nada.</td><td>Módulo 1</td></tr>
            <tr><td>Las referencias: todo error se lee frente al de un método que no estima nada: el naïve estacional si hay estación, el naïve si no. Un modelo que no les gana no vale la pena.</td><td>Módulo 2</td></tr>
            <tr><td>El RMSE premia la media de la distribución predictiva y el MAE, la mediana. La métrica se fija antes de mirar los resultados, por el costo del error.</td><td>Módulo 3</td></tr>
            <tr><td>El MAPE empuja el pronóstico hacia abajo y explota cerca del cero; el sMAPE no lo arregla.</td><td>Módulo 4</td></tr>
            <tr><td>El MASE divide el MAE por el error a un paso de la referencia en el primer entrenamiento. Sirve para comparar métodos y series; su $1$ solo es frontera con $h \le m$ ($h = 1$ si $m = 1$) y con un periodo de prueba no más difícil que el entrenamiento.</td><td>Módulo 5</td></tr>
            <tr><td>Fuga de información: una validación que no se aleja de los datos tanto como el pronóstico promete de más cuando el modelo tiene que extrapolar; elegir el modelo mirando la prueba la convierte en una validación más.</td><td>Módulo 6</td></tr>
            <tr><td>El origen móvil: muchas particiones, reajustando el modelo en cada origen con solo su pasado; el error se lee por horizonte.</td><td>Módulo 7</td></tr>
            <tr><td>El backtesting: todos los métodos sobre los mismos orígenes; una diferencia de RMSE no es un resultado hasta que Diebold–Mariano la distingue del azar.</td><td>Módulo 8</td></tr>
            <tr><td>El intervalo se mide con la cobertura a dos niveles y con el puntaje de Winkler, que junta el ancho y el fallo; el sesgo hunde el nivel estrecho antes que el ancho.</td><td>Módulo 9</td></tr>
            <tr><td>Con el mismo procedimiento, el modelo gana con matices (AirPassengers), nadie vence al naïve (TRM) y la partición única corona al peor (Nilo).</td><td>Módulo 10</td></tr>
          </tbody>
        </table>
      </div>

      <p>El protocolo del Módulo 7 junta todo esto en cinco etapas. El Módulo 11 lo convierte en una lista de
        verificación para un análisis ajeno, lo haya escrito una persona o un asistente de IA, y el Módulo 12, en las
        exigencias del proyecto.</p>
    </div>
  </template>''')

    # ================================================================ M11 (solo lo de fecha: el taller es de la R5)
    c("M11 · sin la semana 15 ni la frase del enunciado", T1012,
      r'''      <p>La semana 15 del curso es un taller de pronóstico asistido por IA, y su enunciado dice «cada paso verificado
        formalmente por el estudiante». Este módulo es ese verificador. No trata sobre si conviene usar asistentes''',
      r'''      <p>Un análisis de pronóstico hecho con ayuda de un asistente de IA tiene que quedar verificado, paso a paso, por
        quien lo firma. Este módulo es ese verificador. No trata sobre si conviene usar asistentes''')

    c("M11 · cierre hacia el M12", T1012,
      r'''# Regla practica, valida en los dos lenguajes: antes de leer una tabla de
# AIC/AICc/BIC, comprobar que la columna del numero de observaciones es
# constante. Si no lo es, la tabla no se puede ordenar.</code></pre>
        </div>
      </div>
    </div>
  </template>''',
      r'''# Regla practica, valida en los dos lenguajes: antes de leer una tabla de
# AIC/AICc/BIC, comprobar que la columna del numero de observaciones es
# constante. Si no lo es, la tabla no se puede ordenar.</code></pre>
        </div>
      </div>

      <p>La lista sirve igual para un trabajo propio. El Módulo 12 la aplica al proyecto de pronóstico del curso, junto
        con las demás exigencias del informe.</p>
    </div>
  </template>''')

    # ================================================================ M12
    c("M12 · el proyecto, sin fecha", T1012,
      r'''      <p>El proyecto pide elegir una serie real, modelarla y pronosticarla. Los seis puntos siguientes son los que
        distinguen un trabajo defendible de uno que solo tiene números.</p>''',
      r'''      <p>El proyecto de pronóstico del curso consiste en elegir una serie real, modelarla y pronosticarla. Los seis
        puntos siguientes —el protocolo del Módulo 7, aplicado a un informe— son los que distinguen un trabajo
        defendible de uno que solo tiene números.</p>''')
    c("M12 · el calendario vive en la portada y en la guía", T1012,
      r'''        <p style="margin:0;"><strong>Las fechas, las reglas y la rúbrica</strong> del proyecto están en la
          <a href="proyecto-pronostico-corte-iii.html">guía del proyecto de pronóstico</a>, con la plantilla del
          informe y la opción de presentar un solo proyecto con Estadística Espacial.</p>''',
      r'''        <p style="margin:0;"><strong>Las reglas y la rúbrica</strong> del proyecto están en la
          <a href="proyecto-pronostico-corte-iii.html">guía del proyecto de pronóstico</a>, con la plantilla del
          informe, las modalidades de presentación —entre ellas, el proyecto conjunto con Estadística Espacial— y las
          fechas de cada semestre.</p>''')
    c("M12 · la autoevaluación no cubre los doce módulos", T1012,
      r'''        <p>Ocho preguntas sobre los doce módulos. Al primer fallo verás una pista y podrás reintentar; al segundo,''',
      r'''        <p>Ocho preguntas sobre el capítulo. Al primer fallo verás una pista y podrás reintentar; al segundo,''')
