# Verificador B, R5 del cap. 5: corre los bloques de R de las soluciones de E1-E3
# tal como los lee el estudiante (HTML ensamblado), cada uno en un proceso de R nuevo,
# en una carpeta vacía y con la red cortada por proxy, y compara la salida con sus «#>».
# Uso: python3 -I v5B_bloques_ej.py <capitulo-5-sarima.html>
import html as H
import os
import re
import subprocess
import sys
import tempfile

from bs4 import BeautifulSoup

src = open(sys.argv[1], encoding="utf-8").read()
soup = BeautifulSoup(src, "html.parser")
total_ok = total = 0
for ej in ("c5e1", "c5e2", "c5e3"):
    panel = soup.find(id=f"{ej}-sol")
    # get_text() de bs4 4.14 devuelve vacío dentro de <code>: se decodifica a mano
    code = H.unescape(re.sub(r"<[^>]+>", "", panel.find("code", class_="language-r").decode_contents()))
    lineas = code.split("\n")
    script = "\n".join(l for l in lineas if not l.startswith("#>"))
    esperado = [l[3:] if l.startswith("#> ") else l[2:] for l in lineas if l.startswith("#>")]
    with tempfile.TemporaryDirectory() as tmp:
        f = os.path.join(tmp, "b.R")
        open(f, "w", encoding="utf-8").write(script)
        env = dict(os.environ, http_proxy="http://127.0.0.1:9", https_proxy="http://127.0.0.1:9",
                   R_LIBS_USER=os.environ.get("R_LIBS_USER", ""), LANG="es_ES.UTF-8")
        # Rscript con echo para alinear: usamos source(echo = FALSE, print.eval = TRUE)
        r = subprocess.run(["Rscript", "--vanilla", "-e",
                            "options(width = 80, timeout = 2); suppressPackageStartupMessages("
                            "source('b.R', echo = FALSE, print.eval = TRUE, encoding = 'UTF-8'))"],
                           cwd=tmp, env=env, capture_output=True, text=True, timeout=900)
        quedan = sorted(os.listdir(tmp))
    salida = [l for l in r.stdout.split("\n") if l.strip() != ""]
    esp = [l for l in esperado if l.strip() != ""]
    print(f"===== {ej}: código de salida {r.returncode}; ficheros en la carpeta al terminar: {quedan}")
    if r.stderr.strip():
        err = [l for l in r.stderr.split("\n") if l.strip() and not l.startswith("Registered S3")
               and "masks" not in l and not l.startswith("──") and not l.startswith("✔")
               and not l.startswith("✖") and "conflicts" not in l.lower() and "Attaching" not in l]
        if err:
            print("  stderr:", *err[:12], sep="\n    ")
    n = max(len(salida), len(esp))
    ok = 0
    for i in range(n):
        a = salida[i].rstrip() if i < len(salida) else "<nada>"
        b = esp[i].rstrip() if i < len(esp) else "<nada>"
        if a == b:
            ok += 1
        else:
            print(f"  línea {i + 1}: R da    «{a}»\n           #> dice «{b}»")
    print(f"  {ok} de {n} líneas de salida coinciden")
    total_ok += ok
    total += n
print(f"TOTAL: {total_ok} de {total}")
