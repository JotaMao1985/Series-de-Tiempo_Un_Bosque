suppressMessages(library(forecast))
RAIZ <- "."
trm <- ts(read.csv(file.path(RAIZ, "Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv"))$trm, start = c(2015, 1), frequency = 12)
ap <- log(AirPassengers)
cat("ACF en niveles, rezagos 1, 11, 12, 13, 24, 36 · log(AirPassengers):", round(Acf(ap, lag.max = 36, plot = FALSE)$acf[c(2, 12, 13, 14, 25, 37)], 3), " banda:", round(1.96/sqrt(length(ap)), 3), "\n")
cat("ACF en niveles, rezagos 1, 11, 12, 13, 24, 36 · TRM:", round(Acf(trm, lag.max = 36, plot = FALSE)$acf[c(2, 12, 13, 14, 25, 37)], 3), " banda:", round(1.96/sqrt(length(trm)), 3), "\n")
d1 <- diff(ap); d2 <- diff(trm)
cat("ACF de ∇log(AirPassengers) en 12, 24, 36:", round(Acf(d1, lag.max = 36, plot = FALSE)$acf[c(13, 25, 37)], 3), " banda:", round(1.96/sqrt(length(d1)), 4), "\n")
cat("ACF de ∇TRM en 12, 24, 36:", round(Acf(d2, lag.max = 36, plot = FALSE)$acf[c(13, 25, 37)], 3), " banda:", round(1.96/sqrt(length(d2)), 4), "\n")
