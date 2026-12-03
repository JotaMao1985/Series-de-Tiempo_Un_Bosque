# Lector D (R4, cap. 6) · M8: DM del SARIMA contra la deriva y STL + ARIMA, y el % de origenes que gana
# el SARIMA frente a cada rival. R 4.6.0, forecast 9.0.2.
suppressMessages(library(forecast))
completos <- function(e) e[which(rowSums(!is.na(e)) == ncol(e)), ]
x <- readRDS("d_errores_tscv.rds")
f_deriva <- function(y, h) rwf(y, h = h, drift = TRUE)
f_stl <- function(y, h) { fc <- forecast(stlm(log(y), s.window = "periodic", method = "arima"), h = h); fc$mean <- exp(fc$mean); fc }
e_der <- completos(tsCV(AirPassengers, f_deriva, h = 12, initial = 71))
e_stl <- completos(tsCV(AirPassengers, f_stl, h = 12, initial = 71))
a <- readRDS("d_auto.rds")$E
rival <- list(snaive = x$sna, deriva = e_der, ets = x$ets, stl = e_stl, auto = a)
for (id in names(rival)) {
  cat(sprintf("== SARIMA contra %s ==\n", id))
  for (h in c(1, 6, 12)) {
    z1 <- suppressWarnings(dm.test(x$sar[, h], rival[[id]][, h], h = h))
    z2 <- suppressWarnings(dm.test(x$sar[, h], rival[[id]][, h], h = h, varestimator = "bartlett"))
    cat(sprintf("  h = %2d acf: DM = %9.4f p = %.4f | bartlett: DM = %9.4f p = %.4f\n", h, z1$statistic, z1$p.value, z2$statistic, z2$p.value))
  }
  ra <- sqrt(rowMeans(x$sar^2)); rb <- sqrt(rowMeans(rival[[id]]^2))
  cat(sprintf("  RMSE h = 12: sarima %.2f, rival %.2f | RMSE global: sarima %.4f, rival %.4f | gana el SARIMA en %.1f %% de los origenes\n",
              sqrt(mean(x$sar[, 12]^2)), sqrt(mean(rival[[id]][, 12]^2)), sqrt(mean(x$sar^2)), sqrt(mean(rival[[id]]^2)), 100 * mean(ra < rb)))
}
