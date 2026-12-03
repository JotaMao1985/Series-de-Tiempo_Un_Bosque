#!/usr/bin/env node
// Verificación independiente de la R2 del cap. 6: recorre los 14 simuladores, las 2 tablas ordenables y el gráfico
// del quiz por HTTP (8766), a 1200, 800 y 375 px, con Chrome sin ventana (CDP 9280). Mide área, ejes, leyenda,
// colores por método, aria-label, lectura, desbordes y consola. Capturas en diagnostico/cap6/capturas/vR2/.
// Uso: node diagnostico/cap6/comprobaciones/vR2_recorrido.js > vR2_recorrido.out
const fs = require('fs');
const path = require('path');
const { Chrome, espera } = require('../diag/chrome');

const OUT = path.resolve(__dirname, '..', 'capturas', 'vR2');
const BASE = process.env.BASE || 'http://127.0.0.1:8766/actual/capitulo-6-pronostico-evaluacion.html';
const PUERTO = 9280;
const SOLO = process.env.SOLO ? process.env.SOLO.split(',') : null;

const AYUDANTES = `
window.__r1 = x => Math.round(x * 10) / 10;
window.__medir = function (cv) {
  const r1 = window.__r1;
  const ch = Chart.getChart(cv);
  const r = cv.getBoundingClientRect();
  const info = { aria: cv.getAttribute('aria-label'), w: r1(r.width), h: r1(r.height) };
  if (!ch) return info;
  info.area = { w: r1(ch.chartArea.width), h: r1(ch.chartArea.height) };
  info.ds = ch.data.datasets.map((d, k) => {
    const v = (d.data || []).map(x => x && typeof x === 'object' ? x.y : x).filter(x => typeof x === 'number');
    return { label: d.label, type: d.type || ch.config.type, color: d.borderColor, bg: Array.isArray(d.backgroundColor) ? [...new Set(d.backgroundColor)] : d.backgroundColor,
      fill: d.fill ?? null, n: (d.data || []).length, nn: v.length, rango: v.length ? [Math.min(...v), Math.max(...v)] : null,
      pr: Array.isArray(d.pointRadius) ? d.pointRadius.filter(x => x).length + ' pts>0' : d.pointRadius };
  });
  const ys = ch.scales.y, xs = ch.scales.x;
  info.fueraEje = ch.data.datasets.map(d => {
    const v = (d.data || []).map(x => x && typeof x === 'object' ? x.y : x).filter(x => typeof x === 'number');
    const a = v.filter(x => x > ys.max + 1e-9).length, b = v.filter(x => x < ys.min - 1e-9).length;
    return (a || b) ? d.label + ': ' + a + ' arriba, ' + b + ' abajo' : null; }).filter(Boolean);
  info.leyenda = ch.legend && ch.legend.legendItems ? ch.legend.legendItems.map(x => x.text + ' [' + (x.strokeStyle || '') + '|' + (x.fillStyle || '') + ']') : [];
  info.leyendaH = ch.legend ? r1(ch.legend.height) : 0;
  info.escalas = Object.values(ch.scales).map(s => {
    const items = s.getLabelItems ? s.getLabelItems(ch.chartArea) : [];
    const labs = items.map(it => Array.isArray(it.label) ? it.label.join('/') : String(it.label));
    const e = { id: s.id, type: s.type, min: s.min, max: s.max,
      titulo: s.options.title && s.options.title.display ? s.options.title.text : null,
      rot: s.labelRotation !== undefined ? r1(s.labelRotation) : null, rotulos: labs,
      guion: labs.filter(x => /(^|\\/)-\\d/.test(x)).length };
    if (s.isHorizontal() && items.length > 1) {
      const ctx = ch.ctx;
      const cajas = items.map(it => { ctx.save(); ctx.font = it.font.string;
        const ls = Array.isArray(it.label) ? it.label : [String(it.label)];
        const w = Math.max(...ls.map(t => ctx.measureText(t).width)); ctx.restore();
        const x = it.options.translation[0]; const al = it.options.textAlign;
        const left = al === 'left' ? x : al === 'right' ? x - w : x - w / 2; return [left, left + w]; }).sort((a, b) => a[0] - b[0]);
      let g = Infinity; for (let i = 1; i < cajas.length; i++) g = Math.min(g, cajas[i][0] - cajas[i - 1][1]);
      e.minGap = s.labelRotation ? null : r1(g);
    }
    if (!s.isHorizontal() && s.options.title && s.options.title.display) {
      // ¿cabe el título vertical? (alto del área frente al ancho del texto)
      const ctx = ch.ctx; ctx.save(); ctx.font = '11px Montserrat';
      e.tituloCabe = ctx.measureText(s.options.title.text).width <= ch.chartArea.height + 30; ctx.restore();
    }
    return e;
  });
  if (ch.config.type === 'bar') { const m0 = ch.getDatasetMeta(0); info.anchoBarra = m0.data[0] ? r1(m0.data[0].width) : null; }
  info.marca = ch.options.plugins && ch.options.plugins.marcaVertical ? ch.options.plugins.marcaVertical : null;
  return info;
};
true;`;

