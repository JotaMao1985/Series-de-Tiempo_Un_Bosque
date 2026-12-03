#!/usr/bin/env python3
"""Resumen de vR2_recorrido.json: un bloque por simulador, estado y ancho, con las alarmas
(área < 144 px, rótulos girados o solapados, datos fuera del eje, aria-label que no cambia,
desborde horizontal, guiones). Uso: python3 vR2_resumen.py > vR2_resumen.out"""
import json, re, sys
from pathlib import Path

D = json.loads((Path(__file__).parent / 'vR2_recorrido.json').read_text())
alarmas = []
ANCHO = {'1200': 1200, '800': 800, '375': 375}

for w, A in D['anchos'].items():
    print(f'\n================ {w} px ================')
    for n, m in A['modulos'].items():
        print(f'M{n}: docSw={m["docSw"]} iw={m["iw"]}  iconos: ' + ' ; '.join(m['iconos']))
        if m['docSw'] > ANCHO[w]:
            alarmas.append(f'{w} M{n}: docSw {m["docSw"]} > {w}')
        for ic in m['iconos']:
            if '"none"' in ic or 'w=0' in ic:
                alarmas.append(f'{w} M{n}: icono vacío {ic}')
    for sim, estados in A['sims'].items():
        arias = set()
        for e in estados:
            for g in e['g']:
                arias.add(g.get('aria'))
                ar = g.get('area', {})
                esc = {s['id']: s for s in g.get('escalas', [])}
                x, y = esc.get('x', {}), esc.get('y', {})
                print(f'\n[{sim} · {e["estado"]} · {w}] marco={e["alturas"]} área={ar.get("w")}x{ar.get("h")} leyenda_h={g.get("leyendaH")}'
                      f' docSw={e["docSw"]} sw/cw={e["sw"]}/{e["cw"]}')
                print(f'   y: {y.get("type")} [{y.get("min")}, {y.get("max")}] título={y.get("titulo")!r} cabe={y.get("tituloCabe")} rótulos={y.get("rotulos")}')
                print(f'   x: {x.get("type")} rot={x.get("rot")} gap={x.get("minGap")} título={x.get("titulo")!r} rótulos({len(x.get("rotulos", []))})={x.get("rotulos")}')
                print(f'   leyenda: {g.get("leyenda")}')
                print(f'   conjuntos: ' + ' | '.join(f'{d["label"]!r}:{d.get("color")}' + (f' bg={d.get("bg")}' if d['type'] == 'bar' else '') + (f' rango={[round(v, 4) for v in d["rango"]]}' if d['rango'] else ' (vacío)') for d in g.get('ds', [])))
                if g.get('fueraEje'): print(f'   FUERA DEL EJE: {g["fueraEje"]}')
                if g.get('anchoBarra') is not None: print(f'   ancho de barra: {g["anchoBarra"]} px')
                if g.get('marca'): print(f'   marca vertical: {g["marca"]}')
                print(f'   aria: {g.get("aria")}')
                if ar.get('h') is not None and ar['h'] < 144:
                    alarmas.append(f'{w} {sim} {e["estado"]}: área {ar["h"]} px')
                if x.get('rot'):
                    alarmas.append(f'{w} {sim} {e["estado"]}: eje x girado {x["rot"]}°')
                if x.get('minGap') is not None and x['minGap'] < 3:
                    alarmas.append(f'{w} {sim} {e["estado"]}: rótulos x a {x["minGap"]} px')
                if y.get('tituloCabe') is False:
                    alarmas.append(f'{w} {sim} {e["estado"]}: título y no cabe ({y.get("titulo")})')
                for s in g.get('escalas', []):
                    if s.get('guion'):
                        alarmas.append(f'{w} {sim} {e["estado"]}: guion en eje {s["id"]}')
            print(f'   salida: {e["outputs"]}  casillas: {e["checks"]}')
            print(f'   lectura: {e["lectura"]}')
            if e['docSw'] > ANCHO[w] or e['sw'] > e['cw'] + 1:
                alarmas.append(f'{w} {sim} {e["estado"]}: desborde docSw={e["docSw"]} sw/cw={e["sw"]}/{e["cw"]}')
            if e['lectura'] and re.search(r'(^|[\s(\[=:,;±×|])-\.?\d', e['lectura']):
                alarmas.append(f'{w} {sim} {e["estado"]}: guion en la lectura')
            for g in e['g']:
                if g.get('aria') and re.search(r'(^|[\s(\[=:,;±×|])-\.?\d', g['aria']):
                    alarmas.append(f'{w} {sim} {e["estado"]}: guion en el aria-label')
        if len(estados) > 1 and len(arias) == 1:
            alarmas.append(f'{w} {sim}: el aria-label no cambia en {len(estados)} estados')
        print(f'\n   >> {sim} {w}: {len(arias)} aria-label distintos en {len(estados)} estados')
    q = A.get('quiz', [])
    for g in q:
        esc = {s['id']: s for s in g.get('escalas', [])}
        print(f'\n[quiz · {w}] alto={g["alto"]} área={g.get("area")} y={esc["y"]["min"]}..{esc["y"]["max"]} rótulos y={esc["y"]["rotulos"]} x={esc["x"]["rotulos"]} rot={esc["x"]["rot"]} gap={esc["x"].get("minGap")}')
        print(f'   leyenda: {g["leyenda"]}\n   aria: {g["aria"]}')
        if g.get('area', {}).get('h', 999) < 144: alarmas.append(f'{w} quiz: área {g["area"]["h"]}')
    for tid, cols in A.get('tablas', {}).items():
        for t in cols:
            print(f'[tabla {tid} · {w}] por {t["col"]!r}: {t["orden"]} destacada={t["destacada"]} desplaza={t["desplaza"]} ({t["sw"]}/{t["cw"]}) estado={t["estado"]!r}')

print('\n================ eventos de consola ================')
for ev in D.get('eventos', []):
    print(ev)
print('\n================ ALARMAS ================')
for a in alarmas:
    print(a)
print(f'{len(alarmas)} alarmas')
