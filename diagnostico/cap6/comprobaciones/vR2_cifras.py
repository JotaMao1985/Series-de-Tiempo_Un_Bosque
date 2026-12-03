#!/usr/bin/env python3
"""Recalcula, con los datos del generador (precalculo/salidas/cap6_evaluacion.json) y con código propio, las cifras
nuevas de la R2 del cap. 6 (aria-label, lecturas, escalas e intros) y las compara con lo que mostró el navegador
(vR2_recorrido.json, a 1200 px). También contrasta las afirmaciones de las intros nuevas con los datos.
Uso: python3 vR2_cifras.py > vR2_cifras.out"""
import json, math, re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
D = json.loads((RAIZ / 'precalculo/salidas/cap6_evaluacion.json').read_text())
V = json.loads((Path(__file__).parent / 'vR2_recorrido.json').read_text())['anchos']['1200']['sims']
ok = mal = 0
def chk(nombre, cond, detalle=''):
    global ok, mal
    if cond: ok += 1
    else: mal += 1
    print(('OK   ' if cond else 'MAL  ') + nombre + (f'  [{detalle}]' if detalle else ''))
def estado(sim, nombre):
    return next(e for e in V[sim] if e['estado'] == nombre)
def aria(sim, nombre):
    return estado(sim, nombre)['g'][0]['aria']
def f(x, d):  # formato del capítulo: punto decimal, miles con espacio fino desde 5 cifras, menos tipográfico
    s = f'{x:,.{d}f}'
    ent = s.split('.')[0].replace('-', '')
    s = s.replace(',', ' ' if len(ent.replace(',', '')) >= 5 else '')
    return s.replace('-', '−') if not re.fullmatch(r'-0(\.0+)?', s) else s[1:]

print('== M3 rmse-vs-mae: tope simétrico de la escala estricta')
C = D['contraejemplos']['rmse_vs_mae']
def tope(L): return math.ceil(max(max(abs(v) for v in o['snaive'] + o['deriva']) for o in L) / 50) * 50
todos = C['por_origen']; casos = [o for o in todos if o['conflicto']]
print('   claves de un origen:', sorted(todos[0].keys()))
tc, tt = tope(casos), tope(todos)
y0 = {s['id']: s for s in estado('rmse-vs-mae', 'inicial')['g'][0]['escalas']}['y']
y1 = {s['id']: s for s in estado('rmse-vs-mae', 'todos-i60')['g'][0]['escalas']}['y']
chk(f'tope de los 10 conflictos = {tc}', y0['min'] == -tc and y0['max'] == tc, f"eje {y0['min']}..{y0['max']}")
chk(f'tope de los 61 orígenes = {tt}', y1['min'] == -tt and y1['max'] == tt, f"eje {y1['min']}..{y1['max']}")
chk('ningún dato fuera del eje en M3', all(not g.get('fueraEje') for e in V['rmse-vs-mae'] for g in e['g']))
mx = max(max(abs(v) for v in o['snaive'] + o['deriva']) for o in casos)
print(f'   máximo |error| en los conflictos {mx:.2f}; en los 61 {max(max(abs(v) for v in o["snaive"] + o["deriva"]) for o in todos):.2f}')

print('\n== M4 mape-cero: barras por encima del tope y afirmación de la intro')
MC = D['contraejemplos']['mape_cero']; ape = MC['ape']
for t in [100, 200, 400, 1000, 7800, 16000, 16100, 16200]:
    nombre = 'inicial' if t == 400 else f'tope{t}'
    e = estado('mape-cero', nombre); lect = e['lectura']
    n = sum(v > t for v in ape)
    m = re.search(r'más oscura\) (\d+)', lect)
    chk(f'tope {t}: {n} barras cortadas', m and int(m.group(1)) == n, m.group(1) if m else lect[:80])
orden = sorted(ape, reverse=True)
print(f'   las tres mayores |p_i|: {orden[:3]}')
alto_pantalla = 164.8  # px del área a 1200 (vR2_resumen.out)
print(f'   con la escala completa (tope 16 200) la segunda barra mide {orden[1] / 16200 * alto_pantalla:.0f} px de {alto_pantalla} '
      f'y la tercera {orden[2] / 16200 * alto_pantalla:.1f} px')
