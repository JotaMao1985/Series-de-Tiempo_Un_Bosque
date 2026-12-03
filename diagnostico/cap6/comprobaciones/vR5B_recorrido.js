#!/usr/bin/env node
// Verificador B, R5 cap. 6: recorre por HTTP el taller (auditoria) y el quiz (cap6) de punta a punta en
// tres pasadas: (1) todo acertado al primer intento; (2) un fallo y luego la correcta (pista);
// (3) dos fallos (retro de la opción elegida, o retroFallo). Registra pistas, retros, resumen, KaTeX roto
// y errores de consola. Chrome sin ventana por CDP en el 9282.
// Uso: node vR5B_recorrido.js http://127.0.0.1:8768/capitulo-6-pronostico-evaluacion.html
const { Chrome, espera } = require('../diag/chrome');
const URL = process.argv[2];
const PUERTO = 9282;

(async () => {
  const c = await Chrome.lanzar(PUERTO);
  const salida = [];
  const log = s => { salida.push(s); console.log(s); };
  try {
    await c.enviar('Runtime.enable'); await c.enviar('Log.enable'); await c.enviar('Page.enable');
    for (const [mod, quiz] of [[11, 'auditoria'], [12, 'cap6']]) {
      for (const modo of ['acierta', 'falla-acierta', 'falla-falla']) {
        c.contexto = `${quiz}/${modo}`;
        await c.enviar('Page.navigate', { url: 'about:blank' });
        await espera(300);
        await c.enviar('Page.navigate', { url: `${URL}#modulo-${mod}` });
        await espera(1500);
        await c.esperaHasta(`!!document.querySelector('[data-quiz="${quiz}"] .quiz-pregunta')`, 20000);
        const r = await c.evalua(`(async () => {
          const esp = ms => new Promise(r => setTimeout(r, ms));
          const raiz = document.querySelector('[data-quiz="${quiz}"]');
          const P = AUTOEVALUACIONES['${quiz}'];
          const bloques = [...raiz.querySelectorAll('.quiz-pregunta')];
          const out = [];
          for (let i = 0; i < P.length; i++) {
            const p = P[i], b = bloques[i], tipo = p.tipo || 'opcion';
            const reg = { n: i + 1, tipo };
            if (tipo === 'numerica') {
              const inp = b.querySelector('input'), bt = b.querySelector('.quiz-comprobar');
              const malo = String(p.respuesta * 2 + 7);
              const seq = '${modo}' === 'acierta' ? [String(p.respuesta)] : '${modo}' === 'falla-acierta' ? [malo, String(p.respuesta).replace('.', ',')] : [malo, malo];
              for (const v of seq) { inp.value = v; bt.click(); await esp(30); }
            } else if (tipo === 'multiple') {
              const ops = [...b.querySelectorAll('.quiz-opcion')], bt = b.querySelector('.quiz-comprobar');
              const marca = idx => { ops.forEach((o, j) => { const on = o.classList.contains('marcada'); if (on !== idx.includes(j)) o.click(); }); };
              const bien = p.opciones.map((o, j) => o.correcta ? j : -1).filter(j => j >= 0);
              const mal = [0, 1];
              const seq = '${modo}' === 'acierta' ? [bien] : '${modo}' === 'falla-acierta' ? [mal, bien] : [mal, [1, 2, 3]];
              for (const s of seq) { marca(s); bt.click(); await esp(30); }
            } else {
              const ops = [...b.querySelectorAll('.quiz-opcion')];
              const k = p.opciones.findIndex(o => o.correcta);
              const malos = p.opciones.map((o, j) => o.correcta ? -1 : j).filter(j => j >= 0);
              const seq = '${modo}' === 'acierta' ? [k] : '${modo}' === 'falla-acierta' ? [malos[0], k] : [malos[0], malos[1]];
              for (const j of seq) { ops[j].click(); await esp(30); }
              reg.elegidas = seq;
            }
            const pista = b.querySelector('.quiz-pista'), retro = b.querySelector('.quiz-retro');
            reg.pista = pista.hidden ? null : pista.textContent.trim();
            reg.retro = retro.hidden ? null : retro.textContent.trim();
            reg.clase = retro.className;
            reg.katexError = b.querySelectorAll('.katex-error').length;
            reg.dolares = (b.textContent.match(/\\$/g) || []).length;
            out.push(reg);
          }
          await esp(200);
          const res = raiz.querySelector('.quiz-resumen');
          return { preguntas: out, resumen: res.hidden ? null : res.textContent.replace(/\\s+/g, ' ').trim(),
                   marcador: raiz.querySelector('.quiz-conteo').textContent };
        })()`);
        log(`\n===== ${quiz} · ${modo}`);
        for (const q of r.preguntas) {
          log(`#${q.n} ${q.tipo}${q.elegidas ? ' elegidas ' + q.elegidas : ''} · ${q.clase} · katex-error ${q.katexError} · $ sueltos ${q.dolares}`);
          if (q.pista) log(`   PISTA: ${q.pista}`);
          log(`   RETRO: ${q.retro}`);
        }
        log(`MARCADOR: ${r.marcador}`);
        log(`RESUMEN: ${r.resumen}`);
      }
      // ¿Qué se ve del taller sin tocar nada? Paneles abiertos y texto alrededor del quiz
      if (quiz === 'auditoria') {
        const v = await c.evalua(`(() => {
          const panel = document.getElementById('c6d11-panel');
          const txt = document.querySelector('#main-content, main')?.innerText || document.body.innerText;
          return { panelOculto: panel ? panel.hidden : 'sin panel',
                   cuentaFallos: (txt.match(/\\b(seis|6) (fallos|errores)\\b/gi) || []),
                   anuncia: (txt.match(/(Encuentra|hay) (los )?(seis|cinco|cuatro|\\d+) /gi) || []) };
        })()`);
        log(`\nTALLER sin tocar: panel de comprobaciones oculto = ${v.panelOculto}; menciones de «N fallos/errores»: ${JSON.stringify(v.cuentaFallos)}; anuncios: ${JSON.stringify(v.anuncia)}`);
      }
    }
    log(`\nCONSOLA (errores y avisos): ${c.eventos.length ? '' : 'ninguno'}`);
    c.eventos.forEach(e => log(`  [${e.cuando}] ${e.txt}`));
  } finally {
    await c.cerrar();
    require('fs').writeFileSync(require('path').join(__dirname, 'vR5B_recorrido.out'), salida.join('\n') + '\n');
  }
})().catch(e => { console.error(e); process.exit(1); });
