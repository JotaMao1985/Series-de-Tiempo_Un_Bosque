# Verificador A, R5 cap. 6, M2: ¿la referencia honesta de los corderos (naive) y de los terneros (naive
# estacional) se sostiene desde muchos origenes, o es cosa de la particion de 24 meses?
suppressPackageStartupMessages(library(forecast))
lv <- tsibbledata::aus_livestock
for (a in c("Calves", "Lambs")) {
  x <- lv[lv$Animal == a & lv$State == "Victoria", ]; y <- as.numeric(x$Count[order(x$Month)]); n <- length(y)
  for (h in c(12, 24)) {
    O <- (n - h - 59):(n - h)
    e <- list(media = t(sapply(O, function(T) y[T + 1:h] - mean(y[1:T]))),
              naive = t(sapply(O, function(T) y[T + 1:h] - y[T])),
              snaive = t(sapply(O, function(T) y[T + 1:h] - rep(y[T - 11:0], length.out = h))),
              deriva = t(sapply(O, function(T) y[T + 1:h] - (y[T] + (1:h) * (y[T] - y[1]) / (T - 1)))))
    cat(sprintf("%-6s h=%2d, 60 origenes  RMSE: %s\n", a, h,
                paste(names(e), round(sapply(e, function(z) sqrt(mean(z^2)))), collapse = "  ")))
  }
}
# La fuerza estacional que usa nsdiffs() (umbral 0.64, leido en su codigo)
for (a in c("Calves", "Lambs")) {
  x <- lv[lv$Animal == a & lv$State == "Victoria", ]
  y <- ts(x$Count[order(x$Month)], start = c(1972, 7), frequency = 12)
  cat(a, " seas.heuristic:", round(forecast:::seas.heuristic(y), 3), "\n")
}
