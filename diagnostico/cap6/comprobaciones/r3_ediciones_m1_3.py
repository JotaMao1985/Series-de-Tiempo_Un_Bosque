"""R3 · Módulos 1 a 3 (`templates_1_3.html`).

D7: RMSE, MAE, MAPE y MASE se anuncian en el M1, donde aparecen por primera vez, con su módulo; «origen» se define en
el M1 y el simulador deja de llamarlo «corte»; la doble razón del M1 (1.86 frente a 4.888) se explica; «las tres
primeras preguntas»; voz («Llamemos», «tu modelo»); el M3 gana un párrafo de entrada, el índice de sus errores se
enlaza con el del M1, los diez orígenes en conflicto se describen como lo que son (dos racimos) y la pestaña de R
hace también la demostración de la lognormal. Cada módulo cierra apuntando al siguiente."""


def registra(c, mover, entre, despues, esc, T13, **_):
    # ================================================================ M1
    c("M1 · las cuatro métricas y «origen», anunciados donde aparecen", T13,
      r'''      <h3>Cuánto se diferencian, medido</h3>

      <p>Sobre $\log(\text{AirPassengers})$ con el modelo <em>airline</em> del Capítulo 5, el RMSE de los residuales
        del modelo ajustado con la serie completa es $10.155$ pasajeros. El RMSE de sus pronósticos a doce meses,
        evaluado como enseñará el Módulo 7, es $18.92$: <strong>$1.86$ veces mayor</strong>. Y esa razón no es una
        constante que se pueda corregir con un factor; depende del tramo.</p>''',
      r'''      <h3>Cuánto se diferencian, medido</h3>

      <p>Para medirlo hacen falta las métricas de error, que este capítulo define una a una: el <strong>RMSE</strong>
        (raíz del error cuadrático medio) y el <strong>MAE</strong> (error absoluto medio), en las unidades de la serie,
        en el Módulo 3; el <strong>MAPE</strong>, en porcentaje, en el Módulo 4; y el <strong>MASE</strong>, que divide
        el error por el de un método de referencia, en el Módulo 5. Hasta entonces basta saber que las cuatro resumen
        en un número el tamaño típico de los errores, y que cuanto menor, mejor.</p>

      <p>Sobre $\log(\text{AirPassengers})$ con el modelo <em>airline</em> del Capítulo 5, el RMSE de los residuales
        del modelo ajustado con la serie completa es $10.155$ pasajeros. El RMSE de sus pronósticos a doce meses es
        $18.92$: <strong>$1.86$ veces mayor</strong>. Ese $18.92$ no sale de un solo pronóstico sino de repetirlo
        desde $61$ <strong>orígenes</strong> distintos —el <strong>origen</strong> de un pronóstico es el último
        dato que el modelo conoce antes de pronosticar—, que es lo que enseña el Módulo 7. Y esa razón no es una
        constante que se pueda corregir con un factor; depende del tramo. En el simulador, el origen es el final del
        entrenamiento.</p>''')
    c("M1 · simulador: «corte» → «origen»", T13,
      r'''        <p class="simulador-intro">Mueve el corte de entrenamiento. A la izquierda de la línea vertical discontinua (el
          corte) el modelo está describiendo datos que usó para estimarse; a la derecha está pronosticando. Fíjate en que el error de la
          izquierda apenas se mueve —oscila entre $7.7$ y $9.0$ en todos los cortes— mientras que el de la derecha va
          de $6.8$ a $32.0$.''',
      r'''        <p class="simulador-intro">Mueve el origen, el final del entrenamiento. A la izquierda de la línea vertical
          discontinua (el origen) el modelo está describiendo datos que usó para estimarse; a la derecha está
          pronosticando. Fíjate en que el error de la izquierda apenas se mueve —oscila entre $7.7$ y $9.0$ en todos
          los orígenes— mientras que el de la derecha va de $6.8$ a $32.0$.''')
    c("M1 · nota: «corte» → «origen»", T13,
      r'''        <p><strong>Un corte en el que el pronóstico gana.</strong> Con el corte en 1955-12 la razón vale $0.845$: el''',
      r'''        <p><strong>Un origen en el que el pronóstico gana.</strong> Con el origen en 1955-12 la razón vale $0.845$: el''')
    c("M1 · nota: «de los 11 cortes»", T13,
      r'''          Que ocurra en $1$ de los $11$ cortes es exactamente''',
      r'''          Que ocurra en $1$ de los $11$ orígenes es exactamente''')
    c("M1 · «las tres primeras preguntas no implican la tercera»", T13,
      r'''      <p>Las tres primeras preguntas no implican la tercera. En el Capítulo 5''',
      r'''      <p>Las dos primeras preguntas no responden la tercera. En el Capítulo 5''')
    c("M1 · el bloque mide otra pareja: se dice antes de leerlo", T13,
      r'''        puede acertar en otro. Solo midiendo el error de pronóstico muchas veces se separa una cosa de la otra.</p>

      <div class="code-tabs">
        <div class="code-tabs-nav" role="tablist" aria-label="Residuales frente a errores de pronóstico">''',
      r'''        puede acertar en otro. Solo midiendo el error de pronóstico muchas veces se separa una cosa de la otra.</p>

      <p>El bloque siguiente hace la cuenta con un solo origen —entrenamiento hasta 1958, prueba 1959–1960, hasta
        $24$ meses vista— y da otra pareja: $8.84$ dentro frente a $43.18$ fuera, una razón de $4.89$ y no de
        $1.86$. No se contradicen: miden tramos y horizontes distintos, y es la lección del simulador, que la razón
        depende del tramo.</p>

      <div class="code-tabs">
        <div class="code-tabs-nav" role="tablist" aria-label="Residuales frente a errores de pronóstico">''')
    c("M1 · voz: «Llamemos»", T13,
      r'''              <div><p>Llamemos $\sigma^2$ a la varianza verdadera del término de error.''',
      r'''              <div><p>Sea $\sigma^2$ la varianza verdadera del término de error.''')
    c("M1 · aria-label estático del lienzo: «origen»", T13,
      r'''          <canvas aria-label="Serie con el corte de entrenamiento y el pronóstico" role="img"></canvas>''',
      r'''          <canvas aria-label="Serie con el origen (fin del entrenamiento) y el pronóstico" role="img"></canvas>''')
    c("M1 · cierre hacia el M2", T13,
      r'''          ni para comparar un ARIMA con un ETS o con una red neuronal.</p>
      </div>
    </div>
  </template>''',
      r'''          ni para comparar un ARIMA con un ETS o con una red neuronal.</p>
      </div>

      <p>Si los residuales no sirven para elegir, el error de pronóstico necesita algo con qué compararse. El
        Módulo 2 empieza por lo más simple: los métodos que no estiman nada y que cualquier modelo debería batir.</p>
    </div>
  </template>''')

    # ================================================================ M2
    c("M2 · notación: T para el entrenamiento", T13,
      r'''        <p class="simulador-intro">Entrenamiento hasta diciembre de 1958 ($n = 120$), prueba los veinticuatro meses''',
      r'''        <p class="simulador-intro">Entrenamiento hasta diciembre de 1958 ($T = 120$), prueba los veinticuatro meses''')
    c("M2 · cierre hacia el M3", T13,
      r'''# Coinciden con R hasta el ultimo decimal impreso: estos cuatro metodos no
# tienen nada que estimar, asi que no hay optimizador que pueda discrepar.</code></pre>
        </div>
      </div>
    </div>
  </template>''',
      r'''# Coinciden con R hasta el ultimo decimal impreso: estos cuatro metodos no
# tienen nada que estimar, asi que no hay optimizador que pueda discrepar.</code></pre>
        </div>
      </div>

      <p>Con la referencia elegida falta decidir cómo se mide la distancia a ella. El Módulo 3 abre las métricas
        por las dos más usadas, el RMSE y el MAE, y muestra que no premian el mismo pronóstico.</p>
    </div>
  </template>''')

    # ================================================================ M3
    c("M3 · párrafo de entrada y el índice de los errores", T13,
      r'''      <div class="definition">
        <h4><i class="fas fa-book mr-2" aria-hidden="true"></i>Definición: errores dependientes de la escala</h4>
        <p>Con errores de pronóstico $e_1,\dots,e_n$ sobre un conjunto de prueba:</p>''',
      r'''      <p>Las dos resumen los mismos errores, de dos maneras distintas.</p>

      <div class="definition">
        <h4><i class="fas fa-book mr-2" aria-hidden="true"></i>Definición: errores dependientes de la escala</h4>
        <p>Con los $n$ errores de pronóstico de un conjunto de prueba, $e_1,\dots,e_n$ (los $e_{T+h}$ del Módulo 1,
          numerados en orden):</p>''')
    c("M3 · los diez orígenes en conflicto, como lo que son", T13,
      r'''        deriva en cada origen por separado. En <strong>$10$ de los $61$</strong> las dos métricas nombran ganadores
        distintos. No es un caso patológico fabricado: es el $16\,\%$ de las comparaciones sobre datos reales.</p>''',
      r'''        deriva en cada origen por separado. En <strong>$10$ de los $61$</strong> las dos métricas nombran ganadores
        distintos: el $16\,\%$ de los orígenes, sobre datos reales y sin fabricar nada. No son diez casos
        independientes: siete caen entre 1955-01 y 1956-05 y tres entre 1959-03 y 1959-05, y dos orígenes vecinos
        comparten once de sus doce meses de prueba.</p>''')
    c("M3 · la tabla dice que muestra cuatro de los diez", T13,
      r'''        <div class="simulador-lectura"></div>
      </div>

      <div class="diagram">
        <table>
          <thead>
            <tr><th>Origen</th><th colspan="2">RMSE</th><th colspan="2">MAE</th><th>Contradicción</th></tr>''',
      r'''        <div class="simulador-lectura"></div>
      </div>

      <p>Los cuatro primeros de los diez orígenes en conflicto:</p>

      <div class="diagram">
        <table>
          <thead>
            <tr><th>Origen</th><th colspan="2">RMSE</th><th colspan="2">MAE</th><th>Contradicción</th></tr>''')
    c("M3 · voz y la fuga del Módulo 6", T13,
      r'''          —una rotura de suministro, una penalización contractual—, el RMSE. Escoger a posteriori la métrica con la que
          gana tu modelo tiene nombre propio y es el hermano pequeño de la fuga de información del Módulo 6.</p>''',
      r'''          —una rotura de suministro, una penalización contractual—, el RMSE. Escoger a posteriori la métrica con la que
          el modelo sale ganando es la versión pequeña de lo que el Módulo 6 llama fuga de información: dejar que el
          resultado de la prueba decida el procedimiento.</p>''')
    c("M3 · la pestaña de R también demuestra la media y la mediana", T13,
      esc(r'''# Ocho de los doce errores de la deriva son MENORES que el menor del naive
# estacional; sus cuatro ultimos, mucho mayores. El MAE promedia y gana la
# deriva; el RMSE eleva al cuadrado primero, y el 111.17 basta para invertirlo.</code></pre>'''.replace("</code></pre>", "")) + "</code></pre>",
      esc(r'''# Ocho de los doce errores de la deriva son MENORES que el menor del naive
# estacional; sus cuatro ultimos, mucho mayores. El MAE promedia y gana la
# deriva; el RMSE eleva al cuadrado primero, y el 111.17 basta para invertirlo.

# La media minimiza el error cuadratico y la mediana el absoluto:
# comprobado sobre una muestra asimetrica cualquiera
set.seed(2026)
Y <- rlnorm(200000)
rej <- seq(0.5, 3, length.out = 501)
f_rmse <- rej[which.min(sapply(rej, function(f) mean((Y - f)^2)))]
f_mae  <- rej[which.min(sapply(rej, function(f) mean(abs(Y - f))))]
round(c(min_rmse = f_rmse, media = mean(Y), min_mae = f_mae, mediana = median(Y)), 3)
#> min_rmse    media  min_mae  mediana
#>    1.655    1.655    1.005    1.003
# Python sortea otra muestra y da 1.645 y 1.000: cambia la tercera cifra, no
# la conclusion.''') + "</code></pre>")
    c("M3 · cierre hacia el M4", T13,
      r'''# En una lognormal la media y la mediana estan a un 65 % de distancia, asi
# que la eleccion de metrica cambia el pronostico optimo, no solo su nota.</code></pre>
        </div>
      </div>
    </div>
  </template>''',
      r'''# En una lognormal la media y la mediana estan a un 65 % de distancia, asi
# que la eleccion de metrica cambia el pronostico optimo, no solo su nota.</code></pre>
        </div>
      </div>

      <p>El RMSE y el MAE están en las unidades de la serie, y por eso no sirven para comparar entre series. El
        Módulo 4 prueba la salida que parece obvia, el porcentaje, y muestra sus dos fallos.</p>
    </div>
  </template>''')
