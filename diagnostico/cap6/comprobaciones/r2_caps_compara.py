#!/usr/bin/env python3
"""R2 del cap. 6 · los caps. 2 a 5 antes y después de la escala estricta de crearGraficoBarras.

Compara r2_caps_antes.json y r2_caps_despues.json (r2_caps.js): por capítulo, ancho, módulo y lienzo, todo lo medido
(aria-label, área, leyenda, ejes con sus mínimos, máximos y rótulos pintados, conjuntos), y además las tablas, los
recortes y la consola. Ninguno de esos capítulos pide la escala estricta: todo debe salir igual.

Uso: python3 diagnostico/cap6/comprobaciones/r2_caps_compara.py > diagnostico/cap6/comprobaciones/r2_caps_compara.out
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(AQUI, 'r2_caps_antes.json')))
D = json.load(open(os.path.join(AQUI, 'r2_caps_despues.json')))
difs = 0
ruido = 0
barras = lienzos = 0
TOL = 0.15  # px (±1 en los enteros): las medidas de maquetación oscilan una décima entre dos cargas (anchos de tabla, huecos entre rótulos)


def igual(x, y):
    """Igualdad profunda que tolera diferencias numéricas de hasta TOL (cuenta las que tolera)."""
    global ruido
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(igual(x[k], y[k]) for k in x)
    if isinstance(x, list) and isinstance(y, list):
        return len(x) == len(y) and all(igual(a, b) for a, b in zip(x, y))
    if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool) and x != y:
        # los enteros (scrollWidth, clientWidth) redondean: ±1 px es la misma décima
        if abs(x - y) <= (1 if isinstance(x, int) and isinstance(y, int) else TOL):
            ruido += 1
            return True
        return False
    return x == y
for cap in sorted(A['r'], key=str):
    for ancho in sorted(A['r'][cap], key=int):
        ma, md = A['r'][cap][ancho]['modulos'], D['r'][cap][ancho]['modulos']
        for n in sorted(ma, key=int):
            a, d = ma[n], md.get(n)
            if d is None:
                print(f'cap{cap} {ancho} M{n}: falta en el después'); difs += 1; continue
            for i, (ga, gd) in enumerate(zip(a['canv'], d['canv'])):
                lienzos += 1
                barras += ga.get('tipo') == 'bar'
                if not igual(ga, gd):
                    difs += 1
                    claves = sorted(k for k in set(ga) | set(gd) if not igual(ga.get(k), gd.get(k)))
                    print(f"cap{cap} {ancho} M{n} lienzo {i} ({ga.get('sim')}, {ga.get('tipo')}): difiere en {claves}")
            if len(a['canv']) != len(d['canv']):
                difs += 1; print(f'cap{cap} {ancho} M{n}: {len(a["canv"])} → {len(d["canv"])} lienzos')
            for k in ('tablas', 'recortados', 'sims', 'mapas'):
                if not igual(a.get(k), d.get(k)):
                    difs += 1; print(f'cap{cap} {ancho} M{n}: {k} difiere')
ea = [e for e in (A.get('eventos') or []) if 'favicon' not in e.get('txt', '')]
ed = [e for e in (D.get('eventos') or []) if 'favicon' not in e.get('txt', '')]
print(f"\nconsola sin el favicon: antes {len(ea)}, después {len(ed)} {ed[:3]}")
print(f'{lienzos} lienzos medidos (de ellos {barras} de barras) en los caps. {", ".join(map(str, sorted(A["r"], key=str)))} a {", ".join(sorted(A["r"][next(iter(A["r"]))], key=int))} px')
print(f'diferencias de ≤ {TOL} px (±1 en anchos enteros) toleradas (ruido de maquetación entre dos cargas): {ruido}')
print('RESULTADO:', 'idénticos antes y después' if not difs and len(ea) == len(ed) else f'{difs} diferencia(s)')
sys.exit(1 if difs else 0)
