#!/usr/bin/env python3
"""Ejecuta los bloques de código del capítulo 6 y contrasta cada cifra anunciada.

El material del curso ha acumulado ya cuatro auditorías en las que la mayor
fuente de errores han sido los comentarios `#>` de los bloques: son plausibles,
nadie los ejecuta, y acaban publicados. Esta herramienta los ejecuta.

Qué hace:
  1. Extrae los bloques `language-r` y `language-python` de las plantillas de
     `ensamblado/cap6/` (o del HTML ya ensamblado, con --html) en orden.
  2. Los ejecuta ENCADENADOS —todos los de R en una sesión, todos los de Python
     en otra—, porque así los ejecutaría un estudiante que sigue el capítulo de
     arriba abajo: si un bloque usa un objeto que nunca se definió, se ve aquí.
     Corren en una carpeta temporal VACÍA (no en `precalculo/`, donde hay datos
     que el estudiante no tiene), R con `--vanilla` y sin ninguna librería
     precargada, Python con `-I`.
  3. Cada marca `#>` —en su propia línea o al final de una línea de código, como
     `print(x)   #> 1.23`— se contrasta con la salida real de ESE bloque, por
     fichas completas y en orden: la secuencia de números (y de `TRUE`/`FALSE`,
     `True`/`False`) de la marca tiene que aparecer seguida en la secuencia de la
     salida. Un número anunciado con d decimales casa con uno de la salida que,
     redondeado a d decimales, da lo mismo; `59.9` ya no pasa por `659.9`, ni `12`
     por un `12` de otra línea. Se ignoran los índices de R (`[1]`, `[,2]`), lo
     que sigue a `<-` en la marca, y —solo si la marca entera no casa— lo que
     sigue a un hueco de tres o más espacios antes de texto (es comentario de
     quien escribió el bloque: «#> 0.0713     ya no rechaza con d = 1»).
  4. Python corre con todos los avisos silenciados SALVO `ConvergenceWarning`,
     que se imprime en la salida de su bloque y cuenta como fallo.
  5. Los datos: los bloques que leen un archivo del curso (la TRM mensual) lo
     buscan primero en la carpeta de trabajo y, si no está, lo bajan de la página
     publicada. Por defecto la carpeta temporal recibe la copia del repositorio
     (`Htmls_Series/datos/`), como la tendría un estudiante que descargó el
     archivo, y el verificador corre sin red. Con `--red` la carpeta queda vacía
     y los bloques leen la copia publicada: así se comprueba también ese camino.
     Lo mismo con las series que Python baja con `statsmodels.datasets.get_rdataset`
     (del repositorio Rdatasets en GitHub): sin `--red`, la sesión de Python las lee
     de la copia fija de `precalculo/datos_verificador/rdatasets/`; con `--red`, de
     GitHub, y al final se avisa si GitHub ya no da lo mismo que la copia. La copia
     se rehace con `--actualiza-copia`, que recorre los bloques de los seis
     capítulos (y las plantillas de `ensamblado/cap6/`) y baja lo que piden.
     Y lo mismo con los bloques del cap. 2 que bajan la TRM al día de la API de
     datos.gov.co: sin `--red`, el código que se ejecuta (no el del capítulo) apunta
     a un servidor local que entrega la copia de `datos_verificador/web/`.

Historia: hasta la R1 del capítulo 6 solo leía las marcas de línea propia (por las
otras se coló una cifra falsa), buscaba cada número como subcadena de la salida,
silenciaba los avisos de convergencia, precargaba `tseries` y `jsonlite` y corría
desde `precalculo/`. Entre la R1 del capítulo 6 y el 2026-12-08 la carpeta temporal
iba siempre vacía, de modo que sin red fallaban los bloques de la TRM.

Uso:  python3 verifica_bloques_cap6.py [--html ruta.html] [--red]
      python3 verifica_bloques_cap6.py --actualiza-copia     # necesita red
"""

import argparse
import html as html_mod
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
FUENTES = RAIZ / "ensamblado" / "cap6"
DATOS = RAIZ / "Htmls_Series" / "datos"     # los archivos que el curso publica

