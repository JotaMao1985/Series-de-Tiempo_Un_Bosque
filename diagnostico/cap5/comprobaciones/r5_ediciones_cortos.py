#!/usr/bin/env python3
"""R5 del capítulo 5 · T5.1: los diez ejercicios cortos «Para practicar» (D10), uno por módulo del 1 al 10,
y el aviso del libro de Excel en los módulos 3 y 7 (§7, pregunta 4 del plan).

No se ejecuta solo: lo importa `r5_edita.py`. El código de cada solución NO está escrito aquí: se lee de
`r5_bloques/<id>.out`, que es la salida de `r5_reprex.R` sobre `r5_bloques/<id>.R`, con cada resultado real
bajo su línea tras `#> `. Las cifras de la prosa que no salen bajo un `#>` están en `r5_cifras.out`, con la
etiqueta que se anota junto a cada frase (en un comentario de este archivo).

Cada ejercicio se inserta justo antes de la lista de fuentes de su módulo (`<aside class="fuentes-modulo"`),
como en el capítulo 4. Todas las cadenas son crudas (r'''...'''): un `\t` de `\text` no debe convertirse en
tabulador.
"""
import html
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ASIDE = '      <aside class="fuentes-modulo" aria-label="Fuentes citadas en este módulo">'
XLSX = ('<a class="underline font-semibold" style="color:#c2410c;" href="ejercicios/capitulo-5-sarima-ejercicio.xlsx" '
        'download>libro del estudiante</a>')
XLSX_SOL = ('<a class="underline font-semibold" style="color:#c2410c;" href="ejercicios/capitulo-5-sarima-solucion.xlsx" '
            'download>la solución</a>')


def codigo(nombre):
    """El bloque ejecutado, escapado como el resto del capítulo (`<`, `>` y `&`)."""
    t = (AQUI / "r5_bloques" / f"{nombre}.out").read_text(encoding="utf-8")
    t = "\n".join(l.rstrip() for l in t.rstrip("\n").splitlines())
    return html.escape(t, quote=False)


def ejercicio(mid, enunciado, entregables, pista, solucion):
    items = "\n".join(f"            <li>{e}</li>" for e in entregables)
    return f'''      <div class="exercise">
        <h4><i class="fas fa-pen-to-square mr-2" aria-hidden="true"></i>Para practicar</h4>
        <div class="ejercicio-guiado">
          <p class="ejercicio-enunciado" style="margin-bottom: 0.75rem;">{enunciado}</p>
          <ol style="list-style-type: lower-alpha; margin-top: 0.5rem; margin-bottom: 0;">
{items}
          </ol>
          <div class="ejercicio-acciones">
            <button type="button" class="ejercicio-boton" aria-expanded="false" aria-controls="c5m{mid}-pista">
              <i class="fas fa-lightbulb" aria-hidden="true"></i> Pista <i class="fas fa-chevron-down" aria-hidden="true"></i>
            </button>
            <button type="button" class="ejercicio-boton" aria-expanded="false" aria-controls="c5m{mid}-sol">
              <i class="fas fa-key" aria-hidden="true"></i> Solución <i class="fas fa-chevron-down" aria-hidden="true"></i>
            </button>
          </div>
          <div class="ejercicio-panel pista" id="c5m{mid}-pista" hidden>
            <p style="margin:0;">{pista}</p>
          </div>
          <div class="ejercicio-panel solucion" id="c5m{mid}-sol" hidden>
{solucion}
          </div>
        </div>
      </div>

'''


def sol(respuesta, bloque, parrafos):
    """Respuesta en negrita, el bloque de R ejecutado y la lectura por apartados."""
    p = [f"            <p><strong>Respuesta: {respuesta}</strong></p>",
         f'            <pre><code class="language-r">{codigo(bloque)}</code></pre>']
    for i, t in enumerate(parrafos):
        estilo = ' style="margin-bottom:0;"' if i == len(parrafos) - 1 else ""
        p.append(f"            <p{estilo}>{t}</p>")
    return "\n".join(p)


