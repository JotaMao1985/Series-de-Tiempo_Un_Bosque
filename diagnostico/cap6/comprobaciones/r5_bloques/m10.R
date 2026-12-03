library(forecast)
c(n = length(gold), huecos = sum(is.na(gold)))
y <- na.interp(gold)                        # sin estacion: interpolacion lineal

h <- 5; n <- length(y); T0 <- n - h - 59    # 60 origenes, 3h = 15 como minimo
metodos <- list(
  naive  = function(x) naive(x, h = h)$mean,
  deriva = function(x) rwf(x, h = h, drift = TRUE)$mean,
  media  = function(x) meanf(x, h = h)$mean,
  arima  = function(x) forecast(Arima(x, order = c(0, 1, 1)), h = h)$mean)
E <- lapply(metodos, function(f) t(sapply(T0:(n - h), function(T)
  y[(T + 1):(T + h)] - as.numeric(f(subset(y, end = T))))))
Q <- mean(abs(diff(as.numeric(subset(y, end = T0)))))      # escala: naive a un paso, m = 1

# (a) Una sola particion: los ultimos 5 dias, ordenados por la metrica fijada (MASE)
una <- sapply(metodos, function(f) {
  e <- y[(n - h + 1):n] - as.numeric(f(subset(y, end = n - h)))
  c(RMSE = sqrt(mean(e^2)), MASE = mean(abs(e)) / Q)
})
round(una[, order(una["MASE", ])], 3)

# (b) Origen movil: RMSE y MASE sobre los 60 origenes, tambien por MASE
movil <- sapply(E, function(e) c(RMSE = sqrt(mean(e^2)), MASE = mean(abs(e)) / Q))
round(movil[, order(movil["MASE", ])], 3)

# (c) Diebold-Mariano del ARIMA contra el naive (perdida absoluta, la del MASE)
sapply(c(h1 = 1, h5 = 5), function(k) round(dm.test(E$arima[, k], E$naive[, k], h = k,
       power = 1, varestimator = "bartlett")$p.value, 4))
