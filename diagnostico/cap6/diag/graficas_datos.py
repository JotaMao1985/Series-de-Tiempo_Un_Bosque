#!/usr/bin/env python3
"""Contraste de los datos incrustados del cap. 6 (DATOS_CAP6, HTML l. 5452) con lo que afirman las intros de los
simuladores, sus lecturas, la prosa de al lado y las tablas ordenables.

Uso: python3 diagnostico/cap6/diag/graficas_datos.py > diagnostico/cap6/diag/graficas_datos.out
(datos_cap6.json es la l. 5452 del HTML, extraída con sed)
"""
import json
import math
import os

DIAG = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(DIAG, 'datos_cap6.json')))
BT = d['backtest']


def t(titulo):
    print('\n## ' + titulo)


t('M1 residual-vs-error · intro «oscila entre 7.7 y 9.0 … de 6.8 a 32.0»; prosa «1955-12 … 0.845», «1 de los 11»')
C = d['residual_vs_error']['cortes']
print('rmse_dentro', min(c['rmse_dentro'] for c in C), max(c['rmse_dentro'] for c in C))
print('rmse_fuera ', min(c['rmse_fuera'] for c in C), max(c['rmse_fuera'] for c in C))
print('cortes con razón < 1:', [(c['fecha'], c['razon']) for c in C if c['razon'] < 1], 'de', len(C))
print('corte inicial del simulador (floor(11/2)=5):', C[5]['fecha'], C[5]['razon'])

t('M2 benchmarks · tabla de la prosa (RMSE/MAE/MAPE) frente a BENCH.metodos')
for m in d['benchmarks']['airpassengers']['metodos']:
    print(f"{m['metodo']:18} rmse {m['rmse']:.2f} mae {m['mae']:.2f} mape {m['mape']:.2f} mase {m['mase']:.3f}  "
          f"pron[0..2] {m['pronostico'][:3]} li95[0] {m['li95'][0]} ls95[-1] {m['ls95'][-1]}")
obs = d['benchmarks']['airpassengers']['observado']
print('observado', min(obs), max(obs))
print('rango de todas las bandas 95 %:', min(min(m['li95']) for m in d['benchmarks']['airpassengers']['metodos']),
      max(max(m['ls95']) for m in d['benchmarks']['airpassengers']['metodos']))

t('M3 rmse-vs-mae · «10 orígenes en conflicto», «el MAE premia a la deriva; el RMSE … al naïve estacional»')
RV = d['contraejemplos']['rmse_vs_mae']
conf = [o for o in RV['por_origen'] if o['conflicto']]
print('conflictos', len(conf), 'de', len(RV['por_origen']))
for o in conf:
    gr = 'snaive' if o['snaive_rmse'] < o['deriva_rmse'] else 'deriva'
    gm = 'snaive' if o['snaive_mae'] < o['deriva_mae'] else 'deriva'
    print(f"  {o['fecha']} RMSE→{gr} MAE→{gm}  max|e| snaive {max(map(abs, o['snaive'])):.1f} deriva {max(map(abs, o['deriva'])):.1f}")
todos = [max(map(abs, o['snaive'] + o['deriva'])) for o in RV['por_origen']]
print('max |e| por origen (61): fuera de ±140 en', sum(v > 140 for v in todos), 'orígenes; máximo', max(todos))

t('M4 sesgo-mape · curvas normalizadas por su mínimo; marca del deslizador')
S = d['contraejemplos']['sesgo_mape']
for k in ('mape', 'mae', 'rmse'):
    mn = min(S[k])
    print(k, 'mín', mn, 'en f =', [f for f, v in zip(S['f'], S[k]) if v == mn][:3], '…', 'máx normalizado', round(max(S[k]) / mn, 3))
print('MAPE en 100/150/200:', [S['mape'][S['f'].index(f)] for f in (100, 150, 200)])
print('la marca del deslizador es un único valor no nulo (2.2) con pointRadius 0 → no dibuja nada')

t('M4 mape-cero · tope del deslizador frente a las barras')
MC = d['contraejemplos']['mape_cero']
ape = sorted(MC['ape'], reverse=True)
print('ape mayores', ape[:4], '· ape > 400:', sum(v > 400 for v in MC['ape']), '· mediana', MC['mape_mediano'])
print('observado_del_maximo', MC['observado_del_maximo'], '(la lectura le añade « %»)')

t('M5 cambio-escala')
print('original', d['contraejemplos']['cambio_escala']['original'])

t('M6 fuga-cv · escala log10: signo de las barras')
for m in d['fuga']['cv']['montajes']:
    lg = [round(math.log10(m[k]), 3) for k in ('rmse_kfold', 'rmse_origen_movil', 'rmse_bloque_final')]
    print(f"  {m['id']:12} kfold {m['rmse_kfold']} om {m['rmse_origen_movil']} final {m['rmse_bloque_final']} log10 {lg} optimismo {m['optimismo_kfold']}")
print('  → en log10, 14 de 15 barras son negativas: cuelgan del 0 y la más larga es la del RMSE MENOR')