# --------------------------------------------------------------------------- M1 · kms y PetrolPrice
M1 = ejercicio(
    1,
    r'''<code>Seatbelts</code>, del paquete <code>datasets</code>, reúne varias series mensuales de Gran Bretaña de enero de 1969 a diciembre de 1984. Dos de sus columnas son <code>kms</code>, la distancia recorrida, y <code>PetrolPrice</code>, el precio de la gasolina. ¿Cuál de las dos tiene estacionalidad? Entrega:''',
    [r'''$\hat\rho_1$, $\hat\rho_{12}$, $\hat\rho_{24}$ y $\hat\rho_{36}$ de cada serie, en niveles y sobre $\nabla y$, con la banda que corresponde a cada caso.''',
     r'''Tu respuesta, diciendo qué fila de esa tabla engañaría si se leyera sola.''',
     r'''Cuántos rezagos dibujan <code>acf()</code> y <code>Acf()</code> si no se les pide nada, y qué no se podría saber con ellos.'''],
    r'''<code>Acf()</code> con <code>lag.max = 36</code> y <code>plot = FALSE</code> devuelve todos los valores de una vez; el primero es el rezago $0$. Para (c), mira la longitud de lo que devuelve cada función cuando no le das <code>lag.max</code>.''',
    sol(r'''<code>kms</code> es estacional y <code>PetrolPrice</code> no. En niveles las dos tienen $\hat\rho_{12}$ fuera de la banda; sobre $\nabla y$, solo la primera lo conserva.''',
        "m1",
        [r'''<strong>(a)</strong> En niveles, las dos series pasan de la banda de $0.141$ en el rezago $12$: $0.807$ y $0.498$. Sobre $\nabla y$, con la banda de $0.142$, <code>kms</code> conserva $0.733$, $0.643$ y $0.590$ en los tres múltiplos de $12$, y el precio se queda en $-0.034$, $0.013$ y $0.066$, todos dentro.''',
         r'''<strong>(b)</strong> La fila que engaña es la del precio en niveles. Su $\hat\rho_1 = 0.962$ dice que la serie se mueve despacio, y esa persistencia empuja también al $\hat\rho_{12}$; pero no es una fila de picos que decaen, como la de <code>kms</code>: en el $24$ vale $0.012$ y en el $36$, $-0.286$, el dibujo de una serie que sube y baja en ondas de varios años. Quitada esa persistencia con $\nabla$, en los múltiplos de $12$ no queda nada. En <code>kms</code> pasa lo contrario: $\nabla$ baja $\hat\rho_1$ a $0.174$ y deja en pie los picos estacionales, que decaen despacio. Es la lectura que la tabla del módulo hace con la TRM.''',
         r'''<strong>(c)</strong> Con $192$ datos, <code>acf()</code> llega al rezago $22$ y <code>Acf()</code> al $24$. Con el primero solo se ve el pico del $12$; con el segundo, el del $12$ y el del $24$. Dos picos no bastan para saber si la serie de picos decae o se corta, que es lo que el Módulo 4 necesita para elegir $P$ y $Q$: por eso hay que pedir al menos $3m = 36$.''']))

