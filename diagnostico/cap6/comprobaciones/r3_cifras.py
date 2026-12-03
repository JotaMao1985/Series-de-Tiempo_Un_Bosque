#!/usr/bin/env python3
"""R3 del capítulo 6 · de dónde sale cada cifra de la prosa.

Dos partes:

1. LAS CIFRAS NUEVAS O MOVIDAS DE LA R3, una por una, con su origen declarado (un bloque de código del capítulo o un
   campo de `DATOS_CAP6`, que sale de `genera_cap6.R`) y la comprobación: que la cifra esté en la prosa del módulo
   que se dice y que coincida con su origen al redondeo con que se escribe. Las salidas de los bloques las contrasta
   además `verifica_bloques_cap6.py` contra la ejecución real; aquí se comprueba que la prosa dice lo que el bloque
   imprime.

2. EL BARRIDO DE TODA LA PROSA: cada número con decimales (y cada entero de tres o más cifras que no sea un año) de
   la prosa, las tablas y las intros de simulador de los doce módulos se busca (a) en los `<pre>` del capítulo y
   (b) entre los valores numéricos de `DATOS_CAP6`, con el redondeo con que se escribe. Los que no aparecen en
   ninguno se listan con su módulo, para revisarlos a ojo (definiciones, aritmética a la vista, ejemplos de juguete
   de una fórmula). Es la versión sin lista a mano de `diag/lector_cifras.py`.

Uso:  python3 -I diagnostico/cap6/comprobaciones/r3_cifras.py Htmls_Series/capitulo-6-pronostico-evaluacion.html
Sale con 1 si alguna cifra de la parte 1 no coincide.
"""
import html
import json
import re
import sys

src = open(sys.argv[1], encoding="utf-8").read()
mods = {int(m.group(1)): m.group(2) for m in re.finditer(r'<template id="module-(\d+)">(.*?)</template>', src, re.S)}
i0 = src.index("const DATOS_CAP6 = ") + len("const DATOS_CAP6 = ")
D, _ = json.JSONDecoder().raw_decode(src[i0:])
i1 = src.index("const SERIES_CAP6 = ") + len("const SERIES_CAP6 = ")
S, _ = json.JSONDecoder().raw_decode(src[i1:])
PRE = html.unescape(" ".join(re.findall(r"<pre\b.*?</pre>", src, flags=re.S)))


