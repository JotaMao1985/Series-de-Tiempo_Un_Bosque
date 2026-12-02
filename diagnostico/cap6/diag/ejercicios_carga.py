"""Diagnóstico cap. 6 · carga de lectura por módulo y dónde aparece la primera tarea.

    python3 diagnostico/cap6/diag/ejercicios_carga.py > diagnostico/cap6/diag/ejercicios_carga.out

Adaptado de diagnostico/cap5/diag/ejercicios_carga.py. Por módulo: palabras de prosa
(sin <pre>, sin <script>, sin comentarios, fórmulas en bloque como una palabra), líneas
de código, simuladores, bloques code-tabs, tablas ordenables, duración declarada en
courseData y minutos a 150 y 200 palabras por minuto. Luego, las tareas: los dos
`data-quiz`, los `ejercicio-guiado`, «Para practicar», y las consignas de los simuladores.
"""
import re, pathlib
raiz = pathlib.Path(__file__).resolve().parents[3]
html = (raiz / 'Htmls_Series/capitulo-6-pronostico-evaluacion.html').read_text(encoding='utf8')
L = html.split('\n')

ini = [i for i, l in enumerate(L) if re.search(r'<template id="module-\d+">', l)]
fin = [i for i, l in enumerate(L) if '</template>' in l]
dur = {int(m.group(1)): int(m.group(2)) for m in re.finditer(r'\{ id: (\d+), title: "[^"]*", shortTitle: "[^"]*", duration: "(\d+) min"', html)}

def prosa(trozo):
    t = re.sub(r'<!--.*?-->', ' ', trozo, flags=re.S)
    t = re.sub(r'<pre.*?</pre>', ' ', t, flags=re.S)
    t = re.sub(r'<script.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'\$\$.*?\$\$', ' FORMULA ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return t
pal = lambda t: len(re.findall(r'[A-Za-zÁÉÍÓÚáéíóúñÑü]+', prosa(t)))

print(f"{'Mód':>3} {'líneas':>11} {'palabras':>8} {'código':>6} {'simul':>5} {'tabs':>4} {'rank':>4} {'dur.decl':>8} {'min@150':>7} {'min@200':>7}")
filas = []
for k, a in enumerate(ini, start=1):
    b = next(f for f in fin if f > a)
    trozo = '\n'.join(L[a:b + 1])
    palabras = pal(trozo)
    codigo = sum(len(p.split('\n')) for p in re.findall(r'<pre.*?</pre>', trozo, flags=re.S))
    sims = len(re.findall(r'data-simulador="', trozo))
    tabs = len(re.findall(r'class="code-tabs', trozo))
    rank = len(re.findall(r'data-ranking="', trozo))
    filas.append((k, a + 1, b + 1, palabras, codigo, sims))
    print(f"{k:>3} {a+1:>5}-{b+1:<5} {palabras:>8} {codigo:>6} {sims:>5} {tabs:>4} {rank:>4} {dur.get(k, 0):>8} {palabras/150:>7.1f} {palabras/200:>7.1f}")

qa = next(i for i, l in enumerate(L) if 'data-quiz="auditoria"' in l) + 1
q6 = next(i for i, l in enumerate(L) if 'data-quiz="cap6"' in l) + 1
ej = [i + 1 for i, l in enumerate(L) if 'class="ejercicio-guiado"' in l]
pp = [i + 1 for i, l in enumerate(L) if 'Para practicar' in l]
xl = [i + 1 for i, l in enumerate(L) if '.xlsx' in l]
sm = [i + 1 for i, l in enumerate(L) if 'simulacro' in l.lower() and '<' in l][:5]
m11 = filas[10]
antes_qa = pal('\n'.join(L[m11[1] - 1:qa - 1]))
tot_m1_m10 = sum(f[3] for f in filas[:10])
print(f"\nPrimera tarea con respuesta comprobable: quiz «auditoria» en la línea {qa} (M11); quiz cap6 en {q6} (M12); ejercicios en {ej}")
print(f"«Para practicar» en el capítulo: {len(pp)} {pp}")
print(f"Enlaces a .xlsx: {xl}; líneas con «simulacro»: {sm}")
print(f"Prosa antes de esa tarea: M1-M10 {tot_m1_m10} palabras + M11 hasta el quiz {antes_qa} = {tot_m1_m10 + antes_qa}")
print(f"  a 150 ppm: {(tot_m1_m10 + antes_qa)/150:.0f} min; a 200 ppm: {(tot_m1_m10 + antes_qa)/200:.0f} min")
print(f"  duración declarada M1-M10: {sum(dur[k] for k in range(1, 11))} min; M11 entero: {dur.get(11)} min; M12: {dur.get(12)} min")
print(f"  líneas de código M1-M10: {sum(f[4] for f in filas[:10])}; simuladores M1-M10: {sum(f[5] for f in filas[:10])}")
m12 = filas[11]
antes_q6 = pal('\n'.join(L[m12[1] - 1:q6 - 1]))
print(f"M12 hasta el quiz cap6: {antes_q6} palabras")

print("\nConsignas de los simuladores (párrafo simulador-intro) por módulo:")
for k, a, b, *_ in filas:
    trozo = '\n'.join(L[a - 1:b])
    for m in re.finditer(r'data-simulador="([^"]+)".*?<p class="simulador-intro">(.*?)</p>', trozo, flags=re.S):
        lin = a + trozo[:m.start()].count('\n')
        t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(2))).strip()
        print(f"  M{k} l.{lin} [{m.group(1)}]: {t}")
print("\nPreguntas (¿…?) en la prosa por módulo (fuera de <pre>):")
for k, a, b, *_ in filas:
    t = prosa('\n'.join(L[a - 1:b]))
    print(f"  M{k}: {t.count('¿')}")
print("\nImperativos dirigidos al lector fuera de los simuladores (calcula, comprueba, intenta, antes de seguir, apunta, predice):")
for k, a, b, *_ in filas:
    t = prosa('\n'.join(L[a - 1:b]))
    hits = re.findall(r'[^.]{0,60}\b(?:[Cc]alcula|[Cc]omprueba|[Ii]ntenta|[Aa]ntes de seguir|[Aa]punta|[Pp]redice|[Pp]iensa|[Rr]esponde|[Dd]ecide)\b[^.]{0,80}', t)
    print(f"  M{k}: {len(hits)}")
    for h in hits: print('     ·', re.sub(r'\s+', ' ', h).strip()[:170])
