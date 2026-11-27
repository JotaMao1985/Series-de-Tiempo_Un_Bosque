suppressMessages(library(forecast)); suppressMessages(library(tseries))
ap <- log(AirPassengers)
cat("== [m5-04] ¿quedan estacionarias las dos series tras nabla nabla_12?\n")
for (nm in c("log(AirPassengers)", "USAccDeaths")) {
  x <- if (nm == "USAccDeaths") USAccDeaths else ap
  w <- diff(diff(x, lag = 12))
  cat(sprintf("%-20s nsdiffs = %d ; ndiffs(nabla12) = %d ; ndiffs(nabla nabla12) = %d ; nsdiffs(nabla nabla12) = %d ; KPSS(nabla nabla12) p = %.3f\n",
      nm, nsdiffs(x), ndiffs(diff(x, lag = 12)), ndiffs(w), nsdiffs(w), suppressWarnings(kpss.test(w, null = "Level")$p.value)))
}
cat("\n== [m5-06] ¿la amplitud estacional crece con el nivel? (por año: media y recorrido)\n")
for (nm in c("AirPassengers (cruda)", "log(AirPassengers)", "USAccDeaths")) {
  x <- if (nm == "USAccDeaths") USAccDeaths else if (nm == "log(AirPassengers)") ap else AirPassengers
  a <- aggregate(x, FUN = mean); r <- aggregate(x, FUN = function(v) diff(range(v)))
  cat(sprintf("%-22s cor(media anual, recorrido anual) = %.3f ; recorrido/media: primero %.3f, último %.3f\n", nm, cor(a, r), r[1] / a[1], r[length(r)] / a[length(a)]))
}
cat("\n== [m5-10] escalón en 12, 24, 36 con Theta = 0\n")
th <- -0.4018
psi <- c(1, ARMAtoMA(ar = c(1, rep(0, 10), 1, -1), ma = c(th, rep(0, 10), 0, 0), lag.max = 60))
cat("saltos psi_12 - psi_11, psi_24 - psi_23, psi_36 - psi_35:", round(c(psi[13] - psi[12], psi[25] - psi[24], psi[37] - psi[36]), 4), "\n")
cat("\n== [m7-08] barras fuera de la banda en nabla nabla12 log(AP) y en los residuales del airline\n")
w <- diff(diff(ap, lag = 12)); a <- Acf(w, lag.max = 24, plot = FALSE)$acf[-1]
cat("fuera de ±0.171 (rezago: valor):", paste(which(abs(a) > 1.96 / sqrt(131)), round(a[which(abs(a) > 1.96 / sqrt(131))], 3), sep = ":", collapse = "  "), "\n")
f1 <- Arima(ap, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12))
r <- Acf(residuals(f1), lag.max = 24, plot = FALSE)$acf[-1]
cat("residuales rezagos 3, 9, 23:", round(r[c(3, 9, 23)], 3), " banda 1.96/sqrt(144) =", round(1.96 / sqrt(144), 3), "\n")
cat("residuales fuera de ±0.163 entre 1..24:", which(abs(r) > 1.96 / sqrt(144)), "\n")
cat("\n== [m7-02] ¿el logaritmo estabiliza la varianza? desviación del recorrido anual en logaritmos\n")
cat("cor(media anual, recorrido anual) en log:", round(cor(aggregate(ap, FUN = mean), aggregate(ap, FUN = function(v) diff(range(v)))), 3), "\n")
