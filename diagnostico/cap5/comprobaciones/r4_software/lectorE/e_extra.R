# Lector E · R4 cap. 5 · comprobaciones adicionales (R 4.6.0, forecast 9.0.2)
suppressMessages(library(forecast))
cat("forecast", as.character(packageVersion("forecast")), "|", R.version.string, "\n\n")
ap <- log(AirPassengers)

cat("[1] M10 · AICc del airline y de la armonica K = 5 (la 'trampa' del AICc)\n")
air <- Arima(ap, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12))
f5  <- auto.arima(ap, xreg = fourier(ap, K = 5), seasonal = FALSE, stepwise = FALSE, approximation = FALSE)
cat(sprintf("airline AICc = %.2f (nobs %d) | armonica K=5 AICc = %.2f (nobs %d) | diferencia = %.2f\n",
            air$aicc, air$nobs, f5$aicc, f5$nobs, air$aicc - f5$aicc))
cat(sprintf("nobs: %d frente a %d -> diferencia %d\n\n", f5$nobs, air$nobs, f5$nobs - air$nobs))

cat("[2] M11 · ets(): argumentos (¿hay regresores?) y recuento de parametros\n")
cat("argumentos de ets():", paste(names(formals(ets)), collapse = ", "), "\n")
cat("'xreg' en ets():", "xreg" %in% names(formals(ets)), "| 'xreg' en auto.arima():", "xreg" %in% names(formals(auto.arima)), "\n")
ent <- window(ap, end = c(1958, 12)); ento <- window(AirPassengers, end = c(1958, 12))
e1 <- ets(ent); e2 <- ets(ento)
cat("ETS sobre el log:", e1$method, "| parametros (alpha,beta,gamma,l,b,s0..s10):", length(e1$par), "\n")
cat("ETS sobre la serie cruda:", e2$method, "| parametros:", length(e2$par), "\n\n")

cat("[3] M11 · salvedad de la armonica: K elegido por AICc solo con el entrenamiento, y su RMSE\n")
obs <- as.numeric(window(AirPassengers, start = c(1959, 1)))
aiccs <- sapply(1:6, function(K) auto.arima(ent, xreg = fourier(ent, K = K), seasonal = FALSE,
                                           stepwise = FALSE, approximation = FALSE)$aicc)
cat("AICc con el entrenamiento (K = 1..6):", paste(round(aiccs, 2), collapse = " "), "\n")
K5 <- which.min(aiccs); cat("K elegido:", K5, "\n")
rm_K <- function(K) { f <- auto.arima(ent, xreg = fourier(ent, K = K), seasonal = FALSE, stepwise = FALSE, approximation = FALSE)
  p <- exp(as.numeric(forecast(f, xreg = fourier(ent, K = K, h = 24))$mean)); sqrt(mean((obs - p)^2)) }
cat(sprintf("RMSE con K = %d: %.2f | con K = 6: %.2f\n", K5, rm_K(K5), rm_K(6)))