# --------------------------------------------------------------------------- M2 · rear
M2 = ejercicio(
    2,
    r'''La columna <code>rear</code> de <code>Seatbelts</code> cuenta cada mes los pasajeros del asiento trasero muertos o heridos graves en Gran Bretaña. Ajústale un SARIMA($1,0,1$)($0,1,1$)$_{12}$ y entrega:''',
    [r'''El modelo estimado, escrito con el operador $B$ y con cada uno de sus factores.''',
     r'''Los dos lados del igual ya multiplicados: qué rezagos toca cada uno, con qué coeficiente, y cuáles de esos coeficientes se estiman y cuáles salen del producto.''',
     r'''Cuántos parámetros estima el modelo, hasta qué rezago llega su ecuación y sobre cuántas observaciones se evalúa la verosimilitud.'''],
    r'''Escribe primero cada factor por separado, con su signo, como en la definición del módulo, y multiplica después los dos de cada lado. Para (c), <code>length(coef(f))</code> y <code>f$nobs</code> dan las cifras que tu cuenta tiene que reproducir.''',
    sol(r'''$(1-0.9697B)(1-B^{12})\,y_t = (1-0.8139B)(1-0.8477B^{12})\,\varepsilon_t$: tres parámetros, y cada lado toca los rezagos $1$, $12$ y $13$.''',
        "m2",
        [r'''<strong>(a)</strong> Con $\hat\phi = 0.9697$, $\hat\theta = -0.8139$ y $\hat\Theta = -0.8477$ los cuatro factores son $(1 - 0.9697B)$ y $(1 - B^{12})$ a la izquierda, y $(1 - 0.8139B)$ y $(1 - 0.8477B^{12})$ a la derecha. No hay $(1 - B)$: el modelo tiene $d = 0$. Pero $\hat\phi = 0.9697$, con error estándar $0.0282$, queda a $1.07$ errores estándar de $1$: si eso pide una diferencia regular es la pregunta del Módulo 3.''',
         r'''<strong>(b)</strong> Multiplicados, $1 - 0.9697B - B^{12} + 0.9697B^{13}$ y $1 - 0.8139B - 0.8477B^{12} + 0.6900B^{13}$, que es la tabla del bloque. Despejando $y_t$, $y_t = 0.9697\,y_{t-1} + y_{t-12} - 0.9697\,y_{t-13} + \varepsilon_t - 0.8139\,\varepsilon_{t-1} - 0.8477\,\varepsilon_{t-12} + 0.6900\,\varepsilon_{t-13}$. Se estiman los coeficientes de los rezagos $1$ a cada lado y el del $12$ de la derecha; el $1$ del rezago $12$ de la izquierda lo pone la diferencia, y los dos del rezago $13$ son productos: $\hat\phi$ por el $1$ de la diferencia a la izquierda, $\hat\theta\hat\Theta = 0.6900$ a la derecha.''',
         r'''<strong>(c)</strong> Tres parámetros gobiernan cinco coeficientes —el sexto, el $-1$ del rezago $12$, lo fija la diferencia—, y la ecuación llega al rezago $13$. La diferencia estacional cuesta $12$ observaciones: de las $192$ quedan las $180$ del <code>nobs</code>.''']))

# --------------------------------------------------------------------------- M3 · ny_childcare
M3 = ejercicio(
    3,
    r'''<code>ny_childcare</code>, del paquete <code>fpp3</code>, es el número de empleados, en miles, de los servicios de guardería infantil de la ciudad de Nueva York, mes a mes de enero de 1990 a abril de 2024. Decide sus diferencias en el orden del módulo y entrega:''',
    [r'''$D$, con las dos pruebas de <code>nsdiffs()</code> y la ACF de la serie sin tendencia en $12$, $24$ y $36$. Si las pruebas no coinciden, di a qué haces caso.''',
     r'''$d$, decidido después de $D$.''',
     r'''Un SARIMA($1,d,1$)($0,D,1$)$_{12}$ con tu $D$ —con deriva si $d + D = 1$— y otro con una diferencia estacional más: $\hat\Theta$, su error estándar y su distancia a $-1$ en errores estándar. ¿Qué dice cada uno?'''],
    r'''Para (a), repasa qué mide cada prueba de <code>nsdiffs()</code> en el aviso del final del módulo. Para (c), el error estándar de $\hat\Theta$ está en la diagonal de <code>$var.coef</code>.''',
    sol(r'''$D = 1$ y $d = 0$, con deriva. Con una diferencia estacional más, $\hat\Theta$ se pega a $-1$.''',
        "m3",
        [r'''<strong>(a)</strong> Las pruebas no coinciden: <code>"seas"</code> pide una diferencia estacional y <code>"ocsb"</code> ninguna. La ACF de $\nabla y$ desempata: $0.541$, $0.523$ y $0.563$ en $12$, $24$ y $36$, muy por encima de la banda de $0.097$ y sin decaer. Falta $\nabla_{12}$: $D = 1$.''',
         r'''<strong>(b)</strong> Sobre $\nabla_{12}y$, <code>ndiffs()</code> devuelve $0$: $d = 0$, porque $\nabla_{12}$ contiene a $\nabla$, como dice el desarrollo del principio del módulo. Pero la diferencia estacional no se llevó la tendencia: la convirtió en una constante, la media de $\nabla_{12}y$, unos $0.83$ miles de empleados por año, como las $12$ unidades por año de la tienda. El modelo la tiene que llevar: con $d = 0$ y $D = 1$, <code>include.drift = TRUE</code>.''',
         r'''<strong>(c)</strong> Con $D = 1$ y deriva, $\hat\Theta = -0.8397$ queda a $6.01$ errores estándar de $-1$. Con $D = 2$, $\hat\Theta = -1.000$ queda a $0.000$: el MA estacional cancela la diferencia estacional que sobra. Es la señal del módulo, y aquí apunta a donde ya apuntaban la ACF y la prueba: la segunda diferencia estacional sobra. Sin la deriva, con $D = 1$, el AR la imita con $\hat\phi = 0.9934$ en lugar de $0.9504$ y el AICc empeora $5.74$ puntos —los dos modelos tienen los mismos $d$ y $D$, así que aquí sí se comparan—; la lectura de $\hat\Theta$ no cambia.''']))