# Un nombre de archivo de datos entre comillas dentro de un bloque
ARCHIVO_RE = re.compile(r'["\']([\w.-]+\.csv)["\']')
# Copia fija de lo que baja `get_rdataset`, con la estructura de rutas de Rdatasets
COPIA_RD = AQUI / "datos_verificador" / "rdatasets"
URL_RD = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/"
# Sitios que algún bloque consulta directamente: sin --red, un servidor local entrega
# la copia de `datos_verificador/web/<sitio>/` (sin mirar la consulta tras el `?`)
COPIA_WEB = AQUI / "datos_verificador" / "web"
SITIOS = {
    "https://www.datos.gov.co": {
        # La consulta exacta que hacen los bloques del cap. 2 (Módulo 6)
        "resource/32sa-8pi3.json": (
            "https://www.datos.gov.co/resource/32sa-8pi3.json"
            "?$select=vigenciadesde,valor"
            "&$where=vigenciadesde%20%3E=%20%272015-01-01T00:00:00.000%27"
            "&$order=vigenciadesde&$limit=20000"),
    },
}
RDATASET_RE = re.compile(
    r'get_rdataset\(\s*["\']([\w.]+)["\'](?:\s*,\s*["\']([\w.]+)["\'])?')

SEP = "###BLOQUE-%d###"
BLOQUE_RE = re.compile(
    r'<pre><code class="language-(r|python)">(.*?)</code></pre>', re.S)
# Números con signo, decimales y notación científica (`1e-13` incluido), y los
# lógicos de R y de Python.
FICHA_RE = re.compile(r'-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?|\b(?:TRUE|FALSE|True|False)\b')
# Índices con que R numera vectores y matrices: dependen del ancho de la consola
INDICE_RE = re.compile(r'\[\s*\d*\s*,?\s*\d*\s*\]')
AVISO_CONV = "ConvergenceWarning"
# Dentro de una marca, un hueco de 3+ espacios seguido de algo que no es un número
# puede abrir el comentario de quien escribió el bloque («#> 0.0713   ya no rechaza
# con d = 1»). Solo se recorta ahí si la marca entera no casa con la salida.
HUECO_RE = re.compile(r"\s{3,}(?=[^\s\d+\-.\[])")


def extrae(textos):
    bloques = []
    for nombre, texto in textos:
        for lang, cuerpo in BLOQUE_RE.findall(texto):
            bloques.append({
                "archivo": nombre,
                "lang": lang,
                "codigo": html_mod.unescape(cuerpo),
            })
    return bloques


def fichas(texto):
    return FICHA_RE.findall(INDICE_RE.sub(" ", texto))


def marcas(codigo):
    """(línea, fichas) de cada marca `#>` del bloque.

    Una marca puede ocupar la línea entera (`#> [1] 6`) o ir tras el código, en
    la misma línea (`round(Q, 4)   #> [1] 1.2559`). En los dos casos cuenta lo que
    sigue a la PRIMERA marca de la línea, hasta un `<-` (comentario).
    """
    fuera = []
    for linea in codigo.splitlines():
        posiciones = [i for i in (linea.find("#>"), linea.find("#&gt;")) if i >= 0]
        if not posiciones:
            continue
        i = min(posiciones)
        marca = "#>" if linea.startswith("#>", i) else "#&gt;"
        resto = linea[i + len(marca):]
        resto = re.split(r"<-|&lt;-|←", resto)[0]
        if fichas(resto):
            fuera.append((linea.strip(), resto))
    return fuera


def comprueba_marca(texto, reales):
    """(¿casa?, fichas contrastadas, fichas de la marca entera).

    Primero la marca entera; si no casa, lo que queda antes de cada hueco que abre
    un comentario, del más largo al más corto. Si solo quedaba comentario, la marca
    no tiene nada que contrastar (cuenta como casada con 0 fichas)."""
    todas = fichas(texto)
    candidatos = [texto] + [texto[:m.start()] for m in reversed(list(HUECO_RE.finditer(texto)))]
    for c in candidatos:
        f = fichas(c)
        if not f:
            return True, 0, len(todas)
        if aparece(f, reales):
            return True, len(f), len(todas)
    return False, 0, len(todas)


def casa(esperada, real):
    """¿La ficha real, redondeada como la anunciada, da la anunciada?"""
    if esperada[0].isalpha() or real[0].isalpha():
        return esperada.lower() == real.lower()
    try:
        fe, fr = float(esperada), float(real)
    except ValueError:
        return esperada == real
    if "e" in esperada.lower() or "e" in real.lower():
        return abs(fr - fe) <= 1e-6 * max(abs(fe), 1e-300) or fr == fe
    dec = len(esperada.split(".")[1]) if "." in esperada else 0
    return abs(fr - fe) <= 0.5 * 10 ** (-dec) + 1e-9 * max(1.0, abs(fe))


