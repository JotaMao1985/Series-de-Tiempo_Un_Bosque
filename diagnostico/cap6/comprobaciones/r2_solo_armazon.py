#!/usr/bin/env python3
"""R2 del cap. 6 · comprueba que, fuera del cap. 6, la ronda solo cambió la escala estricta de crearGraficoBarras.

Para los caps. 2 a 5: toma el archivo de HEAD, le aplica las dos sustituciones de T2.2 (el comentario y la opción
`escalaEstricta`) y lo compara byte a byte con el de trabajo. Para el cap. 1, la plantilla, la guía del proyecto,
los preparciales, los talleres, `simulacro.js` y los bancos: idénticos a HEAD. Para el cap. 6: que su copia del
armazón lleva la misma función que el cap. 2.

Uso: python3 diagnostico/cap6/comprobaciones/r2_solo_armazon.py > diagnostico/cap6/comprobaciones/r2_solo_armazon.out
"""
import hashlib
import pathlib
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[3]

COMENTARIO_VIEJO = """    // de −1 a 1, con −1, −0.5, 0, 0.5 y 1— y la línea del 0 va más oscura.
    function crearGraficoBarras(canvas, etiquetas, valores, opciones = {}) {"""
COMENTARIO_NUEVO = """    // de −1 a 1, con −1, −0.5, 0, 0.5 y 1— y la línea del 0 va más oscura.
    //
    // `opciones.min` y `opciones.max` son sugeridos: el eje crece hasta
    // contener todas las barras. Con `opciones.escalaEstricta: true` son los
    // límites reales del eje, y lo que pasa de ellos queda recortado a
    // propósito (un tope que el lector mueve para ver lo que hay debajo de una
    // barra enorme). Sin esa opción, nada cambia.
    function crearGraficoBarras(canvas, etiquetas, valores, opciones = {}) {"""
EJE_VIEJO = """              suggestedMin: opciones.min !== undefined ? opciones.min : -1,
              suggestedMax: opciones.max !== undefined ? opciones.max : 1,
              ticks: { font: { family: 'Fira Code', size: 11 }, autoSkip: false, callback: rotuloVertical },"""
EJE_NUEVO = """              ...(opciones.escalaEstricta
                ? { min: opciones.min, max: opciones.max }
                : {
                    suggestedMin: opciones.min !== undefined ? opciones.min : -1,
                    suggestedMax: opciones.max !== undefined ? opciones.max : 1
                  }),
              ticks: { font: { family: 'Fira Code', size: 11 }, autoSkip: false, callback: rotuloVertical },"""


def head(ruta):
    return subprocess.run(['git', 'show', f'HEAD:{ruta}'], cwd=RAIZ, capture_output=True, check=True).stdout.decode('utf-8')


def md5(t):
    return hashlib.md5(t.encode('utf-8')).hexdigest()


def funcion(t):
    i = t.index('    function crearGraficoBarras(')
    return t[i:t.index('\n    }\n', i)]


fallos = 0
print('== Caps. 2 a 5: HEAD + las dos sustituciones de T2.2 = archivo de trabajo')
for ruta in ['Htmls_Series/capitulo-2-estacionariedad-acf-pacf.html', 'Htmls_Series/capitulo-3-modelos-ar-ma-arma.html',
             'Htmls_Series/capitulo-4-modelos-arima.html', 'Htmls_Series/capitulo-5-sarima.html']:
    h = head(ruta)
    assert h.count(COMENTARIO_VIEJO) == 1 and h.count(EJE_VIEJO) == 1, ruta
    esperado = h.replace(COMENTARIO_VIEJO, COMENTARIO_NUEVO).replace(EJE_VIEJO, EJE_NUEVO)
    trabajo = (RAIZ / ruta).read_text(encoding='utf-8')
    ok = esperado == trabajo
    fallos += not ok
    print(f"  {'IDÉNTICO' if ok else 'DIFIERE '}  {ruta}  (HEAD {md5(h)[:10]} → trabajo {md5(trabajo)[:10]})")

print('\n== Sin tocar: idénticos a HEAD')
otros = ['Htmls_Series/capitulo-1-componentes-descomposicion.html', 'plantilla/plantilla-capitulo.html',
         'Htmls_Series/proyecto-pronostico-corte-iii.html', 'Htmls_Series/index.html']
otros += sorted(str(p.relative_to(RAIZ)) for p in (RAIZ / 'Htmls_Series').glob('preparcial-corte-*.html'))
otros += sorted(str(p.relative_to(RAIZ)) for p in (RAIZ / 'Htmls_Series').glob('taller-*.html'))
otros += sorted(str(p.relative_to(RAIZ)) for p in RAIZ.glob('ensamblado/componentes/*'))
for ruta in otros:
    ok = head(ruta) == (RAIZ / ruta).read_text(encoding='utf-8')
    fallos += not ok
    print(f"  {'IDÉNTICO' if ok else 'DIFIERE '}  {ruta}")

print('\n== crearGraficoBarras del cap. 6 = la del cap. 2')
c2 = funcion((RAIZ / 'Htmls_Series/capitulo-2-estacionariedad-acf-pacf.html').read_text(encoding='utf-8'))
c6 = funcion((RAIZ / 'Htmls_Series/capitulo-6-pronostico-evaluacion.html').read_text(encoding='utf-8'))
ok = c2 == c6
fallos += not ok
print(f"  {'IGUAL' if ok else 'DISTINTA'}  (md5 {md5(c2)[:10]})")

print('\n== git diff --stat (lo que cambió en el árbol)')
print(subprocess.run(['git', 'diff', '--stat'], cwd=RAIZ, capture_output=True, text=True).stdout)
print('RESULTADO:', 'solo el armazón fuera del cap. 6' if not fallos else f'{fallos} archivo(s) con otros cambios')
sys.exit(1 if fallos else 0)
