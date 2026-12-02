library(forecast)

# El modelo airline del Capitulo 5, ajustado con TODA la serie
fit <- Arima(AirPassengers, order = c(0, 1, 1),
             seasonal = c(0, 1, 1), lambda = 0)

# (1) accuracy() con un solo argumento: son RESIDUALES, no pronosticos
round(accuracy(fit)[, c("RMSE", "MAE", "MAPE", "MASE")], 4)
#>    RMSE     MAE    MAPE    MASE
#> 10.1550  7.3576  2.6236  0.2297

# (2) Lo mismo, pero honesto: se entrena hasta 1958 y se pronostica 1959-1960
tr <- window(AirPassengers, end = c(1958, 12))
te <- window(AirPassengers, start = c(1959, 1))
fit_tr <- Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)
fc <- forecast(fit_tr, h = 24)

round(accuracy(fc, te)[, c("RMSE", "MAE", "MAPE", "MASE")], 4)
#>                  RMSE     MAE   MAPE   MASE
#> Training set   8.8353  6.5170 2.6380 0.2281
#> Test set      43.1837 39.4473 8.5163 1.3805

# La fila "Training set" de un objeto de pronostico son OTRA VEZ residuales:
# el 8.84 no dice nada sobre 1959-1960. El numero que importa es el 43.18.
# La razon entre los dos es 43.1837 / 8.8353 = 4.888.