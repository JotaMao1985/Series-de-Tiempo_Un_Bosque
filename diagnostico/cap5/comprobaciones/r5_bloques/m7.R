library(forecast)
y <- wineind                        # ventas de vino en botellas de hasta un litro (la ayuda no da la unidad)
f <- Arima(y, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12), lambda = 0)
round(coef(f), 4)
round(Box.test(residuals(f), lag = 24, type = "Ljung-Box", fitdf = 2)$p.value, 4)

# (a) y (b) el pronostico a 12 y 24 meses: mediana, intervalo al 95 % y media
med <- forecast(f, h = 24, level = 95)                 # deshace el logaritmo: mediana
med_ <- forecast(f, h = 24, level = 95, biasadj = TRUE) # aproximacion de la media
h <- c(12, 24)
round(data.frame(h = h, inferior = med$lower[h], mediana = med$mean[h], superior = med$upper[h],
                 abajo = med$mean[h] - med$lower[h], arriba = med$upper[h] - med$mean[h],
                 media = med_$mean[h]))

# (c) la media exacta, desde la escala logaritmica: exp(mu + sigma_h^2 / 2)
fl <- forecast(Arima(log(y), order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12)),
               h = 24, level = 95)
s_h <- (fl$upper[, 1] - fl$mean) / qnorm(0.975)
round(exp(fl$mean[h] + s_h[h]^2 / 2))
