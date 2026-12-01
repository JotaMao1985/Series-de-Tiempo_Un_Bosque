#!/usr/bin/env node
// Verificador B · R5 del capítulo 5 · por HTTP (servidor 8772, Chrome sin ventana en el CDP 9282).
// Adaptado de diagnostico/cap4/comprobaciones/v5B_recorrido_2.js.
// M11: los ejercicios 1-3 con sus paneles abiertos por sus botones y el quiz AUTOEVALUACIONES['cap5'] hecho en el
// navegador, a 1200 y 375 px: KaTeX, «$» sin componer, desbordamiento, consola; cuatro pasadas del quiz, valores
// límite de las dos numéricas y longitud visible de cada opción. M3 y M7: los enlaces al Excel, pedidos por HTTP.
// Capturas en diagnostico/cap5/capturas/v5B/.
// Uso: node diagnostico/cap5/comprobaciones/v5B_recorrido.js > diagnostico/cap5/comprobaciones/v5B_recorrido.out
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const { Chrome, espera } = require('../diag/chrome');

const RAIZ = path.resolve(__dirname, '..', '..', '..');
const OUT = path.resolve(__dirname, '..', 'capturas', 'v5B');
const PUERTO_HTTP = 8772, PUERTO_CDP = 9282;
const BASE = `http://127.0.0.1:${PUERTO_HTTP}/capitulo-5-sarima.html`;
// clave: índice 0-based de la correcta (lista en la múltiple; cadena en la numérica)
const CLAVE = [2, [0, 2], '75', 1, '2.135', 3, 0, 2, 1, 0, 3];
const MAL = [0, [0, 1], '78', 0, '2', 0, 1, 0, 0, 1, 0];
const MAL2 = [1, [2, 3], '67', 2, '2.247', 1, 2, 1, 2, 2, 1];
const LIMITES = {
  2: ['75', '75,0', '75.4', '74.6', '75.6', '74', '76', '78', '67', '80'],
  4: ['2.135', '2,135', '2.1354', '2.13542', '2.136', '2.134', '2.1336', '2.1369', '2.1335', '2.137', '2.133', '2.13', '2.14', '2.1', '2', '2.247', '1.936', '3.606']
};

const MEDIR = sel => `(() => {
  const zonas = [...document.querySelectorAll(${JSON.stringify(sel)})];
  let katexError = 0, katex = 0; const sueltos = [], seSalen = [];
  for (const z of zonas) {
    katexError += z.querySelectorAll('.katex-error').length; katex += z.querySelectorAll('.katex').length;
    const w = document.createTreeWalker(z, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const p = n.parentElement; if (!p || p.closest('pre, code, script, style, .katex, textarea')) continue;
      if (/\\$[^$]/.test(n.textContent) || /\\\\(frac|phi|theta|rho|sqrt|sum|hat|nabla|psi|sigma|Theta|Phi|log)/.test(n.textContent)) sueltos.push(n.textContent.trim().slice(0, 80));
    }
    for (const e of z.querySelectorAll('.katex-display, ol, p, li, .quiz-opcion, canvas, table')) {
      const r = e.getBoundingClientRect(); if (e.offsetParent !== null && r.right > innerWidth + 1 && !e.closest('pre')
        && ![...(function*(){ let a = e.parentElement; while (a) { yield a; a = a.parentElement; } })()].some(a => /auto|scroll|hidden/.test(getComputedStyle(a).overflowX))) seSalen.push(e.tagName + ' ' + e.textContent.slice(0, 40));
    }
  }
  return { zonas: zonas.length, katex, katexError, sueltos, seSalen, pagina: document.documentElement.scrollWidth, ventana: innerWidth };
})()`;

