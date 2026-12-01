# Verificador A, R5 cap. 5: cifras del informe que no estaban en v5A_cifras.out
suppressPackageStartupMessages({library(forecast); library(fpp3)})
f <- Arima(Seatbelts[, "rear"], order = c(1, 0, 1), seasonal = list(order = c(0, 1, 1), period = 12))
ee <- sqrt(diag(f$var.coef))
cat("M2 raices: AR", round(1 / coef(f)[["ar1"]], 3), " MA", round(1 / -coef(f)[["ma1"]], 3),
    " phi - (-theta):", round(coef(f)[["ar1"]] + coef(f)[["ma1"]], 3), " ee ar1, ma1:", round(ee[1:2], 4), "\n")
y <- ts(ny_childcare$Count, start = c(1990, 1), frequency = 12)
a <- Arima(y, order = c(1, 0, 1), seasonal = list(order = c(0, 1, 1), period = 12))
b <- Arima(y, order = c(1, 0, 1), seasonal = list(order = c(0, 1, 1), period = 12), include.drift = TRUE)
cat("M3 mejora de AICc con la deriva:", round(a$aicc - b$aicc, 2), "\n")