chk('intro: «un único mes hace invisibles a los otros veintitrés» (¿solo una barra visible con la escala completa?)',
    orden[1] / 16200 * alto_pantalla < 3, f'la 2.ª barra ({orden[1]:.2f} %) mide {orden[1] / 16200 * alto_pantalla:.0f} px')
sin_max = (sum(ape) - orden[0]) / (len(ape) - 1)
print(f'   MAPE {sum(ape) / len(ape):.4f} (dato {MC["mape"]}); sin el mes del máximo {sin_max:.2f}; sin los dos mayores {(sum(ape) - orden[0] - orden[1]) / (len(ape) - 2):.2f}')
chk('MAPE recalculado = dato', abs(sum(ape) / len(ape) - MC['mape']) < 1e-3)
chk('mediana recalculada = dato', abs(sorted(ape)[11] / 2 + sorted(ape)[12] / 2 - MC['mape_mediano']) < 1e-3)
e = estado('mape-cero', 'tope100')
chk('aria a tope 100 dice que la mediana «va como recta discontinua» aunque queda fuera del eje',
    not ('recta discontinua' in e['g'][0]['aria'] and MC['mape_mediano'] > 100), 'la recta de 116.73 no se dibuja con tope 100')

print('\n== M5 cambio-escala: productos con 4 − e decimales frente a R')
CE = D['contraejemplos']['cambio_escala']
for ex in [-3, -1, 0, 1, 3]:
    nombre = 'inicial' if ex == 3 else f'exp{ex}'
    lect = estado('cambio-escala', nombre)['lectura']
    for k in ['rmse', 'mae']:
        verdadero = CE['por_mil'][k] / 1000 * 10 ** ex  # el valor de R, con más cifras
        d = 4 if ex == 3 else max(0, 4 - ex)
        txt = f(CE['por_mil'][k] if ex == 3 else CE['original'][k] * 10 ** ex, d)
        m = re.search(k.upper() + r' ([−\d][−\d .\u202f]*\d)', lect)  # la lectura se guardó con \s+ → espacio
        chk(f'×10^{ex} {k}: pantalla {m.group(1) if m else "?"} ; R {verdadero:.10g}', m and re.sub(r'\s', ' ', m.group(1)) == re.sub(r'\s', ' ', txt)
            and abs(float(re.sub(r'\s', '', m.group(1)).replace('−', '-')) - verdadero) <= 0.5 * 10 ** -d + 1e-12)

print('\n== M6 fuga-cv: todos los RMSE dentro del eje logarítmico [0.01, 100]')
M = D['fuga']['cv']['montajes']
vals = [m[k] for m in M for k in ('rmse_kfold', 'rmse_origen_movil', 'rmse_bloque_final')]
chk(f'rango {min(vals)}–{max(vals)}', 0.01 <= min(vals) and max(vals) <= 100)
chk('se abre en lineal', 'lineal' in aria('fuga-cv', 'inicial') and 'logarítmica=false' in estado('fuga-cv', 'inicial')['checks'][0])
y = {s['id']: s for s in estado('fuga-cv', 'log')['g'][0]['escalas']}['y']
chk('log: eje logarítmico de 0.01 a 100', y['type'] == 'logarithmic' and y['min'] == 0.01 and y['max'] == 100, str(y['rotulos']))
for m in M:
    print(f"   {m['nombre'][:40]:40s} k-fold {m['rmse_kfold']:.4f} origen {m['rmse_origen_movil']:.4f} real {m['rmse_bloque_final']:.4f}")

print('\n== M6 seleccion-prueba: máximo de los ejes')
S = D['fuga']['seleccion']
pts = [m for m in S['modelos'] if m['rmse_prueba'] is not None]
mx = math.ceil(max(max(m['rmse_validacion'], m['rmse_prueba']) for m in pts) * 1.05 / 10) * 10
chk(f'ejes de 0 a {mx}', f'de 0 a {mx}' in aria('seleccion-prueba', 'inicial'))
chk(f'«Los otros {len(pts) - 2} modelos»', any(f'Los otros {len(pts) - 2} modelos' == d['label'] for d in estado('seleccion-prueba', 'inicial')['g'][0]['ds']),
    f'{len(pts)} con prueba de {S["n_modelos"]}')
