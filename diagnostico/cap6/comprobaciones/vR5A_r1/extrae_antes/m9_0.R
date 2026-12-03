library(forecast)
av <- fpp3::aus_vehicle_sales
x <- av[av$Type == "Other", ]; x <- x[order(x$Month), ]
y <- ts(x$Count, start = c(1994, 1), frequency = 12)
h <- 12; n <- length(y); T0 <- n - h - 59     # 60 origenes

winkler <- function(y, l, u, alfa) (u - l) + (2 / alfa) * ((l - y) * (y < l) + (y - u) * (y > u))
mide <- function(pronostica) {
  r <- t(sapply(T0:(n - h), function(T) {
    tr <- ts(y[1:T], start = c(1994, 1), frequency = 12)
    fc <- pronostica(tr); real <- y[(T + 1):(T + h)]   # columnas: 80 % y 95 %
    c(cob80 = mean(real >= fc$lower[, 1] & real <= fc$upper[, 1]),
      cob95 = mean(real >= fc$lower[, 2] & real <= fc$upper[, 2]),
      ancho95 = mean(fc$upper[, 2] - fc$lower[, 2]),
      winkler95 = mean(winkler(real, fc$lower[, 2], fc$upper[, 2], 0.05)),
      sesgo = mean(real - fc$mean))
  }))
  colMeans(r) * c(100, 100, 1, 1, 1)
}
round(rbind(
  snaive = mide(function(tr) snaive(tr, h = h, level = c(80, 95))),
  tslm   = mide(function(tr) forecast(tslm(tr ~ trend + season), h = h, level = c(80, 95)))), 1)
#>        cob80 cob95 ancho95 winkler95  sesgo
#> snaive  74.2  94.2  7198.2    9130.8  775.3
#> tslm    73.5  97.1  6234.6    7088.6 -703.2