#!/usr/bin/env node
// Caps. 2–5: ¿los gráficos se ven igual con el armazón nuevo (escalaEstricta) que en HEAD? Sirve las dos versiones
// por HTTP (8766: /actual/ = el árbol, /head/Htmls_Series/ = git archive HEAD) y, módulo a módulo, mide cada lienzo
// de Chart.js en su estado inicial (tipo, escalas, marcas, área, conjuntos). Imprime las diferencias.
// Uso: node vR2_caps.js > vR2_caps.out   (Chrome sin ventana, CDP 9280)
const { Chrome, espera } = require('../diag/chrome');
const CAPS = ['capitulo-2-estacionariedad-acf-pacf', 'capitulo-3-modelos-ar-ma-arma', 'capitulo-4-modelos-arima', 'capitulo-5-sarima'];
const BASES = { actual: 'http://127.0.0.1:8766/actual/', head: 'http://127.0.0.1:8766/head/Htmls_Series/' };
const MEDIR = `(() => [...mainContent.querySelectorAll('canvas')].map((cv, i) => { const ch = Chart.getChart(cv);
  if (!ch) return { i, sin: true };
  const r = x => Math.round(x * 100) / 100;
  return { i, sim: cv.closest('[data-simulador]')?.dataset.simulador || null, tipo: ch.config.type,
    area: [r(ch.chartArea.width), r(ch.chartArea.height)],
    escalas: Object.values(ch.scales).map(s => ({ id: s.id, type: s.type, min: r(s.min), max: r(s.max),
      ticks: s.ticks.map(t => t.label).map(l => Array.isArray(l) ? l.join('/') : String(l)) })),
    ds: ch.data.datasets.map(d => [d.label, (d.data || []).length, d.type || ch.config.type]),
    sugeridos: ch.options.scales && ch.options.scales.y ? [ch.options.scales.y.suggestedMin, ch.options.scales.y.suggestedMax, ch.options.scales.y.min, ch.options.scales.y.max] : null };
}))()`;
(async () => {
  const c = await Chrome.lanzar(9280);
  let difs = 0, lienzos = 0, barras = 0;
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable');
    for (const ancho of [1200, 375]) {
      const movil = ancho < 500;
      await c.enviar('Emulation.setDeviceMetricsOverride', { width: ancho, height: movil ? 812 : 1000, deviceScaleFactor: movil ? 2 : 1, mobile: movil });
      for (const cap of CAPS) {
        const res = {};
        for (const [k, base] of Object.entries(BASES)) {
          await c.enviar('Page.navigate', { url: base + cap + '.html#modulo-1' });
          await espera(800);
          await c.esperaHasta("typeof Chart !== 'undefined' && typeof loadModule === 'function' && typeof renderMathInElement === 'function' && typeof courseData !== 'undefined'", 30000);
          await c.evalua('document.fonts.ready.then(() => 1)');
          await c.evalua('(() => { Chart.defaults.animation = false; return 1; })()');
          const n = await c.evalua(`document.querySelectorAll('template[id^="module-"]').length`);
          res[k] = {};
          for (let m = 1; m <= n; m++) {
            await c.evalua(`loadModule(${m}), 1`); await espera(700);
            res[k][m] = await c.evalua(MEDIR);
          }
        }
        for (const m of Object.keys(res.head)) {
          const a = res.actual[m] || [], h = res.head[m] || [];
          lienzos += h.length; barras += h.filter(x => x.tipo === 'bar').length;
          if (a.length !== h.length) { difs++; console.log(`${ancho} ${cap} M${m}: ${h.length} lienzos en HEAD, ${a.length} ahora`); continue; }
          h.forEach((x, i) => {
            const y = a[i];
            if (JSON.stringify(x) !== JSON.stringify(y)) {
              difs++;
              console.log(`${ancho} ${cap} M${m} lienzo ${i} (${x.sim || '-'}, ${x.tipo}) DIFIERE:\n  HEAD  ${JSON.stringify(x)}\n  ahora ${JSON.stringify(y)}`);
            }
          });
        }
        console.log(`${ancho} ${cap}: ${Object.keys(res.head).length} módulos, ${Object.values(res.head).flat().length} lienzos (${Object.values(res.head).flat().filter(x => x.tipo === 'bar').length} de barras) comparados`);
      }
    }
    console.log(`\nTOTAL: ${lienzos} lienzos (${barras} de barras) comparados en estado inicial a 1200 y 375 px; ${difs} diferencias`);
    if (c.eventos.length) console.log('eventos:', JSON.stringify(c.eventos.filter(e => !/favicon/.test(e.txt))));
  } finally { await c.cerrar(); }
})().catch(e => { console.error(e); process.exit(1); });
