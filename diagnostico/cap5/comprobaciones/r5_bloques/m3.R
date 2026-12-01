library(forecast)
library(fpp3)                                  # ny_childcare viene en fpp3
y <- ts(ny_childcare$Count, start = c(1990, 1), frequency = 12)   # miles de empleados
length(y)

# (a) D: las dos pruebas de nsdiffs() y la ACF de la serie ya sin tendencia
c(seas = nsdiffs(y), ocsb = nsdiffs(y, test = "ocsb"))
round(Acf(diff(y), lag.max = 36, plot = FALSE)$acf[c(13, 25, 37)], 3)   # rezagos 12, 24 y 36
round(1.96 / sqrt(length(y) - 1), 3)                                     # banda

# (b) d, sobre la serie ya diferenciada estacionalmente
ndiffs(diff(y, lag = 12))
round(mean(diff(y, lag = 12)), 2)   # la tendencia, convertida en una constante: la deriva

# (c) el mismo modelo con D = 1 (con deriva, porque d + D = 1) y con D = 2: distancia de Theta a -1, en e.e.
for (D in 1:2) {
  f <- Arima(y, order = c(1, 0, 1), seasonal = list(order = c(0, D, 1), period = 12), include.drift = (D == 1))
  Th <- coef(f)[["sma1"]]; ee <- sqrt(diag(f$var.coef))[["sma1"]]
  print(round(c(D = D, Theta = Th, ee = ee, distancia = (Th + 1) / ee, nobs = f$nobs), 4))
}
# sin la deriva, con D = 1: el AR la imita con un phi casi 1, y el AICc empeora (mismos d y D: se compara)
f1 <- Arima(y, order = c(1, 0, 1), seasonal = list(order = c(0, 1, 1), period = 12), include.drift = TRUE)
f1s <- Arima(y, order = c(1, 0, 1), seasonal = list(order = c(0, 1, 1), period = 12))
round(c(phi_con_deriva = coef(f1)[["ar1"]], phi_sin_deriva = coef(f1s)[["ar1"]], AICc_sin_menos_con = f1s$aicc - f1$aicc), 4)
