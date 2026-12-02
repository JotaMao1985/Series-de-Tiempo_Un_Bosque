#!/usr/bin/env python3
"""vB · Corre cada bloque extraído SOLO, en su propia carpeta vacía, como lo haría un
estudiante que copia un único bloque: R con `Rscript --vanilla`, Python con `python3 -I`,
sin suprimir avisos. Compara las cifras de las marcas `#>` (de línea y en línea) con la
salida, de dos modos: (a) laxo, como el verificador del repo (subcadena en la salida);
(b) estricto, por ficha numérica exacta. Lista avisos (Warning / ConvergenceWarning).
Uso: python3 -I vB_corre_solos.py <carpeta_bloques> <carpeta_trabajo>"""
import re, subprocess, sys, shutil, time
from pathlib import Path
NUM = re.compile(r'-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?')
src, trab = Path(sys.argv[1]), Path(sys.argv[2])
def esperados(c):
    out = []
    for l in c.splitlines():
        i = l.find('#>')
        if i >= 0:
            out += NUM.findall(l[i+2:])
    return out
tot = ok_l = ok_e = 0
for f in sorted(src.iterdir()):
    d = trab / f.stem
    if d.exists(): shutil.rmtree(d)
    d.mkdir(parents=True)
    shutil.copy(f, d / f.name)
    cmd = (["Rscript", "--vanilla", f.name] if f.suffix == ".R" else ["python3", "-I", f.name])
    t0 = time.time()
    r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=1800)
    dt = time.time() - t0
    salida = r.stdout + "\n" + r.stderr
    (d / "salida.txt").write_text(salida)
    esp = esperados(f.read_text())
    fichas = set(NUM.findall(salida))
    falta_l = [e for e in esp if not (e in fichas or e in salida)]
    falta_e = [e for e in esp if e not in fichas]
    tot += len(esp); ok_l += len(esp) - len(falta_l); ok_e += len(esp) - len(falta_e)
    avisos = [l.strip() for l in salida.splitlines()
              if re.search(r'[Ww]arning|Aviso|ConvergenceWarning|Error', l)]
    resto = [p for p in d.iterdir() if p.name not in (f.name, "salida.txt")]
    print(f"{f.name:22s} rc={r.returncode} {dt:6.1f}s cifras={len(esp):3d} "
          f"faltan_laxo={falta_l} faltan_estricto={falta_e}")
    for a in avisos[:6]:
        print("      aviso/error:", a[:160])
    if resto:
        print("      deja archivos:", [p.name for p in resto])
    if r.returncode != 0:
        print("      cola:", " | ".join(salida.strip().splitlines()[-6:])[:600])
print(f"\nTOTAL cifras {tot}: laxo {ok_l}/{tot}, estricto {ok_e}/{tot}")
