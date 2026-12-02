library(forecast)
completos <- function(e) e[which(rowSums(!is.na(e)) == ncol(e)), ]

metodos <- list(
  snaive  = function(x, h) snaive(x, h = h),
  airline = function(x, h) forecast(Arima(x, order = c(0,1,1), seasonal = c(0,1,1)), h = h),
  auto    = function(x, h) forecast(auto.arima(x), h = h),
  media   = function(x, h) meanf(x, h = h))

# (a) origen movil: 25 origenes, h = 12
E <- lapply(metodos, function(f) completos(tsCV(USAccDeaths, f, h = 12, initial = 35)))
round(sort(sapply(E, function(e) sqrt(mean(e^2)))), 4)
#>   snaive     auto  airline    media
#> 331.3329 417.3851 434.9200 942.4677

# (b) una sola particion: los ultimos 12 meses
tr <- subset(USAccDeaths, start = 1, end = 60)
te <- as.numeric(USAccDeaths)[61:72]
round(sort(sapply(metodos, function(f)
  sqrt(mean((te - as.numeric(f(tr, 12)$mean))^2)))), 4)
#>  airline     auto   snaive    media
#> 288.8282 288.8282 341.1639 946.1645

# (c) Diebold-Mariano: airline contra el naive estacional
for (h in c(1, 6, 12)) {
  p <- dm.test(E$airline[, h], E$snaive[, h], alternative = "two.sided", h = h, power = 2)
  cat(sprintf("h = %2d  DM = %7.4f  p = %.4f\n", h, p$statistic, p$p.value))
}
#> h =  1  DM =  0.0638  p = 0.9497
#> h =  6  DM =  0.9115  p = 0.3711
#> h = 12  DM =  1.2659  p = 0.2177
# Y a los doce horizontes: el menor p
p12 <- sapply(1:12, function(h)
  dm.test(E$airline[, h], E$snaive[, h], h = h, power = 2)$p.value)
c(h = unname(which.min(p12)), p = round(min(p12), 4))
#>      h      p
#> 7.0000 0.0641

# El MASE de los cuatro, para leerlos en escala comparable
Q <- mean(abs(diff(as.numeric(subset(USAccDeaths, start = 1, end = 36)), lag = 12)))
round(sort(sapply(E, function(e) mean(abs(e)) / Q)), 4)
#> snaive   auto airline  media
#> 0.4004 0.5012  0.5210 1.1517
round(Q, 1)                                        #> [1] 659.9
# La escala sale de 1973-1975 y absorbe la caida de 1974
round(tapply(abs(diff(as.numeric(USAccDeaths), lag = 12)),
             rep(1974:1978, each = 12), mean), 1)
#>  1974  1975  1976  1977  1978
#> 933.2 386.6 334.3 272.6 259.5