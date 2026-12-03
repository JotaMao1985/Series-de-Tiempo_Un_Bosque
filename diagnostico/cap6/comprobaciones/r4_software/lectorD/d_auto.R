# Lector D (R4, cap. 6) · Modulo 8: que modelo elige auto.arima (lambda = 0, busqueda escalonada
# por defecto) en cada uno de los 61 origenes de AirPassengers (T = 72..132, h = 12), y DM contra
# el SARIMA airline en los doce horizontes. R 4.6.0, forecast 9.0.2.
suppressMessages(library(forecast))
cat("R:", R.version.string, "| forecast", as.character(packageVersion("forecast")), "\n")
t0 <- Sys.time()
origenes <- 72:132
ord <- character(length(origenes)); E <- matrix(NA_real_, length(origenes), 12)
for (i in seq_along(origenes)) {
  tr <- subset(AirPassengers, start = 1, end = origenes[i])
  fit <- auto.arima(tr, lambda = 0)
  ord[i] <- paste(arimaorder(fit), collapse = ",")
  E[i, ] <- as.numeric(AirPassengers)[(origenes[i] + 1):(origenes[i] + 12)] - as.numeric(forecast(fit, h = 12)$mean)
}
cat("segundos del bucle:", round(as.numeric(difftime(Sys.time(), t0, units = "secs")), 1), "\n")
cat("modelos elegidos (p,d,q,P,D,Q,m) y numero de origenes:\n"); print(sort(table(ord), decreasing = TRUE))
cat("origenes en que elige el airline (0,1,1,0,1,1,12):", sum(ord == "0,1,1,0,1,1,12"), "de", length(ord), "\n")
cat("RMSE global del auto.arima:", round(sqrt(mean(E^2)), 4), "\n")
f_sarima <- function(y, h) forecast(Arima(y, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = h)
e_sar <- readRDS("d_errores_tscv.rds")$sar
cat("\nDM sarima vs auto.arima en los 12 horizontes (default acf / bartlett), n =", nrow(E), "\n")
for (h in 1:12) {
  a <- tryCatch(withCallingHandlers(dm.test(e_sar[, h], E[, h], h = h), warning = function(w) invokeRestart("muffleWarning")), error = function(e) NULL)
  b <- tryCatch(dm.test(e_sar[, h], E[, h], h = h, varestimator = "bartlett"), error = function(e) NULL)
  cat(sprintf("h = %2d  acf p = %.4f (DM %.4f) | bartlett p = %.4f (DM %.4f)\n", h,
              a$p.value, a$statistic, b$p.value, b$statistic))
}
ra <- sqrt(rowMeans(e_sar^2)); rb <- sqrt(rowMeans(E^2))
cat("\n% de origenes en que el SARIMA gana (RMSE de los 12 horizontes del origen):", round(100 * mean(ra < rb), 1),
    "| empates (mismo modelo):", sum(abs(ra - rb) < 1e-9), "\n")
cat("origenes en que auto.arima elige el airline y su error es identico al del SARIMA:",
    sum(ord == "0,1,1,0,1,1,12" & abs(ra - rb) < 1e-6), "\n")
saveRDS(list(ord = ord, E = E), "d_auto.rds")
