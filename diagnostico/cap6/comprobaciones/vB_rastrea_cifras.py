#!/usr/bin/env python3
"""vB · ¿De dónde sale cada cifra que la R1 añadió a la prosa del cap. 6?
Toma las líneas AÑADIDAS (git diff) de ensamblado/cap6/templates_*.html, fuera de los bloques
<pre><code>, extrae los números, y busca cada uno (a) en cap6_evaluacion.json, redondeado a 0-4
decimales y también ×100, y (b) en la salida real de los bloques corridos solos (vB_corre_solos).
Lista los que no se encuentran en ninguna de las dos: cifras sin procedencia en el precálculo.
Uso: python3 -I vB_rastrea_cifras.py <raiz> <carpeta_solos>"""
import json, re, subprocess, sys
from pathlib import Path
raiz, solos = Path(sys.argv[1]), Path(sys.argv[2])
NUM = re.compile(r'(?<![\w.])-?\d+(?:\.\d+)?')
ev = json.loads((raiz / "precalculo/salidas/cap6_evaluacion.json").read_text())
vals = set()
def recorre(o):
    if isinstance(o, dict): [recorre(v) for v in o.values()]
    elif isinstance(o, list): [recorre(v) for v in o]
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        for x in (o, 100 * o, abs(o)):
            for d in range(0, 5): vals.add(f"{x:.{d}f}")
recorre(ev)
salidas = " ".join(p.read_text() for p in solos.glob("*/salida.txt"))
vals_out = set(NUM.findall(salidas))
diff = subprocess.run(["git", "-C", str(raiz), "diff", "-U0", "--", "ensamblado/cap6/"], capture_output=True, text=True).stdout
dentro_codigo = False; sin = []; total = 0
archivo = ""
for l in diff.splitlines():
    if l.startswith("+++ "): archivo = l[6:]; continue
    if "<pre><code" in l: dentro_codigo = True
    if not l.startswith("+") or l.startswith("+++"):
        if "</code></pre>" in l: dentro_codigo = False
        continue
    txt = l[1:]
    if dentro_codigo or "#&gt;" in txt or archivo.endswith(".js") and "//" in txt.strip()[:3]:
        if "</code></pre>" in txt: dentro_codigo = False
        continue
    if "</code></pre>" in txt: dentro_codigo = False
    txt = re.sub(r"<[^>]+>", " ", txt)
    # fuera: números de módulo/capítulo/ítems y años
    for m in NUM.finditer(txt):
        n = m.group(0); ctx = txt[max(0, m.start()-50):m.end()+30].strip()
        if re.fullmatch(r"-?\d", n) or re.fullmatch(r"1[89]\d\d|20[0-2]\d", n): continue
        if re.search(r"(Módulo|Capítulo|Capítulos|módulo|capítulo|etapa|etapas|Pregunta|ítem|ID|id=|h = |h=|m = |n = )\s*$", txt[:m.start()]): continue
        total += 1
        variantes = {n, n.lstrip("-"), n.rstrip("0").rstrip(".") if "." in n else n}
        if variantes & vals or variantes & vals_out: continue
        sin.append((archivo.split("/")[-1], n, ctx))
print(f"cifras en líneas añadidas fuera del código (sin enteros de 1 dígito ni años): {total}")
print(f"sin procedencia en cap6_evaluacion.json ni en la salida de los bloques: {len(sin)}")
for a, n, c in sin: print(f"  {a:22s} {n:>9s}   …{c}…")
