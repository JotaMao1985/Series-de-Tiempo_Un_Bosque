# Comprobaciones por ejecución de lo que el capítulo 6 dice del software de R (forecast 9.0.2, R 4.6.0).
# Las ayudas de dm.test, tsCV, accuracy, meanf y poly no están en bibliografia/_local/web/: se leyeron ejecutando
# help() (tools::Rd2txt) y el código (print(forecast::dm.test), getAnywhere("accuracy.forecast")). Aquí se deja lo
# que se comprobó numéricamente. No escribe nada del repo.
suppressMessages(library(forecast))
cat(R.version.string, "· forecast", as.character(packageVersion("forecast")), "\n\n")

cat("== M1 (l. 2777-2781): accuracy(fit) con un solo argumento devuelve una fila «Training set»; con prueba, dos filas\n")
fit <- Arima(AirPassengers, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)
a1 <- accuracy(fit); cat("filas de accuracy(fit):", paste(rownames(a1), collapse = " | "), "\n")
tr <- window(AirPassengers, end = c(1958, 12)); te <- window(AirPassengers, start = c(1959, 1))
fc <- forecast(Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = 24)
a2 <- accuracy(fc, te); cat("filas de accuracy(fc, te):", paste(rownames(a2), collapse = " | "), "\n\n")

cat("== M5 (l. 3543-3549): el MASE de accuracy() depende de frequency() del conjunto de prueba\n")
cat("código de accuracy.forecast, línea que decide la escala (d = frecuencia 1; D = frecuencia > 1):\n")
cod <- deparse(getAnywhere("accuracy.forecast")$objs[[1]])
cat(paste(grep("frequency\\(x\\)", cod, value = TRUE), collapse = "\n"), "\n")
fcs <- snaive(tr, h = 24)
cat(sprintf("MASE con ts = %.4f · con as.numeric = %.4f · razón = %.4f\n", accuracy(fcs, te)["Test set", "MASE"],
            accuracy(fcs, as.numeric(te))["Test set", "MASE"], accuracy(fcs, as.numeric(te))["Test set", "MASE"] / accuracy(fcs, te)["Test set", "MASE"]))
cat(sprintf("con d = 1, D = 0 explícitos sobre el vector: %.4f\n\n", accuracy(fcs, as.numeric(te), d = 1, D = 0)["Test set", "MASE"]))

cat("== M2 (l. 3001-3005): naive = ARIMA(0,1,0); snaive = ARIMA(0,0,0)(0,1,0)m (ayuda de rwf, en la caché)\n")
cat("pronóstico naive == Arima(0,1,0) sin constante:", isTRUE(all.equal(as.numeric(naive(tr, h = 6)$mean), as.numeric(forecast(Arima(tr, order = c(0, 1, 0)), h = 6)$mean))), "\n")
cat("pronóstico snaive == Arima(0,0,0)(0,1,0)12:", isTRUE(all.equal(as.numeric(snaive(tr, h = 24)$mean), as.numeric(forecast(Arima(tr, order = c(0, 0, 0), seasonal = c(0, 1, 0)), h = 24)$mean))), "\n")
cat("a h = 12 con m = 12, naive y snaive coinciden:", isTRUE(all.equal(as.numeric(naive(tr, h = 12)$mean[12]), as.numeric(snaive(tr, h = 12)$mean[12]))), "(el naive es constante e igual a y_T; snaive(h = 12) es y_T)\n")
cat("   los errores de naive y snaive a h = 12 son idénticos en tsCV:", {
  en <- tsCV(AirPassengers, function(x, h) naive(x, h = h), h = 12, initial = 71)[, 12]
  es <- tsCV(AirPassengers, function(x, h) snaive(x, h = h), h = 12, initial = 71)[, 12]
  isTRUE(all.equal(en, es)) }, "\n\n")

cat("== M3 (l. 3170-3175): biasadj multiplica por 1 + sigma_h^2/2 (c5-m7-60); aquí solo se comprueba que existe y mueve el pronóstico\n")
f0 <- forecast(Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = 1)
f1 <- forecast(Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0, biasadj = TRUE), h = 1)
cat(sprintf("mediana %.4f · con biasadj %.4f · cociente %.6f\n\n", f0$mean[1], f1$mean[1], f1$mean[1] / f0$mean[1]))

cat("== M7 (l. 4076-4080): initial y window no cuentan igual en tsCV\n")
e72 <- tsCV(AirPassengers, function(x, h) snaive(x, h = h), h = 12, initial = 72)
ew <- tsCV(AirPassengers, function(x, h) snaive(x, h = h), h = 12, window = 72)
cat("primer origen con initial = 72:", min(which(rowSums(!is.na(e72)) > 0)), "· con window = 72:", min(which(rowSums(!is.na(ew)) > 0)), "\n\n")

cat("== M6 (l. 3837-3846): poly() de R devuelve polinomios ortogonales, no potencias centradas y escaladas\n")
t <- 1:120; p1 <- poly(t, 3); cat("poly(): columnas ortogonales entre sí (max |cor| fuera de la diagonal):", max(abs(cor(p1)[upper.tri(cor(p1))])), "\n")
z <- (t - mean(t)) / sd(t); pr <- cbind(z, z^2, z^3); cat("potencias centradas y escaladas: max |cor| fuera de la diagonal:", max(abs(cor(pr)[upper.tri(cor(pr))])), "\n")

cat("\n== M1 (l. 2907-2912): accuracy(fit) promedia los 144 residuales, también los 13 del arranque del filtro\n")
r <- residuals(fit); cat("longitud de residuals(fit):", length(r), "· NA:", sum(is.na(r)), "\n")
cat(sprintf("RMSE con los 144 (residuals en escala original, via fitted): %.4f · accuracy(): %.4f\n", sqrt(mean((as.numeric(AirPassengers) - as.numeric(fitted(fit)))^2)), accuracy(fit)["Training set", "RMSE"]))
cat(sprintf("RMSE sin los 13 primeros: %.4f\n", sqrt(mean((as.numeric(AirPassengers) - as.numeric(fitted(fit)))[-(1:13)]^2))))
cat("\n== M1 (l. 2938-2939): razones (1 + k/n)/(1 - k/n) con k = 2, n = 144 y con k = 20, n = 60\n")
cat(sprintf("k = 2, n = 144: %.4f · k = 20, n = 60: %.4f\n", (1 + 2/144)/(1 - 2/144), (1 + 20/60)/(1 - 20/60)))
cat("\n== M3 (l. 3181-3183): proporción 10 de 61 = ", sprintf("%.1f %%", 100 * 10 / 61), "\n")
cat("== M8 (l. 4215-4216): 118.61 / 0.44 = ", sprintf("%.1f", 118.61 / 0.44), "\n")
cat("== M5 (l. 3548): 3.2153 / 2.4935 - 1 = ", sprintf("%.1f %%", 100 * (3.2153 / 2.4935 - 1)), "\n")
