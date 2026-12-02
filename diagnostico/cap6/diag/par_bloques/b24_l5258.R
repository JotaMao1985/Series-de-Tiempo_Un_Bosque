library(forecast)
n <- length(co2); h <- 24
tr <- subset(co2, start = 1, end = n - h)
te <- as.numeric(co2)[(n - h + 1):n]

round(c(minimo = min(co2), maximo = max(co2),
        variacion_pct = 100 * (max(co2) / min(co2) - 1)), 2)
#>        minimo        maximo variacion_pct
#>        313.18        366.84         17.13

Q <- mean(abs(diff(as.numeric(tr), lag = 12)))     # escala del MASE
round(Q, 4)                                        #> [1] 1.2559

cands <- list(media = meanf(tr, h), naive = naive(tr, h), snaive = snaive(tr, h),
              deriva = rwf(tr, h, drift = TRUE),
              airline = forecast(Arima(tr, order = c(0,1,1), seasonal = c(0,1,1)), h = h))
t(sapply(cands, function(fc) {
  e <- te - as.numeric(fc$mean)
  round(c(RMSE = sqrt(mean(e^2)), MAE = mean(abs(e)),
          MAPE = 100 * mean(abs(e / te)), MASE = mean(abs(e)) / Q), 4)
}))
#>            RMSE     MAE   MAPE    MASE
#> media   27.6893 27.6147 7.5992 21.9883
#> naive    3.2306  2.7471 0.7538  2.1874
#> snaive   2.4333  2.3379 0.6433  1.8616
#> deriva   2.4794  2.1479 0.5902  1.7103
#> airline  0.3541  0.2767 0.0761  0.2203