"""R3 · `ensamblado/cap6/chapter.js`.

Vocabulario: «Naïve» en lo que ve el estudiante (el generador ya lo escribe así: los nombres que llegan por el JSON
se buscan con la grafía nueva); «origen» en vez de «corte» en el simulador del M1; $T$ para el tamaño del
entrenamiento. D5: el pie de la tabla del backtest dice qué compara el MASE; el simulador de los tres casos y la
tabla del Nilo dicen qué escala usa cada serie. Del quiz, solo una palabra de la retro de la Q1 («cortes» → «orígenes», decisión de la sesión maestra tras el verificador): ninguna de sus cifras cambia en esta ronda (la Q3 y
la retro del paso 9 del taller ya hablaban del MASE de los retornos con el naïve a un paso)."""


def registra(c, mover, entre, despues, esc, CJS, **_):
    c("js · nombres del M2 con la grafía del generador", CJS,
      r'''    const ID_POR_NOMBRE = { 'Media': 'media', 'Naive': 'naive', 'Naive estacional': 'snaive', 'Deriva': 'deriva' };''',
      r'''    const ID_POR_NOMBRE = { 'Media': 'media', 'Naïve': 'naive', 'Naïve estacional': 'snaive', 'Deriva': 'deriva' };''')
    c("js · nombre corto del naïve", CJS,
      r'''      deriva: 'Deriva', naive: 'Naive', media: 'Media', arima111: 'ARIMA(1,1,1)',''',
      r'''      deriva: 'Deriva', naive: 'Naïve', media: 'Media', arima111: 'ARIMA(1,1,1)',''')

    # ---------------------------------------------------------------- M1: «corte» -> «origen»
    c("js · M1: la marca vertical es el origen", CJS,
      r'''          plugins: { legend: { display: true }, marcaVertical: { indice: c.T - 0.5, texto: 'corte' } }''',
      r'''          plugins: { legend: { display: true }, marcaVertical: { indice: c.T - 0.5, texto: 'origen' } }''')
    c("js · M1: aria-label con «origen»", CJS,
      r'''        ariaLienzo(canvas, `Pasajeros por mes de ${ANIM.fechas[0]} a ${ANIM.fechas[n - 1]}, con el corte de ` +
          `entrenamiento en ${c.fecha} (T = ${c.T}) marcado por una línea vertical: a la izquierda, en verde, lo ` +
          `que el modelo vio; a la derecha, en gris, lo que no vio, y en naranja discontinuo el pronóstico del ` +
          `SARIMA a ${H6} meses desde el corte.''',
      r'''        ariaLienzo(canvas, `Pasajeros por mes de ${ANIM.fechas[0]} a ${ANIM.fechas[n - 1]}, con el origen ` +
          `(fin del entrenamiento) en ${c.fecha} (T = ${c.T}) marcado por una línea vertical: a la izquierda, en verde, lo ` +
          `que el modelo vio; a la derecha, en gris, lo que no vio, y en naranja discontinuo el pronóstico del ` +
          `SARIMA a ${H6} meses desde el origen.''')
    c("js · M1: la lectura dice «origen»", CJS,
      r'''          { etiqueta: 'corte', valor: c.fecha + ` (T = ${c.T})` },''',
      r'''          { etiqueta: 'origen', valor: c.fecha + ` (T = ${c.T})` },''')
    c("js · M1: el deslizador mueve el origen", CJS,
      r'''        clave: 'i', etiqueta: 'Corte de entrenamiento  ', min: 0,''',
      r'''        clave: 'i', etiqueta: 'Origen (fin del entrenamiento)  ', min: 0,''')

    c("js · quiz Q1: «cortes» → «orígenes» (solo esa palabra; decisión de la sesión maestra)", CJS,
      r'''y depende del tramo: en los once cortes medidos va de $0.85$ a $4.07$.''',
      r'''y depende del tramo: en los once orígenes medidos va de $0.85$ a $4.07$.''')

    # ---------------------------------------------------------------- M2: T para el entrenamiento
    c("js · M2: T para el tamaño del entrenamiento", CJS,
      r'''          { etiqueta: 'entrena hasta', valor: BENCH.corte + ` (n = ${BENCH.n_entrena})` },''',
      r'''          { etiqueta: 'entrena hasta', valor: BENCH.corte + ` (T = ${BENCH.n_entrena})` },''')

    # ---------------------------------------------------------------- M3 y M9: rótulos
    c("js · M3: rótulo del naïve estacional", CJS,
      r'''          etiqueta: 'Naive estacional', color: colorDe('snaive'),''',
      r'''          etiqueta: 'Naïve estacional', color: colorDe('snaive'),''')
    c("js · M3: ganadores con la grafía nueva", CJS,
      r'''        const ganaR = o.snaive_rmse < o.deriva_rmse ? 'Naive estacional' : 'Deriva';
        const ganaM = o.snaive_mae < o.deriva_mae ? 'Naive estacional' : 'Deriva';''',
      r'''        const ganaR = o.snaive_rmse < o.deriva_rmse ? 'Naïve estacional' : 'Deriva';
        const ganaM = o.snaive_mae < o.deriva_mae ? 'Naïve estacional' : 'Deriva';''')
    c("js · M7: rótulo del naïve estacional", CJS,
      r'''          { label: 'Naive estacional', data: pon(o.snaive), borderColor: colorDe('snaive'),''',
      r'''          { label: 'Naïve estacional', data: pon(o.snaive), borderColor: colorDe('snaive'),''')
    c("js · quiz (gráfico): rótulo del naïve estacional", CJS,
      r'''              label: 'Naive estacional', data: snaive.cob80_h,''',
      r'''              label: 'Naïve estacional', data: snaive.cob80_h,''')

    # ---------------------------------------------------------------- M10: los tres casos y su escala
    c("js · tres casos: la escala de cada serie, y «naïve»", CJS,
      r'''          nombre: `AirPassengers (${BT.tabla[0].n_origenes} orígenes, h = ${H6})`, filas: BT.tabla,
          nota: 'Gana el modelo: el SARIMA es primero en las cuatro métricas del selector.'
        },
        trm: {
          nombre: `TRM (${CASOS.trm.tabla[0].n_origenes} orígenes, h = ${H6})`, filas: CASOS.trm.tabla,
          nota: 'Nadie vence al naive: no hay estructura que explotar.'
        },
        nilo: {
          nombre: `Nilo (${CASOS.nilo.tabla[0].n_origenes} orígenes, h = ${CASOS.nilo.h})`, filas: CASOS.nilo.tabla,''',
      r'''          nombre: `AirPassengers (${BT.tabla[0].n_origenes} orígenes, h = ${H6})`, filas: BT.tabla,
          escala: 'naïve estacional a un paso en el primer entrenamiento (m = 12)',
          nota: 'Gana el modelo: el SARIMA es primero en las cuatro métricas del selector.'
        },
        trm: {
          nombre: `TRM (${CASOS.trm.tabla[0].n_origenes} orígenes, h = ${H6})`, filas: CASOS.trm.tabla,
          escala: 'naïve a un paso en el primer entrenamiento (m = 1: la serie no tiene estación)',
          nota: 'Nadie vence al naïve: no hay estructura que explotar.'
        },
        nilo: {
          nombre: `Nilo (${CASOS.nilo.tabla[0].n_origenes} orígenes, h = ${CASOS.nilo.h})`, filas: CASOS.nilo.tabla,
          escala: 'naïve a un paso en el primer entrenamiento (m = 1: la serie es anual)',''')
    c("js · tres casos: la recta del 1 dice qué es", CJS,
      r'''          lineas: params.metrica === 'mase' ? [{ valor: 1, etiqueta: 'MASE = 1' }] : [],''',
      r'''          lineas: params.metrica === 'mase' ? [{ valor: 1, etiqueta: 'MASE = 1 (error de la escala)' }] : [],''')
    c("js · tres casos: la lectura da la escala cuando la métrica es el MASE", CJS,
      r'''        const campos = [
          { etiqueta: 'serie', valor: S.nombre },
          { etiqueta: 'lectura', valor: S.nota }
        ];''',
      r'''        const campos = [
          { etiqueta: 'serie', valor: S.nombre },
          { etiqueta: 'lectura', valor: S.nota }
        ];
        if (params.metrica === 'mase') campos.push({ etiqueta: 'escala del MASE', valor: S.escala });''')

    # ---------------------------------------------------------------- tablas ordenables
    c("js · tabla del backtest: qué compara el MASE", CJS,
      r'''        pie: 'El MASE del SARIMA, $0.621$, dice que comete un $38\\,\\%$ menos de error que el ' +
          'naive estacional de referencia. Ordenando por <em>cobertura</em> cae al quinto puesto y ' +''',
      r'''        pie: 'El MASE del SARIMA, $0.621$, dice que su error es un $38\\,\\%$ menor que el del ' +
          'naïve estacional a un paso dentro del primer entrenamiento (la escala del Módulo 5). Ordenando por ' +
          '<em>cobertura</em> cae al quinto puesto y ' +''')
    c("js · tabla del Nilo: la escala del MASE", CJS,
      r'''          'sobre 36 orígenes con $h = 5$. Pulsa una y otra columna.',''',
      r'''          'sobre 36 orígenes con $h = 5$; el MASE usa el naïve a un paso, porque la serie es anual. ' +
          'Pulsa una y otra columna.',''')
