library(forecast)
ap <- tsibbledata::aus_production           # produccion trimestral de Australia
ap <- ap[order(ap$Quarter), ]
y <- ts(ap$Beer, start = c(1956, 1), frequency = 4)    # cerveza, en megalitros
length(y); end(y)
#> [1] 218
#> [1] 2010    2

# Origen movil: h = 8, 24 origenes (3h), ventana expansiva
h <- 8; n <- length(y); T0 <- n - h - 23
Q <- mean(abs(diff(as.numeric(subset(y, end = T0)), lag = 4)))   # escala: naive estacional, m = 4
metodos <- list(media = function(x) meanf(x, h = h)$mean, naive = function(x) naive(x, h = h)$mean,
                snaive = function(x) snaive(x, h = h)$mean,
                deriva = function(x) rwf(x, h = h, drift = TRUE)$mean)

# (a) MAE, MAPE y MASE de las cuatro referencias sobre los 24 x 8 errores
round(t(sapply(metodos, function(f) {
  r <- t(sapply(T0:(n - h), function(T) {
    real <- y[(T + 1):(T + h)]; e <- real - as.numeric(f(subset(y, end = T)))
    c(e, 100 * abs(e / real))
  }))
  e <- r[, 1:h]; ape <- r[, h + 1:h]
  c(MAE = mean(abs(e)), MAPE = mean(ape), MASE = mean(abs(e)) / Q)
})), 2)
#>          MAE MAPE MASE
#> media  27.16 6.08 1.69
#> naive  40.20 9.34 2.51
#> snaive 13.78 3.22 0.86
#> deriva 40.89 9.54 2.55

# (b) Cuanto se mueve la serie respecto de su nivel en el tramo evaluado
evaluado <- as.numeric(y)[(T0 + 1):n]
round(c(minimo = min(evaluado), maximo = max(evaluado), media = mean(evaluado),
        recorrido_sobre_nivel = 100 * (max(evaluado) - min(evaluado)) / mean(evaluado)), 1)
#>                minimo                maximo                 media recorrido_sobre_nivel 
#>                 374.0                 506.0                 427.3                  30.9 