const R = (...pares) => pares.map(([i, v]) => ['range', i, v]);
const DM = [];
for (const r of ['auto', 'snaive', 'deriva', 'ets', 'stl']) for (const h of ['1', '6', '12']) DM.push([`${r}-h${h}`, [['select', 0, r], ['select', 1, h]]]);
const TRES = [];
for (const s of ['airpassengers', 'trm', 'nilo']) for (const m of ['rmse', 'mae', 'mape', 'mase']) TRES.push([`${s}-${m}`, [['select', 0, s], ['select', 1, m]]]);
const WINK = [];
for (const ce of [60, 80, 100, 140]) for (const an of [4, 40, 120]) WINK.push([`c${ce}-a${an}`, R([0, ce], [1, an])]);
WINK.push(['c80-a36', R([0, 80], [1, 36])]);
WINK.push(['c80-a44', R([0, 80], [1, 44])]);

const ESTADOS = {
  'residual-vs-error': [['i0', R([0, 0])], ['i2', R([0, 2])], ['i10', R([0, 10])]],
  'benchmarks': [['mase', [['select', 0, 'mase']]], ['bandas', [['check', 4, true]]],
    ['ninguno', [0, 1, 2, 3].map(i => ['check', i, false])], ['solo-media-bandas', [['check', 0, true]]],
    ['ninguno-bandas', [['check', 0, false]]]],
  'rmse-vs-mae': [['conf-i5', R([0, 5])], ['conf-i9', R([0, 9])], ['todos', [['check', 0, false]]],
    ['todos-i0', R([0, 0])], ['todos-i30', R([0, 30])], ['todos-i60', R([0, 60])], ['vuelve-conf', [['check', 0, true]]]],
  'sesgo-mape': [80, 100, 200, 220].map(f => [`f${f}`, R([0, f])]),
  'mape-cero': [100, 200, 1000, 7800, 16000, 16100, 16200].map(t => [`tope${t}`, R([0, t])]),
  'cambio-escala': [-3, -1, 0, 1].map(e => [`exp${e}`, R([0, e])]),
  'fuga-cv': [['log', [['check', 0, true]]], ['vuelve-lineal', [['check', 0, false]]]],
  'seleccion-prueba': [['aicc', [['check', 0, true]]]],
  'origen-movil': [['i30', R([0, 30])], ['i60', R([0, 60])], ['acercar-i60', [['check', 2, true]]], ['acercar-i0', R([0, 0])],
    ['acercar-desl-i0', [['check', 0, true]]], ['acercar-desl-i60', R([0, 60])], ['desl-i60', [['check', 2, false]]],
    ['desl-sinbanda', [['check', 1, false]]]],
  'error-por-horizonte': [['todos', [0, 1, 2, 3, 4, 5, 6, 7].map(i => ['check', i, true])], ['todos-desl', [['check', 8, true]]],
    ['ninguno', [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => ['check', i, false])]],
  'diebold-mariano': DM,
  'winkler': WINK,
  'cobertura': [['n80', [['select', 0, '80']]], ['n80-todos', [0, 1, 2, 3, 4, 5, 6, 7].map(i => ['check', i, true])],
    ['n95-todos', [['select', 0, '95']]], ['ninguno', [0, 1, 2, 3, 4, 5, 6, 7].map(i => ['check', i, false])],
    ['n95-sarima-snaive', [['check', 2, true], ['check', 6, true]]]],
  'tres-casos': TRES,
};

