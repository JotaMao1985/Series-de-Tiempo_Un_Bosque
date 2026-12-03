#!/usr/bin/env python3
"""
r4_sin_literales.py — ningún literal de cita del capítulo 6 en un archivo que vaya a git

Toma los literales de `bibliografia/_local/citas/cap6.yml` (fuera de git) y los
busca, normalizados, en los archivos de la ronda que sí se versionan. Un literal
de menos de cuatro palabras no se busca (sería un título o un término).

Uso:  python3 diagnostico/cap6/comprobaciones/r4_sin_literales.py
"""
import pathlib
import sys

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import r4_lib as L  # noqa: E402

A = L.A
ARCHIVOS = ["bibliografia/contraste/cap6.yml", "bibliografia/contraste/cap6_inventario.tsv",
            "Htmls_Series/capitulo-6-pronostico-evaluacion.html", "ensamblado/ensambla_cap6.py",
            "PLAN_Mejora_Cap6.md",
            "bibliografia/instantaneas.yml", "bibliografia/uso_fuentes.json",
            "diagnostico/cap6/R4_cambios.md"]
ARCHIVOS += sorted(str(p.relative_to(L.RAIZ)) for p in (L.RAIZ / "ensamblado/cap6").glob("*"))
ARCHIVOS += sorted(str(p.relative_to(L.RAIZ)) for p in (L.RAIZ / "diagnostico/cap6/comprobaciones").rglob("r4_*")
                   if p.is_file())
ARCHIVOS += sorted(str(p.relative_to(L.RAIZ)) for p in (L.RAIZ / "diagnostico/cap6/comprobaciones/r4_software").rglob("*")
                   if p.is_file())


def main() -> int:
    citas = yaml.safe_load((L.RAIZ / "bibliografia/_local/citas/cap6.yml").read_text("utf-8"))["citas"]
    literales = {(i, n): A.normaliza(str(t)).lower() for i, d in citas.items() for n, t in d.items()
                 if len(str(t).split()) >= 4}
    fallos = 0
    for nombre in ARCHIVOS:
        ruta = L.RAIZ / nombre
        if not ruta.is_file():
            continue
        texto = A.normaliza(ruta.read_text("utf-8", "replace")).lower()
        for (i, n), lit in literales.items():
            if lit in texto:
                print(f"FALLA  {nombre}: lleva el literal de {i} · fuente {n}")
                fallos += 1
    print(f"{'FALLA' if fallos else 'OK'}: {len(literales)} literales buscados en {len(ARCHIVOS)} archivos; {fallos} hallados")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
