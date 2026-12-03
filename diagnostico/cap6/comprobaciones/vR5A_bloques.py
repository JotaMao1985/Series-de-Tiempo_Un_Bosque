"""Verificador A, R5 cap. 6: corre los bloques R y Python de c6m1..c6m10 tal como los copiaria el
estudiante (extraidos por vR5A_extrae.py de ensamblado/cap6/, ya comprobados iguales en el HTML final).
Cada bloque, solo, en una carpeta temporal vacia y un proceso nuevo: R con `Rscript --vanilla` y sin red
(proxies a 127.0.0.1:9); Python con `python3 -I` (con red: get_rdataset() descarga de Rdatasets, como le
pasaria al estudiante). Compara linea a linea la salida con lo que hay bajo #>."""
import os, re, subprocess, tempfile, pathlib, sys
AQUI = pathlib.Path(__file__).parent
ENT = AQUI / "vR5A_extrae"
SAL = AQUI / "vR5A_bloques"
SAL.mkdir(exist_ok=True)
sinred = {k: v for k, v in os.environ.items() if "proxy" not in k.lower()}
sinred.update(http_proxy="http://127.0.0.1:9", https_proxy="http://127.0.0.1:9",
              HTTP_PROXY="http://127.0.0.1:9", HTTPS_PROXY="http://127.0.0.1:9")
norm = lambda s: [re.sub(r"\s+", " ", l).strip() for l in s.splitlines() if l.strip()]
PY = os.environ.get("VR5A_PY", "python3")
langs = sys.argv[1:] or ["R", "py"]
tot = {"R": 0, "py": 0}
for i in range(1, 11):
    for lang in langs:
        f = ENT / f"m{i}_0.{lang}"
        bloque = f.read_text()
        codigo = "\n".join(l for l in bloque.splitlines() if not l.startswith("#>"))
        esperado = [l[3:] if l.startswith("#> ") else l[2:] for l in bloque.splitlines() if l.startswith("#>")]
        d = tempfile.mkdtemp(prefix="vR5A_")
        if lang == "R":
            (pathlib.Path(d) / "b.R").write_text(codigo)
            cmd = ["Rscript", "--vanilla", "-e",
                   "source('b.R', echo=FALSE, print.eval=TRUE, max.deparse.length=Inf)"]
            env = sinred
        else:
            (pathlib.Path(d) / "b.py").write_text(codigo)
            cmd = [PY, "-I", "b.py"]
            env = dict(os.environ)
        r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, env=env, timeout=1800)
        (SAL / f"m{i}.{lang}.out").write_text(r.stdout + ("\n--- stderr ---\n" + r.stderr if r.stderr else ""))
        restos = sorted(x for x in os.listdir(d) if x not in ("b.R", "b.py"))
        a, b = norm(r.stdout), norm("\n".join(esperado))
        ok = a == b and r.returncode == 0
        tot[lang] += ok
        print(f"c6m{i} {lang:2s}: {'OK' if ok else 'DISCREPA'} ({len(b)} lineas #>) rc={r.returncode} "
              f"stderr={len(r.stderr.strip().splitlines())} lineas, archivos nuevos: {restos}", flush=True)
        if not ok:
            for x, y in zip(a + [''] * 80, b + [''] * 80):
                if x != y:
                    print("    sale :", x); print("    #>   :", y)
                if not x and not y:
                    break
print({k: f"{v} de 10" for k, v in tot.items() if k in langs})
