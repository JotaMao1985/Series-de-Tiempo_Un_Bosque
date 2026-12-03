#!/usr/bin/env node
// R4 del capítulo 6 · revisión por HTTP de los doce módulos, a 1200 y 375 px (adaptado de r3_revisa.js). Levanta su
// propio servidor (8765) y su Chrome sin ventana (CDP 9278), recorre los doce módulos con los paneles plegados
// abiertos y mide: errores de consola, .katex-error, «$» sin renderizar, KaTeX dentro de <pre>, desbordamiento
// horizontal y marcadores DATO. Lo propio de la R4: cuántas afirmaciones marcadas y citas hay en cada módulo, que
// ninguna cita quede vacía, que cada cita enlace a una entrada de la lista de fuentes del módulo (o del capítulo) que
// existe en la página, que la lista del módulo esté visible, la lista del capítulo en el M12 y el pie generado.
// Y la pregunta del M8 del quiz tras la corrección B2. Las capturas las hace r4_capturas.js.
// Uso: node diagnostico/cap6/comprobaciones/r4_revisa.js > diagnostico/cap6/comprobaciones/r4_revisa.out
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const { Chrome, espera } = require('../diag/chrome');

const RAIZ = path.resolve(__dirname, '..', '..', '..');
const OUT = path.resolve(__dirname, '..', 'capturas', 'r4');
const PUERTO_HTTP = Number(process.env.PUERTO_HTTP || 8765), PUERTO_CDP = 9278;  // 8765 lo ocupaba otra sesión el 2026-12-03: se corrió con PUERTO_HTTP=8766
const BASE = `http://127.0.0.1:${PUERTO_HTTP}/capitulo-6-pronostico-evaluacion.html`;

