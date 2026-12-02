# Diagnóstico cap. 6 · ¿«los diez pasos se ejecutan sin ningún error ni aviso»? (enunciado del taller, M11)
# Se capturan los avisos de los pasos que producen cifra: 2 (rejilla del Nilo), 3 (adf.test), 5, 8.
#   Rscript diagnostico/cap6/diag/ejercicios_taller_avisos.R > diagnostico/cap6/diag/ejercicios_taller_avisos.out 2>&1
suppressPackageStartupMessages({ library(forecast); library(tseries) })
avisos <- function(expr) { w <- character(0)
  v <- withCallingHandlers(expr, warning = function(x) { w <<- c(w, conditionMessage(x)); invokeRestart("muffleWarning") })
  list(valor = v, avisos = w) }
ap <- AirPassengers; nilo <- Nile
z <- avisos({ G <- expand.grid(p = 0:2, d = 0:2, q = 0:2); sapply(seq_len(nrow(G)), function(i) Arima(nilo, order = unlist(G[i, ]))$aicc) })
cat("Paso 2 · rejilla de 27 modelos: avisos =", length(z$avisos), if (length(z$avisos)) paste(unique(z$avisos), collapse = " | ") else "", "\n")
z <- avisos(adf.test(log(ap)))
cat("Paso 3 · adf.test(log(ap)): p =", z$valor$p.value, "| avisos =", length(z$avisos), "|", paste(z$avisos, collapse = " | "), "\n")
z <- avisos(accuracy(Arima(ap, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0))[, "RMSE"])
cat("Paso 5 · accuracy(fit): avisos =", length(z$avisos), "\n")
z <- avisos({ tr <- window(ap, end = c(1958, 12)); te <- window(ap, start = c(1959, 1)); accuracy(snaive(tr, h = 24), as.numeric(te))[, "MASE"] })
cat("Paso 8 · accuracy(fc, as.numeric(te)): avisos =", length(z$avisos), "\n")
z <- avisos(checkresiduals(Arima(ap, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0), plot = FALSE))
cat("Paso 4 · checkresiduals: grados de libertad que usa el Ljung–Box =", z$valor$parameter, "(lag", 24, "menos 2 coeficientes) | avisos =", length(z$avisos), "\n")
