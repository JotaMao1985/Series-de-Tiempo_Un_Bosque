#!/usr/bin/env python3
"""Lector-estudiante del capitulo 6 · empalmes: lo que el 6 atribuye a otros capitulos y lo que los capitulos 2 a 5
prometen al 6, comprobado en el destino.

Uso:  python3 -I lector_empalme.py ruta/Htmls_Series

Cada fila es (que se afirma, dónde, archivo del destino, expresion regular que debe aparecer, y si se espera que aparezca).
Se imprime la linea del destino donde aparece (o «NO APARECE»). Es busqueda en el marcado del HTML publicado
(sin renderizar). Una expresion que aparece solo prueba que el texto esta; el juicio sobre si dice lo mismo va en el informe.
"""
import html
import os
import re
import sys

base = sys.argv[1]
F = {n: os.path.join(base, f) for n, f in {
    "c1": "capitulo-1-componentes-descomposicion.html",
    "c2": "capitulo-2-estacionariedad-acf-pacf.html",
    "c3": "capitulo-3-modelos-ar-ma-arma.html",
    "c4": "capitulo-4-modelos-arima.html",
    "c5": "capitulo-5-sarima.html",
    "c6": "capitulo-6-pronostico-evaluacion.html",
    "guia": "proyecto-pronostico-corte-iii.html",
    "index": "index.html",
}.items()}
T = {k: open(v, encoding="utf-8").read().split("\n") for k, v in F.items()}


def plano(l):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", l))).strip()


def busca(arch, pat, tope=3, desde=1, hasta=10 ** 9):
    out = []
    for i, l in enumerate(T[arch], 1):
        if desde <= i <= hasta and re.search(pat, plano(l)):
            out.append((i, plano(l)))
    return out[:tope]


