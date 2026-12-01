#!/usr/bin/env python3
"""R5 del capítulo 5 · cada bloque NUEVO de la ronda (los diez «Para practicar» y los tres ejercicios), solo.

Adaptado de `diagnostico/cap4/comprobaciones/r5_bloques_sueltos.py`. El verificador de bloques los encadena
en una sesión, así que un bloque que use un objeto creado por otro pasa sin que se note. Aquí cada uno corre
en un proceso nuevo, en una carpeta vacía y sin red (proxies a un puerto cerrado): si le falta algo, falla.
Además de que corra, se comprueba que cada cifra anunciada tras `#>` esté en su salida.

Desde la raíz del repo:
  python3 diagnostico/cap5/comprobaciones/r5_bloques_sueltos.py > diagnostico/cap5/comprobaciones/r5_bloques_sueltos.out 2>&1
"""
import os, subprocess, sys, tempfile
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "precalculo"))
import verifica_bloques_cap6 as v

HTML = RAIZ / "Htmls_Series" / "capitulo-5-sarima.html"
bloques = v.extrae([(HTML.name, HTML.read_text(encoding="utf-8"))])
primeras = {}
for f in sorted((Path(__file__).parent / "r5_bloques").glob("*.R")):
    primeras[f.stem] = f.read_text(encoding="utf-8")
sin_red = {**os.environ, "http_proxy": "http://127.0.0.1:9", "https_proxy": "http://127.0.0.1:9",
           "HTTP_PROXY": "http://127.0.0.1:9", "HTTPS_PROXY": "http://127.0.0.1:9"}
mal, n = 0, 0
for b in bloques:
    if b["lang"] != "r":
        continue
    cuerpo = v.limpia(b["codigo"])
    norm = lambda t: "\n".join(l.rstrip() for l in t.strip().splitlines() if l.strip())
    suyo = [k for k, t in primeras.items() if norm(v.limpia(t)) == norm(cuerpo)]
    if not suyo:
        continue
    n += 1
    with tempfile.TemporaryDirectory() as d:
        Path(d, "b.R").write_text("options(warn = 1)\n" + cuerpo, encoding="utf-8")
        r = subprocess.run(["Rscript", "--vanilla", "b.R"], cwd=d, capture_output=True, text=True, timeout=900, env=sin_red)
    esp = v.esperados(b["codigo"])
    faltan = [e for e in esp if e not in r.stdout]
    ok = r.returncode == 0 and not faltan
    mal += not ok
    print(f"  {suyo[0]:<4} {'OK   ' if ok else 'FALLA'} código {r.returncode} · {len(esp) - len(faltan)} de {len(esp)} cifras")
    if not ok:
        print("      faltan:", faltan[:12])
        print("      " + "\n      ".join((r.stdout + r.stderr).strip().splitlines()[-6:]))
print(f"\n{n} bloques nuevos de {len(primeras)} encontrados en la página · {'TODOS BIEN' if not mal and n == len(primeras) else str(mal) + ' CON PROBLEMAS'}")
sys.exit(1 if mal or n != len(primeras) else 0)
