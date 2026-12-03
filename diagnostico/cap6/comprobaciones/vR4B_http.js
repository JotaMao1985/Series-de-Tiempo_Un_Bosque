#!/usr/bin/env node
// Verificador B · R4 del cap. 6: recorrido por HTTP de los módulos 7–12 a 1200 y 375 px.
// Servidor propio en 8767 y Chrome sin ventana en CDP 9281 (cliente: diagnostico/cap6/diag/chrome.js).
// Mide por módulo: citas visibles, que cada enlace de cita lleve a un <li> existente y visible de la
// lista de fuentes del módulo (o del capítulo), que la lista se vea, .katex-error, «$» sin renderizar,
// desborde horizontal de la página y errores de consola. Ambos se cierran al terminar.
// Uso: node diagnostico/cap6/comprobaciones/vR4B_http.js > diagnostico/cap6/comprobaciones/vR4B_http.out
const path = require('path');
const { spawn } = require('child_process');
const { Chrome, espera } = require('../diag/chrome');

const RAIZ = path.resolve(__dirname, '..', '..', '..');
const PUERTO_HTTP = 8767, PUERTO_CDP = 9281;
const BASE = `http://127.0.0.1:${PUERTO_HTTP}/capitulo-6-pronostico-evaluacion.html`;

const MEDIR = `(() => {
  const m = document.getElementById('content-area');
  const citas = [...m.querySelectorAll('cite.cita')];
  const rotos = [], invisibles = [];
  for (const c of citas) {
    const a = c.querySelector('a'); const id = a ? a.getAttribute('href').slice(1) : null;
    const li = id ? document.getElementById(id) : null;
    if (!li) rotos.push((c.dataset.ref || '?') + ' ' + (c.dataset.loc || '') + ' → ' + id);
    else if (!li.offsetParent) invisibles.push(id);
    if (!c.textContent.trim() || c.offsetParent === null) invisibles.push('cita ' + c.dataset.ref + ' ' + c.dataset.loc);
  }
  const lista = m.querySelector('aside.fuentes-modulo');
  const listaVis = lista ? { visible: !!lista.offsetParent, items: lista.querySelectorAll('li').length,
    alto: Math.round(lista.getBoundingClientRect().height) } : null;
  const cap = document.querySelectorAll('#content-area ul.lista-fuentes li[id^="ref-"]:not([id^="ref-m"])').length;
  const sueltos = [];
  const w = document.createTreeWalker(m, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) {
    const p = n.parentElement; if (!p || p.closest('pre, code, script, style, .katex, textarea')) continue;
    if (/\\$[^$]/.test(n.textContent)) sueltos.push(n.textContent.trim().slice(0, 60));
  }
  // clic en la primera cita: el destino queda en pantalla
  let salto = null;
  if (citas.length) {
    const a = citas[0].querySelector('a'); const id = a.getAttribute('href').slice(1);
    document.documentElement.style.scrollBehavior = 'auto';
    a.click();
    const li = document.getElementById(id); const r = li.getBoundingClientRect();
    salto = { id, enPantalla: r.top >= -2 && r.top < innerHeight, hash: location.hash };
  }
  return { citas: citas.length, rotos, invisibles, lista: listaVis, listaCapitulo: cap, salto,
    katexError: m.querySelectorAll('.katex-error').length, katex: m.querySelectorAll('.katex').length, sueltos,
    pagina: document.documentElement.scrollWidth };
})()`;

(async () => {
  const srv = spawn('python3', ['-m', 'http.server', String(PUERTO_HTTP), '--bind', '127.0.0.1',
    '--directory', path.join(RAIZ, 'Htmls_Series')], { stdio: 'ignore' });
  await espera(1200);
  const c = await Chrome.lanzar(PUERTO_CDP);
  let fallos = 0;
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable'); await c.enviar('Log.enable');
    for (const modo of [{ n: '1200', width: 1200, height: 1000, dsf: 1, mobile: false },
                        { n: '375', width: 375, height: 812, dsf: 2, mobile: true }]) {
      await c.enviar('Emulation.setDeviceMetricsOverride', { width: modo.width, height: modo.height, deviceScaleFactor: modo.dsf, mobile: modo.mobile });
      c.contexto = 'carga ' + modo.n;
      await c.enviar('Page.navigate', { url: BASE });
      await c.esperaHasta(`typeof loadModule === 'function' && typeof Chart !== 'undefined' && typeof DATOS_CAP6 !== 'undefined'`, 20000);
      await espera(1500);
      console.log(`\n===== ${modo.n} px =====`);
      for (let n = 7; n <= 12; n++) {
        c.contexto = `M${n} @${modo.n}`;
        await c.evalua(`loadModule(${n}), 'ok'`);
        await espera(1500);
        const r = await c.evalua(MEDIR);
        const mal = r.rotos.length || r.invisibles.length || r.katexError || r.sueltos.length || r.pagina > modo.width + 1
          || (r.citas && (!r.lista || !r.lista.visible || !r.lista.items)) || (r.salto && !r.salto.enPantalla);
        if (mal) fallos++;
        console.log(`M${n}: citas ${r.citas} · enlaces rotos ${r.rotos.length} · invisibles ${r.invisibles.length}` +
          ` · lista del módulo ${r.lista ? `${r.lista.items} obras, visible ${r.lista.visible}, alto ${r.lista.alto}px` : 'no hay'}` +
          (n === 12 ? ` · lista del capítulo ${r.listaCapitulo} obras` : '') +
          ` · salto de la 1.ª cita ${r.salto ? (r.salto.enPantalla ? 'ok ' + r.salto.hash : 'FUERA') : '-'}` +
          ` · katex ${r.katex} · katex-error ${r.katexError} · «$» sueltos ${r.sueltos.length} · ancho ${r.pagina}${mal ? '  ← REVISAR' : ''}`);
        if (r.rotos.length) console.log('   rotos:', r.rotos.join(' | '));
        if (r.invisibles.length) console.log('   invisibles:', r.invisibles.join(' | '));
        if (r.sueltos.length) console.log('   sueltos:', r.sueltos.join(' | '));
      }
    }
    const ev = c.eventos.filter(e => !/favicon/.test(e.txt));
    console.log(`\nconsola: ${ev.length} errores o avisos`);
    ev.forEach(e => console.log('  ', e.cuando, '·', e.txt.slice(0, 200)));
    console.log(`\nmódulos con algo que revisar: ${fallos}`);
  } finally {
    await c.cerrar(); srv.kill();
  }
})().catch(e => { console.error(e); process.exit(1); });
