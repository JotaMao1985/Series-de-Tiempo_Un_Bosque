"""Diagnóstico cap. 6 · qué series usa la práctica de los caps. 1–6, MEDIDO.

    Rscript diagnostico/cap6/diag/ejercicios_series_lista.R > diagnostico/cap6/diag/ejercicios_series_lista.out
    python3 diagnostico/cap6/diag/ejercicios_series_usadas.py > diagnostico/cap6/diag/ejercicios_series_usadas.out

Instrumentos: cada bloque `ejercicio-guiado` (incluye los de «Para practicar»), cada
`AUTOEVALUACIONES['…']` y, aparte, cada `SIMULACROS['…']`. Se buscan como palabra entera
(sensible a mayúsculas) los 152 conjuntos de datos instalados (datasets, forecast,
tsibbledata, fpp3, tsibble), más «TRM» y «simulad». Los nombres que son también palabras
corrientes se listan con su contexto para descartarlos a mano en el informe.
"""
import re, pathlib, collections
raiz = pathlib.Path(__file__).resolve().parents[3]
nombres = [l.split('\t')[1].strip() for l in (raiz / 'diagnostico/cap6/diag/ejercicios_series_lista.out').read_text().splitlines() if '\t' in l]
nombres = sorted(set(nombres) | {'TRM'}, key=len, reverse=True)
ambiguas = {'CO2', 'gas', 'gold', 'prices', 'insurance', 'tourism', 'women', 'trees', 'cars', 'rivers', 'sleep', 'state', 'stack', 'islands', 'quakes', 'precip', 'volcano', 'faithful', 'pressure', 'Orange', 'randu', 'morley', 'warpbreaks', 'esoph', 'crimtab', 'freeny', 'longley', 'airquality'}

def bloques(html):
    L = html.split('\n')
    tpl = [i for i, l in enumerate(L) if '<template id="module-' in l]
    def modulo(i):
        k = [j for j, t in enumerate(tpl) if t <= i]
        return k[-1] + 1 if k else None
    out = []
    marcas = [i for i, l in enumerate(L) if 'class="ejercicio-guiado' in l]
    for a in marcas:
        b = next((j for j in range(a + 1, len(L)) if 'class="ejercicio-guiado' in L[j] or '</template>' in L[j]), len(L))
        idm = re.search(r'aria-controls="([^"]+)-(?:pista|sol)', '\n'.join(L[a:b]))
        out.append(('guiado', f"M{modulo(a)} l.{a+1} {idm.group(1) if idm else ''}", '\n'.join(L[a:b])))
    for m in re.finditer(r"AUTOEVALUACIONES\['([^']+)'\] = \[", html):
        if m.group(1) == 'id': continue          # el comentario que documenta el motor
        i = m.start(); f = html.find('\n    ];', i)
        out.append(('quiz', f"quiz {m.group(1)} l.{html[:i].count(chr(10))+1}", html[i:f]))
    for m in re.finditer(r"SIMULACROS\['([^']+)'\] = \{", html):
        i = m.start(); f = html.find('\n    };', i)
        out.append(('simulacro', f"simulacro {m.group(1)} l.{html[:i].count(chr(10))+1}", html[i:f]))
    return out

total = collections.defaultdict(lambda: collections.defaultdict(list))
for cap in range(1, 7):
    f = next((raiz / 'Htmls_Series').glob(f'capitulo-{cap}-*.html'))
    html = f.read_text(encoding='utf8')
    print(f'\n################ Cap. {cap} · {f.name}')
    for tipo, etiqueta, txt in bloques(html):
        t = re.sub(r'<[^>]+>', ' ', txt)
        hall = []
        for n in nombres:
            for m in re.finditer(r'(?<![A-Za-z0-9_.])' + re.escape(n) + r'(?![A-Za-z0-9_])', t):
                ctx = re.sub(r'\s+', ' ', t[max(0, m.start() - 50):m.end() + 50])
                hall.append((n, ctx)); break
        for alias, serie in (('Nilo', 'Nile'), ('nilo', 'Nile')):
            if re.search(r'(?<![A-Za-z])' + alias + r'(?![A-Za-z])', t) and serie not in [h[0] for h in hall]:
                hall.append((serie, '(alias «' + alias + '»)'))
        sim = len(re.findall(r'simulad[ao]s?\b|arima\.sim', t, flags=re.I))
        nom = [h[0] for h in hall if h[0] not in ambiguas]
        amb = [h for h in hall if h[0] in ambiguas]
        print(f'  [{tipo}] {etiqueta}: {", ".join(nom) or "—"}' + (f' · «simulad» ×{sim}' if sim else ''))
        for n, c in amb: print(f'      (ambigua «{n}»: …{c}…)')
        for n in nom: total[n][cap].append(tipo)
        if sim: total['(simulada)'][cap].append(tipo)

print('\n################ Resumen: serie → capítulos donde aparece en la práctica (guiado/quiz/simulacro)')
for n in sorted(total, key=lambda k: (min(total[k]), k)):
    print(f'  {n:22s} ' + ' · '.join(f'cap{c}: ' + ','.join(f'{t}×{v.count(t)}' for t in sorted(set(v))) for c, v in sorted(total[n].items())))
print('\n################ Usadas en la práctica de los caps. 2–5 (guiado o quiz), que el cap. 6 no debería repetir:')
print('  ' + ', '.join(sorted(n for n in total if any(c in total[n] and any(t in ('guiado', 'quiz') for t in total[n][c]) for c in (2, 3, 4, 5)))))
print('\n################ Usadas en la práctica del cap. 1 (guiado o quiz):')
print('  ' + ', '.join(sorted(n for n in total if 1 in total[n] and any(t in ('guiado', 'quiz') for t in total[n][1]))))
print('\n################ Las del cap. 6 y dónde se habían usado antes:')
for n in sorted(total):
    if 6 in total[n]:
        print(f'  {n}: ' + ', '.join(f'cap{c}' for c in sorted(total[n]) if c != 6))
