library(forecast)
c(n = length(gold), huecos = sum(is.na(gold)))
#>      n huecos 
#>   1108     34 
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

# (a) Una sola particion: los ultimos 5 dias
round(sort(sapply(metodos, function(f)
  sqrt(mean((y[(n - h + 1):n] - as.numeric(f(subset(y, end = n - h))))^2)))), 2)
#>  media  naive  arima deriva 
#>   7.42   8.85   9.07   9.11 

# (b) Origen movil: RMSE y MASE sobre los 60 origenes
round(sapply(E, function(e) c(RMSE = sqrt(mean(e^2)), MASE = mean(abs(e)) / Q)), 3)
#>      naive deriva media arima
#> RMSE 5.161  5.249 8.025 5.215
#> MASE 1.296  1.317 2.073 1.330

# (c) Diebold-Mariano del ARIMA contra el naive (perdida absoluta, la del MASE)
sapply(c(h1 = 1, h5 = 5), function(k) round(dm.test(E$arima[, k], E$naive[, k], h = k,
       power = 1, varestimator = "bartlett")$p.value, 4))
#>  h1.DM  h5.DM 
#> 0.4398 0.9985 