def aparece(esperadas, reales):
    n = len(esperadas)
    for k in range(len(reales) - n + 1):
        if all(casa(esperadas[j], reales[k + j]) for j in range(n)):
            return True
    return False


def datos_del_curso(bloques):
    """Los archivos de `Htmls_Series/datos/` que nombra algún bloque."""
    nombres = set()
    for b in bloques:
        nombres.update(ARCHIVO_RE.findall(b["codigo"]))
    return sorted(DATOS / n for n in nombres if (DATOS / n).is_file())


def rdatasets(bloques):
    """(paquete, serie) de cada `get_rdataset` de los bloques."""
    pares = set()
    for b in bloques:
        for nombre, paquete in RDATASET_RE.findall(b["codigo"]):
            pares.add((paquete or "datasets", nombre))
    return sorted(pares)


def rutas_rd(paquete, nombre):
    """Las dos rutas, relativas a Rdatasets, que `get_rdataset` lee de una serie."""
    return [f"csv/{paquete}/{nombre}.csv", f"doc/{paquete}/rst/{nombre}.rst"]


def faltan_en_copia(pares):
    return [r for p, n in pares for r in rutas_rd(p, n) if not (COPIA_RD / r).is_file()] + \
        ([] if (COPIA_RD / "datasets.csv").is_file() else ["datasets.csv"])


def baja(ruta):
    import urllib.request
    pet = urllib.request.Request(URL_RD + ruta, headers={"User-Agent": "verifica-bloques"})
    with urllib.request.urlopen(pet, timeout=30) as r:
        return r.read()


def actualiza_copia():
    """Baja a la copia fija las series que piden los bloques de todos los capítulos."""
    textos = [p.read_text(encoding="utf-8")
              for p in sorted((RAIZ / "Htmls_Series").glob("capitulo-*.html"))
              + sorted(FUENTES.glob("templates_*.html"))]
    pares = rdatasets(extrae([("", t) for t in textos]))
    for p, n in pares:
        for r in rutas_rd(p, n):
            destino = COPIA_RD / r
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_bytes(baja(r))
    # El índice entero pesa megas: se guardan su cabecera y las filas de estas series
    import csv, io
    filas = list(csv.reader(io.StringIO(baja("datasets.csv").decode("utf-8"))))
    cab = filas[0]
    ip, ii = cab.index("Package"), cab.index("Item")
    quedan = [f for f in filas[1:] if (f[ip], f[ii]) in set(pares)]
    sal = io.StringIO()
    csv.writer(sal, lineterminator="\n").writerows([cab] + quedan)
    (COPIA_RD / "datasets.csv").write_text(sal.getvalue(), encoding="utf-8")
    import urllib.request
    for base, archivos in SITIOS.items():
        for ruta, url in archivos.items():
            destino = carpeta_sitio(base) / ruta
            destino.parent.mkdir(parents=True, exist_ok=True)
            pet = urllib.request.Request(url, headers={"User-Agent": "verifica-bloques"})
            with urllib.request.urlopen(pet, timeout=60) as r:
                destino.write_bytes(r.read())
            print(f"Copia de {base}/{ruta} al día")
    print(f"Copia fija al día: {len(pares)} series en {COPIA_RD.relative_to(RAIZ)}")
    for p, n in pares:
        print(f"  {p}/{n}")
    return 0


def sitios_usados(bloques):
    return [b for b in SITIOS if any(b in x["codigo"] for x in bloques)]


def carpeta_sitio(base):
    return COPIA_WEB / base.split("://", 1)[1]


def sirve_copias(sitios):
    """Un servidor local por sitio; devuelve {sitio: url local} y los servidores."""
    import functools, http.server, threading

    class Callado(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    urls, servidores = {}, []
    for base in sitios:
        manejador = functools.partial(Callado, directory=str(carpeta_sitio(base)))
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manejador)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        urls[base] = f"http://127.0.0.1:{srv.server_address[1]}"
        servidores.append(srv)
    return urls, servidores


def deriva_de_la_copia(pares):
    """Con red: las rutas cuya versión en GitHub ya no es la de la copia fija."""
    distintas = []
    for p, n in pares:
        for r in rutas_rd(p, n)[:1]:          # los datos; la documentación no cambia cifras
            if (COPIA_RD / r).is_file() and baja(r) != (COPIA_RD / r).read_bytes():
                distintas.append(r)
    return distintas


