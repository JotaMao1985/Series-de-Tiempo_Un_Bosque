#!/usr/bin/env node
// Sonda: abre una página por HTTP (8766) en Chrome sin ventana (CDP 9280), a un ancho, carga un módulo y evalúa
// expresiones. Uso: ANCHO=375 MOD=5 URL=... node vR2_sonda.js 'expr1' 'expr2' ...
// Una expresión que empiece por «@png:nombre:selector» captura ese elemento en capturas/vR2/.
const fs = require('fs');
const path = require('path');
const { Chrome, espera } = require('../diag/chrome');
const URL = process.env.URL || 'http://127.0.0.1:8766/actual/capitulo-6-pronostico-evaluacion.html';
const ANCHO = Number(process.env.ANCHO || 1200);
(async () => {
  const c = await Chrome.lanzar(9280);
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable'); await c.enviar('Log.enable');
    const movil = ANCHO < 500;
    await c.enviar('Emulation.setDeviceMetricsOverride', { width: ANCHO, height: movil ? 812 : 1000, deviceScaleFactor: movil ? 2 : 1, mobile: movil });
    await c.enviar('Page.navigate', { url: URL + '#modulo-1' });
    await espera(600);
    await c.esperaHasta("typeof Chart !== 'undefined' && typeof loadModule === 'function' && typeof renderMathInElement === 'function'", 30000);
    await c.evalua('document.fonts.ready.then(() => 1)');
    await c.evalua('(() => { Chart.defaults.animation = false; const st = document.createElement("style"); st.textContent = "header.usta-header{position:static!important} #sidebarToggle,#scrollToTopBtn{visibility:hidden!important}"; document.head.appendChild(st); return 1; })()');
    if (process.env.MOD) { await c.evalua(`loadModule(${process.env.MOD}), 1`); await espera(1000); }
    for (const e of process.argv.slice(2)) {
      if (e.startsWith('@png:')) {
        const [, nombre, sel] = e.match(/^@png:([^:]+):(.*)$/);
        const rect = await c.evalua(`(() => { const el = document.querySelector(${JSON.stringify(sel)}); el.scrollIntoView({block:'start'}); const r = el.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; })()`);
        await espera(200);
        const r = await c.enviar('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: rect.x, y: rect.y, width: rect.w, height: rect.h, scale: 1 } });
        fs.writeFileSync(path.join(__dirname, '..', 'capturas', 'vR2', nombre), Buffer.from(r.data, 'base64'));
        console.log('captura', nombre);
        continue;
      }
      let v; try { v = await c.evalua(e); } catch (err) { v = 'ERROR ' + err.message; }
      console.log('> ' + e.slice(0, 160).replace(/\s+/g, ' ') + '\n' + JSON.stringify(v, null, 1));
      await espera(150);
    }
    if (c.eventos.length) console.log('eventos:', JSON.stringify(c.eventos));
  } finally { await c.cerrar(); }
})().catch(e => { console.error(e); process.exit(1); });
