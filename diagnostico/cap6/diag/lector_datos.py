#!/usr/bin/env python3
"""Lector-estudiante del capitulo 6 · lo que dicen los simuladores y las tablas ordenables frente a lo que dice la prosa.

Uso:  python3 -I lector_datos.py ruta/capitulo-6-pronostico-evaluacion.html

Lee el JSON de precalculos (`const DATOS_CAP6`), que es lo unico que ven el estudiante en los simuladores y las dos
tablas ordenables, y lo contrasta con cifras de la prosa. No juzga si el calculo es correcto (eso es de otra lente):
solo si dos sitios que el estudiante lee dicen cosas distintas, o si la prosa promete algo que el simulador no muestra.
"""
import json
import re
import sys

src = open(sys.argv[1], encoding="utf-8").read()
i0 = src.index("const DATOS_CAP6 = ") + len("const DATOS_CAP6 = ")
O, _ = json.JSONDecoder().raw_decode(src[i0:])
bt = O["backtest"]
tabla = {f["id"]: f for f in bt["tabla"]}

print("== M1 · residual-vs-error ==")
cs = O["residual_vs_error"]["cortes"]
print(f"cortes: {len(cs)}; rmse_dentro de {min(c['rmse_dentro'] for c in cs):.2f} a {max(c['rmse_dentro'] for c in cs):.2f} (prosa: 7.7 a 9.0); "
      f"rmse_fuera de {min(c['rmse_fuera'] for c in cs):.2f} a {max(c['rmse_fuera'] for c in cs):.2f} (prosa: 6.8 a 32.0); "
      f"razon < 1 en {sum(1 for c in cs if c['razon'] < 1)} de {len(cs)} (prosa: 1 de 11; minimo {min(c['razon'] for c in cs):.3f}, maximo {max(c['razon'] for c in cs):.3f})")
print("El simulador llama «corte» a lo que el resto del capitulo llama «origen»; el primer corte es T = 72 (1954-12), el T0 del M7.")

print()
print("== M3 · rmse-vs-mae ==")
po = O["contraejemplos"]["rmse_vs_mae"]["por_origen"]
conf = [o for o in po if o["conflicto"]]
print(f"orígenes en conflicto: {len(conf)} de {len(po)}: " + ", ".join(o["fecha"] for o in conf))
print("la tabla del M3 (3199-3212) lista 4: " + ", ".join(o["fecha"] for o in conf[:4]) + "; sin decir que son 4 de los 10 ni que los 10 son tres racimos contiguos "
      "(1955-01 a 1956-05 con huecos, y 1959-03 a 1959-05); no son 10 comparaciones independientes.")

print()
print("== M8 · tabla de backtesting (ordenable) frente a la prosa ==")
print("metodos en la tabla:", len(bt["tabla"]), [f["metodo"] for f in bt["tabla"]])
print("ordenes por metrica:")
for k, v in bt["ordenes"].items():
    print(f"   {k:10s} {v}")
mismo = all(bt["ordenes"][m] == bt["ordenes"]["rmse"] for m in ("mae", "mape", "mase", "smape"))
print("las cinco metricas puntuales dan el mismo orden:", mismo, "(prosa 4206-4209: si)")
print(f"cobertura 95: orden {bt['ordenes']['cob95']}; el SARIMA es el puesto {bt['ordenes']['cob95'].index('sarima') + 1} (prosa: quinto)")
print(f"Winkler 95: primero {bt['ordenes']['winkler95'][0]} (prosa 4483: el SARIMA)")
s_ar, s_sa = tabla["auto"]["segundos"], tabla["sarima"]["segundos"]
print(f"segundos en la tabla ordenable: auto.arima {s_ar}, SARIMA {s_sa} -> {s_ar / s_sa:.0f} veces")
print("segundos en la prosa (4215, 4279-4280) y en la opcion 1 de la pregunta 7 de la autoevaluacion: auto.arima 118.61, SARIMA 0.44 -> "
      f"{118.61 / 0.44:.0f} veces (prosa «270 veces»). Ni 118.61 ni 0.44 estan en el JSON:", "118.61" in json.dumps(O), "0.44" in json.dumps({"t": [f['segundos'] for f in bt['tabla']]}))
