#!/usr/bin/env node
// Detalle de vR2_redimensiona.out: en fuga-cv (M6) y tres-casos (M10), al pasar de 1200 a 375 px SIN recargar,
// ¿los nombres del eje x se reajustan (cortos o girados) o se montan? Mide el hueco mínimo entre rótulos y captura.
// Uso: node vR2_redimensiona_nombres.js > vR2_redimensiona_nombres.out   (HTTP 8766, CDP 9280)
const fs = require('fs'), path = require('path');
const { Chrome, espera } = require('../diag/chrome');
const URL = 'http://127.0.0.1:8766/actual/capitulo-6-pronostico-evaluacion.html';
const MEDIR = sim => `(() => { const cv = document.querySelector('[data-simulador="${sim}"] canvas'); const ch = Chart.getChart(cv); const s = ch.scales.x;
  const items = s.getLabelItems(); const ctx = ch.ctx;
  const cajas = items.map(it => { ctx.save(); ctx.font = it.font.string; const ls = Array.isArray(it.label) ? it.label : [String(it.label)];
    const w = Math.max(...ls.map(t => ctx.measureText(t).width)); ctx.restore(); const x = it.options.translation[0];
    return [x - w / 2, x + w / 2, ls.join('/')]; }).sort((a, b) => a[0] - b[0]);
  let g = Infinity, peor = ''; for (let i = 1; i < cajas.length; i++) { const d = cajas[i][0] - cajas[i - 1][1]; if (d < g) { g = d; peor = cajas[i - 1][2] + ' | ' + cajas[i][2]; } }
  return { anchoLienzo: Math.round(ch.width), rot: Math.round(s.labelRotation), maxRot: ch.options.scales.x.ticks.maxRotation,
    rotulos: cajas.map(c => c[2]), huecoMin: Math.round(g * 10) / 10, peor }; })()`;
(async () => {
  const c = await Chrome.lanzar(9280);
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable');
    const pon = async (w, movil) => { await c.enviar('Emulation.setDeviceMetricsOverride', { width: w, height: 900, deviceScaleFactor: movil ? 2 : 1, mobile: !!movil }); await espera(1000); };
    for (const [n, sim] of [[6, 'fuga-cv'], [10, 'tres-casos'], [5, 'cambio-escala']]) {
      for (const movil of [false, true]) {
        await pon(1200, false);
        await c.enviar('Page.navigate', { url: URL + '#modulo-1' }); await espera(600);
        await c.esperaHasta("typeof Chart !== 'undefined' && typeof loadModule === 'function' && typeof renderMathInElement === 'function'", 30000);
        await c.evalua('document.fonts.ready.then(() => 1)');
        await c.evalua(`loadModule(${n}), 1`); await espera(900);
        const a = await c.evalua(MEDIR(sim));
        await pon(375, movil);
        const b = await c.evalua(MEDIR(sim));
        console.log(`${sim} (${movil ? 'teléfono emulado' : 'ventana de 375 px'}): 1200 → ${JSON.stringify(a)}\n   → 375 sin recargar ${JSON.stringify(b)}`);
        if (!movil) {
          const r = await c.evalua(`(() => { const el = document.querySelector('[data-simulador="${sim}"] .grafico-wrapper'); el.scrollIntoView({block:'center'}); const q = el.getBoundingClientRect(); return { x: q.left + scrollX, y: q.top + scrollY, w: q.width, h: q.height }; })()`);
          await espera(200);
          const im = await c.enviar('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: r.x, y: r.y, width: r.w, height: r.h, scale: 1 } });
          fs.writeFileSync(path.join(__dirname, '..', 'capturas', 'vR2', `${sim}-redimensionado-375.png`), Buffer.from(im.data, 'base64'));
        }
      }
    }
  } finally { await c.cerrar(); }
})().catch(e => { console.error(e); process.exit(1); });
