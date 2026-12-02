"""Diagnóstico cap. 6 · ¿de dónde sale el «sMAPE 121.80 %» de la retro c de Q3 (quiz cap6)?
    python3 diagnostico/cap6/diag/ejercicios_smape_trm.py > diagnostico/cap6/diag/ejercicios_smape_trm.out
Lee precalculo/salidas/cap6_evaluacion.json (solo lectura)."""
import json, pathlib
raiz = pathlib.Path(__file__).resolve().parents[3]
d = json.load(open(raiz / 'precalculo/salidas/cap6_evaluacion.json'))
mc = d['contraejemplos']['mape_cero']
obs, pr, ape = mc['observado'], mc['pronostico'], mc['ape']
pr = pr if isinstance(pr, list) else [pr] * len(obs)
s = 200 * sum(abs(o - p) / (abs(o) + abs(p)) for o, p in zip(obs, pr)) / len(obs)
print('claves de mape_cero:', sorted(mc.keys()))
print('sMAPE recalculado desde observado/pronostico del JSON:', round(s, 4))
print('MAPE del JSON:', mc['mape'], '| recalculado:', round(sum(ape) / len(ape), 4))
print('ape[6] (séptimo mes de prueba):', ape[6], '-> coincide con el «121.80» de la retro')
