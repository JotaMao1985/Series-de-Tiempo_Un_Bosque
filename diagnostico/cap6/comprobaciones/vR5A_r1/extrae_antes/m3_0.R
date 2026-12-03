library(forecast)
av <- fpp3::aus_vehicle_sales               # ventas mensuales de vehiculos nuevos
x <- av[av$Type == "Passenger", ]; x <- x[order(x$Month), ]
y <- as.numeric(x$Count)
length(y); as.Date(range(x$Month))
#> [1] 288
#> [1] "1994-01-01" "2017-12-01"

# 60 origenes, h = 12: los dos metodos no estiman nada que optimizar, asi que
# basta un bucle
h <- 12; T0 <- length(y) - h - 59
err <- function(metodo) t(sapply(T0:(length(y) - h), function(T) {
  tr <- y[1:T]; real <- y[(T + 1):(T + h)]
  p <- if (metodo == "media") rep(mean(tr), h) else rep(tr[T], h)
  real - p
}))
E <- list(media = err("media"), naive = err("naive"))

# (a) Las dos metricas, agregadas sobre los 720 errores
round(sapply(E, function(e) c(RMSE = sqrt(mean(e^2)), MAE = mean(abs(e)))))
#>      media naive
#> RMSE  6174  6487
#> MAE   5135  4975

# (b) Origen por origen: cuantas veces nombran ganadores distintos
rmse_o <- sapply(E, function(e) sqrt(rowMeans(e^2)))
mae_o <- sapply(E, function(e) rowMeans(abs(e)))
sum((rmse_o[, "media"] < rmse_o[, "naive"]) != (mae_o[, "media"] < mae_o[, "naive"]))
#> [1] 3

# (c) La forma de los errores de cada uno
round(sapply(E, function(e) quantile(abs(e), c(0.5, 0.9, 1))))
#>      media naive
#> 50%   4587  3930
#> 90%  10920 10830
#> 100% 14100 21685