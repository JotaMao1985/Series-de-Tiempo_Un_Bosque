    // ================================================================
    // Módulo 11 — Taller: auditar un análisis
    //
    // Una pregunta de opción por cada paso del análisis que el módulo muestra a la vista
    // (gasto trimestral en tabaco de Victoria). Así el resultado cuenta los pasos juzgados
    // bien, en vez de una sola respuesta de todo o nada, y nada anuncia cuántos fallan.
    // `modulo` es el módulo donde se enseña lo que se juzga en cada paso (11 si remite a
    // otro capítulo): el resumen del final manda a repasar ese.
    // Las cifras de las retros salen de diagnostico/cap6/comprobaciones/r5_cifras.out
    // (etiquetas T-03 a T-09) o de los bloques del propio módulo.
    // ================================================================
    AUTOEVALUACIONES['auditoria'] = [
      {
        tipo: 'opcion',
        modulo: 11,
        pregunta: '<strong>Paso 1.</strong> Dibujar la serie y el correlograma de su logaritmo hasta el rezago $16$ antes de ajustar nada. ¿Qué hay que hacer con este paso?',
        pista: 'Repasa qué pide el ciclo de Box–Jenkins del Capítulo 4 antes de estimar, y con cuántos rezagos se mira una serie trimestral.',
        opciones: [
          {
            texto: 'Quitarlo: el correlograma solo sirve sobre los residuales de un modelo ajustado.',
            correcta: false,
            retro: 'El correlograma de la serie es justo lo que guía la identificación en los Capítulos 2 a 5; el de los residuales es otro uso, el del diagnóstico.'
          },
          {
            texto: 'Nada: mirar la serie y su correlograma no produce ninguna cifra que engañe.',
            correcta: true,
            retro: 'Es el primer paso de cualquier análisis del curso. El Capítulo 5 pide mirar al menos $3m$ rezagos, $12$ con $m = 4$, y los $16$ del paso llegan al cuarto múltiplo. El mismo capítulo prefiere además mirarlo sobre la serie sin tendencia; aquí, con una tendencia tan marcada, el correlograma en niveles decae despacio, pero el paso no da ninguna cifra que engañe.'
          },
          {
            texto: 'Ampliarlo: con $m = 4$ hacen falta al menos $48$ rezagos para ver la estación.',
            correcta: false,
            retro: 'Con $m = 4$, $3m$ son $12$ rezagos y el paso mira $16$. $48$ serían doce años de una serie trimestral, y no añaden nada para leer la estación.'
          },
          {
            texto: 'Corregirlo: el logaritmo se toma después de diferenciar la serie, no antes.',
            correcta: false,
            retro: 'Es al revés: la transformación que estabiliza la varianza se aplica a la serie en niveles, y luego se diferencia si hace falta (Capítulo 2).'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 6,
        pregunta: '<strong>Paso 2.</strong> Separar los ocho últimos trimestres como prueba y entrenar con los $146$ anteriores. ¿Qué hay que hacer con este paso?',
        pista: 'Piensa en lo que el Módulo 6 llama una partición honesta, y en qué decide el tamaño de la prueba.',
        opciones: [
          {
            texto: 'Barajar los trimestres antes de separar, para que la prueba sea representativa.',
            correcta: false,
            retro: 'Barajar mete en el entrenamiento trimestres posteriores a la prueba: es la fuga temporal que define el Módulo 6.'
          },
          {
            texto: 'Ampliar la prueba hasta el $20\\,\\%$ de la serie, que es el tamaño que se acostumbra a usar.',
            correcta: false,
            retro: 'El capítulo no fija la prueba por un porcentaje: la fija el horizonte que se quiere pronosticar. Dos años son ocho trimestres.'
          },
          {
            texto: 'Empezar la prueba en un primer trimestre, para que no corte un año por la mitad.',
            correcta: false,
            retro: 'Aquí ya empieza en el primer trimestre de 2022, y aunque no lo hiciera no cambiaría nada: los métodos estacionales siguen la estación desde cualquier trimestre.'
          },
          {
            texto: 'Nada: es la partición temporal sin mezclar que el Módulo 6 da por mínimo honesto.',
            correcta: true,
            retro: 'Entrenar con el pasado y probar con lo que viene después es el mínimo honesto. Que la partición esté bien hecha no dice nada todavía de cómo se use.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 1,
        pregunta: '<strong>Paso 3.</strong> Ajustar la rejilla con $d \\in \\{0, 1\\}$ y quedarse con el menor AICc, que resulta ser un modelo con $d = 0$ y deriva. ¿Qué hay que hacer con este paso?',
        pista: 'Vuelve a la tabla del Módulo 1 que dice para qué sirve el AICc y con qué condición, y mira qué cambia de una fila de la rejilla a otra.',
        opciones: [
          {
            texto: 'Corregirlo: compara el AICc de modelos con distinto $d$, calculados sobre datos distintos.',
            correcta: true,
            retro: 'El mejor con $d = 0$ tiene un AICc de $-581.34$ sobre $142$ observaciones y el mejor con $d = 1$, $-578.30$ sobre $141$: diferenciar cambia la serie sobre la que se calcula la verosimilitud. Primero se deciden $D$ y $d$, en el orden que sigue el Capítulo 5: <code>nsdiffs()</code> pide una diferencia estacional y, sobre la serie así diferenciada, <code>ndiffs()</code> pide $1$. Después, el AICc ordena solo dentro de ese $d$.'
          },
          {
            texto: 'Ampliarlo: la rejilla tendría que incluir también $d = 2$ para cubrir todos los modelos posibles.',
            correcta: false,
            retro: 'Añadir $d = 2$ metería en la misma tabla una tercera serie diferenciada: agrava el problema de comparar AICc entre distintos $d$ en lugar de resolverlo.'
          },
          {
            texto: 'Corregirlo: con deriva el AICc no se puede calcular, y esos modelos deberían quitarse.',
            correcta: false,
            retro: 'El AICc de un modelo con deriva se calcula sin problema; la deriva es un parámetro más. El problema de esta tabla está en otra columna.'
          },
          {
            texto: 'Nada: el AICc ya penaliza cada parámetro, así que la comparación entre filas es justa.',
            correcta: false,
            retro: 'La penalización cuenta parámetros, no observaciones: no arregla que cada $d$ se evalúe sobre una serie distinta.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 11,
        pregunta: '<strong>Paso 4.</strong> Contrastar los residuales con <code>Box.test(..., lag = 8, fitdf = length(coef(fit)))</code>, que da $p = 0.3962$. ¿Qué hay que hacer con este paso?',
        pista: 'Escribe la lista de coeficientes del modelo y pregúntate cuáles describen la dependencia de los residuales, como se hizo en el diagnóstico del Capítulo 4.',
        opciones: [
          {
            texto: 'Corregirlo: el Ljung–Box se aplica a la serie y no a los residuales del modelo.',
            correcta: false,
            retro: 'Es al revés: el Ljung–Box del diagnóstico pregunta si el modelo dejó autocorrelación sin capturar, y eso está en los residuales.'
          },
          {
            texto: 'Corregirlo: en una serie trimestral el rezago del contraste tiene que ser $24$.',
            correcta: false,
            retro: 'Con $m = 4$, el rezago $8$ son dos años, $2m$, que es lo habitual para una serie estacional. $24$ serían seis.'
          },
          {
            texto: 'Corregirlo: descuenta cinco grados de libertad, la deriva incluida; son cuatro.',
            correcta: true,
            retro: 'Se restan los parámetros ARMA, $p + q + P + Q = 4$, no la deriva. Con <code>fitdf = 4</code> el $p$ es $0.5628$, lo mismo que da <code>checkresiduals()</code> con $4$ grados de libertad. Aquí la conclusión no cambia, pero el número estaba mal calculado, y con menos holgura cambiaría (Capítulo 4, Módulo 8).'
          },
          {
            texto: 'Nada: un $p$ de $0.3962$ basta para decir que los residuales del modelo son ruido blanco.',
            correcta: false,
            retro: 'Ese $p$ está mal calculado: <code>length(coef(fit))</code> cuenta la deriva, y el contraste se queda con tres grados de libertad en vez de cuatro.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 1,
        pregunta: '<strong>Paso 5.</strong> Tomar el RMSE de <code>accuracy(fit)</code>, $0.111$, y reportarlo como el error típico con que el modelo pronostica. ¿Qué hay que hacer con este paso?',
        pista: 'Vuelve a la definición de residual del Módulo 1.',
        opciones: [
          {
            texto: 'Corregirlo: es el error de los residuales del entrenamiento, no uno de pronóstico.',
            correcta: true,
            retro: 'Es la confusión del Módulo 1: el modelo vio esos $146$ trimestres al estimarse. En los ocho de prueba, que no vio, su RMSE ya es $0.1391$; cuánto se equivoca de verdad lo dice el error de pronóstico, no el residual.'
          },
          {
            texto: 'Corregirlo: el RMSE sale en logaritmos, porque el modelo se ajustó con <code>lambda = 0</code>.',
            correcta: false,
            retro: '<code>accuracy()</code> devuelve las métricas en la escala original: deshace el logaritmo antes de medir. El problema está en qué datos se miden.'
          },
          {
            texto: 'Cambiarlo por el MAPE de esos residuales, que no depende de las unidades de la serie.',
            correcta: false,
            retro: 'Cambiar de métrica no cambia de datos: el MAPE de los residuales sigue midiendo el ajuste dentro de la muestra.'
          },
          {
            texto: 'Nada: con $146$ trimestres el entrenamiento es largo, y el error ya está bien estimado.',
            correcta: false,
            retro: 'La longitud no convierte un residual en un error de pronóstico: el modelo vio esos $146$ trimestres al estimarse.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 7,
        pregunta: '<strong>Paso 6.</strong> Comparar el modelo con el naïve estacional en los ocho trimestres de prueba ($0.1391$ frente a $0.3000$) y quedarse con el modelo. ¿Qué hay que hacer con este paso?',
        pista: 'Piensa en cuántos números independientes hay detrás de esas dos cifras.',
        opciones: [
          {
            texto: 'Corregirlo: el naïve estacional no es la referencia que corresponde a una serie trimestral.',
            correcta: false,
            retro: 'Con estación trimestral, el naïve estacional es la referencia natural (Módulo 2). La pregunta es otra: cuánto dice una sola comparación.'
          },
          {
            texto: 'Corregirlo: con niveles distintos entre métodos, la comparación hay que hacerla con el MAPE.',
            correcta: false,
            retro: 'Los dos métodos pronostican la misma serie: el RMSE se compara sin problema. Pasar al MAPE no añade nada.'
          },
          {
            texto: 'Corregirlo: una partición da cifras de un solo tramo; hay que evaluar desde muchos orígenes.',
            correcta: true,
            retro: 'Aquí el orden se sostiene: desde $40$ orígenes el modelo da $0.1671$, el naïve estacional $0.2628$, y el modelo gana en el $95\\,\\%$ de ellos. Pero eso solo lo dice el origen móvil del Módulo 7; el $0.1391$ es una cifra de un tramo, y otros tramos dan entre $0.0504$ y $0.2549$.'
          },
          {
            texto: 'Nada: el modelo deja el RMSE en menos de la mitad del de la referencia, y eso decide.',
            correcta: false,
            retro: 'Eso dice un tramo de ocho trimestres. Con el entrenamiento hasta 2013, 2015, 2017 o 2019, el mismo modelo da entre $0.0504$ y $0.2549$ en los dos años siguientes.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 6,
        pregunta: '<strong>Paso 7.</strong> Probar los $36$ modelos con $d = 1$ sobre esos ocho trimestres, quedarse con el de menor RMSE y reportar su $0.0405$ como el error esperado. ¿Qué hay que hacer con este paso?',
        pista: 'Vuelve a la segunda parte del Módulo 6.',
        opciones: [
          {
            texto: 'Corregirlo: el AICc no se puede comparar entre esos $36$ modelos, que son distintos.',
            correcta: false,
            retro: 'Los $36$ tienen el mismo $d$ y el mismo $D$: su AICc sí se compara. Además, este paso no usa el AICc para nada.'
          },
          {
            texto: 'Corregirlo: la prueba eligió el modelo, así que su error ya no mide lo que vendrá.',
            correcta: true,
            retro: 'Es la otra fuga del Módulo 6. El elegido así, un $(0,1,0)(1,1,0)_4$, es el 24.º de $36$ por AICc, y desde $40$ orígenes comete $0.1668$: el $0.0405$ era el acierto de un tramo, no un error esperado.'
          },
          {
            texto: 'Corregirlo: hay que afinar con validación cruzada de pliegues aleatorios sobre el entrenamiento.',
            correcta: false,
            retro: 'Repartir al azar mezcla pasado y futuro, y el Módulo 6 mide cuándo eso engaña. Afinar con el entrenamiento está bien; con pliegues aleatorios, no es la forma.'
          },
          {
            texto: 'Nada: los $36$ comparten $d$ y $D$, así que compararlos en la prueba es válido.',
            correcta: false,
            retro: 'Compartir $d$ y $D$ hace comparables sus AICc, no convierte en error esperado la cifra del que mejor acertó un tramo concreto.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 4,
        pregunta: '<strong>Paso 8.</strong> Calcular el MAPE de la prueba, $9.69\\,\\%$, para quien lee en porcentajes. ¿Qué hay que hacer con este paso?',
        pista: 'Repasa en qué condiciones el Módulo 4 da el MAPE por bueno.',
        opciones: [
          {
            texto: 'Quitarlo: el MAPE no debe reportarse nunca y el MASE lo sustituye en todo caso.',
            correcta: false,
            retro: 'El Módulo 4 deja el MAPE para series estrictamente positivas y lejos del cero, cuando quien lee piensa en porcentajes. Esta lo es.'
          },
          {
            texto: 'Cambiarlo por el sMAPE, porque el MAPE trata distinto a los errores de cada signo.',
            correcta: false,
            retro: 'El sMAPE no arregla la asimetría (Módulo 4): con el valor observado fijo penaliza más quedarse corto. No es una mejora.'
          },
          {
            texto: 'Corregirlo: el MAPE de un modelo hay que calcularlo con los residuales, no con la prueba.',
            correcta: false,
            retro: 'Calculado con los residuales mediría el ajuste dentro de la muestra; con la prueba mide el pronóstico, que es lo que se busca.'
          },
          {
            texto: 'Nada: la serie no baja de $1.218$ miles de millones, y el porcentaje se entiende.',
            correcta: true,
            retro: 'El mínimo de la serie, y de la prueba, es $1.218$: lejos del cero, el MAPE informa, como en AirPassengers. Lo que no hace es comparar con la referencia; para eso está el MASE.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 5,
        pregunta: '<strong>Paso 9.</strong> Calcular el MASE con <code>accuracy(fc, as.numeric(te))</code>, que da $0.6488$. ¿Qué hay que hacer con este paso?',
        pista: 'Vuelve al recuadro sobre <code>accuracy()</code> del Módulo 5.',
        opciones: [
          {
            texto: 'Corregirlo: la escala del MASE tiene que salir de la prueba, no del entrenamiento.',
            correcta: false,
            retro: 'Es al revés: la escala sale del entrenamiento para que el MASE sea comparable entre particiones y orígenes (Módulo 5).'
          },
          {
            texto: 'Corregirlo: un MASE menor que $1$ no puede salir con un horizonte de ocho trimestres.',
            correcta: false,
            retro: 'Puede salir: el MASE es un cociente de errores, y nada le impide quedar por debajo de $1$ con cualquier horizonte. Lo que cambia con $h$ es cómo se lee.'
          },
          {
            texto: 'Nada: un MASE de $0.6488$ dice que el modelo comete menos error que su referencia.',
            correcta: false,
            retro: 'Ese número no usa la escala que corresponde: con la prueba como <code>ts</code> el MASE es $0.8154$.'
          },
          {
            texto: 'Corregirlo: <code>as.numeric()</code> le quita la frecuencia a la prueba y así cambia la escala.',
            correcta: true,
            retro: 'Sin frecuencia, <code>accuracy()</code> escala con el naïve a un paso; con la prueba como <code>ts</code> usa el naïve estacional, la escala del capítulo para una serie con estación, y el MASE es $0.8154$ en lugar de $0.6488$, sin ningún aviso.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 9,
        pregunta: '<strong>Paso 10.</strong> Reajustar con la serie completa, pronosticar dos años con intervalos al $80$ y al $95\\,\\%$ y dibujar el abanico. ¿Qué hay que hacer con este paso?',
        pista: 'Separa lo que el paso hace de lo que falta por hacer después, y repasa qué comprueba el Módulo 9.',
        opciones: [
          {
            texto: 'Nada en lo que hace; le falta comprobar la cobertura, pero eso no es un error.',
            correcta: true,
            retro: 'Reajustar con todos los datos y dibujar el abanico es correcto. Queda medir la cobertura del intervalo a los dos niveles (Módulo 9), pero el paso no produce ninguna cifra engañosa.'
          },
          {
            texto: 'Corregirlo: el pronóstico final tiene que salir del modelo entrenado sin la prueba.',
            correcta: false,
            retro: 'La prueba sirvió para evaluar; para pronosticar lo que viene se usa toda la información disponible, prueba incluida.'
          },
          {
            texto: 'Corregirlo: con <code>lambda = 0</code> el intervalo sale simétrico y hay que ajustarlo a mano.',
            correcta: false,
            retro: 'Con el logaritmo el intervalo es simétrico en la escala transformada y asimétrico en la original, que es la que se dibuja.'
          },
          {
            texto: 'Corregirlo: sin <code>biasadj = TRUE</code> el abanico no es válido y no se debe dibujar así.',
            correcta: false,
            retro: '<code>biasadj</code> cambia el punto central, de la mediana a la media (Módulo 3); el intervalo es el mismo. Las dos opciones son válidas si se dice cuál se usa.'
          }
        ]
      }
    ];