# (id, direccion, afirmacion, archivo destino, patron, ¿se espera?, nota)
FILAS = [
    # --- lo que el capitulo 6 atribuye a otros capitulos ---------------------------------------------------------
    ("A1", "6->5", "M1 2833: en el cap. 5 el airline «quedaba cuarto» sobre los ultimos 24 meses (RMSE 43.18)", "c5", r"sarima\s+43\.18|43\.18", True, "cuarto de seis en la tabla del M11"),
    ("A2", "6->5", "M1 2753 / M9 4396: el cap. 5 «dibujo el abanico escalonado»", "c5", r"abanico", True, ""),
    ("A3", "6->5", "M2 3037: «el mapa mes x ano y la ACF en el cap. 5»", "c5", r"mapa", True, ""),
    ("A4", "6->5", "M6 3733: «los 36 modelos SARIMA de la rejilla del cap. 5, todos con d = 1 y D = 1»", "c5", r"d = 1 y D = 1 fijos|otros \$35\$ candidatos", True, "M6 del cap. 5"),
    ("A5", "6->5", "M7 4086: el 16.81 «lo citó el Módulo 11 del cap. 5»", "c5", r"16\.81", True, "M11 del cap. 5"),
    ("A6", "6->5", "M7 4169 (comentario Python): la inicializacion difusa «que el cap. 5 documento»", "c5", r"difus", True, ""),
    ("A7", "6->5", "M3 3170: «esto explica el biasadj del Capitulo 5»", "c5", r"biasadj", True, "cap. 5 5806: «la multiplica por 1 + sigma_h^2/2»; cap. 6 3172: «le suma sigma_h^2/2»"),
    ("A8", "6->5/4", "M10 4645: «el Capitulo 5 concluyo que la TRM no tiene estacionalidad y el 4 que en niveles es una caminata»", "c4", r"caminata", True, ""),
    ("A9", "6->4", "M10 4726: el cap. 4 comparó sobre el Nilo con entrenamiento hasta 1950 (n = 80): naive 123.06, ARIMA(1,1,1) 125.05", "c4", r"123\.06", True, "cap. 4 5188"),
    ("A10", "6->4", "M10 4727, quiz Q8: «la deriva le gana a los dos (122.28)» en la particion del cap. 4", "c4", r"122\.28|deriva|rwf", False, "la tabla del cap. 4 (5186-5192) trae naive, ARIMA(1,1,1), escalon, escalon+AR(1) y media: NO trae la deriva; el primero es el naive"),
    ("A11", "6->4", "M10 4776: «habria concluido que lo mejor es extrapolar una tendencia lineal» (cap. 4 con su particion)", "c4", r"tendencia lineal", False, "el cap. 4 concluye «no es que el naive sea mejor» (5199)"),
    ("A12", "6->4", "M10 4739: el cap. 4 concluyo «el modelo con el escalon de 1899 describe mejor la serie»", "c4", r"1899", True, "cap. 4 M8; pero su comparacion fuera de muestra dice que el escalon «no pronostica mejor» (5196)"),
    ("A13", "6->4", "M12 5395: «el hallazgo del Modulo 1 del Cap. 4»: theta = -0.874 cancela parte de la integracion", "c4", r"0\.8741|-0\.874", True, "cap. 4 M1 2981 y 3077"),
    ("A14", "6->2", "M11 4951: ADF con k = 5 frente a m = 12: p 0.01 y 0.7711 («documentado en el cap. 2»)", "c2", r"k = 12", True, "cap. 2 3787"),
    ("A15", "6->4/5", "M11 4950: AICc entre distinto d y nobs 100/99/98 («documentado en el cap. 4/5»)", "c5", r"nobs", True, "cap. 5 5522; en el cap. 4: ver la fila siguiente"),
    ("A16", "6->4", "M11 4950: nobs / AICc entre distinto d en el cap. 4", "c4", r"nobs|distinto \$d\$|mismo \$d\$", True, ""),
    # --- lo que otros capitulos prometen al 6 --------------------------------------------------------------------
    ("P1", "2->6", "cap. 2 4666: «El Capitulo 6 vuelve sobre esto» (mediana frente a media al deshacer el log; correccion de sesgo)", "c6", r"biasadj", True, "M3 3170-3175, solo prosa; ningun bloque lo usa"),
    ("P2", "2->6", "cap. 2 5097: validacion de origen movil «a eso se dedica el Capitulo 6»", "c6", r"Validación de origen móvil|validación de origen móvil", True, "M7"),
    ("P3", "3->6", "cap. 3 6240 y 7228: intervalos que suponen normalidad (6) y comparar AR(1) y MA(2) de `lh` por origen movil (6)", "c6", r"\blh\b", False, "el cap. 6 no usa `lh`; los intervalos y la normalidad si: M9 4492"),
    ("P4", "4->6", "cap. 4 3322: «la evaluacion honesta... es el Capitulo 6, que puede mandarte de vuelta al principio»", "c6", r"Qué te devuelve atrás", True, "ciclo del M7"),
    ("P5", "4->6", "cap. 4 5202: medir «con mas de un origen y preguntandose si la diferencia es significativa» (Nilo)", "c6", r"Diebold", True, "M10 caso 3"),
    ("P6", "4->6", "cap. 4 5880: «la duda final, diferenciar o modelar el escalon... Hay que medirla fuera de muestra, y eso es el Capitulo 6»", "c6", r"[Ee]scalón|escalon", False, "se busca en el bloque de codigo del caso 3 (4782-4890): el escalon NO se compara como modelo; la prosa lo cita solo como explicacion (4740-4741) y la tabla del Nilo trae ARIMA(1,1,1), naive, media, deriva y auto.arima"),
    ("P7", "4->6", "cap. 4 5581: los intervalos «tienden a quedar demasiado estrechos... medir cuanto es trabajo del Capitulo 6»", "c6", r"demasiado estrechos|estrech", False, "el cap. 6 no recoge la advertencia; mide lo contrario en SARIMA (98.4 % al 95 %) y Nilo (excesos positivos en los cinco niveles, hasta +29): ver M9 4478 y M12 ej. 3; no lo relaciona con la advertencia del 4"),
    ("P8", "4->6", "cap. 4 6085: el 95 % del naive cubre el 89.6 % fuera de muestra (el 6 lo mide)", "c6", r"89\.6", True, "M10 4655"),
    ("P9", "4->6", "cap. 4 5986 y 6510: el naive reaparece como referencia que hay que batir", "c6", r"referencia", True, "M2, M7 etapa 2, M12 exigencia 2"),
    ("P10", "5->6", "cap. 5 puente: «origen movil, cobertura empirica frente a la nominal, metricas comparables entre series»", "c6", r"Cobertura|MASE", True, "M7, M9, M5"),
    ("P11", "5->6", "cap. 5 «Lo que viene»: «metricas y sus limites, particion frente a CV estandar, origen movil, cobertura»", "c6", r"fuga", True, "M3-M5, M6, M7, M9"),
    # --- guia del proyecto y portada -----------------------------------------------------------------------------
    ("G1", "guia->6", "guia 3045: «el modulo 6.12 lo dice asi: si el modelo no le gana, hay que decirlo»", "c6", r"es un resultado, no un fracaso", True, "M12 5100-5101"),
    ("G2", "guia->6", "guia 3241/3277/3811: el ejercicio 1 del 6.12 muestra que el naive estacional le gana al airline por origen movil", "c6", r"origen móvil corona al naïve estacional", True, "M12 5165-5166"),
    ("G3", "guia->6", "guia 3829: dm.test con el estimador por defecto avisa de varianza negativa y pasa a h = 1 (6.8)", "c6", r"continúa con \$h = 1\$", True, "M8 4285"),
    ("G4", "guia->6", "guia 4055: «las seis exigencias del informe que anuncia el 6.12»", "c6", r"Seis exigencias del informe", True, "M12 5096"),
    ("G5", "6->guia", "M12 5121: «las fechas, las reglas y la rubrica del proyecto estan en la guia» (href proyecto-pronostico-corte-iii.html)", "guia", r"martes 27 de octubre|domingo 15 de noviembre", True, "la guia sigue en presente: hitos 27 oct, 3, 10 y 15 nov; exposicion «semana 16 (16 al 21 de noviembre)»"),
    ("I1", "index->6", "index 786-796: tarjeta del cap. 6 «Semanas 12-16»; 12 modulos, 14 simuladores", "index", r"12 módulos · 14 simuladores", True, ""),
    ("I2", "index", "index 538-546: «Calendario del proyecto... al terminar la semana 16 sobra y se retira»", "index", r"Calendario del proyecto", True, "sigue publicado el 2026-12-01"),
]

