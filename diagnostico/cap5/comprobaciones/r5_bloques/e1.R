library(forecast)
library(fpp3)                                   # PBS viene en tsibbledata, que carga fpp3
a10 <- PBS |> filter(ATC2 == "A10") |> summarise(Cost = sum(Cost))
unique(PBS$ATC2_desc[PBS$ATC2 == "A10"])
y <- ts(a10$Cost, start = c(1991, 7), frequency = 12)   # dolares australianos por mes
c(n = length(y), lambda_BoxCox = round(BoxCox.lambda(y), 3))
z <- log(y)

# --- (a) D y luego d ----------------------------------------------------------
c(seas = nsdiffs(z), ocsb = nsdiffs(z, test = "ocsb"))
round(Acf(diff(z), lag.max = 36, plot = FALSE)$acf[c(13, 25, 37)], 3)   # 12, 24, 36 de la serie sin tendencia
ndiffs(diff(z, lag = 12))                                              # d, sobre la serie ya sin estacion

# --- (b) la rejilla con d = 0 y D = 1 fijos (con deriva, porque d + D = 1) -----
rej <- data.frame()
for (p in 0:3) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
  f <- tryCatch(Arima(z, order = c(p, 0, q), seasonal = list(order = c(P, 1, Q), period = 12),
                      include.drift = TRUE, method = "ML"), error = function(e) NULL)
  if (is.null(f)) next
  rej <- rbind(rej, data.frame(modelo = sprintf("(%d,0,%d)(%d,1,%d)", p, q, P, Q), k = p + q + P + Q,
    AICc = round(f$aicc, 2), BIC = round(f$bic, 2), nobs = f$nobs,
    LB24 = round(Box.test(residuals(f), lag = 24, type = "Ljung-Box", fitdf = p + q + P + Q)$p.value, 4)))
}
rej <- rej[order(rej$AICc), ]
nrow(rej); head(rej, 4)
rej$modelo[which.min(rej$BIC)]                  # el mejor por BIC
sum(rej$LB24 > 0.05)                            # cuantos pasan Ljung-Box(24) al 5 %

# --- (c) el elegido, su senal de vuelta, y el airline -------------------------
g <- Arima(z, order = c(3, 0, 0), seasonal = list(order = c(0, 1, 1), period = 12), include.drift = TRUE)
round(cbind(coef = coef(g), ee = sqrt(diag(g$var.coef))), 4)
round((coef(g)[["sma1"]] + 1) / sqrt(g$var.coef["sma1", "sma1"]), 2)   # distancia de Theta a -1, en e.e.
air <- Arima(z, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))
round(c(AICc = air$aicc, nobs = air$nobs,
        LB24 = Box.test(residuals(air), lag = 24, type = "Ljung-Box", fitdf = 2)$p.value), 4)

# --- (d) pronostico a 24 meses en dolares: mediana, intervalo al 95 % y media ---
gy <- Arima(y, order = c(3, 0, 0), seasonal = list(order = c(0, 1, 1), period = 12),
            include.drift = TRUE, lambda = 0)
med <- forecast(gy, h = 24, level = 95); med_ <- forecast(gy, h = 24, level = 95, biasadj = TRUE)
h <- c(12, 24)
round(data.frame(h = h, inferior = med$lower[h] / 1e6, mediana = med$mean[h] / 1e6,
                 superior = med$upper[h] / 1e6, media = med_$mean[h] / 1e6), 2)   # millones de dolares
