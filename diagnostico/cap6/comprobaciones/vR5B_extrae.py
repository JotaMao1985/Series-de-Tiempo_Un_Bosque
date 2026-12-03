#!/usr/bin/env python3
"""Verificador B, R5 cap. 6: copia del HTML ENSAMBLADO los bloques de código de las soluciones
de los ejercicios 1-3 y del taller del M11 (análisis + comprobaciones), cada uno en su propia
carpeta vacía bajo el directorio de salida, tal cual (entidades deshechas). No toca nada versionado.

Uso: python3 vR5B_extrae.py <html> <dir_salida>
"""
import html, re, sys, pathlib

src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)

def bloques(trozo):
    return [(m.group(1), html.unescape(m.group(2)))
            for m in re.finditer(r'<pre><code class="language-(\w+)">(.*?)</code></pre>', trozo, re.S)]

def entre(a, b):
    i = src.index(a); j = src.index(b, i)
    return src[i:j]

piezas = {}
# Taller: los bloques del análisis (todos los de R entre el h3 y el quiz), unidos en un solo guion
t = entre('<h3>El análisis que hay que auditar</h3>', 'data-quiz="auditoria"')
piezas['taller_analisis'] = ('r', "\n".join(b for l, b in bloques(t) if l == 'r'))
c = entre('id="c6d11-panel"', '<h3>Lo que sí conviene delegar</h3>')
piezas['taller_comprobaciones'] = ('r', "\n".join(b for l, b in bloques(c) if l == 'r'))
for k in (1, 2, 3):
    s = entre(f'id="c6e{k}-sol"', '</div>\n      </div>')
    bs = bloques(s)
    for i, (l, b) in enumerate(bs):
        piezas[f'e{k}_sol_{i}'] = (l, b)

for nombre, (lang, codigo) in piezas.items():
    d = out / nombre; d.mkdir(exist_ok=True)
    ext = {'r': 'R', 'python': 'py'}.get(lang, lang)
    (d / f'bloque.{ext}').write_text(codigo + "\n", encoding="utf-8")
    print(nombre, lang, len(codigo.splitlines()), "líneas")
