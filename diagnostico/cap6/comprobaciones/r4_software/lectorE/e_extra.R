# Lector E · comprobaciones extra (R 4.6.0, forecast 9.0.2): qué hace dm.test con la autocovarianza
suppressMessages(library(forecast))
cuerpo <- deparse(dm.test)
cat("lineas de dm.test que mencionan acf o covariance:\n")
print(grep("acf|covariance|bartlett", cuerpo, value = TRUE))
cat("\nacf(type = 'covariance') divide entre n (comprobacion con un vector corto):\n")
x <- c(1, 3, 2, 5, 4, 6, 8, 7); n <- length(x); xb <- mean(x)
g1_n <- sum((x[-1] - xb) * (x[-n] - xb)) / n
g1_acf <- acf(x, lag.max = 1, type = "covariance", plot = FALSE)$acf[2, 1, 1]
cat("  gamma(1) con divisor n:", g1_n, "| acf():", g1_acf, "| con divisor n - 1:", sum((x[-1] - xb) * (x[-n] - xb)) / (n - 1), "\n")
