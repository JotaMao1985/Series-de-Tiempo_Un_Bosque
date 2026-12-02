#!/bin/zsh
# Reejecuta los bloques que fallaron tal cual: los que leen salidas/datos_series.json,
# desde precalculo/ (donde vive ese archivo), y b21 con library(tseries) antepuesto.
D="${0:A:h}/par_bloques"; P="${0:A:h}/../../../precalculo"
cd "$P"
for b in b07_l3408 b17_l4506; do R --no-save --quiet -f "$D/$b.R" > "$D/${b}_desde_precalculo.out" 2>&1; echo "$b exit $?"; done
for b in b08_l3445 b18_l4559 b20_l4830; do MPLBACKEND=Agg /opt/homebrew/Caskroom/mambaforge/base/bin/python3 "$D/$b.py" > "$D/${b}_desde_precalculo.out" 2>&1; echo "$b exit $?"; done
{ echo 'library(tseries)'; cat "$D/b21_l4983.R"; } > "$D/b21_l4983_con_tseries.R"
R --no-save --quiet -f "$D/b21_l4983_con_tseries.R" > "$D/b21_l4983_con_tseries.out" 2>&1; echo "b21 con tseries exit $?"
