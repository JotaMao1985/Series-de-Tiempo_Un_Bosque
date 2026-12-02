# Comprobaciones de la sesión maestra sobre el diagnóstico del capítulo 6.
# Independientes de los guiones de las lecturas: datos de `datasets` y la copia publicada de la TRM.
# Uso: Rscript diagnostico/cap6/comprobaciones/maestra_diagnostico.R > ….out 2>&1
suppressMessages(library(forecast))
cat("R", R.version$major, ".", R.version$minor, " · forecast ", as.character(packageVersion("forecast")), "\n\n", sep = "")

ap <- AirPassengers

cat("== 1. M8: ¿auto.arima(lambda = 0) elige siempre el airline en los 61 orígenes? ==\n")
ordenes <- sapply(72:132, function(Tt) {
  f <- auto.arima(window(ap, end = time(ap)[Tt]), lambda = 0)
  paste(arimaorder(f), collapse = ",")
})
cat("orígenes:", length(ordenes), "\n"); print(table(ordenes))
cat("airline (0,1,1,0,1,1,12):", sum(ordenes == "0,1,1,0,1,1,12"), "\n\n")

cat("== 2. M10: escala del MASE de la TRM (primer entrenamiento, T0 = 90) ==\n")
trm_df <- read.csv("Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")
cat("columnas:", paste(names(trm_df), collapse = ", "), "| filas:", nrow(trm_df), "\n")
trm <- ts(trm_df[[ncol(trm_df)]], start = c(2015, 1), frequency = 12)
tr <- window(trm, end = time(trm)[90])
cat(sprintf("Q estacional (m = 12): %.2f | Q a un paso (m = 1): %.2f\n\n",
            mean(abs(diff(tr, lag = 12))), mean(abs(diff(tr)))))

cat("== 3. M10: a h = 12, ¿naïve y naïve estacional pronostican lo mismo? ==\n")
x <- window(ap, end = c(1957, 12))
cat("naive h=12:", naive(x, 12)$mean[12], "| snaive h=12:", snaive(x, 12)$mean[12],
    "| último valor:", tail(x, 1), "\n\n")

cat("== 4. M10: el Nilo, la partición de 20 años y el escalón ==\n")
cat("Nile:", start(Nile)[1], "a", end(Nile)[1], "| últimos 20:", time(Nile)[81], "a", time(Nile)[100], "\n")
cat(sprintf("media 1871–1898: %.1f | 1899–1950: %.1f | 1951–1970: %.1f\n\n",
            mean(window(Nile, end = 1898)), mean(window(Nile, 1899, 1950)), mean(window(Nile, 1951))))

cat("== 5. M3: qué hace biasadj con lambda = 0 ==\n")
print(body(forecast::InvBoxCox))
fit <- Arima(window(ap, end = c(1958, 12)), order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)
f0 <- forecast(fit, h = 12, biasadj = FALSE); f1 <- forecast(fit, h = 12, biasadj = TRUE)
fl <- forecast(Arima(log(window(ap, end = c(1958, 12))), order = c(0, 1, 1), seasonal = c(0, 1, 1)), h = 12, level = 80)
s2 <- ((fl$upper[, 1] - fl$mean) / qnorm(0.9))^2
cat(sprintf("h = 12: sin ajuste %.4f | biasadj %.4f | exp(m)(1+s2/2) %.4f | exp(m + s2/2) %.4f | exp(m) + s2/2 %.4f\n",
            f0$mean[12], f1$mean[12], exp(fl$mean[12]) * (1 + s2[12] / 2),
            exp(fl$mean[12] + s2[12] / 2), exp(fl$mean[12]) + s2[12] / 2))
