#!/usr/bin/env python3
"""vB · Casos fabricados para el verificador de bloques del cap. 6.
Copia el HTML ensamblado a una carpeta temporal, altera UNA cifra por caso y corre
`precalculo/verifica_bloques_cap6.py --html <copia>` (y la versión de HEAD del verificador
en los casos en línea, para ver qué cambió). Casos:
  A  marca en línea:  `#> maximo : 16091.6483` -> 16091.6493         (debe detectarse)
  B  línea `#>`:      `Deriva ... 115.7035`     -> 115.7085 (1.ª vez) (debe detectarse)
  C  marca en línea, cifra falsa que es subcadena de la real:
                      `#> [1] 659.9` -> `#> [1] 59.9`                   (¿se detecta?)
  D  línea `#>`, entero falso presente en otra parte de la salida:
                      `#> origenes: 61 | ...` -> `origenes: 12`          (¿se detecta?)
Uso: python3 -I vB_fabrica.py <raiz_repo> <carpeta_tmp>"""
import subprocess, sys, re
from pathlib import Path
raiz, tmp = Path(sys.argv[1]), Path(sys.argv[2]); tmp.mkdir(parents=True, exist_ok=True)
H = (raiz / "Htmls_Series/capitulo-6-pronostico-evaluacion.html").read_text(encoding="utf-8")
cab = subprocess.run(["git", "-C", str(raiz), "show", "HEAD:precalculo/verifica_bloques_cap6.py"],
                     capture_output=True, text=True, check=True).stdout
ver_head = tmp / "verifica_bloques_cap6_HEAD.py"; ver_head.write_text(cab)
casos = {
 "A": ("#&gt; maximo : 16091.6483", "#&gt; maximo : 16091.6493"),
 "B": ("Deriva            RMSE 115.7035", "Deriva            RMSE 115.7085"),
 "C": ("#&gt; [1] 659.9", "#&gt; [1] 59.9"),
 "D": ("#&gt; origenes: 61 | errores: 732", "#&gt; origenes: 12 | errores: 732"),
 # E: la marca dice que NO convergió (texto, no cifra): ¿lo ve el verificador?
 "E": ("#&gt; convergio: True | coef: [-0.4018 -0.5569]", "#&gt; convergio: False | coef: [-0.4018 -0.5569]"),
 # F: el bloque deja de converger de verdad (optimizador por defecto, 5 iteraciones) y la
 #    marca sigue igual: ¿lo ve el verificador? (las cifras cambian o no)
 "F": ('seasonal_order=(0, 1, 1, 12)).fit(disp=False, method="nm", maxiter=2000)',
       'seasonal_order=(0, 1, 1, 12)).fit(disp=False, maxiter=5)'),
  # G: el último bloque de R termina con un error DESPUÉS de su última marca, y uno dibuja
  #    (plot) sin dispositivo: ¿falla la sesión y lo dice el verificador?
 "G": ("#&gt; [1] 0.7941 0.7815 0.3928     ninguna diferencia significativa</code></pre>",
       "#&gt; [1] 0.7941 0.7815 0.3928     ninguna diferencia significativa\nplot(Nile)\nstop('fallo fabricado')</code></pre>"),
}
import os
solo = os.environ.get("VB_CASOS")
if solo: casos = {k: v for k, v in casos.items() if k in solo}
for k, (viejo, nuevo) in casos.items():
    n = H.count(viejo)
    if n < 1:
        print(f"caso {k}: NO encuentro {viejo!r}"); continue
    copia = tmp / f"cap6_caso{k}.html"; copia.write_text(H.replace(viejo, nuevo, 1), encoding="utf-8")
    for nombre, guion in (("árbol", raiz / "precalculo/verifica_bloques_cap6.py"), ("HEAD", ver_head)):
        if nombre == "HEAD" and k not in ("A", "C"):
            continue
        r = subprocess.run(["python3", str(guion), "--html", str(copia)], capture_output=True, text=True,
                           cwd=str(raiz / "precalculo"))
        tot = re.search(r"=== (\d+) de (\d+) cifras", r.stdout)
        faltan = re.findall(r"NO aparecen en la salida: (.*)", r.stdout)
        print(f"caso {k} ({viejo!r} -> {nuevo!r}, {n} apariciones) verificador {nombre}: rc={r.returncode} "
              f"{tot.group(0) if tot else '?'} faltan={faltan}")
