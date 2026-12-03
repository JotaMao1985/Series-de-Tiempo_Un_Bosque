#!/usr/bin/env node
// R5 del capítulo 6 · recorrido por HTTP (adaptado de r4_revisa.js). Levanta su propio servidor (8765, o PUERTO_HTTP)
// y su Chrome sin ventana (CDP 9278), y:
//   1. recorre los doce módulos a 1200 y 375 px con las pistas, las soluciones y los desplegables abiertos, y mide
//      errores de consola, .katex-error, «$» sin renderizar, KaTeX dentro de <pre>, desbordamiento horizontal,
//      cuántos «Para practicar» y ejercicios hay, que sus bloques de código estén desplegados y coloreados, y que la
//      pestaña Python de una solución se pueda abrir;
//   2. hace el taller del M11 y la autoevaluación del M12 de punta a punta en tres pasadas: (A) todo bien al primer
//      intento, comprobando que la opción correcta queda marcada como correcta; (B) un fallo y luego la correcta en
//      cada pregunta; (C) dos fallos en cada pregunta (la múltiple, con su desglose). Y los bordes de las numéricas.
//   3. guarda capturas en diagnostico/cap6/capturas/r5/ (fuera de git).
// Uso: node diagnostico/cap6/comprobaciones/r5_recorrido.js > diagnostico/cap6/comprobaciones/r5_recorrido.out
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const { Chrome, espera } = require('../diag/chrome');

const RAIZ = path.resolve(__dirname, '..', '..', '..');
const OUT = path.resolve(__dirname, '..', 'capturas', 'r5');
const PUERTO_HTTP = Number(process.env.PUERTO_HTTP || 8765), PUERTO_CDP = 9278;
const BASE = `http://127.0.0.1:${PUERTO_HTTP}/capitulo-6-pronostico-evaluacion.html`;

async function capturar(c, sel, archivo, indice = 0) {
  const rect = await c.evalua(`(() => { const el = document.querySelectorAll(${JSON.stringify(sel)})[${indice}];
    if (!el) return null; el.scrollIntoView({ behavior: 'instant', block: 'start' });
    const r = el.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; })()`);
  if (!rect) { console.log('   (sin elemento para ' + archivo + ')'); return; }
  await espera(700);
  const r = await c.enviar('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true,
    clip: { x: Math.max(0, rect.x - 6), y: Math.max(0, rect.y - 6), width: rect.w + 12, height: Math.min(rect.h + 12, 4000), scale: 1 } });
  fs.writeFileSync(path.join(OUT, archivo), Buffer.from(r.data, 'base64'));
}

const MEDIR = `(() => {
  const m = document.getElementById('content-area') || document.querySelector('main');
  const sueltos = [];
  const w = document.createTreeWalker(m, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) {
    const p = n.parentElement; if (!p || p.closest('pre, code, script, style, .katex, textarea')) continue;
    if (/\\$[^$]/.test(n.textContent) || /\\\\(frac|phi|theta|rho|sqrt|sum|hat|nabla|sigma|alpha|text)/.test(n.textContent)) sueltos.push(n.textContent.trim().slice(0, 80));
  }
  const anchos = [...m.querySelectorAll('table, pre, .katex-display, canvas, .note, .warning, .definition, .diagram, aside, .exercise, .ejercicio-guiado, .code-tabs')]
    .filter(e => e.offsetParent !== null)
    .filter(e => { const r = e.getBoundingClientRect(); return r.right > innerWidth + 1 && !e.closest('pre') && getComputedStyle(e).overflowX === 'visible'
      && ![...(function*(){ let a = e.parentElement; while (a && a !== m) { yield a; a = a.parentElement; } })()].some(a => /auto|scroll|hidden/.test(getComputedStyle(a).overflowX)); })
    .map(e => e.tagName + '.' + e.className.toString().slice(0, 30));
  const sol = [...m.querySelectorAll('.ejercicio-panel pre')];
  return { katexError: m.querySelectorAll('.katex-error').length, katex: m.querySelectorAll('.katex').length,
    katexEnPre: m.querySelectorAll('pre .katex').length, sueltos, pagina: document.documentElement.scrollWidth, ventana: innerWidth,
    seSalen: anchos, practicar: [...m.querySelectorAll('.exercise h4')].filter(h => /Para practicar/.test(h.textContent)).length,
    ejercicios: m.querySelectorAll('.ejercicio-guiado').length, preSol: sol.length,
    preSolPlegados: sol.filter(p => p.classList.contains('collapsed')).length,
    preSolSinColor: sol.filter(p => p.offsetParent !== null && !p.querySelector('.token')).length,
    marcadores: (m.innerHTML.match(/<!--DATO/g) || []).length };
})()`;

