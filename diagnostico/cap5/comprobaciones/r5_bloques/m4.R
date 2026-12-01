library(forecast)
set.seed(2026)
# Un SARIMA(0,0,1)(1,0,0)_12 con theta = 0.5 y Phi = 0.6, escrito como ARMA ya multiplicado
y <- ts(arima.sim(list(ar = c(rep(0, 11), 0.6), ma = 0.5), n = 240), frequency = 12)

# (a) ACF y PACF muestrales en los rezagos que importan
k <- c(1, 2, 3, 11, 12, 13, 24, 36)
a <- Acf(y, lag.max = 36, plot = FALSE)$acf[k + 1]
p <- Pacf(y, lag.max = 36, plot = FALSE)$acf[k]
rbind(rezago = k, ACF = round(a, 3), PACF = round(p, 3))
round(1.96 / sqrt(length(y)), 3)   # banda

# (c) el modelo propuesto, frente a los valores verdaderos
f <- Arima(y, order = c(0, 0, 1), seasonal = list(order = c(1, 0, 0), period = 12), include.mean = FALSE)
round(cbind(estimado = coef(f), ee = sqrt(diag(f$var.coef)), verdadero = c(0.5, 0.6)), 4)
round(Box.test(residuals(f), lag = 24, type = "Ljung-Box", fitdf = 2)$p.value, 4)
