#!/usr/bin/env python3
"""Lector-estudiante del capitulo 6 · «dicho pero no mostrado»: cifras de la prosa que ningun bloque de codigo produce.

Uso:  python3 -I lector_cifras.py ruta/capitulo-6-pronostico-evaluacion.html

Mismo metodo que `diagnostico/cap5/diag/lector_cifras.py`. Para cada cifra citada en la prosa o en las tablas de los doce
modulos (lista a mano, leida del marcado) se busca su cadena en (a) los bloques <pre> del MISMO modulo, (b) los <pre> de
CUALQUIER otro modulo y (c) el JSON de precalculos (`const DATOS_CAP6`), que alimenta los simuladores y las dos tablas
ordenables. Una cifra que solo vive en el JSON se ve moviendo un simulador (si lo pinta) o ordenando la tabla, pero no se
reproduce con el codigo que el estudiante ejecuta. La busqueda es por prefijo numerico (ver `esta`): «sin codigo»
significa que el literal no esta impreso en ninguna salida `#>` ni en ningun comentario de ningun bloque; una cifra que
el codigo calcula y no imprime tambien sale «sin codigo», por eso cada una se revisa a ojo (columna de notas). Cuando la
prosa redondea una salida (18.92 frente a 18.9154) se da como cadena alternativa la salida completa.

Ademas: (1) los bloques que leen un archivo que el estudiante no tiene (`salidas/datos_series.json`); (2) las tres comprobaciones
aritmeticas que no dependen de ningun bloque (la razon (1+k/n)/(1-k/n) del M1, el optimismo del M6 con sus dos definiciones,
y el MASE de M7-M10 con la escala Q implicita).
"""
import html
import json
import re
import sys

src = open(sys.argv[1], encoding="utf-8").read()
mods = {int(m.group(1)): m.group(2) for m in re.finditer(r'<template id="module-(\d+)">(.*?)</template>', src, re.S)}


def esta(c, texto):
    """Casa por PREFIJO numerico (la prosa redondea), sin digitos ni punto pegados antes (0.231 no casa con 10.2311)."""
    return re.search(r"(?<![\d.])" + re.escape(c) + r"\d*", texto) is not None


def pres(h):
    return html.unescape(" ".join(re.findall(r"<pre\b.*?</pre>", h, flags=re.S)))


code = {k: pres(h) for k, h in mods.items()}
i0 = src.index("const DATOS_CAP6 = ") + len("const DATOS_CAP6 = ")
obj, _ = json.JSONDecoder().raw_decode(src[i0:])
datos = json.dumps(obj, ensure_ascii=False)