async function aplicar(c, sim, acciones) {
  for (const [tipo, idx, val] of acciones) {
    const ix = JSON.stringify(idx), v = JSON.stringify(val);
    const cuerpo = {
      range: `const i = raiz.querySelectorAll('input[type=range]')[${ix}]; i.value = ${v}; i.dispatchEvent(new Event('input', { bubbles: true }));`,
      select: `const s = raiz.querySelectorAll('select')[${ix}]; s.value = ${v}; s.dispatchEvent(new Event('change', { bubbles: true }));`,
      check: `const k = raiz.querySelectorAll('input[type=checkbox]')[${ix}]; if (k.checked !== ${v}) { k.checked = ${v}; k.dispatchEvent(new Event('change', { bubbles: true })); }`,
    }[tipo];
    await c.evalua(`(() => { const raiz = document.querySelector('[data-simulador="${sim}"]'); ${cuerpo} return 1; })()`);
    await espera(80);
  }
  await espera(200);
}

const ESTADO_SIM = sim => `(() => {
  const raiz = document.querySelector('[data-simulador="${sim}"]');
  const p = raiz.querySelector('.simulador-lectura');
  return { lectura: p ? p.textContent.replace(/\\s+/g, ' ').trim() : null,
    outputs: [...raiz.querySelectorAll('output')].map(o => o.textContent),
    checks: [...raiz.querySelectorAll('input[type=checkbox]')].map(k => (k.closest('label')?.textContent.trim() || k.id) + '=' + k.checked),
    alturas: [...raiz.querySelectorAll('.grafico-wrapper')].map(g => Math.round(g.getBoundingClientRect().height)),
    sw: raiz.scrollWidth, cw: raiz.clientWidth,
    g: [...raiz.querySelectorAll('canvas')].map(cv => window.__medir(cv)) };
})()`;

async function captura(c, sel, archivo) {
  const rect = await c.evalua(`(() => { const el = document.querySelector(${JSON.stringify(sel)}); if (!el) return null;
    el.scrollIntoView({ behavior: 'instant', block: 'start' }); const r = el.getBoundingClientRect();
    return { x: r.left + window.scrollX, y: r.top + window.scrollY, w: r.width, h: r.height }; })()`);
  if (!rect) return;
  await espera(150);
  const r = await c.enviar('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true,
    clip: { x: Math.max(0, rect.x - 4), y: Math.max(0, rect.y - 4), width: rect.w + 8, height: rect.h + 8, scale: 1 } });
  fs.writeFileSync(path.join(OUT, archivo), Buffer.from(r.data, 'base64'));
}

const QUITAR_FIJOS = `(() => { if (!document.getElementById('quitar-fijos')) { const st = document.createElement('style'); st.id = 'quitar-fijos';
  st.textContent = 'header.usta-header{position:static!important} #sidebarToggle,#scrollToTopBtn{visibility:hidden!important}'; document.head.appendChild(st); } return 1; })()`;

const MODULO_DE = { 'residual-vs-error': 1, 'benchmarks': 2, 'rmse-vs-mae': 3, 'sesgo-mape': 4, 'mape-cero': 4, 'cambio-escala': 5,
  'fuga-cv': 6, 'seleccion-prueba': 6, 'origen-movil': 7, 'error-por-horizonte': 7, 'diebold-mariano': 8, 'winkler': 9,
  'cobertura': 9, 'tres-casos': 10 };
const CAPTURAR = new Set(['inicial', 'bandas', 'todos-i60', 'tope100', 'tope1000', 'tope16200', 'exp0', 'exp-3', 'log', 'aicc', 'acercar-i60',
  'acercar-desl-i60', 'todos-desl', 'c80-a40', 'c140-a4', 'c100-a40', 'n80', 'n95-todos', 'nilo-rmse', 'trm-mase', 'auto-h12', 'f200']);

