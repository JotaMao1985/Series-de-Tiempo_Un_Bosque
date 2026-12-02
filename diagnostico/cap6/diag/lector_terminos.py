#!/usr/bin/env python3
"""Lector-estudiante del capitulo 6 · terminos usados antes de presentarse, remisiones internas, notacion, registro, voz,
ingles y tiempo verbal de lo ya ocurrido. Modelo de forma: `diagnostico/cap5/diag/lector_terminos.py`.

Uso:  python3 -I lector_terminos.py ruta/capitulo-6-pronostico-evaluacion.html

Todo se calcula sobre la PROSA de los doce <template id="module-N"> (sin <pre>, sin <script>, sin <style>), con el numero
de linea del HTML final. La linea es la del archivo, no la de `ensamblado/cap6/`.

Secciones de la salida:
  A. Primer uso de un termino frente a la linea donde se presenta (la linea de presentacion se da a mano, leida del
     marcado: es la caja de definicion o el parrafo que lo define). «ANTES» = el termino sale en la prosa de un modulo
     o de una linea anterior a la de su presentacion.
  B. Las remisiones «Modulo N» / «Modulos N a M» de la prosa y de los JS (autoevaluaciones): de que modulo parten, a cual
     apuntan, y si apuntan hacia delante (un modulo que el lector aun no ha leido).
  C. Que significa `n` en cada sitio donde se define, y `T`.
  D. Mismo objeto con dos nombres: corte/origen, referencia/benchmark, naive/naive, optimismo (dos definiciones).
  E. Voz: formas de segunda persona e imperativos por modulo (la regla del repo: voz impersonal en la prosa expositiva).
  F. Ingles sin traducir y anglicismos (glosas en cursiva entre parentesis; palabras sueltas).
  G. Lo que habla en presente o futuro de algo ya pasado (hoy es 2026-12-01).
  H. Cierre de cada modulo: ultimo parrafo de prosa y si apunta al siguiente.
"""
import html
import re
import sys

ruta = sys.argv[1]
src = open(ruta, encoding="utf-8").read()
L = src.split("\n")

# --- lineas de cada modulo -------------------------------------------------------------------------------------
rango = {}
for i, l in enumerate(L, 1):
    m = re.search(r'<template id="module-(\d+)">', l)
    if m:
        rango[int(m.group(1))] = [i, None]
    if "</template>" in l:
        for k, v in rango.items():
            if v[1] is None and i > v[0]:
                v[1] = i
                break


def modulo_de(linea):
    for k, (a, b) in rango.items():
        if a <= linea <= b:
            return k
    return None


# --- prosa por linea (sin <pre>) -------------------------------------------------------------------------------
en_pre = False
prosa = {}  # linea -> texto limpio
for i, l in enumerate(L, 1):
    if modulo_de(i) is None:
        continue
    if "<pre" in l:
        en_pre = True
    if not en_pre:
        t = re.sub(r"<[^>]+>", " ", l)
        t = html.unescape(t).replace("\xa0", " ")
        prosa[i] = re.sub(r"\s+", " ", t).strip()
    if "</pre>" in l:
        en_pre = False


def primero(patron, desde=1):
    """Primera linea de prosa (con su modulo) donde aparece el patron."""
    for i in sorted(prosa):
        if i >= desde and re.search(patron, prosa[i]):
            return i, modulo_de(i)
    return None, None


