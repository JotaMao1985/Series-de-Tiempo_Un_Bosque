library(forecast)
y <- woolyrnq                       # hilo de lana, toneladas por trimestre (m = 4)
f <- Arima(y, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 4))
th <- coef(f)[["ma1"]]; Th <- coef(f)[["sma1"]]
round(c(theta = th, Theta = Th, sigma = sqrt(f$sigma2)), 4)
round(Box.test(residuals(f), lag = 8, type = "Ljung-Box", fitdf = 2)$p.value, 4)   # 2m = 8

# (a) pesos psi: (1-B)(1-B^4) = 1 - B - B^4 + B^5 a la izquierda; el MA, ya multiplicado
psi <- c(1, ARMAtoMA(ar = c(1, 0, 0, 1, -1), ma = c(th, 0, 0, Th, th * Th), lag.max = 8))
round(setNames(psi, paste0("psi", 0:8)), 4)

# (b) sigma_h desde los psi, y la misma cifra que usa forecast() para su intervalo
sig_h <- sqrt(f$sigma2 * cumsum(psi^2))[1:8]
fc <- forecast(f, h = 8, level = 95)
round(rbind(desde_psi = sig_h, forecast = (fc$upper[, 1] - fc$mean) / qnorm(0.975)), 1)

# (c) cocientes: el primer anio frente a la caminata, y el salto al cruzar m
round(c(s4_s1 = sig_h[4] / sig_h[1], caminata = sqrt(4), s5_s4 = sig_h[5] / sig_h[4], s4_s3 = sig_h[4] / sig_h[3]), 4)
