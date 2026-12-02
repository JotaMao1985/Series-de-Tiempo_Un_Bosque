"""Diagnóstico cap. 6 · ¿están las respuestas en pantalla antes de llegar al ítem?

    python3 diagnostico/cap6/diag/ejercicios_en_pantalla.py > diagnostico/cap6/diag/ejercicios_en_pantalla.out

Busca, en la prosa visible de M1–M12 hasta el quiz cap6 (sin <script>; con el código de <pre>
aparte), las cifras y frases que responden cada ítem de los dos quiz y cada ejercicio. Para el
taller del M11 mira además lo que queda DEBAJO del quiz en el mismo módulo (la lista de
verificación y el bloque de código), que se ve con solo desplazarse.
"""
import re, pathlib
raiz = pathlib.Path(__file__).resolve().parents[3]
html = (raiz / 'Htmls_Series/capitulo-6-pronostico-evaluacion.html').read_text(encoding='utf8')
L = html.split('\n')
ini = [i for i, l in enumerate(L) if re.search(r'<template id="module-\d+">', l)]
fin = [next(j for j in range(i, len(L)) if '</template>' in L[j]) for i in ini]

def limpia(t, con_codigo):
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    if not con_codigo:
        t = re.sub(r'<pre.*?</pre>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = t.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')
    t = re.sub(r'\\,', '', t).replace('\\mathbf', '').replace('$', '')
    return re.sub(r'\s+', ' ', t)

modulos = {k + 1: (a, b) for k, (a, b) in enumerate(zip(ini, fin))}
q_aud = next(i for i, l in enumerate(L) if 'data-quiz="auditoria"' in l)
q_cap = next(i for i, l in enumerate(L) if 'data-quiz="cap6"' in l)

def busca(sondas, hasta, desde=None, etiqueta=''):
    for s in sondas:
        hits = []
        for k, (a, b) in modulos.items():
            a2 = a if desde is None else max(a, desde)
            b2 = min(b, hasta)
            if a2 >= b2: continue
            for con in (False, True):
                t = limpia('\n'.join(L[a2:b2]), con)
                if s.lower() in t.lower():
                    i = t.lower().index(s.lower())
                    hits.append(f"M{k}{'(código)' if con else ''}: …{t[max(0, i-70):i+len(s)+70]}…")
                    break
        print(f"   «{s}» → {len(hits)} módulo(s)")
        for h in hits: print('       ', h)

print('=== Quiz cap6 (M12): ¿qué hay en M1–M11 y en M12 antes del quiz? ===')
items = {
 'Q1 (M1) residuales 10.16 frente a 18.92': ['10.155', '10.16', '18.92', 'Training set'],
 'Q2 (M5) MASE = MAE/Q': ['MASE} = \\frac{\\text{MAE}}{Q}', 'MASE = MAE/Q'],
 'Q3 (M4) MAPE TRM 1093 y MASE 0.6062': ['1093', '0.6062', '16 091', '116.73', 'es decir, mejor que la referencia', 'El sMAPE tampoco lo arregla'],
 'Q4 (M6) k-fold 0.0476 frente a 0.0391': ['0.0476', '0.0391', 'se queda corto en la dirección segura'],
 'Q5 (M7) 61 orígenes': ['61 orígenes', '61 \\times 12 = 732', 'T_0 = 72'],
 'Q6 (M9) snaive 46 % al 80, 93.4 % al 95': ['46.0', '93.4', 'desplazado casi una desviación típica', 'del lado equivocado'],
 'Q7 (M8) DM SARIMA vs auto.arima': ['0.9662', '45.9', 'mismo modelo con distinto nombre', 'mismo modelo con otro nombre', '118.61'],
 'Q8 (M10) Nilo partición frente a 36 orígenes': ['122.28', '125.05', '121.37', 'justo después del escalón'],
}
for k, v in items.items():
    print(f'\n{k}'); busca(v, q_cap)

print('\n=== Ejercicios (M12) ===')
ejs = {
 'E1 USAccDeaths': ['USAccDeaths', '331.33', '434.92', '288.83'],
 'E2 co2': ['co2', '7.60', '21.99', '17.13', 'en una serie casi plana'],
 'E3 Nilo, cobertura': ['0.7312', 'cubren el 100', 'Los cinco métodos cubren', '-0.874', '50\\,\\%', 'innecesariamente ancho'],
}
for k, v in ejs.items():
    print(f'\n{k}'); busca(v, q_cap)

print('\n=== Taller (M11): lo que hay ANTES del quiz y lo que hay DEBAJO, en el mismo módulo ===')
a11, b11 = modulos[11]
antes = limpia('\n'.join(L[a11:q_aud]), False)
print('   antes del quiz (prosa):', re.sub(r'\s+', ' ', antes)[:900])
debajo = '\n'.join(L[q_aud:b11])
print('\n   debajo del quiz: filas de la lista de verificación con su cifra:')
for m in re.finditer(r'<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>', debajo):
    print('     ·', limpia(m.group(1), True).strip(), '|', limpia(m.group(3), True).strip())
print('\n   debajo del quiz: comentarios numerados del bloque R:')
for m in re.finditer(r'^# (\d)\. (.*)$', debajo, flags=re.M):
    print('     ·', m.group(1), m.group(2))
print('\n   ¿el enunciado anuncia cuántos son?', bool(re.search(r'hay <strong>seis</strong>', '\n'.join(L[q_aud:q_aud+12]))),
      '| ¿el título del quiz lo dice?', 'Encuentra los seis fallos' in '\n'.join(L[q_aud:q_aud+3]),
      '| ¿el objetivo del módulo lo dice?', 'seis errores reales' in '\n'.join(L[a11:q_aud]))