t('M6 seleccion-prueba')
s = d['fuga']['seleccion']
pts = [m for m in s['modelos'] if m['rmse_prueba'] is not None]
resto = [m for m in pts if m['modelo'] not in (s['mejor_por_validacion'], s['mejor_por_aicc'])]
print('puntos', len(pts), '· en el conjunto «Los 36 modelos»:', len(resto), '· ganadores', s['mejor_por_validacion'], s['mejor_por_aicc'])
g = next(m for m in pts if m['modelo'] == s['mejor_por_validacion'])
a = next(m for m in pts if m['modelo'] == s['mejor_por_aicc'])
print('validación', g, '\nAICc', a)
print('modelos con rmse_validacion < 30:', sorted((round(m['rmse_validacion'], 2), m['modelo']) for m in pts)[:5])

t('M7 origen-movil · ventanas')
V = d['origen_movil']['ventanas']
for k, v in V.items():
    print(k, 'rmse', v['rmse'], 'mase', v['mase'], 'rmse_h[0], [11]', v['rmse_h'][0], v['rmse_h'][11])
O = d['origen_movil']['animacion']['origenes']
print('ventana_desl', sorted(set(o['ventana_desl'] for o in O)), '· primer/último origen', O[0]['fecha'], O[-1]['fecha'])

t('M7 error-por-horizonte · «SARIMA de 10.35 a 22.61; naïve estacional de 41.74 a 42.65»')
for i, f in enumerate(BT['tabla']):
    print(f"  [{i}] {f['metodo']:18} h1 {f['rmse_h'][0]:.2f} h12 {f['rmse_h'][11]:.2f}  min {min(f['rmse_h']):.2f} max {max(f['rmse_h']):.2f}")

t('M8 tabla-ranking backtest · «las cinco métricas puntuales dan el mismo orden», «por cobertura cae al quinto», «por segundos auto.arima último»')
cols = {'rmse': 'menor', 'mae': 'menor', 'mape': 'menor', 'mase': 'menor', 'cob95': 'cerca', 'winkler95': 'menor', 'segundos': 'menor'}
for c, modo in cols.items():
    orden = sorted(BT['tabla'], key=lambda f: abs(f[c] - 95) if modo == 'cerca' else f[c])
    print(f"  {c:9}", ' > '.join(f"{f['id']}({f[c]})" for f in orden))
print('  segundos sarima/auto', [(f['id'], f['segundos']) for f in BT['tabla'] if f['id'] in ('sarima', 'auto')],
      '→ razón', round(next(f['segundos'] for f in BT['tabla'] if f['id'] == 'auto') / next(f['segundos'] for f in BT['tabla'] if f['id'] == 'sarima'), 1))
print('  la prosa (HTML l. 4215-4216, 4280) y el quiz (l. 8882) dicen 118.61 s frente a 0.44 s, «270 veces»')

t('M8 diebold-mariano · «45.9 % de los orígenes», p = 0.9662/0.4245/0.2744')
for z in BT['dm_diferencias']:
    for hh in z['h']:
        dd = hh['d']
        pr = next(p for p in BT['dm'] if p['b'] == z['id'] and p['h'] == hh['h'])
        print(f"  {z['id']:7} h={hh['h']:2} d<0 {sum(v < 0 for v in dd):2}/61 ({100 * sum(v < 0 for v in dd) / 61:.1f} %) "
              f"max|d| {max(map(abs, dd)):.1f} DM {pr['estadistico']} p {pr['p']} sig {pr['significativo']}")
print('  gana_por_origen:', json.dumps(BT['gana_por_origen'])[:400])

t('M9 winkler')
W = d['winkler_demo']
for c in (60, 80, 100, 120, 140):
    cur = W['puntaje'][W['centros'].index(c)]
    j = cur.index(min(cur))
    pend = (cur[1] - cur[0]) / (W['anchos'][1] - W['anchos'][0])
    print(f"  centro {c}: ancho óptimo {W['anchos'][j]}, puntaje mín {min(cur)}, máx {max(cur)}, pendiente inicial frente al ancho {pend}")

t('M9 cobertura · intro «los métodos sesgados se quedan cortos a todos los horizontes; los que sobrestiman … se pasan por arriba»')
for m in d['intervalos']['metodos']:
    for niv in (80, 95):
        h = m[f'cob{niv}_h']
        print(f"  {m['metodo']:18} {niv}: debajo {sum(v < niv for v in h):2}, encima {sum(v > niv for v in h):2}, igual {sum(v == niv for v in h)}  "
              f"[{min(h):.1f}, {max(h):.1f}]")

t('M10 tres-casos · notas fijas por serie frente al orden por cada métrica')
series = {'airpassengers': BT['tabla'], 'trm': d['casos']['trm']['tabla'], 'nilo': d['casos']['nilo']['tabla']}
for s_, filas in series.items():
    for c in ('rmse', 'mae', 'mape', 'mase'):
        orden = sorted(filas, key=lambda f: (f[c] is None, f[c] if f[c] is not None else 0))
        print(f"  {s_:13} {c:4}", ' < '.join(f"{f['id']}({f[c]})" for f in orden))
print('  nilo partición:', [(z['id'], z['rmse']) for z in d['casos']['nilo']['particion']])
print('  nilo cob95:', [(f['id'], f['cob95']) for f in d['casos']['nilo']['tabla']])

t('M11 quiz · gráfico del naïve estacional al 80 %')
sn = next(m for m in d['intervalos']['metodos'] if m['id'] == 'snaive')
print('  cob80_h', sn['cob80_h'], '· cob95', sn['cob95'])
