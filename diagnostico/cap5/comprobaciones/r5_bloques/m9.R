library(forecast)
library(fpp3)                                   # canadian_gas viene en fpp3
y <- ts(canadian_gas$Volume, start = c(1960, 1), frequency = 12)   # miles de millones de m3
x <- log(monthdays(y))                          # log(dias del mes)
airline <- list(order = c(0, 1, 1), period = 12)
f0 <- Arima(log(y), order = c(0, 1, 1), seasonal = airline)
f1 <- Arima(log(y), order = c(0, 1, 1), seasonal = airline, xreg = x)

# (a) el coeficiente y sus dos contrastes
b <- coef(f1)[["xreg"]]; ee <- sqrt(diag(f1$var.coef))[["xreg"]]
round(c(beta = b, ee = ee, t_beta0 = b / ee, t_beta1 = (b - 1) / ee), 4)
# (b) el AICc, comparable: mismos d y D
round(c(sin_dias = f0$aicc, con_dias = f1$aicc, mejora = f0$aicc - f1$aicc), 2)
# (c) el diagnostico, y el mismo beta con otro modelo para el error
signif(Box.test(residuals(f1), lag = 24, type = "Ljung-Box", fitdf = 2)$p.value, 3)
as.character(auto.arima(log(y), xreg = x))     # el error que elige auto.arima() con el regresor
g <- Arima(log(y), order = c(2, 1, 1), seasonal = list(order = c(2, 1, 1), period = 12), xreg = x)
round(c(beta = coef(g)[["xreg"]], ee = sqrt(diag(g$var.coef))[["xreg"]]), 4)
signif(Box.test(residuals(g), lag = 24, type = "Ljung-Box", fitdf = 6)$p.value, 3)
