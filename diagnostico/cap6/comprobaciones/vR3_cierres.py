# vR3: primera y última frase de prosa de cada módulo, y remisiones «Módulo N» de la prosa
import re, sys, html as H
t = open("Htmls_Series/capitulo-6-pronostico-evaluacion.html", encoding="utf-8").read()
mods = re.findall(r'<template id="module-(\d+)">(.*?)</template>', t, re.S)
def prosa(b):
    b = re.sub(r'<pre.*?</pre>', ' ', b, flags=re.S)
    b = re.sub(r'<(div) class="(simulador|quiz|code-tabs)[^"]*".*?</div>\s*</div>', ' ', b, flags=re.S)
    ps = re.findall(r'<p[^>]*>(.*?)</p>', b, re.S)
    return [re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', p))).strip() for p in ps if p.strip()]
for n, b in mods:
    ps = prosa(b)
    print(f"M{n} último <p>: {ps[-1][:230] if ps else '-'}")
    refs = sorted(set(int(x) for x in re.findall(r'[Mm]ódulos? (\d+)', re.sub(r'Cap[íi]tulo \d+, Módulo \d+', '', ' '.join(ps)))))
    print(f"     remite a módulos: {refs}")
