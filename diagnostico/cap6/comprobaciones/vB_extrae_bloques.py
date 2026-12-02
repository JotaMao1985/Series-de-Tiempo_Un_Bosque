#!/usr/bin/env python3
"""vB · Extrae cada bloque R/Python del HTML ensamblado del cap. 6, tal como lo copia
el estudiante (textContent del <code>), a archivos sueltos en una carpeta vacía.
Uso: python3 -I vB_extrae_bloques.py <html> <carpeta_destino>
Imprime el módulo (id de la sección/plantilla más cercana) de cada bloque."""
import html as H, re, sys
from pathlib import Path
src = Path(sys.argv[1]).read_text(encoding="utf-8")
dest = Path(sys.argv[2]); dest.mkdir(parents=True, exist_ok=True)
pat = re.compile(r'<pre><code class="language-(r|python)">(.*?)</code></pre>', re.S)
anclas = [(m.start(), m.group(1)) for m in re.finditer(r'<template id="([^"]+)"', src)]
for k, m in enumerate(pat.finditer(src)):
    lang, cuerpo = m.group(1), m.group(2)
    # textContent: quita etiquetas (no debería haber) y decodifica entidades
    # En HTML5 un '<' seguido de espacio es texto: solo cuentan las etiquetas reales.
    etiquetas = re.findall(r'</?[A-Za-z][^>]*>', cuerpo)
    texto = H.unescape(re.sub(r'</?[A-Za-z][^>]*>', '', cuerpo))
    modulo = max((a for a in anclas if a[0] < m.start()), default=(0, '?'))[1]
    ext = 'R' if lang == 'r' else 'py'
    nombre = f"b{k:02d}_{modulo}.{ext}"
    (dest / nombre).write_text(texto, encoding="utf-8")
    lineas_marca = sum(1 for l in texto.splitlines() if '#>' in l)
    en_linea = sum(1 for l in texto.splitlines() if '#>' in l and not l.strip().startswith('#>'))
    dolar = texto.count('$')
    print(f"{nombre:40s} lang={lang:6s} lineas={len(texto.splitlines()):3d} marcas={lineas_marca:3d} "
          f"en_linea={en_linea:2d} etiquetas={len(etiquetas)} dolares={dolar}")
