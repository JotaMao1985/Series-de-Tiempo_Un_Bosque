library(forecast)
bi <- fpp3::aus_births                      # nacimientos mensuales por estado
x <- bi[bi$State == "QLD", ]; x <- x[order(x$Month), ]
y <- ts(x$Births, start = c(1975, 1), frequency = 12)
length(y); end(y)
#> [1] 564
#> [1] 2021   12

h <- 12; n <- length(y); T0 <- n - h - 59     # 60 origenes
backtest <- function(pronostica) t(sapply(T0:(n - h), function(T) {
  tr <- ts(y[1:T], start = c(1975, 1), frequency = 12)
  y[(T + 1):(T + h)] - as.numeric(pronostica(tr))
}))
E <- list(
  snaive      = backtest(function(tr) snaive(tr, h = h)$mean),
  tslm        = backtest(function(tr) forecast(tslm(tr ~ trend + season), h = h)$mean),
  tslm_ult60  = backtest(function(tr) {            # la misma regresion, con los 60 ultimos meses
    tr60 <- window(tr, start = time(tr)[length(tr) - 59])
    forecast(tslm(tr60 ~ trend + season), h = h)$mean
  }))

# (a) La tabla: dos metricas y el porcentaje de origenes que cada uno gana al naive estacional
rmse_o <- sapply(E, function(e) sqrt(rowMeans(e^2)))
round(rbind(RMSE = sapply(E, function(e) sqrt(mean(e^2))),
            MAE  = sapply(E, function(e) mean(abs(e))),
            gana_al_snaive = 100 * colMeans(rmse_o < rmse_o[, "snaive"])), 1)
#>                snaive  tslm tslm_ult60
#> RMSE            202.7 467.8      186.1
#> MAE             164.4 439.4      134.2
#> gana_al_snaive    0.0   0.0       83.3

# (b) Diebold-Mariano: la regresion de 60 meses contra el naive estacional
sapply(c(h1 = 1, h6 = 6, h12 = 12), function(k)
  round(dm.test(E$tslm_ult60[, k], E$snaive[, k], h = k, power = 2,
                varestimator = "bartlett")$p.value, 4))
#>  h1.DM  h6.DM h12.DM 
#> 0.0009 0.2661 0.9803 