# Diagnóstico cap. 6 · nombres de todos los conjuntos de datos instalados (datasets, forecast,
# tsibbledata, fpp3, tsibble) para buscarlos en la práctica de los caps. 1–6.
#   Rscript diagnostico/cap6/diag/ejercicios_series_lista.R > diagnostico/cap6/diag/ejercicios_series_lista.out
for (p in c("datasets", "forecast", "tsibbledata", "fpp3", "tsibble")) {
  d <- data(package = p)$results[, "Item"]
  d <- sub(" .*", "", d)
  cat(paste(p, d, sep = "\t"), sep = "\n")
}
