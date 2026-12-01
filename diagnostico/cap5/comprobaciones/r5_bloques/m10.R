library(forecast)
library(fpp3)                                   # us_gasoline viene en fpp3
y <- ts(us_gasoline$Barrels, frequency = 365.25 / 7, start = c(1991, 6))   # semanal: m = 52.18
c(n = length(y), m = round(frequency(y), 2))

# (a) y (b) regresion armonica: K se elige por AICc dentro de la familia
for (K in c(4, 8, 12, 16)) {
  f <- auto.arima(y, xreg = fourier(y, K = K), seasonal = FALSE)
  cat(sprintf("K = %2d  terminos = %2d  nobs = %d  AICc = %7.2f  %s\n", K, 2 * K, f$nobs, f$aicc, as.character(f)))
}
# (c) el SARIMA, con m redondeado a 52 (Arima() necesita un periodo entero)
y52 <- ts(as.numeric(y), frequency = 52)
s <- Arima(y52, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 52))
round(c(AICc = s$aicc, nobs = s$nobs), 2)
