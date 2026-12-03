# Verificador B, R5 cap. 6: ¿se sostiene la lección del E2 (MAPE bajo de la media, MASE > 1) desde
# muchos orígenes, como pide D11 («al menos 3h orígenes»)? Implementación propia. Escala del MASE:
# naïve estacional a un paso dentro del primer entrenamiento (la del capítulo).
suppressPackageStartupMessages(library(forecast))
ap <- tsibbledata::aus_production; ap <- ap[order(ap$Quarter), ]
y <- ts(ap$Beer, start = c(1956, 1), frequency = 4)
for (h in c(8, 16)) {
  n <- length(y); T0 <- n - h - max(3 * h, 10) + 1; orig <- T0:(n - h)
  Q <- mean(abs(diff(subset(y, end = T0), lag = 4)))
  met <- list(media = function(x) meanf(x, h = h)$mean, naive = function(x) naive(x, h = h)$mean,
              snaive = function(x) snaive(x, h = h)$mean, deriva = function(x) rwf(x, h = h, drift = TRUE)$mean)
  res <- t(sapply(met, function(f) {
    E <- t(sapply(orig, function(T) { r <- y[(T + 1):(T + h)]; p <- as.numeric(f(subset(y, end = T))); c(r - p, 100 * abs((r - p) / r)) }))
    e <- E[, 1:h]; ape <- E[, h + 1:h]
    c(MAE = mean(abs(e)), MAPE = mean(ape), MASE = mean(abs(e)) / Q)
  }))
  cat(sprintf("\nh = %d, %d orígenes (3h = %d), T0 = %d\n", h, length(orig), 3 * h, T0)); print(round(res, 2))
}