async function captura(c, sel, idx, archivo) {
  await c.evalua(`(() => { document.querySelectorAll(${JSON.stringify(sel)})[${idx}].scrollIntoView({ behavior: 'instant', block: 'start' }); return 1; })()`);
  await espera(900);
  const r = await c.enviar('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(OUT, archivo), Buffer.from(r.data, 'base64'));
}

const Q = `document.querySelector('.quiz[data-quiz="cap5"]')`;
const estadoQ = i => `(() => { const b = ${Q}.querySelectorAll('.quiz-pregunta')[${i}];
  const t = s => { const e = b.querySelector(s); return e && !e.hidden ? e.textContent.replace(/\\s+/g, ' ').trim() : null; };
  return { pista: t('.quiz-pista'), retro: t('.quiz-retro'), clase: b.querySelector('.quiz-retro').className,
           katexError: b.querySelectorAll('.katex-error').length }; })()`;
async function responder(c, i, valor) {
  if (typeof valor === 'string') {
    return c.evalua(`(() => { const b = ${Q}.querySelectorAll('.quiz-pregunta')[${i}]; const inp = b.querySelector('input');
      inp.value = ${JSON.stringify(valor)}; inp.dispatchEvent(new Event('input', { bubbles: true })); b.querySelector('.quiz-comprobar').click(); return 1; })()`);
  }
  if (Array.isArray(valor)) {
    return c.evalua(`(() => { const b = ${Q}.querySelectorAll('.quiz-pregunta')[${i}]; const ops = b.querySelectorAll('.quiz-opcion');
      ops.forEach(o => { if (o.classList.contains('marcada')) o.click(); });
      ${JSON.stringify(valor)}.forEach(j => ops[j].click()); b.querySelector('.quiz-comprobar').click(); return 1; })()`);
  }
  return c.evalua(`(() => { ${Q}.querySelectorAll('.quiz-pregunta')[${i}].querySelectorAll('.quiz-opcion')[${valor}].click(); return 1; })()`);
}
const reiniciar = c => c.evalua(`(() => { ${Q}.querySelector('.quiz-reiniciar').click(); return 1; })()`);
const conteo = c => c.evalua(`(() => { const r = ${Q}.querySelector('.quiz-resumen'); return ${Q}.querySelector('.quiz-conteo').textContent + ' || ' + (r && !r.hidden ? r.textContent.replace(/\\s+/g, ' ').trim() : '(sin resumen)'); })()`);

// Longitud visible de cada opción: cada fórmula cuenta por lo que pinta KaTeX (.katex-html), sin espacios
const LONGITUDES = `(() => [...${Q}.querySelectorAll('.quiz-pregunta')].map((b, i) => {
  const ops = [...b.querySelectorAll('.quiz-opcion')];
  return ops.map(o => { const k = o.cloneNode(true);
    k.querySelectorAll('.katex').forEach(x => { const h = x.querySelector('.katex-html'); x.replaceWith(document.createTextNode(h ? h.textContent.replace(/\\s+/g, '') : '')); });
    k.querySelectorAll('input, .quiz-marca, .sr-only').forEach(x => x.remove());
    return k.textContent.replace(/\\s+/g, ' ').trim().length; });
}))()`;

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const srv = spawn('python3', ['-m', 'http.server', String(PUERTO_HTTP), '--bind', '127.0.0.1', '--directory', path.join(RAIZ, 'Htmls_Series')], { stdio: 'ignore' });
  await espera(1200);
  const c = await Chrome.lanzar(PUERTO_CDP);
  let fallos = 0;
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable'); await c.enviar('Log.enable');
    for (const modo of [{ nombre: '1200', width: 1200, height: 1000, dsf: 1, mobile: false }, { nombre: '375', width: 375, height: 812, dsf: 2, mobile: true }]) {
      await c.enviar('Emulation.setDeviceMetricsOverride', { width: modo.width, height: modo.height, deviceScaleFactor: modo.dsf, mobile: modo.mobile });
      c.contexto = 'carga ' + modo.nombre;
      await c.enviar('Page.navigate', { url: BASE });
      await c.esperaHasta(`typeof loadModule === 'function' && typeof Chart !== 'undefined' && typeof AUTOEVALUACIONES !== 'undefined'`, 20000);
      await espera(1500);
      console.log(`\n===== ${modo.nombre} px =====`);
      // ---- M3 y M7: el anuncio del Excel
      for (const m of [3, 7]) {
        c.contexto = `M${m} @` + modo.nombre;
        await c.evalua(`loadModule(${m}), 'ok'`); await espera(1300);
        const en = await c.evalua(`(async () => { const as = [...document.querySelectorAll('#content-area a[href*="xlsx"]')];
          const r = []; for (const a of as) { const resp = await fetch(a.href, { method: 'HEAD' });
            r.push({ texto: a.textContent.trim(), href: a.getAttribute('href'), download: a.hasAttribute('download'), status: resp.status,
                     tipo: resp.headers.get('content-type'), bytes: resp.headers.get('content-length') }); }
          const p = as.length ? as[0].closest('p').textContent.replace(/\\s+/g, ' ').trim() : null;
          return { enlaces: r, parrafo: p }; })()`);
        console.log(`M${m}, enlaces al Excel:`, JSON.stringify(en.enlaces));
        if (modo.nombre === '1200') console.log(`M${m}, párrafo: ${en.parrafo}`);
        if (!en.enlaces.length || en.enlaces.some(x => x.status !== 200)) fallos++;
        const mm = await c.evalua(MEDIR('#content-area'));
        console.log(`M${m} completo:`, JSON.stringify({ katex: mm.katex, katexError: mm.katexError, sueltos: mm.sueltos, seSalen: mm.seSalen, pagina: mm.pagina }));
        if (mm.katexError || mm.sueltos.length || mm.seSalen.length || mm.pagina > modo.width + 1) fallos++;
        await captura(c, '#content-area a[href*="xlsx"]', 0, `m${m}-excel-${modo.nombre}.png`);
      }
      // ---- M11
      c.contexto = 'M11 @' + modo.nombre;
      await c.evalua(`loadModule(11), 'ok'`); await espera(1800);
      const ab = await c.evalua(`(() => { const r = [];
        for (const id of ['c5e1', 'c5e2', 'c5e3']) for (const s of ['pista', 'sol']) {
          const b = document.querySelector('[aria-controls="' + id + '-' + s + '"]'); b.click();
          r.push(id + '-' + s + ':' + b.getAttribute('aria-expanded') + '/' + (!document.getElementById(id + '-' + s).hidden)); }
        return r.join(' '); })()`);
      console.log('botones de E1-E3 (aria-expanded/visible):', ab);
      await espera(900);
      const m = await c.evalua(MEDIR('#content-area .ejercicio-guiado'));
      console.log('ejercicios guiados del M11:', await c.evalua(`[...document.querySelectorAll('#content-area .ejercicio-guiado')].map(e => (e.querySelector('.ejercicio-numero')||{}).textContent || '?').join(' ')`));
      console.log('E1-E3 abiertos:', JSON.stringify(m));
      console.log('bloques de código de E1-E3 coloreados (tokens):', await c.evalua(`['c5e1','c5e2','c5e3'].map(id => document.querySelectorAll('#' + id + '-sol pre span.token').length).join(' ')`));
      console.log('pre que desbordan sin barra:', await c.evalua(`[...document.querySelectorAll('#content-area .ejercicio-guiado pre')].filter(p => p.scrollWidth > p.clientWidth + 1 && getComputedStyle(p).overflowX === 'visible').length`));
      if (m.katexError || m.sueltos.length || m.seSalen.length || m.pagina > modo.width + 1) fallos++;
      for (let k = 0; k < 3; k++) await captura(c, '#content-area .ejercicio-guiado', k, `m11-e${k + 1}-${modo.nombre}.png`);
      // ---------------- quiz
      const n = await c.evalua(`${Q}.querySelectorAll('.quiz-pregunta').length`);
      console.log('preguntas del quiz:', n);
      if (modo.nombre === '1200') {
        const L = await c.evalua(LONGITUDES);
        console.log('longitud visible de las opciones (caracteres):');
        L.forEach((v, i) => console.log(`  P${i + 1}: ${v.length ? v.join(' · ') : '(numérica)'}`));
        console.log('  JSON', JSON.stringify(L));
        console.log('descripción del gráfico de la P4:', await c.evalua(`(${Q}.querySelectorAll('.quiz-pregunta')[3].querySelector('canvas')||{}).getAttribute ? ${Q}.querySelectorAll('.quiz-pregunta')[3].querySelector('canvas').getAttribute('aria-label') : '(sin canvas)'`));
      }
      // Pasada A: todo bien al primer intento
      c.contexto = 'quiz A @' + modo.nombre;
      for (let i = 0; i < n; i++) await responder(c, i, CLAVE[i]);
      await espera(400);
      console.log('A (todo bien):', await conteo(c));
      for (let i = 0; i < n; i++) { const e = await c.evalua(estadoQ(i)); if (e.katexError) { fallos++; console.log('  katex-error en P' + (i + 1)); }
        if (modo.nombre === '1200') console.log(`  P${i + 1} ${e.clase} · retro: ${(e.retro || '').slice(0, 200)}`); }
      const mq = await c.evalua(MEDIR('.quiz[data-quiz="cap5"]'));
      console.log('  quiz con retros abiertas:', JSON.stringify(mq));
      if (mq.katexError || mq.sueltos.length || mq.seSalen.length) fallos++;
      for (const k of [0, 3, 4, 8]) await captura(c, '.quiz[data-quiz="cap5"] .quiz-pregunta', k, `m11-quiz-p${k + 1}-${modo.nombre}.png`);
      // Pasada B: un fallo y luego bien (las numéricas, con coma)
      await reiniciar(c); await espera(500); c.contexto = 'quiz B @' + modo.nombre;
      for (let i = 0; i < n; i++) {
        await responder(c, i, MAL[i]); await espera(150);
        const e1 = await c.evalua(estadoQ(i));
        await responder(c, i, i === 4 ? '2,135' : CLAVE[i]); await espera(150);
        const e2 = await c.evalua(estadoQ(i));
        if (modo.nombre === '1200') console.log(`  B P${i + 1}: tras el fallo, pista=${e1.pista ? '«' + e1.pista.slice(0, 200) + '»' : 'NO'}${e1.retro ? ' · retro1=«' + e1.retro.slice(0, 160) + '»' : ''}; luego ${e2.clase}`);
        if (e1.katexError || e2.katexError) fallos++;
      }
      console.log('B (un fallo y bien):', await conteo(c));
      // Pasada C: dos fallos
      await reiniciar(c); await espera(500); c.contexto = 'quiz C @' + modo.nombre;
      for (let i = 0; i < n; i++) {
        await responder(c, i, MAL[i]); await espera(100); await responder(c, i, MAL2[i]); await espera(150);
        const e = await c.evalua(estadoQ(i));
        if (modo.nombre === '1200') console.log(`  C P${i + 1}: ${e.clase} · ${(e.retro || '').slice(0, 260)}`);
        if (e.katexError) fallos++;
      }
      console.log('C (dos fallos):', await conteo(c));
      if (modo.nombre === '1200') await captura(c, '.quiz[data-quiz="cap5"] .quiz-pregunta', 1, `m11-quiz-p2-desglose-${modo.nombre}.png`);
      // Pasada D: valores límite de las numéricas, cada uno en un quiz recién reiniciado, primer intento
      if (modo.nombre === '1200') {
        for (const [i, vals] of Object.entries(LIMITES)) for (const v of vals) {
          await reiniciar(c); await espera(250);
          await responder(c, Number(i), v); await espera(120);
          const e = await c.evalua(estadoQ(Number(i)));
          console.log(`  D P${Number(i) + 1} «${v}»: ${e.retro && !e.pista ? 'ACEPTADO' : (e.pista ? 'rechazado (pista)' : '? ' + e.clase)}`);
        }
        await reiniciar(c);
      }
    }
    console.log('\n===== consola =====');
    const ev = c.eventos.filter(e => !/favicon/.test(e.txt));
    console.log(ev.length ? ev.map(e => `[${e.cuando}] ${e.txt}`).join('\n') : 'sin errores ni avisos de consola (salvo el favicon)');
    if (ev.length) fallos++;
    console.log(`\n${fallos ? 'HAY ' + fallos + ' COSAS QUE REVISAR' : 'TODO EN ORDEN'}`);
  } finally {
    await c.cerrar(); srv.kill();
  }
  process.exit(fallos ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
