# Vuelca las cifras del DATOS_CAP6 incrustado que cita la prosa (para cruzarlas con el recalculo)
import json, pathlib
d = json.load(open(pathlib.Path(__file__).parent / "par_datos_html.json"))
bt = d["backtest"]
print("== backtest.tabla")
for f in bt["tabla"]:
    print(f"{f['id']:7s} rmse {f['rmse']:9.4f} mae {f['mae']:9.4f} mape {f['mape']:8.4f} smape {f['smape']:8.4f} mase {f['mase']:7.4f} "
          f"cob95 {f['cob95']:7.4f} cob80 {f['cob80']:7.4f} w95 {f['winkler95']:9.4f} me {f['me']:8.4f} seg {f['segundos']} rmse_h12 {f['rmse_h'][11]} rmse_h1 {f['rmse_h'][0]} n_err {f['n_errores']} rmo {f['rmse_medio_origenes']}")
print("ordenes:", bt["ordenes"])
print("== dm")
for z in bt["dm"]: print(z)
print("== gana_por_origen"); [print(z) for z in bt["gana_por_origen"]]
print("== reconciliacion"); [print(z) for z in bt["reconciliacion_cap5"]]
print("== intervalos")
for m in d["intervalos"]["metodos"]:
    print(m["id"], "cob80", m["cob80"], "cob95", m["cob95"], "w95", m["winkler95"], "ancho95", m["ancho95"], "cob80_h", m["cob80_h"])
print("== ventanas")
for k, v in d["origen_movil"]["ventanas"].items():
    print(k, {x: v[x] for x in ("rmse", "mae", "mase", "rmse_medio_origenes", "n_origenes")}, "rmse_h", v["rmse_h"])
print("tiempos", d["origen_movil"]["tiempos"], "primer_origen", d["origen_movil"]["primer_origen"])
print("== normalidad"); [print(z) for z in d["normalidad"]]
print("== fuga.cv"); [print(z) for z in d["fuga"]["cv"]["montajes"]]
s = d["fuga"]["seleccion"]; print("== seleccion", {k: v for k, v in s.items() if k != "modelos"})
print("== casos.trm")
t = d["casos"]["trm"]; print([k for k in t])
for f in t["tabla"]: print(f["id"], {x: f.get(x) for x in ("rmse","mae","mase","cob95","winkler95","n_origenes","n_errores")})
for z in t.get("dm", []): print(z)
n = d["casos"]["nilo"]; print("== casos.nilo", [k for k in n])
for f in n["tabla"]: print(f)
for f in n["particion"]: print(f)
for z in n.get("dm", []): print(z)
print("== auditoria", json.dumps(d["auditoria_ia"], ensure_ascii=False)[:1500])
c = d["contraejemplos"]["rmse_vs_mae"]; print("== rmse_vs_mae", [k for k in c])
for z in c.get("inversiones", []): print(z)
print("== mape_cero", {k: v for k, v in d["contraejemplos"]["mape_cero"].items() if k not in ("observado","ape")})
print("== residual_vs_error"); [print(z) for z in d["residual_vs_error"]["cortes"]]; print(d["residual_vs_error"]["entrenamiento_completo"])
print("== verificacion_metricas", json.dumps(d["verificacion_metricas"], ensure_ascii=False)[:800])
print("== benchmarks", json.dumps(d["benchmarks"], ensure_ascii=False)[:1500])
