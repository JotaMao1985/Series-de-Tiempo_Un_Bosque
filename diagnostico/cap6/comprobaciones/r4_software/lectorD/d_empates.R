# Lector D (R4, cap. 6) · M8: SARIMA frente a auto.arima, origen por origen (RMSE de los 12 horizontes del origen).
x <- readRDS("d_errores_tscv.rds"); a <- readRDS("d_auto.rds")
ra <- sqrt(rowMeans(x$sar^2)); rb <- sqrt(rowMeans(a$E^2))
cat("origenes:", length(ra), "\n")
cat("gana el SARIMA:", sum(ra < rb - 1e-9), "(", round(100 * mean(ra < rb - 1e-9), 1), "%)\n")
cat("empatan (mismo error):", sum(abs(ra - rb) <= 1e-9), "\n")
cat("gana auto.arima:", sum(rb < ra - 1e-9), "\n")
cat("los empates son los origenes en que auto.arima elige el airline:", all((abs(ra - rb) <= 1e-9) == (a$ord == "0,1,1,0,1,1,12")), "\n")
cat("entre los origenes en que elige otro modelo: gana el SARIMA", sum(ra < rb - 1e-9), "y gana auto.arima", sum(rb < ra - 1e-9), "\n")
