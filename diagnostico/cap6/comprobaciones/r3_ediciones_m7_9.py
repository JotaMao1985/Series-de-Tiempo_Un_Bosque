"""R3 · Módulos 7 a 9 (`templates_7_9.html`).

D7: el M7 deja de remitir al sílabo y enlaza con el M1; el ciclo se presenta como protocolo y mapa, diciendo dónde
se definen la cobertura, el Winkler y `dm.test`; las dos cifras de `tsCV` que no imprimía ningún bloque salen del
bloque. El M8 nombra sus ocho métodos y de dónde viene cada uno, define la cobertura donde la usa y da la leyenda de
✓ y ✗. El M9 define el «sesgo relativo» antes de la tabla, parte el párrafo más denso, concilia su resultado con la
advertencia del Capítulo 4 y su bloque de R calcula la curtosis y la asimetría que cita la prosa. Cada módulo cierra
apuntando al siguiente."""


def registra(c, mover, entre, despues, esc, T79, **_):
    # ================================================================ M7
    c("M7 · entrada: enlaza con el M1 y deja el sílabo", T79,
      r'''      <p>Una partición única produce un número con una varianza enorme. La solución es no quedarse con una: se recorre''',
      r'''      <p>Una partición única produce un número con una varianza enorme: en el simulador del Módulo 1, el mismo modelo
        dio un RMSE fuera de muestra de entre $6.8$ y $32.0$ según el origen. La solución es no quedarse con uno: se recorre''')
    c("M7 · sin el sílabo", T79,
      r'''        cross-validation</em>), y es lo que el syllabus del curso contrapone a la validación cruzada estándar.</p>''',
      r'''        cross-validation</em>), la alternativa temporal a la validación cruzada aleatoria del Módulo 6.</p>''')
    c("M7 · la tabla de ventanas dice qué escala usa su MASE", T79,
      r'''            <tr><th>Ventana</th><th>RMSE global</th><th>MAE</th><th>MASE</th><th>RMSE en $h=1$</th><th>RMSE en $h=12$</th></tr>''',
      r'''            <tr><th>Ventana</th><th>RMSE global</th><th>MAE</th><th>MASE ($Q$ del primer origen)</th><th>RMSE en $h=1$</th><th>RMSE en $h=12$</th></tr>''')
    c("M7 · el ciclo, como protocolo y como mapa", T79,
      r'''      <h3>El protocolo completo</h3>

      <!--CICLO:evaluacion-honesta-->''',
      r'''      <h3>El protocolo, en cinco etapas</h3>

      <p>El ciclo reúne en cinco etapas el procedimiento que el resto del capítulo va completando. Las etapas 1 y 2 usan
        los Módulos 2 a 5, y la 3 es este módulo. La 4 mide además el intervalo, con la <strong>cobertura</strong>
        —la proporción de veces que el valor observado cae dentro— y el <strong>puntaje de Winkler</strong>, que define
        el Módulo 9; y la 5 contrasta la diferencia entre dos métodos con la prueba de Diebold–Mariano
        (<code>dm.test</code> en R), que es el Módulo 8. Se puede leer ahora como mapa y volver a él con el resumen del
        capítulo, al final del Módulo 10.</p>

      <!--CICLO:evaluacion-honesta-->''')
    c("M7 · las dos cifras de tsCV, con lo que mide cada una", T79,
      r'''          completas, <code>tsCV</code> reproduce exactamente el $18.9154$ de la tabla; con
          <code>initial = 72</code> da $18.9422$ y sin filtrar filas, $18.7674$.</p>''',
      r'''          completas, <code>tsCV</code> reproduce exactamente el $18.9154$ de la tabla; con
          <code>initial = 72</code> da $18.9422$ con las filas completas, que son $60$, y $18.7674$ sin filtrarlas.</p>''')
    c("M7 · el bloque imprime las dos cifras de initial = 72", T79,
      esc(r'''e72 <- tsCV(AirPassengers, f_sarima, h = 12, initial = 72)
min(which(rowSums(!is.na(e72)) > 0))     #> [1] 73    <- initial = 72 empieza en 73
'''),
      esc(r'''e72 <- tsCV(AirPassengers, f_sarima, h = 12, initial = 72)
min(which(rowSums(!is.na(e72)) > 0))     #> [1] 73    <- initial = 72 empieza en 73
e72b <- e72[which(rowSums(!is.na(e72)) == 12), ]
c(origenes = nrow(e72b), completas = round(sqrt(mean(e72b^2)), 4),
  sin_filtrar = round(sqrt(mean(e72^2, na.rm = TRUE)), 4))
#>    origenes   completas sin_filtrar
#>     60.0000     18.9422     18.7674
'''))
    c("M7 · cierre hacia el M8", T79,
      r'''# R da 18.9154 y 16.8123: coinciden en las cuatro primeras cifras, pese a la
# inicializacion difusa del filtro de statsmodels que el Capitulo 5
# documento. Sobre 61 reajustes el efecto se diluye por completo.</code></pre>
        </div>
      </div>
    </div>
  </template>''',
      r'''# R da 18.9154 y 16.8123: coinciden en las cuatro primeras cifras, pese a la
# inicializacion difusa del filtro de statsmodels que el Capitulo 5
# documento. Sobre 61 reajustes el efecto se diluye por completo.</code></pre>
        </div>
      </div>

      <p>El origen móvil da, para cada método, un error por horizonte. Con varios métodos sobre los mismos orígenes ya
        se pueden comparar, y preguntarse si la diferencia entre ellos es real: es el Módulo 8.</p>
    </div>
  </template>''')

    # ================================================================ M8
    c("M8 · los ocho métodos, con nombre y procedencia; la cobertura, definida donde se usa", T79,
      r'''        orígenes</strong>. A eso se le llama <strong>backtesting</strong>. La tabla siguiente lo hace con ocho métodos
        sobre los $61$ orígenes de AirPassengers, $h = 12$.</p>''',
      r'''        orígenes</strong>. A eso se le llama <strong>backtesting</strong>. La tabla siguiente lo hace sobre los $61$
        orígenes de AirPassengers, $h = 12$, con ocho métodos: las cuatro referencias del Módulo 2 (media, naïve, naïve
        estacional y deriva), el SARIMA <em>airline</em>, y tres que vienen de capítulos anteriores, el ETS sobre el
        logaritmo (Capítulo 5, Módulo 11), STL + ARIMA (Capítulo 5, Módulo 10) y <code>auto.arima</code> (Capítulo 4,
        Módulo 7). Las columnas de cobertura y de Winkler miden el intervalo y las define el Módulo 9; para leer esta
        tabla basta saber que la <strong>cobertura del $95\,\%$</strong> es la proporción de valores observados que
        cayeron dentro del intervalo del $95\,\%$, y que debería rondar ese $95\,\%$.</p>''')
    c("M8 · leyenda de ✓ y ✗", T79,
      r'''        <div class="simulador-lectura"></div>
      </div>

      <div class="diagram">
        <table>
          <thead>
            <tr><th>SARIMA contra</th>''',
      r'''        <div class="simulador-lectura"></div>
      </div>

      <p>En la tabla, ✓ marca que el SARIMA gana con $p < 0.05$ y ✗ que pierde con $p < 0.05$; sin marca, la diferencia
        no se distingue del azar a ese nivel.</p>

      <div class="diagram">
        <table>
          <thead>
            <tr><th>SARIMA contra</th>''')
    c("M8 · cierre hacia el M9", T79,
      r'''#&gt; sesgo 3: rechaza en 100 de 2000
#&gt; sesgo 0: rechaza en 93 de 2000</code></pre>
        </div>
      </div>
    </div>
  </template>''',
      r'''#&gt; sesgo 3: rechaza en 100 de 2000
#&gt; sesgo 0: rechaza en 93 de 2000</code></pre>
        </div>
      </div>

      <p>Hasta aquí todo se ha medido sobre el pronóstico puntual. El Módulo 9 mide el intervalo, la otra mitad de lo
        que entrega un modelo, y la que en la tabla de este módulo ya ordenaba distinto.</p>
    </div>
  </template>''')

    # ================================================================ M9
    c("M9 · la sigla FPP3, presentada", T79,
      r'''        <p>El <strong>puntaje de Winkler</strong> (<em>Winkler score</em>, FPP3 secc. 5.9) penaliza a la vez el ancho''',
      r'''        <p>El <strong>puntaje de Winkler</strong> (<em>Winkler score</em>; FPP3, el primer texto de las Lecturas del
          Módulo 12, secc. 5.9) penaliza a la vez el ancho''')
    c("M9 · el sesgo relativo, definido antes de la tabla", T79,
      r'''        <div class="simulador-lectura"></div>
      </div>

      <div class="diagram">
        <table>
          <thead>
            <tr><th>Método</th><th>Sesgo relativo $\overline{e}/\text{RMSE}$</th>''',
      r'''        <div class="simulador-lectura"></div>
      </div>

      <p>La tabla resume los $61$ orígenes. Su segunda columna es el <strong>sesgo relativo</strong>: la media de los
        errores dividida por su RMSE, $\overline{e}/\text{RMSE}$. Vale $0$ si los errores se compensan y se acerca a
        $+1$ o a $-1$ cuanto más del error es un desplazamiento en un mismo sentido.</p>

      <div class="diagram">
        <table>
          <thead>
            <tr><th>Método</th><th>Sesgo relativo $\overline{e}/\text{RMSE}$</th>''')
    c("M9 · el primer hallazgo, partido en dos", T79,
      r'''        $\pm 1.28\sigma$ se queda del lado equivocado y la de $\pm 1.96\sigma$ todavía alcanza. <strong>Comprobar solo el nivel del
        $95\,\%$ habría dado por bueno un intervalo que falla estrepitosamente al $80\,\%$.</strong> Y no es un
        problema de un horizonte concreto: la cobertura al $80\,\%$ del naïve estacional se queda entre el $44\,\%$ y
        el $48\,\%$ en los doce. Un sesgo pequeño tampoco basta: la deriva, con $+0.07$, cubre el $63.4\,\%$ al''',
      r'''        $\pm 1.28\sigma$ se queda del lado equivocado y la de $\pm 1.96\sigma$ todavía alcanza. <strong>Comprobar solo el nivel del
        $95\,\%$ habría dado por bueno un intervalo que falla estrepitosamente al $80\,\%$.</strong> Y no es un
        problema de un horizonte concreto: la cobertura al $80\,\%$ del naïve estacional se queda entre el $44\,\%$ y
        el $48\,\%$ en los doce.</p>

      <p>Un sesgo pequeño tampoco basta: la deriva, con $+0.07$, cubre el $63.4\,\%$ al''')
    c("M9 · el segundo hallazgo, frente a la advertencia del Capítulo 4", T79,
      r'''        cuando prometen el $95\,\%$ y el $91.7\,\%$ cuando prometen el $80\,\%$. Sobrestima su propia incertidumbre.
        El mejor calibrado es el ETS ($94.3\,\%$), que pronostica claramente peor.</p>''',
      r'''        cuando prometen el $95\,\%$ y el $91.7\,\%$ cuando prometen el $80\,\%$. Sobrestima su propia incertidumbre.
        El mejor calibrado es el ETS ($94.3\,\%$), que pronostica claramente peor. El Capítulo 4 advirtió que estos
        intervalos tienden a quedar demasiado estrechos, porque no incluyen la incertidumbre de haber estimado los
        parámetros ni la de haber elegido el modelo. Los dos niveles no lo confirman sin más: al $95\,\%$, tres de los
        cuatro modelos quedan algo por debajo —el ETS en el $94.3\,\%$, STL + ARIMA en el $93.6\,\%$ y
        <code>auto.arima</code> en el $92.1\,\%$— y el SARIMA se pasa ($98.4\,\%$); al $80\,\%$, los cuatro cubren
        de más ($82.5$, $81.1$, $82.7$ y $91.7\,\%$). La advertencia dice hacia dónde puede fallar el intervalo;
        cuánto, y en qué sentido, en una serie y a un nivel concretos, solo lo dice la cobertura medida.</p>''')
    c("M9 · el bloque de R calcula la curtosis y la asimetría que cita la prosa", T79,
      esc(r'''#> airline    nilo     trm
#>  0.1674  0.7312  0.0006''') + "</code></pre>",
      esc(r'''#> airline    nilo     trm
#>  0.1674  0.7312  0.0006

# Las colas de la TRM: curtosis (3 en una normal) y asimetria de los residuales
r <- residuals(Arima(trm, order = c(0, 1, 0)))
z <- (r - mean(r)) / sd(r)
round(c(curtosis = mean(z^4), asimetria = mean(z^3)), 4)
#>  curtosis asimetria
#>    5.0532    0.7560''') + "</code></pre>")
    c("M9 · cierre hacia el M10", T79,
      r'''# R da curtosis 5.0532 y Shapiro 0.0006 sobre los mismos datos: residuals()
# de un ARIMA(0,1,0) devuelve n = 138 valores y np.diff devuelve 137, porque
# el primero de R es el arranque del filtro. La conclusion es la misma.</code></pre>
        </div>
      </div>
    </div>
  </template>''',
      r'''# R da curtosis 5.0532 y Shapiro 0.0006 sobre los mismos datos: residuals()
# de un ARIMA(0,1,0) devuelve n = 138 valores y np.diff devuelve 137, porque
# el primero de R es el arranque del filtro. La conclusion es la misma.</code></pre>
        </div>
      </div>

      <p>Con el punto y el intervalo medidos sobre una serie, queda ver qué pasa al cambiar de serie. El Módulo 10
        aplica el mismo procedimiento a tres que terminan de tres maneras distintas.</p>
    </div>
  </template>''')
