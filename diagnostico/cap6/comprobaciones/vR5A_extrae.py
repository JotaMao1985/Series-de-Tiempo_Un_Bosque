"""Verificador A, R5 cap. 6: extrae de ensamblado/cap6/ los diez «Para practicar» c6m1..c6m10 (enunciado,
pista, solucion, bloque R y bloque Python) a texto legible en vR5A_extrae/, con la linea de la fuente.
Comprueba ademas que el HTML ensamblado lleva los mismos bloques de codigo."""
import html, re, pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[3]
SAL = pathlib.Path(__file__).parent / "vR5A_extrae"
SAL.mkdir(exist_ok=True)
ARCH = ["templates_1_3.html", "templates_4_6.html", "templates_7_9.html", "templates_10_12.html"]
final = (RAIZ / "Htmls_Series/capitulo-6-pronostico-evaluacion.html").read_text()


def texto(s):
    s = re.sub(r"<pre><code[^>]*>.*?</code></pre>", "[BLOQUE]", s, flags=re.S)
    s = re.sub(r"<(br|/p|/li|/h4|/ol)[^>]*>", "\n", s)
    s = re.sub(r"<li[^>]*>", "  - ", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return "\n".join(re.sub(r"[ \t]+", " ", l).strip() for l in s.splitlines() if l.strip())


for i in range(1, 11):
    for a in ARCH:
        src = (RAIZ / "ensamblado/cap6" / a).read_text()
        k = src.find(f'aria-controls="c6m{i}-pista"')
        if k >= 0:
            break
    ini = src.rfind('<div class="exercise">', 0, k)
    # el bloque termina en el cierre del .exercise: buscar el siguiente '<div class="exercise">' o template
    ind = src[src.rfind("\n", 0, ini) + 1:ini]  # sangria del .exercise
    fin = src.find("\n" + ind + "</div>", src.find(f'id="c6m{i}-sol"')) + len(ind) + 7
    bloque = src[ini:fin]
    linea = src.count("\n", 0, ini) + 1
    rs = re.findall(r'<code class="language-r">(.*?)</code></pre>', bloque, re.S)
    ps = re.findall(r'<code class="language-python">(.*?)</code></pre>', bloque, re.S)
    en_final = all(c in final for c in rs + ps)
    out = [f"### c6m{i} · {a} línea {linea} · {len(rs)} R, {len(ps)} Python · bloques en el HTML final: {en_final}",
           texto(bloque)]
    for j, c in enumerate(rs):
        (SAL / f"m{i}_{j}.R").write_text(html.unescape(c))
        out.append(f"--- R {j} ---\n" + html.unescape(c))
    for j, c in enumerate(ps):
        (SAL / f"m{i}_{j}.py").write_text(html.unescape(c))
        out.append(f"--- Python {j} ---\n" + html.unescape(c))
    (SAL / f"m{i}.txt").write_text("\n".join(out) + "\n")
    print(out[0])