// Responder una pregunta del quiz `id`, índice i (0-based), con una acción: 'bien' o 'mal'.
const RESPONDE = `(id, i, accion) => {
  const p = AUTOEVALUACIONES[id][i];
  const bloque = document.querySelectorAll('[data-quiz="' + id + '"] .quiz-pregunta')[i];
  const tipo = p.tipo || 'opcion';
  if (tipo === 'numerica') {
    const inp = bloque.querySelector('input'), b = bloque.querySelector('.quiz-comprobar');
    inp.value = accion === 'bien' ? String(p.respuesta) : (typeof accion === 'string' && accion !== 'mal' ? accion : String(p.respuesta * 3 + 7));
    b.click(); return 'num';
  }
  const ops = [...bloque.querySelectorAll('.quiz-opcion')];
  if (tipo === 'multiple') {
    ops.forEach(o => { if (o.classList.contains('marcada')) o.click(); });
    p.opciones.forEach((o, j) => { if (accion === 'bien' ? o.correcta : !o.correcta) ops[j].click(); });
    bloque.querySelector('.quiz-comprobar').click(); return 'mult';
  }
  if (accion === 'bien') { ops[p.opciones.findIndex(o => o.correcta)].click(); return 'op'; }
  const mal = p.opciones.map((o, j) => o.correcta ? -1 : j).filter(j => j >= 0 && !ops[j].disabled);
  ops[mal[0]].click(); return 'op';
}`;

const ESTADO = `(id, i) => {
  const p = AUTOEVALUACIONES[id][i];
  const bloque = document.querySelectorAll('[data-quiz="' + id + '"] .quiz-pregunta')[i];
  const retro = bloque.querySelector('.quiz-retro'), pista = bloque.querySelector('.quiz-pista');
  const ops = [...bloque.querySelectorAll('.quiz-opcion')];
  const correctas = p.opciones ? p.opciones.map((o, j) => o.correcta ? j : -1).filter(j => j >= 0) : [];
  return { retro: retro.hidden ? null : retro.className.replace('quiz-retro', '').trim(), retroTexto: retro.hidden ? '' : retro.textContent.slice(0, 70),
    pista: !pista.hidden, katexError: bloque.querySelectorAll('.katex-error').length,
    // tras dos fallos en una múltiple, el motor pinta las correctas no marcadas como «faltaba»
    marcadaCorrecta: correctas.every(j => ops[j] && (ops[j].classList.contains('correcta') || ops[j].classList.contains('faltaba'))),
    incorrectas: ops.filter(o => o.classList.contains('incorrecta')).length,
    desglose: retro.querySelectorAll('li').length };
}`;

async function quiz(c, modulo, id, pasada) {
  await c.evalua(`loadModule(${modulo}), 'ok'`); await espera(1500);
  const n = await c.evalua(`AUTOEVALUACIONES['${id}'].length`);
  let malos = 0;
  for (let i = 0; i < n; i++) {
    const acciones = pasada === 'A' ? ['bien'] : pasada === 'B' ? ['mal', 'bien'] : ['mal', 'mal'];
    for (const a of acciones) { await c.evalua(`(${RESPONDE})('${id}', ${i}, '${a}')`); await espera(150); }
    const e = await c.evalua(`(${ESTADO})('${id}', ${i})`);
    const tipo = await c.evalua(`AUTOEVALUACIONES['${id}'][${i}].tipo || 'opcion'`);
    let ok = !e.katexError && e.retro !== null;
    if (pasada !== 'C') ok = ok && e.retro === 'bien' && (tipo === 'numerica' || e.marcadaCorrecta);
    if (pasada === 'B') ok = ok && e.pista;
    if (pasada === 'C') ok = ok && e.retro === 'mal' && (tipo === 'numerica' || e.marcadaCorrecta) && (tipo !== 'multiple' || e.desglose > 0);
    if (!ok) malos++;
    console.log(`   ${id} #${i + 1} (${tipo}) pasada ${pasada}: retro ${e.retro} · pista ${e.pista} · correcta marcada ${e.marcadaCorrecta}` +
      ` · desglose ${e.desglose} · katex-error ${e.katexError}${ok ? '' : '   <-- REVISAR'}`);
  }
  const res = await c.evalua(`(() => { const r = document.querySelector('[data-quiz="${id}"] .quiz-resumen'); return r.hidden ? null : r.querySelector('h5').textContent; })()`);
  const conteo = await c.evalua(`document.querySelector('[data-quiz="${id}"] .quiz-conteo').textContent`);
  console.log(`   ${id} pasada ${pasada}: ${res} · ${conteo}`);
  return malos + (res ? 0 : 1);
}

