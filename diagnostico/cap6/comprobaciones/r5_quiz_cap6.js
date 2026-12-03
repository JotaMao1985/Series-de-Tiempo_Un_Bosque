    // Una pregunta por módulo, del 1 al 10. Las cifras salen de
    // diagnostico/cap6/comprobaciones/r5_cifras.out (etiquetas Q3 a Q9). Ninguna resuelve un
    // ejercicio ni otro ítem; la 6 y la 10 remiten al caso de su módulo (el polinomio del M6,
    // la TRM del M10).
    AUTOEVALUACIONES['cap6'] = [
      {
        tipo: 'opcion',
        modulo: 1,
        pregunta: 'Con <code>fc &lt;- forecast(fit, h = 12)</code> y una prueba <code>te</code> que el modelo no vio, ¿cuál de estas cifras es un error de pronóstico?',
        pista: 'Vuelve a la definición del Módulo 1 y al recuadro sobre <code>accuracy()</code> que la sigue.',
        opciones: [
          {
            texto: 'La fila <code>Training set</code> de <code>accuracy(fit)</code>, con toda la serie.',
            correcta: false,
            retro: 'Son residuales: errores a un paso sobre los datos con que se estimó el modelo.'
          },
          {
            texto: 'La fila <code>Training set</code> de <code>accuracy(fc, te)</code>, junto a la prueba.',
            correcta: false,
            retro: 'Que la llamada reciba la prueba no cambia esa fila: la de entrenamiento de un objeto de pronóstico sigue siendo de residuales.'
          },
          {
            texto: 'La fila <code>Test set</code> de <code>accuracy(fc, te)</code>, con datos no vistos.',
            correcta: true,
            retro: 'Es la única calculada con observaciones que no participaron en la estimación. Es un solo número sobre un solo tramo, eso sí: el Módulo 7 lo repite desde muchos orígenes.'
          },
          {
            texto: 'El RMSE de <code>residuals(fit)</code> sin los $13$ valores del arranque.',
            correcta: false,
            retro: 'Quitar el arranque cambia cuántos residuales se promedian, no lo que son: siguen siendo errores sobre datos que el modelo vio.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 2,
        pregunta: 'Una serie mensual no tiene estación y se parece a una caminata aleatoria. ¿Contra qué referencia se compara el modelo, y con qué escala se calcula su MASE?',
        pista: 'Repasa qué decide el Módulo 2 y qué decide el Módulo 5.',
        opciones: [
          {
            texto: 'Contra el naïve, y el MASE escalado con el naïve a un paso ($m = 1$), sin estación.',
            correcta: true,
            retro: 'En una serie que se parece a una caminata, la referencia honesta es el naïve (Módulo 2), y sin estación el capítulo fija la escala del MASE con el naïve a un paso, como hace con la TRM (Módulo 5).'
          },
          {
            texto: 'Contra el naïve estacional, porque la serie es mensual, y con su escala ($m = 12$).',
            correcta: false,
            retro: 'Mensual no es estacional: si la serie no tiene estación, el naïve estacional no captura nada que el naïve no capture. Es, eso sí, la escala que <code>accuracy()</code> usa por defecto con un <code>ts</code> mensual.'
          },
          {
            texto: 'Contra la media, la más difícil de superar, y con la escala del naïve a un paso.',
            correcta: false,
            retro: 'En una serie que se parece a una caminata, la media promedia niveles por los que la serie ya no pasa: suele ser la más fácil de superar, y ganarle no demuestra nada.'
          },
          {
            texto: 'Contra el naïve, pero el MASE con la escala del naïve estacional de <code>accuracy()</code>.',
            correcta: false,
            retro: 'La referencia sí es el naïve, pero la escala no: sin estación, el capítulo usa el naïve a un paso, y hay que pedírselo a <code>accuracy()</code>, que con un <code>ts</code> mensual usaría el estacional sin avisar.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 3,
        pregunta: 'Dos pronósticos sobre los mismos seis meses. A se equivoca en $2, -2, 3, -3, 2, -2$, y B en $0, 1, 0, -1, 0, 9$. ¿Cuál gana con cada métrica?',
        pista: 'Calcula las dos con las definiciones del Módulo 3; no hace falta ningún programa.',
        opciones: [
          {
            texto: 'A con las dos métricas, porque ninguno de sus errores pasa de $3$.',
            correcta: false,
            retro: 'Por MAE gana B: su error absoluto medio es $1.833$, frente a $2.333$ de A.'
          },
          {
            texto: 'B con las dos métricas, porque acierta de lleno en tres de los seis.',
            correcta: false,
            retro: 'Por RMSE gana A: $2.380$ frente a $3.719$. El $9$ de B, al cuadrado, pesa más que todos sus aciertos.'
          },
          {
            texto: 'B con el RMSE y A con el MAE, por cómo pesa cada una el error grande.',
            correcta: false,
            retro: 'Es al revés: el error grande de B lo castiga el RMSE, que eleva al cuadrado, no el MAE.'
          },
          {
            texto: 'A con el RMSE y B con el MAE, por cómo pesa cada una el error grande.',
            correcta: true,
            retro: 'RMSE: $2.380$ de A frente a $3.719$ de B. MAE: $2.333$ de A frente a $1.833$ de B. Cuál importa no lo deciden los números: como criterio del curso, lo decide el costo del error, y se fija antes de mirar.'
          }
        ]
      },
      {
        tipo: 'multiple',
        modulo: 4,
        pregunta: '¿Cuáles de estas afirmaciones sobre el MAPE son ciertas?',
        pista: 'Escribe el error porcentual de un solo dato y mira qué le pasa al cambiar la serie de unidades o de origen de la escala.',
        retroFallo: 'Las ciertas son la del valor nulo y la del cambio de litros a megalitros.',
        opciones: [
          {
            texto: 'Si algún valor de la prueba vale cero, el MAPE no está definido.',
            correcta: true,
            retro: 'El error porcentual divide por el valor observado: con un cero, esa división no existe.'
          },
          {
            texto: 'El sMAPE lo evita, porque su denominador no puede valer cero.',
            correcta: false,
            retro: 'Su denominador, $|y| + |\\hat y|$, vale cero si el observado y el pronóstico valen cero a la vez, y se hace pequeño si los dos se acercan al cero.'
          },
          {
            texto: 'Pasar la serie de litros a megalitros no cambia su MAPE.',
            correcta: true,
            retro: 'Multiplicar la serie por una constante multiplica por lo mismo el error y el valor observado: el cociente no cambia.'
          },
          {
            texto: 'Pasar una temperatura de Celsius a Fahrenheit no cambia su MAPE.',
            correcta: false,
            retro: 'Fahrenheit no solo multiplica: también desplaza el cero. Con $10$ °C observados y $12$ pronosticados el error porcentual es $20\\,\\%$; en Fahrenheit, $50$ y $53.6$, es $7.2\\,\\%$. El porcentaje necesita un cero con sentido.'
          }
        ]
      },
      {
        tipo: 'numerica',
        modulo: 5,
        unidad: '',
        pregunta: 'Una serie trimestral con estación tiene este entrenamiento: $20, 31, 18, 25, 22, 30, 21, 27, 23, 34, 19, 28$. Un método comete en la prueba un MAE de $3$. ¿Cuánto vale su MASE con la escala del capítulo?',
        pista: 'Escribe las diferencias que pide la definición de $Q$ del Módulo 5 para esta serie, y promedia sus valores absolutos.',
        respuesta: 1.5,
        tolerancia: 0.01,
        retroAcierto: 'Con $m = 4$, las ocho diferencias $y_t - y_{t-4}$ dan en valor absoluto un promedio $Q = 2$, y $3/2 = 1.5$: el método se equivoca un $50\\,\\%$ más que el naïve estacional a un paso dentro del entrenamiento.',
        retroFallo: 'La escala es $Q = 2$, el promedio de $|y_t - y_{t-4}|$ en el entrenamiento, y el MASE, $3/2$. Si te salió $0.3438$, usaste diferencias a distancia $1$ ($Q = 8.7273$), la escala de una serie sin estación; si $0.6667$, invertiste la división.'
      },
      {
        tipo: 'opcion',
        modulo: 6,
        pregunta: 'Un polinomio de grado $8$ en $t$ promete un RMSE bajo con validación cruzada de cinco pliegues aleatorios y falla de lleno en un bloque final de dos años. ¿Qué validación lo habría avisado?',
        pista: 'Pregúntate a qué distancia del último dato visto prueba cada validación.',
        opciones: [
          {
            texto: 'La misma validación con diez pliegues en lugar de cinco, para promediar más casos.',
            correcta: false,
            retro: 'Con más pliegues cada punto se sigue probando entre datos vistos: el polinomio sigue interpolando, y la promesa sigue siendo baja.'
          },
          {
            texto: 'Un origen móvil que pronostique desde cada origen tan lejos como el bloque final.',
            correcta: true,
            retro: 'Hay que probar el modelo tan lejos como se le va a pedir que pronostique. A un paso el polinomio interpola bien; a dos años, se desploma.'
          },
          {
            texto: 'Un origen móvil de un solo paso, que respeta el orden temporal de la serie.',
            correcta: false,
            retro: 'Respeta el orden, pero prueba a un paso. En el Módulo 6 prometía $0.2511$ al polinomio, cuyo error real fue $12.8984$.'
          },
          {
            texto: '<code>TimeSeriesSplit</code> con <code>test_size=1</code>, que nunca mira hacia el futuro.',
            correcta: false,
            retro: 'Con <code>test_size=1</code> cada pliegue prueba un solo paso por delante: el mismo problema que el origen móvil de un paso.'
          }
        ]
      },
      {
        tipo: 'numerica',
        modulo: 7,
        unidad: '',
        pregunta: 'Una serie trimestral tiene $n = 120$ observaciones. La evalúas por origen móvil con <code>tsCV()</code>, $h = 8$ y ventana expansiva, y quieres que el primer origen sea $T_0 = 60$. ¿Qué valor de <code>initial</code> le pasas?',
        pista: 'Prueba con una serie cualquiera de $120$ datos y mira cuál es la primera fila con los ocho horizontes que devuelve <code>tsCV()</code> para un <code>initial</code> dado.',
        respuesta: 59,
        tolerancia: 0.5,
        retroAcierto: '<code>tsCV()</code> pronostica desde la observación siguiente a <code>initial</code>: con $59$ la primera fila completa es la $60$, y salen $53$ orígenes, de $60$ a $n - h = 112$.',
        retroFallo: 'Con <code>initial = 60</code> el primer origen sería el $61$ y saldrían $52$ orígenes en vez de $53$. La regla es <code>initial</code> $= T_0 - 1$.'
      },
      {
        tipo: 'opcion',
        modulo: 8,
        pregunta: 'En los nacimientos mensuales de Victoria, desde $60$ orígenes con $h = 12$, el <em>airline</em> tiene un RMSE de $232.56$ y el naïve estacional de $225.88$, y el <em>airline</em> gana en el $43.3\\,\\%$ de los orígenes. Diebold–Mariano, con el estimador de Bartlett, da $p = 0.0207$ a $h = 1$ (RMSE de $154.35$ frente a $208.18$), $0.3356$ a $h = 6$ y $0.5435$ a $h = 12$. ¿Qué se reporta?',
        pista: 'Lee cada $p$ con su horizonte, como la tabla del Módulo 8, antes de mirar las cifras agregadas.',
        opciones: [
          {
            texto: 'Que el <em>airline</em> gana a un mes, y a seis y doce no se distingue del naïve estacional.',
            correcta: true,
            retro: 'A un mes la diferencia es significativa y a favor del <em>airline</em>; a seis y doce, no. El RMSE agregado y el porcentaje de orígenes mezclan los doce horizontes y por eso no lo dejan ver.'
          },
          {
            texto: 'Que el naïve estacional es mejor: menor RMSE y gana en más de la mitad de los orígenes.',
            correcta: false,
            retro: 'Las dos cifras promedian los doce horizontes. Ninguna diferencia a seis o doce meses es distinguible del ruido, y a un mes gana el <em>airline</em>.'
          },
          {
            texto: 'Que el <em>airline</em> es mejor a todos los horizontes, porque el contraste rechaza a $h = 1$.',
            correcta: false,
            retro: 'El $p$ de $h = 1$ habla de $h = 1$. A $h = 6$ y $h = 12$ el contraste no rechaza.'
          },
          {
            texto: 'Que no se concluye nada, porque los orígenes comparten la mayor parte de sus meses.',
            correcta: false,
            retro: '<code>dm.test()</code> tiene en cuenta ese solape con su argumento <code>h</code>, que estima la varianza con las autocovarianzas hasta el rezago $h - 1$.'
          }
        ]
      },
      {
        tipo: 'numerica',
        modulo: 9,
        unidad: '',
        pregunta: 'Un intervalo del $95\\,\\%$ va de $90$ a $110$, y el valor observado resulta ser $115$. ¿Cuál es su puntaje de Winkler?',
        pista: 'Escribe la fórmula del Módulo 9 con $\\alpha = 0.05$ y calcula término a término.',
        respuesta: 220,
        tolerancia: 0.5,
        retroAcierto: 'El ancho, $20$, más $2/\\alpha = 40$ por cada unidad que el observado queda fuera: $20 + 40 \\times 5 = 220$. Si hubiera caído dentro, el puntaje sería solo el ancho, $20$.',
        retroFallo: 'Es $20 + (2/0.05)(115 - 110) = 220$. Con $1/\\alpha$ en lugar de $2/\\alpha$ saldría $120$, y sin el ancho, $200$.'
      },
      {
        tipo: 'opcion',
        modulo: 10,
        pregunta: 'Tras un origen móvil bien hecho, el modelo queda primero por RMSE, apenas por delante del naïve, y Diebold–Mariano no rechaza frente al naïve a ningún horizonte. ¿Qué se reporta?',
        pista: 'Separa lo que dice el RMSE agregado de lo que dice el contraste.',
        opciones: [
          {
            texto: 'Que el modelo gana, porque tiene el menor RMSE sobre los mismos orígenes.',
            correcta: false,
            retro: 'Ordenar por RMSE métodos que no se distinguen es justo lo que el capítulo enseña a no tomar por un resultado.'
          },
          {
            texto: 'Que la evaluación falló, y hay que repetirla con una partición más larga.',
            correcta: false,
            retro: 'La evaluación está bien hecha y su resultado es un empate. Volver a una sola partición daría menos información, no más.'
          },
          {
            texto: 'Que ninguno se distingue del naïve: se elige por otro criterio y se dice.',
            correcta: true,
            retro: 'Es el desenlace de la TRM del Módulo 10: ninguno se distingue del naïve, aunque allí el primero por RMSE fuera el propio naïve. Con un empate deciden el costo, la simplicidad o la interpretabilidad, y se dice cuál.'
          },
          {
            texto: 'Que se cambia la pérdida del contraste hasta encontrar una que rechace.',
            correcta: false,
            retro: 'La pérdida la fija la métrica, antes de mirar. Cambiarla hasta que salga significativa es buscar el resultado, no medirlo.'
          }
        ]
      }
    ];
