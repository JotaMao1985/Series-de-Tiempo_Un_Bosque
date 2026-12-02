#!/usr/bin/env node
// R1 del capítulo 6 · revisión por HTTP de los módulos, a 1200 y 375 px (adaptado de
// diagnostico/cap5/comprobaciones/r1_revisa.js). Levanta su propio servidor (8765) y su Chrome sin ventana
// (CDP 9278), recorre los doce módulos y mide: errores de consola, .katex-error, «$» sin renderizar, KaTeX
// dentro de <pre> y desbordamiento horizontal, con los paneles plegados abiertos. Comprueba además las
// lecturas de los simuladores que cambiaron (mape-cero, fuga-cv, seleccion-prueba, tres-casos con el Nilo),
// que los segundos de la prosa y del quiz salen de los datos, y guarda capturas de lo tocado.
// Uso: node diagnostico/cap6/comprobaciones/r1_revisa.js > diagnostico/cap6/comprobaciones/r1_revisa.out
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const { Chrome, espera } = require('../diag/chrome');

const RAIZ = path.resolve(__dirname, '..', '..', '..');
const OUT = path.resolve(__dirname, '..', 'capturas', 'r1');
const PUERTO_HTTP = 8765, PUERTO_CDP = 9278;
const BASE = `http://127.0.0.1:${PUERTO_HTTP}/capitulo-6-pronostico-evaluacion.html`;
const EVJ = JSON.parse(fs.readFileSync(path.join(RAIZ, 'precalculo', 'salidas', 'cap6_evaluacion.json'), 'utf8'));
const SEG = Object.fromEntries(EVJ.backtest.tabla.map(z => [z.id, z.segundos]));
const SEG_AUTO = SEG.auto.toFixed(2), SEG_SARIMA = SEG.sarima.toFixed(2);

async function capturar(c, sel, archivo, indice = 0) {
  const rect = await c.evalua(`(() => { const el = document.querySelectorAll(${JSON.stringify(sel)})[${indice}];
    if (!el) return null; el.scrollIntoView({ behavior: 'instant', block: 'start' });
    const r = el.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; })()`);
  if (!rect) { console.log('   (sin elemento para ' + archivo + ')'); return; }
  await espera(1000);
  const r = await c.enviar('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true,
    clip: { x: Math.max(0, rect.x - 6), y: Math.max(0, rect.y - 6), width: rect.w + 12, height: rect.h + 12, scale: 1 } });
  fs.writeFileSync(path.join(OUT, archivo), Buffer.from(r.data, 'base64'));
}

// índice del primer elemento de `sel` cuyo texto contiene `aguja`
const indice = (c, sel, aguja) => c.evalua(`[...document.querySelectorAll(${JSON.stringify(sel)})].findIndex(e => e.textContent.includes(${JSON.stringify(aguja)}))`);

const MEDIR = `(() => {
  const m = document.getElementById('content-area') || document.querySelector('main');
  const sueltos = [];
  const w = document.createTreeWalker(m, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) {
    const p = n.parentElement; if (!p || p.closest('pre, code, script, style, .katex, textarea')) continue;
    if (/\\$[^$]/.test(n.textContent) || /\\\\(frac|phi|theta|rho|sqrt|sum|hat|nabla|sigma|alpha|text)/.test(n.textContent)) sueltos.push(n.textContent.trim().slice(0, 80));
  }
  const anchos = [...m.querySelectorAll('table, pre, .katex-display, .formula, canvas, .note, .warning, .definition, .diagram')]
    .filter(e => e.offsetParent !== null)
    .filter(e => { const r = e.getBoundingClientRect(); return r.right > innerWidth + 1 && !e.closest('pre') && getComputedStyle(e).overflowX === 'visible'
      && ![...(function*(){ let a = e.parentElement; while (a && a !== m) { yield a; a = a.parentElement; } })()].some(a => /auto|scroll|hidden/.test(getComputedStyle(a).overflowX)); })
    .map(e => e.tagName + '.' + e.className.toString().slice(0, 30));
  return { katexError: m.querySelectorAll('.katex-error').length, katex: m.querySelectorAll('.katex').length,
    katexEnPre: m.querySelectorAll('pre .katex').length, sueltos, pagina: document.documentElement.scrollWidth, ventana: innerWidth,
    seSalen: anchos, bloques: m.querySelectorAll('pre code').length, simuladores: m.querySelectorAll('[data-simulador]').length,
    graficos: [...m.querySelectorAll('canvas')].filter(cv => Chart.getChart(cv)).length, lienzos: m.querySelectorAll('canvas').length,
    marcadores: (m.innerHTML.match(/<!--DATO/g) || []).length,
    rankings: [...m.querySelectorAll('.tabla-ranking-marco')].map(mk => mk.clientWidth + '/' + mk.scrollWidth),
    rankingsQueDesbordan: [...m.querySelectorAll('.tabla-ranking-marco')].filter(mk => mk.scrollWidth > mk.clientWidth + 1).length };
})()`;

