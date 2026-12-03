#!/usr/bin/env node
// R2 del cap. 6 · comprobación rápida mientras se edita: los 12 módulos en su estado inicial a 1200, 800 y 375 px;
// por lienzo, área de dibujo, líneas de la leyenda, rótulos del eje x, eje y y aria-label; errores de consola.
// Uso: node diagnostico/cap6/comprobaciones/r2_rapido.js <URL del capítulo>
const { Chrome, espera } = require('../diag/chrome');
const URL = process.argv[2];
(async () => {
  const c = await Chrome.lanzar(9278);
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable'); await c.enviar('Log.enable');
    for (const [w, h, dsf, mob] of [[1200, 1000, 1, false], [800, 1000, 1, false], [375, 812, 2, true]]) {
      await c.enviar('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: dsf, mobile: mob });
      await c.enviar('Page.navigate', { url: URL + '#modulo-1' });
      await espera(600);
      await c.esperaHasta("typeof courseData !== 'undefined' && typeof Chart !== 'undefined'", 30000);
      await c.evalua('document.fonts.ready.then(() => 1)');
      for (let n = 1; n <= 12; n++) {
        c.contexto = `${w} M${n}`;
        await c.evalua(`loadModule(${n}), 1`); await espera(1000);
        const r = await c.evalua(`[...mainContent.querySelectorAll('canvas')].map(cv => { const ch = Chart.getChart(cv); if (!ch) return { sin: true };
          const x = ch.scales.x, y = ch.scales.y; const lab = s => s.getLabelItems ? s.getLabelItems(ch.chartArea).map(i => Array.isArray(i.label) ? i.label.join('/') : String(i.label)).filter(Boolean) : [];
          return { sim: cv.closest('[data-simulador]')?.dataset.simulador || 'quiz', area: [Math.round(ch.chartArea.width), Math.round(ch.chartArea.height)],
            ley: ch.legend?.lineWidths?.length || 0, x: lab(x).join(','), rotX: Math.round(x.labelRotation || 0), y: [y.type, y.min, y.max].join(' ') + ' ' + lab(y).join(','),
            aria: cv.getAttribute('aria-label') }; })`);
        r.forEach(g => console.log(`${w} M${n} ${g.sin ? 'SIN GRAFICO' : `${g.sim.padEnd(20)} área ${g.area.join('x')} ley ${g.ley} rot ${g.rotX} | x: ${g.x.slice(0, 110)} | y: ${g.y.slice(0, 90)}\n      aria: ${g.aria.slice(0, 160)}`}`));
      }
    }
    console.log('consola:', JSON.stringify(c.eventos));
  } finally { await c.cerrar(); }
})().then(() => process.exit(0)).catch(e => { console.error(e); process.exit(1); });
