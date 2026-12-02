#!/usr/bin/env python3
"""Lector-estudiante del capitulo 6 · autoevaluaciones: de que modulo sale cada pregunta, posicion y tamano de la(s)
correcta(s), cuanto repite el texto de la prosa y si el orden de las preguntas sigue el del capitulo.

Uso:  python3 -I lector_quiz.py ruta/capitulo-6-pronostico-evaluacion.html

Adaptado de `diagnostico/cap5/diag/lector_quiz.py`. Lee `AUTOEVALUACIONES['cap6']` (ocho preguntas) y
`AUTOEVALUACIONES['auditoria']` (una, de seleccion multiple con diez opciones), sin ejecutarlas. Por pregunta: tipo,
modulo al que apunta, posicion de la(s) correcta(s), longitud de la correcta frente a la maxima y a la mediana de las
incorrectas (caracteres visibles, sin etiquetas ni LaTeX). Despues: modulos sin pregunta, orden, y cuantas cifras de
cada pregunta y de la retro de su respuesta correcta estan ya en la prosa del modulo al que apuntan.
"""
import html
import re
import statistics
import sys

src = open(sys.argv[1], encoding="utf-8").read()
mods = {int(m.group(1)): m.group(2) for m in re.finditer(r'<template id="module-(\d+)">(.*?)</template>', src, re.S)}


def visible(s):
    s = s.replace("\\\\", "\\")
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\$[^$]*\$", " M ", s)
    s = re.sub(r"\\\(.*?\\\)", " M ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def prosa(h):
    h = re.sub(r"<pre\b.*?</pre>", " ", h, flags=re.S)
    h = re.sub(r"<script\b.*?</script>", " ", h, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", h))


def bloque(id_):
    i = src.index(f"AUTOEVALUACIONES['{id_}'] = [")
    j = src.index("\n    ];", i)
    return src[i:j]


def cifras(s):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s.replace("\\\\", "\\")))
    return set(re.findall(r"(?<![\w.])\d+\.\d+|(?<![\w.])\d{3,}(?![\w.])", s))


print("== Autoevaluacion del capitulo ('cap6') ==")
print("n | tipo | modulo (campo) | opciones | posicion de la(s) correcta(s) | long. correcta | long. maxima | mediana incorrectas | cifras del enunciado+correcta | de ellas ya en la prosa del modulo")
blk = bloque("cap6")
preg = re.split(r"\n      \{\n        tipo: ", blk)[1:]
modulos = []
pos_tot = []
for n, p in enumerate(preg, 1):
    tipo = re.match(r"'(\w+)'", p).group(1)
    mod = int(re.search(r"modulo:\s*(\d+)", p).group(1))
    modulos.append(mod)
    ops = re.findall(r"texto:\s*'((?:[^'\\]|\\.)*)',\s*correcta:\s*(true|false)", p)
    enun = re.search(r"pregunta:\s*'((?:[^'\\]|\\.)*)'", p).group(1)
    if ops:
        L = [len(visible(t)) for t, _ in ops]
        pos = [k + 1 for k, (_, c) in enumerate(ops) if c == "true"]
        corr = [L[k - 1] for k in pos]
        inc = [L[k] for k, (_, c) in enumerate(ops) if c == "false"]
        textos_corr = " ".join(t for t, c in ops if c == "true")
        c_q = cifras(enun + " " + textos_corr)
        pr = prosa(mods[mod])
        en_prosa = {c for c in c_q if c in pr}
        pos_tot.append((tipo, pos, len(ops)))
        print(f"{n} | {tipo} | M{mod} | {len(ops)} | {pos} | {corr} | {max(L)} | {statistics.median(inc):.0f} | {len(c_q)} | {len(en_prosa)}")
    else:
        r = re.search(r"respuesta:\s*([\d.]+)", p).group(1)
        tol = re.search(r"tolerancia:\s*([\d.]+)", p).group(1)
        c_q = cifras(enun)
        pr = prosa(mods[mod])
        en_prosa = {c for c in c_q if c in pr}
        print(f"{n} | {tipo} | M{mod} | respuesta {r}, tolerancia {tol} | — | — | — | — | {len(c_q)} | {len(en_prosa)}")
print()
print("Modulos 1-12 sin pregunta en la autoevaluacion:", [m for m in range(1, 13) if m not in modulos])
print("Preguntas por modulo (campo `modulo`):", {m: modulos.count(m) for m in sorted(set(modulos))})
print("Orden de los modulos en la autoevaluacion:", modulos, "| ¿creciente?", modulos == sorted(modulos))
print("El texto del capitulo (5130) dice «Ocho preguntas sobre los doce modulos»: modulos con pregunta =", len(set(modulos)), "de 12")
print()
print("Posicion de la correcta en las preguntas de opcion unica:", [(t, p) for t, p, n in pos_tot if t == "opcion"])
print("Preguntas con la correcta MAS LARGA de las opciones (caracteres visibles): ver columna long. correcta frente a long. maxima.")

# ---------------- auditoria ----------------
print()
print("== Autoevaluacion del M11 ('auditoria') ==")
blk = bloque("auditoria")
ops = re.findall(r"texto:\s*'((?:[^'\\]|\\.)*)',\s*correcta:\s*(true|false)", blk)
pos = [k + 1 for k, (_, c) in enumerate(ops) if c == "true"]
print(f"opciones: {len(ops)}; correctas (los seis fallos): posiciones {pos}; incorrectas: {[k + 1 for k, (_, c) in enumerate(ops) if c == 'false']}")
L = [len(visible(t)) for t, _ in ops]
print("longitud (caracteres visibles) de las correctas:", [L[k - 1] for k in pos], "| de las incorrectas:", [L[k] for k, (_, c) in enumerate(ops) if c == "false"])
print("Numeracion: la autoevaluacion numera los pasos 1-10 y los fallos son 2, 3, 5, 6, 8, 9; el bloque de codigo del M11 numera los seis fallos 1-6:")
print("   bloque R (5987-5011): 1 residual, 2 AICc, 3 ADF, 4 MAPE, 5 CV aleatoria, 6 MASE sin frecuencia")
print("   quiz:                 2 AICc, 3 ADF, 5 residual, 6 CV aleatoria, 8 MASE sin frecuencia, 9 MAPE")
print("La septima fila de la lista de verificacion (5030) —«que las cifras de los comentarios sean salida real»— no es ninguno de los diez pasos.")
print("El enunciado del quiz (4928) dice «Abajo hay un flujo de trabajo completo»: el flujo es la propia lista de opciones (no hay codigo de flujo).")
print("La prosa que precede al quiz (4919-4923) dice «seis errores... documentados en los Capitulos 2, 4, 5 y en los modulos anteriores»; el quiz se hace ANTES de la lista de verificacion (4941).")
