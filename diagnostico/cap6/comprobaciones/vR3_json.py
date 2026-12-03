# vR3: lecturas del JSON del cap. 6 para contrastar la prosa nueva de la R3
import json
J = json.load(open("precalculo/salidas/cap6_evaluacion.json"))
def find(d, key, path=""):
    out = []
    if isinstance(d, dict):
        for k, v in d.items():
            p = f"{path}.{k}"
            if k == key: out.append((p, v))
            out += find(v, key, p)
    elif isinstance(d, list):
        for i, v in enumerate(d): out += find(v, key, f"{path}[{i}]")
    return out
print("claves de primer nivel:", list(J))
c = J["casos"]
print("\n== Nilo, origen móvil (orden por cada métrica)")
for m in ("rmse", "mae", "mase", "cob95", "winkler95"):
    t = sorted(c["nilo"]["tabla"], key=lambda f: f[m])
    print(f"  {m:9s}", " < ".join(f"{f['metodo']} {f[m]}" for f in t))
print("  orden json:", c["nilo"]["orden"])
print("  partición:", [(f.get('metodo'), f.get('rmse')) for f in c["nilo"].get("particion", [])][:10])
print("\n== M1: residual_vs_error cortes")
rv = J["residual_vs_error"]
cs = rv["cortes"]
print("  n cortes:", len(cs), " rmse_dentro min/max", min(x['rmse_dentro'] for x in cs), max(x['rmse_dentro'] for x in cs),
      " rmse_fuera min/max", min(x['rmse_fuera'] for x in cs), max(x['rmse_fuera'] for x in cs))
print("  razones:", [x['razon'] for x in cs])
print("  otras claves:", [k for k in rv if k != 'cortes'])
for k in rv:
    if k != 'cortes': print("   ", k, str(rv[k])[:200])
print("\n== backtest: tabla")
bt = J["backtesting"] if "backtesting" in J else None
for p, v in find(J, "tabla"):
    if isinstance(v, list) and v and isinstance(v[0], dict) and "cob95" in v[0] or (isinstance(v, list) and v and isinstance(v[0], dict) and "cobertura95" in v[0]):
        print(" ", p)
        for f in v:
            print("    ", {k: f[k] for k in f if k in ("id","metodo","rmse","mae","mase","me","sesgo","sesgo_rel","cob80","cob95","cobertura80","cobertura95","winkler95","segundos")})