# --------------------------------------------------------------------------- M4 · simulada
M4 = ejercicio(
    4,
    r'''Una serie simulada, para leer un correlograma sabiendo qué hay detrás: $240$ meses de un SARIMA($0,0,1$)($1,0,0$)$_{12}$ con $\theta = 0.5$ y $\Phi = 0.6$, escrito como un ARMA ya multiplicado: <code>set.seed(2026); y &lt;- ts(arima.sim(list(ar = c(rep(0, 11), 0.6), ma = 0.5), n = 240), frequency = 12)</code>. Haz como si no conocieras el modelo y entrega:''',
    [r'''La ACF y la PACF muestrales en los rezagos $1$, $2$, $3$, $11$, $12$, $13$, $24$ y $36$, con su banda.''',
     r'''Los órdenes que propondrías leyendo solo esos números con la tabla del módulo, y qué barras son satélites.''',
     r'''El modelo ajustado frente a los valores verdaderos, con su Ljung–Box de $24$ rezagos.'''],
    r'''Lee por separado los rezagos bajos y los múltiplos de $12$, cada grupo con la tabla del módulo, y vuelve al apartado de los satélites para los rezagos que quedan.''',
    sol(r'''la lectura lleva al modelo verdadero, ($0,0,1$)($1,0,0$)$_{12}$, con dos parámetros.''',
        "m4",
        [r'''<strong>(a) y (b)</strong> En los rezagos bajos, la ACF vale $0.298$ en el $1$ y queda dentro de la banda de $0.127$ en el $2$ y el $3$, mientras la PACF baja alternando de signo ($0.298$, $-0.215$, $0.097$): un MA($1$) regular. En los múltiplos de $12$ la ACF decae ($0.490$, $0.345$, $0.147$) y la PACF se corta después del $12$ ($0.392$, y luego $0.024$): un SAR($1$)$_{12}$. Quedan el $11$ y el $13$: en la ACF, $0.129$ y $0.108$, en el borde de la banda, y en la PACF el $0.218$ del $11$ y el $-0.198$ del $13$. Son los satélites del producto —la ACF teórica les da $0.24$ a los dos, y la PACF teórica $0.30$ y $-0.23$— y no piden parámetros.''',  # [M4-01]
         r'''<strong>(c)</strong> $\hat\theta = 0.4990$ y $\hat\Phi = 0.5732$, a menos de un error estándar de $0.5$ y $0.6$, y Ljung–Box($24$) no rechaza ($p = 0.3129$). Con $240$ meses la lectura no siempre sale tan limpia: con las semillas $1$ a $200$, la ACF y la PACF salen como aquí, dentro o fuera de la banda, en los rezagos $1$ a $3$, $12$ y $24$ en $109$; y si además la ACF decae en $12$, $24$ y $36$ y la PACF alterna en $1$, $2$ y $3$, en $93$.''']))  # [M4-03]

