library(forecast)

tr <- window(AirPassengers, end = c(1958, 12))
te_ts <- window(AirPassengers, start = c(1959, 1))   # sigue siendo ts mensual
fc <- snaive(tr, h = 24)

# El MASE a mano, con la formula del recuadro
Q <- mean(abs(diff(as.numeric(tr), lag = 12)))
e <- as.numeric(te_ts) - as.numeric(fc$mean)
round(c(Q = Q, MAE = mean(abs(e)), MASE = mean(abs(e)) / Q), 4)
#>       Q     MAE    MASE
#> 28.5741 71.2500  2.4935

# LA TRAMPA: el mismo conjunto de prueba, con y sin frecuencia
round(c(con_ts      = accuracy(fc, te_ts)["Test set", "MASE"],
        con_numeric = accuracy(fc, as.numeric(te_ts))["Test set", "MASE"]), 4)
#>      con_ts con_numeric
#>      2.4935      3.2153
round(mean(abs(diff(as.numeric(tr), lag = 1))), 4)   # el otro denominador
#> [1] 22.1597

# Adimensionalidad: la misma serie x1000
tr_k <- tr * 1000; te_k <- te_ts * 1000
a <- accuracy(snaive(tr, h = 24), te_ts)["Test set", c("RMSE", "MAE", "MAPE", "MASE")]
b <- accuracy(snaive(tr_k, h = 24), te_k)["Test set", c("RMSE", "MAE", "MAPE", "MASE")]
round(b / a, 4)
#>  RMSE   MAE  MAPE  MASE
#>  1000  1000     1     1