#!/bin/bash
# vB · Reensambla la cadena 3 -> 6 en una COPIA del árbol (no toca los archivos versionados)
# y comprueba: md5 frente al árbol, idempotencia (dos pasadas), caps. 1-5 frente a HEAD,
# y el mecanismo <!--DATO:...--> con una clave que falta y un dato que falta.
# Uso: vB_reensambla.sh <raiz_worktree> <carpeta_sandbox_ya_copiada>
set -u
W="$1"; SB="$2"
cd "$SB/ensamblado" || exit 2
md() { md5 -q "$1"; }
echo "== Caps. 1-5 del árbol frente a HEAD (git diff --quiet)"
for f in "$W"/Htmls_Series/capitulo-[1-5]-*.html; do
  b=$(basename "$f"); (cd "$W" && git diff --quiet HEAD -- "Htmls_Series/$b") && echo "  igual a HEAD: $b" || echo "  DIFIERE de HEAD: $b"
done
echo "== Pasada 1: cap3, cap4, cap5, cap6 en la copia"
for n in 3 4 5 6; do python3 ensambla_cap$n.py > /dev/null 2>&1; echo "  ensambla_cap$n.py rc=$?"; done
for f in "$SB"/Htmls_Series/capitulo-[1-6]-*.html; do
  b=$(basename "$f"); a=$(md "$W/Htmls_Series/$b"); c=$(md "$f")
  [ "$a" = "$c" ] && echo "  igual al árbol: $b ($c)" || echo "  DIFIERE del árbol: $b árbol=$a copia=$c"
done
P1=$(md "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html")
echo "== Pasada 2 (idempotencia)"
for n in 3 4 5 6; do python3 ensambla_cap$n.py > /dev/null 2>&1; echo "  ensambla_cap$n.py rc=$?"; done
P2=$(md "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html")
echo "  cap6 pasada1=$P1 pasada2=$P2 $([ "$P1" = "$P2" ] && echo IDEMPOTENTE || echo NO-IDEMPOTENTE)"
echo "  marcadores DATO sin rellenar en el HTML: $(grep -c '<!--DATO' "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html")"
cp "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html" /tmp/vB_cap6_ok.html
echo "== Caso A: una plantilla con una clave que no existe"
cp cap6/templates_7_9.html /tmp/vB_t79.bak
sed -i '' 's|<!--DATO:seg_auto-->|<!--DATO:seg_inexistente-->|' cap6/templates_7_9.html
python3 ensambla_cap6.py 2>&1 | tail -2 | sed 's/^/  /'; echo "  rc=${PIPESTATUS[0]}"
echo "  ¿se reescribió el HTML? $(cmp -s /tmp/vB_cap6_ok.html "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html" && echo no || echo SI)"
cp /tmp/vB_t79.bak cap6/templates_7_9.html
echo "== Caso B: el JSON sin el método auto en backtest.tabla"
cp ../precalculo/salidas/cap6_evaluacion.json /tmp/vB_ev.bak
python3 -I - ../precalculo/salidas/cap6_evaluacion.json <<'PY'
import json,sys
p=sys.argv[1]; d=json.load(open(p)); d["backtest"]["tabla"]=[z for z in d["backtest"]["tabla"] if z["id"]!="auto"]
json.dump(d,open(p,"w"),ensure_ascii=False)
PY
python3 ensambla_cap6.py 2>&1 | tail -2 | sed 's/^/  /'; echo "  rc=${PIPESTATUS[0]}"
cp /tmp/vB_ev.bak ../precalculo/salidas/cap6_evaluacion.json
echo "== Caso C: un marcador DATO en chapter.js (fuera de las plantillas)"
cp cap6/chapter.js /tmp/vB_ch.bak
printf '\n// <!--DATO:seg_auto-->\n' >> cap6/chapter.js
python3 ensambla_cap6.py > /dev/null 2>&1; echo "  rc=$?"
echo "  marcadores sin rellenar en el HTML resultante: $(grep -c '<!--DATO' "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html")"
cp /tmp/vB_ch.bak cap6/chapter.js
echo "== Caso D: otro tiempo en el JSON (auto=200, sarima=0.5) -> ¿cambia la prosa?"
python3 -I - ../precalculo/salidas/cap6_evaluacion.json <<'PY'
import json,sys
p=sys.argv[1]; d=json.load(open(p))
for z in d["backtest"]["tabla"]:
    if z["id"]=="auto": z["segundos"]=200.0
    if z["id"]=="sarima": z["segundos"]=0.5
json.dump(d,open(p,"w"),ensure_ascii=False)
PY
python3 ensambla_cap6.py > /dev/null 2>&1; echo "  rc=$?"
grep -o 'queda último con \$[0-9.]*\$ s frente a los \$[0-9.]*\$ s[^—]*—<strong>unas [0-9]* veces' "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html" | sed 's/^/  /'
grep -o 'tardando unas \$[0-9]*\$ veces' "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html" | sed 's/^/  /'
grep -o 'tarda \$[0-9.]*\$ segundos frente a \$[0-9.]*\$' "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html" | sed 's/^/  /'
echo "  ¿quedan 123.96 o 0.45 en el HTML? $(grep -c '123\.96' "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html") / $(grep -o '\$0\.45\$' "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html" | wc -l | tr -d ' ')"
echo "  ¿275 en el HTML? $(grep -o '\b275\b' "$SB/Htmls_Series/capitulo-6-pronostico-evaluacion.html" | wc -l | tr -d ' ')"
cp /tmp/vB_ev.bak ../precalculo/salidas/cap6_evaluacion.json
rm -f /tmp/vB_t79.bak /tmp/vB_ev.bak /tmp/vB_ch.bak /tmp/vB_cap6_ok.html
