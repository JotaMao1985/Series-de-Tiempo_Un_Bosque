#!/usr/bin/env node
// vB · Revisión de lo que ve el estudiante en el cap. 6, por HTTP, con Chrome sin ventana (CDP).
// node vB_revisa_http.js <url_base> <carpeta_capturas>
// Por anchura (1200 y 375) y módulo (1-12): carga el módulo, abre derivaciones, pistas,
// soluciones y bloques de código; mide errores de consola, .katex-error, '$' sin renderizar,
// KaTeX dentro de <pre>, desborde horizontal y las tablas; fotografía el módulo y sus tablas.
const fs = require('fs'), path = require('path'), os = require('os');
const { spawn } = require('child_process');
const BASE = process.argv[2], DEST = process.argv[3];
const PAG = process.argv[4] || 'capitulo-6-pronostico-evaluacion.html';
const PUERTO = 9280;
fs.mkdirSync(DEST, { recursive: true });
const perfil = fs.mkdtempSync(path.join(os.tmpdir(), 'vB-chrome-'));
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  ['--headless=new', `--remote-debugging-port=${PUERTO}`, `--user-data-dir=${perfil}`,
   '--window-size=1200,1000', '--hide-scrollbars', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const espera = ms => new Promise(r => setTimeout(r, ms));
let ws, id = 0; const pend = new Map(); const eventos = [];
function cdp(method, params = {}) {
  return new Promise((res, rej) => { const i = ++id; pend.set(i, { res, rej });
    ws.send(JSON.stringify({ id: i, method, params })); });
}
async function evalua(expr) {
  const r = await cdp('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails).slice(0, 400));
  return r.result.value;
}
async function captura(nombre, clip) {
  const p = { format: 'png', captureBeyondViewport: true };
  if (clip) p.clip = { ...clip, scale: 1 };
  const r = await cdp('Page.captureScreenshot', p);
  fs.writeFileSync(path.join(DEST, nombre), Buffer.from(r.data, 'base64'));
}
const MIDE = (ancho) => `(() => {
  const main = document.getElementById('content-area') || document.querySelector('main');
  const ANCHO = ${ancho};
  const res = {};
  res.katexError = document.querySelectorAll('.katex-error').length;
  res.katexErrorTexto = [...document.querySelectorAll('.katex-error')].slice(0,5).map(e => e.textContent.slice(0,80));
  res.katexEnPre = document.querySelectorAll('pre .katex, code .katex').length;
  // '$' sin renderizar en texto visible fuera de pre/code/script/style/textarea
  const malos = []; const tw = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
  while (tw.nextNode()) { const n = tw.currentNode; const t = n.nodeValue;
    if (!t.includes('$') && !/\\\\(frac|hat|mathrm|text|sum|bar)/.test(t)) continue;
    let el = n.parentElement, fuera = false;
    while (el && el !== main) { if (/^(PRE|CODE|SCRIPT|STYLE|TEXTAREA)$/.test(el.tagName) || el.classList.contains('katex')) { fuera = true; break; } el = el.parentElement; }
    if (!fuera && n.parentElement.offsetParent !== null) malos.push(t.trim().slice(0, 100)); }
  res.dolarSinRender = malos.slice(0, 8); res.nDolarSinRender = malos.length;
  res.docScrollWidth = document.documentElement.scrollWidth;
  res.desborde = document.documentElement.scrollWidth > ANCHO;
  // Elementos que se salen del ancho fijado y no están dentro de un contenedor con scroll propio
  const sale = [];
  for (const el of main.querySelectorAll('*')) { const r = el.getBoundingClientRect();
    if (r.width === 0 || r.right <= ANCHO + 1) continue;
    let p = el.parentElement, recortado = false;
    while (p && p !== document.body) { const cs = getComputedStyle(p);
      if (/(auto|scroll|hidden)/.test(cs.overflowX)) { const pr = p.getBoundingClientRect(); if (pr.right <= ANCHO + 1) { recortado = true; break; } }
      p = p.parentElement; }
    if (!recortado) sale.push(el.tagName + '.' + (el.className && el.className.baseVal === undefined ? el.className : '') + ' right=' + Math.round(r.right)); }
  res.saleDelAncho = [...new Set(sale)].slice(0, 8); res.nSale = sale.length;
  // KaTeX en bloque más ancho que su caja sin scroll
  const kd = [...main.querySelectorAll('.katex-display')].filter(d => {
    const k = d.querySelector('.katex'); return k && k.scrollWidth > d.clientWidth + 1 && !/(auto|scroll)/.test(getComputedStyle(d).overflowX); });
  res.katexDisplayAncho = kd.length;
  res.katexDisplayDetalle = kd.map(d => { let p = d.parentElement, ov = '';
    while (p && p !== main) { const o = getComputedStyle(p).overflowX; if (o !== 'visible') { ov = p.tagName + '.' + p.className + ':' + o; break; } p = p.parentElement; }
    const k = d.querySelector('.katex'); const ann = d.querySelector('annotation');
    return (ann ? ann.textContent.slice(0, 70) : '') + ' | katex ' + k.scrollWidth + ' > caja ' + d.clientWidth + ' | contenedor ' + (ov || 'ninguno'); });
  res.tablas = [...main.querySelectorAll('table')].map((t, i) => {
    const r = t.getBoundingClientRect(); const cont = t.parentElement; const cr = cont.getBoundingClientRect();
    const filas = t.querySelectorAll('tr').length; const cols = Math.max(...[...t.querySelectorAll('tr')].map(f => f.children.length));
    const vacias = [...t.querySelectorAll('td')].filter(c => c.textContent.trim() === '').length;
    const conErr = t.querySelectorAll('.katex-error').length;
    const scrollable = t.scrollWidth > t.clientWidth + 1 || cont.scrollWidth > cont.clientWidth + 1;
    const ovx = getComputedStyle(t).overflowX + '/' + getComputedStyle(cont).overflowX;
    const cabecera = [...t.querySelectorAll('th')].map(h => h.textContent.trim()).join(' | ').slice(0, 160);
    return { i, filas, cols, vacias, conErr, ancho: Math.round(r.width), contAncho: Math.round(cr.width),
             scrollable, ovx, clase: t.className + ' / ' + cont.className, cabecera,
             x: r.left + scrollX, y: r.top + scrollY, w: Math.min(r.width, ANCHO), h: r.height };
  });
  res.altura = document.documentElement.scrollHeight;
  return res; })()`;
(async () => {
  let v; for (let k = 0; k < 50; k++) { try { v = await (await fetch(`http://127.0.0.1:${PUERTO}/json/list`)).json(); break; } catch { await espera(200); } }
  const pag = v.find(t => t.type === 'page');
  ws = new WebSocket(pag.webSocketDebuggerUrl);
  await new Promise(r => ws.onopen = r);
  ws.onmessage = m => { const d = JSON.parse(m.data);
    if (d.id && pend.has(d.id)) { const p = pend.get(d.id); pend.delete(d.id); d.error ? p.rej(new Error(JSON.stringify(d.error))) : p.res(d.result); }
    else if (d.method === 'Runtime.exceptionThrown') eventos.push('EXC ' + JSON.stringify(d.params.exceptionDetails).slice(0, 300));
    else if (d.method === 'Runtime.consoleAPICalled' && /error|warn/.test(d.params.type)) eventos.push(d.params.type + ' ' + d.params.args.map(a => a.value || a.description).join(' ').slice(0, 300));
    else if (d.method === 'Log.entryAdded' && /error|warning/.test(d.params.entry.level)) eventos.push('LOG ' + d.params.entry.level + ' ' + d.params.entry.text.slice(0, 200) + ' ' + (d.params.entry.url || ''));
  };
  await cdp('Runtime.enable'); await cdp('Log.enable'); await cdp('Page.enable');
  const informe = { base: BASE, anchos: {} };
  for (const ancho of [1200, 375]) {
    await cdp('Emulation.setDeviceMetricsOverride', { width: ancho, height: 900, deviceScaleFactor: 1, mobile: ancho < 768 });
    eventos.length = 0;
    await cdp('Page.navigate', { url: BASE + PAG });
    await espera(4000);
    const porMod = {};
    for (let m = 1; m <= 12; m++) {
      eventos.length = 0;
      await evalua(`(async () => { if (window.Chart) Chart.defaults.animation = false; loadModule(${m}); await new Promise(r => setTimeout(r, 1200)); })()`);
      // abrir todo: derivaciones, pistas, soluciones, bloques de código
      await evalua(`(async () => {
        document.querySelectorAll('.derivacion-boton[aria-expanded="false"], .ejercicio-boton[aria-expanded="false"]').forEach(b => b.click());
        document.querySelectorAll('.code-block-wrapper pre.collapsed').forEach(p => { p.classList.remove('collapsed'); p.classList.add('expanded'); });
        document.querySelectorAll('details').forEach(d => d.open = true);
        await new Promise(r => setTimeout(r, 900)); window.scrollTo({top: 0, behavior: 'instant'}); })()`);
      const r = await evalua(MIDE(ancho));
      r.eventos = [...eventos];
      porMod[m] = r;
      const pref = `w${ancho}_m${String(m).padStart(2, '0')}`;
      await captura(`${pref}.png`, { x: 0, y: 0, width: ancho, height: Math.min(r.altura, 16000) });
      if ([6, 8, 9, 10].includes(m)) for (const t of r.tablas.filter(t => t.w > 0))
        await captura(`${pref}_tabla${t.i}.png`, { x: Math.max(0, t.x - 4), y: Math.max(0, t.y - 4), width: Math.min(t.w + 8, ancho), height: t.h + 8 });
    }
    // La Q7 del quiz y los textos con tiempos, en el DOM ya renderizado
    const quiz = await evalua(`(() => { const out = {}; for (let m = 1; m <= 12; m++) { loadModule(m);
        const t = document.getElementById('content-area').innerText;
        const hits = t.split('\\n').filter(l => /segundos|veces más|\\bs y el otro|tarda/.test(l)).map(l => l.slice(0, 260));
        if (hits.length) out[m] = hits; } return out; })()`);
    informe.anchos[ancho] = { modulos: porMod, textosTiempo: quiz };
  }
  fs.writeFileSync(path.join(DEST, 'informe.json'), JSON.stringify(informe, null, 1));
  // Resumen a stdout
  for (const [a, d] of Object.entries(informe.anchos)) {
    console.log(`=== ancho ${a}`);
    for (const [m, r] of Object.entries(d.modulos)) {
      console.log(`M${m}: eventos=${r.eventos.length} katexError=${r.katexError} katexEnPre=${r.katexEnPre} dolarSinRender=${r.nDolarSinRender} ` +
        `docScrollWidth=${r.docScrollWidth} desborde=${r.desborde} sale=${r.nSale} katexDisplayAncho=${r.katexDisplayAncho} tablas=${r.tablas.length} altura=${r.altura}`);
      r.eventos.forEach(e => console.log('    ev:', e));
      r.katexErrorTexto.forEach(e => console.log('    katex-error:', e));
      (r.katexDisplayDetalle || []).forEach(e => console.log('    katex-ancho:', e));
      r.dolarSinRender.forEach(e => console.log('    $:', e));
      r.saleDelAncho.forEach(e => console.log('    sale:', e));
      if ([6, 8, 9, 10].includes(+m)) r.tablas.forEach(t => console.log(`    tabla${t.i}: ${t.filas}x${t.cols} vacías=${t.vacias} katexErr=${t.conErr} ancho=${t.ancho}/${t.contAncho} scroll=${t.scrollable} ovx=${t.ovx} clase=${t.clase} | ${t.cabecera}`));
    }
    console.log('  textos con tiempos:'); for (const [m, l] of Object.entries(d.textosTiempo)) l.forEach(x => console.log(`    M${m}: ${x}`));
  }
  ws.close(); chrome.kill(); await espera(1500);
  try { fs.rmSync(perfil, { recursive: true, force: true }); } catch (e) { console.log('(perfil temporal no borrado: ' + e.code + ')'); }
})().catch(e => { console.error('FALLO', e); chrome.kill(); process.exit(1); });
