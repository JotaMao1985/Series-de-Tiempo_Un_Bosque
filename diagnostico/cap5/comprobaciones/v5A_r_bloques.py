"""Verificador A, R5 cap. 5: extrae el bloque R de c5m1..c5m10 de ensamblado/cap5/, lo corre en un
proceso nuevo (Rscript --vanilla), en una carpeta vacia y sin red (proxies a 127.0.0.1:9), y compara
linea a linea con lo que hay bajo #>. Comprueba ademas que el HTML ensamblado lleva el mismo bloque."""
import html, os, re, subprocess, tempfile, pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[3]
SAL = pathlib.Path(__file__).parent / "v5A_r_bloques"
SAL.mkdir(exist_ok=True)
fuentes = "".join((RAIZ / "ensamblado/cap5" / f).read_text() for f in
                  ["templates_1_3.html", "templates_4_6.html", "templates_7_9.html", "templates_10_11.html"])
final = (RAIZ / "Htmls_Series/capitulo-5-sarima.html").read_text()
env = {k: v for k, v in os.environ.items() if "proxy" not in k.lower()}
env.update(http_proxy="http://127.0.0.1:9", https_proxy="http://127.0.0.1:9",
           HTTP_PROXY="http://127.0.0.1:9", HTTPS_PROXY="http://127.0.0.1:9")
norm = lambda s: [re.sub(r"\s+", " ", l).strip() for l in s.splitlines() if l.strip()]
total = 0
for i in range(1, 11):
    pat = rf'id="c5m{i}-sol".*?<pre><code class="language-r">(.*?)</code></pre>'
    m = re.search(pat, fuentes, re.S)
    mf = re.search(pat, final, re.S)
    igual_final = bool(mf) and mf.group(1) == m.group(1)
    bloque = html.unescape(m.group(1))
    codigo = "\n".join(l for l in bloque.splitlines() if not l.startswith("#>"))
    esperado = [l[2:] for l in bloque.splitlines() if l.startswith("#>")]
    d = tempfile.mkdtemp(prefix="v5A_")
    (pathlib.Path(d) / "b.R").write_text(codigo)
    r = subprocess.run(["Rscript", "--vanilla", "-e",
                        "source('b.R', echo=FALSE, print.eval=TRUE, max.deparse.length=Inf)"],
                       cwd=d, capture_output=True, text=True, env=env)
    (SAL / f"m{i}.R").write_text(codigo)
    (SAL / f"m{i}.out").write_text(r.stdout + ("\n--- stderr ---\n" + r.stderr if r.stderr else ""))
    restos = sorted(os.listdir(d))
    a, b = norm(r.stdout), norm("\n".join(x[1:] if x.startswith(" ") else x for x in esperado))
    ok = a == b
    total += ok
    print(f"c5m{i}: {'OK' if ok else 'DISCREPA'}  ({len(b)} lineas #>)  rc={r.returncode}  "
          f"HTML final igual: {igual_final}  stderr: {len(r.stderr.strip().splitlines())} lineas  carpeta: {restos}")
    if not ok:
        for x, y in zip(a + [''] * 50, b + [''] * 50):
            if x != y: print("   R  :", x); print("   HTML:", y)
            if not x and not y: break
print(f"{total} de 10 bloques identicos")
