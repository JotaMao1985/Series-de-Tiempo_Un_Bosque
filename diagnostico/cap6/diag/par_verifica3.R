# Complementos: (1) la referencia naive fuera de muestra sobre los log-retornos de la TRM (quiz cap6 item 3,
# auditoria paso 9); (2) si adf.test(log(AirPassengers)) emite aviso (auditoria, "sin ningun aviso").
suppressMessages({library(forecast); library(tseries)})
d <- read.csv("../../../Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")
trm <- ts(d$trm, start = c(2015, 1), frequency = 12)
ret <- diff(log(trm)) * 100; n <- length(ret)
tr <- subset(ret, start = 1, end = n - 24); te <- as.numeric(ret)[(n - 23):n]
cat("MAE fuera de muestra (24 meses) · media:", round(mean(abs(te - mean(tr))), 4),
    "| naive:", round(mean(abs(te - as.numeric(tail(tr, 1)))), 4),
    "| naive un paso (y_{t-1}):", round(mean(abs(te - c(tail(as.numeric(tr), 1), te[-24]))), 4), "\n")
cat("Q (MAE naive un paso dentro del entrenamiento):", round(mean(abs(diff(as.numeric(tr)))), 4), "\n")
cat("Autocorrelacion de orden 1 de los retornos de entrenamiento:", round(acf(as.numeric(tr), plot = FALSE)$acf[2], 4), "\n")
w <- NULL; withCallingHandlers(adf.test(log(AirPassengers)), warning = function(x) { w <<- conditionMessage(x); invokeRestart("muffleWarning") })
cat("aviso de adf.test(log(AirPassengers)):", if (is.null(w)) "ninguno" else w, "\n")
