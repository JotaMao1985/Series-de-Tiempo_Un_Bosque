library(forecast)
tb <- fpp3::aus_tobacco                # gasto trimestral en tabaco, por estado
x <- tb[tb$State == "VIC", ]; x <- x[order(x$Quarter), ]
y <- ts(x$Expenditure, start = c(1985, 3), frequency = 4)   # miles de millones, precios constantes
c(n = length(y), min = min(y), max = max(y))
#>       n     min     max 
#> 154.000   1.218   5.868 
# Paso 1. Mirar la serie y su correlograma
plot(y); Acf(log(y), lag.max = 16)
# Paso 2. Separar los dos ultimos anos como prueba
tr <- window(y, end = c(2021, 4)); te <- window(y, start = c(2022, 1))
c(length(tr), length(te))
#> [1] 146   8
# Paso 3. Rejilla sobre el entrenamiento y el menor AICc
rejilla <- expand.grid(p = 0:2, d = 0:1, q = 0:2, P = 0:1, Q = 0:1)
rejilla$aicc <- apply(rejilla, 1, function(o) Arima(tr, order = o[1:3],
  seasonal = c(o[4], 1, o[5]), lambda = 0, include.drift = o[2] == 0)$aicc)
rejilla[which.min(rejilla$aicc), ]
#>    p d q P Q      aicc
#> 45 2 0 1 0 1 -581.3428
fit <- Arima(tr, order = c(2, 0, 1), seasonal = c(0, 1, 1), lambda = 0, include.drift = TRUE)
# Paso 4. Diagnostico de los residuales
round(Box.test(residuals(fit), lag = 8, type = "Ljung-Box", fitdf = length(coef(fit)))$p.value, 4)
#> [1] 0.3962
# -> "p > 0.05: los residuales son ruido blanco"
# Paso 5. Exactitud del modelo
round(accuracy(fit)[, "RMSE"], 4)
#> [1] 0.111
# -> "el modelo pronostica con un error tipico de 0.11 miles de millones"
# Paso 6. Comparar con la referencia en la prueba
fc <- forecast(fit, h = 8); sn <- snaive(tr, h = 8)
round(c(modelo = accuracy(fc, te)["Test set", "RMSE"], snaive = accuracy(sn, te)["Test set", "RMSE"]), 4)
#> modelo snaive 
#> 0.1391 0.3000 
# -> "el modelo le gana al naive estacional: es el que se usa"
# Paso 7. Afinar: los 36 modelos con d = 1, juzgados en la prueba
con_d1 <- rejilla[rejilla$d == 1, 1:5]
con_d1$rmse <- apply(con_d1, 1, function(o) accuracy(forecast(Arima(tr, order = o[1:3],
  seasonal = c(o[4], 1, o[5]), lambda = 0), h = 8), te)["Test set", "RMSE"])
con_d1[which.min(con_d1$rmse), ]
#>    p d q P Q       rmse
#> 22 0 1 0 1 0 0.04054433
# -> "con el (0,1,0)(1,1,0) el error esperado baja a 0.04"
# Paso 8. El MAPE, para quien lee en porcentaje
round(accuracy(fc, te)["Test set", "MAPE"], 2)
#> [1] 9.69
# Paso 9. El MASE
round(accuracy(fc, as.numeric(te))["Test set", "MASE"], 4)
#> [1] 0.6488
# Paso 10. Pronostico de los dos anos siguientes, con su abanico
final <- forecast(Arima(y, order = c(2, 0, 1), seasonal = c(0, 1, 1), lambda = 0,
                        include.drift = TRUE), h = 8, level = c(80, 95))
plot(final)
# Las comprobaciones, con los objetos del analisis (y, tr, te, rejilla, fit, fc)

# Paso 3: el AICc solo se compara dentro de un mismo d
aggregate(aicc ~ d, data = rejilla, FUN = min)
#>   d      aicc
#> 1 0 -581.3428
#> 2 1 -578.3032
sapply(0:1, function(d) Arima(tr, order = c(2, d, 1), seasonal = c(0, 1, 1), lambda = 0,
                              include.drift = d == 0)$nobs)
#> [1] 142 141
nsdiffs(log(tr)); ndiffs(diff(log(tr), lag = 4))    # el orden del Capitulo 5: primero D, luego d
#> [1] 1
#> [1] 1

# Paso 4: se descuentan los parametros ARMA, p + q + P + Q = 4; la deriva no
round(Box.test(residuals(fit), lag = 8, type = "Ljung-Box", fitdf = 4)$p.value, 4)
#> [1] 0.5628

# Pasos 5, 6 y 7: el error de pronostico desde 40 origenes, h = 8
h <- 8; n <- length(y); T0 <- n - h - 39
errores <- function(f) t(sapply(T0:(n - h), function(T)
  y[(T + 1):(T + h)] - as.numeric(f(subset(y, end = T)))))
e_modelo <- errores(function(z) forecast(Arima(z, order = c(2, 0, 1), seasonal = c(0, 1, 1),
                                               lambda = 0, include.drift = TRUE), h = h)$mean)
e_snaive <- errores(function(z) snaive(z, h = h)$mean)
e_elegido <- errores(function(z) forecast(Arima(z, order = c(0, 1, 0), seasonal = c(1, 1, 0),
                                                lambda = 0), h = h)$mean)
round(sapply(list(modelo = e_modelo, snaive = e_snaive, elegido_en_la_prueba = e_elegido),
             function(e) sqrt(mean(e^2))), 4)
#>               modelo               snaive elegido_en_la_prueba 
#>               0.1671               0.2628               0.1668 

# Paso 9: con la prueba como ts, la escala es la del naive estacional
round(accuracy(fc, te)["Test set", "MASE"], 4)
#> [1] 0.8154
