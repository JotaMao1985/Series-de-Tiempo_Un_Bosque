# Verificador B · R4 cap. 6, c6-m7-06: ventana deslizante frente a expansiva con y sin cambio de nivel.
# Diseño propio (distinto del del lector): AR(1) phi = 0.5 alrededor de una media; n = 160; salto de
# nivel de 4 desviaciones en t = 80; pronóstico a un paso con Arima(1,0,0) desde t = 100, w = 40.
suppressPackageStartupMessages(library(forecast))
set.seed(20261203)
uno <- function(salto) {
  y <- as.numeric(arima.sim(list(ar = 0.5), 160)) + ifelse(1:160 >= 80, salto, 0)
  f <- function(x, h) forecast(Arima(x, order = c(1, 0, 0)), h = h)
  ex <- tsCV(ts(y), f, h = 1, initial = 99); ew <- tsCV(ts(y), f, h = 1, window = 40)
  i <- 100:159; c(expansiva = sqrt(mean(ex[i]^2)), deslizante = sqrt(mean(ew[i]^2)))
}
for (s in c(0, 4 * sqrt(1 / (1 - 0.25)))) {
  r <- t(replicate(40, uno(s)))
  cat(sprintf("salto %.2f: RMSE medio expansiva %.3f · deslizante %.3f · gana la deslizante en %d de 40\n",
              s, mean(r[, 1]), mean(r[, 2]), sum(r[, 2] < r[, 1])))
}
