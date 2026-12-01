#!/usr/bin/env python3
"""R5 del capítulo 5 · T5.2: los ejercicios 1, 2 y 3 del Módulo 11, rehechos (D10), y la frase que dice
cuántas preguntas tiene la autoevaluación.

No se ejecuta solo: lo importa `r5_edita.py`. Sustituye entero el tramo que va de «Ejercicios propuestos»
hasta la nota del libro de Excel. El código de las soluciones se lee de `r5_bloques/e1.out`, `e2.out` y
`e3.out`; las cifras de prosa que no salen bajo un `#>`, de `r5_cifras.out` (etiqueta en comentario).

Frases marcadas (firma de la R4):
- se conservan INTACTAS, copiadas byte a byte de la base: c5-m11-41 (pista del E1), c5-m11-46 (respuesta del
  E2), c5-m11-93 y c5-m11-94 (lectura del E3);
- cambia de texto c5-m11-92 (las cifras son las de la serie nueva del E3; las dos citas se conservan);
- desaparecen c5-m11-40, -42 y -45 (E1 con co2), -47 y -91 (E2 con USAccDeaths) y -48, -49 y -51 (E3 con la
  TRM y co2). `r5_registro_maestra.py` las pasa a `fuera` con su motivo.
"""
import html
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
INICIO = "      <h3>Ejercicios propuestos</h3>\n"
FIN = '      <div class="note">\n        <h4><i class="fas fa-file-excel" aria-hidden="true"></i>'
CONSERVA = ["c5-m11-41", "c5-m11-46", "c5-m11-93", "c5-m11-94"]
CAMBIA = ["c5-m11-92"]
RETIRA = ["c5-m11-40", "c5-m11-42", "c5-m11-45", "c5-m11-47", "c5-m11-91", "c5-m11-48", "c5-m11-49", "c5-m11-51"]


def codigo(nombre):
    t = (AQUI / "r5_bloques" / f"{nombre}.out").read_text(encoding="utf-8")
    t = "\n".join(l.rstrip() for l in t.rstrip("\n").splitlines())
    return html.escape(t, quote=False)


def marca(texto, ident):
    """El elemento `<span data-afirma="ident">…</span>` entero, con los `<span>` anidados equilibrados."""
    ini = texto.index(f'<span data-afirma="{ident}">')
    prof, i = 0, ini
    for m in re.finditer(r"<span\b|</span>", texto[ini:]):
        prof += 1 if m.group(0) == "<span" else -1
        if prof == 0:
            return texto[ini:ini + m.end()]
    raise ValueError(ident)


def cita(texto, ident, n):
    """La n-ésima `<cite …>…</cite>` (desde 0) dentro de la marca `ident` de la base."""
    return re.findall(r"<cite\b.*?</cite>", marca(texto, ident), flags=re.S)[n]


ULTIMO = ' style="margin-bottom:0;"'


def boton(eid):
    return f'''        <div class="ejercicio-acciones">
          <button type="button" class="ejercicio-boton" aria-expanded="false" aria-controls="{eid}-pista">
            <i class="fas fa-lightbulb" aria-hidden="true"></i> Pista <i class="fas fa-chevron-down" aria-hidden="true"></i>
          </button>
          <button type="button" class="ejercicio-boton" aria-expanded="false" aria-controls="{eid}-sol">
            <i class="fas fa-key" aria-hidden="true"></i> Solución <i class="fas fa-chevron-down" aria-hidden="true"></i>
          </button>
        </div>
'''


def ejercicio(n, enunciado, entregables, pista, respuesta, bloque, lectura):
    eid = f"c5e{n}"
    items = "\n".join(f"          <li>{e}</li>" for e in entregables)
    return (f'''      <div class="ejercicio-guiado">
        <p class="ejercicio-enunciado" style="margin-bottom: 0.75rem;"><span class="ejercicio-numero">{n}.</span>{enunciado}</p>
        <ol style="list-style-type: lower-alpha; margin-top: 0.5rem; margin-bottom: 0;">
{items}
        </ol>
''' + boton(eid) + f'''        <div class="ejercicio-panel pista" id="{eid}-pista" hidden>
          <p style="margin:0;">{pista}</p>
        </div>
        <div class="ejercicio-panel solucion" id="{eid}-sol" hidden>
          <p><strong>Respuesta: {respuesta}</strong></p>
          <pre><code class="language-r">{codigo(bloque)}</code></pre>
''' + "\n".join(f'          <p{ULTIMO if i == len(lectura) - 1 else ""}>{t}</p>'
                for i, t in enumerate(lectura)) + '''
        </div>
      </div>

''')


