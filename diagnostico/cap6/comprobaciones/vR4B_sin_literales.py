"""Verificador B · R4 cap. 6: ningún pasaje de la caché de fuentes (10 palabras seguidas) en mis archivos.
Uso: python3 diagnostico/cap6/comprobaciones/vR4B_sin_literales.py > diagnostico/cap6/comprobaciones/vR4B_sin_literales.out
"""
import pathlib, re, unicodedata
RAIZ = pathlib.Path(__file__).resolve().parents[3]
N = 10
def palabras(t):
    t = unicodedata.normalize("NFKD", t.lower())
    return re.findall(r"[a-z0-9]+", "".join(c for c in t if not unicodedata.combining(c)))
cache = set()
for base in ("bibliografia/_local/texto", "bibliografia/_local/web"):
    for f in (RAIZ / base).rglob("*.txt"):
        w = palabras(f.read_text("utf-8", errors="ignore"))
        cache.update(hash(tuple(w[i:i + N])) for i in range(len(w) - N + 1))
mios = sorted((RAIZ / "diagnostico/cap6/comprobaciones").glob("vR4B_*")) + [
    RAIZ / "diagnostico/cap6/comprobaciones/v4_firmas_B.txt", RAIZ / "diagnostico/cap6/R4_verificacion_B.md"]
total = 0
for p in mios:
    w = palabras(p.read_text("utf-8", errors="ignore"))
    hits = [" ".join(w[i:i + N]) for i in range(len(w) - N + 1) if hash(tuple(w[i:i + N])) in cache]
    total += len(hits)
    print(f"{p.name}: {len(hits)}" + (f"  ← {hits[0]}" if hits else ""))
print("coincidencias:", total)