const LECTURA = sim => `(() => { const r = document.querySelector('[data-simulador="${sim}"]');
  return r ? r.querySelector('.simulador-lectura').textContent.replace(/\\s+/g, ' ').trim() : null; })()`;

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
        // abrir los paneles plegados (derivaciones, pistas y soluciones) para medirlos también
        await c.evalua(`(() => { document.querySelectorAll('#content-area .ejercicio-panel[hidden], #content-area .derivacion-panel[hidden]').forEach(e => e.hidden = false);
          document.querySelectorAll('#content-area details').forEach(d => d.open = true); return 1; })()`);
        await espera(400);
        const m = await c.evalua(MEDIR);
        // a 375 px las tablas ordenables se desplazan dentro de su marco a propósito; a 1200, no deben
        const mal = m.katexError || m.katexEnPre || m.sueltos.length || m.pagina > m.ventana + 1 || m.seSalen.length || m.marcadores
          || (modo.width >= 1200 && m.rankingsQueDesbordan);
        if (mal) fallos++;
        console.log(`M${String(n).padStart(2)}: katex ${m.katex} · katex-error ${m.katexError} · katex en <pre> ${m.katexEnPre} · «$» sueltos ${m.sueltos.length}` +
          ` · ancho de página ${m.pagina}/${m.ventana} · elementos que se salen ${m.seSalen.length} · bloques ${m.bloques} · simuladores ${m.simuladores}` +
          ` · gráficos ${m.graficos}/${m.lienzos} · marcadores DATO sin sustituir ${m.marcadores}` +
          (m.rankings.length ? ` · tablas ordenables (marco/contenido) ${m.rankings.join(', ')}` : '') +
          `${mal ? '   <-- REVISAR ' + JSON.stringify({ s: m.sueltos, a: m.seSalen }) : ''}`);
        const v = modo.nombre;
        const desliza = (sim, k, valor) => c.evalua(`(() => { const i = document.querySelectorAll('[data-simulador="${sim}"] input[type=range]')[${k}];
          i.value = ${valor}; i.dispatchEvent(new Event('input', { bubbles: true })); return 1; })()`);
        const elige = (sim, k, valor) => c.evalua(`(() => { const s = document.querySelectorAll('[data-simulador="${sim}"] select')[${k}];
          s.value = ${JSON.stringify(String(valor))}; s.dispatchEvent(new Event('change', { bubbles: true })); return s.value; })()`);
        const texto = aguja => c.evalua(`document.getElementById('content-area').textContent.includes(${JSON.stringify(aguja)})`);
        if (n === 1) await capturar(c, '#content-area .note', `m1-aicc-${v}.png`, await indice(c, '#content-area .note', 'mismos datos'));
        if (n === 2) await capturar(c, '#content-area .note', `m2-arima-${v}.png`, await indice(c, '#content-area .note', 'los cuatro son casos'));
        if (n === 3) await capturar(c, '#content-area .note', `m3-biasadj-${v}.png`, await indice(c, '#content-area .note', 'biasadj'));
        if (n === 4) {
          for (const t of [100, 16200]) {
            await desliza('mape-cero', 0, t); await espera(500);
            console.log(`   mape-cero tope ${t}:`, await c.evalua(LECTURA('mape-cero')));
          }
          await capturar(c, '#content-area pre', `m4-python-${v}.png`, 1);
        }
        if (n === 5) await capturar(c, '#content-area .note', `m5-q-${v}.png`, await indice(c, '#content-area .note', 'primer'));
        if (n === 6) {
          console.log('   fuga-cv:', await c.evalua(LECTURA('fuga-cv')));
          console.log('   seleccion-prueba:', await c.evalua(LECTURA('seleccion-prueba')));
          await capturar(c, '#content-area .diagram', `m6-tabla-fuga-${v}.png`, await indice(c, '#content-area .diagram', 'Optimismo del origen'));
          await capturar(c, '#content-area p', `m6-lectura-${v}.png`, await indice(c, '#content-area p', 'no es el del eslogan'));
        }
        if (n === 7) await capturar(c, '[data-simulador="origen-movil"]', `m7-origen-movil-${v}.png`);
        if (n === 8) {
          console.log(`   M8: «${SEG_AUTO} s» de los datos en la prosa: ${await texto(SEG_AUTO)}; «${SEG_SARIMA}»: ${await texto(SEG_SARIMA)};` +
            ` queda «mismo modelo con otro nombre»: ${await texto('mismo modelo con otro nombre')}`);
          await capturar(c, '#content-area .warning', `m8-segundos-${v}.png`, await indice(c, '#content-area .warning', 'segundos'));
          await capturar(c, '#content-area p', `m8-auto-${v}.png`, await indice(c, '#content-area p', 'no se distingue de él'));
        }
        if (n === 9) await capturar(c, '#content-area .diagram', `m9-tabla-${v}.png`, await indice(c, '#content-area .diagram', 'Deriva'));
        if (n === 10) {
          await elige('tres-casos', 0, 'nilo'); await espera(600);
          console.log('   tres-casos Nilo:', await c.evalua(LECTURA('tres-casos')));
          await capturar(c, '[data-simulador="tres-casos"]', `m10-tres-casos-nilo-${v}.png`);
          await capturar(c, '.tabla-ranking', `m10-ranking-nilo-${v}.png`, 0);
          await capturar(c, '#content-area p', `m10-escalon-${v}.png`, await indice(c, '#content-area p', 'La duda que dejó'));
        }
        if (n === 12) {
          const q = await c.evalua(`(() => { const Q = AUTOEVALUACIONES['cap6'];
            return [Q[2].opciones[2].retro, Q[2].opciones[3].texto, Q[3].opciones[0].retro, Q[6].opciones[0].texto, Q[7].opciones[2].texto]; })()`);
          q.forEach((t, k) => console.log(`   quiz ${['Q3 c retro', 'Q3 d', 'Q4 a retro', 'Q7 clave', 'Q8 clave'][k]}: ${t.slice(0, 170)}`));
          console.log('   quiz Q7 con los segundos de los datos:', q[3].includes(SEG_AUTO) && q[3].includes(SEG_SARIMA));
          if (v === '1200') await capturar(c, '#c6e1-sol', `m12-ej1-solucion-${v}.png`);
          await capturar(c, '#content-area .note', `m12-lecturas-${v}.png`, await indice(c, '#content-area .note', 'Para este capítulo'));
        }
      }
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
