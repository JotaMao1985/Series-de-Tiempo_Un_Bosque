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
