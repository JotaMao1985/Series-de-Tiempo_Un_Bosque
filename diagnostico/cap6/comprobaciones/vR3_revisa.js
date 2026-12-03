#!/usr/bin/env node
// vR3 · verificación independiente de la R3 del cap. 6, por HTTP (8766) y Chrome sin ventana (9280).
// Los 12 módulos a 1200 y 375 px con paneles abiertos: errores de consola, .katex-error, $ sueltos,
// \text roto (tabulador o «ext» pegado en la fuente TeX), desbordes; el simulador tres-casos con MASE.
// Uso: node diagnostico/cap6/comprobaciones/vR3_revisa.js http://127.0.0.1:8766/capitulo-6-pronostico-evaluacion.html
const { Chrome, espera } = require('../diag/chrome');
const URL = process.argv[2];
(async () => {
  const c = await Chrome.lanzar(9280);
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable'); await c.enviar('Log.enable');
    for (const [w, h, dsf, mob] of [[1200, 1000, 1, false], [375, 812, 2, true]]) {
      await c.enviar('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: dsf, mobile: mob });
      await c.enviar('Page.navigate', { url: URL });
      await espera(800);
      await c.esperaHasta("typeof courseData !== 'undefined' && typeof Chart !== 'undefined' && typeof katex !== 'undefined'", 30000);
      let total = { sims: 0 };
      for (let n = 1; n <= 12; n++) {
        c.contexto = `${w} M${n}`;
        await c.evalua(`loadModule(${n}), 1`); await espera(1200);
        // abrir todo lo plegado y volver a pasar KaTeX por lo abierto
        await c.evalua(`(() => { document.querySelectorAll('#main-content [hidden]').forEach(e => { if (!e.closest('.quiz')) e.hidden = false; });
          document.querySelectorAll('#main-content details').forEach(d => d.open = true);
          if (typeof renderMathInElement === 'function') renderMathInElement(mainContent, { delimiters: [
            { left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false });
          return 1; })()`);
        await espera(400);
        const r = await c.evalua(`(() => {
          const mc = mainContent;
          const kerr = mc.querySelectorAll('.katex-error').length;
          const sueltos = []; const tw = document.createTreeWalker(mc, NodeFilter.SHOW_TEXT);
          while (tw.nextNode()) { const t = tw.currentNode; const p = t.parentElement;
            if (p.closest('pre, code, script, style, .katex, textarea')) continue;
            if (t.nodeValue.includes('$')) sueltos.push(t.nodeValue.trim().slice(0, 80)); }
          const anots = [...mc.querySelectorAll('.katex annotation')].map(a => a.textContent);
          const tab = anots.filter(s => /\\t/.test(s) && /[\\t]/.test(s) && s.includes('\\t'));
          const rotos = anots.filter(s => s.includes('\\t') || /(^|[^\\\\a-zA-Z])ext\\{/.test(s));
          const visibles = [...mc.querySelectorAll('.katex-html')].map(k => k.textContent).filter(s => /ext[A-Z{]|\\t/.test(s));
          const titulo = mc.querySelector('h2')?.textContent.trim();
          return { titulo, kerr, sueltos, tabs: rotos.slice(0, 5), visibles: visibles.slice(0, 5), nkatex: anots.length,
            sims: mc.querySelectorAll('[data-simulador]').length, desborde: document.documentElement.scrollWidth - window.innerWidth,
            ciclo: mc.querySelectorAll('.ciclo [role=tab], .ciclo-etapa, .ciclo button').length };
        })()`);
        total.sims += r.sims;
        console.log(`${w} M${n} ${r.titulo} | katex ${r.nkatex} err ${r.kerr} | $ sueltos ${r.sueltos.length} ${JSON.stringify(r.sueltos.slice(0, 3))} | \\text roto ${r.tabs.length} ${JSON.stringify(r.tabs)} vis ${JSON.stringify(r.visibles)} | sims ${r.sims} | desborde ${r.desborde}px | ciclo ${r.ciclo}`);
        if (n === 10) {
          for (const serie of ['airpassengers', 'trm', 'nilo']) {
            const t = await c.evalua(`(async () => {
              const raiz = document.querySelector('[data-simulador="tres-casos"]');
              const sels = [...raiz.querySelectorAll('select')];
              const s1 = sels.find(s => [...s.options].some(o => o.value === '${serie}'));
              const s2 = sels.find(s => [...s.options].some(o => o.value === 'mase'));
              s1.value = '${serie}'; s1.dispatchEvent(new Event('change', { bubbles: true }));
              s2.value = 'mase'; s2.dispatchEvent(new Event('change', { bubbles: true }));
              await new Promise(r => setTimeout(r, 400));
              return raiz.querySelector('.simulador-lectura').innerText.replace(/\\n+/g, ' | ') + ' || aria: ' + raiz.querySelector('canvas').getAttribute('aria-label');
            })()`);
            console.log(`   tres-casos ${serie} MASE: ${t}`);
          }
          const pos = await c.evalua(`(() => { const mc = mainContent;
            return [...mc.querySelectorAll('h3, [data-simulador], .warning > p > strong:first-child, .code-tabs, table')].map(e =>
              e.matches('[data-simulador]') ? 'SIM:' + e.dataset.simulador : e.matches('.code-tabs') ? 'BLOQUE' : e.tagName === 'TABLE' ? 'tabla' : e.textContent.trim().slice(0, 60)); })()`);
          console.log('   orden M10:', pos.join(' → '));
        }
      }
      console.log(`${w}: simuladores en total ${total.sims}`);
    }
    console.log('consola:', JSON.stringify(c.eventos));
  } finally { await c.cerrar(); }
})().then(() => process.exit(0)).catch(e => { console.error(e); process.exit(1); });
