#!/usr/bin/env python3
"""R5 del capítulo 5 · minutos declarados (D8) y el recuento de ejercicios de `ensambla_cap5.py`.

No se ejecuta solo: lo importa `r5_edita.py`. Toca tres sitios de `ensamblado/ensambla_cap5.py`:
  · `courseData.modules`: la duración de M1 a M11 y el comentario que dice cómo se midió;
  · la comprobación final, que exigía exactamente 3 `.ejercicio-guiado` y ahora exige 13 (los 3 del
    Módulo 11 y los 10 «Para practicar»), con sus paneles `c5mN-pista` y `c5mN-sol`. Sin este cambio
    el ensamblado aborta;
  · el mensaje final («3 ejercicios · 8 preguntas»).
Medida: `r3_minutos.py`, columna «abierto» (pista y solución leídas); salidas `r5_minutos_antes.out` y
`r5_minutos_despues.out`. Si `MINUTOS` es None no se tocan las duraciones (primera pasada, para medir).
"""
import re

MINUTOS = {1: 14, 2: 26, 3: 26, 4: 17, 5: 13, 6: 13, 7: 17, 8: 13, 9: 14, 10: 14, 11: 34}   # r5_minutos_despues.out, «abierto»

COMENTARIO_VIEJO = """        // del ensayo. Medida: diagnostico/cap5/comprobaciones/r3_minutos.py (2026-11-24, de nuevo tras las correcciones del verificador;
        // en la R4 las citas subieron el M11 a 31 min, y los demás siguen a menos de 3 min).
"""
COMENTARIO_NUEVO = """        // del ensayo. Medida: diagnostico/cap5/comprobaciones/r3_minutos.py (2026-11-24, de nuevo tras las correcciones del verificador;
        // en la R4 las citas subieron el M11 a 31 min, y los demás siguen a menos de 3 min;
        // y otra vez el 2026-11-30, tras la R5: cada módulo del 1 al 10 gana un ejercicio
        // «Para practicar», que se cuenta con su pista y su solución leídas, y el M11 cambia sus tres ejercicios).
"""
AUTO_VIEJO = "(unos 4 min entre M2, M3 y M5), la autoevaluación del Módulo 11 (unos 17 min"

CHEQUEO_VIEJO = """n_ej = html.count('<div class="ejercicio-guiado">')
if n_ej != 3:
    fallos.append(f"hay {n_ej} ejercicios guiados, se esperaban 3")
for k in (1, 2, 3):
    for suf in ("pista", "sol"):
        if html.count(f'id="c5e{k}-{suf}"') != 1:
            fallos.append(f"falta el panel c5e{k}-{suf}")
"""
CHEQUEO_NUEVO = """# (3 en el Módulo 11 y, desde la ronda R5, un «Para practicar» en cada módulo del 1 al 10)
n_ej = html.count('<div class="ejercicio-guiado">')
if n_ej != 13:
    fallos.append(f"hay {n_ej} ejercicios guiados, se esperaban 13")
for ident in [f"c5e{k}" for k in (1, 2, 3)] + [f"c5m{k}" for k in range(1, 11)]:
    for suf in ("pista", "sol"):
        if html.count(f'id="{ident}-{suf}"') != 1:
            fallos.append(f"falta el panel {ident}-{suf}")
"""


def aplica(fuente, minutos_quiz):
    if MINUTOS:
        for k, m in MINUTOS.items():
            fuente, n = re.subn(rf'(\{{ id: {k}, title: "[^"]+", shortTitle: "[^"]+", duration: ")\d+ min(" \}})',
                                rf"\g<1>{m} min\g<2>", fuente)
            assert n == 1, k
        assert fuente.count(COMENTARIO_VIEJO) == 1
        fuente = fuente.replace(COMENTARIO_VIEJO, COMENTARIO_NUEVO)
        assert fuente.count(AUTO_VIEJO) == 1, AUTO_VIEJO
        fuente = fuente.replace(AUTO_VIEJO, AUTO_VIEJO.replace("unos 17 min", f"unos {minutos_quiz} min"))
    for viejo, nuevo in ((CHEQUEO_VIEJO, CHEQUEO_NUEVO),
                         ('f"3 ejercicios · 8 preguntas de autoevaluación', 'f"13 ejercicios · 11 preguntas de autoevaluación')):
        assert fuente.count(viejo) == 1, viejo
        fuente = fuente.replace(viejo, nuevo)
    return fuente
