# Lector B · M4: ¿el denominador |y|+|yhat| se acerca a cero en el ejemplo de la TRM (pronóstico de la media)?
suppressMessages(library(forecast))
trm <- ts(read.csv("Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")$trm, start = c(2015, 1), frequency = 12)
ret <- diff(log(trm)) * 100
n <- length(ret); tr <- subset(ret, start = 1, end = n - 24); te <- as.numeric(ret)[(n - 23):n]
p <- as.numeric(meanf(tr, h = 24)$mean)
cat("pronóstico de la media (constante):", round(p[1], 4), "\n")
cat("denominador |y|+|yhat|: mínimo", round(min(abs(te) + abs(p)), 4), "· mediana", round(median(abs(te) + abs(p)), 4), "\n")
cat("denominador del MAPE |y|: mínimo", round(min(abs(te)), 4), "\n")
cat("meses de prueba con |y| < 0.1:", sum(abs(te) < 0.1), "\n")
cat("sMAPE por mes: máximo", round(max(200 * abs(te - p) / (abs(te) + abs(p))), 2), "· mínimo", round(min(200 * abs(te - p) / (abs(te) + abs(p))), 2), "\n")
