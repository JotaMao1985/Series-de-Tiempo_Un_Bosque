"""R1 del capítulo 6 (adaptado de diagnostico/cap5/comprobaciones/r1_bloques_python.py) · ejecuta
CADA bloque del capítulo ensamblado —los de R y los de Python— solo, en una carpeta temporal vacía,
como lo correría un estudiante que copia ese bloque: sin librerías antepuestas, sin silenciar avisos
y sin el archivo interno `salidas/datos_series.json`. Los bloques que leen la TRM corren dos veces:
sin el CSV en la carpeta (lo leen de la página del curso) y con él. Para cada bloque informa el código
de salida, los avisos (`Warning`/`ConvergenceWarning`…) y qué cifras de sus marcas `#>` —en línea
propia o al final de una línea de código— no aparecen en su salida.
Uso, desde la raíz del repo:
  MPLBACKEND=Agg python3 diagnostico/cap6/comprobaciones/r1_bloques.py \
      > diagnostico/cap6/comprobaciones/r1_bloques.out 2>&1
"""
import html, os, pathlib, re, shutil, subprocess, sys, tempfile

RAIZ = pathlib.Path(__file__).resolve().parents[3]
CAP = RAIZ / "Htmls_Series" / "capitulo-6-pronostico-evaluacion.html"
CSV = RAIZ / "Htmls_Series" / "datos" / "trm_mensual_2015-01_2026-06.csv"
src = CAP.read_text(encoding="utf-8")
pat = re.compile(r'<pre><code class="language-(r|python)">(.*?)</code></pre>', re.S)
num = re.compile(r'-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?')
bloques = []
for m in pat.finditer(src):
    linea = src[:m.start()].count("\n") + 1
    modulo = max((int(x) for x in re.findall(r'<template id="module-(\d+)">', src[:m.start()])), default=0)
    cuerpo = html.unescape(re.sub(r'</?[a-zA-Z][^>]*>', '', m.group(2)))
    bloques.append((m.group(1), linea, modulo, cuerpo))
print(f"{sum(b[0] == 'r' for b in bloques)} bloques de R y {sum(b[0] == 'python' for b in bloques)} "
      f"de Python en {CAP.name}\n")

env = dict(os.environ, MPLBACKEND="Agg")
env.pop("PYTHONWARNINGS", None)


def corre(lang, cuerpo, carpeta):
    nombre = "b.R" if lang == "r" else "b.py"
    (carpeta / nombre).write_text(cuerpo, encoding="utf-8")
    cmd = ["Rscript", "--vanilla", nombre] if lang == "r" else [sys.executable, nombre]
    p = subprocess.run(cmd, cwd=carpeta, capture_output=True, text=True, env=env, timeout=1800)
    return p.returncode, p.stdout, p.stderr


def marcas(cuerpo):
    for l in cuerpo.splitlines():
        i = l.find("#>")
        if i >= 0:
            yield l, l[i + 2:]


resumen = []
for lang, linea, modulo, cuerpo in bloques:
    variantes = [("", False)]
    if "trm_mensual" in cuerpo:
        variantes = [(" · TRM desde la página del curso", False), (" · TRM desde la carpeta de trabajo", True)]
    for rotulo, con_csv in variantes:
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            if con_csv:
                shutil.copy(CSV, t / CSV.name)
            rc, out, err = corre(lang, cuerpo, t)
        salida = out + "\n" + err
        print(f"===== Módulo {modulo} · {lang} · línea {linea}{rotulo} · código de salida {rc} =====")
        if rc != 0:
            print("STDERR:", err[-1500:])
        if lang == "python":
            avisos = sorted(set(re.findall(r"(\w+Warning): ([^\n]{0,90})", err)))
        else:
            avisos = sorted(set(l.strip()[:110] for l in err.splitlines()
                                if "Warning" in l or "warning" in l or "aviso" in l.lower()))
            avisos += sorted(set(l.strip()[:110] for l in out.splitlines() if l.startswith("Warning")))
        print(f"--- avisos: {avisos if avisos else 'ninguno'}")
        vistos = set(num.findall(salida))
        faltan = [(tok, l.strip()[:100]) for l, resto in marcas(cuerpo) for tok in num.findall(resto)
                  if tok not in vistos and tok not in salida]
        total = sum(len(num.findall(resto)) for _, resto in marcas(cuerpo))
        print(f"--- cifras de las marcas #>: {total - len(faltan)} de {total} en la salida")
        for tok, l in faltan:
            print(f"      {tok:>12}  <- {l}")
        conv = [a for a in avisos if "Convergence" in str(a)]
        resumen.append((modulo, lang, linea, rotulo, rc, len(conv), total - len(faltan), total))
        print()

print("===== Resumen =====")
for modulo, lang, linea, rotulo, rc, nconv, ok, total in resumen:
    print(f"M{modulo:<2} {lang:6s} l. {linea:<5}{rotulo:38s} código {rc}  ConvergenceWarning {nconv}  cifras {ok}/{total}")
print(f"bloques con código ≠ 0: {sum(r[4] != 0 for r in resumen)} | con ConvergenceWarning: "
      f"{sum(r[5] > 0 for r in resumen)} | cifras: {sum(r[6] for r in resumen)}/{sum(r[7] for r in resumen)}")
