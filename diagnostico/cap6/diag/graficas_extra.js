#!/usr/bin/env node
// Cap. 6: (1) iconos de Font Awesome 6.0.0 que no se dibujan, en los 12 módulos, a 1200 px (como
// diagnostico/cap5/diag/graficas_iconos.js); (2) las dos tablas .tabla-ranking ordenadas por cada columna: orden de
// las filas, fila destacada, fila ganadora, celdas «mejor», región de estado; capturas a 1200 y 375 px;
// (3) el gráfico del quiz: aria-label y medidas.
// Uso: node diagnostico/cap6/diag/graficas_extra.js > diagnostico/cap6/diag/graficas_extra.out
const fs = require('fs');
const path = require('path');
const { Chrome, espera } = require('./chrome');
const BASE = process.env.BASE || 'http://127.0.0.1:8769/capitulo-6-pronostico-evaluacion.html';
const OUT = path.resolve(__dirname, '..', 'capturas');

async function captura(c, sel, archivo, indice = 0) {
  const rect = await c.evalua(`(() => { const el = document.querySelectorAll(${JSON.stringify(sel)})[${indice}]; if (!el) return null;
    el.scrollIntoView({ behavior: 'instant', block: 'start' }); const r = el.getBoundingClientRect();
    return { x: r.left + window.scrollX, y: r.top + window.scrollY, w: r.width, h: r.height }; })()`);
  if (!rect) return;
  await espera(200);
  const r = await c.enviar('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true,
    clip: { x: Math.max(0, rect.x - 6), y: Math.max(0, rect.y - 6), width: rect.w + 12, height: rect.h + 12, scale: 1 } });
  fs.writeFileSync(path.join(OUT, archivo), Buffer.from(r.data, 'base64'));
}

(async () => {
  const c = await Chrome.lanzar(9279);
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable');
    for (const [ancho, alto, dsf, movil] of [[1200, 1000, 1, false], [375, 812, 2, true]]) {
      await c.enviar('Emulation.setDeviceMetricsOverride', { width: ancho, height: alto, deviceScaleFactor: dsf, mobile: movil });
      await c.enviar('Page.navigate', { url: BASE + '#modulo-1' });
      await espera(600);
      await c.esperaHasta("typeof courseData !== 'undefined' && typeof Chart !== 'undefined'", 30000);
      await c.evalua('document.fonts.ready.then(() => 1)');
      await c.evalua(`(() => { Chart.defaults.animation = false; const st = document.createElement('style');
        st.textContent = 'header.usta-header{position:static!important} #sidebarToggle,#scrollToTopBtn{visibility:hidden!important}';
        document.head.appendChild(st); return 1; })()`);
      if (ancho === 1200) {
        const vacios = {};
        for (let n = 1; n <= 12; n++) {
          await c.evalua(`loadModule(${n}), 1`); await espera(900);
          const r = await c.evalua(`[...document.querySelectorAll('#main-content i[class*="fa-"], .usta-header i[class*="fa-"], aside i[class*="fa-"]')].map(i => {
            const cont = getComputedStyle(i, '::before').content;
            return { cls: i.className, cont, w: Math.round(i.getBoundingClientRect().width), en: (i.closest('h4,h3,button') || {}).textContent?.trim().slice(0, 60) || '' };
          }).filter(x => !x.cont || x.cont === 'none' || x.cont === '""' || x.cont === 'normal')`);
          r.forEach(x => { vacios[x.cls] = vacios[x.cls] || []; vacios[x.cls].push(`M${n}: ${x.en}`); });
        }
        console.log('### iconos vacíos (1200 px)\n' + JSON.stringify(vacios, null, 1));
      }
      // Tablas ordenables
      for (const [n, id] of [[8, 'backtest'], [10, 'nilo']]) {
        await c.evalua(`loadModule(${n}), 1`); await espera(1000);
        const columnas = await c.evalua(`[...document.querySelectorAll('.tabla-ranking[data-ranking="${id}"] thead th[data-clave]')].map(th => th.dataset.clave)`);
        console.log(`\n### tabla ${id} (M${n}) a ${ancho} px · columnas ${columnas.join(', ')}`);
        const medida = await c.evalua(`(() => { const m = document.querySelector('.tabla-ranking[data-ranking="${id}"] .tabla-ranking-marco');
          const t = m.querySelector('table'); return { marcoCw: m.clientWidth, tablaSw: t.scrollWidth, desplaza: m.scrollWidth > m.clientWidth + 1,
          ox: getComputedStyle(m).overflowX, caption: t.caption ? t.caption.textContent.replace(/\\s+/g, ' ').trim() : null,
          pie: document.querySelector('.tabla-ranking[data-ranking="${id}"] .tabla-ranking-pie').textContent.replace(/\\s+/g, ' ').trim() }; })()`);
        console.log(JSON.stringify(medida));
        if (ancho === 1200 || ancho === 375) await captura(c, `.tabla-ranking[data-ranking="${id}"]`, `m${n}-tabla-${id}-inicial-${ancho}.png`);
        for (const col of columnas) {
          const r = await c.evalua(`(() => { const raiz = document.querySelector('.tabla-ranking[data-ranking="${id}"]');
            const b = raiz.querySelector('th[data-clave="${col}"] button'); if (b) b.click();
            const filas = [...raiz.querySelectorAll('tbody tr')].map(tr => ({ cls: tr.className, celdas: [...tr.children].map(td => td.textContent.trim()),
              mejor: [...tr.querySelectorAll('.mejor')].map(td => td.textContent.trim()) }));
            return { estado: raiz.querySelector('.tabla-ranking-estado').textContent, filas,
              ariaSort: [...raiz.querySelectorAll('thead th')].map(th => th.dataset.clave + ':' + th.getAttribute('aria-sort')).join(' ') }; })()`);
          console.log(`- por ${col}: ${r.estado}`);
          r.filas.forEach(f => console.log(`    ${f.cls.padEnd(19)} ${f.celdas.join(' | ')}${f.mejor.length ? '   ← mejor: ' + f.mejor.join(',') : ''}`));
          if (['segundos', 'cob95', 'movil'].includes(col)) await captura(c, `.tabla-ranking[data-ranking="${id}"]`, `m${n}-tabla-${id}-${col}-${ancho}.png`);
        }
      }
      // Gráfico del quiz
      await c.evalua(`loadModule(12), 1`); await espera(1200);
      const q = await c.evalua(`[...document.querySelectorAll('.quiz-grafico canvas')].map(cv => { const ch = Chart.getChart(cv); const r = cv.getBoundingClientRect();
        return { aria: cv.getAttribute('aria-label'), role: cv.getAttribute('role'), w: Math.round(r.width), h: Math.round(r.height),
          area: ch ? [Math.round(ch.chartArea.width), Math.round(ch.chartArea.height)] : null,
          y: ch ? [ch.scales.y.min, ch.scales.y.max, ch.scales.y.ticks.map(t => t.label).join(',')] : null,
          leyenda: ch ? ch.legend.legendItems.map(i => i.text) : null }; })`);
      console.log(`\n### gráfico del quiz a ${ancho} px\n` + JSON.stringify(q));
      const nq = await c.evalua(`document.querySelectorAll('.quiz-grafico').length`);
      for (let k = 0; k < nq; k++) await captura(c, '.quiz-grafico', `m12-quiz-grafico${k + 1}-${ancho}.png`, k);
    }
    console.log('\neventos de consola:', JSON.stringify(c.eventos));
  } finally { await c.cerrar(); }
})().then(() => process.exit(0)).catch(e => { console.error(e); process.exit(1); });
