#!/usr/bin/env python3
"""R5 del capítulo 5 · T5.2: `AUTOEVALUACIONES['cap5']` rehecho (D10), en `ensamblado/cap5/chapter.js`.

No se ejecuta solo: lo importa `r5_edita.py`. Once preguntas, una por módulo del 1 al 11, de los cuatro
tipos. Las cifras salen de `r5_cifras.out` (etiqueta `[Pn-..]` en el comentario de cada pregunta) o, en la
P11, de la tabla y el bloque del Módulo 11. El motor no baraja: la posición de la correcta la vigila
`precalculo/audita_posicion_correcta.py` (aquí, 3 2 · 2 4 1 3 2 1 4 en las de una sola respuesta; la
múltiple, {1, 3}).

El JS escribe `\\` por cada `\` de LaTeX; la cadena es cruda para que Python no toque nada.
"""

ACF_VIEJO = '''    // ACF teórica del gráfico de la pregunta 5 del quiz (un SAR(1) de periodo 12).
    function acfQuiz() {
      const ar = new Array(12).fill(0); ar[11] = 0.7;'''
ACF_NUEVO = '''    // ACF teórica del gráfico de la pregunta 4 del quiz (un SAR(1) de periodo 12 con Phi = -0.6).
    function acfQuiz() {
      const ar = new Array(12).fill(0); ar[11] = -0.6;'''