val = next(m for m in pts if m['modelo'] == S['mejor_por_validacion']); aic = next(m for m in pts if m['modelo'] == S['mejor_por_aicc'])
print(f"   validación: promete {val['rmse_validacion']}, da {val['rmse_prueba']}; AICc: promete {aic['rmse_validacion']}, da {aic['rmse_prueba']}")
chk('intro: el de AICc «en la validación promete un error mayor y en el bloque nuevo comete mucho menos»',
    aic['rmse_validacion'] > val['rmse_validacion'] and aic['rmse_prueba'] < val['rmse_prueba'])

print('\n== M7 origen-movil: RMSE del SARIMA por origen (recalculado de reales y pronósticos)')
O = D['origen_movil']['animacion']['origenes']
for nombre, k, desl in [('inicial', 0, False), ('i30', 30, False), ('i60', 60, False), ('desl-i60', 60, True)]:
    o = O[k]; p = o['sarima_desl'] if desl else o['sarima']
    r = math.sqrt(sum((a - b) ** 2 for a, b in zip(o['reales'], p)) / len(p))
    chk(f'origen {o["fecha"]} {"desl" if desl else "exp"}: RMSE {r:.2f}', f'RMSE del SARIMA en este origen {r:.2f}' in aria('origen-movil', nombre))
chk('la ventana deslizante no guarda banda (sarima_li95_desl ausente)', 'sarima_li95_desl' not in O[0], str([k for k in O[0] if 'li95' in k]))
zoom = estado('origen-movil', 'acercar-desl-i60')['g'][0]
desc = next(d for d in zoom['ds'] if d['label'] == 'Descartado por la ventana')
chk('con «Acercar» y la ventana deslizante, «Descartado» tiene algo que dibujar', desc['nn'] > 0,
    'vacío, pero la leyenda y el aria lo nombran («lo anterior, en gris claro»)')

print('\n== M8 diebold-mariano: la segunda cuenta (12 horizontes juntos) sale entera del porcentaje')
for g in D['backtest']['gana_por_origen']:
    x = g['gana_sarima'] * g['n'] / 100
    chk(f"{g['id']}: {g['gana_sarima']} % de {g['n']} = {x:.4f}", abs(x - round(x)) < 1e-3)
for nombre in ['inicial', 'snaive-h12', 'auto-h1', 'deriva-h1']:
    e = estado('diebold-mariano', nombre)
    rival, h = ('auto', 12) if nombre == 'inicial' else (nombre.split('-h')[0], int(nombre.split('-h')[1]))
    bloque = next(b for b in D['backtest']['dm_diferencias'] if b['id'] == rival)
    serie = next(s for s in bloque['h'] if int(s['h']) == h)
    if serie is None:
        print('   claves de dm_diferencias:', list(bloque.keys())); break
    neg = sum(v < 0 for v in serie['d'])
    chk(f'{rival} h={h}: {neg} de {len(serie["d"])} dᵢ < 0', f'{neg} negativas' in e['g'][0]['aria'])

print('\n== M9 winkler: puntaje y pendiente con la definición (ancho + 2/α · distancia fuera)')
W = D['winkler_demo']; al = 1 - W['nivel'] / 100
def wk(c, a):
    lo, hi = c - a / 2, c + a / 2
    return a + (2 / al) * (lo - W['real']) * (W['real'] < lo) + (2 / al) * (W['real'] - hi) * (W['real'] > hi)
errmax = max(abs(wk(c, a) - W['puntaje'][i][j]) for i, c in enumerate(W['centros']) for j, a in enumerate(W['anchos']))
chk(f'puntaje del precálculo = definición (máx. dif. {errmax:.2e})', errmax < 1e-6)
curva = [wk(80, a) for a in W['anchos']]
chk('centro 80: mínimo en el ancho 40 (el borde)', W['anchos'][curva.index(min(curva))] == 40)
p_izq = (wk(80, 40) - wk(80, 36)) / 4
chk(f'a la izquierda del borde la curva sube {-p_izq:.0f} por unidad de ancho que se estrecha (< 40)', abs(-p_izq - 19) < 1e-9)
lect = estado('winkler', 'inicial')['lectura']
m = re.search(r'por unidad de ancho, aquí ([−\d.]+)', lect)
print(f'   la lectura en el estado inicial (ancho 40, el mínimo) da «{m.group(1)}»; con el ancho 36 da «'
      + re.search(r'por unidad de ancho, aquí ([−\d.]+)', estado('winkler', 'c80-a36')['lectura']).group(1) + '»')
