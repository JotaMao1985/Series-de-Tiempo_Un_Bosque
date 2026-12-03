#!/usr/bin/env python3
"""R2 del cap. 6 · resumen comparado de r2_recorrido_antes.json y r2_recorrido_despues.json (mismo guion).

Por simulador y ancho, sobre todos los estados medidos: área de dibujo mínima, `aria-label` distintos, rótulos del eje x
en el estado inicial, solapes y rótulos fuera, datos fuera del eje, conjuntos que no dibujan nada, entradas de leyenda,
marcadores recortados y guiones; colores por método en todo el capítulo; tablas ordenables; gráfico del quiz; iconos
vacíos; desbordes de página; consola.

Uso: python3 diagnostico/cap6/comprobaciones/r2_resumen.py > diagnostico/cap6/comprobaciones/r2_resumen.out
"""
import json
import os
from collections import defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
D = {e: json.load(open(os.path.join(AQUI, f'r2_recorrido_{e}.json'))) for e in ('antes', 'despues')}
ANCHOS = ('1200', '800', '375')


def graficos(d, ancho):
    """(simulador, estado) → lista de medidas de lienzo"""
    out = defaultdict(list)
    for nombre, e in d['estados'][ancho].items():
        sim, est = nombre.split(':', 1)
        for g in e['graficos']:
            out[sim].append((est, g, e))
    q = d['extra'][ancho]['quiz'] or []
    for g in q:
        out['quiz'].append(('inicial', g, {'lectura': '', 'guiones': 0}))
    return out


def eje(g, ident):
    return next((e for e in g.get('escalas', []) if e['id'] == ident), {})


def resumen_sim(lista):
    areas = [g['area']['h'] for _, g, _ in lista if 'area' in g]
    anchos = [g['area']['w'] for _, g, _ in lista if 'area' in g]
    arias = {g.get('aria') for _, g, _ in lista}
    solapes = sum(len(eje(g, 'x').get('solapes') or []) for _, g, _ in lista)
    fuera = sum(len(eje(g, 'x').get('fuera') or []) for _, g, _ in lista)
    fuera_eje = sum(sum(f['arriba'] + f['abajo'] for f in (g.get('fueraEje') or [])) for _, g, _ in lista)
    invis = sorted({f"{f['label']}: {f['motivo']}" for _, g, _ in lista for f in (g.get('invisibles') or [])})
    recortes = sum(sum(p['recorte']) for _, g, _ in lista for p in (g.get('puntos') or []))
    guiones = sum(e.get('guiones') or 0 for _, _, e in lista)
    guion_ejes = sum(len(x.get('guion') or []) for _, g, _ in lista for x in g.get('escalas', []))
    ini = next((g for est, g, _ in lista if est == 'inicial'), lista[0][1])
    x, y = eje(ini, 'x'), eje(ini, 'y')
    ley = max((g['legend']['lineas'] for _, g, _ in lista if 'legend' in g), default=0)
    giro = max((eje(g, 'x').get('giro') or 0 for _, g, _ in lista), default=0)
    return dict(n=len(lista), area_min=min(areas) if areas else None, ancho_min=min(anchos) if anchos else None,
                arias=len(arias), solapes=solapes, fuera=fuera, fuera_eje=fuera_eje, invis=invis, recortes=recortes,
                guiones=guiones + guion_ejes, ley=ley, giro=giro,
                x0=','.join(x.get('ticks', [])[:16]), y0=f"{y.get('type')} {y.get('min')}..{y.get('max')} «{y.get('title') or ''}» / x «{x.get('title') or ''}»",
                aria0=ini.get('aria'))


print('# R2 del cap. 6 · antes (HEAD) frente a después (árbol de trabajo), el mismo guion\n')
for e in ('antes', 'despues'):
    ev = [x for x in (D[e]['eventos'] or []) if 'favicon' not in x['txt']]
    print(f"consola {e}: {len(D[e]['eventos'] or [])} evento(s); sin contar el 404 del favicon: {len(ev)} {ev[:5]}")

