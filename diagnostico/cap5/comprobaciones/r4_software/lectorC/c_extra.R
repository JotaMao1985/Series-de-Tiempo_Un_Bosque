suppressMessages(library(forecast))
ap <- log(AirPassengers)
f1 <- Arima(ap, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12))
th <- coef(f1)[["ma1"]]; TH <- coef(f1)[["sma1"]]
psi <- c(1, ARMAtoMA(ar = c(1, rep(0, 10), 1, -1), ma = c(th, rep(0, 10), TH, th * TH), lag.max = 20000))
sh2 <- cumsum(psi^2)
for (hh in list(c(120, 240), c(1200, 2400), c(10000, 20000)))
  cat("pendiente log-log de sigma_h^2 entre h =", hh[1], "y", hh[2], ":", round(unname(coef(lm(log(sh2[hh[1]:hh[2]]) ~ log(hh[1]:hh[2])))[2]), 3), "\n")
# Hábito 2: ¿cuántos rezagos incluye el estadístico de Ljung-Box con ell = 10 y 20, y cuánto pesan r12, r24 residuales del modelo sin ARMA?
f0 <- Arima(ap, order = c(0,1,0), seasonal = list(order = c(0,1,0), period = 12))
r <- Acf(residuals(f0), lag.max = 36, plot = FALSE)$acf[-1]
Tn <- length(ap)
Q <- function(L) Tn * (Tn + 2) * sum(r[1:L]^2 / (Tn - (1:L)))
cat("Q* con ell = 10, 20, 24:", round(c(Q(10), Q(20), Q(24)), 1), "\n")
cat("aporte de r12 a Q*(20):", round(Tn * (Tn + 2) * r[12]^2 / (Tn - 12), 1), " aporte de r24 a Q*(24):", round(Tn * (Tn + 2) * r[24]^2 / (Tn - 24), 2), "\n")
# airline: efecto del 13 en psi
cat("AICc de la auto.arima de log(AP):", as.character(auto.arima(ap)), "\n")
# AICc de los dos modelos distintos de D con el mismo número de parámetros
a <- Arima(ap, order = c(0,1,1), seasonal = list(order = c(1,0,1), period = 12), method = "ML")
cat("(0,1,1)(1,0,1) D=0: nobs", a$nobs, " aicc", round(a$aicc, 2), "\n")