async function bordes(c) {
  // tolerancias de las numéricas: [índice, valor, ¿debe aceptar?]
  const casos = [[4, '1.5', true], [4, '1,505', true], [4, '0.3438', false], [4, '0.6667', false], [4, '1.52', false],
                 [6, '59', true], [6, '59.4', true], [6, '60', false], [6, '58', false],
                 [8, '220', true], [8, '220.4', true], [8, '120', false], [8, '200', false]];
  let malos = 0;
  for (const [i, v, acepta] of casos) {
    await c.evalua(`loadModule(12), 'ok'`); await espera(900);
    await c.evalua(`(${RESPONDE})('cap6', ${i}, ${JSON.stringify(v)})`); await espera(150);
    const e = await c.evalua(`(${ESTADO})('cap6', ${i})`);
    const acepto = e.retro === 'bien';
    if (acepto !== acepta) malos++;
    console.log(`   cap6 #${i + 1} con «${v}»: ${acepto ? 'acepta' : 'rechaza'}${acepto !== acepta ? '   <-- REVISAR' : ''}`);
  }
  return malos;
}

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
      await c.esperaHasta(`typeof loadModule === 'function' && typeof Chart !== 'undefined' && typeof DATOS_CAP6 !== 'undefined'`, 20000);
      await espera(1500);
      console.log(`\n===== ${modo.nombre} px =====`);
      for (let n = 1; n <= 12; n++) {
        c.contexto = `M${n} @${modo.nombre}`;
        await c.evalua(`loadModule(${n}), 'ok'`);
        await espera(1300);
        // pistas y soluciones abiertas con su botón (así corren Prism y KaTeX como al pulsar), y los desplegables
        await c.evalua(`(() => { document.querySelectorAll('#content-area .ejercicio-boton[aria-expanded="false"]').forEach(b => b.click());
          document.querySelectorAll('#content-area .derivacion-boton[aria-expanded="false"]').forEach(b => b.click()); return 1; })()`);
        await espera(600);
        const m = await c.evalua(MEDIR);
        // la pestaña Python de la primera solución con pestañas
        const tab = await c.evalua(`(() => { const t = document.querySelector('#content-area .ejercicio-panel .code-tabs'); if (!t) return null;
          t.querySelector('.code-tab-btn[data-lang="python"]').click();
          const py = t.querySelector('.code-tab-panel[data-lang="python"]'), r = t.querySelector('.code-tab-panel[data-lang="r"]');
          const res = { python: !py.hidden && py.offsetParent !== null, r: r.hidden };
          t.querySelector('.code-tab-btn[data-lang="r"]').click(); return res; })()`);
        const esperados = n <= 10 ? { practicar: 1, ejercicios: 1 } : n === 12 ? { practicar: 0, ejercicios: 3 } : { practicar: 0, ejercicios: 0 };
        const mal = m.katexError || m.katexEnPre || m.sueltos.length || m.pagina > m.ventana + 1 || m.seSalen.length || m.marcadores
          || m.practicar !== esperados.practicar || m.ejercicios !== esperados.ejercicios || m.preSolPlegados || m.preSolSinColor
          || (n <= 10 && !(tab && tab.python && tab.r));
        if (mal) fallos++;
        console.log(`M${String(n).padStart(2)}: katex ${m.katex} · katex-error ${m.katexError} · katex en <pre> ${m.katexEnPre} · «$» sueltos ${m.sueltos.length}` +
          ` · ancho ${m.pagina}/${m.ventana} · se salen ${m.seSalen.length} · «Para practicar» ${m.practicar} · ejercicios ${m.ejercicios}` +
          ` · <pre> en soluciones ${m.preSol} (plegados ${m.preSolPlegados}, sin colorear ${m.preSolSinColor})` +
          ` · pestaña Python ${tab ? (tab.python && tab.r ? 'se abre' : 'NO SE ABRE') : '—'}` +
          `${mal ? '   <-- REVISAR ' + JSON.stringify({ s: m.sueltos, a: m.seSalen }) : ''}`);
        if (n <= 10) await capturar(c, '#content-area .exercise', `m${n}-practicar-${modo.nombre}.png`);
        if (n === 11) { await capturar(c, '#content-area pre', `m11-analisis-${modo.nombre}.png`, 1); await capturar(c, '[data-quiz="auditoria"]', `m11-taller-${modo.nombre}.png`); }
        if (n === 12) await capturar(c, '#content-area .ejercicio-guiado', `m12-e1-${modo.nombre}.png`);
      }
    }
    await c.enviar('Emulation.setDeviceMetricsOverride', { width: 1200, height: 1000, deviceScaleFactor: 1, mobile: false });
    console.log('\n===== taller y autoevaluación =====');
    for (const pasada of ['A', 'B', 'C']) {
      c.contexto = 'quiz ' + pasada;
      fallos += await quiz(c, 11, 'auditoria', pasada);
      fallos += await quiz(c, 12, 'cap6', pasada);
    }
    await capturar(c, '[data-quiz="cap6"]', 'm12-quiz-C-1200.png');
    console.log('\n===== bordes de las numéricas =====');
    c.contexto = 'bordes';
    fallos += await bordes(c);
    console.log('\n===== consola =====');
    const ev = c.eventos.filter(e => !/favicon/.test(e.txt));
    console.log(ev.length ? ev.map(e => `[${e.cuando}] ${e.txt}`).join('\n') : 'sin errores ni avisos de consola');
    if (ev.length) fallos++;
    console.log(`\n${fallos ? 'HAY ' + fallos + ' COSAS QUE REVISAR' : 'TODO EN ORDEN'}`);
  } finally {
    await c.cerrar(); srv.kill();
  }
  process.exit(fallos ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
