# Lector F · simula la comprobacion A02 del auditor (precalculo/audita_citas.py): ninguna cita literal de 3 o mas
# palabras puede estar entera dentro de `nota`, `motivo` o `afirmacion` de su entrada. Lee el JSON; sin literales.
import json, pathlib, sys
RAIZ = pathlib.Path(__file__).resolve().parents[6]
sys.path.insert(0, str(RAIZ / "precalculo"))
import audita_citas as A
d = json.load(open(sys.argv[1], encoding="utf-8"))
malos = 0
for e in d["entradas"]:
    for f in e.get("fuentes", []):
        lit = f["cita"]
        if len(lit.split()) >= 3:
            for campo in ("nota", "motivo", "afirmacion"):
                if A.normaliza(lit) in A.normaliza(str(e.get(campo) or "")):
                    malos += 1
                    print("A02", e["id"], campo)
print("A02:", malos)
