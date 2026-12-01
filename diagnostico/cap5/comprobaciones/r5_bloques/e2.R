library(forecast)
# La serie del enunciado: un airline simulado, theta = -0.4 y Theta = -0.6, ocho anios de meses
set.seed(11)
e <- rnorm(96 + 13)
w <- e[14:109] - 0.4 * e[13:108] - 0.6 * e[2:97] + 0.24 * e[1:96]   # (1 - 0.4B)(1 - 0.6B^12) e_t
y <- diffinv(diffinv(w, lag = 1), lag = 12, xi = 100 + 10 * sin(2 * pi * (1:12) / 12))
y <- ts(y[-(1:13)], start = c(2017, 1), frequency = 12)
c(n = length(y), tope_T5 = floor(length(y) / 5))

# (a) camino 1: ndiffs primero, nsdiffs despues
d_a <- ndiffs(y); d_a
D_a <- nsdiffs(y); D_a              # sobre la serie sin diferenciar, porque d_a = 0
# (a) camino 2: nsdiffs primero, ndiffs sobre la serie ya diferenciada estacionalmente
D_b <- nsdiffs(y); d_b <- ndiffs(diff(y, lag = 12)); c(D_b = D_b, d_b = d_b)

# (b) los dos modelos, con q = Q = 1, y lo que si se puede comparar: el diagnostico
fa <- Arima(y, order = c(0, d_a, 1), seasonal = list(order = c(0, D_a, 1), period = 12))
fb <- Arima(y, order = c(0, d_b, 1), seasonal = list(order = c(0, D_b, 1), period = 12))
round(c(a = Box.test(residuals(fa), lag = 19, type = "Ljung-Box", fitdf = 2)$p.value,
        b = Box.test(residuals(fb), lag = 19, type = "Ljung-Box", fitdf = 2)$p.value), 4)
# con deriva, que es lo que pide d + D = 1 en el camino (a), tampoco pasa
fa2 <- Arima(y, order = c(0, d_a, 1), seasonal = list(order = c(0, D_a, 1), period = 12), include.drift = TRUE)
signif(Box.test(residuals(fa2), lag = 19, type = "Ljung-Box", fitdf = 2)$p.value, 3)
round(rbind(a = coef(fa), b = coef(fb)), 4)
round(c(aicc_a = fa$aicc, nobs_a = fa$nobs, aicc_b = fb$aicc, nobs_b = fb$nobs), 2)

# (c) la serie diferenciada no depende del orden de las restas
max(abs(diff(diff(y, lag = 12)) - diff(diff(y), lag = 12)))
