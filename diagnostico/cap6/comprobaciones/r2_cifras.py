#!/usr/bin/env python3
"""R2 del cap. 6 · lo que afirman las intros y lecturas tocadas en la ronda, contrastado con DATOS_CAP6
(precalculo/salidas/cap6_datos.js, el mismo objeto que se incrusta en el capítulo).

Uso: python3 diagnostico/cap6/comprobaciones/r2_cifras.py > diagnostico/cap6/comprobaciones/r2_cifras.out
"""
import json
import math
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[3]
s = (RAIZ / 'precalculo/salidas/cap6_datos.js').read_text(encoding='utf-8')
D, _ = json.JSONDecoder().raw_decode(s[s.index('{'):])
fallos = 0


def comprueba(que, cond, detalle=''):
    global fallos
    fallos += not cond
    print(f"{'OK ' if cond else 'MAL'}  {que}{('  · ' + detalle) if detalle else ''}")


# M3 · intro: «los 10 orígenes en conflicto (desmárcala para recorrer los 61)»
R = D['contraejemplos']['rmse_vs_mae']
comprueba('M3: 10 orígenes en conflicto de 61', R['n_inversiones'] == 10 and len(R['por_origen']) == 61 and
          sum(o['conflicto'] for o in R['por_origen']) == 10, f"{R['n_inversiones']} de {len(R['por_origen'])}")
tope = lambda L: math.ceil(max(max(max(map(abs, o['snaive'])), max(map(abs, o['deriva']))) for o in L) / 50) * 50
comprueba('M3: escala simétrica ±200 (conflictos) y ±250 (todos), sin recortar ninguna barra',
          tope([o for o in R['por_origen'] if o['conflicto']]) == 200 and tope(R['por_origen']) == 250)

# M4 mape-cero · tope inicial 400: dos barras cortadas; con 16 200, ninguna
MC = D['contraejemplos']['mape_cero']
comprueba('M4: con el tope 400 se cortan 2 barras; con 16 200, 0', sum(v > 400 for v in MC['ape']) == 2 and
          sum(v > 16200 for v in MC['ape']) == 0, f"mayor {MC['ape_maximo']}")

# M5 · por_mil.rmse = 76 994.5886 (R) y la original × 1000 redondeada a 1 decimal coincide
CE = D['contraejemplos']['cambio_escala']
comprueba('M5: RMSE ×1000 de R = 76994.5886; original ×1000 con 1 decimal = 76994.6',
          CE['por_mil']['rmse'] == 76994.5886 and round(CE['original']['rmse'] * 1000, 1) == 76994.6)

# M6 selección · el ganador por AICc promete MÁS en validación y comete MENOS en el bloque nuevo
S = D['fuga']['seleccion']
val = next(m for m in S['modelos'] if m['modelo'] == S['mejor_por_validacion'])
aic = next(m for m in S['modelos'] if m['modelo'] == S['mejor_por_aicc'])
comprueba('M6: AICc promete más (validación) y da menos (bloque nuevo) que el ganador por validación',
          aic['rmse_validacion'] > val['rmse_validacion'] and aic['rmse_prueba'] < val['rmse_prueba'],
          f"{aic['rmse_validacion']} > {val['rmse_validacion']}; {aic['rmse_prueba']} < {val['rmse_prueba']}")
maxeje = math.ceil(max(max(m['rmse_validacion'], m['rmse_prueba']) for m in S['modelos'] if m['rmse_prueba'] is not None) * 1.05 / 10) * 10
comprueba('M6: el eje de la dispersión acaba en 80', maxeje == 80)
F = D['fuga']['cv']['montajes']
comprueba('M6 fuga: todos los RMSE caben en el eje logarítmico 0.01–100',
          all(0.01 <= m[k] <= 100 for m in F for k in ('rmse_kfold', 'rmse_origen_movil', 'rmse_bloque_final')))

# M8 · los orígenes que gana el SARIMA con los 12 horizontes juntos (la cuenta de la intro)
G = {g['id']: g for g in D['backtest']['gana_por_origen']}
comprueba('M8: frente a auto.arima, 45.9 % = 28 de 61', round(G['auto']['gana_sarima'] * 61 / 100) == 28 and
          round(G['auto']['gana_sarima'], 1) == 45.9)
