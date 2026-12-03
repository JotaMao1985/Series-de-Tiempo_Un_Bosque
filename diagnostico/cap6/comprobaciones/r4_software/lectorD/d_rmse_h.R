# Lector D (R4, cap. 6) · M7: RMSE por horizonte del SARIMA y del naive estacional (61 origenes) y orden de
# magnitud del tiempo. R 4.6.0.
x <- readRDS("d_errores_tscv.rds")
cat("SARIMA, RMSE por h:\n"); print(round(sqrt(colMeans(x$sar^2)), 4))
cat("naive estacional, RMSE por h:\n"); print(round(sqrt(colMeans(x$sna^2)), 4))
cat("rango del naive estacional:", round(range(sqrt(colMeans(x$sna^2))), 2), "\n")
