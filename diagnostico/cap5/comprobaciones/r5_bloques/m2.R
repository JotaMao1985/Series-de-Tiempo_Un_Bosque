library(forecast)
rear <- Seatbelts[, "rear"]   # pasajeros del asiento trasero muertos o heridos graves
f <- Arima(rear, order = c(1, 0, 1), seasonal = list(order = c(0, 1, 1), period = 12))
round(rbind(coef = coef(f), ee = sqrt(diag(f$var.coef))), 4)
round((1 - coef(f)[["ar1"]]) / sqrt(f$var.coef["ar1", "ar1"]), 2)   # distancia de phi a 1, en e.e.

# (b) multiplicar los polinomios: coeficiente de cada rezago, de 0 a 13
mult <- function(a, b) {                      # producto de dos polinomios en B
  r <- numeric(length(a) + length(b) - 1)
  for (i in seq_along(a)) r[i:(i + length(b) - 1)] <- r[i:(i + length(b) - 1)] + a[i] * b
  r
}
B12 <- c(1, rep(0, 11), -1)                   # 1 - B^12
lado_y <- mult(c(1, -coef(f)[["ar1"]]), B12)  # (1 - phi B)(1 - B^12)
lado_e <- mult(c(1, coef(f)[["ma1"]]), c(1, rep(0, 11), coef(f)[["sma1"]]))   # (1 + theta B)(1 + Theta B^12)
k <- which(lado_y != 0 | lado_e != 0) - 1     # rezagos que toca alguno de los dos lados
data.frame(rezago = k, lado_y = round(lado_y[k + 1], 4), lado_e = round(lado_e[k + 1], 4))

# (c) parametros estimados, rezago mas lejano y observaciones que cuenta la verosimilitud
c(parametros = length(coef(f)), rezago_max = max(k), n = length(rear), nobs = f$nobs)
