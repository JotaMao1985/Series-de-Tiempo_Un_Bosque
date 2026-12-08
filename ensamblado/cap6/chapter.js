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
        ariaLienzo(canvas, `Miles de pasajeros por mes de ${ANIM.fechas[0]} a ${ANIM.fechas[n - 1]}, con el origen ` +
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
          `${fmt(lo, 0)} a ${fmt(hi, 0)} miles de pasajeros) y el pronóstico de ` +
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
          tituloX: TITULO_H, tituloY: 'Error (miles de pasajeros)', min: -tope, max: tope, escalaEstricta: true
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
            { etiqueta: 'Bloque final a 1–24 meses (el error real)', valores: M.map(m => m.rmse_bloque_final), color: COLORES_GRAFICO.primario }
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
        ariaLienzo(canvas, `Miles de pasajeros por mes de ${ANIM.fechas[ini]} a ${ANIM.fechas[fin - 1]}, con el origen ` +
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
          tituloX: 'Origen', tituloY: 'dᵢ (miles de pasajeros)²', min: -tope, max: tope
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
            retro: 'Reajustar con todos los datos y dibujar el abanico es correcto. Queda medir la cobertura del intervalo a los dos niveles (Módulo 9), y el paso no introduce ninguna cifra engañosa propia, aunque hereda el orden del Paso 3: si ese se corrige, este se reajusta con el orden corregido.'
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
          '<em>cobertura</em> queda quinto, aunque a ese nivel los cinco primeros están muy juntos (se explica abajo), y ' +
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
