"""R1 (tras los verificadores) · los guardas del mecanismo <!--DATO:...--> de ensambla_cap6.py, en una copia temporal del árbol.
Uso: python3 diagnostico/cap6/comprobaciones/r1b_prueba_dato.py "$PWD" > diagnostico/cap6/comprobaciones/r1b_prueba_dato.out"""
import shutil, subprocess, sys, json, tempfile
from pathlib import Path
R = Path(sys.argv[1])
with tempfile.TemporaryDirectory() as t:
    c = Path(t)
    for d in ["ensamblado", "Htmls_Series", "precalculo", "plantilla", "bibliografia"]:
        shutil.copytree(R / d, c / d, ignore=shutil.ignore_patterns("_local"))
    js = c / "ensamblado/cap6/chapter.js"; orig = js.read_text()
    js.write_text(orig + "\n// <!--DATO:seg_auto-->\n")
    p = subprocess.run([sys.executable, "ensambla_cap6.py"], cwd=c / "ensamblado", capture_output=True, text=True)
    print("caso marcador en chapter.js: rc", p.returncode, "|", (p.stdout + p.stderr).strip().splitlines()[-1][:160])
    js.write_text(orig)
    tp = c / "ensamblado/cap6/templates_7_9.html"; o2 = tp.read_text()
    tp.write_text(o2.replace("<!--DATO:seg_auto-->", "<!--DATO:inexistente-->", 1))
    p = subprocess.run([sys.executable, "ensambla_cap6.py"], cwd=c / "ensamblado", capture_output=True, text=True)
    print("caso clave inexistente: rc", p.returncode, "|", (p.stdout + p.stderr).strip().splitlines()[-1][:160])
