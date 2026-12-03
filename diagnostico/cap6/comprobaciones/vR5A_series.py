"""Verificador A, R5 cap. 6: donde aparece cada serie de los diez «Para practicar» en Htmls_Series/
(todas las paginas) y, dentro del cap. 6, en que modulo y en que tipo de bloque (practica, quiz, ejercicio)."""
import re, pathlib, collections
RAIZ = pathlib.Path(__file__).resolve().parents[3]
SERIES = {"gas (forecast)": r"(?<![\w_])gas(?![\w_])", "aus_livestock": r"aus_livestock",
          "aus_vehicle_sales": r"aus_vehicle_sales", "aus_migration": r"aus_migration",
          "aus_accommodation": r"aus_accommodation", "aus_arrivals": r"aus_arrivals",
          "aus_outbound": r"aus_outbound", "aus_births": r"aus_births", "gold (forecast)": r"(?<![\w_])gold(?![\w_])"}
for f in sorted((RAIZ / "Htmls_Series").rglob("*.html")):
    s = f.read_text(errors="ignore")
    hits = {k: len(re.findall(p, s)) for k, p in SERIES.items()}
    hits = {k: v for k, v in hits.items() if v}
    if hits:
        print(f.relative_to(RAIZ), hits)
print("\n## cap. 6, por modulo (fuente ensamblado/cap6)")
src = "".join((RAIZ / "ensamblado/cap6" / a).read_text() for a in
              ["templates_1_3.html", "templates_4_6.html", "templates_7_9.html", "templates_10_12.html"])
for m in re.finditer(r'<template id="module-(\d+)">(.*?)</template>', src, re.S):
    t = m.group(2)
    # posicion de cada practica y de los ejercicios
    for k, p in SERIES.items():
        pos = [x.start() for x in re.finditer(p, t)]
        if not pos:
            continue
        donde = collections.Counter()
        for x in pos:
            prev = t.rfind('<div class="ejercicio-guiado">', 0, x)
            nid = re.search(r'aria-controls="(c6[me]\d+)-pista"|id="(c6e\d+)', t[prev:prev + 6000]) if prev >= 0 else None
            lab = (nid.group(1) or nid.group(2)) if nid else "prosa"
            donde[lab] += 1
        print(f"M{m.group(1)}: {k}: {dict(donde)}")
js = (RAIZ / "ensamblado/cap6/chapter.js").read_text()
print("\n## chapter.js (quiz, taller):", {k: len(re.findall(p, js)) for k, p in SERIES.items() if re.findall(p, js)})
