library(tseries)
library(forecast)

# Los seis fallos, cada uno con la comprobacion que lo destapa.

# 1. Residual presentado como error de pronostico
fit <- Arima(AirPassengers, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0)
round(accuracy(fit)[1, "RMSE"], 4)                        #> [1] 10.155
# ...frente al 18.9154 del origen movil del Modulo 7. Factor 1.86.

# 2. AICc comparado entre distintos d: mirar SIEMPRE el n efectivo
sapply(0:2, function(d) Arima(Nile, order = c(1, d, 1))$nobs)
#> [1] 100  99  98
round(sapply(0:2, function(d) Arima(Nile, order = c(1, d, 1))$aicc), 4)
#> [1] 1282.499 1267.507 1276.951
# El "mejor" global de la rejilla completa es un (1,2,2) con AICc 1264.6024,
# calculado sobre 98 observaciones: no es comparable con los otros dos.

# 3. ADF sobre una serie estacional cruda
round(c(defecto = suppressWarnings(adf.test(log(AirPassengers)))$p.value,
        k12     = suppressWarnings(adf.test(log(AirPassengers), k = 12))$p.value), 4)
#> defecto     k12
#>  0.0100  0.7711
# Con k = 5 (el defecto, menor que m = 12) "rechaza" la raiz unitaria en una
# serie con tendencia y estacionalidad evidentes.

# 4. El MAPE sobre una serie que cruza el cero -> Modulo 4 (1093.2882 %)
# 5. Validacion cruzada aleatoria -> Modulo 6 (0.1351 frente a 12.8984)

# 6. El conjunto de prueba sin frecuencia cambia la definicion del MASE
tr <- window(AirPassengers, end = c(1958,12))
te <- window(AirPassengers, start = c(1959,1))
fc <- snaive(tr, h = 24)
round(c(ts = accuracy(fc, te)["Test set","MASE"],
        numeric = accuracy(fc, as.numeric(te))["Test set","MASE"]), 4)
#>      ts numeric
#>  2.4935  3.2153