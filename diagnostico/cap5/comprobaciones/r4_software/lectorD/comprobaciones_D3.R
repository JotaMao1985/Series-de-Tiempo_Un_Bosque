# Lector D · ¿es mayor el error estándar de la regresión con errores SARIMA que el de un MCO ingenuo? (M9)
suppressMessages(library(forecast))
ap <- log(AirPassengers)
fechas <- seq(as.Date("1949-01-01"), by = "month", length.out = length(ap))
dias <- as.numeric(diff(c(fechas, seq(tail(fechas, 1), by = "month", length.out = 2)[2])))
pascua <- function(anio) {
  a <- anio %% 19; b <- anio %/% 100; cc <- anio %% 100
  d <- b %/% 4; e <- b %% 4; f <- (b + 8) %/% 25; g <- (b - f + 1) %/% 3
  h <- (19*a + b - d - g + 15) %% 30; i <- cc %/% 4; k <- cc %% 4
  l <- (32 + 2*e + 2*i - h - k) %% 7; m <- (a + 11*h + 22*l) %/% 451
  mes <- (h + l - 7*m + 114) %/% 31; dia <- ((h + l - 7*m + 114) %% 31) + 1
  as.Date(sprintf("%04d-%02d-%02d", anio, mes, dia))
}
es_pascua <- as.numeric(format(fechas, "%m") == sapply(as.numeric(format(fechas, "%Y")), function(a) format(pascua(a), "%m")))
xreg <- cbind(log_dias = log(dias), pascua = es_pascua)
f2 <- Arima(ap, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12), xreg = xreg)
ee <- sqrt(diag(f2$var.coef))
yd <- diff(diff(ap, lag = 12)); xd <- apply(xreg, 2, function(z) diff(diff(z, lag = 12)))
ols <- lm(as.numeric(yd) ~ xd - 1)
cat("e.e. del MCO ingenuo sobre las series diferenciadas (log_dias, pascua):", round(summary(ols)$coefficients[, 2], 4), "\n")
cat("e.e. de la regresión con errores SARIMA                              :", round(ee[3:4], 4), "\n")
cat("coef MCO:", round(coef(ols), 4), " coef SARIMA:", round(coef(f2)[3:4], 4), "\n")
cat("t MCO:", round(summary(ols)$coefficients[, 3], 3), "\n")
cat("autocorrelación de los residuos del MCO ingenuo en 1, 12, 13:", round(acf(residuals(ols), plot = FALSE)$acf[c(2, 13, 14)], 3), "\n")
# MCO ingenuo sobre los niveles (log) con los regresores sin diferenciar, ignorando toda la dinámica
ols2 <- lm(as.numeric(ap) ~ xreg)
cat("MCO en niveles: e.e.:", round(summary(ols2)$coefficients[2:3, 2], 4), " t:", round(summary(ols2)$coefficients[2:3, 3], 2), "\n")
