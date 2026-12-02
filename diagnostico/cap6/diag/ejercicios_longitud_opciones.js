// Diagnóstico cap. 6 · «la más larga / la más corta», posición de la correcta, pistas,
// retros por opción, tolerancias y lo que ve el estudiante tras el primer fallo en la
// múltiple del taller, sobre los quiz «auditoria» (M11) y «cap6» (M12).
//   node diagnostico/cap6/diag/ejercicios_vuelca.js > diagnostico/cap6/diag/ejercicios_vuelca.json
//   node diagnostico/cap6/diag/ejercicios_longitud_opciones.js > diagnostico/cap6/diag/ejercicios_longitud_opciones.out
// Adaptado de diagnostico/cap5/diag/ejercicios_longitud_opciones.js. Longitud = caracteres
// visibles (sin etiquetas, sin $, comandos de LaTeX reducidos a una letra).
const fs = require('fs');
const path = require('path');
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'ejercicios_vuelca.json'), 'utf8'));
const L = 'abcdefghij';
function analiza(nombre, Q) {
  console.log(`\n######## ${nombre} (${Q.length} preguntas)`);
  let larga = 0, corta = 0, conUna = 0, sinRetro = 0, totOp = 0;
  const pos = [];
  Q.forEach(p => {
    if (!p.opciones.length) {
      console.log(`\n${p.n} · ${p.tipo} · M${p.modulo} · respuesta ${p.respuesta} · tolerancia ${p.tolerancia}` +
        ` (${(100 * p.tolerancia / Math.abs(p.respuesta)).toFixed(2)} % de la clave)`);
      return;
    }
    console.log(`\n${p.n} · ${p.tipo} · M${p.modulo}`);
    p.opciones.forEach((o, j) => {
      totOp++; if (!o.retro) sinRetro++;
      console.log(`  ${L[j]}) ${o.correcta ? '*' : ' '} ${String(o.largo).padStart(3)} · retro ${o.retro ? 'sí' : 'NO'} · ${o.texto.slice(0, 95)}`);
    });
    const nC = p.opciones.filter(o => o.correcta).length;
    const Ls = p.opciones.map(o => o.largo);
    if (nC === 1) {
      conUna++;
      const c = p.opciones.findIndex(o => o.correcta);
      pos.push(c + 1);
      const max = Math.max(...Ls), min = Math.min(...Ls);
      const esLarga = Ls[c] === max && Ls.filter(x => x === max).length === 1;
      const esCorta = Ls[c] === min && Ls.filter(x => x === min).length === 1;
      if (esLarga) larga++; if (esCorta) corta++;
      const otras = Ls.filter((_, j) => j !== c);
      console.log(`  -> correcta ${L[c]} (${Ls[c]}); otras ${Math.min(...otras)}–${Math.max(...otras)}; ` +
        `${esLarga ? 'ES LA MÁS LARGA' : esCorta ? 'ES LA MÁS CORTA' : 'ni la más larga ni la más corta'}; ` +
        `razón correcta / media de las otras ${(Ls[c] / (otras.reduce((a, b) => a + b, 0) / otras.length)).toFixed(2)}; posición ${c + 1}`);
    } else if (nC > 1) {
      const orden = Ls.map((x, j) => [x, j]).sort((a, b) => b[0] - a[0]).map(([, j]) => j);
      const top = orden.slice(0, nC), bot = orden.slice(-nC);
      const aciertaTop = top.filter(j => p.opciones[j].correcta).length;
      const aciertaBot = bot.filter(j => p.opciones[j].correcta).length;
      console.log(`  -> ${nC} correctas de ${p.opciones.length} en ${p.opciones.map((o, j) => o.correcta ? L[j] : '').join('')}; ` +
        `de las ${nC} más largas, ${aciertaTop} son correctas (${top.map(j => L[j]).join('')}); de las ${nC} más cortas, ${aciertaBot} (${bot.map(j => L[j]).join('')})`);
      const mc = Ls.filter((_, j) => p.opciones[j].correcta), mi = Ls.filter((_, j) => !p.opciones[j].correcta);
      const med = a => a.reduce((x, y) => x + y, 0) / a.length;
      console.log(`  -> largo medio de las correctas ${med(mc).toFixed(1)} frente a ${med(mi).toFixed(1)} de las incorrectas`);
    }
    const textoTodo = (p.pregunta + ' ' + (p.pista || ''));
    if (/\b(son|hay) (dos|tres|cuatro|cinco|seis)\b/i.test(textoTodo)) console.log('  !! el enunciado o la pista anuncia cuántas son correctas');
  });
  console.log(`\n${nombre}: «la más larga» acierta ${larga} de ${conUna}; «la más corta», ${corta} de ${conUna}; ` +
    `posiciones de la correcta: ${pos.join(' ')}; opciones sin retro: ${sinRetro} de ${totOp}`);
  console.log(`Reparto de posiciones: ${[1, 2, 3, 4].map(k => `${k}→${pos.filter(x => x === k).length}`).join(', ')}`);
}
analiza('auditoria', J.auditoria);
analiza('cap6', J.cap6);

console.log('\n######## Pistas (texto visible)');
[...J.auditoria, ...J.cap6].forEach(p => console.log(`${p.instrumento} Q${p.n} (M${p.modulo}): ${p.pista}`));

console.log('\n######## Tolerancias (motor: Math.abs(dada - respuesta) <= tolerancia)');
const sondas = { 2: [0.8, 0.80, 0.81, 0.79, 0.805, 1.25, 0.75, 0.8333], 5: [61, 60, 62, 60.6, 61.4, 72, 732] };
J.cap6.forEach(p => {
  if (p.tipo !== 'numerica') return;
  console.log(`Q${p.n} (respuesta ${p.respuesta}, tol ${p.tolerancia}): ` +
    (sondas[p.n] || []).map(x => `${x}→${Math.abs(x - p.respuesta) <= p.tolerancia ? 'acepta' : 'rechaza'}`).join('  '));
});

// La múltiple del taller: lo que dice el motor tras el primer fallo («De las N que marcaste,
// X están en la respuesta, y te faltan Y») y cuántos intentos hacen falta para acertar.
console.log('\n######## Taller: el primer fallo de la múltiple');
const A = J.auditoria[0];
const C = new Set(A.opciones.map((o, j) => o.correcta ? j : -1).filter(j => j >= 0));
const msg = m => { const b = [...m].filter(j => C.has(j)).length; return `de las ${m.size} que marcaste, ${b} están en la respuesta, y te faltan ${C.size - b}`; };
const ej = [[1, 2, 4, 5, 7], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 2, 4, 5, 7, 8, 9], [1, 2, 4, 7, 8]];
ej.forEach(m => console.log(`  marca ${m.map(j => j + 1).join(',')} → «${msg(new Set(m))}»`));
console.log(`  correctas: ${[...C].map(j => j + 1).join(', ')}; el motor puntúa 1 si acierta exacto y 0 en otro caso (no hay crédito parcial): ` +
  `5 de 6 cuentan igual que 0 de 6 en «Resultado: X de ${J.auditoria.length}»`);
// Estrategia sin entender: marcar las 6 más largas
const orden = A.opciones.map((o, j) => [o.largo, j]).sort((a, b) => b[0] - a[0]).map(([, j]) => j);
const top6 = new Set(orden.slice(0, 6));
console.log(`  marcar las 6 opciones más largas (${[...top6].map(j => j + 1).sort((a, b) => a - b).join(',')}) → «${msg(top6)}»`);
