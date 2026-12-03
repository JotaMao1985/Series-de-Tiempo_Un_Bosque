# Lector D (R4, cap. 6) · Modulo 7: la ventana deslizante frente a la expansiva con y sin cambio de
# regimen (simulado, AR(1) con media). R 4.6.0, forecast 9.0.2. Solo para decidir la nota de una
# regla del capitulo; no se publica ninguna cifra de aqui.
suppressMessages(library(forecast))
f_ar1 <- function(y, h) forecast(Arima(y, order = c(1, 0, 0)), h = h)
una <- function(seed, salto) {
  set.seed(seed); n <- 200
  y <- ts(100 + c(rep(0, 100), rep(salto, 100)) + as.numeric(arima.sim(list(ar = 0.5), n, sd = 5)))
  ee <- tsCV(y, f_ar1, h = 1, initial = 50)
  ew <- tsCV(y, f_ar1, h = 1, window = 30)
  i <- 111:199   # origenes bien despues del cambio (t = 101)
  j <- 51:99     # origenes antes del cambio
  c(exp_despues = sqrt(mean(ee[i]^2, na.rm = TRUE)), win_despues = sqrt(mean(ew[i]^2, na.rm = TRUE)),
    exp_antes = sqrt(mean(ee[j]^2, na.rm = TRUE)), win_antes = sqrt(mean(ew[j]^2, na.rm = TRUE)))
}
for (salto in c(30, 0)) {
  r <- sapply(1:30, function(s) una(s, salto))
  cat(sprintf("salto de nivel = %2d | RMSE medio de 30 series, tras el cambio: expansiva %.3f, ventana 30 %.3f | antes del cambio: expansiva %.3f, ventana 30 %.3f | la ventana gana tras el cambio en %d de 30\n",
      salto, mean(r["exp_despues", ]), mean(r["win_despues", ]), mean(r["exp_antes", ]), mean(r["win_antes", ]),
      sum(r["win_despues", ] < r["exp_despues", ])))
}