def nuevo_tramo(base):
    m41, m46, m93, m94 = (marca(base, i) for i in CONSERVA)
    citas92 = re.findall(r"<cite\b.*?</cite>", marca(base, "c5-m11-92"), flags=re.S)
    assert len(citas92) == 2, len(citas92)            # §9.9 de FPP3 y p. 233 de Cryer y Chan
    m92 = ('<span data-afirma="c5-m11-92">la comparación de AICc hay que <strong>rechazarla</strong> '
           + citas92[0] + ': $-1426.52$ y $-1403.56$ están a $22.96$ puntos, pero uno se calcula sobre $440$ '
           'observaciones de $\\nabla\\log y$ y el otro sobre $429$ de $\\nabla_{12}\\log y$ ' + citas92[1] + '</span>')        # [E3-01]

    e1 = ejercicio(
        1,
        r'''En <code>PBS</code>, del paquete <code>tsibbledata</code>, suma el coste de todas las recetas del grupo ATC2 «A10», que la propia tabla describe como <em>antidiabetic therapy</em>: $204$ meses, en dólares australianos, desde julio de 1991. Recorre el ciclo completo, como el Módulo 7, y entrega:''',
        [r'''La transformación, $D$ y $d$, cada uno con su evidencia.''',
         r'''La rejilla con tus $d$ y $D$ fijos —$p \le 3$, $q \le 2$, $P, Q \le 1$—: el modelo que eliges, por qué y con qué diagnóstico.''',
         r'''Tu modelo frente al <em>airline</em>: cuál te quedas, y con qué argumento.''',
         r'''El pronóstico a $12$ y a $24$ meses, en dólares, con el intervalo del $95\,\%$ y la media.'''],
        r'''Para $D$ y $d$, sigue el orden del Módulo 3. ''' + m41 + r''' Si $d + D = 1$, la serie diferenciada no tiene por qué tener media cero: <code>include.drift = TRUE</code>. Para (c), repasa los dos hábitos del Módulo 6.''',
        r'''logaritmo, $D = 1$ y $d = 0$, y un SARIMA($3,0,0$)($0,1,1$)$_{12}$ con deriva. El <em>airline</em> no pasa el diagnóstico.''',
        "e1",
        [r'''<strong>Lo que hay que entender.</strong> <strong>(a)</strong> <code>BoxCox.lambda()</code> da $0.131$, cerca de $0$: logaritmo. Las dos pruebas de <code>nsdiffs()</code> discrepan, y la ACF de la serie sin tendencia desempata: $0.820$, $0.699$ y $0.637$ en $12$, $24$ y $36$, decayendo despacio. $D = 1$. Sobre $\nabla_{12}\log y$, <code>ndiffs()</code> devuelve $0$: $d = 0$, con deriva.''',
         r'''<strong>(b)</strong> De los $48$ modelos, el mejor es el ($3,0,0$)($1,1,1$)$_{12}$, y otros dos quedan a menos de dos puntos de él —la distancia que el curso toma por convención como indistinguible—: el ($3,0,1$)($1,1,1$)$_{12}$ y el ($3,0,0$)($0,1,1$)$_{12}$, este a $1.24$ puntos. Los tres pasan Ljung–Box($24$), algo que solo consiguen seis de los $48$; el ($3,0,0$)($0,1,1$)$_{12}$ tiene menos parámetros que los otros dos y el mejor BIC, y es el que se elige. Su $\hat\Theta = -0.7378$ (e.e. $0.0659$) queda a $3.98$ errores estándar de $-1$: no hay señal de que sobre la diferencia estacional.''',  # [E1-01]
         r'''<strong>(c)</strong> El <em>airline</em> tiene $d = 1$: su AICc ($-504.3667$) se calcula sobre $191$ observaciones de otra serie diferenciada y no se compara con el de la rejilla, que usa $192$. Lo que decide es el diagnóstico: el <em>airline</em> no pasa Ljung–Box($24$) ($p &lt; 10^{-4}$), y el modelo elegido sí.''',
         r'''<strong>(d)</strong> A $12$ meses, la mediana es de $23.87$ millones de dólares, con un intervalo de $20.93$ a $27.22$, y la media, $23.92$; a $24$ meses, $26.76$ millones, de $23.32$ a $30.71$, con media $26.82$. Como en el Módulo 7, el intervalo es más largo por arriba.'''])

    e2 = ejercicio(
        2,
        r'''Una serie simulada de la que conoces el modelo —un <em>airline</em> con $\theta = -0.4$ y $\Theta = -0.6$, $96$ meses—: <code>set.seed(11); e &lt;- rnorm(109); w &lt;- e[14:109] - 0.4 * e[13:108] - 0.6 * e[2:97] + 0.24 * e[1:96]; y &lt;- ts(diffinv(diffinv(w, lag = 1), lag = 12, xi = 100 + 10 * sin(2 * pi * (1:12) / 12))[-(1:13)], start = c(2017, 1), frequency = 12)</code>. Decide $d$ y $D$ de dos formas: llamando primero a <code>ndiffs()</code> y luego a <code>nsdiffs()</code>, y al revés. Entrega:''',
        [r'''Lo que da cada camino.''',
         r'''El modelo al que lleva cada uno, con $q = Q = 1$, y cuál es el bueno, justificado <strong>sin usar el AICc</strong>.''',
         r'''Si la serie diferenciada depende del orden en que se aplican las dos diferencias, y por qué entonces los dos caminos no llegan al mismo modelo.'''],
        r'''Para (b), haz Ljung–Box con los rezagos que admite una serie de $96$ datos. Para (c), calcula <code>diff(diff(y, lag = 12))</code> y <code>diff(diff(y), lag = 12)</code> antes de contestar.''',
        r'''con <code>ndiffs()</code> primero sale $d = 0$ y $D = 1$; con <code>nsdiffs()</code> primero, $D = 1$ y $d = 1$, que es el modelo verdadero. Solo el segundo pasa el diagnóstico. ''' + m46 + '.',
        "e2",
        [r'''<strong>Lo que hay que entender.</strong> Restadas en cualquier orden, las dos diferencias dan la misma serie: la diferencia máxima es $0$. Lo que no conmuta es la decisión. Con la estacionalidad dentro, <code>ndiffs()</code> devuelve $0$, y el camino (a) nunca llega a aplicar $\nabla$; quitada la estación —con $\nabla_{12}$, o desestacionalizando con STL—, la misma prueba pide una diferencia.''',  # [E2-02]
         r'''El modelo de (a) deja estructura en los residuales: con $96$ datos, $T/5$ deja $19$ rezagos, y Ljung–Box($19$) da $p &lt; 10^{-4}$, también con la deriva que pide $d + D = 1$ ($p$ del orden de $10^{-13}$). El de (b) la pasa ($p = 0.9042$), con $\hat\theta = -0.6600$ y $\hat\Theta = -0.6507$ frente a los $-0.4$ y $-0.6$ verdaderos. La semilla está elegida para que salga la trampa: con el mismo generador aparece en $99$ de las semillas $1$ a $400$.''']  # [E2-01]
    )

    e3 = ejercicio(
        3,
        r'''En <code>aus_retail</code>, del paquete <code>tsibbledata</code>, la serie de Australia Meridional del sector «Cafes, restaurants and takeaway food services» (cafés, restaurantes y comida para llevar) es la facturación mensual, en millones de dólares australianos, de abril de 1982 a diciembre de 2018. Trabaja con su logaritmo y entrega:''',
        [r'''Para $D = 0$ y para $D = 1$, el $d$ que da el orden del Módulo 3 y el mejor modelo por AICc de cada rejilla —$p, q \le 2$; $P, Q \le 1$—, con su $n$ efectivo y su Ljung–Box($24$).''',
         r'''Cuál eliges y por qué. Un compañero se queda con el de $D = 0$, que le saca unos $23$ puntos de AICc al otro: ¿qué le contestas?''',  # [E3-01]
         r'''Los dos ganadores, comparados fuera de muestra: entrena hasta diciembre de 2016 y mide el RMSE de los $24$ meses siguientes, en millones de dólares. ¿Qué añade esa comparación?'''],
        r'''Para (a), en las dos rejillas sale $d + D = 1$: con deriva. Para (b), el Módulo 6 tiene las dos herramientas que hacen falta, y mira también los coeficientes estacionales del ganador de $D = 0$. Para (c), con <code>lambda = 0</code> el pronóstico ya vuelve a la escala original.''',
        r'''con $D = 0$ el orden da $d = 1$ y gana el ($2,1,0$)($1,0,1$)$_{12}$; con $D = 1$ da $d = 0$ y gana el ($1,0,2$)($1,1,1$)$_{12}$. Se elige el segundo, y no por el AICc: el de $D = 0$ deja estructura en los residuales. Fuera de muestra pronostican casi igual, porque son casi el mismo modelo.''',
        "e3",
        [r'''<strong>Lo que hay que entender.</strong> En (a), <code>ndiffs()</code> pide $d = 1$ sobre la serie sin diferencia estacional y $d = 0$ sobre $\nabla_{12}\log y$: los dos modelos difieren en $d$ y en $D$. En (b), ''' + m92 + r'''. Aquí la lectura ingenua sí engaña: elige el modelo de $D = 0$, que no pasa el diagnóstico. Lo que sí se puede mirar en los dos es ''' + m93 + r''': ninguno de los $36$ modelos de $D = 0$ pasa Ljung–Box($24$) —el mejor da $p = 0.0367$—, y el ganador de $D = 1$ lo pasa con $0.2564$. ''' + m94 + r'''. Por eso la respuesta no es «el de $D = 1$ porque su $p$ es mayor», sino «el de $D = 0$ no, porque le queda estructura por modelar».''',
         r'''Hay una razón para que los dos se parezcan tanto: el ganador de $D = 0$ estima $\hat\Phi = 0.9936$, a $1.85$ errores estándar de $1$. Es casi una diferencia estacional escrita como un AR, y con ella el modelo de $D = 0$ es casi el de $D = 1$.''',
         r'''<strong>(c)</strong> Entrenando hasta 2016 y midiendo los $24$ meses de 2017 y 2018, el RMSE es de $14.90$ millones con $D = 0$ y de $15.49$ con $D = 1$: en esta partición gana, por poco, el que se descarta. Repetido desde $133$ orígenes, de diciembre de 2006 a diciembre de 2017, con el error de los $12$ meses siguientes, el RMSE medio es de $8.16$ con $D = 0$ y de $7.94$ con $D = 1$, y cada uno gana en la mitad de los orígenes: los dos pronostican igual. Lo que añade la comparación fuera de muestra es una medida en la misma escala, que el AICc no podía dar; lo que no hace es darle la razón a uno. La elección del de $D = 1$ se apoya en el diagnóstico —al de $D = 0$ le queda estructura—, no en que pronostique mejor.'''])  # [E3-02]

    return INICIO + "\n" + e1 + e2 + e3


QUIZ_VIEJO = ('<p class="text-sm" style="margin-bottom:0;">Ocho preguntas de los cuatro tipos: opción única, selección')
QUIZ_NUEVO = ('<p class="text-sm" style="margin-bottom:0;">Once preguntas de los cuatro tipos: opción única, selección')


def aplica(plantillas):
    t = plantillas["templates_10_11.html"]
    ini = t.index(INICIO)
    fin = t.index(FIN, ini)
    t = t[:ini] + nuevo_tramo(t) + t[fin:]
    assert t.count(QUIZ_VIEJO) == 1
    t = t.replace(QUIZ_VIEJO, QUIZ_NUEVO)
    plantillas["templates_10_11.html"] = t
    return plantillas
