    // ================================================================
    // Datos y ayudantes del capítulo, tomados del precálculo en R
    // ================================================================
    const EV = DATOS_CAP6;
    const RVE = EV.residual_vs_error;
    const BENCH = EV.benchmarks.airpassengers;
    const CONTRA6 = EV.contraejemplos;
    const FUGA = EV.fuga;
    const OM = EV.origen_movil;
    const ANIM = OM.animacion;
    const BT = EV.backtest;
    const INTER = EV.intervalos;
    const CASOS = EV.casos;
    const H6 = EV.h;

    // Un color por método en todo el capítulo (antes iba por la posición de la
    // fila en cada tabla, y el SARIMA era naranja en un simulador y ocre en el
    // de al lado). El verde oscuro es de lo observado y el gris, de lo que
    // pasó después del origen: ningún método los usa. Todos llegan al 3:1
    // sobre blanco que WCAG 1.4.11 pide a un objeto gráfico.
    const COLOR_METODO = {
      sarima: COLORES_GRAFICO.secundario,   // naranja
      arima111: COLORES_GRAFICO.secundario, // el modelo ARIMA del Nilo, en el mismo papel
      auto: '#be123c',                      // carmín
      ets: COLORES_GRAFICO.terciario,       // azul verdoso
      stl: '#a16207',                       // ocre
      snaive: '#7c3aed',                    // violeta
      deriva: '#4d7c0f',                    // oliva (el rosa se confundía con el carmín de auto.arima)
      naive: '#2563eb',                     // azul
      media: '#475569',                     // pizarra
      escalon: '#0f766e',                   // verde azulado
      escalon_ar1: '#15803d'                // verde
    };
    // Los métodos de referencia del Módulo 2 vienen por nombre, no por id.
    const ID_POR_NOMBRE = { 'Media': 'media', 'Naïve': 'naive', 'Naïve estacional': 'snaive', 'Deriva': 'deriva' };
    function colorDe(id) { return COLOR_METODO[id] || COLOR_METODO[ID_POR_NOMBRE[id]] || COLORES_GRAFICO.gris; }

    // Nombre corto de cada método, para los ejes de categorías estrechos.
    const CORTO_METODO = {
      sarima: 'SARIMA', auto: 'auto.arima', ets: 'ETS', stl: 'STL', snaive: 'N. estacional',
      deriva: 'Deriva', naive: 'Naïve', media: 'Media', arima111: 'ARIMA(1,1,1)',
      escalon: 'Escalón', escalon_ar1: 'Escalón+AR(1)'
    };

    // Horizontes 1..h como números: así el eje los rotula con marcasLegibles()
    // (el 1 y el 12 siempre), y el título del eje dice qué son.
    const HORIZONTES = Array.from({ length: H6 }, (_, i) => String(i + 1));
    const TITULO_H = 'Horizonte h (meses)';

    // Defensiva ante null: jsonlite escribe los valores infinitos como null y
    // Number(null) es 0, que en pantalla se leería como un cero legítimo.
    //
    // Punto decimal, como la prosa. Los miles se agrupan con un espacio fino
    // solo desde cinco cifras enteras (80 055.01); con cuatro van juntos
    // (1267.51), como los escribe el texto.
    //
    // Signo menos tipográfico (−0.42), como en las lecturas, los ejes y las
    // tablas de los capítulos 2 a 5; un cero redondeado no lleva signo.
    function fmt(x, d = 2) {
      if (x === null || x === undefined || !Number.isFinite(Number(x))) return '—';
      const texto = agrupaMiles(Number(x).toLocaleString('en-US', {
        minimumFractionDigits: d, maximumFractionDigits: d
      }));
      return /^-0(\.0+)?$/.test(texto) ? texto.slice(1) : texto.replace(/^-/, '−');
    }

    // Convierte los miles de una cifra ya formateada en en-US («28,637.95»)
    // a la convención de fmt(). Solo toca comas entre dígitos seguidas de
    // grupos de tres, así que «ARIMA(1,1,1)» o «(3, 5)» pasan intactos.
    function agrupaMiles(s) {
      return String(s).replace(/\d{1,3}(?:,\d{3})+/g,
        m => m.replace(/,/g, m.replace(/,/g, '').length >= 5 ? ' ' : ''));
    }

    // Los ejes y los tooltips de Chart.js formatean con el idioma del
    // navegador: «1,400» en uno en inglés y «1.400» en uno en español, que es
    // mil cuatrocientos o uno coma cuatro según quién lo lea. Se fija en-US y
    // se pasa por agrupaMiles(), para que digan lo mismo que las lecturas.
    Chart.defaults.locale = 'en-US';
    (function () {
      const tickLineal = Chart.defaults.scales.linear.ticks.callback;
      Chart.defaults.scales.linear.ticks.callback = function (valor, i, ticks) {
        return agrupaMiles(tickLineal.call(this, valor, i, ticks));
      };
      const cb = Chart.defaults.plugins.tooltip.callbacks;
      const etiqueta = cb.label, titulo = cb.title;
      cb.label = function (item) {
        return etiqueta.call(this, Object.assign({}, item,
          { formattedValue: agrupaMiles(item.formattedValue) }));
      };
      cb.title = function (items) {
        return titulo.call(this, items.map(it =>
          Object.assign({}, it, { label: agrupaMiles(it.label) })));
      };
    })();

    // Marca vertical sobre el eje de categorías: el corte del Módulo 1, el
    // origen del Módulo 7, el pronóstico elegido del Módulo 4. Es un plugin
    // con nombre propio que solo dibuja si el gráfico lleva
    // `plugins.marcaVertical: { indice, texto }` (un índice fraccionario cae
    // entre dos categorías). Se registra en esta página, no en el armazón.
    const COLOR_MARCA = '#334155';
    Chart.register({
      id: 'marcaVertical',
      afterDatasetsDraw(chart, args, op) {
        if (!op || op.indice === null || op.indice === undefined || !chart.scales.x) return;
        const { left, right, top, bottom } = chart.chartArea;
        const x = chart.scales.x.getPixelForValue(op.indice);
        if (!(x >= left - 0.5 && x <= right + 0.5)) return;
        const ctx = chart.ctx;
        ctx.save();
        ctx.strokeStyle = op.color || COLOR_MARCA;
        ctx.lineWidth = 1.5;
        ctx.setLineDash([4, 3]);
        ctx.beginPath(); ctx.moveTo(x, top); ctx.lineTo(x, bottom); ctx.stroke();
        if (op.texto) {
          ctx.setLineDash([]);
          ctx.fillStyle = op.color || COLOR_MARCA;
          ctx.font = '600 11px Montserrat, sans-serif';
          const aLaDerecha = x < (left + right) / 2;
          ctx.textAlign = aLaDerecha ? 'left' : 'right';
          ctx.textBaseline = 'top';
          ctx.fillText(op.texto, x + (aLaDerecha ? 4 : -4), top + 3);
        }
        ctx.restore();
      }
    });

    // Casi todos los simuladores de este capítulo destruyen y recrean sus
    // gráficos al repintar. `graficosActivos` guarda referencias fijas, así que
    // hay que devolver un objeto estable que destruya el gráfico VIGENTE.
    function manejador(dame) {
      return { destroy() { const g = dame(); if (g) g.destroy(); } };
    }

    function porId(lista, id) { return lista.find(z => z.id === id); }

    // Ranking de un conjunto de filas por un campo, con el criterio de la
    // columna: 'menor', 'mayor' o 'cerca' de un objetivo.
    function ordenarPor(filas, campo, modo, objetivo) {
      const dist = f => {
        const v = Number(f[campo]);
        if (!Number.isFinite(v)) return Number.POSITIVE_INFINITY;
        if (modo === 'mayor') return -v;
        if (modo === 'cerca') return Math.abs(v - objetivo);
        return v;
      };
      return filas.slice().sort((a, b) => dist(a) - dist(b));
    }

    // `aria-label` de un lienzo, con el signo menos tipográfico. Se llama en
    // cada pintar(): el lienzo dice lo que dibuja en ese momento, con las
    // cifras de la lectura, no lo que dibujaba al abrir el módulo.
    function ariaLienzo(canvas, texto) {
      canvas.setAttribute('aria-label', conSignoMenos(texto));
    }

    // Mínimo y máximo de una lista (sin nulos), para los `aria-label`.
    function rangoDe(x) {
      const v = x.filter(z => z !== null && z !== undefined && Number.isFinite(z));
      return [Math.min(...v), Math.max(...v)];
    }

    // La salida (<output>) de un deslizador del armazón, para que diga lo que
    // el deslizador elige (una fecha) y no su índice.
    function salidaDe(input) { return input.parentNode.querySelector('output'); }
    // Lo que elige un deslizador, en su salida y en `aria-valuetext`: un lector
    // de pantalla anuncia la fecha («1957-06»), no el índice («5»). Se hace
    // desde el capítulo, sin tocar crearControles() del armazón.
    function rotulaDeslizador(input, texto) {
      salidaDe(input).textContent = texto;
      input.setAttribute('aria-valuetext', texto);
    }

    // Mezcla claves en el eje vertical de un gráfico ya creado (un mínimo, un
    // máximo, empezar en 0) sin pasar `scales`, que sustituiría los ejes del
    // armazón enteros (marcas legibles, signo menos, línea del 0).
    function ejeY(grafico, extra) {
      Object.assign(grafico.options.scales.y, extra);
      grafico.update('none');
      return grafico;
    }

    // Eje vertical logarítmico para un gráfico de barras: las barras crecen
    // desde el mínimo del eje, así que la más alta es siempre la del valor
    // mayor (con log₁₀ en un eje lineal, los valores menores que 1 colgaban
    // del 0 y la barra más larga era la del valor MENOR). Solo se rotulan las
    // potencias de 10.
    function esPotenciaDe10(v) { const e = Math.log10(v); return Math.abs(e - Math.round(e)) < 1e-9; }
    function ejeLogaritmico(grafico, min, max, titulo) {
      const y = grafico.options.scales.y;
      delete y.suggestedMin; delete y.suggestedMax;
      Object.assign(y, {
        type: 'logarithmic', min: min, max: max, title: tituloDeEje(titulo),
        afterBuildTicks: eje => { eje.ticks = eje.ticks.filter(t => esPotenciaDe10(t.value)); }
      });
      // (las claves se ponen una a una: copiar el objeto de opciones de un
      // gráfico ya creado arrastra sus claves internas y Chart.js falla)
      y.ticks.callback = v => esPotenciaDe10(v) ? fmt(v, Math.max(0, -Math.round(Math.log10(v)))) : '';
      grafico.update('none');
      return grafico;
    }

    // Marcos y leyendas a la medida del ancho (como en los capítulos 4 y 5).
    // Con el alto fijo del HTML, la leyenda y los ejes dejaban áreas de dibujo
    // de 53 a 142 px. Por debajo de 420 px de lienzo (el teléfono, y también
    // 800 px con la barra lateral abierta) la leyenda se compacta y el marco
    // toma su alto estrecho. Lo que haya que reajustar con el ancho (los nombres
    // de un eje de categorías) va en `ajustes`, y onResize lo repite.
    const ESTRECHO = 420;
    function aLaMedida(grafico, altos, ...ajustes) {
      const aplicar = ancho => {
        const chico = ancho < ESTRECHO;
        Object.assign(grafico.options.plugins.legend.labels, {
          font: { family: 'Montserrat', size: chico ? 10 : 12 },
          boxWidth: chico ? 14 : 24,
          padding: chico ? 6 : 10
        });
        if (altos) grafico.canvas.parentNode.style.height = (chico ? altos[1] : altos[0]) + 'px';
        ajustes.forEach(f => f(ancho));
      };
      grafico.options.onResize = (g, t) => aplicar(t.width);
      aplicar(grafico.canvas.parentNode.clientWidth || grafico.width);
      grafico.update('none');
      return grafico;
    }

    // Nombres largos en el eje de categorías de un gráfico de barras (causa F
    // de la revisión): el salto automático de Chart.js se comía la mitad. Aquí
    // van todos. Si cada palabra cabe en el hueco de su barra, el nombre se
    // parte en renglones; si no, se prueba con el nombre corto, y si tampoco
    // cabe, va entero y Chart.js lo gira lo que haga falta.
    function partirEnRenglones(texto, cabe) {
      const renglones = [];
      String(texto).split(' ').forEach(p => {
        const ultimo = renglones.length - 1;
        if (ultimo >= 0 && (renglones[ultimo] + ' ' + p).length <= cabe) renglones[ultimo] += ' ' + p;
        else renglones.push(p);
      });
      return renglones;
    }
    function nombresEnEje(grafico, largos, cortos) {
      return ancho => {
        // Las opciones vivas en cada llamada: guardarlas al crear el gráfico
        // dejaba fuera lo que se escribía después desde onResize, y al
        // estrechar la ventana sin recargar los nombres largos se montaban.
        const x = grafico.options.scales.x;
        // ≈ 52 px del eje vertical; Fira Code de 10 px mide ~6.1 px por carácter
        const hueco = (ancho - 52) / largos.length;
        const cabe = Math.max(3, Math.floor((hueco - 4) / 6.1));
        const caben = lista => lista.every(n => String(n).split(' ').every(p => p.length <= cabe)) &&
          lista.every(n => partirEnRenglones(n, cabe).length <= 3);
        const lista = caben(largos) ? largos : (caben(cortos) ? cortos : null);
        x.ticks.autoSkip = false;
        x.ticks.maxRotation = lista ? 0 : 90;
        x.ticks.callback = v => lista ? partirEnRenglones(lista[v], cabe) : cortos[v];
      };
    }

    // ================================================================
    // Módulo 1 — Residual frente a error de pronóstico
    // ================================================================
    SIMULADORES['residual-vs-error'] = function (raiz) {
      const cortes = RVE.cortes;
      const params = { i: Math.floor(cortes.length / 2) };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;
      let deslizador = null;

      function pintar() {
        const c = cortes[params.i];
        const origen = ANIM.origenes.find(o => o.T === c.T);
        const n = ANIM.serie.length;

        const entrenamiento = ANIM.serie.map((v, k) => (k <= c.T - 1 ? v : null));
        const futuro = ANIM.serie.map((v, k) => (k >= c.T - 1 ? v : null));
        const pron = Array(n).fill(null);
        if (origen) {
          // el pronóstico arranca en el propio origen para que la línea enlace
          pron[c.T - 1] = ANIM.serie[c.T - 1];
          origen.sarima.forEach((v, j) => { if (c.T + j < n) pron[c.T + j] = v; });
        }

        const datasets = [
          {
            label: 'Entrenamiento (el modelo vio estos datos)', data: entrenamiento,
            borderColor: COLORES_GRAFICO.primario, borderWidth: 2.2, pointRadius: 0
          },
          {
            label: 'Futuro (no participó en la estimación)', data: futuro,
            borderColor: COLORES_GRAFICO.gris, borderWidth: 2.2, pointRadius: 0
          },
          {
            label: `Pronóstico del SARIMA a ${H6} meses`, data: pron,
            borderColor: colorDe('sarima'), borderWidth: 2,
            borderDash: [5, 3], pointRadius: 0
          }
        ];

        if (grafico) grafico.destroy();
        grafico = aLaMedida(crearGraficoLinea(canvas, ANIM.fechas, datasets, {
          plugins: { legend: { display: true }, marcaVertical: { indice: c.T - 0.5, texto: 'origen' } }
        }), [300, 330]);

        if (deslizador) rotulaDeslizador(deslizador.i, c.fecha);
        ariaLienzo(canvas, `Pasajeros por mes de ${ANIM.fechas[0]} a ${ANIM.fechas[n - 1]}, con el origen ` +
          `(fin del entrenamiento) en ${c.fecha} (T = ${c.T}) marcado por una línea vertical: a la izquierda, en verde, lo ` +
          `que el modelo vio; a la derecha, en gris, lo que no vio, y en naranja discontinuo el pronóstico del ` +
          `SARIMA a ${H6} meses desde el origen. RMSE dentro de muestra ${fmt(c.rmse_dentro, 2)}; fuera de muestra ` +
          `${fmt(c.rmse_fuera, 2)}.`);
        actualizarLectura(lectura, [
          { etiqueta: 'origen', valor: c.fecha + ` (T = ${c.T})` },
          { etiqueta: 'RMSE dentro de muestra (residuales)', valor: fmt(c.rmse_dentro, 2) },
          { etiqueta: 'RMSE fuera de muestra (pronóstico)', valor: fmt(c.rmse_fuera, 2) },
          {
            etiqueta: 'razón fuera / dentro',
            valor: fmt(c.razon, 2) + (c.razon < 1 ? '  ← aquí el pronóstico salió mejor' : '')
          }
        ]);
      }

      deslizador = crearControles(controles, [{
        clave: 'i', etiqueta: 'Origen (fin del entrenamiento)  ', min: 0,
        max: cortes.length - 1, paso: 1, decimales: 0
      }], params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 2 — Los cuatro métodos de referencia
    // ================================================================
    SIMULADORES['benchmarks'] = function (raiz) {
      const metodos = BENCH.metodos;
      const params = { metrica: 'rmse', banda: false };
      metodos.forEach(m => { params['m_' + m.metodo] = true; });
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;

      const NOMBRES = { rmse: 'RMSE', mae: 'MAE', mape: 'MAPE (%)', mase: 'MASE' };
      const translucido = (hex, a) => {
        const n = parseInt(hex.slice(1), 16);
        return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})`;
      };

      function pintar() {
        const datasets = [{
          label: 'Observado', data: BENCH.observado,
          borderColor: COLORES_GRAFICO.primario, borderWidth: 2.6, pointRadius: 0
        }];
        const activos = metodos.filter(m => params['m_' + m.metodo]);
        activos.forEach(m => {
          const color = colorDe(m.metodo);
          datasets.push({
            label: m.metodo, data: m.pronostico,
            borderColor: color, borderWidth: 1.8, pointRadius: 0, borderDash: [5, 3]
          });
          if (params.banda) {
            // La banda de cada método: sus dos límites en trazo continuo de su
            // color (el pronóstico va discontinuo) y un sombreado muy tenue,
            // para que con las cuatro encendidas se siga cada borde; cada una
            // con su entrada en la leyenda.
            datasets.push({
              label: '', data: m.li95, borderColor: color,
              borderWidth: 1.3, pointRadius: 0, fill: false
            });
            datasets.push({
              label: `Banda 95 % · ${m.metodo}`, data: m.ls95, borderColor: color, backgroundColor: translucido(color, 0.06),
              borderWidth: 1.3, pointRadius: 0, fill: '-1'
            });
          }
        });

        if (grafico) grafico.destroy();
        grafico = aLaMedida(crearGraficoLinea(canvas, BENCH.fechas, datasets, {
          plugins: { legend: { display: true, labels: { filter: it => it.text !== '' } } }
        }), params.banda ? [340, 400] : [310, 340]);

        const orden = ordenarPor(metodos, params.metrica, 'menor');
        const d = params.metrica === 'mase' ? 3 : 2;
        const [lo, hi] = rangoDe(BENCH.observado);
        let banda = '';
        if (params.banda && activos.length) {
          const tramos = activos.map(m => { const a = rangoDe(m.li95), b = rangoDe(m.ls95);
            return `${m.metodo}, de ${fmt(a[0], 0)} a ${fmt(b[1], 0)}`; });
          banda = ` Bandas del 95 %, con sus dos límites en el color de cada método: ${tramos.join('; ')}.`;
        }
        ariaLienzo(canvas, `Los ${BENCH.n_prueba} meses de prueba desde ${BENCH.fechas[0]}: lo observado (de ` +
          `${fmt(lo, 0)} a ${fmt(hi, 0)} pasajeros) y el pronóstico de ` +
          (activos.length ? activos.map(m => m.metodo).join(', ') : 'ningún método') + '.' + banda +
          ` Primero por ${NOMBRES[params.metrica]}: ${orden[0].metodo} (${fmt(orden[0][params.metrica], d)}).`);
        const campos = [
          { etiqueta: 'entrena hasta', valor: BENCH.corte + ` (T = ${BENCH.n_entrena})` },
          { etiqueta: 'prueba', valor: BENCH.n_prueba + ' meses' }
        ];
        orden.forEach((m, i) => campos.push({
          etiqueta: `${i + 1}. ${m.metodo}`,
          valor: fmt(m[params.metrica], d)
        }));
        actualizarLectura(lectura, campos);
      }

      crearSelector(controles, {
        clave: 'metrica', etiqueta: 'Métrica del ranking',
        opciones: Object.keys(NOMBRES).map(k => ({ valor: k, texto: NOMBRES[k] }))
      }, params, pintar);
      crearInterruptores(controles,
        metodos.map(m => ({ clave: 'm_' + m.metodo, etiqueta: m.metodo }))
          .concat([{ clave: 'banda', etiqueta: 'Bandas del 95 %' }]),
        params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 3 — RMSE y MAE pueden dar ganadores distintos
    // ================================================================
    SIMULADORES['rmse-vs-mae'] = function (raiz) {
      const todos = CONTRA6.rmse_vs_mae.por_origen;
      const conflictos = todos.filter(o => o.conflicto);
      const params = { i: 0, soloConflictos: true };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;
      let deslizador = null;

      function lista() { return params.soloConflictos ? conflictos : todos; }
      // Escala simétrica y fija en toda la lista: el 0 queda en medio y dos
      // orígenes de la misma lista se comparan a ojo.
      const topeDe = L => Math.ceil(Math.max(...L.map(o =>
        Math.max(...o.snaive.map(Math.abs), ...o.deriva.map(Math.abs)))) / 50) * 50;
      const TOPE = { conflictos: topeDe(conflictos), todos: topeDe(todos) };

      function pintar() {
        const L = lista();
        const o = L[Math.min(Math.round(params.i), L.length - 1)];
        const tope = params.soloConflictos ? TOPE.conflictos : TOPE.todos;

        if (grafico) grafico.destroy();
        grafico = aLaMedida(crearGraficoBarras(canvas, HORIZONTES, o.snaive, {
          etiqueta: 'Naïve estacional', color: colorDe('snaive'),
          barrasExtra: [{ etiqueta: 'Deriva', valores: o.deriva, color: colorDe('deriva') }],
          lineas: [{ valor: 0, etiqueta: '' }],
          tituloX: TITULO_H, tituloY: 'Error (pasajeros)', min: -tope, max: tope, escalaEstricta: true
        }), [270, 300]);

        const ganaR = o.snaive_rmse < o.deriva_rmse ? 'Naïve estacional' : 'Deriva';
        const ganaM = o.snaive_mae < o.deriva_mae ? 'Naïve estacional' : 'Deriva';
        if (deslizador) rotulaDeslizador(deslizador.i, o.fecha);
        const [a, b] = rangoDe(o.snaive), [c, e] = rangoDe(o.deriva);
        ariaLienzo(canvas, `Errores de pronóstico a ${HORIZONTES[0]}–${H6} meses desde el origen ${o.fecha}, ` +
          `eje de −${tope} a ${tope}: naïve estacional entre ${fmt(a, 1)} y ${fmt(b, 1)}; deriva entre ` +
          `${fmt(c, 1)} y ${fmt(e, 1)}. RMSE ${fmt(o.snaive_rmse, 2)} frente a ${fmt(o.deriva_rmse, 2)}; ` +
          `MAE ${fmt(o.snaive_mae, 2)} frente a ${fmt(o.deriva_mae, 2)}.`);
        actualizarLectura(lectura, [
          { etiqueta: 'origen', valor: `${o.fecha} (T = ${o.T})` },
          { etiqueta: 'RMSE', valor: `${fmt(o.snaive_rmse, 2)} vs ${fmt(o.deriva_rmse, 2)} → ${ganaR}` },
          { etiqueta: 'MAE', valor: `${fmt(o.snaive_mae, 2)} vs ${fmt(o.deriva_mae, 2)} → ${ganaM}` },
          {
            etiqueta: 'veredicto',
            valor: ganaR === ganaM ? 'las dos métricas coinciden'
              : '⚠ las dos métricas se contradicen'
          },
          { etiqueta: 'orígenes en conflicto', valor: `${conflictos.length} de ${todos.length}` }
        ]);
      }

      deslizador = crearControles(controles, [{
        clave: 'i', etiqueta: 'Origen  ', min: 0, max: conflictos.length - 1,
        paso: 1, decimales: 0
      }], params, pintar);

      crearInterruptores(controles, [
        { clave: 'soloConflictos', etiqueta: 'Solo los orígenes en conflicto' }
      ], params, () => {
        // El rango del deslizador cambia con el interruptor, y el origen que
        // se estaba mirando se conserva: al pasar a «todos», el mismo origen;
        // al volver a los conflictos, el conflicto más cercano en el tiempo.
        const antes = (params.soloConflictos ? todos : conflictos)[Math.round(params.i)];
        const L = lista();
        let k = L.findIndex(o => o.T === antes.T);
        if (k < 0) {
          k = L.reduce((mejor, o, j) => Math.abs(o.T - antes.T) < Math.abs(L[mejor].T - antes.T) ? j : mejor, 0);
        }
        deslizador.i.max = L.length - 1;
        params.i = k;
        deslizador.i.value = k;
        pintar();
      });

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 4 — El MAPE empuja el pronóstico hacia abajo
    // ================================================================
    SIMULADORES['sesgo-mape'] = function (raiz) {
      const S = CONTRA6.sesgo_mape;
      const params = { f: 150 };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;

      // Cada curva dividida por su propio mínimo: así las tres caben en el
      // mismo eje y lo que se compara es DÓNDE está el mínimo, no su altura.
      const norm = arr => { const m = Math.min.apply(null, arr); return arr.map(v => v / m); };
      const curvas = { mape: norm(S.mape), mae: norm(S.mae), rmse: norm(S.rmse) };

      function pintar() {
        const j = S.f.reduce((mejor, v, k) =>
          Math.abs(v - params.f) < Math.abs(S.f[mejor] - params.f) ? k : mejor, 0);

        // El pronóstico elegido, como una línea vertical con su valor; y un
        // punto sobre cada curva, en el f elegido.
        const enJ = c => c.map((_, k) => (k === j ? 4 : 0));
        // (sin recortar: en los extremos del deslizador el punto cae en el borde)
        const datasets = [
          { label: 'MAPE esperado', data: curvas.mape, clip: false, borderColor: COLORES_GRAFICO.secundario, backgroundColor: COLORES_GRAFICO.secundario, borderWidth: 2.4, pointRadius: enJ(curvas.mape) },
          { label: 'MAE esperado', data: curvas.mae, clip: false, borderColor: COLORES_GRAFICO.terciario, backgroundColor: COLORES_GRAFICO.terciario, borderWidth: 2, pointRadius: enJ(curvas.mae) },
          { label: 'RMSE esperado', data: curvas.rmse, clip: false, borderColor: COLORES_GRAFICO.primario, backgroundColor: COLORES_GRAFICO.primario, borderWidth: 2, pointRadius: enJ(curvas.rmse) }
        ];

        if (grafico) grafico.destroy();
        grafico = crearGraficoLinea(canvas, S.f.map(String), datasets, {
          plugins: { legend: { display: true }, marcaVertical: { indice: j, texto: 'f = ' + fmt(S.f[j], 0) } },
          tituloX: 'Pronóstico f', tituloY: 'métrica / su mínimo'
        });
        // Marcas del eje x: múltiplos de 10 si caben (80, 90 … 220) y si no, de
        // 50 (100, 150, 200): las dos listas llevan los tres valores que nombra la
        // intro. El paso redondo del armazón, con su tope de 12 marcas, elegía 20
        // a 1200 px y dejaba sin rótulo el 150.
        grafico.options.scales.x.afterBuildTicks = eje => {
          const caben = Math.max(2, Math.floor(eje.width / 36));
          for (const paso of [10, 50]) {
            const marcas = S.f.map((v, k) => (v % paso === 0 ? k : -1)).filter(k => k >= 0);
            if (marcas.length <= caben || paso === 50) { eje.ticks = marcas.map(k => ({ value: k })); return; }
          }
        };
        // (sin el aclarado automático de Chart.js, que con su tope de 12 se
        // quedaba con una marca de cada dos)
        grafico.options.scales.x.ticks.autoSkip = false;
        aLaMedida(grafico, [290, 320]);

        ariaLienzo(canvas, `Valor esperado del MAPE, el MAE y el RMSE, cada uno dividido por su mínimo, para ` +
          `pronósticos f de ${fmt(S.f[0], 0)} a ${fmt(S.f[S.f.length - 1], 0)}. Marcado f = ${fmt(S.f[j], 0)}: ` +
          `MAPE esperado ${fmt(S.mape[j], 2)} %, MAE ${fmt(S.mae[j], 2)}, RMSE ${fmt(S.rmse[j], 2)}. El MAPE tiene ` +
          `su mínimo en ${fmt(S.f_optimo_mape, 0)} y el RMSE en ${fmt(S.f_optimo_rmse, 0)}.`);
        actualizarLectura(lectura, [
          { etiqueta: 'pronóstico f', valor: fmt(S.f[j], 0) },
          { etiqueta: 'MAPE esperado', valor: fmt(S.mape[j], 2) + ' %' },
          { etiqueta: 'MAE esperado', valor: fmt(S.mae[j], 2) },
          { etiqueta: 'RMSE esperado', valor: fmt(S.rmse[j], 2) },
          { etiqueta: 'mínimo del MAPE en', valor: fmt(S.f_optimo_mape, 0) + '  (el valor bajo)' },
          { etiqueta: 'mínimo del RMSE en', valor: fmt(S.f_optimo_rmse, 0) + '  (la media)' }
        ]);
      }

      crearControles(controles, [{
        clave: 'f', etiqueta: 'Pronóstico f  ', min: 80, max: 220, paso: 2, decimales: 0
      }], params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 4 — El MAPE sobre una serie que cruza el cero
    // ================================================================
    SIMULADORES['mape-cero'] = function (raiz) {
      const MC = CONTRA6.mape_cero;
      const params = { tope: 400 };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;

      // Meses 1..24 como números: el eje los rotula con marcasLegibles()
      const etiquetas = MC.ape.map((_, i) => String(i + 1));
      const NARANJA = COLORES_GRAFICO.secundario, CORTADA = '#9a3412';

      function pintar() {
        if (grafico) grafico.destroy();
        // Escala estricta: el tope es el máximo real del eje. Lo que pasa de él
        // se corta a propósito, y esas barras van en un naranja más oscuro.
        // La recta de la mediana, en gris oscuro (en naranja no se distinguía de
        // las barras), y solo si cae dentro del eje: con un tope por debajo de
        // ella no se dibuja, y la leyenda no la nombra.
        const conMediana = MC.mape_mediano <= params.tope;
        grafico = crearGraficoBarras(canvas, etiquetas, MC.ape, {
          etiqueta: 'Error porcentual absoluto |pᵢ|', color: NARANJA,
          lineas: conMediana ? [{ valor: MC.mape_mediano, etiqueta: 'Mediana de los |pᵢ|', color: COLOR_MARCA }] : [],
          tituloX: 'Mes del conjunto de prueba', tituloY: '|pᵢ| (%)',
          min: 0, max: params.tope, escalaEstricta: true
        });
        grafico.data.datasets[0].backgroundColor = MC.ape.map(v => (v > params.tope ? CORTADA : NARANJA));
        // La muestra de la leyenda, siempre en el naranja de las barras enteras
        grafico.options.plugins.legend.labels.generateLabels = ch => etiquetasDeLeyendaBarras(ch).map(it => {
          if (it.datasetIndex === 0) it.fillStyle = NARANJA;
          return it;
        });
        aLaMedida(grafico, [270, 300]);

        const cortadas = MC.ape.filter(v => v > params.tope).length;
        ariaLienzo(canvas, `Error porcentual absoluto de los ${MC.ape.length} meses de prueba, con el eje vertical ` +
          `cortado en ${fmt(params.tope, 0)} %: ${cortadas === 0 ? 'ninguna barra se sale' :
            (cortadas === 1 ? 'una barra se sale y queda cortada' : cortadas + ' barras se salen y quedan cortadas')}. ` +
          `La mayor vale ${fmt(MC.ape_maximo, 2)} %; la mediana, ${fmt(MC.mape_mediano, 2)} %, ` +
          (conMediana ? 'va como recta discontinua.' : 'queda por encima del tope y no se dibuja.'));
        actualizarLectura(lectura, [
          { etiqueta: 'tope de la escala', valor: fmt(params.tope, 0) + ' %' },
          { etiqueta: 'meses por encima del tope (barra cortada, más oscura)', valor: String(cortadas) },
          { etiqueta: 'MAPE', valor: fmt(MC.mape, 2) + ' %' },
          { etiqueta: 'mediana de los |pᵢ|', valor: fmt(MC.mape_mediano, 2) + ' %' },
          { etiqueta: 'mayor |pᵢ|', valor: fmt(MC.ape_maximo, 2) + ' %' },
          { etiqueta: 'el mes culpable observó', valor: fmt(MC.observado_del_maximo, 4) + ' %' },
          { etiqueta: 'MASE (misma predicción)', valor: fmt(MC.mase, 4) }
        ]);
      }

      crearControles(controles, [{
        clave: 'tope', etiqueta: 'Tope de la escala vertical (%)  ',
        min: 100, max: 16200, paso: 100, decimales: 0
      }], params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 5 — Qué métricas sobreviven a un cambio de unidades
    // ================================================================
    SIMULADORES['cambio-escala'] = function (raiz) {
      const CE = CONTRA6.cambio_escala;
      const base = CE.original;
      const params = { exp: 3 };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;
      let deslizador = null;

      // Sólo RMSE y MAE llevan unidades de la serie; el resto son razones y
      // el factor se cancela. No hace falta recalcular: se sabe exactamente.
      const CLAVES = ['rmse', 'mae', 'mape', 'smape', 'mase', 'rmsse'];
      const ETIQ = { rmse: 'RMSE', mae: 'MAE', mape: 'MAPE', smape: 'sMAPE', mase: 'MASE', rmsse: 'RMSSE' };
      const CON_UNIDADES = { rmse: true, mae: true, mape: false, smape: false, mase: false, rmsse: false };

      // La métrica con el factor 10^e. Con e = 3 se lee la que calculó R
      // (`por_mil`); con otro e se multiplica la original, que viene con 4
      // decimales: el producto conserva 4 − e (y no inventa decimales).
      function valorCon(k, e) {
        if (!CON_UNIDADES[k]) return { v: base[k], d: 4 };
        if (e === 3 && CE.por_mil && CE.por_mil[k] !== undefined) return { v: CE.por_mil[k], d: 4 };
        return { v: base[k] * Math.pow(10, e), d: Math.max(0, 4 - e) };
      }

      function pintar() {
        const e = Math.round(params.exp);
        const factor = Math.pow(10, e);
        const razones = CLAVES.map(k => (CON_UNIDADES[k] ? factor : 1));

        if (grafico) grafico.destroy();
        // La razón, en un eje logarítmico: las barras crecen desde abajo y la
        // recta de la razón 1 es la de «sin cambio». Las métricas intactas
        // llegan justo a ella; las que cambian la pasan o se quedan cortas.
        grafico = crearGraficoBarras(canvas, CLAVES.map(k => ETIQ[k]), razones, {
          etiqueta: 'Métrica con el factor / métrica original',
          color: COLORES_GRAFICO.primario,
          lineas: [{ valor: 1, etiqueta: 'Sin cambio (razón = 1)' }],
          min: 1e-4, max: 1e4
        });
        ejeLogaritmico(grafico, 1e-4, 1e4, 'Razón (escala logarítmica)');
        const nombres = CLAVES.map(k => ETIQ[k]);
        aLaMedida(grafico, [290, 320], nombresEnEje(grafico, nombres, nombres));

        const textoFactor = '×' + fmt(factor, factor < 1 ? -e : 0);
        if (deslizador) rotulaDeslizador(deslizador.exp, textoFactor);
        ariaLienzo(canvas, `Razón entre cada métrica con la serie multiplicada por ${textoFactor} y la métrica ` +
          `original, en escala logarítmica, con la recta de la razón 1: ` +
          CLAVES.map((k, i) => `${ETIQ[k]} ${fmt(razones[i], factor < 1 && CON_UNIDADES[k] ? -e : 0)}`).join(', ') + '.');
        const campos = [{ etiqueta: 'factor de escala', valor: textoFactor }];
        CLAVES.forEach(k => {
          const { v, d } = valorCon(k, e);
          campos.push({ etiqueta: ETIQ[k], valor: fmt(v, d) + (CON_UNIDADES[k] ? '  ← cambia' : '  ← intacta') });
        });
        actualizarLectura(lectura, campos);
      }

      deslizador = crearControles(controles, [{
        clave: 'exp', etiqueta: 'Factor de escala (potencia de 10)  ', min: -3, max: 3, paso: 1, decimales: 0
      }], params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 6 — Cuándo miente el k-fold aleatorio
    // ================================================================
    SIMULADORES['fuga-cv'] = function (raiz) {
      const M = FUGA.cv.montajes;
      // Se abre con el eje lineal. Con el log₁₀ del RMSE en un eje lineal
      // (como estaba), los RMSE menores que 1 colgaban del 0 y la barra más
      // larga era la del error MENOR: el dibujo se leía al revés. Ahora el
      // interruptor pasa a un eje logarítmico de verdad.
      const params = { log: false };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;

      // Nombre del modelo sin el «sobre…» / «en el…» final, y su primera palabra
      // (las dos primeras si empieza por un número) para el eje estrecho.
      const largos = M.map(m => m.nombre.split(/ sobre | en el /)[0]);
      const cortos = largos.map(t => { const p = t.split(' '); return /^\d/.test(p[0]) ? p.slice(0, 2).join(' ') : p[0]; });

      function pintar() {
        if (grafico) grafico.destroy();
        grafico = crearGraficoBarras(canvas, largos, M.map(m => m.rmse_kfold), {
          etiqueta: 'k-fold aleatorio', color: COLORES_GRAFICO.secundario,
          barrasExtra: [
            { etiqueta: 'Origen móvil', valores: M.map(m => m.rmse_origen_movil), color: COLORES_GRAFICO.terciario },
            { etiqueta: 'Bloque final (el error real)', valores: M.map(m => m.rmse_bloque_final), color: COLORES_GRAFICO.primario }
          ],
          tituloX: 'Modelo', tituloY: 'RMSE (log de la serie)',
          min: 0, max: 13.5
        });
        if (params.log) ejeLogaritmico(grafico, 0.01, 100, 'RMSE (serie en logaritmos), escala log.');
        aLaMedida(grafico, [300, 340], nombresEnEje(grafico, largos, cortos));

        ariaLienzo(canvas, `RMSE estimado por el k-fold aleatorio y por el origen móvil, y RMSE real en el bloque ` +
          `final, para ${M.length} modelos, con el eje vertical ${params.log ? 'logarítmico' : 'lineal'}: ` +
          M.map(m => `${m.nombre}, ${fmt(m.rmse_kfold, 4)}, ${fmt(m.rmse_origen_movil, 4)} y ${fmt(m.rmse_bloque_final, 4)}`).join('; ') + '.');
        const campos = [{
          etiqueta: 'escala',
          valor: params.log ? 'eje logarítmico: cada marca multiplica por 10, y la barra más alta sigue siendo el RMSE mayor'
            : 'eje lineal (el polinomio aplasta al resto: el interruptor lo pasa a logarítmico)'
        }];
        M.forEach(m => campos.push({
          etiqueta: m.nombre,
          valor: `k-fold ${fmt(m.rmse_kfold, 4)} · origen móvil ${fmt(m.rmse_origen_movil, 4)} · ` +
            `real ${fmt(m.rmse_bloque_final, 4)} · optimismo ` +
            `${m.optimismo_kfold > 0 ? '+' : ''}${fmt(m.optimismo_kfold, 1)} % y ` +
            `${m.optimismo_origen_movil > 0 ? '+' : ''}${fmt(m.optimismo_origen_movil, 1)} %` +
            (m.optimismo_kfold > 30 || m.optimismo_origen_movil > 30 ? '  ⚠' : '')
        }));
        actualizarLectura(lectura, campos);
      }

      crearInterruptores(controles, [
        { clave: 'log', etiqueta: 'Escala logarítmica' }
      ], params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 6 — Elegir el modelo mirando el conjunto de prueba
    // ================================================================
    SIMULADORES['seleccion-prueba'] = function (raiz) {
      const S = FUGA.seleccion;
      const params = { marcarAicc: false };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;

      const puntos = S.modelos.filter(m => m.rmse_prueba !== null);
      const ganadorVal = S.mejor_por_validacion;
      const ganadorAicc = S.mejor_por_aicc;
      // Hasta la decena siguiente: el eje acaba en una marca redonda
      const maxEje = Math.ceil(Math.max.apply(null,
        puntos.map(m => Math.max(m.rmse_validacion, m.rmse_prueba))) * 1.05 / 10) * 10;
      const ejeLineal = titulo => ({
        type: 'linear', min: 0, max: maxEje, title: tituloDeEje(titulo),
        ticks: { font: { family: 'Fira Code', size: 10 }, callback: rotuloVertical },
        grid: { color: REJILLA_GRAFICO }
      });

      function pintar() {
        const resto = puntos.filter(m => m.modelo !== ganadorVal && m.modelo !== ganadorAicc);
        const val = puntos.find(m => m.modelo === ganadorVal);
        const aic = puntos.find(m => m.modelo === ganadorAicc);
        const datasets = [
          {
            type: 'scatter', label: `Los otros ${resto.length} modelos`, showLine: false,
            data: resto.map(m => ({ x: m.rmse_validacion, y: m.rmse_prueba })),
            backgroundColor: 'rgba(71,85,105,0.55)', borderColor: 'rgba(71,85,105,0.55)', pointRadius: 4
          },
          {
            type: 'line', label: 'Diagonal: si la validación sirviera',
            data: [{ x: 0, y: 0 }, { x: maxEje, y: maxEje }],
            borderColor: COLORES_GRAFICO.gris, borderWidth: 1.2,
            borderDash: [5, 4], pointRadius: 0
          },
          {
            type: 'scatter', label: 'Ganador por validación', showLine: false,
            data: [{ x: val.rmse_validacion, y: val.rmse_prueba }],
            backgroundColor: COLORES_GRAFICO.secundario, borderColor: COLORES_GRAFICO.secundario, pointRadius: 8
          }
        ];
        if (params.marcarAicc) {
          datasets.push({
            type: 'scatter', label: 'Ganador por AICc', showLine: false,
            data: [{ x: aic.rmse_validacion, y: aic.rmse_prueba }],
            backgroundColor: COLORES_GRAFICO.primario, borderColor: COLORES_GRAFICO.primario, pointRadius: 8
          });
        }

        if (grafico) grafico.destroy();
        // Un diagrama de dispersión con ejes numéricos: no pasa por
        // crearGraficoLinea (su eje x es de categorías), pero lleva la muestra
        // de leyenda del armazón (punto para los puntos, raya para la diagonal).
        grafico = new Chart(canvas, {
          data: { datasets: datasets },
          options: {
            responsive: true, maintainAspectRatio: false, animation: false,
            plugins: {
              legend: {
                labels: {
                  font: { family: 'Montserrat', size: 12 }, boxWidth: 24, boxHeight: 8,
                  usePointStyle: true, generateLabels: etiquetasDeLeyendaLinea
                }
              },
              tooltip: {
                backgroundColor: '#012820',
                titleFont: { family: 'Montserrat' }, bodyFont: { family: 'Fira Code' }
              }
            },
            scales: {
              x: ejeLineal('RMSE en el conjunto con el que se eligió'),
              y: ejeLineal('RMSE sobre un bloque nuevo')
            }
          }
        });
        aLaMedida(grafico, [300, 340]);

        ariaLienzo(canvas, `Dispersión de los ${S.n_modelos} modelos: RMSE en el conjunto con el que se eligió ` +
          `(eje horizontal) frente a RMSE sobre un bloque nuevo (eje vertical), los dos de 0 a ${maxEje}, con la ` +
          `diagonal. El ganador por validación, ${ganadorVal}, promete ${fmt(val.rmse_validacion, 2)} y da ` +
          `${fmt(val.rmse_prueba, 2)}.` + (params.marcarAicc ? ` El ganador por AICc, ${ganadorAicc}, promete ` +
          `${fmt(aic.rmse_validacion, 2)} y da ${fmt(aic.rmse_prueba, 2)}.` : ''));
        actualizarLectura(lectura, [
          { etiqueta: 'modelos comparados', valor: String(S.n_modelos) },
          { etiqueta: 'ganador por validación', valor: ganadorVal },
          { etiqueta: 'RMSE que se reportaría', valor: fmt(S.rmse_que_se_reporta, 2) },
          { etiqueta: 'RMSE real de ese mismo modelo', valor: fmt(S.rmse_real_del_mismo, 2) },
          { etiqueta: 'error real sobre el prometido', valor: '+' + fmt(S.optimismo, 1) + ' %' },
          { etiqueta: 'ganador por AICc', valor: `${ganadorAicc} → RMSE real ${fmt(S.rmse_real_del_aicc, 2)}` },
          { etiqueta: `RMSE real medio de los ${S.n_modelos}`, valor: fmt(S.rmse_medio_prueba, 2) }
        ]);
      }

      crearInterruptores(controles, [
        { clave: 'marcarAicc', etiqueta: 'Marcar el ganador por AICc' }
      ], params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 7 — Recorrido de los orígenes
    // ================================================================
    SIMULADORES['origen-movil'] = function (raiz) {
      const O = ANIM.origenes;
      const params = { i: 0, deslizante: false, banda: true, acercar: false };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;
      let deslizador = null;
      // Con «Acercar», dos años antes del origen y el año pronosticado
      const ANTES = 2 * EV.m;

      function pintar() {
        const k = Math.min(Math.round(params.i), O.length - 1);
        const o = O[k];
        const n = ANIM.serie.length;
        const desde = params.deslizante ? Math.max(0, o.T - o.ventana_desl) : 0;

        const usados = ANIM.serie.map((v, j) => (j >= desde && j <= o.T - 1 ? v : null));
        const ignorados = ANIM.serie.map((v, j) => (j < desde ? v : null));
        const futuro = ANIM.serie.map((v, j) => (j >= o.T - 1 ? v : null));

        const pon = (valores) => {
          const a = Array(n).fill(null);
          a[o.T - 1] = ANIM.serie[o.T - 1];
          valores.forEach((v, j) => { if (o.T + j < n) a[o.T + j] = v; });
          return a;
        };

        // Acercar: el tramo que se dibuja (se recortan las fechas y cada conjunto)
        const ini = params.acercar ? Math.max(0, o.T - ANTES) : 0;
        const fin = params.acercar ? Math.min(n, o.T + H6) : n;
        // Meses descartados por la ventana deslizante, y cuántos caen en el tramo
        // a la vista: la leyenda y el aria-label solo los nombran si se ven (en
        // el primer origen la ventana no descarta nada, y con «Acercar» el
        // tramo descartado queda a la izquierda, fuera de la vista).
        const descartados = desde;
        const descartadosVisibles = Math.max(0, Math.min(desde, fin) - ini);

        const sarima = params.deslizante ? o.sarima_desl : o.sarima;
        // La banda del 95 % solo existe para la ventana expansiva (el
        // precálculo no la guarda para la deslizante): con la deslizante no se
        // dibuja, y la lectura lo dice.
        const conBanda = params.banda && !params.deslizante;
        const datasets = [
          { label: 'Entrenamiento de este origen', data: usados, borderColor: COLORES_GRAFICO.primario, borderWidth: 2.2, pointRadius: 0 },
          { label: descartadosVisibles ? 'Descartado por la ventana' : '', data: ignorados, borderColor: 'rgba(148,163,184,0.55)', borderWidth: 1.6, pointRadius: 0 },
          { label: 'Observado después del origen', data: futuro, borderColor: COLORES_GRAFICO.gris, borderWidth: 2.2, pointRadius: 0 },
          { label: 'SARIMA', data: pon(sarima), borderColor: colorDe('sarima'), borderWidth: 2, borderDash: [5, 3], pointRadius: 0 },
          { label: 'Naïve estacional', data: pon(o.snaive), borderColor: colorDe('snaive'), borderWidth: 1.5, borderDash: [3, 3], pointRadius: 0 },
          { label: 'ETS sobre log', data: pon(o.ets), borderColor: colorDe('ets'), borderWidth: 1.5, borderDash: [3, 3], pointRadius: 0 }
        ];
        if (conBanda) {
          datasets.push({ label: '', data: pon(o.sarima_li95), borderColor: 'rgba(251,100,0,0.55)', borderWidth: 1, pointRadius: 0, fill: false });
          datasets.push({ label: 'Banda del 95 % del SARIMA', data: pon(o.sarima_ls95), borderColor: 'rgba(251,100,0,0.55)',
            backgroundColor: 'rgba(251,100,0,0.10)', borderWidth: 1, pointRadius: 0, fill: '-1' });
        }

        const tramo = arr => arr.slice(ini, fin);
        datasets.forEach(ds => { ds.data = tramo(ds.data); });

        if (grafico) grafico.destroy();
        grafico = aLaMedida(crearGraficoLinea(canvas, tramo(ANIM.fechas), datasets, {
          plugins: {
            legend: { display: true, labels: { filter: it => it.text !== '' } },
            marcaVertical: { indice: o.T - 0.5 - ini, texto: 'origen' }
          }
        }), [320, 380]);

        const err = o.reales.map((r, j) => r - sarima[j]);
        const rmse = Math.sqrt(err.reduce((a, b) => a + b * b, 0) / err.length);
        const V = params.deslizante ? OM.ventanas.deslizante_72 : OM.ventanas.expansiva;
        if (deslizador) rotulaDeslizador(deslizador.i, o.fecha);
        ariaLienzo(canvas, `Pasajeros por mes de ${ANIM.fechas[ini]} a ${ANIM.fechas[fin - 1]}, con el origen ` +
          `${o.fecha} (${k + 1} de ${O.length}) marcado por una línea vertical. Entrenamiento ` +
          (!params.deslizante ? `de ${o.T} meses, desde el principio` :
            `de los últimos ${o.ventana_desl} meses` + (!descartados ? ', que en este origen son todos' :
              ` (${descartados === 1 ? 'el mes anterior, descartado,' : `los ${descartados} meses anteriores, descartados,`} ` +
              (descartadosVisibles ? 'en gris claro)' : 'fuera de la vista)'))) +
          `; a la derecha, los pronósticos a ${H6} meses del SARIMA, el naïve estacional y el ETS sobre log frente a ` +
          `lo observado${conBanda ? ', con la banda del 95 % del SARIMA' : ''}. RMSE del SARIMA en este origen ${fmt(rmse, 2)}.`);
        const campos = [
          { etiqueta: 'origen', valor: `${o.fecha}  (${k + 1} de ${O.length})` },
          { etiqueta: 'ventana', valor: params.deslizante ? `deslizante de ${o.ventana_desl} meses (descarta ${descartados})` : `expansiva (${o.T} meses)` },
          { etiqueta: 'RMSE del SARIMA en este origen', valor: fmt(rmse, 2) },
          { etiqueta: `RMSE sobre los ${O.length} orígenes`, valor: fmt(V.rmse, 2) },
          { etiqueta: `MASE sobre los ${O.length} orígenes`, valor: fmt(V.mase, 3) }
        ];
        if (params.banda && params.deslizante) {
          campos.push({ etiqueta: 'banda del 95 %', valor: 'solo con la ventana expansiva' });
        }
        actualizarLectura(lectura, campos);
      }

      deslizador = crearControles(controles, [{
        clave: 'i', etiqueta: 'Origen  ', min: 0, max: O.length - 1, paso: 1, decimales: 0
      }], params, pintar);
      crearInterruptores(controles, [
        { clave: 'deslizante', etiqueta: `Ventana deslizante (${OM.animacion.origenes[0].ventana_desl} meses)` },
        { clave: 'banda', etiqueta: 'Banda del 95 %' },
        { clave: 'acercar', etiqueta: 'Acercar al origen' }
      ], params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 7 — El error crece con el horizonte
    // ================================================================
    SIMULADORES['error-por-horizonte'] = function (raiz) {
      const filas = BT.tabla;
      const params = {};
      ['sarima', 'snaive', 'ets', 'auto'].forEach(id => { params['m_' + id] = true; });
      filas.forEach(f => { if (params['m_' + f.id] === undefined) params['m_' + f.id] = false; });
      params.deslizante = false;
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;

      function pintar() {
        const datasets = [];
        const activas = filas.filter(f => params['m_' + f.id]);
        activas.forEach(f => {
          datasets.push({
            label: f.metodo, data: f.rmse_h,
            borderColor: colorDe(f.id), backgroundColor: colorDe(f.id), borderWidth: 2, pointRadius: 2
          });
        });
        if (params.deslizante) {
          datasets.push({
            label: 'SARIMA, ventana deslizante', data: OM.ventanas.deslizante_72.rmse_h,
            borderColor: colorDe('sarima'), backgroundColor: colorDe('sarima'), borderWidth: 1.6,
            borderDash: [4, 3], pointRadius: 2
          });
        }

        if (grafico) grafico.destroy();
        grafico = aLaMedida(ejeY(crearGraficoLinea(canvas, HORIZONTES, datasets, {
          plugins: { legend: { display: true } },
          tituloX: TITULO_H, tituloY: 'RMSE'
        }), { beginAtZero: true }), [310, 400]);

        const campos = [];
        activas.forEach(f => {
          campos.push({
            etiqueta: f.metodo,
            valor: `h=1: ${fmt(f.rmse_h[0], 2)}  →  h=${H6}: ${fmt(f.rmse_h[H6 - 1], 2)} ` +
              `(×${fmt(f.rmse_h[H6 - 1] / f.rmse_h[0], 2)})`
          });
        });
        const lineas = activas.map(f => `${f.metodo}, de ${fmt(f.rmse_h[0], 2)} a ${fmt(f.rmse_h[H6 - 1], 2)}`);
        if (params.deslizante) {
          const r = OM.ventanas.deslizante_72.rmse_h;
          lineas.push(`SARIMA con ventana deslizante, de ${fmt(r[0], 2)} a ${fmt(r[H6 - 1], 2)}`);
        }
        ariaLienzo(canvas, `RMSE por horizonte, de h = 1 a h = ${H6}, sobre los ${filas[0].n_origenes} orígenes: ` +
          (lineas.length ? lineas.join('; ') : 'ningún método elegido') + '.');
        actualizarLectura(lectura, campos);
      }

      crearInterruptores(controles,
        filas.map(f => ({ clave: 'm_' + f.id, etiqueta: f.metodo }))
          .concat([{ clave: 'deslizante', etiqueta: 'SARIMA con ventana deslizante' }]),
        params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 8 — Diebold–Mariano
    // ================================================================
    SIMULADORES['diebold-mariano'] = function (raiz) {
      const D = BT.dm_diferencias;
      const params = { rival: 'auto', h: 12 };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;

      function pintar() {
        const bloque = porId(D, params.rival);
        const serie = bloque.h.find(z => z.h === Number(params.h));
        const prueba = BT.dm.find(z => z.b === params.rival && z.h === Number(params.h));
        const etiquetas = serie.d.map((_, i) => String(i + 1));
        const tope = Math.max.apply(null, serie.d.map(Math.abs)) * 1.1;

        if (grafico) grafico.destroy();
        grafico = crearGraficoBarras(canvas, etiquetas, serie.d, {
          etiqueta: 'dᵢ = e²(SARIMA) − e²(rival)', color: COLORES_GRAFICO.terciario,
          lineas: [{ valor: 0, etiqueta: '' }],
          tituloX: 'Origen', tituloY: 'dᵢ (pasajeros²)', min: -tope, max: tope
        });
        // 61 barras: casi todo el hueco para cada una (con el 0.4 del armazón
        // medían 1 px en el teléfono)
        Object.assign(grafico.data.datasets[0], { barPercentage: 0.9, categoryPercentage: 1 });
        aLaMedida(grafico, [270, 300]);

        const aFavor = serie.d.filter(v => v < 0).length;
        // La otra cuenta, la de la tabla y la prosa: el SARIMA gana un origen si
        // su RMSE de los doce horizontes juntos es menor. Se cuenta aquí, origen
        // por origen, con el RMSE de cada origen de la tabla (la misma regla
        // estricta que el generador; el porcentaje es el suyo), y se cuentan
        // también los empates exactos (el mismo pronóstico).
        const gana = porId(BT.gana_por_origen, params.rival);
        const rA = porId(BT.tabla, 'sarima').rmse_origenes, rB = (porId(BT.tabla, params.rival) || {}).rmse_origenes;
        const ganaN = rB ? rA.filter((v, i) => v < rB[i]).length : null;
        const empates = rB ? rA.filter((v, i) => v === rB[i]).length : 0;
        const [lo, hi] = rangoDe(serie.d);
        ariaLienzo(canvas, `Diferencias de pérdida dᵢ entre el SARIMA y ${bloque.nombre} a h = ${params.h} en los ` +
          `${serie.d.length} orígenes, de ${fmt(lo, 1)} a ${fmt(hi, 1)}: ${aFavor} negativas (gana el SARIMA) y ` +
          `${serie.d.length - aFavor} no. Estadístico DM ${fmt(prueba.estadistico, 4)}, p-valor ${fmt(prueba.p, 4)}.`);
        const campos = [
          { etiqueta: 'rival', valor: bloque.nombre },
          { etiqueta: 'horizonte', valor: 'h = ' + params.h },
          { etiqueta: 'RMSE SARIMA / rival', valor: `${fmt(prueba.rmse_a, 2)} / ${fmt(prueba.rmse_b, 2)}` },
          { etiqueta: `orígenes con dᵢ < 0 a h = ${params.h} (gana el SARIMA a este horizonte)`, valor: `${aFavor} de ${serie.d.length}` }
        ];
        if (gana && rB) {
          campos.push({
            etiqueta: `orígenes que gana el SARIMA con los ${H6} horizontes juntos (los de la tabla)`,
            valor: `${ganaN} de ${rA.length} (${fmt(gana.gana_sarima, 1)} %)` + (empates ? `; empatan en ${empates}` : '')
          });
        }
        campos.push(
          { etiqueta: 'estadístico DM', valor: fmt(prueba.estadistico, 4) },
          {
            etiqueta: 'p-valor',
            valor: fmt(prueba.p, 4) + (prueba.significativo
              ? (prueba.estadistico < 0 ? '  ← el SARIMA gana, y es significativo'
                                        : '  ← el SARIMA PIERDE, y es significativo')
              : '  ← no se distingue del azar')
          });
        actualizarLectura(lectura, campos);
      }

      crearSelector(controles, {
        clave: 'rival', etiqueta: 'Rival del SARIMA',
        opciones: D.map(z => ({ valor: z.id, texto: z.nombre }))
      }, params, pintar);
      crearSelector(controles, {
        clave: 'h', etiqueta: 'Horizonte',
        opciones: [{ valor: 1, texto: 'h = 1' }, { valor: 6, texto: 'h = 6' }, { valor: 12, texto: 'h = 12' }]
      }, params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 9 — El puntaje de Winkler
    // ================================================================
    SIMULADORES['winkler'] = function (raiz) {
      const W = EV.winkler_demo;
      // Se abre con el centro a un lado del valor observado, para que el borde
      // (el ancho con el que el intervalo apenas lo alcanza) esté a la vista:
      // con el centro en el observado no hay borde, y la curva es una recta.
      const params = { centro: 80, ancho: 40 };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;

      const cerca = (arr, v) => arr.reduce((m, x, k) =>
        Math.abs(x - v) < Math.abs(arr[m] - v) ? k : m, 0);

      function pintar() {
        const ic = cerca(W.centros, params.centro);
        const ia = cerca(W.anchos, params.ancho);
        const curva = W.puntaje[ic];
        const marca = W.anchos.map((_, k) => (k === ia ? curva[k] : null));

        if (grafico) grafico.destroy();
        grafico = aLaMedida(ejeY(crearGraficoLinea(canvas, W.anchos.map(String), [
          { label: `Puntaje con el intervalo centrado en ${W.centros[ic]} (menor es mejor)`, data: curva, borderColor: COLORES_GRAFICO.primario, borderWidth: 2.4, pointRadius: 0 },
          // el marcador del ancho elegido se dibuja entero aunque caiga en el borde
          { label: '', data: marca, borderColor: COLORES_GRAFICO.secundario, borderWidth: 0, pointRadius: 6, pointBackgroundColor: COLORES_GRAFICO.secundario, clip: false }
        ], {
          plugins: { legend: { display: true, labels: { filter: it => it.text !== '' } } },
          tituloX: 'Ancho del intervalo', tituloY: 'Puntaje de Winkler',
          layout: { padding: { left: 4, right: 8 } }
        }), { beginAtZero: true }), [290, 320]);

        const c = W.centros[ic], a = W.anchos[ia];
        const li = c - a / 2, ls = c + a / 2;
        const dentro = W.real >= li && W.real <= ls;
        const mejorAncho = W.anchos[curva.indexOf(Math.min.apply(null, curva))];
        // Cuánto cambia el puntaje por cada unidad que se estrecha el intervalo
        // (hacia el ancho anterior) y por cada unidad que se ensancha (hacia el
        // siguiente). A la izquierda del borde, estrecharlo sube el puntaje en
        // 2/α · ½ − 1; a la derecha, ensancharlo lo sube en 1.
        const porUnidad = (desdeK, hastaK) => (hastaK < 0 || hastaK >= W.anchos.length) ? null
          : (curva[hastaK] - curva[desdeK]) / Math.abs(W.anchos[hastaK] - W.anchos[desdeK]);
        const alEstrechar = porUnidad(ia, ia - 1), alEnsanchar = porUnidad(ia, ia + 1);
        const conSigno = v => (v === null ? '— (extremo del deslizador)' : (v > 0 ? '+' : '') + fmt(v, 2));
        const penal = 2 / (1 - W.nivel / 100);
        ariaLienzo(canvas, `Puntaje de Winkler del intervalo del ${W.nivel} % en función de su ancho, de ` +
          `${W.anchos[0]} a ${W.anchos[W.anchos.length - 1]}, con el intervalo centrado en ${c} y el valor ` +
          `observado en ${fmt(W.real, 0)}. Marcado el ancho ${a}: puntaje ${fmt(curva[ia], 2)}` +
          `${dentro ? ', el intervalo cubre el observado' : ', el intervalo no lo cubre'}. Mínimo en el ancho ${mejorAncho}.`);
        actualizarLectura(lectura, [
          { etiqueta: 'valor observado', valor: fmt(W.real, 0) },
          { etiqueta: 'intervalo', valor: `[${fmt(li, 1)}, ${fmt(ls, 1)}]  (ancho ${fmt(a, 0)})` },
          { etiqueta: '¿lo cubre?', valor: dentro ? 'sí' : 'NO' },
          { etiqueta: 'puntaje', valor: fmt(curva[ia], 2) + (dentro ? '  = el ancho' : '  = ancho + penalización') },
          { etiqueta: 'ancho óptimo con este centro', valor: fmt(mejorAncho, 0) },
          { etiqueta: 'si se estrecha, el puntaje cambia por unidad de ancho', valor: conSigno(alEstrechar) },
          { etiqueta: 'si se ensancha, el puntaje cambia por unidad de ancho', valor: conSigno(alEnsanchar) },
          { etiqueta: 'penalización por unidad fuera del intervalo', valor: '2/α = ' + fmt(penal, 0) }
        ]);
      }

      crearControles(controles, [
        { clave: 'centro', etiqueta: 'Centro del intervalo  ', min: 60, max: 140, paso: 5, decimales: 0 },
        { clave: 'ancho', etiqueta: 'Ancho del intervalo  ', min: 4, max: 120, paso: 4, decimales: 0 }
      ], params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 9 — Cobertura empírica frente a la nominal
    // ================================================================
    SIMULADORES['cobertura'] = function (raiz) {
      const M = INTER.metodos;
      const params = { nivel: '95' };
      ['sarima', 'ets', 'auto', 'snaive'].forEach(id => { params['m_' + id] = true; });
      M.forEach(m => { if (params['m_' + m.id] === undefined) params['m_' + m.id] = false; });
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;

      function pintar() {
        const nominal = Number(params.nivel);
        const campo = nominal === 80 ? 'cob80_h' : 'cob95_h';
        const total = nominal === 80 ? 'cob80' : 'cob95';
        const activos = M.filter(m => params['m_' + m.id]);

        const datasets = [{
          label: `Nivel nominal (${nominal} %)`, data: Array(H6).fill(nominal),
          borderColor: COLORES_GRAFICO.gris, borderWidth: 1.6,
          borderDash: [6, 4], pointRadius: 0
        }];
        activos.forEach(m => {
          datasets.push({
            label: m.metodo, data: m[campo],
            borderColor: colorDe(m.id), backgroundColor: colorDe(m.id), borderWidth: 2, pointRadius: 2
          });
        });

        // El eje vertical se ajusta a lo que se muestra (de la decena por debajo
        // del mínimo hasta el 100 %): con 0–105 fijo, desviaciones de 1 a 5
        // puntos, que son el mensaje, no se distinguían.
        const minimo = Math.min(nominal, ...activos.map(m => Math.min(...m[campo])));
        const desde = Math.max(0, Math.floor((minimo - 2) / 10) * 10);
        datasets.forEach(ds => { ds.clip = false; });

        if (grafico) grafico.destroy();
        grafico = aLaMedida(ejeY(crearGraficoLinea(canvas, HORIZONTES, datasets, {
          plugins: { legend: { display: true } },
          tituloX: TITULO_H, tituloY: 'Cobertura empírica (%)'
        }), { min: desde, max: 100 }), [310, 400]);

        ariaLienzo(canvas, `Cobertura empírica del intervalo del ${nominal} % por horizonte, de h = 1 a h = ${H6}, ` +
          `con el nivel nominal como recta discontinua gris; eje de ${desde} a 100 %: ` +
          (activos.length ? activos.map(m => { const [a, b] = rangoDe(m[campo]);
            return `${m.metodo}, entre ${fmt(a, 1)} y ${fmt(b, 1)} %`; }).join('; ') : 'ningún método elegido') + '.');
        const campos = [{ etiqueta: 'nivel nominal', valor: nominal + ' %' }];
        activos.forEach(m => {
          const d = m[total] - nominal;
          campos.push({
            etiqueta: m.metodo,
            valor: fmt(m[total], 1) + ' %  (' + (d >= 0 ? '+' : '') + fmt(d, 1) + ')' +
              (Math.abs(d) > 8 ? '  ⚠' : '')
          });
        });
        actualizarLectura(lectura, campos);
      }

      crearSelector(controles, {
        clave: 'nivel', etiqueta: 'Nivel nominal',
        opciones: [{ valor: '80', texto: '80 %' }, { valor: '95', texto: '95 %' }]
      }, params, pintar);
      crearInterruptores(controles, M.map(m => ({ clave: 'm_' + m.id, etiqueta: m.metodo })),
        params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 10 — Los tres casos
    // ================================================================
    SIMULADORES['tres-casos'] = function (raiz) {
      const SERIES = {
        airpassengers: {
          nombre: `AirPassengers (${BT.tabla[0].n_origenes} orígenes, h = ${H6})`, filas: BT.tabla,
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
          escala: 'naïve a un paso en el primer entrenamiento (m = 1: la serie es anual)',
          nota: 'Con la partición de 1951–1970 ganaba la deriva, que aquí es la última; los dos modelos del escalón de 1899 quedan primeros, sin diferencia significativa con el ARIMA(1,1,1).'
        }
      };
      const params = { serie: 'airpassengers', metrica: 'rmse' };
      const controles = raiz.querySelector('.simulador-controles');
      const lectura = raiz.querySelector('.simulador-lectura');
      const canvas = raiz.querySelector('canvas');
      let grafico = null;

      const NOMBRES = { rmse: 'RMSE', mae: 'MAE', mape: 'MAPE (%)', mase: 'MASE' };

      function pintar() {
        const S = SERIES[params.serie];
        const orden = ordenarPor(S.filas, params.metrica, 'menor');
        const valores = orden.map(f => f[params.metrica]);
        const tope = Math.max.apply(null, valores) * 1.12;
        const d = params.metrica === 'mase' ? 3 : 2;

        if (grafico) grafico.destroy();
        grafico = crearGraficoBarras(canvas, orden.map(f => f.metodo), valores, {
          etiqueta: NOMBRES[params.metrica], color: COLORES_GRAFICO.primario,
          lineas: params.metrica === 'mase' ? [{ valor: 1, etiqueta: 'MASE = 1 (error de la escala)' }] : [],
          tituloX: 'Método, ordenado de mejor a peor', min: 0, max: tope
        });
        aLaMedida(grafico, [300, 390],
          nombresEnEje(grafico, orden.map(f => f.metodo), orden.map(f => CORTO_METODO[f.id] || f.metodo)));

        ariaLienzo(canvas, `Barras de ${NOMBRES[params.metrica]} por origen móvil en ${S.nombre}, de mejor a peor: ` +
          orden.map((f, i) => `${i + 1}. ${f.metodo}, ${fmt(f[params.metrica], d)}`).join('; ') +
          (params.metrica === 'mase' ? '; con la recta del MASE = 1.' : '.'));
        const campos = [
          { etiqueta: 'serie', valor: S.nombre },
          { etiqueta: 'lectura', valor: S.nota }
        ];
        if (params.metrica === 'mase') campos.push({ etiqueta: 'escala del MASE', valor: S.escala });
        orden.forEach((f, i) => campos.push({
          etiqueta: `${i + 1}. ${f.metodo}`,
          valor: fmt(f[params.metrica], d)
        }));
        actualizarLectura(lectura, campos);
      }

      crearSelector(controles, {
        clave: 'serie', etiqueta: 'Serie',
        opciones: Object.keys(SERIES).map(k => ({ valor: k, texto: SERIES[k].nombre }))
      }, params, pintar);
      crearSelector(controles, {
        clave: 'metrica', etiqueta: 'Métrica',
        opciones: Object.keys(NOMBRES).map(k => ({ valor: k, texto: NOMBRES[k] }))
      }, params, pintar);

      pintar();
      return [manejador(() => grafico)];
    };

    // ================================================================
    // Módulo 11 — Auditoría de un análisis asistido por IA
    //
    // No estrena componente: es una pregunta de seleccion multiple del
    // componente `.quiz`, que ya corrige parcialmente y da retroalimentacion
    // por opcion. Vive en su propio contenedor data-quiz="auditoria" para no
    // mezclarse con la autoevaluacion del capitulo.
    // ================================================================
    AUTOEVALUACIONES['auditoria'] = [
      {
        tipo: 'multiple',
        modulo: 11,
        pregunta: 'Los diez pasos de este flujo se ejecutan sin errores, y ningún aviso señala un problema. ¿Cuáles producen un número engañoso?',
        pista: 'Ninguno falla al ejecutarse. Pregúntate en cada uno: ¿qué datos vio el modelo?, ¿son comparables las cantidades que se ponen en la misma tabla?, ¿tiene sentido el denominador?',
        retroAcierto: 'Los seis son <strong>2</strong> (AICc entre distintos $d$: el $n$ efectivo baja de $100$ a $98$), ' +
          '<strong>3</strong> (ADF con $k = 5 < m = 12$: el $p$-valor pasa de $0.01$ a $0.7711$), ' +
          '<strong>5</strong> (residuales presentados como pronóstico: $10.155$ frente a $18.92$), ' +
          '<strong>6</strong> (validación cruzada aleatoria: $0.1351$ prometido frente a $12.8984$ real), ' +
          '<strong>8</strong> (<code>as.numeric()</code> cambia la escala del MASE: $2.4935$ frente a $3.2153$) y ' +
          '<strong>9</strong> (MAPE sobre una serie que cruza el cero: $1093\\,\\%$ mientras el MASE dice $0.6062$). ' +
          'Los cuatro restantes son correctos; el <strong>10</strong> está incompleto —falta medir la cobertura— ' +
          'pero no engaña.',
        opciones: [
          {
            texto: '<strong>1.</strong> <code>plot(nilo); acf(nilo, lag.max = 24)</code> — mirar la serie y su correlograma antes de ajustar nada.',
            correcta: false,
            retro: 'Correcto tal cual está: es el primer paso del ciclo de Box–Jenkins del Capítulo 4, y no produce ninguna cifra que se pueda malinterpretar.'
          },
          {
            texto: '<strong>2.</strong> Ajustar la rejilla <code>expand.grid(p = 0:2, d = 0:2, q = 0:2)</code> y quedarse con el mínimo de AICc, que resulta ser un $(1,2,2)$.',
            correcta: true,
            retro: 'Fallo. El AICc <strong>no es comparable entre modelos con distinto $d$</strong>: cada diferencia cuesta una observación y el $n$ efectivo baja de $100$ a $99$ y a $98$. El «mejor» global tiene AICc $1264.60$ sobre $98$ observaciones y el mejor con $d=1$ tiene $1267.51$ sobre $99$. Hay que agrupar por $d$.'
          },
          {
            texto: '<strong>3.</strong> <code>adf.test(log(ap))</code> devuelve $p = 0.01$ y se concluye que la serie es estacionaria.',
            correcta: true,
            retro: 'Fallo. <code>adf.test</code> usa por defecto $k = \\lfloor(n-1)^{1/3}\\rfloor = 5$ rezagos, <strong>menos que el periodo estacional $m = 12$</strong>, y por eso rechaza la raíz unitaria en una serie con tendencia y estacionalidad evidentes. Con $k = 12$ el $p$-valor pasa a $0.7711$.'
          },
          {
            texto: '<strong>4.</strong> <code>checkresiduals(fit)</code> para comprobar que los residuales son ruido blanco.',
            correcta: false,
            retro: 'Correcto. Aquí los residuales sí sirven, que es exactamente para lo que valen: diagnosticar si el modelo dejó estructura sin capturar (tabla del Módulo 1).'
          },
          {
            texto: '<strong>5.</strong> <code>accuracy(fit)[, "RMSE"]</code> da $10.155$ y se reporta como «el modelo pronostica con un error de unos 10 pasajeros».',
            correcta: true,
            retro: 'Fallo. Eso son <strong>residuales</strong>: el modelo se estimó con esos mismos datos. Evaluado por origen móvil el RMSE real es $18.92$, casi el doble. La fila <code>Training set</code> nunca habla de pronóstico.'
          },
          {
            texto: '<strong>6.</strong> <code>pliegues &lt;- sample(rep(1:5, length.out = nrow(X)))</code> para validar de forma cruzada la matriz de rezagos.',
            correcta: true,
            retro: 'Fallo. Una validación que no se aleja de los datos tanto como el pronóstico no mide lo que se le va a pedir al modelo: un polinomio de grado $8$ prometía $0.1351$ y su error real era $12.8984$. El Módulo 6 muestra que el origen móvil de un paso tampoco lo habría avisado; lo delata un bloque final que nadie tocó.'
          },
          {
            texto: '<strong>7.</strong> Partir con <code>window(ap, end = c(1958,12))</code> y reajustar el modelo usando solo el entrenamiento.',
            correcta: false,
            retro: 'Correcto. Partición temporal, sin mezclar, y el modelo no ve el conjunto de prueba. Es el mínimo honesto del Módulo 6.'
          },
          {
            texto: '<strong>8.</strong> <code>accuracy(fc, as.numeric(te))[, "MASE"]</code> para obtener el MASE del conjunto de prueba.',
            correcta: true,
            retro: 'Fallo. <code>as.numeric()</code> le quita la frecuencia al conjunto de prueba y entonces <code>accuracy</code> escala el MASE con el naïve <em>simple</em> en vez del estacional. Sobre el naïve estacional el mismo cambio lleva el MASE de $2.4935$ a $3.2153$, un $28.9\\,\\%$ de diferencia sin ningún aviso.'
          },
          {
            texto: '<strong>9.</strong> El MAPE sobre los log-retornos de la TRM da $1093\\,\\%$ y se concluye que el modelo no sirve.',
            correcta: true,
            retro: 'Fallo. La serie de retornos <strong>cruza el cero</strong>: un mes con retorno $-0.0029\\,\\%$ aporta él solo un error porcentual de $16\\,092\\,\\%$. El MASE del mismo pronóstico es $0.6062$: comete menos error que el naïve a un paso dentro del entrenamiento, que es la escala con que se calculó.'
          },
          {
            texto: '<strong>10.</strong> <code>forecast(fit, h = 12, level = c(80, 95))</code> y dibujar el abanico en el informe.',
            correcta: false,
            retro: 'Correcto en lo que hace. Está <em>incompleto</em> —falta comprobar la cobertura empírica del Módulo 9—, pero el número que produce no engaña a nadie. Es el paso que casi nadie da, no un error.'
          }
        ]
      }
    ];

    // ================================================================
    // Tablas ordenables (.tabla-ranking)
    // ================================================================
    TABLAS_RANKING['backtest'] = function () {
      return {
        descripcion: 'Ocho métodos evaluados sobre los mismos <strong>61 orígenes</strong> de ' +
          'AirPassengers con $h = 12$. Pulsa la cabecera de cualquier columna para reordenar: ' +
          'las cuatro métricas puntuales (RMSE, MAE, MAPE y MASE) dan el mismo orden, y la cobertura, el puntaje de Winkler y el tiempo lo cambian.',
        columnas: [
          { clave: 'metodo', titulo: 'Método', tipo: 'texto' },
          { clave: 'rmse', titulo: 'RMSE', tituloLargo: 'RMSE', decimales: 2, mejor: 'menor' },
          { clave: 'mae', titulo: 'MAE', decimales: 2, mejor: 'menor' },
          { clave: 'mape', titulo: 'MAPE', decimales: 2, sufijo: ' %', mejor: 'menor' },
          { clave: 'mase', titulo: 'MASE', decimales: 3, mejor: 'menor' },
          { clave: 'cob95', titulo: 'Cob. 95 %', tituloLargo: 'cobertura del 95 %', decimales: 1, sufijo: ' %', mejor: 'cerca', objetivo: 95 },
          { clave: 'winkler95', titulo: 'Winkler', tituloLargo: 'puntaje de Winkler al 95 %', decimales: 1, mejor: 'menor' },
          { clave: 'segundos', titulo: 'Segundos', tituloLargo: 'segundos de cómputo', decimales: 2, mejor: 'menor' }
        ],
        filas: BT.tabla.map(f => ({
          metodo: f.metodo, rmse: f.rmse, mae: f.mae, mape: f.mape, mase: f.mase,
          cob95: f.cob95, winkler95: f.winkler95, segundos: f.segundos
        })),
        formato: fmt,
        inicial: 'rmse',
        destacada: 'SARIMA airline',
        pie: 'El MASE del SARIMA, $0.621$, dice que su error es un $38\\,\\%$ menor que el del ' +
          'naïve estacional a un paso dentro del primer entrenamiento (la escala del Módulo 5). Ordenando por ' +
          '<em>cobertura</em> cae al quinto puesto y ' +
          'ordenando por <em>segundos</em>, <code>auto.arima</code> se hunde al último.'
      };
    };

    TABLAS_RANKING['nilo'] = function () {
      const P = {}; CASOS.nilo.particion.forEach(z => { P[z.id] = z; });
      return {
        descripcion: 'El Nilo evaluado de las dos maneras: la <strong>partición única</strong> del ' +
          'Capítulo 4 (entrenamiento hasta 1950, prueba de 20 años) y el <strong>origen móvil</strong> ' +
          'sobre 36 orígenes con $h = 5$; el MASE usa el naïve a un paso, porque la serie es anual. ' +
          'Pulsa una y otra columna.',
        columnas: [
          { clave: 'metodo', titulo: 'Método', tipo: 'texto' },
          { clave: 'particion', titulo: 'RMSE partición', tituloLargo: 'RMSE con una sola partición', decimales: 2, mejor: 'menor' },
          { clave: 'movil', titulo: 'RMSE origen móvil', tituloLargo: 'RMSE por origen móvil', decimales: 2, mejor: 'menor' },
          { clave: 'mase', titulo: 'MASE móvil', decimales: 3, mejor: 'menor' },
          { clave: 'cob95', titulo: 'Cob. 95 %', decimales: 1, sufijo: ' %', mejor: 'cerca', objetivo: 95 },
          // La cobertura sola casi no distingue nada aquí —cinco de los siete
          // métodos cubren el 100 %—, y esa es justamente la razón de ser del Módulo 9.
          { clave: 'winkler95', titulo: 'Winkler 95 %', decimales: 2, mejor: 'menor' }
        ],
        filas: CASOS.nilo.tabla.map(f => ({
          metodo: f.metodo,
          particion: P[f.id] ? P[f.id].rmse : null,
          movil: f.rmse, mase: f.mase, cob95: f.cob95, winkler95: f.winkler95
        })),
        formato: fmt,
        inicial: 'particion',
        destacada: 'Deriva',
        pie: 'La <strong>deriva</strong> es primera con una partición y última con treinta y seis. ' +
          'Es el mismo código, los mismos datos y dos veredictos opuestos.'
      };
    };

    // ================================================================
    // Autoevaluación
    // ================================================================
    AUTOEVALUACIONES['cap6'] = [
      {
        tipo: 'opcion',
        modulo: 1,
        pregunta: 'Un informe dice: «el modelo pronostica con un RMSE de $10.16$ pasajeros», y ese número viene de <code>accuracy(fit)</code> sobre el modelo ajustado con toda la serie. ¿Qué hay que responder?',
        pista: 'Pregúntate qué datos vio el modelo cuando produjo las predicciones que entran en ese número.',
        opciones: [
          {
            texto: 'Que el RMSE no es la métrica adecuada y habría que usar MASE.',
            correcta: false,
            retro: 'Cambiar de métrica no arregla nada: el MASE de esos mismos residuales es $0.2297$ y es igual de engañoso. El problema no es qué se mide sino <em>sobre qué datos</em> se mide.'
          },
          {
            texto: 'Que falta indicar el horizonte al que se pronostica.',
            correcta: false,
            retro: 'Es una observación correcta y aparte —el error sí depende de $h$, y por eso el Módulo 7 insiste en declararlo—, pero aquí el problema es anterior: ese número no corresponde a ningún horizonte de pronóstico, son ajustes de un paso dentro de la muestra.'
          },
          {
            texto: 'Que ese número son residuales y no dice nada sobre pronóstico: evaluado fuera de muestra, el mismo modelo da $18.92$.',
            correcta: true,
            retro: '<code>accuracy()</code> con un solo argumento devuelve la fila <code>Training set</code>, calculada sobre datos que el modelo usó para estimarse. La razón entre los dos números es $1.86$ en este caso, y depende del tramo: en los once orígenes medidos va de $0.85$ a $4.07$.'
          },
          {
            texto: 'Que hay que comprobar antes que los residuales pasen Ljung–Box.',
            correcta: false,
            retro: 'También es buena práctica, y de hecho este modelo la pasa. Pero un modelo puede tener residuales perfectamente blancos y pronosticar mal: el diagnóstico y la evaluación responden preguntas distintas (tabla del Módulo 1).'
          }
        ]
      },
      {
        tipo: 'numerica',
        modulo: 5,
        unidad: '',
        pregunta: 'Una serie mensual tiene, en su conjunto de entrenamiento, un MAE del naïve estacional de $Q = 25$. Un modelo comete un MAE de $20$ sobre el conjunto de prueba. ¿Cuánto vale su MASE?',
        pista: 'El MASE es el MAE del método dividido por la escala $Q$, que se calcula sobre el entrenamiento y no sobre la prueba.',
        respuesta: 0.8,
        tolerancia: 0.01,
        retroAcierto: '$20/25 = 0.8$. Al ser menor que $1$, el modelo comete menos error pronosticando que el naïve estacional prediciendo un paso dentro del entrenamiento. Es la única de las métricas del capítulo cuyo valor se puede leer sin saber nada de las unidades de la serie.',
        retroFallo: 'El MASE es $\\text{MAE}/Q = 20/25 = 0.8$. Cuidado con invertir la división: $25/20 = 1.25$ diría lo contrario. Y cuidado también con calcular $Q$ sobre el conjunto de prueba, que es el error que hace que el MASE deje de ser comparable entre particiones.'
      },
      {
        tipo: 'multiple',
        modulo: 4,
        pregunta: 'Sobre los log-retornos de la TRM, el MAPE de un pronóstico da $1093\\,\\%$ y su MASE $0.6062$. ¿Cuáles de estas afirmaciones son ciertas?',
        pista: 'Mira qué hay en el denominador de cada métrica y qué le pasa a ese denominador en una serie de retornos.',
        opciones: [
          {
            texto: 'Bastaría con quitar los meses cercanos a cero para que el MAPE fuera válido.',
            correcta: false,
            retro: 'No: eso es elegir qué observaciones entran en la evaluación según su valor, que sesga la métrica y la vuelve incomparable. Además hay $6$ meses con $|{\\cdot}| < 0.1\\,\\%$ en esta serie, y el problema reaparecería con cualquier corte.'
          },
          {
            texto: 'El $1093\\,\\%$ no mide la calidad del pronóstico sino la cercanía de la serie al cero.',
            correcta: true,
            retro: 'Sí. Un solo mes con retorno $-0.0029\\,\\%$ aporta un error porcentual de $16\\,092\\,\\%$; la mediana de los $|p_i|$ es $116.73\\,\\%$, diez veces menor que la media.'
          },
          {
            texto: 'El sMAPE resolvería el problema porque su denominador es simétrico.',
            correcta: false,
            retro: 'No lo resuelve. Sobre estos mismos datos el sMAPE da $168.30\\,\\%$: un número más cómodo pero igual de arbitrario, porque su denominador $|y|+|\\hat y|$ también se acerca a cero.'
          },
          {
            texto: 'El MASE $< 1$ indica menos error que el de su escala: el naïve a un paso dentro del entrenamiento.',
            correcta: true,
            retro: 'Es la lectura exacta, y la conclusión útil: la misma predicción que el MAPE declara catastrófica comete menos error que esa escala. Aquí, además, también le gana al naïve fuera de muestra (MAE $2.17$ frente a $5.48$), pero eso lo dice la comparación directa, no el MASE solo: el Módulo 10 muestra un caso en que la escala no es la frontera.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 6,
        pregunta: 'Un compañero aplica validación cruzada de $5$ pliegues aleatorios a una regresión sobre los rezagos $1$ a $13$ de una serie, y obtiene un RMSE de $0.0476$. Sobre un bloque final intacto el error real es $0.0391$. ¿Qué se concluye?',
        pista: 'Compara la dirección del error: ¿el procedimiento prometió más o menos error del que hubo?',
        opciones: [
          {
            texto: 'Que la validación cruzada aleatoria siempre sobrestima el desempeño en series de tiempo, y aquí hay un error de cálculo.',
            correcta: false,
            retro: 'La afirmación «siempre» es la que este módulo desmiente midiendo. No hay error de cálculo: los cinco montajes del simulador se evalúan con el mismo código y cuatro de los cinco muestran optimismo; este no.'
          },
          {
            texto: 'Que el bloque final es demasiado pequeño para concluir nada.',
            correcta: false,
            retro: 'Son $24$ observaciones, pocas para una estimación precisa, pero el fenómeno que se está comparando es de otro orden: en el montaje del polinomio la diferencia es de $0.1351$ frente a $12.8984$, un factor de $95$ que ningún tamaño de muestra razonable explicaría.'
          },
          {
            texto: 'Que hay que usar <code>TimeSeriesSplit</code> de sklearn, que sí respeta el orden.',
            correcta: false,
            retro: 'Respeta el orden, sí: el entrenamiento crece y cada bloque de prueba es contiguo, posterior y de tamaño fijo. Pero la pregunta no es qué herramienta usar, sino qué dicen estos números: aquí el $k$-fold aleatorio no prometió de más, y cambiar de herramienta no lo explica.'
          },
          {
            texto: 'Que en este montaje concreto el $k$-fold aleatorio no sobrestimó el desempeño: se quedó corto, que es el lado seguro.',
            correcta: true,
            retro: 'Es la parte del eslogan que conviene matizar. Con rezagos como predictores, el modelo pronostica desde el nivel reciente y lo sigue cuando el bloque final sube: el $k$-fold se queda corto y el origen móvil promete de más solo un $13.6\\,\\%$. El optimismo grande aparece cuando el modelo solo sabe <em>interpolar</em> y el bloque final pide extrapolar: con un polinomio de grado $8$ el $k$-fold promete de más un $99\\,\\%$, y el origen móvil de un paso, un $98\\,\\%$. No es el reparto al azar lo que engaña, es extrapolar.'
          }
        ]
      },
      {
        tipo: 'numerica',
        modulo: 7,
        unidad: 'orígenes',
        pregunta: 'Una serie mensual tiene $n = 144$ observaciones. Se evalúa por origen móvil con ventana expansiva, primer origen $T_0 = 72$ y horizonte $h = 12$, exigiendo que todos los orígenes tengan los $12$ horizontes completos. ¿Cuántos orígenes salen?',
        pista: 'El último origen válido es aquel al que todavía le quedan $h$ observaciones por delante.',
        respuesta: 61,
        tolerancia: 0.5,
        retroAcierto: 'Los orígenes van de $T_0 = 72$ a $n - h = 132$, es decir $132 - 72 + 1 = 61$, y producen $61 \\times 12 = 732$ errores de pronóstico frente a los $24$ de una partición única.',
        retroFallo: 'Los orígenes van de $T_0$ a $n - h$, ambos incluidos: $132 - 72 + 1 = 61$. Si te salió $60$, probablemente olvidaste incluir uno de los extremos —es el mismo desfase por el que <code>tsCV</code> con <code>initial = 72</code> empieza en el origen $73$ y con <code>window = 72</code> empieza en el $72$—.'
      },
      {
        tipo: 'grafico',
        modulo: 9,
        pregunta: 'El gráfico muestra la cobertura empírica del intervalo del naïve estacional en los doce horizontes, con el nivel nominal del $80\\,\\%$ marcado. Sabiendo que al $95\\,\\%$ ese mismo método cubre un correcto $93.4\\,\\%$, ¿cuál es el diagnóstico?',
        pista: 'Un intervalo demasiado estrecho fallaría en los dos niveles. Piensa qué otra cosa puede desplazar sistemáticamente el intervalo respecto del valor observado.',
        opciones: [
          {
            texto: 'El intervalo es demasiado estrecho y hay que ensancharlo.',
            correcta: false,
            retro: 'Si fuera demasiado estrecho fallaría también al $95\\,\\%$, y ahí cubre $93.4\\,\\%$, prácticamente lo prometido. El problema no es el ancho sino dónde está el centro.'
          },
          {
            texto: 'El pronóstico está <strong>sesgado</strong>: su centro está desplazado más de una $\\sigma$ del intervalo, así que la banda estrecha se queda del lado equivocado y la ancha todavía alcanza.',
            correcta: true,
            retro: 'El sesgo medio del naïve estacional en estos orígenes es $+38.68$, frente a un RMSE de $42.55$ (una razón de $0.909$: casi todo su error es sesgo) y a una $\\sigma$ media de su intervalo de $31.84$: el centro está a $1.22\\sigma$. La banda de $\\pm 1.28\\sigma$ no llega y la de $\\pm 1.96\\sigma$ sí. Comprobar solo el $95\\,\\%$ habría dado el intervalo por bueno.'
          },
          {
            texto: 'Los residuales no son normales y por eso los cuantiles están mal.',
            correcta: false,
            retro: 'La no normalidad afectaría sobre todo a los niveles <em>altos</em>, que son los que dependen de las colas, y aquí el $95\\,\\%$ es el que funciona. Además el patrón es plano en los doce horizontes, lo que apunta a un desplazamiento constante y no a la forma de la distribución.'
          },
          {
            texto: 'Con $61$ orígenes solapados la cobertura no se puede estimar.',
            correcta: false,
            retro: 'El solape afecta a la <em>precisión</em> de la estimación, no la invalida. Una cobertura del $46\\,\\%$ frente a un $80\\,\\%$ nominal, sostenida en los doce horizontes, no se explica por el solape.'
          }
        ],
        // Lo que dibuja el gráfico, para quien no lo ve: las mismas cifras que
        // se ven, sin el diagnóstico (que es la pregunta).
        descripcionGrafico: (() => {
          const s = INTER.metodos.find(m => m.id === 'snaive');
          const [a, b] = rangoDe(s.cob80_h);
          return `Cobertura empírica del intervalo del ${INTER.nominal80} % del naïve estacional en los horizontes ` +
            `1 a ${H6}: entre ${fmt(a, 1)} y ${fmt(b, 1)} %, frente al nivel nominal del ${INTER.nominal80} %, ` +
            'dibujado como recta discontinua gris.';
        })(),
        alto: 290,
        dibujar: function (canvas) {
          const snaive = INTER.metodos.find(m => m.id === 'snaive');
          return ejeY(crearGraficoLinea(canvas, HORIZONTES, [
            {
              label: `Nivel nominal (${INTER.nominal80} %)`, data: Array(H6).fill(INTER.nominal80),
              borderColor: COLORES_GRAFICO.gris, borderWidth: 1.6,
              borderDash: [6, 4], pointRadius: 0
            },
            {
              label: 'Naïve estacional', data: snaive.cob80_h,
              borderColor: colorDe('snaive'), backgroundColor: colorDe('snaive'), borderWidth: 2.4, pointRadius: 3
            }
          ], {
            plugins: { legend: { display: true } },
            tituloX: TITULO_H, tituloY: 'Cobertura empírica (%)'
          }), { min: 0, max: 100 });
        }
      },
      {
        tipo: 'opcion',
        modulo: 8,
        pregunta: 'En la tabla de backtesting, el SARIMA tiene un RMSE de $18.92$ y <code>auto.arima</code> de $20.63$. La prueba de Diebold–Mariano entre los dos da $p = 0.9662$, $0.4245$ y $0.2744$ en $h = 1, 6$ y $12$, y el SARIMA gana solo en el $45.9\\,\\%$ de los orígenes. ¿Qué se reporta?',
        pista: 'Fíjate en los tres $p$-valores y en cuántos orígenes los dos métodos hacen el mismo pronóstico.',
        opciones: [
          {
            // Los segundos se leen de los datos: cambian cada vez que corre el generador.
            texto: `Que los dos son indistinguibles, y entonces se elige por otro criterio: aquí, que uno tarda $${fmt(porId(BT.tabla, 'sarima').segundos, 2)}$ s y el otro $${fmt(porId(BT.tabla, 'auto').segundos, 2)}$.`,
            correcta: true,
            // La diferencia se calcula de los datos, como la tabla del Módulo 8.
            // Las tres cuentas (gana, pierde, empata) se leen de los datos, como en el simulador del Módulo 8:
            // el RMSE de los doce horizontes de cada origen, con la misma regla estricta.
            retro: (() => {
              const rA = porId(BT.tabla, 'sarima').rmse_origenes, rB = porId(BT.tabla, 'auto').rmse_origenes;
              const gana = rA.filter((v, i) => v < rB[i]).length, pierde = rA.filter((v, i) => v > rB[i]).length;
              const empata = rA.length - gana - pierde;
              return 'La diferencia de $' + fmt(porId(BT.tabla, 'auto').rmse - porId(BT.tabla, 'sarima').rmse, 2) +
                '$ en el RMSE agregado no se distingue del ruido: el SARIMA gana en $' + gana + '$ orígenes, <code>auto.arima</code> en $' +
                pierde + '$, y en los $' + empata + '$ restantes los dos hacen el mismo pronóstico. Cuando dos métodos empatan ' +
                'estadísticamente, deciden el costo, la simplicidad y la interpretabilidad.';
            })()
          },
          {
            texto: 'Que el SARIMA es mejor, porque su RMSE es menor sobre los mismos 61 orígenes.',
            correcta: false,
            retro: 'Es lo que dice el agregado y es justo lo que el contraste desmiente. Con errores tan correlacionados entre métodos —los dos se equivocan en los mismos tramos difíciles— una diferencia de RMSE puede venir de unos pocos orígenes.'
          },
          {
            texto: 'Que hay que aumentar el número de orígenes hasta que el $p$-valor baje de $0.05$.',
            correcta: false,
            retro: 'Eso es buscar la significancia hasta encontrarla, y sobre esta serie ni siquiera es posible: los $61$ orígenes son todos los que caben con $T_0 = 72$ y $h = 12$. Un $p$ alto es un resultado, no un problema que arreglar.'
          },
          {
            texto: 'Que el contraste no es aplicable porque los orígenes se solapan.',
            correcta: false,
            retro: 'Diebold–Mariano está diseñado precisamente para errores autocorrelacionados: por eso lleva el argumento $h$ y la corrección de Harvey–Leybourne–Newbold. Lo que sí hay que vigilar es que el estimador de varianza por defecto no salga negativo.'
          }
        ]
      },
      {
        tipo: 'opcion',
        modulo: 10,
        pregunta: 'Sobre el Nilo, la partición única de 1951–1970 ordena deriva $(122.28) <$ naïve $(123.06) <$ ARIMA$(1,1,1)$ $(125.05)$; con $36$ orígenes, entre esos mismos métodos y la media, el orden es ARIMA $(121.37) <$ media $(132.51) <$ naïve $(157.69) <$ deriva $(161.27)$. ¿Qué explica la inversión?',
        pista: 'Piensa cuántos números independientes hay detrás de cada una de las dos evaluaciones, y qué tramo concreto de la serie cubre la primera.',
        opciones: [
          {
            texto: 'Que el horizonte cambia de $20$ a $5$, y la deriva empeora con horizontes cortos.',
            correcta: false,
            retro: 'El horizonte sí cambia y sí influye, pero en la dirección contraria: extrapolar una tendencia se vuelve <em>más</em> arriesgado cuanto más lejos se mira, no menos. Si el horizonte fuera la explicación, la deriva debería salir mejor con $h = 5$.'
          },
          {
            texto: 'Que el ARIMA$(1,1,1)$ está sobreajustado y por eso gana en la evaluación con más datos.',
            correcta: false,
            retro: 'Un modelo sobreajustado gana <em>dentro</em> de la muestra y pierde fuera; aquí pasa lo contrario. Además el origen móvil reajusta el modelo en cada origen, así que un sobreajuste se penalizaría, no se premiaría.'
          },
          {
            texto: 'Que la partición mide el comportamiento en <em>un</em> tramo de veinte años, donde los métodos quedan demasiado cerca para que su orden signifique algo.',
            correcta: true,
            retro: 'Con $20$ observaciones de un solo tramo, qué tramo toque pesa más que la diferencia entre métodos: en 1951–1970 la deriva le gana al naïve por un $' + fmt(CASOS.nilo.particion_deriva_frente_naive_pct, 2) + '\\,\\%$, una diferencia que no dice nada. Promediando sobre $36$ orígenes el azar del tramo se diluye y la deriva queda última: la caída del caudal fue un cambio de nivel, no una pendiente.'
          },
          {
            texto: 'Que hay un error en una de las dos evaluaciones, porque el mismo código no puede dar órdenes opuestos.',
            correcta: false,
            retro: 'Sí puede, y ese es el punto del módulo. Las dos evaluaciones están bien calculadas: responden preguntas distintas. La primera dice «qué pasó en 1951–1970» y la segunda «qué pasa en promedio», y solo la segunda sirve para elegir un método.'
          }
        ]
      }
    ];