print("=" * 100)
print("A. Primer uso en la prosa frente a la linea de presentacion")
print("=" * 100)
# (termino, patron, linea de presentacion, descripcion de la presentacion)
TERMINOS = [
    ("RMSE", r"\bRMSE\b", 3146, "M3 definicion de MAE y RMSE"),
    ("MAE", r"\bMAE\b", 3146, "M3 definicion de MAE y RMSE"),
    ("MAPE", r"\bMAPE\b", 3316, "M4 definicion de errores porcentuales"),
    ("sMAPE", r"\bsMAPE\b", 3319, "M4 definicion"),
    ("MASE", r"\bMASE\b", 3511, "M5 definicion de MASE y RMSSE"),
    ("origen / origenes", r"\borígenes?\b", 3880, "M7 definicion de origen movil"),
    ("origen movil", r"origen m[óo]vil", 3875, "M7 «validacion de origen movil»"),
    ("fuga de informacion", r"fuga de informaci[óo]n", 3673, "M6 definicion"),
    ("cobertura", r"\bcobertura\b", 4402, "M9 definicion de cobertura empirica"),
    ("Winkler", r"Winkler", 4405, "M9 definicion del puntaje"),
    ("Diebold-Mariano / dm.test", r"Diebold|dm\.test", 4228, "M8 definicion de la prueba"),
    ("backtesting", r"[Bb]acktesting", 4196, "M8 «A eso se le llama backtesting»"),
    ("bartlett", r"bartlett", 4287, "M8 nota tecnica"),
    ("tsCV", r"tsCV", 4102, "M7 primer bloque que lo usa"),
    ("k-fold / pliegues", r"\bk\b-fold|pliegues", 3684, "M6 «5 pliegues aleatorios»"),
    ("ventana expansiva/deslizante", r"expansiva|deslizante", 3887, "M7 definicion de origen movil"),
    ("horizonte h", r"\bhorizonte\b", 2987, "M2 «horizonte h» en la definicion de las referencias"),
    ("auto.arima", r"auto\.arima", 99999, "no se presenta en el capitulo 6 (cap. 4: 3954)"),
    ("ETS", r"\bETS\b", 99999, "no se presenta en el capitulo 6 (cap. 5, M11)"),
    ("STL + ARIMA", r"\bSTL\b", 99999, "no se presenta en el capitulo 6 (cap. 5, M10; cap. 1)"),
    ("Shapiro", r"Shapiro", 99999, "no se presenta en el capitulo 6 (cap. 3: 6236; cap. 4: 5576)"),
    ("Jensen", r"Jensen", 99999, "no se presenta: se nombra y se da la idea en una clausula (4085)"),
    ("Harvey-Leybourne-Newbold", r"Harvey", 99999, "no se presenta: «correccion de muestra pequena» (M12 Lecturas)"),
    ("FPP3", r"FPP3", 99999, "no se expande en el capitulo 6 (M12 Lecturas lo cita como «Forecasting: Principles and Practice»)"),
    ("Hyndman y Koehler (2006)", r"Koehler", 99999, "referencia completa solo en M12 Lecturas (5414)"),
    ("MPE", r"\bMPE\b", 3317, "M4"),
    ("RMSSE", r"RMSSE", 3511, "M5"),
]
print("termino | primer uso en prosa (linea, modulo) | presentacion (linea) | ¿ANTES? | veces en prosa por modulo")
for nombre, pat, lin_def, desc in TERMINOS:
    i, k = primero(pat)
    por_mod = {}
    for j in prosa:
        c = len(re.findall(pat, prosa[j]))
        if c:
            por_mod[modulo_de(j)] = por_mod.get(modulo_de(j), 0) + c
    antes = "ANTES" if (i is not None and i < lin_def) else ("— (no se presenta)" if lin_def == 99999 else "no")
    pm = " ".join(f"M{kk}:{vv}" for kk, vv in sorted(por_mod.items()))
    print(f"{nombre} | {i} (M{k}) | {lin_def} {desc} | {antes} | {pm}")

print()
print("Usos de RMSE/MAE/MAPE/MASE en la prosa y en los bloques antes de la definicion del M3 (linea 3146):")
for i in sorted(prosa):
    if i >= 3146:
        break
    if re.search(r"\bRMSE\b|\bMAE\b|\bMAPE\b|\bMASE\b", prosa[i]):
        print(f"  l.{i} (M{modulo_de(i)}): {prosa[i][:150]}")
