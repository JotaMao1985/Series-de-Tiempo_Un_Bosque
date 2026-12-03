#!/usr/bin/env node
// Retiro del calendario 2026-II de la portada (2026-12-03): la portada por HTTP a 1200 y 375 px.
// Mide errores de consola, desbordamiento horizontal, restos del calendario y cifras de la portada; captura.
// Uso: node diagnostico/cap6/comprobaciones/portada_sin_calendario.js
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const { Chrome, espera } = require('../diag/chrome');
const RAIZ = path.resolve(__dirname, '..', '..', '..');
const OUT = path.resolve(__dirname, '..', 'capturas', 'portada');
const PH = 8765, PC = 9278, URL = `http://127.0.0.1:${PH}/index.html`;
(async () => {
  const srv = spawn('python3', ['-m', 'http.server', String(PH), '--bind', '127.0.0.1', '--directory', path.join(RAIZ, 'Htmls_Series')], { stdio: 'ignore' });
  await espera(1200);
  const c = await Chrome.lanzar(PC); let fallos = 0;
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable'); await c.enviar('Log.enable');
    for (const [w, h, mob] of [[1200, 900, false], [375, 812, true]]) {
      await c.enviar('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: mob });
      await c.enviar('Page.navigate', { url: URL }); await espera(2500);
      const r = await c.evalua(`(() => ({ ancho: document.documentElement.scrollWidth, vista: innerWidth,
        calendario: !!document.querySelector('#calendario-proyecto, .calendario, .hito'),
        primera: (document.querySelector('main h2, .max-w-7xl h2') || {}).textContent,
        alto: document.documentElement.scrollHeight }))()`);
      console.log(`${w}px: ancho ${r.ancho}/${r.vista} · calendario ${r.calendario} · primer h2 «${(r.primera || '').trim()}» · alto ${r.alto}`);
      if (r.ancho > r.vista || r.calendario) fallos++;
      const s = await c.enviar('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: w, height: Math.min(r.alto, 2400), scale: 1 }, captureBeyondViewport: true });
      fs.writeFileSync(path.join(OUT, `portada-${w}.png`), Buffer.from(s.data, 'base64'));
    }
    const ev = c.eventos.filter(e => !/favicon/.test(e.txt));
    console.log(ev.length ? ev.map(e => e.txt).join('\n') : 'sin errores ni avisos de consola');
    if (ev.length) fallos++;
    console.log(fallos ? 'HAY COSAS QUE REVISAR' : 'TODO EN ORDEN');
  } finally { await c.cerrar(); srv.kill(); }
  process.exit(fallos ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
