# Verificador A, R5 cap. 5, M4: frecuencia de la lectura de la semilla 2026 en las semillas 1-200,
# con la definicion del redactor ([M4-03]) y con los rasgos que la lectura (a)-(b) usa ademas.
b <- 1.96 / sqrt(240); res <- NULL
for (s in c(1:200, 2026)) {
  set.seed(s); y <- arima.sim(list(ar = c(rep(0, 11), 0.6), ma = 0.5), n = 240)
  a <- acf(y, 36, plot = FALSE)$acf[-1]; p <- pacf(y, 36, plot = FALSE)$acf
  base <- abs(a[2]) < b && abs(a[3]) < b && a[1] > b && a[12] > b && a[24] > b && p[12] > b && abs(p[24]) < b
  decae <- a[12] > a[24] && a[24] > a[36]
  alterna <- p[1] > 0 && p[2] < 0 && p[3] > 0
  res <- rbind(res, data.frame(s, base, decae, alterna, pacf11_fuera = abs(p[11]) > b))
}
r <- res[res$s <= 200, ]
cat("definicion del redactor (r1 fuera, r2 y r3 dentro, r12 y r24 fuera, PACF12 fuera, PACF24 dentro):", sum(r$base), "de 200\n")
cat("  + la ACF decae en 12 > 24 > 36:", sum(r$base & r$decae), "\n")
cat("  + y la PACF alterna de signo en 1, 2, 3:", sum(r$base & r$decae & r$alterna), "\n")
cat("semilla 2026:", unlist(res[res$s == 2026, -1]), "\n")
cat("PACF teorica en 11 y 13:", round(ARMAacf(ar = c(rep(0, 11), 0.6), ma = 0.5, lag.max = 13, pacf = TRUE)[c(11, 13)], 3), "\n")
set.seed(2026); y <- arima.sim(list(ar = c(rep(0, 11), 0.6), ma = 0.5), n = 240)
cat("semilla 2026, PACF muestral en 11 y 13:", round(pacf(y, 13, plot = FALSE)$acf[c(11, 13)], 3), " banda", round(b, 3), "\n")