QUIZ = r"""    AUTOEVALUACIONES['cap5'] = [
      // P1 · M1 · llegadas de la India, «Other» (r5_cifras [P1-01], [P1-02])
      {
        tipo: 'opcion',
        modulo: 1,
        pregunta: 'Las llegadas mensuales a Australia de visitantes de corta estancia residentes en la India que viajan por «otros» motivos (enero de 2005 a febrero de 2020) tienen, en niveles, $\\hat\\rho_1 = 0.768$ y $\\hat\\rho_{12} = 0.677$, con una banda de $0.145$. ¿Qué se concluye sobre su estacionalidad?',
        pista: 'Además de una estación, ¿qué otra cosa puede hacer grande $\\hat\\rho_{12}$ en una serie?',
        opciones: [
          {
            texto: 'Que es estacional, porque $\\hat\\rho_{12} = 0.677$ supera de lejos su banda de $0.145$.',
            correcta: false,
            retro: 'Es la lectura que el Módulo 1 enseña a evitar. Con $\\hat\\rho_1 = 0.768$ lo que domina es una tendencia, y la tendencia infla también el rezago $12$: en niveles, un $\\hat\\rho_{12}$ grande no distingue una serie estacional de una que solo crece.'
          },
          {
            texto: 'Que pide una diferencia estacional, porque los picos en $12$, $24$ y $36$ decaen despacio.',
            correcta: false,
            retro: 'Decaer despacio es lo que hace la ACF de una serie con tendencia en todos los rezagos, no solo en los múltiplos de $12$. $D$ se decide con la ACF de la serie ya sin tendencia (Módulo 3).'
          },
          {
            texto: 'Nada aún: en niveles, la tendencia infla todos los $\\hat\\rho_k$; antes hay que mirar $\\nabla y$.',
            correcta: true,
            retro: 'Sobre $\\nabla y$ los tres múltiplos de $12$ valen $0.094$, $0.107$ y $0.028$, dentro de la banda de $0.146$, y <code>nsdiffs()</code> devuelve $0$ con <code>"seas"</code> y con <code>"ocsb"</code>: quitada la tendencia, no queda nada estacional.'
          },
          {
            texto: 'Que la banda está mal: con una tendencia tan clara haría falta una banda más ancha.',
            correcta: false,
            retro: 'La banda $\\pm 1.96/\\sqrt{n}$ no se ensancha con la tendencia. Lo que falla es leerla sobre la serie en niveles, donde la tendencia pesa sobre todos los rezagos: el diagnóstico se hace sobre la serie sin tendencia.'
          }
        ]
      },
      // P2 · M2 · SARIMA(1,0,0)(0,0,1)_12, phi = 0.7, Theta = 0.5 ([P2-01])
      {
        tipo: 'multiple',
        modulo: 2,
        pregunta: 'En un SARIMA($1,0,0$)($0,0,1$)$_{12}$ con $\\phi = 0.7$ y $\\Theta = 0.5$, ¿cuáles de estas afirmaciones son ciertas?',
        pista: 'Escribe los dos lados del igual por separado, como en la definición del Módulo 2, antes de despejar $y_t$, y repasa qué rezagos de la ACF alcanza cada parte del modelo.',
        opciones: [
          {
            texto: 'La ecuación de $y_t$ no tiene ningún término en el rezago $13$.',
            correcta: true,
            retro: 'Sí: $(1-0.7B)\\,y_t = (1+0.5B^{12})\\,\\varepsilon_t$, es decir, $y_t = 0.7\\,y_{t-1} + \\varepsilon_t + 0.5\\,\\varepsilon_{t-12}$. El factor AR y el MA quedan cada uno a su lado del igual y no se multiplican entre sí.'
          },
          {
            texto: 'Su ACF teórica vale cero en todos los rezagos del $2$ al $10$.',
            correcta: false,
            retro: 'No: la parte AR regular llena los rezagos bajos con una geométrica. $\\rho_2 = 0.4985$, y en el rezago $10$ todavía vale $0.2219$. Solo un modelo sin parte regular deja ceros entre los múltiplos de $12$.'
          },
          {
            texto: 'Su ACF teórica es distinta de cero en los rezagos $11$ y $13$.',
            correcta: true,
            retro: 'Sí: $\\rho_{11} = 0.2966$ y $\\rho_{13} = 0.2866$, junto al $\\rho_{12} = 0.4094$. En la ecuación no hay término en el $13$, pero en la ACF sí hay satélites: la memoria del AR regular reparte el pico del $12$ entre sus vecinos.'
          },
          {
            texto: 'Tiene tres parámetros libres, porque el satélite $\\phi\\Theta$ se estima aparte.',
            correcta: false,
            retro: 'No: son dos, $\\phi$ y $\\Theta$. Y aquí no hay ningún término cruzado $\\phi\\Theta$ en la ecuación, ni estimado ni calculado: solo aparece cuando los dos factores están del mismo lado.'
          }
        ]
      },
      // P3 · M3 · n efectivo con m = 4 ([P3-01])
      {
        tipo: 'numerica',
        modulo: 3,
        unidad: '',
        pregunta: 'Un SARIMA($0,1,1$)($0,1,1$)$_4$ se ajusta a una serie trimestral de $n = 80$ observaciones. ¿Sobre cuántas observaciones se evalúa su verosimilitud?',
        pista: 'Piensa en la cuadrícula de la tienda del Módulo 3, ahora con cuatro columnas: qué celdas se quedan sin la de arriba, y cuál sin la de la izquierda.',
        respuesta: 75,
        tolerancia: 0.5,
        retroAcierto: '$80 - d - D\\,m = 80 - 1 - 4 = 75$: la diferencia estacional cuesta un año entero, $m = 4$ trimestres, y la regular, una observación más.',
        retroFallo: 'La diferencia estacional cuesta $m = 4$ observaciones, no una: $80 - 1 - 4 = 75$. Si respondiste $78$, restaste $d + D = 2$; si $76$, olvidaste la diferencia regular; si $67$, usaste $m = 12$, que es el de los datos mensuales.'
      },
      // P4 · M4 · SAR(1)_12 con Phi = -0.6 ([P4-01]; el dibujo lo calcula acfQuiz())
      {
        tipo: 'grafico',
        modulo: 4,
        pregunta: 'La ACF teórica del gráfico corresponde a un proceso estacional puro con $m = 12$. ¿Qué modelo es?',
        pista: 'Mira el signo y el tamaño de cada pico en $12$, $24$ y $36$, y vuelve a la tabla de identificación del Módulo 4.',
        alto: 250,
        // Lo que se ve, no lo que hay que deducir: los valores de las barras,
        // calculados igual que el dibujo.
        descripcionGrafico: (function () {
          const acf = acfQuiz();
          const picos = acf.map((v, i) => (Math.abs(v) >= 0.005 ? i + 1 : 0)).filter(k => k);
          return 'Función de autocorrelación teórica, rezagos 1 a ' + acf.length + ': ' +
            picos.map(k => `rezago ${k}, ${cifra(acf[k - 1], 2)}`).join('; ') +
            `; los otros ${acf.length - picos.length} rezagos valen 0.00.`;
        })(),
        dibujar: function (canvas) {
          return crearGraficoBarras(canvas, etiquetasRezago(36), acfQuiz(), {
            etiqueta: 'ACF teórica', tituloX: 'Rezago'
          });
        },
        opciones: [
          {
            texto: 'Un SMA($1$)$_{12}$ con $\\Theta < 0$: el primer pico estacional sale negativo.',
            correcta: false,
            retro: 'Un SMA($1$)$_{12}$ se <strong>corta</strong>: tendría el pico del $12$ y exactamente $0$ en el $24$ y el $36$. Aquí el $24$ y el $36$ no son cero: los picos decaen, que es la firma del SAR.'
          },
          {
            texto: 'Un SAR($1$)$_{12}$ con $\\Phi < 0$: los picos cambian de signo y se encogen.',
            correcta: true,
            retro: 'Los picos valen $\\Phi$, $\\Phi^2$ y $\\Phi^3$ con $\\Phi = -0.6$: $-0.600$, $0.360$ y $-0.216$. Es la geométrica de un AR($1$) con coeficiente negativo, que alterna, estirada doce veces; los rezagos intermedios valen cero porque no hay parte regular.'
          },
          {
            texto: 'Un SAR($2$)$_{12}$: hay picos claros en el $12$ y el $24$, y después se apagan.',
            correcta: false,
            retro: 'El pico del $36$ no se apaga: vale $-0.216$. Y los tres siguen una sola geométrica, $\\Phi^j$, que es lo que da un único parámetro estacional; un SAR($2$)$_{12}$ se distinguiría en la PACF, que se cortaría tras el $24$.'
          },
          {
            texto: 'Un AR($1$)$\\times$SAR($1$): los rezagos $11$ y $13$ acompañan a cada pico.',
            correcta: false,
            retro: 'No hay satélites: los rezagos $11$ y $13$ valen cero. Con un AR($1$) regular multiplicando, la ACF tendría barras en los rezagos bajos y alrededor de cada pico.'
          }
        ]
      },
      // P5 · M5 · sigma_13 / sigma_1 del airline con theta = -0.5, Theta = -0.6 ([P5-01], [P5-02])
      {
        tipo: 'numerica',
        modulo: 5,
        unidad: '',
        pregunta: 'Un <em>airline</em> mensual tiene $\\theta = -0.5$ y $\\Theta = -0.6$. ¿Cuánto vale $\\sigma_{13}/\\sigma_1$, el cociente entre la desviación típica del error de pronóstico a $13$ meses y a $1$ mes? Da tres decimales.',
        pista: 'Escribe los pesos $\\psi_j$ con la forma a escalones del Módulo 5, decide cuántos entran a $13$ meses y usa $\\sigma_h^2 = \\sigma^2\\sum_{j=0}^{h-1}\\psi_j^2$; $\\sigma$ se cancela en el cociente.',
        respuesta: 2.135,
        tolerancia: 0.0015,
        retroAcierto: '$\\psi_1 = \\dots = \\psi_{11} = 1 + \\theta = 0.5$ y $\\psi_{12} = (1+\\theta) + (1+\\Theta) = 0.9$, así que $\\sigma_{13}^2/\\sigma^2 = 1 + 11 \\cdot 0.5^2 + 0.9^2 = 4.56$ y $\\sigma_{13}/\\sigma_1 = 2.135$. Una caminata aleatoria con la misma $\\sigma$ daría $\\sqrt{13} = 3.606$.',
        retroFallo: 'Si respondiste $2$, tomaste $\\psi_{12} = 1 + \\theta$ y te saltaste el escalón: en el rezago estacional el peso sube en $1 + \\Theta$. Si respondiste $2.247$, metiste también $\\psi_{13}$, que no entra hasta $h = 14$; si $1.936$, calculaste $\\sigma_{12}$. La cuenta es $\\sqrt{1 + 11 \\cdot 0.5^2 + 0.9^2} = 2.135$.'
      },
      // P6 · M6 · Nueva Gales del Sur, comida para llevar ([P6-01])
      {
        tipo: 'opcion',
        modulo: 6,
        pregunta: 'Sobre el logaritmo de la facturación mensual de comida para llevar en Nueva Gales del Sur, el mejor SARIMA con $D = 0$ tiene AICc $= -1536.67$ y el <em>airline</em>, con $D = 1$, $-1502.13$. Los dos pasan Ljung–Box($24$), con $p = 0.174$ y $0.257$. ¿Qué se concluye?',
        pista: 'Repasa los dos hábitos del Módulo 6 y qué puede decir cada una de esas cuatro cifras.',
        opciones: [
          {
            texto: 'Que gana el modelo con $D = 0$: le saca $34.5$ puntos de AICc, mucho más que los $2$ de la convención.',
            correcta: false,
            retro: 'Es el error del Hábito 1: con $D = 1$ la verosimilitud se evalúa sobre otra serie, la diferenciada estacionalmente, y con un año menos de datos. Los dos AICc no están en la misma escala, y su diferencia no mide nada.'
          },
          {
            texto: 'Que gana el <em>airline</em>: su Ljung–Box tiene el $p$ más alto, así que deja menos estructura.',
            correcta: false,
            retro: 'Ljung–Box dice si en los residuales queda estructura, no cuánta: los dos pasan, y con eso el diagnóstico ha dicho lo que podía decir. Un $p$ de $0.257$ frente a uno de $0.174$ no hace mejor a un modelo.'
          },
          {
            texto: 'Que gana el <em>airline</em>: con solo dos parámetros, la parsimonia desempata la comparación.',
            correcta: false,
            retro: 'La parsimonia ayuda a elegir entre modelos comparables que se distinguen poco. Aquí lo que falla es la comparación misma: invocarla es aceptar los dos AICc y corregir el resultado a mano.'
          },
          {
            texto: 'Nada aún: los dos AICc salen de datos distintos, y el diagnóstico no separa los modelos.',
            correcta: true,
            retro: 'Dentro de la muestra no hay con qué decidir: el AICc no compara entre distintos $D$ y los dos modelos pasan el diagnóstico. Lo que queda es medirlos fuera de muestra, que es lo que hacen el Módulo 11 y el Capítulo 6.'
          }
        ]
      },
      // P7 · M7 · mediana y media al deshacer el logaritmo ([P7-01])
      {
        tipo: 'opcion',
        modulo: 7,
        pregunta: 'Un SARIMA ajustado al logaritmo de una serie da, a $12$ meses, un pronóstico de $6$ en la escala logarítmica, con $\\sigma_h = 0.15$. Se informa $e^{6} = 403.43$ como pronóstico en la escala original. ¿Qué es esa cifra?',
        pista: 'Busca en el Módulo 7 qué le pasa al punto central, y qué a los límites del intervalo, cuando se deshace el logaritmo.',
        opciones: [
          {
            texto: 'La mediana del pronóstico; la media es mayor, $e^{6 + 0.15^2/2} = 407.99$.',
            correcta: true,
            retro: 'Si $\\log y \\sim N(\\mu, \\sigma^2)$, $e^{\\mu}$ es la mediana de $y$ y la media es $e^{\\mu + \\sigma^2/2}$. Los límites del intervalo sí se transforman sin más: el del $95\\,\\%$ va de $300.67$ a $541.31$, más largo por arriba que por abajo.'
          },
          {
            texto: 'La media del pronóstico, porque $\\exp$ deshace exactamente el logaritmo.',
            correcta: false,
            retro: '$\\exp$ deshace el logaritmo de un número, no el de una media: la media de $e^{X}$ no es $e$ elevado a la media de $X$. $e^{6}$ es la mediana; la media es $407.99$.'
          },
          {
            texto: 'La media del pronóstico, una vez que se le suma después $0.15^2/2$.',
            correcta: false,
            retro: 'La corrección va dentro del exponente, no fuera: $e^{6 + 0.15^2/2}$, no $e^{6} + 0.15^2/2$. Sumada fuera apenas mueve la cifra, que queda en $403.44$.'
          },
          {
            texto: 'El centro de un intervalo simétrico de $\\pm 1.96 \\cdot 0.15$ en la escala original.',
            correcta: false,
            retro: 'En la escala original el intervalo no es simétrico: sus límites son $e^{6 \\pm 1.96 \\cdot 0.15}$, de $300.67$ a $541.31$. Sumar $\\pm 1.96\\,\\sigma_h$ a $403.43$ mezcla las dos escalas.'
          }
        ]
      },
      // P8 · M8 · otras ofensas contra la persona, Nueva Gales del Sur ([P8-01], [P8-02])
      {
        tipo: 'opcion',
        modulo: 8,
        pregunta: 'Sobre las «otras ofensas contra la persona» denunciadas cada mes en Nueva Gales del Sur ($348$ meses), <code>nsdiffs()</code> da $0$ con sus dos pruebas. Aun así se aplica $\\nabla_{12}$ y se ajusta un SARIMA($0,1,1$)($0,1,1$)$_{12}$: sale $\\hat\\Theta = -1.000$ (e.e. $0.075$) y un AICc $79$ puntos menor que con $D = 0$. ¿Qué se lee ahí?',
        pista: 'Lee por separado lo que dice cada cifra del enunciado: la prueba, $\\hat\\Theta$ y la diferencia de AICc.',
        opciones: [
          {
            texto: 'Que la diferencia estacional mejora el modelo: el AICc baja $79$ puntos al aplicarla.',
            correcta: false,
            retro: 'Ese AICc se evalúa sobre $335$ observaciones y el de $D = 0$ sobre $347$, de otra serie: no se comparan (Módulo 6). Que baje no dice que la diferencia haga falta.'
          },
          {
            texto: 'Que el MA estacional está bien estimado: su error estándar es pequeño y el modelo es invertible.',
            correcta: false,
            retro: 'Con $\\hat\\Theta = -1$ las raíces del MA estacional caen sobre el círculo unitario: el modelo está justo en la frontera de la invertibilidad, y ahí el error estándar es poco fiable (Módulo 3).'
          },
          {
            texto: 'Que $\\nabla_{12}$ probablemente sobra: el MA estacional la cancela, y hay que volver a mirar $D$.',
            correcta: true,
            retro: 'Es la firma de la sobrediferenciación en $B^{12}$: $(1 - B^{12})$ a la izquierda y casi $(1 - B^{12})$ a la derecha. Como señal, manda a revisar $D$; y la revisión confirma lo que ya decía la prueba: sobre $\\nabla y$, los rezagos $12$, $24$ y $36$ valen $-0.010$, $0.073$ y $0.045$, dentro de la banda de $0.105$.'
          },
          {
            texto: 'Que falta parte estacional: con $\\hat\\Theta$ en el límite, conviene probar con $Q = 2$.',
            correcta: false,
            retro: 'Añadir términos no arregla una diferencia que sobra. $\\hat\\Theta = -1$ dice que el operador de la izquierda y el de la derecha se cancelan: lo que hay que revisar es $D$, no $Q$.'
          }
        ]
      },
      // P9 · M9 · Victoria, cafés y restaurantes ([P9-01])
      {
        tipo: 'opcion',
        modulo: 9,
        pregunta: 'Con errores <em>airline</em>, el coeficiente de $\\log(\\text{días del mes})$ sobre el logaritmo de la facturación mensual de cafés, restaurantes y comida para llevar de Victoria vale $\\hat\\beta = 0.7026$, con error estándar $0.3018$. ¿Qué se puede decir?',
        pista: 'Haz los dos contrastes del Módulo 9 y piensa qué dice, y qué no, no rechazar una hipótesis.',
        opciones: [
          {
            texto: 'Que la facturación es proporcional a los días, porque no se rechaza $\\beta = 1$.',
            correcta: false,
            retro: 'No rechazar no es confirmar. Con $t = -0.99$ contra $1$ los datos son compatibles con la proporcionalidad, pero el intervalo del $95\\,\\%$ va de $0.11$ a $1.29$: también son compatibles con efectos mucho menores.'
          },
          {
            texto: 'Que los días aportan, pero los datos admiten cualquier $\\beta$ que vaya de $0.11$ a $1.29$.',
            correcta: true,
            retro: '$t = 2.33$ contra $0$: el regresor aporta. $t = -0.99$ contra $1$: la proporcionalidad no se rechaza. Y el intervalo, de $0.11$ a $1.29$, dice cuánto queda por saber: con este error estándar no se precisa el tamaño del efecto.'
          },
          {
            texto: 'Que el regresor no aporta nada, porque $\\hat\\beta$ queda lejos del $1$ que predice el calendario.',
            correcta: false,
            retro: 'Si aporta se contrasta contra $0$, no contra $1$: $t = 2.33$ rechaza $\\beta = 0$. Y $\\hat\\beta$ no está lejos de $1$ en errores estándar.'
          },
          {
            texto: 'Que la facturación crece menos que los días del mes, porque $\\hat\\beta < 1$ es significativo.',
            correcta: false,
            retro: '$\\hat\\beta$ queda a menos de un error estándar de $1$: $t = -0.99$ no rechaza $\\beta = 1$, así que no se puede decir que sea menor.'
          }
        ]
      },
      // P10 · M10 · auto.arima con m = 365 y n = 800 (cifras de la prosa del Módulo 10)
      {
        tipo: 'opcion',
        modulo: 10,
        pregunta: 'Con una serie diaria de $800$ datos y un patrón anual, $m = 365$, <code>auto.arima()</code> devuelve un ARIMA$(0,0,0)(0,1,0)_{365}$. ¿Qué dice ese resultado?',
        pista: 'Pregúntate qué modelos llegó a probar la búsqueda antes de quedarse con ese.',
        opciones: [
          {
            texto: 'Que la búsqueda no probó ningún $\\Theta$: con menos de $3m$ datos no lo intenta, y deja la estación a $\\nabla_{365}$.',
            correcta: true,
            retro: 'El código de <code>auto.arima()</code> limita $P$ y $Q$ a $\\lfloor n/(3m)\\rfloor$, que con $800$ datos vale $0$: los términos estacionales no se descartan, ni siquiera se prueban. Toda la estación queda en $\\nabla_{365}$, que gasta $365$ de los $800$ datos. Con $m$ grande, el Módulo 10 propone Fourier.'
          },
          {
            texto: 'Que la serie no tiene parte estacional que modelar, porque no aparece ningún $\\Phi$ ni $\\Theta$.',
            correcta: false,
            retro: 'Sí hay parte estacional: $D = 1$. Lo que falta son $\\Phi$ y $\\Theta$, y no porque sobren: la búsqueda no los probó.'
          },
          {
            texto: 'Que con $\\nabla_{365}$ basta, y que ese es el mejor modelo posible para la serie según el AICc.',
            correcta: false,
            retro: 'El AICc solo ordena los modelos que la búsqueda ensayó, y aquí no ensayó ninguno con términos estacionales: que gane no dice nada de los que no probó.'
          },
          {
            texto: 'Que con $m$ grande el SARIMA funciona igual que con $m = 12$, aunque tarda más en ajustarse.',
            correcta: false,
            retro: 'Con $m = 365$ el SARIMA se rompe por varios sitios a la vez: $\\nabla_{365}$ gasta un año de datos y un solo $\\Theta$ tiene que llegar al rezago $365$ (tabla del Módulo 10).'
          }
        ]
      },
      // P11 · M11 · una partición frente a 61 orígenes (cifras de la tabla y del bloque del Módulo 11)
      {
        tipo: 'opcion',
        modulo: 11,
        pregunta: 'Sobre los últimos $24$ meses de AirPassengers el SARIMA queda cuarto (RMSE $43.18$); sobre $61$ orígenes queda primero (RMSE medio $16.81$). ¿Qué enseña ese contraste?',
        pista: 'Piensa en qué tiene de particular un solo corte, y en qué cambia cuando el corte se repite muchas veces.',
        opciones: [
          {
            texto: 'Que el RMSE es mala métrica: con el MAE o el MAPE el SARIMA no habría quedado cuarto.',
            correcta: false,
            retro: 'En la partición única el SARIMA queda cuarto con las tres métricas de la tabla; solo cambia quién va primero. El problema no es la métrica sino sobre cuántos cortes se calcula.'
          },
          {
            texto: 'Que el SARIMA está mal especificado, y por eso falla en el último tramo de la serie.',
            correcta: false,
            retro: 'El SARIMA pasa sus diagnósticos dentro de muestra (Módulo 7) y desde $61$ orígenes es el mejor de media. Un modelo bien especificado también puede quedar mal en un tramo concreto; el Módulo 11 muestra qué tuvo de particular ese tramo.'
          },
          {
            texto: 'Que los $61$ orígenes no valen, porque se solapan y sus errores no son independientes.',
            correcta: false,
            retro: 'Que las ventanas se solapen hace que los $61$ errores no sean independientes, y conviene tenerlo en cuenta al juzgar la incertidumbre de esa comparación; pero no convierte la partición única en una evaluación mejor.'
          },
          {
            texto: 'Que una partición mide un solo tramo, y en $24$ meses el tramo pesa más que el método.',
            correcta: true,
            retro: 'Con un corte, el resultado depende de qué meses caen en la prueba; repitiendo el corte desde $61$ orígenes ese azar se promedia, y el SARIMA queda primero. Construir esa evaluación es el contenido del Capítulo 6.'
          }
        ]
      }
    ];"""


def aplica(js):
    assert js.count(ACF_VIEJO) == 1
    js = js.replace(ACF_VIEJO, ACF_NUEVO)
    ini = js.index("    AUTOEVALUACIONES['cap5'] = [")
    fin = js.index("\n    ];", ini) + len("\n    ];")
    # Las etiquetas «// Pn · …» de arriba son para quien lee este guion: en el JS romperían la lectura de
    # audita_posicion_correcta.py, que exige que el primer elemento del array sea un objeto.
    quiz = "\n".join(l for l in QUIZ.split("\n") if not l.startswith("      // P"))
    return js[:ini] + quiz + js[fin:]