CLAIMS = [
    # M1
    (1, "prosa 2787-2788: RMSE de los pronosticos a 12 meses = 18.92 (origen movil del M7), razon 1.86", ["18.9154", "18.92", "1.86"]),
    (1, "prosa 2786: RMSE residuales 10.155 (R, accuracy)", ["10.1550", "10.155"]),
    (1, "bloque R: razon 43.1837 / 8.8353 = 4.888 (la prosa da 1.86 para otra pareja de numeros)", ["4.888"]),
    (1, "simulador-intro: error dentro oscila 7.7-9.0, fuera 6.8-32.0; 0.845 en 1955-12; 1 de 11 cortes", ["7.7194", "9.0329", "6.8409", "31.9634", "0.8454"]),
    (1, "derivacion: (1+k/n)/(1-k/n) con k = 2, n = 144 vale 1.028; con k = 20, n = 60 vale 1.5", ["1.028", "1.5"]),
    # M2
    (2, "tabla 4 metodos: RMSE 219.44, 137.33, 76.99, 115.70", ["219.4392", "137.3290", "76.9946", "115.7035"]),
    (2, "«el ganador de los cuatro en la TRM es el naive» (3038): sale de la tabla del M10, sin codigo", ["379.296", "379.30"]),
    # M3
    (3, "10 de 61 origenes en conflicto (16 %)", ["10 de 61", "conflicto"]),
    (3, "tabla de 4 de los 10 origenes: 1955-10, 1955-12, 1956-01 (el bloque solo hace 1955-01)", ["46.65", "58.58", "56.00"]),
    (3, "origen 1955-01: 46.21 / 50.82 / 45.42 / 39.41", ["46.21057", "50.82060", "45.41667", "39.40741"]),
    (3, "lognormal: min RMSE en 1.645, min MAE en 1.000", ["1.645", "1.000"]),
    (3, "biasadj: «activar biasadj empeora el resultado» con MAE (3173); ningun bloque lo usa", ["biasadj"]),
    # M4
    (4, "fallo 1: f optimo 100 / 150; MAPE 25 / 37.5 / 50", ["25.0", "37.5", "50.0"]),
    (4, "TRM: MAPE 1093.29, mediana 116.73, maximo 16091.65, mes -0.0029, MAE 2.1698, RMSE 2.6375", ["1093.288", "116.729", "16091.648", "0.0029", "2.1698", "2.6375"]),
    (4, "TRM: MASE 0.6062 (tabla 3369)", ["0.6062"]),
    (4, "sMAPE 121.80 (quiz Q3, M4 en la Autoevaluacion): el bloque Python imprime 121.7959", ["121.80", "121.7959"]),
    (4, "«el sMAPE penaliza mas la subpredicción que la sobrepredicción» (3388): el bloque da 66.6667 = 66.6667", ["66.6667"]),
    # M5
    (5, "Q = 28.5741; MASE 2.4935 y 3.2153; Q simple 22.1597; 28.9 %", ["28.5741", "2.4935", "3.2153", "22.1597", "28.9"]),
    (5, "RMSSE 2.3686 (la prosa de M5 lo define y lo pone en la tabla; no se usa despues)", ["2.3686"]),
    # M6
    (6, "k-fold 0.0476 / bloque final 0.0391 (regresion sobre rezagos)", ["0.0476", "0.0391"]),
    (6, "polinomio grado 8: 0.1351 / 12.8984 / 95.46", ["0.1351", "12.8984", "95.46"]),
    (6, "1-NN: 0.1092 / 0.1040 / 0.1821; 3-NN: 0.0805 / 0.0993 / 0.1917; tendencia+meses: 0.0587 / 0.0576 / 0.0931", ["0.1092", "0.1821", "0.0805", "0.1917", "0.0587", "0.0931"]),
    (6, "columna «origen movil» de la tabla: 0.0337, 0.1040, 0.0993, 0.0576, 0.2511", ["0.0337", "0.2511", "0.0576"]),
    (6, "columna «optimismo del k-fold»: -21.8, +40.0, +58.0, +37.0, +99.0", ["21.8", "40.0", "58.0", "37.0", "99.0"]),
    (6, "36 SARIMA: ganador por validacion 16.20 -> real 75.21 (364 %); AICc 43.18; media de los 36 = 47.60", ["16.20", "75.21", "364", "47.60"]),
    # M7
    (7, "61 origenes y 732 errores; RMSE 18.9154, 16.8123; por h 10.35 ... 22.61", ["732", "18.9154", "16.8123", "10.3506", "22.6138"]),
    (7, "tabla: MAE 14.29, MASE 0.621 (expansiva); 20.10 / 15.26 / 0.663 / 10.31 / 24.89 (deslizante)", ["14.29", "0.621", "15.26", "0.663", "10.31", "24.89"]),
    (7, "deslizante: RMSE global 20.0956", ["20.0956"]),
    (7, "simulador-intro: naive estacional por horizonte de 41.74 a 42.65", ["41.74", "42.65"]),
    (7, "prosa del aviso: columna h=1 tiene 71 errores y la h=12 solo 60 (el bloque imprime 72 ... 61)", ["72 71 70 69 68 67 66 65 64 63 62 61"]),
    (7, "prosa: initial = 72 da 18.9422 y sin filtrar filas 18.7674 (el bloque, con initial = 71 sin filtrar: 18.7452)", ["18.9422", "18.7674", "18.7452"]),
    # M8
    (8, "RMSE de auto.arima 20.63 (tabla ordenable)", ["20.6335", "20.63"]),
    (8, "prosa 4215 y 4280, quiz Q7: auto.arima tarda 118.61 s frente a 0.44 s (270 veces); la tabla ordenable trae 110.94 y 0.42", ["118.61"]),
    (8, "RMSE SARIMA 18.9154, naive est. 42.55, ETS 23.1706", ["18.9154", "42.5500", "23.1706"]),
    (8, "DM contra naive estacional h = 1, 6, 12: p < 0.0001, 0.0038, 0.0600", ["10.7738", "0.0038", "0.0600"]),
    (8, "DM contra ETS en h = 12: 3.5558 / 0.0007", ["3.5558", "0.0007"]),
    (8, "DM contra deriva, STL, auto.arima (filas 2, 4 y 5 de la tabla)", ["0.7241", "0.1039", "0.9662", "0.4245", "0.2744"]),
    (8, "% de origenes que gana: 88.5, 100, 91.8, 91.8, 45.9", ["88.5", "91.8", "45.9"]),
    (8, "deriva a h = 12: RMSE 20.34 frente a 22.61 del SARIMA", ["20.34"]),
    (8, "(Python) DM sobre errores SIMULADOS: -2.3888 / 0.0201 (no sale de los datos del capitulo)", ["2.3888"]),
    # M9
    (9, "SARIMA: cob80 91.7, cob95 98.4, Winkler 104.1", ["91.6667", "98.3607", "104.1382"]),
    (9, "naive estacional: cob80 46.0, cob95 93.4, Winkler 135.0; sesgo relativo 0.909", ["46.0383", "93.4426", "134.9568", "0.9091"]),
    (9, "ETS 94.3 / 82.5 / 120.0; STL 93.6 / 81.1 / 117.4; auto.arima 92.1 / 82.7 / 110.9; media 16.1 / 59.4 / 1278.1; naive 61.9 / 78.6 / 509.2", ["94.3", "93.6", "92.1", "1278.1", "509.2", "117.4", "110.9"]),
    (9, "naive estacional: «44 % a 48 % en los doce horizontes» (4475)", ["44", "48"]),
    (9, "Shapiro: airline 0.1674, Nilo 0.7312, TRM 0.0006", ["0.1674", "0.7312", "0.0006"]),
    (9, "TRM: curtosis 5.05 y asimetria 0.756 (el bloque Python da 5.0152 y no calcula la asimetria; «R da 5.0532» no se imprime en R)", ["5.0532", "0.756"]),
    (9, "Winkler de juguete: 10 / 40 / 80; fuera 106 -> 50.0", ["10.00", "40.00", "80.00", "50.0"]),
    # M10
    (10, "Nilo: una particion 122.2814 / 123.0624 / 125.0452 / 133.3132; movil 121.3709 / 132.5134 / 157.6873 / 161.2700", ["122.2814", "123.0624", "125.0452", "121.3709", "132.5134", "157.6873", "161.2700"]),
    (10, "Nilo: DM del ARIMA contra la deriva 0.0176 / 0.0278 / 0.0013", ["0.0176", "0.0278", "0.0013"]),
    (10, "Nilo: DM contra naive (0.0214, 0.0395, 0.0043), media y auto.arima", ["0.0214", "0.0395", "0.0043", "0.2222", "0.2083"]),
    (10, "Nilo: Winkler de 629.64 a 1171.24 (cinco metodos; el bloque solo corre cuatro)", ["629.64", "1171.24"]),
    (10, "TRM: tabla de seis metodos (RMSE 379.30, 382.86, 444.53, 456.81, 534.66, 792.46; cobertura; Winkler)", ["379.30", "382.86", "444.53", "456.81", "534.66", "792.46"]),
    (10, "TRM: p de Diebold-Mariano (media <0.0001, 0.0500, 0.2112; deriva 0.7210 ...)", ["0.2112", "0.7210", "0.3158", "0.1083", "0.3243", "0.2026"]),
    (10, "TRM: 37 origenes; varianza negativa con el estimador por defecto y cero con el de Bartlett", ["bartlett", "37"]),
    (10, "caso 1: MASE 0.621 y «38 % menos de error que el naive estacional»", ["0.621"]),
    # M11
    (11, "residual 10.155 frente a 18.9154, factor 1.86", ["10.155", "18.9154", "1.86"]),
    (11, "AICc Nilo (1,d,1): 1282.499 / 1267.507 / 1276.951; nobs 100 99 98", ["1282.499", "1267.507", "1276.951"]),
    (11, "mejor global (1,2,2) AICc 1264.6024 sobre 98 observaciones (solo como comentario en el bloque)", ["1264.6024"]),
    (11, "ADF: 0.0100 (k por defecto) y 0.7711 (k = 12)", ["0.0100", "0.7711"]),
    (11, "«22 cifras escritas a mano... 11 estaban mal» y «260 cifras contrastadas»", ["22", "260"]),
    (11, "MASE 2.4935 / 3.2153", ["2.4935", "3.2153"]),
    # M12
    (12, "ej. 1: 331.3329 / 417.3851 / 434.9200 / 942.4677 y 288.8282 / 341.1639", ["331.3329", "434.9200", "288.8282", "341.1639"]),
    (12, "ej. 1: DM airline contra snaive h = 1, 6, 12; menor p 0.0641 en h = 7", ["0.9497", "0.3711", "0.2177", "0.0641"]),
    (12, "ej. 1: MASE 0.4004 / 0.5012 / 0.5210 / 1.1517; Q = 659.9; 933.2 ... 259.5", ["0.4004", "659.9", "933.2", "259.5"]),
    (12, "ej. 2: MAPE de la media 7.5992 y MASE 21.9883; variacion 17.13 %", ["7.5992", "21.9883", "17.13"]),
    (12, "ej. 2: razones peor/mejor 99.86 (MAPE) y 99.81 (MASE)", ["99.86", "99.81"]),
    (12, "ej. 3: cobertura 63.8889 / 79.4444 ...; anchos 631.1552 / 1138.3547; sigma 148.3 / 173.2", ["63.8889", "79.4444", "631.1552", "1138.3547", "148.3", "173.2"]),
]

