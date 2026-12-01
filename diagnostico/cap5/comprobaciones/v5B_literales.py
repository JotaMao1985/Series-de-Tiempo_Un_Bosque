# Verificador B · R5 del cap. 5 · ¿hay texto literal de un libro o de una página web de la caché en lo que
# la ronda añade y que iría a git? Ventanas de 7 palabras normalizadas sobre las líneas añadidas del diff
# (fuentes del ensamblado, registro, inventario, uso_fuentes) y sobre los archivos nuevos sin seguimiento.
# Uso: python3 -I diagnostico/cap5/comprobaciones/v5B_literales.py   (desde la raíz)
import pathlib, re, subprocess, unicodedata
N = 7
def palabras(t):
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", t)
cache = {}
for base in ("bibliografia/_local/texto", "bibliografia/_local/web", "bibliografia/_local/citas"):
    for f in pathlib.Path(base).rglob("*"):
        if f.suffix not in {".txt", ".yml"}:
            continue
        w = palabras(f.read_text("utf-8", errors="ignore"))
        for i in range(len(w) - N + 1):
            cache.setdefault(tuple(w[i:i + N]), str(f))
diff = subprocess.run(["git", "diff", "-U0", "HEAD", "--", "ensamblado/cap5", "bibliografia/contraste", "bibliografia/uso_fuentes.json",
                       "Htmls_Series/index.html", "Htmls_Series/README.md"], capture_output=True, text=True).stdout
añadido = "\n".join(l[1:] for l in diff.split("\n") if l.startswith("+") and not l.startswith("+++"))
nuevos = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "diagnostico/cap5"], capture_output=True, text=True).stdout.split()
textos = {"(líneas añadidas del diff)": añadido}
for f in nuevos:
    p = pathlib.Path(f)
    if p.suffix in {".md", ".R", ".py", ".js", ".out", ".json", ".txt", ".tsv"}:
        textos[f] = p.read_text("utf-8", errors="ignore")
total = 0
for nombre, t in textos.items():
    w = palabras(t)
    hits = {}
    for i in range(len(w) - N + 1):
        k = tuple(w[i:i + N])
        if k in cache and sum(1 for x in k if x.isalpha() and len(x) >= 4) >= 5:
            hits.setdefault(cache[k], []).append(" ".join(k))
    if hits:
        total += 1
        print(f"{nombre}:")
        for fuente, v in hits.items():
            print(f"   {len(v)} ventanas de {fuente}; p. ej. «{v[0]}»")
print(f"{len(textos)} textos revisados; {total} con coincidencias de {N} palabras")