print("  ...y en los <pre> de M1 y M2 (accuracy(...)[, c(\"RMSE\", \"MAE\", \"MAPE\", \"MASE\")]), que ya imprimen las cuatro:")
for i, l in enumerate(L, 1):
    if 2733 <= i <= 3123 and re.search(r'"RMSE", "MAE", "MAPE", "MASE"', l):
        print(f"  l.{i}: {html.unescape(l.strip())[:120]}")

print()
print("Usos de «origen(es)» en la prosa antes de la definicion del M7 (linea 3880):")
for i in sorted(prosa):
    if i >= 3880:
        break
    if re.search(r"\borígenes?\b|origen m[óo]vil", prosa[i]):
        print(f"  l.{i} (M{modulo_de(i)}): {prosa[i][:160]}")

print()
print("Usos de cobertura/Winkler/Diebold-Mariano/dm.test/bartlett antes de su modulo de presentacion:")
for nombre, pat, tope in (("cobertura/Winkler", r"cobertura|Winkler", 4402), ("Diebold/dm.test/bartlett", r"Diebold|dm\.test|bartlett", 4228)):
    print(f"  {nombre}:")
    for i in sorted(prosa):
        if i >= tope:
            break
        if re.search(pat, prosa[i]):
            print(f"    l.{i} (M{modulo_de(i)}): {prosa[i][:150]}")

# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 100)
print("B. Remisiones «Modulo N» de la prosa (y de los JS de las autoevaluaciones)")
print("=" * 100)
rem = []
for i, l in enumerate(L, 1):
    t = re.sub(r"<[^>]+>", " ", l)
    t = html.unescape(t)
    for m in re.finditer(r"[Mm][oó]dulos? (\d+)(?: (?:a|y|,) (\d+))?(?: y (\d+))?", t):
        k = modulo_de(i)
        destinos = [int(x) for x in m.groups() if x]
        # el JS de las autoevaluaciones: se atribuye al modulo de la pregunta, que es `modulo: N` -> aqui solo se marca JS
        if k is None and 8588 <= i <= 8936:
            k = "JS-quiz"
        rem.append((i, k, destinos, t.strip()[max(0, m.start() - 40):m.end() + 40]))
ant = adelante = 0
print("linea | origen | destino(s) | contexto | direccion")
for i, k, d, ctx in rem:
    if k is None:
        continue
    if isinstance(k, int):
        dire = "hacia delante" if any(x > k for x in d) else ("a si mismo" if any(x == k for x in d) else "hacia atras")
        if dire == "hacia delante":
            adelante += 1
        else:
            ant += 1
    else:
        dire = "(quiz)"
    print(f"{i} | M{k} | {d} | …{re.sub(chr(10), ' ', ctx)}… | {dire}")
print(f"remisiones de la prosa de M1-M12: {ant} hacia atras o a si mismo, {adelante} hacia delante")

# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 100)
print("C. Que significa $n$ (y $T$) en cada sitio donde el capitulo lo define")
print("=" * 100)
for i in sorted(prosa):
    k = modulo_de(i)
    raw = L[i - 1]
    for m in re.finditer(r"\$[^$]*\bn\s*=\s*[^$]*\$|\$e_1,\\dots,e_n\$|\\frac\{(?:100|1)\}\{n\}|\$y_1,\\dots,y_n\$", raw):
        print(f"  l.{i} (M{k}): {html.unescape(re.sub(r'<[^>]+>', ' ', raw)).strip()[:150]}")
        break
print("  (lectura a mano, ver el informe: n = tamano del ENTRENAMIENTO en M2 3010 y M10 4726; tamano de la PRUEBA en M3 3145 y M4 3316;")
print("   longitud de TODA la serie en M7 3880 y en los ejercicios 1 (n = 72) y 2 (n = 468) de M12; numero de ORIGENES en M8 4228.)")

# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 100)
print("D. Un objeto con dos nombres")
print("=" * 100)
for nombre, pat in (
    ("«corte» (de entrenamiento)", r"\bcorte\b"),
    ("«origen» (de pronostico)", r"\borigen\b"),
    ("«referencia(s)»", r"\breferencias?\b"),
    ("«benchmark»", r"benchmark"),
    ("«naive» sin dieresis en prosa", r"\bnaive\b|\bNaive\b"),
    ("«naïve» con dieresis en prosa", r"na[ïi]ve|Na[ïi]ve"),
    ("«optimismo»", r"optimismo"),
    ("«entrenamiento»", r"entrenamiento"),
    ("«prueba»", r"\bprueba\b"),
    ("«validacion»", r"validaci[óo]n"),
    ("«partición»", r"partici[óo]n"),
):
    xs = [(i, modulo_de(i)) for i in sorted(prosa) if re.search(pat, prosa[i])]
    n = sum(len(re.findall(pat, prosa[i])) for i in prosa)
    print(f"  {nombre}: {n} veces; modulos: {sorted({k for _, k in xs})}; primera l.{xs[0][0] if xs else '—'}")
print()
print("«corte» en la prosa:")
for i in sorted(prosa):
    if re.search(r"\bcorte\b", prosa[i]):
        print(f"  l.{i} (M{modulo_de(i)}): {prosa[i][:170]}")
print("«referencias» como los cuatro de M2 frente a «las cuatro referencias» de M8 4269 (snaive, deriva, ETS, STL):")
for i in (2974, 3045, 4269, 4017):
    print(f"  l.{i}: {prosa.get(i, L[i - 1].strip())[:170]}")
print("«optimismo»:")
for i in sorted(prosa):
    if re.search(r"optimismo|optimista", prosa[i]):
        print(f"  l.{i} (M{modulo_de(i)}): {prosa[i][:170]}")

# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 100)
print("E. Voz: segunda persona e imperativos en la prosa (sin simulador-intro, sin ciclo, sin ejercicios)")
print("=" * 100)
SEG = re.compile(r"\b(?:tu|tus|tuyo|tuya|te|ti|tú|usted|puedes|debes|haces|decides|fijas|eliges|comprueba|comprobar siempre|mira|mueve|fíjate|recorre|pulsa|ajusta|marca|elige|cambia|enciende|toma|calcula|compara|usa|pregúntate|empieza|explica|justifica|contrasta|evalúa|reserva|nótese|compárese)\b", re.I)
por_mod = {}
for i in sorted(prosa):
    k = modulo_de(i)
    t = prosa[i]
    ctx = L[i - 1]
    if "simulador-intro" in ctx:
        pass
    for m in SEG.finditer(t):
        por_mod.setdefault(k, []).append((i, m.group(0)))
for k in sorted(por_mod):
    palabras = {}
    for i, w in por_mod[k]:
        palabras[w.lower()] = palabras.get(w.lower(), 0) + 1
    print(f"  M{k}: {len(por_mod[k])} formas: {dict(sorted(palabras.items(), key=lambda z: -z[1]))}")
print("Etiquetas en segunda persona del ciclo de M7 (l.4002-4066):", ", ".join(sorted(set(re.findall(r"Qué haces|Con qué|Qué te devuelve atrás", src)))))

# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 100)
print("F. Ingles sin traducir y anglicismos")
print("=" * 100)
print("Glosas en cursiva entre parentesis (<em> en ingles) de la prosa:")
for i in sorted(prosa):
    raw = L[i - 1]
    for m in re.finditer(r"\(<em>([^<]+)</em>\)", raw):
        print(f"  l.{i} (M{modulo_de(i)}): ({m.group(1)})")
print("Subtitulos en ingles en el <h2> de cada modulo:")
for m in re.finditer(r'<h2 class="text-3xl[^>]*>\s*(6\.\d+ [^<]*)\s*<span[^>]*>/ ([^<]*)</span>', src):
    print(f"  {m.group(1).strip()} / {m.group(2).strip()}")
