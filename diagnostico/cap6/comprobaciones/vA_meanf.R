# Verificador A: de dónde sale la diferencia entre meanf y Arima(0,0,0)
suppressPackageStartupMessages(library(forecast))
b <- deparse(meanf); cat(grep("sqrt|qt", b, value = TRUE), sep = "\n")
x <- window(AirPassengers, end = c(1958, 12)); a <- Arima(x, order = c(0, 0, 0)); n <- length(x)
cat("sd", round(sd(x), 3), "| sigma Arima", round(sqrt(a$sigma2), 3),
    "| meanf semiancho = qt*sd*sqrt(1+1/n):", round(qt(.975, n - 1) * sd(x) * sqrt(1 + 1 / n), 2),
    "| Arima = 1.96*sigma:", round(qnorm(.975) * sqrt(a$sigma2), 2), "\n")
