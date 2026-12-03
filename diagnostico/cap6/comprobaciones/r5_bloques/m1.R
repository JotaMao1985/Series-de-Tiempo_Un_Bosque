library(forecast)
length(gas); start(gas); end(gas)

# (a) El airline sobre log(gas), ajustado con TODA la serie: residuales
fit <- Arima(gas, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)
round(accuracy(fit)[, "RMSE"], 2)

# (b) Tres origenes: se entrena hasta diciembre de cada ano y se pronostican
# los 12 meses siguientes, que el modelo no vio
cortes <- t(sapply(c(1985, 1989, 1993), function(a) {
  tr <- window(gas, end = c(a, 12))
  te <- window(gas, start = c(a + 1, 1), end = c(a + 1, 12))
  f  <- Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)
  a2 <- accuracy(forecast(f, h = 12), te)
  c(origen = a, residual = a2["Training set", "RMSE"], pronostico = a2["Test set", "RMSE"],
    razon = a2["Test set", "RMSE"] / a2["Training set", "RMSE"])
}))
round(cortes, 2)
