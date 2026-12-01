library(forecast)
library(fpp3)                                   # us_employment viene en fpp3
s <- us_employment |> filter(Title == "Mining and Logging: Coal Mining", !is.na(Employed))
y <- ts(s$Employed, start = c(1985, 1), frequency = 12)
length(y); s$Month[c(1, nrow(s))]

# (a) la prueba automatica, con las dos versiones
c(seas = nsdiffs(y), ocsb = nsdiffs(y, test = "ocsb"))
# (b) el correlograma de la serie sin tendencia
round(Acf(diff(y), lag.max = 36, plot = FALSE)$acf[c(13, 25, 37)], 4)   # rezagos 12, 24, 36
round(1.96 / sqrt(length(y) - 1), 4)                                     # banda
# (c) el ajuste forzado: un SAR(1) sobre la caminata, su t y su AICc
g <- Arima(y, order = c(0, 1, 0), seasonal = list(order = c(1, 0, 0), period = 12))
round(c(Phi = coef(g)[[1]], ee = sqrt(g$var.coef[1, 1]), t = coef(g)[[1]] / sqrt(g$var.coef[1, 1])), 4)
round(c(forzado = g$aicc, sin_parte_estacional = Arima(y, order = c(0, 1, 0))$aicc), 2)
as.character(auto.arima(y, stepwise = FALSE, approximation = FALSE))