def prosa(h):
    h = re.sub(r"<pre\b.*?</pre>", " ", h, flags=re.S)
    h = re.sub(r"<(script|style|canvas|svg)\b.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r"<[^>]+>", " ", h)
    h = html.unescape(h).replace("\\,", "").replace("\\%", "%").replace("\u00a0", " ")
    h = re.sub(r"\\mathbf\{([^}]*)\}", r"\1", h)
    return re.sub(r"\s+", " ", h)


P = {k: prosa(h) for k, h in mods.items()}


def g(ruta):
    x = D
    for p in ruta.split("."):
        x = x[int(p)] if p.isdigit() else x[p]
    return x


def redondea_igual(escrito, valor):
    dec = len(escrito.split(".")[1]) if "." in escrito else 0
    return abs(round(float(valor), dec) - float(escrito)) < 1e-9


def en_prosa(mod, texto):
    return texto in P[mod]


def en_pre(texto):
    return re.search(r"(?<![\d.])" + re.escape(texto) + r"(?![\d])", PRE) is not None


fallos = 0
print("== 1. Cifras nuevas o movidas en la R3, con su origen")


def comprueba(mod, escrito, origen, valor=None, en_bloque=None, nota=""):
    """`valor`: el número del dato (se compara al redondeo de lo escrito). `en_bloque`: la cadena que imprime un
    bloque (se busca en los <pre>)."""
    global fallos
    ok_prosa = en_prosa(mod, escrito)
    ok_origen = True
    detalle = ""
    if valor is not None:
        ok_origen = redondea_igual(escrito, valor)
        detalle = f"dato = {valor}"
    if en_bloque is not None:
        ok_b = en_pre(en_bloque)
        ok_origen = ok_origen and ok_b
        detalle += (" · " if detalle else "") + f"bloque imprime {en_bloque!r}: {'sí' if ok_b else 'NO'}"
    ok = ok_prosa and ok_origen
    fallos += not ok
    print(f"  {'ok ' if ok else 'MAL'} M{mod:<2} {escrito:>10}  ← {origen}  [{detalle}]"
          + ("" if ok_prosa else "  (NO está en la prosa del módulo)") + (f"  {nota}" if nota else ""))


# M1
comprueba(1, "8.84", "bloque R del M1 (Training set)", en_bloque="8.8353")
comprueba(1, "43.18", "bloque R del M1 (Test set)", en_bloque="43.1837")
comprueba(1, "4.89", "bloque R del M1 (razón)", valor=43.1837 / 8.8353, en_bloque="4.888")
comprueba(1, "61", "DATOS_CAP6.backtest.tabla[].n_origenes", valor=g("backtest.tabla.0.n_origenes"))
comprueba(1, "18.92", "bloque R del M7 (RMSE de los 732 errores)", en_bloque="18.9154")
# M3
cas = g("contraejemplos.rmse_vs_mae.casos")
f = [z["fecha"] for z in cas]
comprueba(3, "1955-01", "DATOS_CAP6.contraejemplos.rmse_vs_mae.casos[0].fecha", nota=f"fechas: {f}")
comprueba(3, "1956-05", "id. casos[6].fecha (el séptimo)", nota=f"siete hasta {f[6]}; T = {[z['T'] for z in cas[:7]]}")
comprueba(3, "1959-03", "id. casos[7].fecha", nota=f"tres: {f[7:]}; T = {[z['T'] for z in cas[7:]]}")
comprueba(3, "10", "DATOS_CAP6.contraejemplos.rmse_vs_mae.n_inversiones", valor=g("contraejemplos.rmse_vs_mae.n_inversiones"))
comprueba(3, "16", "10 / 61 en %", valor=100 * g("contraejemplos.rmse_vs_mae.n_inversiones") / g("contraejemplos.rmse_vs_mae.n_origenes"))
# M5
ep = {z["T"]: z["q"] for z in g("contraejemplos.escala_por_entrenamiento")}
comprueba(5, "23.02", "DATOS_CAP6.contraejemplos.escala_por_entrenamiento (T = 72)", valor=ep[72])
comprueba(5, "28.57", "id. (T = 120); el bloque del M5 imprime 28.5741", valor=ep[120], en_bloque="28.5741")
comprueba(5, "30.45", "id. (T = 132)", valor=ep[132])
comprueba(5, "2.4935", "bloque R del M5", en_bloque="2.4935")
comprueba(5, "1.6565", "bloque R del M5 (líneas nuevas)", en_bloque="1.6565")
comprueba(5, "3.3305", "bloque R del M5 (líneas nuevas)", en_bloque="3.3305")
comprueba(5, "66", "(1.6565 − 1)·100", valor=(1.6565 - 1) * 100)
comprueba(5, "3.2153", "bloque R del M5 (accuracy con d = 1, D = 0, línea nueva)", en_bloque="3.2153")
# Tras el verificador: el MASE del naïve estacional por h en los 61 orígenes (bloque nuevo del M5)
comprueba(5, "1.645", "bloque R del M5 (tras el verificador: mínimo por h, 61 orígenes)", en_bloque="1.645")
comprueba(5, "1.711", "id. (máximo por h)", en_bloque="1.711")
# M6
per = g("fuga.seleccion.periodos")
comprueba(6, per["entrenamiento"][0], "DATOS_CAP6.fuga.seleccion.periodos.entrenamiento[0]")
comprueba(6, per["entrenamiento"][1], "id. entrenamiento[1]")
comprueba(6, per["validacion"][0], "id. validacion[0]")
comprueba(6, per["validacion"][1], "id. validacion[1]")
comprueba(6, per["prueba"][0], "id. prueba[0]")
comprueba(6, per["prueba"][1], "id. prueba[1]")
comprueba(6, "43.18", "DATOS_CAP6.fuga.seleccion.rmse_real_del_aicc = bloque R del M1", valor=g("fuga.seleccion.rmse_real_del_aicc"), en_bloque="43.1837")
# M7
rve = [c["rmse_fuera"] for c in g("residual_vs_error.cortes")]
comprueba(7, "6.8", "DATOS_CAP6.residual_vs_error.cortes[].rmse_fuera (mínimo)", valor=min(rve))
comprueba(7, "32.0", "id. (máximo)", valor=max(rve))
comprueba(7, "18.9422", "bloque R del M7 (líneas nuevas)", en_bloque="18.9422")
comprueba(7, "18.7674", "bloque R del M7 (líneas nuevas)", en_bloque="18.7674")
comprueba(7, "60", "bloque R del M7 (orígenes completos con initial = 72)", en_bloque="60.0000")
# M9
cob = {z["id"]: z for z in g("intervalos.metodos")}
for k, e in (("ets", "94.3"), ("stl", "93.6"), ("auto", "92.1")):
    comprueba(9, e, f"DATOS_CAP6.intervalos.metodos[{k}].cob95", valor=cob[k]["cob95"])
for k, e in (("ets", "82.5"), ("stl", "81.1"), ("auto", "82.7"), ("sarima", "91.7")):
    comprueba(9, e, f"DATOS_CAP6.intervalos.metodos[{k}].cob80 (tras el verificador)", valor=cob[k]["cob80"])
comprueba(9, "98.4", "DATOS_CAP6.intervalos.metodos[sarima].cob95", valor=cob["sarima"]["cob95"])
comprueba(9, "5.05", "bloque R del M9 (línea nueva: curtosis)", en_bloque="5.0532")
comprueba(9, "0.756", "bloque R del M9 (línea nueva: asimetría)", en_bloque="0.7560")
# M10
trm = {z["id"]: z for z in g("casos.trm.tabla")}
for k, e in (("naive", "3.654"), ("ets", "3.702"), ("auto", "4.101"), ("deriva", "4.270"), ("snaive", "5.417"), ("media", "8.663")):
    comprueba(10, e, f"DATOS_CAP6.casos.trm.tabla[{k}].mase (m = 1)", valor=trm[k]["mase"])
es = g("casos.trm.escala_mase")
comprueba(10, "82.97", "DATOS_CAP6.casos.trm.escala_mase.q_un_paso", valor=es["q_un_paso"])
comprueba(10, "258.45", "DATOS_CAP6.casos.trm.escala_mase.q_estacional", valor=es["q_estacional"])
comprueba(10, "1.33", "DATOS_CAP6.casos.trm.escala_mase.mase_naive_h[0]", valor=es["mase_naive_h"][0])
comprueba(10, "5.00", "id. mase_naive_h[11]", valor=es["mase_naive_h"][11])
print(f"         (m usado en la TRM: {es['m_usado']}; «unas tres veces menores»: {es['q_estacional'] / es['q_un_paso']:.3f})")
comprueba(10, "90", "DATOS_CAP6.casos.trm.T0", valor=g("casos.trm.T0"))
comprueba(10, "37", "DATOS_CAP6.casos.trm.tabla[0].n_origenes", valor=g("casos.trm.tabla.0.n_origenes"))
n_trm = len(S["trm"]["valores"])
comprueba(10, "138", "SERIES_CAP6.trm (número de valores)", valor=n_trm, nota=f"inicio {S['trm']['inicio']}")
print(f"         (primer origen de la TRM en el dato: {g('casos.trm.primer_origen')}; la prosa dice «junio de 2022»: "
      f"{'sí' if 'junio de 2022' in P[10] else 'NO'})")
fe = g("casos.nilo.fechas")
comprueba(10, str(fe["primer_origen_movil"]), "DATOS_CAP6.casos.nilo.fechas.primer_origen_movil")
comprueba(10, "60", "DATOS_CAP6.casos.nilo.T0", valor=g("casos.nilo.T0"))
print(f"         (escala del Nilo: {g('casos.nilo.escala_mase')})")
for k, e in (("escalon_ar1", "116.65"), ("escalon", "117.14"), ("arima111", "121.37")):
    pass   # no se movieron: R1

print()
print("== 2. Barrido de la prosa: números que no están ni en un bloque ni en DATOS_CAP6")
valores = []


def recoge(x):
    if isinstance(x, bool):
        return
    if isinstance(x, (int, float)):
        valores.append(float(x))
    elif isinstance(x, dict):
        for v in x.values():
            recoge(v)
    elif isinstance(x, list):
        for v in x:
            recoge(v)


recoge(D)
recoge(S)
vset = valores
# los números que imprimen o citan los bloques, para casar por redondeo (la prosa escribe 288.83 por 288.8282)
NUM_PRE = [float(x) for x in re.findall(r"(?<![\w.])-?\d+\.\d+|(?<![\w.])\d+(?![\w.])", PRE)]


def en_pre_redondeo(escrito):
    dec = len(escrito.split(".")[1]) if "." in escrito else 0
    x = float(escrito)
    return any(abs(round(abs(v), dec) - x) < 1e-9 for v in NUM_PRE)


def en_datos(escrito):
    dec = len(escrito.split(".")[1]) if "." in escrito else 0
    x = float(escrito)
    for v in vset:
        for cand in (v, abs(v), 100 * v):
            if abs(round(cand, dec) - x) < 1e-9:
                return True
    return False


NUM = re.compile(r"(?<![\w.\-/])(\d{1,3}(?:[ \u2009]\d{3})+(?:\.\d+)?|\d+\.\d+|\d{3,})(?![\w])")
total = sin = 0
for k in sorted(P):
    vistos = set()
    pendientes = []
    for m in NUM.finditer(P[k]):
        e = m.group(1).replace(" ", "").replace("\u2009", "")
        if e in vistos:
            continue
        vistos.add(e)
        if "." not in e and 1800 <= int(e) <= 2100:
            continue                        # años
        total += 1
        if en_pre(e) or en_pre_redondeo(e) or en_datos(e):
            continue
        sin += 1
        ctx = P[k][max(0, m.start() - 50):m.end() + 30].strip()
        pendientes.append(f"     {e:>10}   …{ctx}…")
    print(f"  M{k}: {len(pendientes)} sin bloque ni dato")
    for p in pendientes:
        print(p)
print(f"\n  Números revisados: {total}; sin bloque ni dato: {sin}")
print(f"\n{'TODO EN ORDEN (parte 1)' if not fallos else str(fallos) + ' CIFRAS DE LA PARTE 1 NO COINCIDEN'}")
sys.exit(1 if fallos else 0)