# --------------------------------------------------------------------------- M5 · woolyrnq
M5 = ejercicio(
    5,
    r'''<code>woolyrnq</code>, del paquete <code>forecast</code>, es la producción trimestral de hilo de lana en Australia, en toneladas, de marzo de 1965 a septiembre de 1994. Con $m = 4$, el <em>airline</em> es $(1-B)(1-B^{4})\,y_t = (1+\theta B)(1+\Theta B^{4})\,\varepsilon_t$. Ajústalo y entrega:''',
    [r'''Los pesos $\psi_0$ a $\psi_8$: dónde están los escalones y cuánto sube cada uno.''',
     r'''$\sigma_h$ para $h = 1, \dots, 8$ desde esos pesos, frente a la que usa <code>forecast()</code> para su intervalo.''',
     r'''$\sigma_4/\sigma_1$ frente a la de una caminata aleatoria con la misma $\sigma$, y el salto al cruzar el rezago estacional: $\sigma_5/\sigma_4$ frente a $\sigma_4/\sigma_3$.'''],
    r'''A la izquierda, $(1-B)(1-B^{4})$ ya multiplicado es $1 - B - B^{4} + B^{5}$; con los dos lados expandidos, <code>ARMAtoMA()</code> da los pesos. Para (b), el intervalo del $95\,\%$ de <code>forecast()</code> se extiende $1.96\,\sigma_h$ a cada lado del pronóstico.''',
    sol(r'''los pesos suben a escalones cada cuatro trimestres, y en el primer año la incertidumbre crece más despacio que en una caminata.''',
        "m5",
        [r'''<strong>(a)</strong> Con $\hat\theta = -0.1505$ y $\hat\Theta = -0.7177$, $\psi_1 = \psi_2 = \psi_3 = 0.8495$, que es $1 + \hat\theta$. En el rezago estacional el peso sobresale, $\psi_4 = 1.1318$, y los tres siguientes se quedan en $1.0893$; en el $8$ vuelve a sobresalir, $1.3716$. Cada uno de esos picos queda $1 + \hat\Theta = 0.2823$ por encima del peso anterior. Y la meseta sube de un año al siguiente, de $0.8495$ a $1.0893$: es el escalón del módulo, con $m = 4$ en lugar de $12$, y el pico de cada $\psi_{4k}$ va encima.''',  # [M5-01]
         r'''<strong>(b)</strong> Las dos filas coinciden: $436.3$, $572.5$, $682$… toneladas. <code>forecast()</code> no hace nada distinto de la suma de los $\psi_j^2$.''',
         r'''<strong>(c)</strong> $\sigma_4/\sigma_1 = 1.7791$, frente a $\sqrt{4} = 2$ de una caminata con la misma $\sigma$: en el primer año el MA regular, negativo, amortigua la integración. Al cruzar el rezago estacional la desviación crece más deprisa, $\sigma_5/\sigma_4 = 1.1852$ frente a $\sigma_4/\sigma_3 = 1.1381$, porque $\sigma_5$ es la primera que incluye $\psi_4$, el peso del rezago estacional. El modelo pasa Ljung–Box con $2m = 8$ rezagos ($p = 0.2522$), que aquí no llegan al tope de $T/5 = 23.8$.''']))  # [M5-02]

# --------------------------------------------------------------------------- M6 · souvenirs
M6 = ejercicio(
    6,
    r'''<code>souvenirs</code>, del paquete <code>fpp3</code>, son las ventas mensuales de una tienda de recuerdos del muelle de una ciudad de playa de Queensland, Australia: $84$ meses desde enero de 1987. Sobre su logaritmo, recorre la rejilla del módulo —$p, q \in \{0,1,2\}$ y $P, Q \in \{0,1\}$, con $d = D = 1$ fijos— y entrega:''',
    [r'''El mejor modelo por AICc, el mejor por BIC y cuántos quedan a menos de dos puntos del primero.''',
     r'''Con cuántos rezagos haces Ljung–Box, y cuántos de los $36$ modelos lo pasan al $5\,\%$.''',
     r'''Un compañero ajusta un SARIMA($0,0,2$)($1,1,1$)$_{12}$ con deriva y le sale un AICc unos $4$ puntos menor que el de tu primero. ¿Lo pones en cabeza de tu tabla?'''],  # [M6-01]
    r'''Para (b), la regla del módulo tiene dos partes. Para (c), antes de comparar dos AICc, mira el <code>$nobs</code> de cada uno.''',
    sol(r'''el ($1,1,0$)($0,1,1$)$_{12}$ es el primero por AICc y por BIC, pero otros seis modelos quedan a menos de dos puntos de él. El del compañero no entra en la tabla.''',
        "m6",
        [r'''<strong>(a)</strong> El ($1,1,0$)($0,1,1$)$_{12}$ tiene el menor AICc, $-34.63$, y también el menor BIC. A menos de dos puntos de él —el umbral que el curso toma por convención— hay otros seis modelos (el bloque cuenta siete porque incluye al primero), entre ellos el <em>airline</em> ($-34.19$): con $71$ observaciones, la rejilla no los separa. Los dos primeros tienen dos parámetros cada uno.''',
         r'''<strong>(b)</strong> $2m = 24$ pasa del tope: con $84$ datos, $T/5$ deja $16$ rezagos. Con $16$, pasan $32$ de los $36$, y los seis primeros, todos, con $p$ entre $0.3479$ y $0.7851$. El diagnóstico tampoco los separa.''',
         r'''<strong>(c)</strong> No. Su modelo tiene $d = 0$: su verosimilitud se evalúa sobre $72$ observaciones de $\nabla_{12}\log y$, y las de la rejilla sobre $71$ de $\nabla\nabla_{12}\log y$. Es la trampa del Hábito 1 con $d$ en lugar de $D$: los dos AICc no están en la misma escala, y los cuatro puntos no dicen nada. Para elegir entre las dos especificaciones de las diferencias hace falta otra herramienta: las pruebas del Módulo 3 o una comparación fuera de muestra.''']))