def cabecera_sin_red():
    """Python: `get_rdataset` lee la copia fija y cualquier otra descarga falla."""
    return f"""
try:
    import statsmodels.datasets.utils as _sm_utils
    def _copia_fija(url, cache, _base={URL_RD!r}, _copia={str(COPIA_RD)!r}):
        import os
        if not url.startswith(_base):
            raise OSError("sin red en el verificador: " + url)
        with open(os.path.join(_copia, url[len(_base):]), "rb") as f:
            return f.read(), False
    _sm_utils._urlopen_cached = _copia_fija
except ImportError:
    pass"""


def limpia(codigo):
    """El código sin sus líneas `#>`, que es lo que de verdad se ejecuta."""
    return "\n".join(l for l in codigo.splitlines() if not l.strip().startswith("#>"))


def corre(bloques, lang, cabecera, comando, sufijo, sep_fmt, carpeta, sustituye=None):
    idx = [i for i, b in enumerate(bloques) if b["lang"] == lang]
    if not idx:
        return {}
    partes = [cabecera]
    for k, i in enumerate(idx):
        partes.append(sep_fmt % k)
        codigo = limpia(bloques[i]["codigo"])
        for antes, despues in (sustituye or {}).items():
            codigo = codigo.replace(antes, despues)
        partes.append(codigo)
    ruta = carpeta / f"bloques{sufijo}"
    ruta.write_text("\n\n".join(partes), encoding="utf-8")

    # stderr junto a stdout, para que avisos y mensajes caigan en su bloque
    # El servidor local de las copias no pasa por ningún proxy
    entorno = dict(os.environ)
    for k in ("no_proxy", "NO_PROXY"):
        entorno[k] = ",".join(x for x in (entorno.get(k, ""), "127.0.0.1", "localhost") if x)
    res = subprocess.run(comando + [ruta.name], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, cwd=str(carpeta), timeout=1800, env=entorno)
    salida = res.stdout
    trozos = {}
    partes_salida = re.split(r"###BLOQUE-(\d+)###", salida)
    # partes_salida = [preludio, '0', texto0, '1', texto1, ...]
    for j in range(1, len(partes_salida) - 1, 2):
        trozos[idx[int(partes_salida[j])]] = partes_salida[j + 1]
    return {"trozos": trozos, "codigo_salida": res.returncode, "todo": salida}


