# vR3: ¿«a horizontes más largos cualquier método, también la referencia, se equivoca más»?
# MASE del naïve estacional por horizonte sobre los 61 orígenes de AirPassengers (T0 = 72, h = 12),
# con la Q del primer entrenamiento (m = 12), y del naïve simple como contraste.
y <- as.numeric(AirPassengers); m <- 12; H <- 12; orig <- 72:(length(y) - H)
Q <- mean(abs(diff(y[1:72], lag = m)))
Es <- t(sapply(orig, function(T) y[T + 1:H] - y[T + 1:H - m]))        # naïve estacional (h <= m)
En <- t(sapply(orig, function(T) y[T + 1:H] - y[T]))                  # naïve simple
cat("orígenes:", length(orig), " Q(m=12, 72 meses):", round(Q, 4), "\n")
cat("MASE naïve estacional por h:", round(colMeans(abs(Es)) / Q, 3), "\n")
cat("MASE naïve simple por h:    ", round(colMeans(abs(En)) / Q, 3), "\n")
cat("MASE naïve estacional global:", round(mean(abs(Es)) / Q, 4), "(JSON backtest: 1.6807)\n")
