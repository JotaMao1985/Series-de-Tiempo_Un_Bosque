"""Verificador A · R4 cap. 6: frases SIN marca data-afirma de M1–M6 que
contienen cuantificadores de frecuencia o superlativos («más común»,
«siempre», «nunca», «todo el mundo»…): candidatas a afirmación sin fuente."""
import re, html, pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[3]
t = (RAIZ / "Htmls_Series/capitulo-6-pronostico-evaluacion.html").read_text("utf-8")
partes = re.split(r'<template id="module-(\d+)"', t)
mods = {int(partes[i]): partes[i+1] for i in range(1, len(partes), 2)}
pat = re.compile(r"\b(más común|más habitual|frecuente|a menudo|siempre|nunca|todo el mundo|cualquier|la mayoría|"
                 r"casi todos|clásic|estándar|más usad|eslogan|arruina)\w*", re.I)
for m in range(1, 7):
    s = re.sub(r"<script\b.*?</script>", "", mods[m], flags=re.S)
    s = re.sub(r"<pre\b.*?</pre>", "", s, flags=re.S)
    s = re.sub(r'<span data-afirma="[^"]+">.*?</span>', " [MARCA] ", s, flags=re.S)
    s = re.sub(r"<aside class=\"fuentes-modulo\".*?</aside>", "", s, flags=re.S)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s)); s = re.sub(r"\s+", " ", s)
    for fr in re.split(r"(?<=[.!?])\s+", s):
        if pat.search(fr):
            print(f"M{m}: {fr.strip()[:300]}")
