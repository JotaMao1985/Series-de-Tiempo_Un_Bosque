# Lector D · ndiffs con las tres pruebas, antes y después de quitar la estacionalidad (USAccDeaths)
suppressMessages(library(forecast))
uad <- USAccDeaths
st <- stl(uad, s.window = "periodic"); ajust <- uad - st$time.series[, "seasonal"]
d12 <- diff(uad, lag = 12)
for (p in c("kpss", "adf", "pp")) {
  cat(sprintf("test = %-4s  ndiffs: crudo %d · tras diff 12 %d · ajustada por STL %d\n", p,
              ndiffs(uad, test = p), ndiffs(d12, test = p), ndiffs(ajust, test = p)))
}
# nsdiffs sobre la serie ajustada (ya sin estacionalidad) y sobre la cruda
cat("nsdiffs(seas) crudo:", nsdiffs(uad), " ajustada:", nsdiffs(ajust), "\n")
# la parte estacional: porcentaje de la varianza de la serie cruda que explica el componente estacional (STL)
cat("var(estacional)/var(cruda):", round(var(st$time.series[, "seasonal"]) / var(uad), 3), "\n")