CABECERA_PY = """import warnings
warnings.filterwarnings('ignore')
try:
    from statsmodels.tools.sm_exceptions import ConvergenceWarning
    warnings.simplefilter('always', ConvergenceWarning)
except Exception:
    pass
def _muestra_aviso(m, c, f, l, file=None, line=None):
    print(f"{c.__name__}: {m}")
warnings.showwarning = _muestra_aviso"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", default=None,
                    help="HTML ensamblado; por defecto, las plantillas de cap6/")
    ap.add_argument("--red", action="store_true",
                    help="no usa copias: los bloques bajan los datos de la página del curso y de GitHub")
    ap.add_argument("--actualiza-copia", action="store_true",
                    help="baja de nuevo la copia fija de las series de Rdatasets y termina")
    args = ap.parse_args()
    if args.actualiza_copia:
        return actualiza_copia()

    if args.html:
        textos = [(Path(args.html).name, Path(args.html).read_text(encoding="utf-8"))]
    else:
        rutas = sorted(FUENTES.glob("templates_*.html"),
                       key=lambda p: int(re.search(r"_(\d+)_", p.name).group(1)))
        if not rutas:
            raise SystemExit(f"ABORTA: no hay plantillas en {FUENTES}")
        textos = [(p.name, p.read_text(encoding="utf-8")) for p in rutas]

    bloques = extrae(textos)
    print(f"Bloques encontrados: {sum(b['lang'] == 'r' for b in bloques)} de R, "
          f"{sum(b['lang'] == 'python' for b in bloques)} de Python\n")

    archivos = datos_del_curso(bloques)
    pares = rdatasets(bloques)
    if args.red:
        print("Datos: ninguna copia; los bloques leen la página del curso y GitHub (--red)\n")
        cabecera_py = CABECERA_PY
    else:
        sitios = sitios_usados(bloques)
        faltan = faltan_en_copia(pares) + [
            f"{base}/{r}" for base in sitios for r in SITIOS[base]
            if not (carpeta_sitio(base) / r).is_file()]
        if faltan:
            print("ABORTA: la copia fija no tiene " + ", ".join(faltan)
                  + ".\n  Con red: python3 precalculo/verifica_bloques_cap6.py --actualiza-copia")
            return 1
        print("Datos del curso copiados a la carpeta de trabajo: "
              + (", ".join(a.name for a in archivos) or "ninguno"))
        print(f"Series de Rdatasets servidas desde la copia fija: {len(pares)}")
        print("Sitios servidos desde la copia fija: " + (", ".join(sitios) or "ninguno") + "\n")
        cabecera_py = CABECERA_PY + cabecera_sin_red()
    sustituye, servidores = sirve_copias([] if args.red else sitios)

    resultados = {}
    with tempfile.TemporaryDirectory(prefix="verifica_bloques_") as t:
        carpeta = Path(t)      # vacía salvo los datos: R primero (puede escribir lo que lea Python)
        if not args.red:
            for a in archivos:
                shutil.copyfile(a, carpeta / a.name)
        resultados["r"] = corre(
            bloques, "r",
            'options(warn = 1)\n'
            # Los gráficos van a un dispositivo nulo: sin él, Rscript escribe Rplots.pdf y,
            # si no puede, la sesión termina con «write failed» y código 1.
            'options(device = function(...) grDevices::pdf(NULL))',
            ["Rscript", "--vanilla"], ".R", 'cat("\\n' + SEP + '\\n")', carpeta, sustituye)
        resultados["python"] = corre(
            bloques, "python", cabecera_py,
            ["python3", "-I", "-u"], ".py", 'print("\\n' + SEP + '\\n")', carpeta, sustituye)
    for srv in servidores:
        srv.shutdown()

    total_ok = total = lineas_ok = lineas = avisos_conv = 0
    fallos = []
    for i, b in enumerate(bloques):
        r = resultados[b["lang"]]
        if not r:
            continue
        salida = r["trozos"].get(i, "")
        reales = fichas(salida)
        faltan = []
        for linea, texto in marcas(b["codigo"]):
            ok, n_ok, n_todas = comprueba_marca(texto, reales)
            lineas += 1
            if ok:
                total += n_ok; total_ok += n_ok; lineas_ok += 1
            else:
                total += n_todas
                faltan.append(linea)
        conv = salida.count(AVISO_CONV)
        avisos_conv += conv
        if faltan or conv:
            fallos.append((i, b, faltan, conv, salida))

    for i, b, faltan, conv, salida in fallos:
        primera = next((l for l in b["codigo"].splitlines() if l.strip()), "")
        print(f"--- bloque #{i} ({b['lang']}, {b['archivo']}) ---")
        print(f"    empieza por: {primera.strip()[:78]}")
        if conv:
            print(f"    {conv} aviso(s) {AVISO_CONV}")
        for l in faltan:
            print(f"    NO aparece en la salida: {l[:110]}")
        print("    salida real:")
        for l in salida.strip().splitlines()[:22]:
            print("      " + l)
        print()

    for lang in ("r", "python"):
        r = resultados[lang]
        if r and r["codigo_salida"] != 0:
            print(f"!! la sesión de {lang} terminó con código {r['codigo_salida']}")
            print("\n".join(r["todo"].strip().splitlines()[-25:]))

    print(f"\n=== {total_ok} de {total} cifras anunciadas aparecen en la salida real "
          f"({lineas_ok} de {lineas} marcas #>; {avisos_conv} avisos {AVISO_CONV}; "
          f"{len(fallos)} bloques con discrepancias) ===")
    # Una sesión que termina con error falla aunque cuadren las cifras: un bloque que fallara
    # después de su última línea `#>` pasaría inadvertido.
    sesiones_ok = all(not r or r["codigo_salida"] == 0 for r in resultados.values())
    if args.red:
        distintas = deriva_de_la_copia(pares)
        if distintas:
            print("AVISO: GitHub ya no da lo mismo que la copia fija en " + ", ".join(distintas)
                  + ".\n  Si las cifras de arriba cuadran, rehacer la copia con --actualiza-copia.")
        else:
            print(f"La copia fija coincide con GitHub en las {len(pares)} series.")
    return 0 if total_ok == total and avisos_conv == 0 and sesiones_ok else 1


if __name__ == "__main__":
    sys.exit(main())