# --------------------------------------------------------------------------- M7 · wineind
M7 = ejercicio(
    7,
    r'''<code>wineind</code>, del paquete <code>forecast</code>, son las ventas totales de vino de los productores australianos en botellas de hasta un litro, de enero de 1980 a agosto de 1994. Ajusta el <em>airline</em> con el logaritmo dentro del modelo (<code>lambda = 0</code>), comprueba su diagnóstico y entrega, en la escala de la serie:''',
    [r'''El intervalo del $95\,\%$ a $12$ y a $24$ meses, y cuánto queda por debajo y cuánto por encima del pronóstico central.''',
     r'''Qué es ese pronóstico central, y cuánto vale la media a esos dos horizontes.''',
     r'''La media exacta, calculada desde la escala logarítmica, frente a la que da <code>biasadj = TRUE</code>.'''],
    r'''Con <code>lambda = 0</code>, <code>forecast()</code> deshace el logaritmo por ti: el recuadro del módulo sobre $\exp$ dice qué devuelve. Para (c), $\sigma_h$ sale del ancho del intervalo en la escala logarítmica.''',
    sol(r'''a $12$ meses el intervalo va de $21\,537$ a $31\,587$ alrededor de $26\,082$, que es la mediana; la media es $26\,207$.''',
        "m7",
        [r'''<strong>(a)</strong> El <em>airline</em> pasa Ljung–Box($24$) por poco ($p = 0.068$). A $12$ meses el intervalo deja $4\,545$ por debajo del centro y $5\,505$ por encima; a $24$, $5\,270$ y $6\,604$. Por arriba es un $21\,\%$ más largo a $12$ meses: es la asimetría que produce $\exp$, no un defecto del modelo.''',  # [M7-01]
         r'''<strong>(b)</strong> El centro es $\exp$ del pronóstico en logaritmos: la mediana. La media es algo mayor, $26\,207$ a $12$ meses y $26\,266$ a $24$.''',
         r'''<strong>(c)</strong> La media exacta, $e^{\mu + \sigma_h^2/2}$, da las mismas cifras que <code>biasadj = TRUE</code> redondeadas a la unidad: la aproximación $1 + \sigma_h^2/2$ basta con estas $\sigma_h$. Cuál de las dos, mediana o media, conviene informar depende de cómo se vaya a medir el error, que es del Capítulo 6.''']))

# --------------------------------------------------------------------------- M8 · minería del carbón
M8 = ejercicio(
    8,
    r'''En <code>us_employment</code>, del paquete <code>fpp3</code>, la serie «Mining and Logging: Coal Mining» es el empleo mensual en la minería del carbón de Estados Unidos; tiene datos desde enero de 1985. Es una serie mensual. ¿Tiene estacionalidad? Aplícale las comprobaciones de la TRM y entrega:''',
    [r'''La prueba automática, con las dos versiones de <code>nsdiffs()</code>.''',
     r'''El correlograma de la serie sin tendencia en $12$, $24$ y $36$, con su banda.''',
     r'''Un SAR($1$)$_{12}$ forzado sobre la caminata: su $t$ y su AICc frente al modelo sin parte estacional. Y qué elige <code>auto.arima()</code> con búsqueda exhaustiva.'''],
    r'''Sigue la tabla del apartado de la TRM fila por fila; el ajuste forzado es el ARIMA($0,1,0$) con un SAR($1$)$_{12}$ añadido.''',
    sol(r'''no tiene estacionalidad: las comprobaciones van todas en la misma dirección.''',
        "m8",
        [r'''<strong>(a)</strong> <code>nsdiffs()</code> devuelve $0$ con <code>"seas"</code> y con <code>"ocsb"</code>.''',
         r'''<strong>(b)</strong> Sobre $\nabla y$, los rezagos $12$, $24$ y $36$ valen $-0.0084$, $0.0458$ y $-0.0062$, muy dentro de la banda de $0.0961$.''',
         r'''<strong>(c)</strong> El SAR($1$)$_{12}$ forzado da $\hat\Phi = 0.0117$ con error estándar $0.0490$: $t = 0.2395$. Y su AICc, $1764.99$, es peor que el del modelo sin parte estacional, $1763.03$; los dos tienen $d = 1$ y $D = 0$ y se evalúan sobre las mismas $416$ observaciones, así que aquí sí se comparan. <code>auto.arima()</code> devuelve un ARIMA($2,1,1$) con deriva, sin nada estacional. Como en la TRM, las comprobaciones no son independientes —salen de los mismos meses—; lo que pesa es que ninguna deja resquicio.''']))  # [M8-01]