print("mod | cifra citada en la prosa | en codigo del mismo modulo | en codigo de otro modulo | en el JSON de precalculos")
sin = solo_json = 0
filas = []
for k, desc, cads in CLAIMS:
    mismo = [c for c in cads if esta(c, code.get(k, ""))]
    otro = sorted({j for j in code if j != k and any(esta(c, code[j]) for c in cads)})
    enjson = any(esta(c, datos) for c in cads)
    marca = ""
    todas_mismo = len(mismo) == len(cads)
    if not mismo and not otro:
        sin += 1
        marca = " <- SIN CODIGO" + (" (esta en el JSON de precalculos)" if enjson else " (ni en el JSON)")
        if enjson:
            solo_json += 1
    elif not todas_mismo and not mismo:
        marca = " <- solo en otro modulo"
    elif not todas_mismo:
        marca = f" <- parcial: en el modulo solo {mismo}"
    print(f"M{k:<2}| {desc} | {'si' if mismo else 'no'} | {','.join('M' + str(j) for j in otro) or '—'} | "
          f"{'si' if enjson else 'no'}{marca}")
    filas.append((k, bool(mismo or otro), bool(mismo) and todas_mismo))
print()
print(f"Grupos de cifras revisados: {len(CLAIMS)}; sin codigo en ningun modulo: {sin} (de ellos {solo_json} estan en el JSON de precalculos).")
for k in sorted(mods):
    tot = [f for f in filas if f[0] == k]
    if tot:
        print(f"  M{k}: {sum(1 for f in tot if not f[1])} sin codigo de {len(tot)}; "
              f"{sum(1 for f in tot if f[2])} reproducidos por completo en el propio modulo")

# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 100)
print("Bloques que leen un archivo que el estudiante no tiene")
print("=" * 100)
L = src.split("\n")
for i, l in enumerate(L, 1):
    if "salidas/datos_series.json" in l:
        k = next((kk for kk in sorted(mods) if f'<template id="module-{kk}">' in "\n".join(L[:i]) and
                  (kk == max(mods) or f'<template id="module-{kk + 1}">' not in "\n".join(L[:i]))), None)
        print(f"  l.{i} (M{k}): {html.unescape(l.strip())[:110]}")
print("  Los capitulos 2 a 5 leen la TRM de `trm_mensual_2015-01_2026-06.csv` (carpeta de trabajo o pagina del curso):")
for i, l in enumerate(open(sys.argv[1].replace("capitulo-6-pronostico-evaluacion", "capitulo-5-sarima"), encoding="utf-8"), 1):
    if "trm_mensual_2015-01_2026-06.csv" in l and "archivo <-" in l:
        print(f"    cap. 5 l.{i}: {html.unescape(l.strip())[:110]}")
        break
import os
base = os.path.dirname(os.path.abspath(sys.argv[1]))
print("  ¿Existe `salidas/datos_series.json` junto al capitulo publicado?", os.path.exists(os.path.join(base, "salidas", "datos_series.json")))
print("  ¿Existe `trm_mensual_2015-01_2026-06.csv` junto al capitulo publicado?", os.path.exists(os.path.join(base, "trm_mensual_2015-01_2026-06.csv")),
      "| y en `datos/`:", os.path.exists(os.path.join(base, "datos", "trm_mensual_2015-01_2026-06.csv")))

# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 100)
print("Comprobaciones aritmeticas independientes de los bloques")
print("=" * 100)
r = lambda k, n: (1 + k / n) / (1 - k / n)
print(f"M1 derivacion paso 4: (1+k/n)/(1-k/n) con k=2, n=144: {r(2, 144):.4f} (la prosa: 1.028)")
print(f"                       con k=20, n=60: {r(20, 60):.4f} (la prosa: 1.5; con k=12, n=60 darian {r(12, 60):.4f})")
print()
cv = obj["fuga"]["cv"]
print("M6: dos definiciones de «optimismo»")
for m in cv["montajes"]:
    a = (m["rmse_bloque_final"] - m["rmse_kfold"]) / m["rmse_bloque_final"] * 100
    b = (m["rmse_bloque_final"] - m["rmse_kfold"]) / m["rmse_kfold"] * 100
    print(f"   {m['nombre'][:46]:46s} tabla (real - kfold)/real = {a:7.1f} %  [dato {m['optimismo_kfold']:7.1f}]   (real - kfold)/kfold = {b:9.1f} %")
s = obj["fuga"]["seleccion"]
print(f"   seleccion de 36: reportado {s['rmse_que_se_reporta']} real {s['rmse_real_del_mismo']}: (real - rep)/rep = "
      f"{(s['rmse_real_del_mismo'] - s['rmse_que_se_reporta']) / s['rmse_que_se_reporta'] * 100:.1f} %  [prosa 364 %]; "
      f"(real - rep)/real = {(s['rmse_real_del_mismo'] - s['rmse_que_se_reporta']) / s['rmse_real_del_mismo'] * 100:.1f} %")
print(f"   «optimismo» positivo en {sum(1 for m in cv['montajes'] if m['optimismo_kfold'] > 0)} de {len(cv['montajes'])} montajes; "
      f"con la advertencia > 30 % ({sum(1 for m in cv['montajes'] if m['optimismo_kfold'] > 30)} de {len(cv['montajes'])}); la retro de la pregunta 4 dice «solo tres de los cinco».")
print()
print("MASE de las tablas de M7-M10: escala Q implicita = MAE / MASE (M5 define Q sobre el entrenamiento; ¿cual?)")
import numpy as np
y = np.array(obj["origen_movil"]["animacion"]["serie"], float)
bt = {f["id"]: f for f in obj["backtest"]["tabla"]}
print(f"   backtest (AirPassengers, 61 origenes): MAE/MASE = " + ", ".join(f"{k} {v['mae'] / v['mase']:.3f}" for k, v in bt.items()))
for T in (72, 73, 120, 144):
    print(f"   Q con entrenamiento 1..{T}: {np.mean(np.abs(y[12:T] - y[:T - 12])):.4f}")
print("   -> la escala de la tabla del M7 (0.621) es la del PRIMER origen (T = 72, Q = 23.0167), no la del bloque del M5 (T = 120, Q = 28.5741);")
print(f"      con la Q del M5 el MASE del SARIMA seria {bt['sarima']['mae'] / 28.5741:.3f}. Esa eleccion no se dice en ningun modulo (M5, M7, M8, M10) y si se usa en el ejercicio 1 (Q de los primeros 36 meses).")
nilo = obj["casos"]["nilo"]["tabla"]
print("   Nilo (36 origenes): " + ", ".join(f"{f['id']} {f['rmse']:.3f}/{f['mase']:.4f}" for f in nilo)[:200])
trm = obj["casos"]["trm"]["tabla"]
print(f"   TRM (37 origenes): MAE/MASE = {trm[0]['metodo']}: " + f"{300.0:.0f} (no hay MAE en el JSON de la tabla; el MASE de la prosa es {trm[0].get('mase')})")
