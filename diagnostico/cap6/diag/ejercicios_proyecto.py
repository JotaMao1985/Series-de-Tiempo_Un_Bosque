"""Diagnóstico cap. 6 · ¿preparan los ejercicios lo que pide la guía del proyecto?

    python3 diagnostico/cap6/diag/ejercicios_proyecto.py > diagnostico/cap6/diag/ejercicios_proyecto.out

Extrae de Htmls_Series/proyecto-pronostico-corte-iii.html las frases que fijan el protocolo
(orígenes mínimos, preregistro, qué se reporta, los fallos típicos de los asistentes) y las
compara con lo que piden los tres ejercicios y el taller del cap. 6.
"""
import re, pathlib
raiz = pathlib.Path(__file__).resolve().parents[3]
t = (raiz / 'Htmls_Series/proyecto-pronostico-corte-iii.html').read_text(encoding='utf8')
t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S)
t = re.sub(r'<[^>]+>', ' ', t); t = re.sub(r'\s+', ' ', t)
def frase(p):
    m = re.search(p, t)
    if not m: return '(no encontrada)'
    a = t.rfind('. ', 0, m.start()) + 2; b = t.find('. ', m.end()) + 1
    return t[a:b]
print('Orígenes mínimos:', frase(r'al menos \$3h\$ orígenes'))
print('\nFallos de los asistentes que el taller «recorre»:', frase(r'Evalúan con una sola partición'))
print('\nQué fija el preregistro (métrica, horizonte, T0, ventana):', frase(r'La métrica, y por qué'))
print('\nIntervalos:', frase(r'La cobertura al 80'))
for kw in ['preregistro', 'Winkler', 'ventana', 'Diebold', 'declaración de uso']:
    print(f'menciones de «{kw}» en la guía: {len(re.findall(kw, t))}')
print('\n--- Comparación con el cap. 6 ---')
h, n, T0 = 12, 72, 36
print(f'E1 (USAccDeaths): n = {n}, T0 = {T0}, h = {h} → {n - h - T0 + 1} orígenes; la guía pide al menos 3h = {3*h} (y nunca menos de 10): {"CUMPLE" if n - h - T0 + 1 >= 3*h else "NO CUMPLE"}')
h, n, T0 = 5, 100, 60
print(f'E3 (Nilo): n = {n}, T0 = {T0}, h = {h} → {n - h - T0 + 1} orígenes; 3h = {3*h}: {"CUMPLE" if n - h - T0 + 1 >= 3*h else "NO CUMPLE"}')
print('E2 (co2): una sola partición (últimos 24), sin origen móvil')
cap6 = (raiz / 'Htmls_Series/capitulo-6-pronostico-evaluacion.html').read_text(encoding='utf8')
paso7 = re.search(r"<strong>7\.</strong>(.*?)correcta: (true|false),\s*retro: '(.*?)'", cap6, flags=re.S)
print('Taller, paso 7 (una sola partición):', re.sub(r'<[^>]+>', '', paso7.group(1)).strip()[:110], '→ correcta =', paso7.group(2), '| retro:', paso7.group(3)[:110])
paso4 = re.search(r"<strong>4\.</strong>(.*?)correcta: (true|false)", cap6, flags=re.S)
print('Taller, paso 4 (Ljung–Box):', re.sub(r'<[^>]+>', '', paso4.group(1)).strip()[:90], '→ correcta =', paso4.group(2))
