library(forecast)
library(fpp3)                                   # souvenirs viene en fpp3
y <- log(ts(souvenirs$Sales, start = c(1987, 1), frequency = 12))
n <- length(y); c(n = n, tope_T5 = floor(n / 5))

# (a) y (b) la rejilla con d = 1 y D = 1 fijos, y Ljung-Box con min(2m, T/5) rezagos
rej <- data.frame()
for (p in 0:2) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
  f <- Arima(y, order = c(p, 1, q), seasonal = list(order = c(P, 1, Q), period = 12), method = "ML")
  rej <- rbind(rej, data.frame(modelo = sprintf("(%d,1,%d)(%d,1,%d)", p, q, P, Q), k = p + q + P + Q,
    AICc = round(f$aicc, 2), BIC = round(f$bic, 2), nobs = f$nobs,
    LB16 = round(Box.test(residuals(f), lag = 16, type = "Ljung-Box", fitdf = p + q + P + Q)$p.value, 4)))
}
rej <- rej[order(rej$AICc), ]
head(rej, 6)
sum(rej$AICc < min(rej$AICc) + 2)   # modelos a menos de 2 puntos del mejor
rej$modelo[which.min(rej$BIC)]      # el mejor por BIC
sum(rej$LB16 > 0.05)                # cuantos de los 36 pasan Ljung-Box(16) al 5 %

# (c) el modelo del companero: d = 0, con deriva
g <- Arima(y, order = c(0, 0, 2), seasonal = list(order = c(1, 1, 1), period = 12), include.drift = TRUE)
round(c(AICc = g$aicc, nobs = g$nobs), 2)
