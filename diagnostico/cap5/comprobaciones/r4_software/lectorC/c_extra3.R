# Lector C · complemento de [m6-02/03]: cuánto mueve el AICc quitar un parámetro frente a cambiar D
suppressMessages(library(forecast)); ap <- log(AirPassengers)
aj <- function(p, q, P, Q, D) Arima(ap, order = c(p, 1, q), seasonal = list(order = c(P, D, Q), period = 12), method = "ML")
base <- aj(0, 1, 0, 1, 1)
cat("airline (0,1,1)(0,1,1): aicc =", round(base$aicc, 2), " nobs =", base$nobs, "\n")
for (m in list(c(0,0,0,1,1), c(0,1,0,0,1), c(1,1,0,1,1), c(0,2,0,1,1), c(0,1,1,1,1))) {
  f <- aj(m[1], m[2], m[3], m[4], m[5])
  cat(sprintf("(%d,1,%d)(%d,1,%d): k = %d  aicc = %9.2f  cambio = %7.2f\n", m[1], m[2], m[3], m[4], sum(m[1:4]), f$aicc, f$aicc - base$aicc))
}
cat("penalización de AICc por pasar de k = 2 a k = 3 con n = 131:", round(-2 * 0 + (2 * 3 + 2 * 3 * 4 / (131 - 3 - 1)) - (2 * 2 + 2 * 2 * 3 / (131 - 2 - 1)), 3), "\n")
for (D in 0:1) { f <- aj(0, 1, 0, 1, D); cat(sprintf("(0,1,1)(0,%d,1): nobs = %d aicc = %.2f\n", D, f$nobs, f$aicc)) }
