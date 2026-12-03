#!/usr/bin/env python3 -I
"""Lector E · contrasta con precalculo/salidas/cap6_evaluacion.json las cifras y lecturas de M9 y M10 que se marcan.
Solo lee. Imprime OK/FALLA por comprobación."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[6]
d = json.load(open(R / "precalculo/salidas/cap6_evaluacion.json"))
b = d["backtest"]
t = {r["id"]: r for r in b["tabla"]}
iv = {m["id"]: m for m in d["intervalos"]["metodos"]}
def chk(nombre, cond, detalle=""):
    print(("OK    " if cond else "FALLA "), nombre, detalle)

# --- M9: sesgo relativo, coberturas, anchos, Winkler
sesgo = {k: t[k]["me"] / t[k]["rmse"] for k in t}
print("sesgo relativo ē/RMSE:", {k: round(v, 2) for k, v in sesgo.items()})
cuatro = ["ets", "stl", "sarima", "auto"]
chk("m9-07 |sesgo rel| < 0.25 en los cuatro modelos", all(abs(sesgo[k]) < 0.25 for k in cuatro))
chk("m9-07 cobertura al 80 % de los cuatro entre 81 y 92", all(81 <= iv[k]["cob80"] <= 92 for k in cuatro), str({k: round(iv[k]["cob80"], 1) for k in cuatro}))
chk("m9-07 sesgo rel > 0.9 solo en media y naive estacional", sorted(k for k in sesgo if sesgo[k] > 0.9) == ["media", "snaive"])
chk("m9-07 media cubre 16.1 %, naive estacional 46.0 %/93.4 %", round(iv["media"]["cob80"], 1) == 16.1 and round(iv["snaive"]["cob80"], 1) == 46.0 and round(iv["snaive"]["cob95"], 1) == 93.4)
chk("m9-61 sesgo medio 38.68 vs sigma 31.84 (JSON 1.2151 -> 1.22)", round(iv["snaive"]["sigma95"], 2) == 31.84 and round(iv["snaive"]["sesgo_en_sigma95"], 2) == 1.22,
    f"sesgo_en_sigma95={iv['snaive']['sesgo_en_sigma95']}; cociente de los dos redondeados {38.68/31.84:.4f}")
chk("m9-62 cob80 del naive estacional entre 44 y 48 en los 12 horizontes", all(44 <= x <= 48 for x in iv["snaive"]["cob80_h"]), f"min {min(iv['snaive']['cob80_h']):.2f} max {max(iv['snaive']['cob80_h']):.2f}")
chk("m9-06 naive estacional: cob80 < 80 en los 12 horizontes", all(x < 80 for x in iv["snaive"]["cob80_h"]))
chk("m9-06 naive estacional al 95: alcanza el 95 en los primeros horizontes", [x >= 95 for x in iv["snaive"]["cob95_h"]][:4] == [True] * 4, str([round(x, 1) for x in iv["snaive"]["cob95_h"][:6]]))
chk("m9-06 SARIMA se pasa por arriba en los 12 horizontes a los dos niveles", all(x > 80 for x in iv["sarima"]["cob80_h"]) and all(x > 95 for x in iv["sarima"]["cob95_h"]))
# ningun metodo sobre la recta en todos los horizontes (distancia maxima a la nominal)
for nivel, nom in (("cob80_h", 80), ("cob95_h", 95)):
    dev = {k: max(abs(x - nom) for x in iv[k][nivel]) for k in iv}
    chk(f"m9-06 ningun metodo esta sobre la recta ({nivel}): minimo de la desviacion maxima", min(dev.values()) > 2, str({k: round(v, 1) for k, v in dev.items()}))
chk("m9-09 SARIMA 98.4 y 91.7; ETS 94.3", round(iv["sarima"]["cob95"], 1) == 98.4 and round(iv["sarima"]["cob80"], 1) == 91.7 and round(iv["ets"]["cob95"], 1) == 94.3)
o = b["ordenes"]
chk("m9-09 SARIMA primero en rmse, mae, mape, mase y smape", all(o[k][0] == "sarima" for k in ("rmse", "mae", "mape", "mase", "smape")))
desv = {k: abs(iv[k]["cob95"] - 95) for k in iv}
orden95 = sorted(desv, key=desv.get)
chk("m9-64 por cobertura (cercania al 95) el SARIMA es quinto; por Winkler primero", orden95.index("sarima") == 4 and o["winkler95"][0] == "sarima", str(orden95))
chk("m9-64 Winkler95: SARIMA 104.1, auto 110.9, ETS 120.0", [round(iv[k]["winkler95"], 1) for k in ("sarima", "auto", "ets")] == [104.1, 110.9, 120.0])
chk("m9-12 auto.arima tiene el ancho medio mas pequeno (84.4)", min(iv, key=lambda k: iv[k]["ancho95"]) == "auto" and round(iv["auto"]["ancho95"], 1) == 84.4)
pen = {k: iv[k]["winkler95"] - iv[k]["ancho95"] for k in ("sarima", "auto")}
print("  penalizacion media (Winkler95 - ancho95): sarima", round(pen["sarima"], 1), "| auto.arima", round(pen["auto"], 1), "| Winkler: auto", round(iv["auto"]["winkler95"], 1), "(puesto", o["winkler95"].index("auto") + 1, "de 8)")
peor4 = max(cuatro, key=lambda k: max(abs(iv[k]["cob80"] - 80), abs(iv[k]["cob95"] - 95)))
chk("m9-09 el SARIMA es el peor calibrado de los cuatro modelos (a los dos niveles)", all(abs(iv["sarima"][c] - n) == max(abs(iv[k][c] - n) for k in cuatro) for c, n in (("cob80", 80), ("cob95", 95))))
peor8 = max(iv, key=lambda k: abs(iv[k]["cob95"] - 95))
chk("m9-09 pero NO es el peor de los ocho (el peor al 95 es otro)", peor8 != "sarima", f"peor de los ocho al 95: {peor8} ({iv[peor8]['cob95']:.1f} %)")
rm = {k: t[k]["rmse"] for k in t}
print("  RMSE (backtest):", {k: round(v, 2) for k, v in sorted(rm.items(), key=lambda z: z[1])})

chk("m9-65 deriva: sesgo rel +0.07, cob80 63.4, RMSE 80.79, sigma 61.99 (error mayor que la sigma supuesta)", round(sesgo["deriva"], 2) == 0.07 and round(iv["deriva"]["cob80"], 1) == 63.4 and round(t["deriva"]["rmse"], 2) == 80.79 and round(iv["deriva"]["sigma95"], 2) == 61.99 and t["deriva"]["rmse"] > iv["deriva"]["sigma95"])
chk("m9-66 coberturas de los cuatro modelos al 95 y al 80", [round(iv[k]["cob95"], 1) for k in ("ets", "stl", "auto", "sarima")] == [94.3, 93.6, 92.1, 98.4] and [round(iv[k]["cob80"], 1) for k in ("ets", "stl", "auto", "sarima")] == [82.5, 81.1, 82.7, 91.7])

# --- M10 caso 1
chk("m10-01 SARIMA MASE 0.621; 1 - 0.621 = 0.379 (38 %)", round(t["sarima"]["mase"], 3) == 0.621 and round(100 * (1 - t["sarima"]["mase"])) == 38, str(t["sarima"]["mase"]))
gp = {x["id"]: x["gana_sarima"] for x in b["gana_por_origen"]}
chk("m10-02 gana al naive estacional en el 88.5 % de los orígenes", round(gp["snaive"], 1) == 88.5)
tm = d["origen_movil"]["tiempos"]
print("  tiempos (s): auto", tm["auto"], "sarima", tm["sarima"], "-> razon", round(tm["auto"] / tm["sarima"], 1))
dm1 = [r for r in b["dm"] if "auto" in (r["a"], r["b"])]
print("  DM del backtest con auto.arima:", [(r["a"], r["b"], r["h"], r["p"]) for r in dm1])

# --- M10 caso 2: TRM
trm = {r["id"]: r for r in d["casos"]["trm"]["tabla"]}
chk("m10-06 naive 379.30; ETS 382.86; ETS a 0.9 % del naive; auto.arima 17 % por detras", round(trm["naive"]["rmse"], 2) == 379.30 and round(trm["ets"]["rmse"], 2) == 382.86 and round(100 * (trm["ets"]["rmse"] / trm["naive"]["rmse"] - 1), 1) == 0.9 and round(100 * (trm["auto"]["rmse"] / trm["naive"]["rmse"] - 1)) == 17)
e = d["casos"]["trm"]["escala_mase"]
chk("m10-13 Q = 82.97 (m = 1), 258.45 (m = 12); MASE del naive de 1.33 (h = 1) a 5.00 (h = 12); cociente 3.1", round(e["q_un_paso"], 2) == 82.97 and round(e["q_estacional"], 2) == 258.45 and round(e["mase_naive_h"][0], 2) == 1.33 and round(e["mase_naive_h"][11], 2) == 5.00 and round(e["q_estacional"] / e["q_un_paso"], 1) == 3.1)
chk("m10-13 todos los MASE de la tabla de la TRM son > 1", all(r["mase"] > 1 for r in trm.values()), str({k: round(v["mase"], 3) for k, v in trm.items()}))
chk("m10-13 el MASE del naive a h = 1 ya es > 1 (1.33)", e["mase_naive_h"][0] > 1)
# --- M10 caso 3: Nilo
n = d["casos"]["nilo"]
tab = {r["id"]: r for r in n["tabla"]}
part = {r["id"]: r for r in n["particion"]}
chk("m10-16 particion: deriva 122.28 primera; naive 123.06; arima 125.05; escalones 127.99 y 128.31", sorted(part, key=lambda k: part[k]["rmse"])[0] == "deriva" and [round(part[k]["rmse"], 2) for k in ("deriva", "naive", "arima111", "escalon", "escalon_ar1")] == [122.28, 123.06, 125.05, 127.99, 128.31])
chk("m10-18 fechas: entrenamiento 1871-1950, prueba 1951-1970, escalon 1899, 1951-1899 = 52", n["fechas"]["entrenamiento"] == [1871, 1950] and n["fechas"]["prueba"] == [1951, 1970] and n["fechas"]["escalon"] == 1899 and 1951 - 1899 == 52)
chk("m10-18 deriva gana al naive en la particion por 0.63 %", round(n["particion_deriva_frente_naive_pct"], 2) == 0.63)
orden = n["orden"]
chk("m10-17 36 origenes: deriva ultima, escalones primeros, ARIMA tercero", orden[-1] == "deriva" and orden[:2] == ["escalon_ar1", "escalon"] and orden[2] == "arima111", str(orden))
chk("m10-17 RMSE 116.65, 117.14, 121.37; deriva 161.27", [round(tab[k]["rmse"], 2) for k in ("escalon_ar1", "escalon", "arima111", "deriva")] == [116.65, 117.14, 121.37, 161.27])
chk("m10-19 auto.arima elige ARIMA(1,1,1) en 33 de 36 orígenes", {x["orden"]: x["n"] for x in n["modelos_auto"]}.get("1,1,1") == 33 and sum(x["n"] for x in n["modelos_auto"]) == 36)
chk("m10-20 cobertura 100 % en cinco metodos y 97.2 % en los dos del escalon; Winkler de 591.89 a 1171.24", sorted(round(tab[k]["cob95"], 1) for k in tab).count(100.0) == 5 and round(tab["escalon"]["cob95"], 1) == 97.2 and round(min(r["winkler95"] for r in tab.values()), 2) == 591.89 and round(max(r["winkler95"] for r in tab.values()), 2) == 1171.24)
ow = sorted(tab, key=lambda k: tab[k]["winkler95"]); orm = sorted(tab, key=lambda k: tab[k]["rmse"])
dif = [i for i in range(len(ow)) if ow[i] != orm[i]]
chk("m10-20 Winkler ordena como el RMSE salvo ARIMA(1,1,1) y auto.arima (se intercambian por 0.2 %)", sorted([ow[i] for i in dif]) == ["arima111", "auto"] and round(100 * (tab["arima111"]["winkler95"] / tab["auto"]["winkler95"] - 1), 1) == 0.2)
chk("m10-20 la deriva tiene el Winkler mas alto (intervalo mas ancho al cubrir el 100 %)", max(tab, key=lambda k: tab[k]["winkler95"]) == "deriva" and tab["deriva"]["cob95"] == 100)