# Rangos de lineas (para que la busqueda no caiga en el CSS, el JS ni la cabecera del archivo destino)
RANGOS = {
    "A2": (3247, 7700), "A3": (3247, 7700), "A8": (4800, 6200),
    "A10": (5100, 5260), "A11": (5100, 5260), "A12": (5100, 5260),
    "P2": (2733, 5426), "P4": (2733, 5426), "P5": (2733, 5426), "P6": (4782, 4890), "P7": (2733, 5426),
    "P9": (2733, 5426), "P10": (2733, 5426), "P11": (2733, 5426),
}
PAT_AJUSTE = {
    "A8": r"TRM.*(?:caminata|ARIMA\(0,1,0\))|(?:caminata|ARIMA\(0,1,0\)).*TRM",
    "A10": r"122\.28|\brwf\b|\bdrift\b|[Dd]eriva",
    "A11": r"tendencia lineal|extrapolar",
    "P6": r"[Ee]scal[óo]n",
    "P7": r"demasiado estrechos|quedar estrech",
    "P9": r"método de referencia|referencia que hay que batir|batir",
    "P10": r"[Cc]obertura empírica|MASE",
    "P11": r"fuga de información",
}
# Veredicto del lector tras leer el destino (la busqueda solo dice si el texto esta; esto dice si lo que se afirma se cumple)
VEREDICTO = {
    "A7": "PARCIAL", "A10": "INCUMPLE", "A11": "INCUMPLE", "A12": "PARCIAL",
    "P3": "PARCIAL", "P6": "INCUMPLE", "P7": "PARCIAL", "G5": "CUMPLE (pero en presente: la guia habla de entregas ya pasadas)",
    "I2": "CUMPLE (pero el calendario sigue publicado tras el 21 de noviembre)",
}
print("id | direccion | afirmacion | destino | linea(s) donde aparece | busqueda | veredicto del lector | nota")
ok = 0
for id_, dire, afirma, arch, pat, espera, nota in FILAS:
    pat = PAT_AJUSTE.get(id_, pat)
    a, b = RANGOS.get(id_, (1, 10 ** 9))
    hits = busca(arch, pat, tope=2, desde=a, hasta=b)
    if espera:
        res = "cumple (aparece)" if hits else "NO APARECE"
        ok += 1 if hits else 0
    else:
        res = "no aparece en el destino (es lo que se comprueba)" if not hits else "APARECE (ver nota)"
        ok += 1 if not hits else 0
    lines = "; ".join(f"l.{i} «{t[:90]}…»" for i, t in hits) or "—"
    ver = VEREDICTO.get(id_, "CUMPLE")
    print(f"{id_} | {dire} | {afirma} | {arch} | {lines} | {res} | {ver} | {nota}")
print()
cuenta = {}
for id_, *_ in FILAS:
    v = VEREDICTO.get(id_, "CUMPLE").split(" ")[0]
    cuenta[v] = cuenta.get(v, 0) + 1
print(f"{len(FILAS)} filas; veredicto del lector: {cuenta}")
print("(la columna «busqueda» solo dice si el texto aparece; las filas con «no aparece» son las promesas que el 6 deja sin cumplir)")

print()
print("Detalle: la particion del Nilo del cap. 4 (5183-5195) frente a la del cap. 6 (4726-4729 y bloque R 4791-4800):")
for i in range(5183, 5196):
    t = plano(T["c4"][i - 1])
    if t:
        print(f"  cap. 4 l.{i}: {t[:130]}")
print("  cap. 6 l.4726-4729:", plano(" ".join(T["c6"][4725:4729]))[:330])
print("  cap. 6 quiz Q8 (8796):", plano(T["c6"][8795])[:260])
print()
print("Detalle: biasadj, cap. 5 frente a cap. 6")
print("  cap. 5:", plano(" ".join(T["c5"][5805:5810]))[:420])
print("  cap. 6:", plano(" ".join(T["c6"][3169:3175]))[:420])