d12 = next(z for z in next(b for b in D['backtest']['dm_diferencias'] if b['id'] == 'auto')['h'] if z['h'] == 12)['d']
comprueba('M8: a h = 12, dᵢ < 0 en 23 de 61 (la otra cuenta)', sum(v < 0 for v in d12) == 23, str(sum(v < 0 for v in d12)))

# M9 winkler · estado inicial: centro 80, ancho 40 → el borde, y el mínimo de la curva
W = D['winkler_demo']
c = W['puntaje'][W['centros'].index(80)]
a = W['anchos']
comprueba('M9: con el centro en 80 el mínimo está en el ancho 40, y [60, 100] toca el observado 100',
          a[c.index(min(c))] == 40 and 80 + 40 / 2 == W['real'])
pend = (c[a.index(36)] - c[a.index(40)]) / 4
comprueba('M9: a la izquierda del borde la curva sube 19 por unidad de ancho (menos que 2/α = 40)',
          pend == 19 and math.isclose(2 / (1 - W['nivel'] / 100), 40), f"pendiente {pend}")

# M9 cobertura · intro: al 80 %, el naïve estacional por debajo en los 12 horizontes; al 95 %, alcanza en los primeros
sn = next(m for m in D['intervalos']['metodos'] if m['id'] == 'snaive')
comprueba('M9: naïve estacional al 80 %: 12 de 12 horizontes por debajo', sum(v < 80 for v in sn['cob80_h']) == 12)
primeros = [v >= 95 for v in sn['cob95_h']]
k = primeros.index(False)
comprueba('M9: naïve estacional al 95 %: alcanza el nominal en los primeros horizontes (h = 1 a k) y luego no',
          k >= 2 and not any(primeros[k:]), f"h = 1..{k}: {sn['cob95_h'][:k]}")

# M10 y tabla del M8 · las cuatro métricas del selector dan el mismo orden, con el SARIMA primero
T = D['backtest']['tabla']
ordenes = {m: [f['id'] for f in sorted(T, key=lambda f: f[m])] for m in ('rmse', 'mae', 'mape', 'mase')}
comprueba('M8/M10: RMSE, MAE, MAPE y MASE ordenan igual, SARIMA primero', len({tuple(o) for o in ordenes.values()}) == 1 and
          ordenes['rmse'][0] == 'sarima', ' > '.join(ordenes['rmse']))

# M12 quiz · la descripción del gráfico
comprueba('quiz: cobertura del 80 % del naïve estacional entre 44.3 y 47.5 %',
          f"{min(sn['cob80_h']):.1f}" == '44.3' and f"{max(sn['cob80_h']):.1f}" == '47.5')

# ---- Tras el verificador (R2_verificacion.md) ----
# mape-cero · intro: «unos pocos meses enormes dejan a todos los demás como rayas pegadas al cero» con el tope al final
# (16 200), y «el mayor de todos … basta para llevar el MAPE a cuatro cifras»
tope_max = 16200
visibles = [v for v in MC['ape'] if v / tope_max > 0.05]
resto = [v for v in MC['ape'] if v / tope_max <= 0.05]
comprueba('M4: con el tope al final, pocos meses pasan del 5 % de la altura y el resto queda por debajo del 1.5 %',
          len(visibles) <= 3 and max(resto) / tope_max < 0.015, f"{len(visibles)} meses ({[round(v, 2) for v in visibles]}); el mayor del resto {max(resto):.2f} %")
sin_mayor = (sum(MC['ape']) - MC['ape_maximo']) / (len(MC['ape']) - 1)
comprueba('M4: sin el mes del máximo el MAPE baja de cuatro cifras a tres', MC['mape'] >= 1000 and sin_mayor < 1000, f"{sin_mayor:.2f}")
comprueba('M4: la mediana queda fuera del eje con topes por debajo de ella (100 sí; 200, no)',
          MC['mape_mediano'] > 100 and MC['mape_mediano'] <= 200, str(MC['mape_mediano']))
# origen-movil · intro: «en el primer origen las dos coinciden … desde el segundo, los meses más viejos pasan a gris»
O = D['origen_movil']['animacion']['origenes']
comprueba('M7: en el primer origen la ventana deslizante abarca todo lo observado y el pronóstico es el mismo',
          O[0]['T'] == O[0]['ventana_desl'] and O[0]['sarima'] == O[0]['sarima_desl'], f"T = {O[0]['T']}, ventana {O[0]['ventana_desl']}")
