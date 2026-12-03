library(forecast)
uc <- fpp3::us_change                       # variacion porcentual trimestral, EE. UU.
uc <- uc[order(uc$Quarter), ]
y <- ts(uc$Consumption, start = c(1970, 1), frequency = 4)
length(y); end(y); round(range(y), 2)

# (a) El preregistro, fijado ANTES de mirar la prueba
h <- 8; n <- length(y); T0 <- n - h - 59    # 60 origenes >= 3h = 24
c(T0 = T0, origenes = n - h - T0 + 1)
orden <- arimaorder(auto.arima(subset(y, end = T0)))   # el orden sale SOLO del primer entrenamiento
orden

metodos <- list(
  media  = function(x) meanf(x, h = h)$mean,
  naive  = function(x) naive(x, h = h)$mean,
  deriva = function(x) rwf(x, h = h, drift = TRUE)$mean,
  modelo = function(x) forecast(Arima(x, order = orden, include.mean = TRUE), h = h)$mean)

Q <- mean(abs(diff(as.numeric(subset(y, end = T0)))))   # escala del MASE: naive a un paso, m = 1

# (b) Una sola particion: los ultimos 8 trimestres, por RMSE y por MASE
te <- as.numeric(y)[(n - h + 1):n]
e_part <- lapply(metodos, function(f) te - as.numeric(f(subset(y, end = n - h))))
round(sort(sapply(e_part, function(e) sqrt(mean(e^2)))), 4)
round(sort(sapply(e_part, function(e) mean(abs(e)) / Q)), 4)

# ...y el origen movil: 60 origenes, ventana expansiva
E <- lapply(metodos, function(f) t(sapply(T0:(n - h), function(T)
  as.numeric(y)[(T + 1):(T + h)] - as.numeric(f(subset(y, end = T))))))
round(sort(sapply(E, function(e) sqrt(mean(e^2)))), 4)
round(sort(sapply(E, function(e) mean(abs(e)) / Q)), 4)

# (c) Diebold-Mariano del modelo contra la mejor referencia, con la perdida del MASE
sapply(c(h1 = 1, h4 = 4, h8 = 8), function(k) round(dm.test(E$modelo[, k], E$media[, k], h = k,
       power = 1, varestimator = "bartlett")$p.value, 4))