print("tiempos en origen_movil.tiempos:", O["origen_movil"]["tiempos"])
print()
print("% de origenes en que el SARIMA gana (tabla: columna «% de origenes que gana», 4254-4262; prosa 45.9 %) frente a los orígenes con d_i < 0 por horizonte (lectura del simulador diebold-mariano):")
gp = {g["id"]: g["gana_sarima"] for g in bt["gana_por_origen"]}
for r in bt["dm_diferencias"]:
    rid = r["id"]
    por_h = {x["h"]: sum(1 for v in x["d"] if v < 0) for x in r["h"]}
    print(f"   {r['nombre']:18s} tabla {gp.get(rid, float('nan')):5.1f} % | simulador: " + ", ".join(f"h={h}: {n} de 61 ({100 * n / 61:.1f} %)" for h, n in por_h.items()))
print("   (la tabla agrega los 12 horizontes por origen; el simulador cuenta un solo horizonte; la prosa no dice cual es cual)")
d = [x for x in bt["dm"] if x["b"] == "deriva" and x["h"] == 12][0]
print(f"deriva en h = 12: RMSE SARIMA {d['rmse_a']} frente a deriva {d['rmse_b']} (prosa 4271: 20.34 frente a 22.61), p {d['p']}")

print()
print("== M7 · ventanas ==")
ve = O["origen_movil"]["ventanas"]
print("expansiva: rmse", ve["expansiva"]["rmse"], "mae", ve["expansiva"]["mae"], "mase", ve["expansiva"]["mase"], "| deslizante_72: rmse", ve["deslizante_72"]["rmse"], "mae", ve["deslizante_72"]["mae"], "mase", ve["deslizante_72"]["mase"])
print(f"h=12: {ve['deslizante_72']['rmse_h'][-1]} / {ve['expansiva']['rmse_h'][-1]} = {ve['deslizante_72']['rmse_h'][-1] / ve['expansiva']['rmse_h'][-1]:.3f} (prosa: 10 %)")
print(f"h=1: expansiva {ve['expansiva']['rmse_h'][0]} deslizante {ve['deslizante_72']['rmse_h'][0]} (prosa: la deslizante gana por 0.04)")
sna = tabla["snaive"]["rmse_h"]
print(f"naive estacional por horizonte: de {sna[0]} a {sna[-1]} (simulador-intro 3943-3944: de 41.74 a 42.65)")

print()
print("== M9 · cobertura (simulador) y tabla del M9 ==")
iv = O["intervalos"]["metodos"]
print("metodos en el JSON:", len(iv), [m["id"] for m in iv], "| filas de la tabla del M9 (4455-4461): 7 (falta la deriva) | encabezado 4434: «los ocho metodos»")
sn = [m for m in iv if m["id"] == "snaive"][0]
print(f"naive estacional, cob80 por horizonte: de {min(sn['cob80_h']):.1f} a {max(sn['cob80_h']):.1f} (prosa 4475: entre 44 y 48)")
print(f"SARIMA cob80 {tabla['sarima']['cob80']} cob95 {tabla['sarima']['cob95']} winkler95 {tabla['sarima']['winkler95']}; ")

print()
print("== M10 · casos ==")
tr = O["casos"]["trm"]
print("TRM: T0", tr["T0"], "primer origen", tr["primer_origen"], "| MASE de todas las filas > 1:", all(f["mase"] > 1 for f in tr["tabla"]), [f["mase"] for f in tr["tabla"]])
print("TRM orden por RMSE:", tr["orden"], "| orden por Winkler:", sorted(tr["tabla"], key=lambda f: f["winkler95"])[0]["metodo"], "primero")
print("TRM: ¿hay un bloque de codigo en el capitulo que produzca esta tabla? ", "no (el bloque R de M10 solo corre el Nilo)")
ni = O["casos"]["nilo"]
print("Nilo: metodos en la tabla ordenable:", [f["metodo"] for f in ni["tabla"]], "| metodos en el bloque R (4793-4808): arima111, naive, deriva, media")
print("Nilo: particion unica (JSON):", [(z["id"], z["rmse"]) for z in sorted(ni["particion"], key=lambda z: z["rmse"])])
print("Nilo: el modelo del escalon de 1899 (cap. 4) no esta en ninguna de las dos tablas ni en el bloque")
print()
print("== Simulador tres-casos ==")
print("Nota del Nilo en el simulador (8532): «La particion unica del Capitulo 4 coronaba a la deriva, que aqui es la ultima» (el cap. 4 coronaba al naive; ver lector_empalme.out A10).")
print("Con la metrica MASE el simulador dibuja la linea «MASE = 1» (8561) sobre tres series: TRM tiene los seis MASE > 1; la nota de M10 4717-4721 dice que a h > 1 leer el 1 como frontera no vale.")
