#!/usr/bin/env node
// vB · Mide la tabla de ranking del Nilo (M10) a 1200 px: scrollWidth frente a clientWidth del marco
// y ancho de cada columna, en la página que se le pase. node vB_mide_tabla.js <url_pagina>
const { spawn } = require('child_process'); const fs = require('fs'), os = require('os'), path = require('path');
const perfil = fs.mkdtempSync(path.join(os.tmpdir(), 'vB-chrome-'));
const ch = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--remote-debugging-port=9280',
  `--user-data-dir=${perfil}`, '--window-size=1200,1000', 'about:blank'], { stdio: 'ignore' });
const espera = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  let v; for (let k = 0; k < 50; k++) { try { v = await (await fetch('http://127.0.0.1:9280/json/list')).json(); break; } catch { await espera(200); } }
  const ws = new WebSocket(v.find(t => t.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const P = new Map(); ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && P.has(d.id)) { P.get(d.id)(d.result); P.delete(d.id); } };
  const cdp = (method, params = {}) => new Promise(r => { const i = ++id; P.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await cdp('Emulation.setDeviceMetricsOverride', { width: 1200, height: 900, deviceScaleFactor: 1, mobile: false });
  await cdp('Page.navigate', { url: process.argv[2] }); await espera(4000);
  const r = await cdp('Runtime.evaluate', { returnByValue: true, awaitPromise: true, expression: `(async () => { loadModule(10); await new Promise(r => setTimeout(r, 1500));
    const t = document.querySelectorAll('#content-area table')[2]; const m = t.parentElement;
    return { marco: m.className, marcoClient: m.clientWidth, marcoScroll: m.scrollWidth, tablaScroll: t.scrollWidth, tablaOffset: t.offsetWidth,
      columnas: [...t.querySelector('tr').children].map(c => c.textContent.trim() + '=' + Math.round(c.getBoundingClientRect().width)),
      metodos: [...t.querySelectorAll('tbody tr')].map(f => f.children[1].textContent.trim()) }; })()` });
  console.log(process.argv[2], JSON.stringify(r.result.value));
  ws.close(); ch.kill(); await espera(1000); try { fs.rmSync(perfil, { recursive: true, force: true }); } catch {}
})();