# --------------------------------------------------------------------------- M9 · canadian_gas
M9 = ejercicio(
    9,
    r'''<code>canadian_gas</code>, del paquete <code>fpp3</code>, es la producción mensual de gas de Canadá, en miles de millones de metros cúbicos, de enero de 1960 a febrero de 2005. Si la producción de cada día fuera parecida, la del mes sería proporcional a sus días. Sobre su logaritmo, con errores <em>airline</em>, añade $\log(\text{días del mes})$ como regresor y entrega:''',
    [r'''$\hat\beta$, su error estándar y los dos estadísticos $t$: contra $\beta = 0$ y contra $\beta = 1$.''',
     r'''Lo que cambia el AICc al añadir el regresor, y por qué aquí sí se puede comparar.''',
     r'''Qué concluyes sobre la proporcionalidad, y si la conclusión depende del modelo que se elija para el error.'''],
    r'''<code>monthdays()</code> da los días de cada mes, y el regresor entra con <code>xreg</code>. Para (c), mira el diagnóstico del modelo y vuelve a estimar $\beta$ con el error que elija <code>auto.arima()</code>.''',
    sol(r'''el regresor aporta ($t = 4.01$ contra $0$) y la proporcionalidad no se rechaza ($t = -0.96$ contra $1$), pero los datos admiten un intervalo ancho para $\beta$.''',
        "m9",
        [r'''<strong>(a)</strong> $\hat\beta = 0.8073$ con error estándar $0.2012$: $t = 4.0126$ contra $0$ y $t = -0.9577$ contra $1$.''',
         r'''<strong>(b)</strong> El AICc pasa de $-2080.12$ a $-2093.89$: mejora $13.76$ puntos (el bloque hace la resta con los valores sin redondear). Se puede comparar porque los dos modelos tienen los mismos $d = 1$ y $D = 1$ y se evalúan sobre los mismos datos; solo cambia el regresor.''',  # [M9-02]
         r'''<strong>(c)</strong> No rechazar $\beta = 1$ no es confirmarlo: el intervalo del $95\,\%$, $\hat\beta \pm 1.96$ errores estándar, va de $0.413$ a $1.202$. Además, Ljung–Box($24$) rechaza ($p$ del orden de $10^{-13}$): el <em>airline</em> no recoge toda la estructura de esta serie, y los errores estándar dependen de ese modelo. Con el error que elige <code>auto.arima()</code> con el regresor, un SARIMA($2,1,1$)($2,1,1$)$_{12}$, $\hat\beta = 0.7967$ con error estándar $0.2019$: $\hat\beta$ apenas se mueve. Pero ese modelo tampoco pasa Ljung–Box ($p$ del orden de $10^{-9}$), así que los errores estándar de los dos son aproximados. Lo que se sostiene es que $\hat\beta$ ronda $0.8$ y que estos datos no separan $0.8$ de $1$.''']))  # [M9-01]