async function capturar(c, sel, archivo, indice = 0) {
  const rect = await c.evalua(`(() => { const el = document.querySelectorAll(${JSON.stringify(sel)})[${indice}];
    if (!el) return null; el.scrollIntoView({ behavior: 'instant', block: 'start' });
    const r = el.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; })()`);
  if (!rect) { console.log('   (sin elemento para ' + archivo + ')'); return; }
  await espera(800);
  const r = await c.enviar('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true,
    clip: { x: Math.max(0, rect.x - 6), y: Math.max(0, rect.y - 6), width: rect.w + 12, height: Math.min(rect.h + 12, 3000), scale: 1 } });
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
  const anchos = [...m.querySelectorAll('table, pre, .katex-display, .formula, canvas, .note, .warning, .definition, .diagram, aside, cite')]
    .filter(e => e.offsetParent !== null)
    .filter(e => { const r = e.getBoundingClientRect(); return r.right > innerWidth + 1 && !e.closest('pre') && getComputedStyle(e).overflowX === 'visible'
      && ![...(function*(){ let a = e.parentElement; while (a && a !== m) { yield a; a = a.parentElement; } })()].some(a => /auto|scroll|hidden/.test(getComputedStyle(a).overflowX)); })
    .map(e => e.tagName + '.' + e.className.toString().slice(0, 30));
  const citas = [...m.querySelectorAll('cite.cita')];
  const vacias = citas.filter(ci => !ci.textContent.trim()).length;
  const enlaces = citas.flatMap(ci => [...ci.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href').slice(1)));
  const rotos = enlaces.filter(id => !document.getElementById(id));
  const invisibles = citas.filter(ci => ci.offsetParent === null && !ci.closest('details:not([open])')).length;
  const aside = m.querySelector('aside.fuentes-modulo');
  return { katexError: m.querySelectorAll('.katex-error').length, katex: m.querySelectorAll('.katex').length,
    katexEnPre: m.querySelectorAll('pre .katex').length, sueltos, pagina: document.documentElement.scrollWidth, ventana: innerWidth,
    seSalen: anchos, bloques: m.querySelectorAll('pre code').length,
    marcadores: (m.innerHTML.match(/<!--DATO/g) || []).length,
    afirma: m.querySelectorAll('[data-afirma]').length, citas: citas.length, vacias, enlaces: enlaces.length, rotos,
    citasSinEnlace: citas.filter(ci => !ci.querySelector('a[href^="#"]')).length, invisibles,
    aside: aside ? { visible: aside.offsetParent !== null, entradas: aside.querySelectorAll('li').length } : null,
    listaCapitulo: m.querySelectorAll('[id^="ref-c"], .lista-fuentes li').length,
    ejemplo: citas[0] ? citas[0].textContent.replace(/\\s+/g, ' ').trim() : null };
})()`;

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const srv = spawn('python3', ['-m', 'http.server', String(PUERTO_HTTP), '--bind', '127.0.0.1', '--directory', path.join(RAIZ, 'Htmls_Series')], { stdio: 'ignore' });
  await espera(1200);
  const c = await Chrome.lanzar(PUERTO_CDP);
  let fallos = 0, totalCitas = 0, totalAfirma = 0;
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable'); await c.enviar('Log.enable');
    for (const modo of [{ nombre: '1200', width: 1200, height: 1000, dsf: 1, mobile: false }, { nombre: '375', width: 375, height: 812, dsf: 2, mobile: true }]) {
      await c.enviar('Emulation.setDeviceMetricsOverride', { width: modo.width, height: modo.height, deviceScaleFactor: modo.dsf, mobile: modo.mobile });
      c.contexto = 'carga ' + modo.nombre;
      await c.enviar('Page.navigate', { url: BASE });
      await c.esperaHasta(`typeof loadModule === 'function' && typeof Chart !== 'undefined' && typeof DATOS_CAP6 !== 'undefined'`, 20000);
      await espera(1500);
      console.log(`\n===== ${modo.nombre} px =====`);
      totalCitas = 0; totalAfirma = 0;
      for (let n = 1; n <= 12; n++) {
        c.contexto = `M${n} @${modo.nombre}`;
        await c.evalua(`loadModule(${n}), 'ok'`);
        await espera(1300);
        await c.evalua(`(() => { document.querySelectorAll('#content-area .ejercicio-panel[hidden], #content-area .derivacion-panel[hidden]').forEach(e => e.hidden = false);
          document.querySelectorAll('#content-area details').forEach(d => d.open = true); return 1; })()`);
        await espera(400);
        const m = await c.evalua(MEDIR);
        totalCitas += m.citas; totalAfirma += m.afirma;
        const mal = m.katexError || m.katexEnPre || m.sueltos.length || m.pagina > m.ventana + 1 || m.seSalen.length || m.marcadores
          || m.vacias || m.rotos.length || m.citasSinEnlace || m.invisibles || (m.citas && !(m.aside && m.aside.visible && m.aside.entradas));
        if (mal) fallos++;
        console.log(`M${String(n).padStart(2)}: katex ${m.katex} · katex-error ${m.katexError} · katex en <pre> ${m.katexEnPre} · «$» sueltos ${m.sueltos.length}` +
          ` · ancho ${m.pagina}/${m.ventana} · se salen ${m.seSalen.length} · DATO sin sustituir ${m.marcadores}` +
          ` · afirmaciones ${m.afirma} · citas ${m.citas} (vacías ${m.vacias}, sin enlace ${m.citasSinEnlace}, enlaces rotos ${m.rotos.length}, ocultas ${m.invisibles})` +
          ` · lista del módulo ${m.aside ? (m.aside.visible ? 'visible' : 'OCULTA') + ', ' + m.aside.entradas + ' obras' : 'no hay'}` +
          `${mal ? '   <-- REVISAR ' + JSON.stringify({ s: m.sueltos, a: m.seSalen, r: m.rotos }) : ''}`);
        if (m.ejemplo) console.log(`   primera cita: ${m.ejemplo}`);
        const v = modo.nombre;
        if (n === 12) {
          const lc = await c.evalua(`(() => { const h = [...document.querySelectorAll('#content-area h3')].find(e => e.textContent.includes('Referencias citadas en este capítulo'));
            if (!h) return null; const ul = h.nextElementSibling; return { visible: h.offsetParent !== null, entradas: ul ? ul.querySelectorAll('li').length : 0, texto: ul ? ul.textContent.replace(/\\s+/g, ' ').trim().slice(0, 400) : '' }; })()`);
          console.log('   lista del capítulo:', JSON.stringify(lc));
          if (!lc || !lc.visible || !lc.entradas) fallos++;
          // Tras los verificadores (B2): la pregunta del M8 del quiz, su opción correcta y su retro, leídas en ejecución
          const q8 = await c.evalua(`(() => { const q = AUTOEVALUACIONES['cap6'].find(x => x.modulo === 8);
            const ok = q.opciones.map((o, i) => o.correcta ? i : -1).filter(i => i >= 0);
            return { correctas: ok, texto: q.opciones[ok[0]].texto.slice(0, 80), retro: q.opciones[ok[0]].retro, pista: q.pista }; })()`);
          console.log('   quiz, pregunta del M8:', JSON.stringify(q8));
          if (q8.correctas.length !== 1 || q8.correctas[0] !== 0 || /más orígenes de los que pierde/.test(q8.retro)) fallos++;
        }
      }
      console.log(`   total @${v = modo.nombre}: ${totalAfirma} afirmaciones marcadas, ${totalCitas} citas visibles`);
      const pie = await c.evalua(`(() => { const lis = [...document.querySelectorAll('li[id^="pie-"]')]; return { n: lis.length, visibles: lis.filter(l => l.offsetParent !== null).length, texto: lis.map(l => l.textContent.replace(/\\s+/g, ' ').trim().slice(0, 90)) }; })()`);
      console.log('   pie generado:', JSON.stringify(pie));
      if (!pie.n || pie.visibles !== pie.n) fallos++;
    }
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
var v;
