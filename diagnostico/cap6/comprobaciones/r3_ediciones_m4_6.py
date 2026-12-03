"""R3 · Módulos 4 a 6 (`templates_4_6.html`).

D5 (un solo MASE): el M5 declara una vez la escala del capítulo (Q del primer entrenamiento; m = 12 en las series con
estación, m = 1 —el naïve a un paso— en las que no la tienen) y presenta la regla «MASE < 1» con su condición (a un
paso y con la escala dentro de muestra), con el primer ejemplo del módulo partido por años de prueba; la R1 había
dejado dos notas que decían media cosa cada una: quedan en una. D7: el M4 hace el sMAPE también en R; voz; el
«Trampa real encontrada auditando este capítulo» se retira; el M6 dice qué tramos son la validación y el bloque
posterior. Cada módulo cierra apuntando al siguiente."""


def registra(c, mover, entre, despues, esc, T46, **_):
    # ================================================================ M4
    c("M4 · voz en «Cuándo sí usar el MAPE»", T46,
      r'''          y coincide en el orden con las demás métricas. La regla es sencilla: mira el mínimo de la serie de prueba
          antes de calcularlo.</p>''',
      r'''          y coincide en el orden con las demás métricas. La regla es sencilla: antes de calcularlo, se mira el mínimo
          de la serie de prueba.</p>''')
    c("M4 · el sMAPE y su asimetría, también en R", T46,
      esc(r'''sum(abs(as.numeric(ret)) < 0.1)      # meses con retorno casi nulo
#> [1] 6''') + "</code></pre>",
      esc(r'''sum(abs(as.numeric(ret)) < 0.1)      # meses con retorno casi nulo
#> [1] 6

# El sMAPE tampoco: mismo pronostico, valor comodo y sin sentido igual
round(200 * mean(abs(te - p) / (abs(te) + abs(p))), 4)
#> [1] 168.2965
# Y su asimetria se ve en UNA sola observacion: con el valor real fijo en 100,
# quedarse 50 por debajo cuesta mas que pasarse 50 por arriba
round(c(abajo = 200 * 50 / (100 + 50), arriba = 200 * 50 / (100 + 150)), 4)
#>   abajo  arriba
#> 66.6667 40.0000''') + "</code></pre>")
    c("M4 · cierre hacia el M5", T46,
      r'''# intercambiado (real 100 y pronostico 200, o al reves), que no es lo que
# decide quien pronostica: el valor real no lo elige el.</code></pre>
        </div>
      </div>
    </div>
  </template>''',
      r'''# intercambiado (real 100 y pronostico 200, o al reves), que no es lo que
# decide quien pronostica: el valor real no lo elige el.</code></pre>
        </div>
      </div>

      <p>El porcentaje quita las unidades, pero pone el valor observado en el denominador, y de ahí salen sus dos
        fallos. El Módulo 5 quita las unidades dividiendo por otra cosa: el error de un método de referencia.</p>
    </div>
  </template>''')

    # ================================================================ M5
    c("M5 · el objetivo ya no promete leer el 1 «sin dudar»", T46,
      r'''            <p class="text-gray-600 text-sm" style="margin:0;">Manejar la métrica que resuelve a la vez los dos
              problemas anteriores, y leer su valor sin dudar: $\text{MASE} < 1$ significa algo concreto.</p>''',
      r'''            <p class="text-gray-600 text-sm" style="margin:0;">Manejar la métrica que resuelve a la vez los dos
              problemas anteriores, y leer su valor sabiendo qué compara: un MASE menor que $1$ dice algo concreto, y
              solo eso.</p>''')
    c("M5 · la regla de MASE < 1, con su condición, en la definición", T46,
      r'''        <p style="margin-bottom:0;">$\text{MASE} < 1$ significa que el método comete, en promedio, menos error
          pronosticando el futuro del que comete el naïve estacional prediciendo un paso dentro del pasado.</p>''',
      r'''        <p style="margin-bottom:0;">$Q$ es el error que comete el naïve estacional pronosticando <em>un paso</em>
          dentro del entrenamiento: cada mes, con el mismo mes del año anterior. Así que $\text{MASE} < 1$ significa que
          el método comete, en promedio, menos error del que cometía esa referencia a un paso <em>en el pasado</em>.
          Leerlo como «le gana a la referencia» solo vale con dos condiciones. La primera, que el horizonte no pase del
          que mide la escala: con la escala estacional, $h \le m$, porque hasta ahí el naïve estacional hace el mismo
          pronóstico que mide $Q$ (cada mes, con el del último año observado); con $m = 1$, solo $h = 1$, porque el
          error del naïve crece con el horizonte. La segunda, que el periodo de prueba no sea más difícil que el de
          entrenamiento, porque la escala se midió dentro de la muestra.</p>''')
    c("M5 · una sola escala para todo el capítulo (las dos notas de la R1, en una)", T46,
      r'''        <p><strong>Por qué el denominador va sobre el entrenamiento y no sobre la prueba.</strong> Si $Q$ se calculara
          sobre el conjunto de prueba, cambiaría con cada partición y el MASE dejaría de ser comparable entre orígenes:
          justo lo que se necesita para promediarlo en el Módulo 7. Fijándolo en el entrenamiento, $Q$ depende solo de
          los datos con que se entrena; pero con ventana expansiva el entrenamiento crece de un origen a otro y $Q$
          también: en AirPassengers vale $23.02$ con los $72$ primeros meses y $30.45$ con los $132$ primeros. Por eso,
          cuando promedia el MASE sobre muchos orígenes, este capítulo usa la $Q$ del <em>primer</em> entrenamiento,
          la misma para todos los métodos y todos los orígenes: así viven en la misma escala.</p>''',
      r'''        <p><strong>Una sola escala para todo el capítulo.</strong> Si $Q$ se calculara sobre el conjunto de prueba,
          cambiaría con cada partición y el MASE dejaría de ser comparable entre orígenes, que es justo lo que hace falta
          para promediarlo en el Módulo 7. Calculada sobre el entrenamiento depende solo de los datos con que se entrena,
          pero con ventana expansiva el entrenamiento crece de un origen a otro y $Q$ también: en AirPassengers vale
          $23.02$ con los $72$ primeros meses, $28.57$ con los $120$ del bloque de abajo y $30.45$ con los $132$
          primeros. Por eso el capítulo la fija una vez: $Q$ se calcula sobre el <strong>primer entrenamiento</strong>
          —el de la partición, si hay una sola; el del primer origen, si hay muchos— y es la misma para todos los
          métodos y todos los orígenes. Con $m = 12$ en las series con estación, como AirPassengers, y con $m = 1$
          —el <strong>naïve a un paso</strong>— en las que no la tienen: los retornos de la TRM del Módulo 4, la TRM en
          niveles y el Nilo, que es anual, del Módulo 10. Donde se usa $m = 1$, se dice.</p>''')
    c("M5 · la trampa de accuracy(), sin la frase meta y en voz impersonal", T46,
      r'''        <p><strong>Trampa real encontrada auditando este capítulo: <code>accuracy()</code> cambia la definición del
          MASE según la clase del conjunto de prueba.</strong>''',
      r'''        <p><strong>Una trampa de <code>accuracy()</code>: cambia la definición del MASE según la clase del conjunto
          de prueba.</strong>''')
    c("M5 · la trampa: voz y la escala que se pide", T46,
      r'''          $3.2153$. Un <strong>$28.9\,\%$</strong> de diferencia, sin ningún aviso, por un cambio de tipo que parece
          cosmético. Comprueba siempre que tu conjunto de prueba conserva la frecuencia.</p>''',
      r'''          $3.2153$. Un <strong>$28.9\,\%$</strong> de diferencia, sin ningún aviso, por un cambio de tipo que parece
          cosmético. Conviene comprobar siempre que el conjunto de prueba conserva la frecuencia. Y la escala se puede
          pedir de forma explícita: <code>accuracy(fc, prueba, d = 1, D = 0)</code> usa el naïve a un paso, que es la
          que el capítulo aplica a una serie mensual sin estación como la TRM; sin esos argumentos, a una serie mensual
          le aplicaría la del naïve estacional.</p>''')
    c("M5 · qué dice, y qué no, un MASE menor que 1 (antes de la tabla resumen)", T46,
      r'''      <div class="diagram">
        <table>
          <thead>
            <tr><th>Métrica</th><th>Unidades</th><th>Cero en el denominador</th><th>Comparable entre series</th><th>Cuándo usarla</th></tr>''',
      r'''      <h3>Qué dice, y qué no, un MASE menor que $1$</h3>

      <p>El bloque de abajo calcula el MASE del propio naïve estacional sobre 1959–1960: $2.4935$. La referencia que
        define la escala saca más de $1$, y no hay contradicción: su error fuera de muestra no es su error a un paso
        dentro del entrenamiento. Partido por años de prueba se ven las dos condiciones de la definición. El primer año
        (de $h = 1$ a $h = 12$, dentro de $h \le m$) es el mismo tipo de pronóstico que mide $Q$, cada mes con el del
        año anterior, y da $1.6565$: de 1958 a 1959 la serie cambió un $66\,\%$ más que en un año típico del
        entrenamiento, y es la segunda condición la que falla. El segundo (de $h = 13$ a $h = 24$, que repite 1958 dos
        años después) da $3.3305$: ahí falla también la primera.</p>

      <p>Dentro de $h \le m$, en cambio, el horizonte no cuenta. Sobre los $61$ orígenes del Módulo 7, con la $Q$ de
        sus $72$ primeros meses, el MASE del naïve estacional se queda entre $1.645$ y $1.711$ de $h = 1$ a
        $h = 12$ (el bloque lo calcula): lo que lo aleja de $1$ no es el horizonte sino que la serie crece, y con ella
        sus cambios de un año a otro.</p>

      <p>Por eso el MASE sirve para <strong>comparar métodos entre sí y entre series</strong> —con la misma escala, el
        menor es el mejor— y no para leer el $1$ como una frontera fuera de esas dos condiciones. El Módulo 10 vuelve
        sobre ello con la TRM, donde todos los MASE pasan de $1$.</p>

      <div class="diagram">
        <table>
          <thead>
            <tr><th>Métrica</th><th>Unidades</th><th>Cero en el denominador</th><th>Comparable entre series</th><th>Cuándo usarla</th></tr>''')
    c("M5 · el bloque parte el MASE de la referencia por años y pide la escala", T46,
      esc(r'''round(c(Q = Q, MAE = mean(abs(e)), MASE = mean(abs(e)) / Q), 4)
#>       Q     MAE    MASE
#> 28.5741 71.2500  2.4935
'''),
      esc(r'''round(c(Q = Q, MAE = mean(abs(e)), MASE = mean(abs(e)) / Q), 4)
#>       Q     MAE    MASE
#> 28.5741 71.2500  2.4935

# El MASE de la propia referencia, partido por anos de prueba
round(c(h1a12 = mean(abs(e[1:12])) / Q, h13a24 = mean(abs(e[13:24])) / Q), 4)
#>  h1a12 h13a24
#> 1.6565 3.3305

# Dentro de h <= m el horizonte no cuenta: la misma referencia en los 61
# origenes del Modulo 7, con la Q de sus 72 primeros meses
e_sn <- tsCV(AirPassengers, function(y, h) snaive(y, h = h), h = 12, initial = 71)
e_sn <- e_sn[which(rowSums(!is.na(e_sn)) == 12), ]
Q72 <- mean(abs(diff(as.numeric(window(AirPassengers, end = c(1954, 12))), lag = 12)))
round(range(colMeans(abs(e_sn)) / Q72), 3)       # el MASE de h = 1 a h = 12
#> [1] 1.645 1.711
'''))
    c("M5 · el bloque: la escala del naïve a un paso, pedida", T46,
      esc(r'''round(mean(abs(diff(as.numeric(tr), lag = 1))), 4)   # el otro denominador
#> [1] 22.1597
'''),
      esc(r'''round(mean(abs(diff(as.numeric(tr), lag = 1))), 4)   # el otro denominador
#> [1] 22.1597
# La escala se puede pedir: d = 1, D = 0 es el naive a un paso
round(accuracy(fc, te_ts, d = 1, D = 0)["Test set", "MASE"], 4)
#> [1] 3.2153
'''))
    c("M5 · cierre hacia el M6", T46,
      r'''print("MASE con m=1 :", round(metricas(te, snaive, tr, 1)["MASE"], 4))
#&gt; MASE con m=1 : 3.2153</code></pre>
        </div>
      </div>
    </div>
  </template>''',
      r'''print("MASE con m=1 :", round(metricas(te, snaive, tr, 1)["MASE"], 4))
#&gt; MASE con m=1 : 3.2153</code></pre>
        </div>
      </div>

      <p>Con las métricas definidas falta lo que decide si se pueden creer: sobre qué datos se calculan. El
        Módulo 6 muestra cuándo una validación promete un error que no va a ocurrir.</p>
    </div>
  </template>''')

    # ================================================================ M6
    c("M6 · la selección: qué tramo es cada cosa", T46,
      r'''        decisión, así que ya no es una prueba. Con los $36$ modelos SARIMA de la rejilla del Capítulo 5, todos con
        $d = 1$ y $D = 1$:</p>''',
      r'''        decisión, así que ya no es una prueba. Con los $36$ modelos SARIMA de la rejilla del Capítulo 5, todos con
        $d = 1$ y $D = 1$, estimados con los datos de 1949-01 a 1956-12, elegidos por su RMSE sobre 1957-01 a
        1958-12 (la validación) y comprobados sobre 1959-01 a 1960-12 (el bloque posterior, tras reajustarlos con todo
        lo anterior):</p>''')
    c("M6 · el 43.18 es el del Módulo 1", T46,
      r'''        SARIMA$(0,1,1)(0,1,1)_{12}$, el <em>airline</em>, que da $43.18$ sobre el bloque nuevo, mejor que el promedio''',
      r'''        SARIMA$(0,1,1)(0,1,1)_{12}$, el <em>airline</em>, que da $43.18$ sobre el bloque nuevo —el mismo error de
        1959–1960 que midió el bloque del Módulo 1—, mejor que el promedio''')
    c("M6 · la nota de los tres conjuntos deja el puente para el cierre", T46,
      r'''          usada una sola vez y al final. En series de tiempo los tres van en orden cronológico, nunca al azar. El
          Módulo 7 lleva esta idea a su forma útil: en lugar de una partición, muchas.</p>''',
      r'''          usada una sola vez y al final. En series de tiempo los tres van en orden cronológico, nunca al azar.</p>''')
    c("M6 · cierre hacia el M7", T46,
      r'''# el numero que promete el k-fold aleatorio depende de la semilla, y el
# error real no.</code></pre>
        </div>
      </div>
    </div>
  </template>''',
      r'''# el numero que promete el k-fold aleatorio depende de la semilla, y el
# error real no.</code></pre>
        </div>
      </div>

      <p>Una partición temporal es honesta, pero da un solo número sobre un solo tramo. El Módulo 7 la lleva a su
        forma útil: en lugar de una partición, muchas.</p>
    </div>
  </template>''')