chk('intro «(la lectura da cuánto sube)»: en el estado inicial la lectura da la subida de la izquierda', m.group(1) in ('19.00',),
    f'da {m.group(1)} (la pendiente hacia la derecha); a la izquierda da −19.00, con signo negativo')
borde_no_rejilla = [c for c in W['centros'] if (2 * abs(c - W['real'])) % 4 != 0]
print(f'   centros cuyo borde exacto no cae en la rejilla de anchos (paso 4): {borde_no_rejilla}')

print('\n== M9 cobertura: afirmaciones de la intro y eje que se ajusta')
I = {m['id']: m for m in D['intervalos']['metodos']}
s = I['snaive']
chk('al 80 %, el naïve estacional queda corto en los 12 horizontes', all(v < 80 for v in s['cob80_h']), str(s['cob80_h']))
chk('al 95 %, alcanza (≥ 95) en los primeros horizontes', s['cob95_h'][0] >= 95 and s['cob95_h'][1] >= 95,
    f"h ≥ 95: {[h + 1 for h, v in enumerate(s['cob95_h']) if v >= 95]}")
for nivel, campo in [(80, 'cob80_h'), (95, 'cob95_h')]:
    sobre = [k for k, m in I.items() if all(abs(v - nivel) < 1e-9 for v in m[campo])]
    chk(f'al {nivel} % ningún método está sobre la recta en todos los horizontes', not sobre)
    arriba = [k for k, m in I.items() if all(v >= nivel for v in m[campo])]
    abajo = [k for k, m in I.items() if all(v < nivel for v in m[campo])]
    print(f'   al {nivel} %: siempre por encima {arriba}; siempre por debajo {abajo}')
print('   sesgo (en σ del 95 %):', {k: m['sesgo_en_sigma95'] for k, m in I.items()})
for nombre, nivel, ids in [('inicial', 95, ['sarima', 'ets', 'auto', 'snaive']), ('n80', 80, ['sarima', 'ets', 'auto', 'snaive']),
                           ('n80-todos', 80, list(I)), ('ninguno', 95, [])]:
    campo = 'cob80_h' if nivel == 80 else 'cob95_h'
    mn = min([nivel] + [min(I[i][campo]) for i in ids])
    desde = max(0, math.floor((mn - 2) / 10) * 10)
    y = {q['id']: q for q in estado('cobertura', nombre)['g'][0]['escalas']}['y']
    chk(f'{nombre}: eje de {desde} a 100', y['min'] == desde and y['max'] == 100, f"{y['min']}..{y['max']}")

print('\n== Quiz: descripción del gráfico')
q = json.loads((Path(__file__).parent / 'vR2_recorrido.json').read_text())['anchos']['1200']['quiz'][0]['aria']
chk(f'rango del naïve estacional al 80 %: {min(s["cob80_h"]):.1f}–{max(s["cob80_h"]):.1f}', f'entre {min(s["cob80_h"]):.1f} y {max(s["cob80_h"]):.1f}' in q, q)

print('\n== M10 tres-casos: orden de las barras = orden por la métrica')
tablas = {'airpassengers': D['backtest']['tabla'], 'trm': D['casos']['trm']['tabla'], 'nilo': D['casos']['nilo']['tabla']}
for s_ in tablas:
    for met in ['rmse', 'mae', 'mape', 'mase']:
        orden = [r['metodo'] for r in sorted(tablas[s_], key=lambda r: r[met])]
        a = aria('tres-casos', f'{s_}-{met}')
        pos = [a.find(f'. {m},') for m in orden]
        chk(f'{s_} {met}: {orden[0]} primero … {orden[-1]} último', all(p >= 0 for p in pos) and pos == sorted(pos))

print(f'\n{ok} OK, {mal} MAL')
