"""R1 (tras los verificadores) · ¿el verificador de bloques endurecido atrapa lo que dejaba pasar?
Fabrica copias alteradas del cap. 6 en una carpeta temporal y corre sobre cada una
precalculo/verifica_bloques_cap6.py --html. Casos C, D y E de R1_verificacion_B.md, y F: un ajuste
que deja de converger (ConvergenceWarning). Uso, desde la raíz:
  python3 diagnostico/cap6/comprobaciones/r1b_fabrica.py > diagnostico/cap6/comprobaciones/r1b_fabrica.out"""
import re, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[3]
H = (R / "Htmls_Series/capitulo-6-pronostico-evaluacion.html").read_text(encoding="utf-8")
CASOS = {
    "C · marca en línea 659.9 -> 59.9": ("#&gt; [1] 659.9", "#&gt; [1] 59.9"),
    "D · origenes 61 -> 12": ("#&gt; origenes: 61 | errores: 732", "#&gt; origenes: 12 | errores: 732"),
    "E · convergio True -> False": ("#&gt; convergio: True | coef:", "#&gt; convergio: False | coef:"),
    "F · el M1 de Python deja de converger": ('fit(disp=False, method="nm", maxiter=2000)\n\n# (1)',
                                             'fit(disp=False, method="nm", maxiter=5)\n\n# (1)'),
}
with tempfile.TemporaryDirectory() as t:
    for nombre, (a, b) in CASOS.items():
        assert H.count(a) == 1, (nombre, H.count(a))
        p = Path(t) / "cap6.html"; p.write_text(H.replace(a, b), encoding="utf-8")
        r = subprocess.run([sys.executable, str(R / "precalculo/verifica_bloques_cap6.py"), "--html", str(p)],
                           capture_output=True, text=True, cwd=R)
        resumen = [l for l in r.stdout.splitlines() if l.startswith("===") or "NO aparece" in l or "aviso(s)" in l]
        print(f"{nombre}: código {r.returncode} ({'ATRAPADO' if r.returncode else 'NO atrapado'})")
        for l in resumen: print("   ", l.strip()[:150])
