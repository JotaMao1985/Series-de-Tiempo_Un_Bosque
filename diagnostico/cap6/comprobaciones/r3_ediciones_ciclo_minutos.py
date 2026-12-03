"""R3 · `ensamblado/ensambla_cap6.py`: el ciclo del M7 y `courseData`.

D7: el ciclo deja de repetir palabra por palabra la regla de la métrica del M3 y del M12 (remite a sus módulos), y la
vuelta de la etapa 5 ya no dice «lo que separa al SARIMA de auto.arima» (el M8 dice que no se distinguen). La voz del
ciclo (segunda persona) es la del componente en los caps. 2 a 5 («Qué te devuelve atrás» lo escribe el componente
compartido): no se toca.
D9: `courseData` con los minutos medidos (`r3_minutos.py`, columna «abierto»), con su convenio en un comentario,
como en los caps. 4 y 5."""

# Minutos medidos con r3_minutos.py (columna «abierto») sobre el capítulo con todas las demás ediciones,
# redondeados al minuto (la mitad, hacia arriba). Ver r3_minutos_despues.out.
MINUTOS = [11, 9, 9, 12, 11, 15, 16, 11, 15, 18, 5, 16]


def registra(c, mover, entre, despues, esc, ENS, **_):
    c("ciclo · etapa 1 sin repetir la regla del M3 y del M12", ENS,
      r'''            ("Qué haces", "<p>Decides <strong>a qué horizonte</strong> hay que pronosticar y "
                          "<strong>con qué métrica</strong> se va a juzgar, antes de ver ningún "
                          "resultado. El MASE por defecto; RMSE o MAE si el costo del error lo "
                          "justifica; MAPE solo si la serie está lejos del cero.</p>"),
            ("Con qué", "<p>El problema, no los datos. Si un error del doble de tamaño hace el "
                        "doble de daño, MAE; si hace más del doble, RMSE.</p>"),''',
      r'''            ("Qué haces", "<p>Decides <strong>a qué horizonte</strong> hay que pronosticar y "
                          "<strong>con qué métrica</strong> se va a juzgar, antes de ver ningún "
                          "resultado: el MASE por defecto, el RMSE o el MAE si el costo del error "
                          "lo pide, y el MAPE solo lejos del cero.</p>"),
            ("Con qué", "<p>El problema, no los datos: cuánto daño hace un error grande frente a "
                        "uno pequeño (Módulo 3) y si la serie se acerca al cero (Módulo 4).</p>"),''')
    c("ciclo · etapa 5: la vuelta remite al M8", ENS,
      r'''        "vuelta": "<p>Si no hay diferencia significativa, no vuelvas a la tabla: elige por costo, "
                  "simplicidad e interpretabilidad, que es lo que separa al SARIMA de "
                  "<code>auto.arima</code>.</p>",''',
      r'''        "vuelta": "<p>Si no hay diferencia significativa, no vuelvas a la tabla: elige por costo, "
                  "simplicidad e interpretabilidad. Es lo que pasa en el Módulo 8 con el SARIMA y "
                  "<code>auto.arima</code>: no se distinguen, y la elección se hace por esas otras "
                  "razones.</p>",''')
    if MINUTOS:
        viejo = r'''    const courseData = {
      title: "Series de Tiempo",
      modules: [
        { id: 1, title: "Residual no es error de pronóstico", shortTitle: "Residual vs. error", duration: "14 min" },
        { id: 2, title: "Los métodos de referencia", shortTitle: "Referencias", duration: "12 min" },
        { id: 3, title: "RMSE y MAE: qué optimiza cada uno", shortTitle: "RMSE y MAE", duration: "14 min" },
        { id: 4, title: "MAPE y sMAPE: los dos fallos del porcentaje", shortTitle: "MAPE", duration: "14 min" },
        { id: 5, title: "MASE: comparar entre series", shortTitle: "MASE", duration: "12 min" },
        { id: 6, title: "Partición temporal y fuga de información", shortTitle: "Fuga", duration: "18 min" },
        { id: 7, title: "Validación de origen móvil", shortTitle: "Origen móvil", duration: "18 min" },
        { id: 8, title: "Backtesting y Diebold–Mariano", shortTitle: "Backtesting", duration: "18 min" },
        { id: 9, title: "Evaluar el intervalo: cobertura y Winkler", shortTitle: "Cobertura", duration: "16 min" },
        { id: 10, title: "Tres casos, tres desenlaces", shortTitle: "Tres casos", duration: "20 min" },
        { id: 11, title: "Taller: auditar un análisis asistido por IA", shortTitle: "Auditar IA", duration: "16 min" },
        { id: 12, title: "El proyecto y cierre del curso", shortTitle: "Cierre", duration: "20 min" }
      ]
    };"""'''
        titulos = [("Residual no es error de pronóstico", "Residual vs. error"),
                   ("Los métodos de referencia", "Referencias"),
                   ("RMSE y MAE: qué optimiza cada uno", "RMSE y MAE"),
                   ("MAPE y sMAPE: los dos fallos del porcentaje", "MAPE"),
                   ("MASE: comparar entre series", "MASE"),
                   ("Partición temporal y fuga de información", "Fuga"),
                   ("Validación de origen móvil", "Origen móvil"),
                   ("Backtesting y Diebold–Mariano", "Backtesting"),
                   ("Evaluar el intervalo: cobertura y Winkler", "Cobertura"),
                   ("Tres casos, tres desenlaces", "Tres casos"),
                   ("Taller: auditar un análisis asistido por IA", "Auditar IA"),
                   ("El proyecto y cierre del curso", "Cierre")]
        filas = ",\n".join(
            f'        {{ id: {i}, title: "{t}", shortTitle: "{s}", duration: "{MINUTOS[i - 1]} min" }}'
            for i, (t, s) in enumerate(titulos, 1))
        nuevo = ('''    const courseData = {
      title: "Series de Tiempo",
      modules: [
        // `duration` son minutos de LECTURA, medidos con la fórmula de los capítulos
        // 1 a 5 (palabras / 180 + 3 por simulador + 2 por bloque de código),
        // leyendo también la pista y la solución de cada ejercicio. No incluyen el
        // tiempo de resolverlos ni de ejecutar el código, el desarrollo plegado del
        // Módulo 1 (unos 1.5 min) ni las dos autoevaluaciones: la del taller del
        // Módulo 11 (''' + AUDITORIA + ''' min de lectura) y la del Módulo 12 (''' + CAP6Q + ''' min).
        // Medida: diagnostico/cap6/comprobaciones/r3_minutos.py (2026-12-02, R3; de nuevo el 2026-12-03, tras el verificador).
''' + filas + '''
      ]
    };"""''')
        c("courseData · minutos medidos", ENS, viejo, nuevo)


AUDITORIA = "4.6"
CAP6Q = "18.5"