peor = {'antes': [], 'despues': []}
for ancho in ANCHOS:
    print(f'\n################ {ancho} px')
    ga, gd = graficos(D['antes'], ancho), graficos(D['despues'], ancho)
    for sim in ga:
        a, d = resumen_sim(ga[sim]), resumen_sim(gd.get(sim, []))
        peor['antes'].append((a['area_min'], sim, ancho)); peor['despues'].append((d['area_min'], sim, ancho))
        print(f"\n[{sim}] estados {a['n']} → {d['n']}")
        print(f"  área de dibujo mínima (alto) {a['area_min']} → {d['area_min']} px · ancho mínimo {a['ancho_min']} → {d['ancho_min']} px · leyenda máx. {a['ley']} → {d['ley']} línea(s)")
        print(f"  aria-label distintos {a['arias']} → {d['arias']}")
        print(f"  solapes x {a['solapes']} → {d['solapes']} · rótulos fuera {a['fuera']} → {d['fuera']} · datos fuera del eje y {a['fuera_eje']} → {d['fuera_eje']} · marcadores recortados {a['recortes']} → {d['recortes']} · guiones {a['guiones']} → {d['guiones']}")
        if a['invis'] or d['invis']:
            print(f"  no dibujan nada: {a['invis']} → {d['invis']}")
        print(f"  eje x inicial: {a['x0']}\n            →  {d['x0']}   (giro máximo de los rótulos {a['giro']}° → {d['giro']}°)")
        print(f"  ejes: {a['y0']}\n     →  {d['y0']}")
        print(f"  aria inicial: {a['aria0']!r}\n            →  {d['aria0']!r}")

print('\n################ áreas por debajo de 144 px (mínimo sobre todos los estados)')
for e in ('antes', 'despues'):
    bajo = sorted(x for x in peor[e] if x[0] is not None and x[0] < 144)
    print(f"{e}: {len(bajo)} lienzo×ancho  {bajo}")

print('\n################ colores por método (todas las series de todos los lienzos y estados, después)')
METODOS = ['SARIMA', 'SARIMA airline', 'auto.arima', 'ETS sobre log', 'STL + ARIMA', 'Naive estacional', 'Deriva', 'Naive',
           'Media', 'SARIMA, ventana deslizante']
for e in ('antes', 'despues'):
    col = defaultdict(set)
    for ancho in ANCHOS:
        for nombre, st in D[e]['estados'][ancho].items():
            for g in st['graficos']:
                for ds in g.get('datasets', []):
                    lab = ds.get('label') or ''
                    base = lab.split(' (')[0]
                    if base in METODOS:
                        c = ds.get('color') if isinstance(ds.get('color'), str) else ds.get('bg')
                        if isinstance(c, str):
                            col[base].add(f"{c}@{nombre.split(':')[0]}")
        for g in D[e]['extra'][ancho]['quiz'] or []:
            for ds in g.get('datasets', []):
                if (ds.get('label') or '') in METODOS and isinstance(ds.get('color'), str):
                    col[ds['label']].add(f"{ds['color']}@quiz")
    print(f'\n{e}:')
    for m in METODOS:
        if m in col:
            colores = sorted({x.split('@')[0] for x in col[m]})
            print(f"  {m:28} {len(colores)} color(es): " + '; '.join(f"{c} en {sorted({x.split('@')[1] for x in col[m] if x.startswith(c + '@')})}" for c in colores))

print('\n################ tablas ordenables')
for e in ('antes', 'despues'):
    for ancho in ANCHOS:
        for t, v in D[e]['extra'][ancho]['tablas'].items():
            m = v['medida']
            print(f"{e} {ancho} {t}: marco {m['marcoCw']} / tabla {m['tablaSw']} desplaza {m['desplaza']} · columnas visibles sin desplazar: {', '.join(m['visibles'])}")
            if ancho == '1200':
                print(f"    caption: {m['caption']}")
    print()
for ancho in ('1200',):
    for t in ('backtest', 'nilo'):
        for col in D['despues']['extra'][ancho]['tablas'][t]['orden']:
            a = D['antes']['extra'][ancho]['tablas'][t]['orden'].get(col)
            d = D['despues']['extra'][ancho]['tablas'][t]['orden'][col]
            print(f"  {t} por {col}: {'mismo orden y estado' if a == d else 'CAMBIA'} · {d['estado']}")

print('\n################ gráfico del quiz')
for e in ('antes', 'despues'):
    for ancho in ANCHOS:
        for g in D[e]['extra'][ancho]['quiz'] or []:
            y = eje(g, 'y')
            print(f"{e} {ancho}: área {g['area']['w']}x{g['area']['h']} · y {y.get('min')}..{y.get('max')} «{y.get('title')}» · aria {g['aria']!r}")

print('\n################ iconos de Font Awesome que no se dibujan')
for e in ('antes', 'despues'):
    print(e, json.dumps(D[e]['extra']['1200']['iconosVacios'], ensure_ascii=False))

print('\n################ desbordes de página y elementos recortados por <main>')
for e in ('antes', 'despues'):
    for ancho in ANCHOS:
        meds = D[e]['medidas'][ancho]
        docsw = {m['docSw'] for m in meds.values()}
        rec = sum(len(m['recortados']) for m in meds.values())
        des = sum(len(m['desbordan']) for m in meds.values())
        print(f"{e} {ancho}: docSw {sorted(docsw)} · recortados {rec} · desbordan {des}")
