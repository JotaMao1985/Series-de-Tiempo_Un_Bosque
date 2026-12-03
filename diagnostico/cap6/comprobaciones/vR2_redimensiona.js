#!/usr/bin/env node
// ¿Se reajustan los marcos, la leyenda y los nombres de los ejes al cambiar el ancho SIN recargar (girar el teléfono,
// cerrar la barra lateral)? Abre cada módulo a 1200, pasa a 375 y vuelve a 1200, y mide cada lienzo en los tres
// momentos. Uso: node vR2_redimensiona.js > vR2_redimensiona.out   (HTTP 8766, CDP 9280)
const { Chrome, espera } = require('../diag/chrome');
const URL = 'http://127.0.0.1:8766/actual/capitulo-6-pronostico-evaluacion.html';
const MEDIR = `[...mainContent.querySelectorAll('[data-simulador] canvas')].map(cv => { const ch = Chart.getChart(cv);
  const x = ch.scales.x; return { sim: cv.closest('[data-simulador]').dataset.simulador, marco: Math.round(cv.parentNode.getBoundingClientRect().height),
  area: Math.round(ch.chartArea.height), ancho: Math.round(ch.width), leyendaFuente: ch.options.plugins.legend.labels.font && ch.options.plugins.legend.labels.font.size,
  rot: Math.round(x.labelRotation || 0), rotulos: x.getLabelItems().map(i => Array.isArray(i.label) ? i.label.join('/') : String(i.label)).join(' | ') }; })`;
(async () => {
  const c = await Chrome.lanzar(9280);
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable'); await c.enviar('Log.enable');
    const pon = async w => { await c.enviar('Emulation.setDeviceMetricsOverride', { width: w, height: 900, deviceScaleFactor: 1, mobile: false }); await espera(900); };
    await pon(1200);
    await c.enviar('Page.navigate', { url: URL + '#modulo-1' });
    await espera(600);
    await c.esperaHasta("typeof Chart !== 'undefined' && typeof loadModule === 'function' && typeof renderMathInElement === 'function'", 30000);
    await c.evalua('document.fonts.ready.then(() => 1)');
    for (const n of [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) {
      await pon(1200);
      await c.evalua(`loadModule(${n}), 1`); await espera(900);
      const a = await c.evalua(MEDIR); await pon(375); const b = await c.evalua(MEDIR); await pon(1200); const d = await c.evalua(MEDIR);
      a.forEach((x, i) => {
        const y = b[i], z = d[i];
        console.log(`M${n} ${x.sim}\n  1200: marco ${x.marco} área ${x.area} leyenda ${x.leyendaFuente} rot ${x.rot} [${x.rotulos}]` +
          `\n  →375: marco ${y.marco} área ${y.area} leyenda ${y.leyendaFuente} rot ${y.rot} [${y.rotulos}]` +
          `\n  →1200: marco ${z.marco} área ${z.area} leyenda ${z.leyendaFuente} rot ${z.rot} [${z.rotulos}]` +
          (JSON.stringify(x) === JSON.stringify(z) ? '   (vuelve igual)' : '   ** NO VUELVE IGUAL **'));
      });
    }
    console.log('eventos:', JSON.stringify(c.eventos.filter(e => !/favicon/.test(e.txt))));
  } finally { await c.cerrar(); }
})().catch(e => { console.error(e); process.exit(1); });
