# Lo que muestra el simulador 'diebold-mariano' (l. 8371): origenes con d_i < 0 por rival y horizonte,
# frente al "% de origenes que gana" (RMSE del origen) de la tabla de la l. 4254 y del texto de la l. 4242.
import json, pathlib
d = json.load(open(pathlib.Path(__file__).parent / "par_datos_html.json"))
g = {z["id"]: z["gana_sarima"] for z in d["backtest"]["gana_por_origen"]}
for b in d["backtest"]["dm_diferencias"]:
    s = "  ".join(f"h={z['h']}: {sum(v < 0 for v in z['d'])}/{len(z['d'])}" for z in b["h"])
    print(f"{b['id']:7s} d_i<0 -> {s} | tabla '% de origenes que gana': {g[b['id']]}")
