library(forecast)
library(fpp3)                                   # aus_retail viene en tsibbledata, que carga fpp3
s <- aus_retail |> filter(State == "South Australia",
                          Industry == "Cafes, restaurants and takeaway food services")
y <- ts(s$Turnover, start = c(1982, 4), frequency = 12)   # millones de dolares australianos
z <- log(y); length(z)

# (a) d en el orden del Modulo 3, para cada D; y la rejilla de cada uno (d + D = 1: con deriva)
c(d_si_D0 = ndiffs(z), d_si_D1 = ndiffs(diff(z, lag = 12)))
rejilla <- function(d, D) {
  r <- data.frame()
  for (p in 0:2) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
    f <- tryCatch(Arima(z, order = c(p, d, q), seasonal = list(order = c(P, D, Q), period = 12),
                        include.drift = TRUE, method = "ML"), error = function(e) NULL)
    if (is.null(f)) next
    r <- rbind(r, data.frame(modelo = sprintf("(%d,%d,%d)(%d,%d,%d)", p, d, q, P, D, Q), AICc = round(f$aicc, 2),
      nobs = f$nobs, LB24 = round(Box.test(residuals(f), lag = 24, type = "Ljung-Box", fitdf = p + q + P + Q)$p.value, 4)))
  }
  r[order(r$AICc), ]
}
r0 <- rejilla(1, 0); r1 <- rejilla(0, 1)
head(r0, 3); head(r1, 3)
c(pasan_LB_D0 = sum(r0$LB24 > 0.05), de = nrow(r0))

# (b) por que el ganador con D = 0 se parece tanto al de D = 1: su Phi estacional
f0 <- Arima(z, order = c(2, 1, 0), seasonal = list(order = c(1, 0, 1), period = 12), include.drift = TRUE)
round(c(Phi = coef(f0)[["sar1"]], ee = sqrt(f0$var.coef["sar1", "sar1"]),
        distancia_a_1 = (1 - coef(f0)[["sar1"]]) / sqrt(f0$var.coef["sar1", "sar1"])), 4)

# (c) los dos ganadores, fuera de muestra: entrenar hasta 2016-12, medir 2017-2018
tr <- window(y, end = c(2016, 12)); te <- window(y, start = c(2017, 1))
p0 <- forecast(Arima(tr, order = c(2, 1, 0), seasonal = list(order = c(1, 0, 1), period = 12),
                     include.drift = TRUE, lambda = 0), h = length(te))
p1 <- forecast(Arima(tr, order = c(1, 0, 2), seasonal = list(order = c(1, 1, 1), period = 12),
                     include.drift = TRUE, lambda = 0), h = length(te))
round(c(meses = length(te), RMSE_D0 = sqrt(mean((te - p0$mean)^2)), RMSE_D1 = sqrt(mean((te - p1$mean)^2))), 2)