async function main() {
  fs.mkdirSync(OUT, { recursive: true });
  const c = await Chrome.lanzar(PUERTO);
  const res = { base: BASE, fecha: new Date().toISOString(), anchos: {} };
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable'); await c.enviar('Log.enable');
    for (const modo of [{ n: '1200', width: 1200, height: 1000, dsf: 1, mobile: false },
                        { n: '800', width: 800, height: 1000, dsf: 1, mobile: false },
                        { n: '375', width: 375, height: 812, dsf: 2, mobile: true }]) {
      c.contexto = 'carga ' + modo.n;
      await c.enviar('Emulation.setDeviceMetricsOverride', { width: modo.width, height: modo.height, deviceScaleFactor: modo.dsf, mobile: modo.mobile });
      await c.enviar('Page.navigate', { url: BASE + '#modulo-1' });
      await espera(600);
      await c.esperaHasta("typeof courseData !== 'undefined' && typeof Chart !== 'undefined' && typeof loadModule === 'function' && typeof renderMathInElement === 'function'", 30000);
      await c.evalua('document.fonts.ready.then(() => 1)');
      await c.evalua('(() => { Chart.defaults.animation = false; return 1; })()');
      await c.evalua(AYUDANTES);
      const A = res.anchos[modo.n] = { sims: {}, modulos: {} };
      let modActual = null;
      for (const sim of Object.keys(ESTADOS)) {
        if (SOLO && !SOLO.includes(sim)) continue;
        const n = MODULO_DE[sim];
        if (n !== modActual) {
          c.contexto = `M${n} ${modo.n}`;
          await c.evalua(`loadModule(${n}), 1`); await espera(900); await c.evalua(QUITAR_FIJOS);
          await c.evalua(`window.scrollTo(0,0), 1`);
          A.modulos[n] = await c.evalua(`({ docSw: document.documentElement.scrollWidth, iw: innerWidth,
            iconos: [...mainContent.querySelectorAll('.simulador h4 i')].map(i => { const cs = getComputedStyle(i, '::before'); return i.className + ' → ' + JSON.stringify(cs.content) + ' w=' + Math.round(i.getBoundingClientRect().width); }) })`);
          modActual = n;
        }
        c.contexto = `${sim} ${modo.n}`;
        const lista = [['inicial', []], ...ESTADOS[sim]];
        A.sims[sim] = [];
        for (const [nombre, acc] of lista) {
          await aplicar(c, sim, acc);
          const e = await c.evalua(ESTADO_SIM(sim));
          e.estado = nombre;
          e.docSw = await c.evalua('document.documentElement.scrollWidth');
          A.sims[sim].push(e);
          if (CAPTURAR.has(nombre) || (nombre === 'inicial')) await captura(c, `[data-simulador="${sim}"]`, `${sim}-${nombre}-${modo.n}.png`);
        }
      }
      // Gráfico del quiz (M12) y tablas (M8, M10)
      if (!SOLO || SOLO.includes('quiz')) {
        c.contexto = `M12 ${modo.n}`;
        await c.evalua('loadModule(12), 1'); await espera(1000); await c.evalua(QUITAR_FIJOS);
        A.quiz = await c.evalua(`[...mainContent.querySelectorAll('.quiz-grafico canvas')].map(cv => Object.assign({ alto: cv.parentNode.getBoundingClientRect().height }, window.__medir(cv)))`);
        await captura(c, '.quiz-grafico', `quiz-grafico-${modo.n}.png`);
      }
      if (!SOLO || SOLO.includes('tablas')) {
        A.tablas = {};
        for (const [n, id] of [[8, 'backtest'], [10, 'nilo']]) {
          c.contexto = `tabla ${id} ${modo.n}`;
          await c.evalua(`loadModule(${n}), 1`); await espera(900); await c.evalua(QUITAR_FIJOS);
          const cols = await c.evalua(`document.querySelectorAll('[data-ranking="${id}"] thead .tabla-ranking-boton').length`);
          A.tablas[id] = [];
          for (let k = 0; k < cols; k++) {
            await c.evalua(`document.querySelectorAll('[data-ranking="${id}"] thead .tabla-ranking-boton')[${k}].click(), 1`);
            await espera(120);
            A.tablas[id].push(await c.evalua(`(() => { const r = document.querySelector('[data-ranking="${id}"]');
              const m = r.querySelector('.tabla-ranking-marco');
              return { col: r.querySelectorAll('thead .tabla-ranking-boton')[${k}].textContent.trim(),
                orden: [...r.querySelectorAll('tbody tr')].map(tr => tr.cells[1].textContent.trim()),
                destacada: [...r.querySelectorAll('tbody tr.destacada')].map(tr => tr.cells[1].textContent.trim()),
                estado: r.querySelector('.tabla-ranking-estado').textContent.trim(),
                desplaza: m.scrollWidth > m.clientWidth + 1, sw: m.scrollWidth, cw: m.clientWidth,
                descripcion: (r.querySelector('.tabla-ranking-pie')?.textContent || '').trim().slice(0, 300) }; })()`));
          }
          await captura(c, `[data-ranking="${id}"]`, `tabla-${id}-${modo.n}.png`);
        }
      }
    }
    res.eventos = c.eventos;
  } finally { await c.cerrar(); }
  fs.writeFileSync(path.join(__dirname, 'vR2_recorrido.json'), JSON.stringify(res, null, 1));
  console.log('eventos de consola:', JSON.stringify(res.eventos || [], null, 1));
}
main().catch(e => { console.error(e); process.exit(1); });
