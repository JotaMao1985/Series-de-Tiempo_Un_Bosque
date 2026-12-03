# Verificador B · R4 cap. 6: variantes de la normalidad de los residuales de la TRM (c6-m9-14, c6-m9-16)
suppressPackageStartupMessages({ library(forecast); library(jsonlite) })
raiz <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE)[1])), "../../.."))
d <- fromJSON(file.path(raiz, "precalculo/salidas/datos_series.json"))$trm
trm <- ts(d$valores, start = d$inicio, frequency = d$frecuencia)
r <- as.numeric(residuals(Arima(trm, order = c(0, 1, 0))))
cat("primer residual", r[1], "· media", mean(r), "· sd", sd(r), "\n")
mom <- function(x) { x <- x - mean(x); c(asim = mean(x^3) / mean(x^2)^1.5, curt = mean(x^4) / mean(x^2)^2) }
variantes <- list(todos_138 = r, sin_primero_137 = r[-1], diff_137 = diff(as.numeric(trm)))
for (k in names(variantes)) {
  x <- variantes[[k]]
  for (z in list(c("x/sd", "a"), c("(x-media)/sd", "b"))) {
    s <- if (z[2] == "a") x / sd(x) else (x - mean(x)) / sd(x)
    cat(sprintf("%-16s %-13s n %d · asimetría %.4f · curtosis %.4f · fuera 1.96: %d (%.4f %%) · fuera 2.576: %d (%.4f %%) · Shapiro %.4f\n",
                k, z[1], length(x), mom(x)[1], mom(x)[2], sum(abs(s) > 1.96), 100 * mean(abs(s) > 1.96),
                sum(abs(s) > 2.576), 100 * mean(abs(s) > 2.576), shapiro.test(x)$p.value))
  }
}
