library(forecast)

completos <- function(e) e[which(rowSums(!is.na(e)) == ncol(e)), ]

f_sarima <- function(y, h) forecast(
  Arima(y, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = h)
f_snaive <- function(y, h) snaive(y, h = h)
f_ets    <- function(y, h) {
  fc <- forecast(ets(log(y)), h = h); fc$mean <- exp(fc$mean); fc
}

e_sar <- completos(tsCV(AirPassengers, f_sarima, h = 12, initial = 71))
e_sna <- completos(tsCV(AirPassengers, f_snaive, h = 12, initial = 71))
e_ets <- completos(tsCV(AirPassengers, f_ets,    h = 12, initial = 71))

round(c(sarima = sqrt(mean(e_sar^2)), snaive = sqrt(mean(e_sna^2)),
        ets = sqrt(mean(e_ets^2))), 4)
#>  sarima  snaive     ets
#> 18.9154 42.5500 23.1706

# La diferencia con el naive estacional deja de ser significativa en h = 12
for (h in c(1, 6, 12)) {
  p <- dm.test(e_sar[, h], e_sna[, h], alternative = "two.sided", h = h, power = 2)
  cat(sprintf("h = %2d  DM = %8.4f  p = %.4f\n", h, p$statistic, p$p.value))
}
#> h =  1  DM = -10.7738  p = 0.0000
#> h =  6  DM =  -3.0093  p = 0.0038
#> h = 12  DM =  -1.9172  p = 0.0600

# Y contra el ETS el SARIMA PIERDE en h = 12 (DM positivo, p < 0.05)
p <- dm.test(e_sar[, 12], e_ets[, 12], alternative = "two.sided", h = 12, power = 2)
cat(sprintf("DM = %.4f  p = %.4f\n", p$statistic, p$p.value))
#> DM = 3.5558  p = 0.0007

# ...aunque en el agregado de los 12 horizontes el SARIMA gane con claridad
round(c(sarima = sqrt(mean(e_sar^2)), ets = sqrt(mean(e_ets^2))), 4)
#>  sarima     ets
#> 18.9154 23.1706