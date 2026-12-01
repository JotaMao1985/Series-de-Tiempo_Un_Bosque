# Verificador B · R5 del cap. 5 · frases marcadas (data-afirma) y <cite> del capítulo ensamblado:
# HEAD frente al árbol de trabajo. ¿Qué ids desaparecen, cuáles aparecen, cuáles cambian de texto
# y cuáles cambian de vecindario? Y, para los ids retirados, ¿sigue su frase en la prosa sin marca?
# Uso: python3 -I v5B_afirma.py   (desde la raíz del repo)
import hashlib
import re
import subprocess
import sys

from bs4 import BeautifulSoup

RUTA = "Htmls_Series/capitulo-5-sarima.html"
antes = subprocess.run(["git", "show", "HEAD:" + RUTA], capture_output=True, text=True, check=True).stdout
ahora = open(RUTA, encoding="utf-8").read()


def norma(t):
    return re.sub(r"\s+", " ", t).strip()


def texto(tag):
    # get_text() de bs4 4.14 pierde el texto dentro de <code>: se quitan etiquetas a mano
    import html as H
    return norma(H.unescape(re.sub(r"<[^>]+>", "", tag.decode_contents())))


def marcas(src):
    s = BeautifulSoup(src, "html.parser")
    a = {}
    for t in s.select("[data-afirma]"):
        a.setdefault(t["data-afirma"], []).append(texto(t))
    c = [(x.get("data-ref"), x.get("data-loc"), texto(x)) for x in s.select("cite.cita")]
    return a, c, s


A0, C0, S0 = marcas(antes)
A1, C1, S1 = marcas(ahora)
print(f"ids: HEAD {len(A0)} · ahora {len(A1)} · apariciones HEAD {sum(map(len, A0.values()))} · ahora {sum(map(len, A1.values()))}")
print("desaparecen:", sorted(set(A0) - set(A1)))
print("aparecen:", sorted(set(A1) - set(A0)))
cambian = [i for i in set(A0) & set(A1) if A0[i] != A1[i]]
print("cambian de texto:", sorted(cambian))
for i in sorted(cambian):
    print(f"  {i}\n    HEAD : {A0[i]}\n    ahora: {A1[i]}")
print(f"<cite>: HEAD {len(C0)} · ahora {len(C1)}")
from collections import Counter
d0, d1 = Counter(C0), Counter(C1)
print("  <cite> que se van:", sorted((d0 - d1).items()))
print("  <cite> que llegan:", sorted((d1 - d0).items()))

# Frases retiradas: texto de HEAD de cada id que ya no está, y si sigue (sin marca) en la prosa de ahora
prosa = norma(texto(S1.body))
print("\nFrases retiradas: ¿siguen en la página?")
for i in sorted(set(A0) - set(A1)):
    for t in A0[i]:
        sin_cita = norma(re.sub(r"\([^()]*\d{4}[^()]*\)", "", t))
        trozos = [x for x in re.split(r"[.:;,—]", sin_cita) if len(x.split()) >= 5]
        sigue = [x.strip() for x in trozos if x.strip() in prosa]
        print(f"  {i}: «{t[:150]}»")
        print(f"     fragmentos de ≥5 palabras que siguen en la página: {sigue if sigue else 'ninguno'}")

# Vecindario: ¿qué ids cambian de módulo o de contenedor (ejercicio, pista, solución)?
def contenedor(s, i):
    t = s.select_one(f'[data-afirma="{i}"]')
    p = t.find_parent(class_=re.compile("ejercicio-panel|ejercicio-enunciado|quiz|note|warning"))
    sec = t.find_parent("template") or t.find_parent(id=re.compile("^modulo|^m\\d+"))
    return (p.get("id") if p and p.get("id") else (p.get("class") if p else None))
print("\nids de M11 que siguen (contenedor HEAD → ahora):")
for i in sorted(x for x in set(A0) & set(A1) if x.startswith("c5-m11-")):
    c0, c1 = contenedor(S0, i), contenedor(S1, i)
    if c0 != c1:
        print(f"  {i}: {c0} → {c1}")
print("\nhuella sha256 del texto marcado de los tocados:")
for i in ["c5-m11-41", "c5-m11-46", "c5-m11-92", "c5-m11-93", "c5-m11-94"]:
    for t in A1.get(i, []):
        print(f"  {i}: {hashlib.sha256(t.encode()).hexdigest()[:16]} · «{t}»")
