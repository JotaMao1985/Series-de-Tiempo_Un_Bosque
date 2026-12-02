# Compara cada cifra de los comentarios '#>' (al principio de linea o en linea) con la salida real.
# Para los bloques que fallan tal cual, usa la reejecucion desde precalculo/ o con tseries.
import re, pathlib
d = pathlib.Path(__file__).parent / "par_bloques"
num = re.compile(r'-?\d+\.\d+|-?\d+e-?\d+|\b\d+\b')
alt = {"b07_l3408": "_desde_precalculo", "b08_l3445": "_desde_precalculo", "b17_l4506": "_desde_precalculo",
       "b18_l4559": "_desde_precalculo", "b20_l4830": "_desde_precalculo", "b21_l4983": "_con_tseries"}
tot = falt = 0
for src in sorted(d.glob("b??_l????.*")):
    if src.suffix not in (".R", ".py"): continue
    outp = d / (src.stem + alt.get(src.stem, "") + ".out")
    out = outp.read_text()
    real = "\n".join(l for l in out.splitlines() if not l.startswith((">", "+ ")))
    esperadas = [l.split("#>", 1)[1] for l in src.read_text().splitlines() if "#>" in l]
    reales = set(t.lstrip("-") for t in num.findall(real))
    faltan = []
    for l in esperadas:
        for t in num.findall(l):
            tot += 1
            if t.lstrip("-") not in reales and t.rstrip("0").rstrip(".").lstrip("-") not in reales:
                faltan.append((t, l.strip()[:80]))
    falt += len(faltan)
    print(f"{src.name} (salida: {outp.name}): {len(esperadas)} lineas '#>'; no halladas: {len(faltan)}")
    for t, l in faltan: print(f"    {t:>12}  <- {l}")
print(f"\nTotal: {tot - falt} de {tot} cifras anunciadas aparecen en la salida real")