ING = r"\b(?:backtesting|benchmarks?|drift|lag|rolling|expanding|sliding|leakage|test set|training set|forecast errors?|k-fold|shuffle|cross-validation|time series cross|scale-dependent|prediction intervals?|empirical coverage|Winkler score|mean method|na[ïi]ve method|seasonal na[ïi]ve|drift method|hold-?out|overfitting|trade-?off|workflow|prompt|input|output)\b"
print("Palabras inglesas en la prosa (fuera de glosas y de codigo):")
conta = {}
for i in sorted(prosa):
    t = re.sub(r"\(<em>[^<]+</em>\)", "", L[i - 1])
    t = re.sub(r"<[^>]+>", " ", t)
    for m in re.finditer(ING, html.unescape(t), re.I):
        conta.setdefault(m.group(0).lower(), []).append(i)
for w, ls in sorted(conta.items(), key=lambda z: -len(z[1])):
    print(f"  «{w}»: {len(ls)} veces; lineas {ls[:8]}")

# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 100)
print("G. Presente/futuro sobre lo que ya paso (hoy 2026-12-01; el proyecto se entrego del 16 al 21 de noviembre)")
print("=" * 100)
TEMP = re.compile(r"semana \d+|este semestre|syllabus|el curso|del curso|proyecto|entrega|se publica|siguiente paso|termina el material|taller de pronóstico|Corte III|2026|noviembre|diciembre|fecha de corte|estudiante", re.I)
for i in sorted(prosa):
    t = prosa[i]
    if TEMP.search(t):
        print(f"  l.{i} (M{modulo_de(i)}): {t[:200]}")

# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 100)
print("H. Cierre de cada modulo: ultimo parrafo de prosa y si apunta al siguiente")
print("=" * 100)
for k, (a, b) in rango.items():
    h = "\n".join(L[a - 1:b])
    h = re.sub(r"<pre\b.*?</pre>", " ", h, flags=re.S)
    h = re.sub(r'<div class="(?:quiz|ejercicio-guiado).*', " ", h, flags=re.S) if k in (11, 12) else h
    ps = re.findall(r"<p(?:\s[^>]*)?>(.*?)</p>", h, re.S)
    ps = [html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p))).strip() for p in ps]
    ps = [p for p in ps if p]
    ult = ps[-1] if ps else ""
    sig = re.search(r"siguiente|M[óo]dulo %d\b|m[óo]dulo %d\b|el módulo que sigue|a continuaci[óo]n" % (k + 1, k + 1), " ".join(ps[-3:]))
    # remision al k+1 en cualquier parte del modulo
    cualquier = [i for i in range(a, b + 1) if re.search(r"[Mm][óo]dulo %d\b" % (k + 1), re.sub(r"<[^>]+>", " ", L[i - 1]))]
    print(f"M{k}: ultimo parrafo de prosa: «{ult[:140]}…» | apunta al siguiente en los ultimos 3 parrafos: {'si' if sig else 'no'} | "
          f"menciona el Modulo {k + 1} en algun sitio del modulo: {cualquier[:3] or 'no'}")

# ---------------------------------------------------------------------------------------------------------------
print()
print("H2. Enlace explicito con el modulo siguiente (frases «Modulo k+1», «modulo siguiente», «siguiente modulo» o «a continuacion» dentro del modulo k)")
for k, (a, b) in rango.items():
    hits = []
    for i in range(a, b + 1):
        t = html.unescape(re.sub(r"<[^>]+>", " ", L[i - 1]))
        if re.search(r"[Mm][óo]dulo %d\b" % (k + 1), t) or re.search(r"m[óo]dulo siguiente|siguiente m[óo]dulo|capítulo siguiente", t, re.I):
            hits.append((i, re.sub(r"\s+", " ", t).strip()[:110]))
    print(f"M{k}: {len(hits)} -> {hits}")
print("Posicion de ese enlace (¿cierra el modulo o esta a mitad?): M4 l.3392 esta en el aviso del sMAPE, a 90 lineas del final del modulo;")
print("M6 l.3760 esta en la ultima nota del modulo (antes del bloque de codigo).")
