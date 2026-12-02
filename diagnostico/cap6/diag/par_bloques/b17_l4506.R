library(forecast)

winkler <- function(y, li, ls, nivel) {
  a <- 1 - nivel / 100
  (ls - li) + (2 / a) * ((li - y) * (y < li) + (y - ls) * (y > ls))
}

# tsCV solo devuelve errores puntuales: para el intervalo hay que recorrer
# los origenes a mano y guardar tambien las bandas.
evalua_intervalo <- function(y, ajusta, T0 = 72, h = 12) {
  dentro80 <- dentro95 <- w95 <- c()
  for (T in T0:(length(y) - h)) {
    tr <- subset(y, start = 1, end = T)
    fc <- ajusta(tr, h)
    real <- as.numeric(y)[(T + 1):(T + h)]
    dentro80 <- c(dentro80, real >= fc$lower[, 1] & real <= fc$upper[, 1])
    dentro95 <- c(dentro95, real >= fc$lower[, 2] & real <= fc$upper[, 2])
    w95 <- c(w95, winkler(real, fc$lower[, 2], fc$upper[, 2], 95))
  }
  round(c(cob80 = 100 * mean(dentro80), cob95 = 100 * mean(dentro95),
          winkler95 = mean(w95)), 4)
}

evalua_intervalo(AirPassengers, function(tr, h) forecast(
  Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0),
  h = h, level = c(80, 95)))
#>     cob80     cob95 winkler95
#>   91.6667   98.3607  104.1382

evalua_intervalo(AirPassengers, function(tr, h) snaive(tr, h = h, level = c(80, 95)))
#>     cob80     cob95 winkler95
#>   46.0383   93.4426  134.9568

# El naive estacional: catastrofico al 80 %, correcto al 95 %. La causa es
# el sesgo, no el ancho.
e <- tsCV(AirPassengers, function(y, h) snaive(y, h = h), h = 12, initial = 71)
eb <- e[which(rowSums(!is.na(e)) == 12), ]
round(c(sesgo_medio = mean(eb), rmse = sqrt(mean(eb^2)),
        relativo = mean(eb) / sqrt(mean(eb^2))), 4)
#> sesgo_medio        rmse    relativo
#>     38.6831     42.5500      0.9091

# El supuesto de normalidad, serie por serie
serie <- jsonlite::fromJSON("salidas/datos_series.json")$trm
trm <- ts(serie$valores, start = serie$inicio, frequency = 12)
round(c(airline = shapiro.test(residuals(Arima(AirPassengers, order = c(0,1,1),
          seasonal = c(0,1,1), lambda = 0)))$p.value,
        nilo = shapiro.test(residuals(Arima(Nile, order = c(1,1,1))))$p.value,
        trm  = shapiro.test(residuals(Arima(trm, order = c(0,1,0))))$p.value), 4)
#> airline    nilo     trm
#>  0.1674  0.7312  0.0006