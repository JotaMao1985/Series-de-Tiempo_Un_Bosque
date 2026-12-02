library(forecast)

tr <- window(AirPassengers, end = c(1958, 12))   # n = 120
te <- window(AirPassengers, start = c(1959, 1))  # 24 meses

referencias <- list(
  "Media"            = meanf(tr, h = 24),
  "Naive"            = naive(tr, h = 24),
  "Naive estacional" = snaive(tr, h = 24),
  "Deriva"           = rwf(tr, h = 24, drift = TRUE)
)

t(sapply(referencias, function(fc)
  round(accuracy(fc, te)["Test set", c("RMSE", "MAE", "MAPE", "MASE")], 4)))
#>                      RMSE      MAE    MAPE   MASE
#> Media            219.4392 206.3417 44.2346 7.2213
#> Naive            137.3290 115.2500 23.5775 4.0334
#> Naive estacional  76.9946  71.2500 15.5234 2.4935
#> Deriva           115.7035  91.6155 18.4084 3.2062

# El naive es un ARIMA(0,1,0) y la deriva, el mismo con constante:
arimaorder(Arima(tr, order = c(0, 1, 0)))          #> p d q : 0 1 0
round(rwf(tr, h = 3, drift = TRUE)$mean, 4)        # la pendiente media
#>           Jan      Feb      Mar
#> 1959 338.8908 340.7815 342.6723
round(as.numeric(tail(tr, 1)) +
      (1:3) * (as.numeric(tail(tr, 1)) - tr[1]) / (length(tr) - 1), 4)
#> [1] 338.8908 340.7815 342.6723   # identico, hecho a mano