# --------------------------------------------------------------------------- M10 · us_gasoline
M10 = ejercicio(
    10,
    r'''<code>us_gasoline</code>, del paquete <code>fpp3</code>, es la gasolina para motores suministrada en Estados Unidos, en millones de barriles por día, semana a semana desde la semana $6$ de 1991 hasta la $3$ de 2017. Con datos semanales, $m = 365.25/7$. Entrega:''',
    [r'''Cuántas observaciones pierde un SARIMA($0,1,1$)($0,1,1$)$_{52}$ y cuántas una regresión armónica con errores ARIMA($p,1,q$), y cuántos términos cuesta la armónica con cada $K$.''',
     r'''El $K$ que elige el AICc entre $K = 4$, $8$, $12$ y $16$.''',
     r'''Un compañero ve que el AICc del SARIMA es unos $219$ puntos mayor que el de la armónica con ese $K$, y concluye que la armónica es mucho mejor. ¿Qué le contestas?'''],  # [M10-02]
    r'''Para (a), el <code>$nobs</code> de cada ajuste dice cuántos datos quedan. Para (c), compara el <code>$nobs</code> de los dos ajustes.''',
    sol(r'''$K = 12$, con $24$ términos. Su AICc y el del SARIMA no se pueden comparar.''',
        "m10",
        [r'''<strong>(a)</strong> De $1355$ semanas, el SARIMA usa $1302$: pierde $53$, las $52$ de $\nabla_{52}$ y una de $\nabla$. La armónica con $d = 1$ usa $1354$: pierde una. Los términos son $2K$ —$8$, $16$, $24$ y $32$— sea cual sea $m$. Y el SARIMA necesita un periodo entero: el bloque redondea a $52$ un año que tiene $52.18$ semanas, y los senos y cosenos usan el valor exacto.''',  # [M10-01]
         r'''<strong>(b)</strong> Dentro de la familia armónica, donde todos los modelos comparten datos, el AICc baja de $109.08$ con $K = 4$ a $1.17$ con $K = 8$ y a $-25.72$ con $K = 12$, y vuelve a subir con $K = 16$: $K = 12$.''',
         r'''<strong>(c)</strong> Que esos dos números no se comparan: la armónica evalúa su verosimilitud sobre $1354$ observaciones de $\nabla y$, y el SARIMA sobre $1302$ de $\nabla\nabla_{52}y$. Es la trampa de la tabla del módulo con $m = 52$, y con $m$ grande pesa más: la diferencia estacional se come un año entero de datos. Entre las dos familias, solo una comparación fuera de muestra decide.''']))


AVISO_M3 = ('      <p>Las tres cuadrículas de la tienda están hechas con fórmulas en la hoja «M3 Diferenciar» del libro de '
            f'Excel del capítulo: el {XLSX}, con las rejillas en blanco, y {XLSX_SOL}. El Módulo 11 presenta el libro entero.</p>\n\n')
ANCLA_M3 = '      <h3>Las cuatro combinaciones</h3>\n'
AVISO_M7 = ('      <p>La hoja «M7 Pronóstico» del mismo libro de Excel —el ' + XLSX + ' y ' + XLSX_SOL + '— rehace este '
            'pronóstico a $24$ meses celda a celda: la recursión del <em>airline</em> en logaritmos, las bandas con '
            '$\\sigma_h$ y la vuelta a pasajeros con $\\exp$.</p>\n\n')
ANCLA_M7 = '      <p>Una serie y un modelo no prueban que el recorrido funcione siempre.'

POR_PLANTILLA = {
    "templates_1_3.html": {1: M1, 2: M2, 3: M3},
    "templates_4_6.html": {4: M4, 5: M5, 6: M6},
    "templates_7_9.html": {7: M7, 8: M8, 9: M9},
    "templates_10_11.html": {10: M10},
}


def inserta(texto, modulo, bloque):
    """Antes del primer `<aside class="fuentes-modulo"` que sigue a `<template id="module-N">`."""
    ini = texto.index(f'<template id="module-{modulo}">')
    fin = texto.index("</template>", ini)
    pos = texto.index(ASIDE, ini)
    assert pos < fin, f"el aside del módulo {modulo} no está dentro de su plantilla"
    return texto[:pos] + bloque + texto[pos:]


def una(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, (viejo[:80], texto.count(viejo))
    return texto.replace(viejo, nuevo)


def aplica(plantillas):
    for nombre, mods in POR_PLANTILLA.items():
        t = plantillas[nombre]
        for mid, bloque in mods.items():
            t = inserta(t, mid, bloque)
        plantillas[nombre] = t
    plantillas["templates_1_3.html"] = una(plantillas["templates_1_3.html"], ANCLA_M3, AVISO_M3 + ANCLA_M3)
    plantillas["templates_7_9.html"] = una(plantillas["templates_7_9.html"], ANCLA_M7, AVISO_M7 + ANCLA_M7)
    return plantillas
