// Diagnóstico cap. 6 · vuelca a JSON los dos quiz del capítulo, AUTOEVALUACIONES['auditoria']
// (M11, taller) y AUTOEVALUACIONES['cap6'] (M12), con el texto visible de cada opción, su
// marca de correcta, su retro, la pista, la clave numérica y la tolerancia. No toca el HTML.
//   node diagnostico/cap6/diag/ejercicios_vuelca.js > diagnostico/cap6/diag/ejercicios_vuelca.json
// Adaptado de diagnostico/cap5/diag/ejercicios_vuelca.js.
const fs = require('fs');
const path = require('path');
const raiz = path.resolve(__dirname, '../../..');
const cap = fs.readFileSync(path.join(raiz, 'Htmls_Series/capitulo-6-pronostico-evaluacion.html'), 'utf8');
const stub = new Proxy(function () { return stub; }, { get: (t, k) => k === Symbol.toPrimitive ? () => 0 : stub });
const entorno = new Proxy({}, {
  has: (t, k) => !(k in globalThis) || k === 'stub',
  get: (t, k) => (k === Symbol.unscopables ? undefined : k in t ? t[k] : stub),
  set: (t, k, v) => { t[k] = v; return true; }
});
const evalua = (codigo, devuelve) => new Function('__e', `with (__e) { ${codigo}; return ${devuelve}; }`)(entorno);
function trozo(txt, marca, cierre) {
  const i = txt.indexOf(marca);
  if (i < 0) throw new Error('no encuentro ' + marca);
  return txt.slice(i, txt.indexOf(cierre, i) + cierre.length);
}
const linea = (txt, marca) => txt.slice(0, txt.indexOf(marca)).split('\n').length;
const visible = s => String(s ?? '')
  .replace(/<sub>(.*?)<\/sub>/g, '$1').replace(/<sup>(.*?)<\/sup>/g, '^$1')
  .replace(/<[^>]+>/g, ' ')
  .replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&quot;/g, '"')
  .replace(/\\\(|\\\)/g, '')
  .replace(/\\(nabla|theta|Theta|lambda|phi|Phi|varepsilon|mu|approx|sigma|pi|rho|psi|ge|le|lt|gt|infty|gamma|beta|alpha|delta|ell|times|hat|lfloor|rfloor|cdot)/g, 'x')
  .replace(/\\[a-zA-Z]+/g, '')
  .replace(/[${}_^\\]/g, '')
  .replace(/\s+/g, ' ').replace(/\s+([.,;:])/g, '$1').trim();
const salida = {};
for (const id of ['auditoria', 'cap6']) {
  const marca = `AUTOEVALUACIONES['${id}'] = [`;
  const Q = evalua('const AUTOEVALUACIONES = {};' + trozo(cap, marca, '\n    ];'), `AUTOEVALUACIONES['${id}']`);
  salida[id] = Q.map((p, i) => ({
    instrumento: id, n: i + 1, linea_bloque: linea(cap, marca),
    tipo: p.tipo || 'opcion', modulo: p.modulo ?? null,
    pregunta: visible(p.pregunta), pista: p.pista ? visible(p.pista) : null,
    respuesta: p.respuesta ?? null, tolerancia: p.tolerancia ?? null, unidad: p.unidad ?? null,
    retroAcierto: p.retroAcierto ? visible(p.retroAcierto) : null,
    retroFallo: p.retroFallo ? visible(p.retroFallo) : null,
    opciones: (p.opciones || []).map(o => ({ texto: visible(o.texto), largo: visible(o.texto).length, correcta: !!o.correcta, retro: o.retro ? visible(o.retro) : null }))
  }));
}
console.log(JSON.stringify(salida, null, 1));
