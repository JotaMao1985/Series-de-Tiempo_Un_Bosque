# Lector F · R: nobs de Arima() sobre el Nilo (d = 0, 1, 2) y k por defecto de adf.test con n = 144.
suppressMessages({library(forecast); library(tseries)})
cat("forecast", as.character(packageVersion("forecast")), " R", R.version.string, "\n")
print(sapply(0:2, function(d) Arima(Nile, order = c(1, d, 1))$nobs))
print(round(sapply(0:2, function(d) Arima(Nile, order = c(1, d, 1))$aicc), 3))
n <- length(log(AirPassengers)); cat("n =", n, " k por defecto = trunc((n-1)^(1/3)) =", trunc((n - 1)^(1/3)), "\n")
print(round(c(defecto = suppressWarnings(adf.test(log(AirPassengers)))$p.value,
              k12 = suppressWarnings(adf.test(log(AirPassengers), k = 12))$p.value), 4))