comprueba('M7: desde el segundo origen la deslizante descarta meses (1 en el segundo)', O[1]['T'] - O[1]['ventana_desl'] == 1 and
          all(o['T'] - o['ventana_desl'] >= 1 for o in O[1:]))
comprueba('M7: con «Acercar» (24 meses antes del origen) lo descartado nunca está a la vista',
          all(o['T'] - o['ventana_desl'] <= o['T'] - 24 for o in O))
# M8 · la segunda cuenta, contada en el navegador con el RMSE de cada origen de la tabla (regla estricta) = la del generador
Tb = {f['id']: f for f in D['backtest']['tabla']}
sa = Tb['sarima']['rmse_origenes']
ok = all(abs(100 * sum(a < b for a, b in zip(sa, Tb[g['id']]['rmse_origenes'])) / len(sa) - g['gana_sarima']) < 1e-3
         for g in D['backtest']['gana_por_origen'])
emp = sum(a == b for a, b in zip(sa, Tb['auto']['rmse_origenes']))
comprueba('M8: la cuenta por orígenes desde rmse_origenes coincide con gana_por_origen en los 7 rivales; empates con auto.arima = 17',
          ok and emp == 17, f"empates {emp}")
# M9 winkler · al abrir (centro 80, ancho 40): estrechar +19 por unidad, ensanchar +1
comprueba('M9: al abrir, estrecharlo sube el puntaje 19 por unidad y ensancharlo, 1',
          (c[a.index(36)] - c[a.index(40)]) / 4 == 19 and (c[a.index(44)] - c[a.index(40)]) / 4 == 1)
# Tabla del M8 · «la cobertura, el puntaje de Winkler y el tiempo lo cambian»
o_w = [f['id'] for f in sorted(T, key=lambda f: f['winkler95'])]
comprueba('M8: el puntaje de Winkler ordena distinto que el RMSE', o_w != ordenes['rmse'], ' > '.join(o_w))

# Paleta por método: contraste sobre blanco ≥ 3:1 y separación entre pares (ΔE CIE76 en Lab)
def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def _rgb(h):
    return [_lin(int(h[i:i + 2], 16)) for i in (1, 3, 5)]
def _contraste(h):
    r, g, b = _rgb(h)
    return 1.05 / (0.2126 * r + 0.7152 * g + 0.0722 * b + 0.05)
def _lab(h):
    r, g, b = _rgb(h)
    X = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    Y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    Z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    return 116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z))
import re
js = (RAIZ / 'ensamblado/cap6/chapter.js').read_text(encoding='utf-8')
bloque = js[js.index('const COLOR_METODO = {'):js.index('};', js.index('const COLOR_METODO = {'))]
COL = {'secundario': '#FB6400', 'terciario': '#0e7490'}
pal = {}
for k, v in re.findall(r"(\w+): (COLORES_GRAFICO\.\w+|'#[0-9a-fA-F]{6}')", bloque):
    pal[k] = COL[v.split('.')[1]] if v.startswith('COLORES') else v.strip("'")
lineas = {k: pal[k] for k in ('sarima', 'auto', 'ets', 'stl', 'snaive', 'deriva', 'naive', 'media')}  # los que van en líneas juntos
fondo = {'observado': '#012820', 'gris': '#8795A9'}
pares = sorted((math.dist(_lab(x), _lab(y)), a, b) for i, (a, x) in enumerate(list(lineas.items()) + list(fondo.items()))
               for (b, y) in list(list(lineas.items()) + list(fondo.items()))[i + 1:] if a in lineas or b in lineas)
print('    contraste sobre blanco: ' + ', '.join(f"{k} {_contraste(v):.2f}" for k, v in lineas.items()))
print('    los cuatro pares más cercanos (ΔE): ' + '; '.join(f"{a}–{b} {d:.1f}" for d, a, b in pares[:4]))
dr_auto = math.dist(_lab(lineas['deriva']), _lab(lineas['auto']))
comprueba('paleta: los 8 métodos de las líneas llegan a 3:1 sobre blanco', all(_contraste(v) >= 3 for v in lineas.values()))
comprueba('paleta: deriva y auto.arima bien separados (ΔE > 40; antes 26.5) y ningún par por debajo de 20',
          dr_auto > 40 and pares[0][0] > 20, f"deriva–auto.arima {dr_auto:.1f}; par más cercano {pares[0][1]}–{pares[0][2]} {pares[0][0]:.1f}")

print('\nRESULTADO:', 'todo casa' if not fallos else f'{fallos} fallo(s)')
