#!/usr/bin/env node
// Verificador B · R4 cap. 6, segunda lectura: el ítem del M8 del quiz del capítulo, por HTTP.
// Servidor propio 8767 y Chrome sin ventana en CDP 9281 (se cierran al final). Lee el ítem de los datos de la
// página (AUTOEVALUACIONES.cap6), recuenta gana / pierde / empata con BT.tabla, carga el M12, busca el ítem en el
// DOM, pulsa cada opción y lee la retroalimentación que se ve. También la tabla del M8 y el párrafo de los empates.
// Uso: node diagnostico/cap6/comprobaciones/vR4B_quiz.js > diagnostico/cap6/comprobaciones/vR4B_quiz.out
const path = require('path');
const { spawn } = require('child_process');
const { Chrome, espera } = require('../diag/chrome');

const RAIZ = path.resolve(__dirname, '..', '..', '..');
const BASE = 'http://127.0.0.1:8767/capitulo-6-pronostico-evaluacion.html';

(async () => {
  const srv = spawn('python3', ['-m', 'http.server', '8767', '--bind', '127.0.0.1', '--directory', path.join(RAIZ, 'Htmls_Series')], { stdio: 'ignore' });
  await espera(1200);
  const c = await Chrome.lanzar(9281);
  try {
    await c.enviar('Page.enable'); await c.enviar('Runtime.enable'); await c.enviar('Log.enable');
    await c.enviar('Emulation.setDeviceMetricsOverride', { width: 1200, height: 1000, deviceScaleFactor: 1, mobile: false });
    await c.enviar('Page.navigate', { url: BASE });
    await c.esperaHasta(`typeof loadModule === 'function' && typeof DATOS_CAP6 !== 'undefined'`, 20000);
    await espera(1500);
    // M8: tabla y párrafos
    c.contexto = 'M8';
    await c.evalua(`loadModule(8), 'ok'`); await espera(1500);
    console.log('M8 · fila de auto.arima en la tabla:', await c.evalua(`[...document.querySelectorAll('#content-area tr')].map(t => t.textContent.replace(/\\s+/g,' ').trim()).find(t => /^auto\\.arima/.test(t))`));
    console.log('M8 · frases de los empates:', JSON.stringify(await c.evalua(`[...document.querySelectorAll('#content-area p')].map(p => p.textContent.replace(/\\s+/g,' ').trim()).filter(t => /empat|pierde/.test(t)).map(t => t.slice(0, 260))`), null, 1));
    // M12: el quiz
    c.contexto = 'M12';
    await c.evalua(`loadModule(12), 'ok'`); await espera(2000);
    const datos = await c.evalua(`(() => {
      const it = AUTOEVALUACIONES.cap6.find(q => q.modulo === 8 && /Qué se reporta/.test(q.pregunta));
      const rA = BT.tabla.find(z => z.id === 'sarima').rmse_origenes, rB = BT.tabla.find(z => z.id === 'auto').rmse_origenes;
      return { n: rA.length, gana: rA.filter((v, i) => v < rB[i]).length, pierde: rA.filter((v, i) => v > rB[i]).length,
        empata: rA.filter((v, i) => v === rB[i]).length, airline: (BT.modelos_auto || []),
        pista: it.pista, opciones: it.opciones.map(o => ({ correcta: o.correcta, texto: o.texto, retro: o.retro })) };
    })()`);
    console.log('\nrecuento desde BT.tabla:', datos.n, 'orígenes · gana', datos.gana, '· pierde', datos.pierde, '· empata', datos.empata);
    console.log('pista:', datos.pista);
    datos.opciones.forEach((o, i) => console.log(`opción ${i + 1} ${o.correcta ? '(CORRECTA)' : ''}: ${o.texto}\n   retro: ${o.retro}`));
    // en el DOM: localizar el ítem y pulsar cada opción
    const dom = await c.evalua(`(async () => {
      const q = document.querySelector('[data-quiz="cap6"]');
      if (!q) return 'sin contenedor del quiz';
      const nodos = [...q.querySelectorAll('*')].filter(e => e.children.length < 50 && /Qué se reporta/.test(e.textContent));
      const item = nodos.reverse().find(e => e.querySelectorAll('button, input, label, [role="radio"]').length >= 4) || null;
      if (!item) return 'ítem no encontrado en el DOM';
      const ctrls = [...item.querySelectorAll('button, label, [role="radio"], input')].filter(b => b.offsetParent !== null);
      const res = [];
      for (const b of ctrls) {
        const antes = item.textContent;
        b.click(); await new Promise(r => setTimeout(r, 300));
        const extra = item.textContent.replace(antes, '').replace(/\\s+/g, ' ').trim();
        res.push({ control: b.textContent.replace(/\\s+/g, ' ').trim().slice(0, 90), cambio: extra.slice(0, 500) });
      }
      return { katexError: item.querySelectorAll('.katex-error').length, texto: item.textContent.replace(/\\s+/g, ' ').trim().slice(0, 1600), res };
    })()`);
    console.log('\nDOM del ítem:', JSON.stringify(dom, null, 1));
    const ev = c.eventos.filter(e => !/favicon/.test(e.txt));
    console.log(`\nconsola: ${ev.length} errores o avisos`); ev.forEach(e => console.log('  ', e.cuando, e.txt.slice(0, 200)));
  } finally { await c.cerrar(); srv.kill(); }
})().catch(e => { console.error(e); process.exit(1); });
