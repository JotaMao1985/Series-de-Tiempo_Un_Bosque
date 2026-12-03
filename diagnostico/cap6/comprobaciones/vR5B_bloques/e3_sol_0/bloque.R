library(forecast)
of <- fpp3::nsw_offences                    # delitos denunciados cada mes en Nueva Gales del Sur
x <- of[of$Type == "Theft", ]; x <- x[order(x$Month), ]
y <- ts(x$Count, start = c(1995, 1), frequency = 12)
length(y); end(y)
#> [1] 348
#> [1] 2023   12

h <- 12; n <- length(y); T0 <- n - h - 59  # 60 origenes
niveles <- c(50, 80, 95)
winkler <- function(r, l, u, alfa) (u - l) + (2 / alfa) * ((l - r) * (r < l) + (r - u) * (r > u))
mide <- function(pronostica) {
  r <- t(sapply(T0:(n - h), function(T) {
    fc <- pronostica(subset(y, end = T)); real <- y[(T + 1):(T + h)]
    c(sapply(1:3, function(j) mean(real >= fc$lower[, j] & real <= fc$upper[, j])) * 100,
      sapply(2:3, function(j) mean(winkler(real, fc$lower[, j], fc$upper[, j], 1 - niveles[j] / 100))))
  }))
  setNames(colMeans(r), c("cob50", "cob80", "cob95", "winkler80", "winkler95"))
}
# (a) y (b)
round(rbind(
  airline = mide(function(x) forecast(Arima(x, order = c(0, 1, 1), seasonal = c(0, 1, 1),
                                            lambda = 0), h = h, level = niveles)),
  naive   = mide(function(x) naive(x, h = h, level = niveles))), 1)
#>         cob50 cob80 cob95 winkler80 winkler95
#> airline  37.9  63.2  77.9    8501.1   18394.0
#> naive    82.8  95.6  99.3   10527.6   15572.6

# (c) Lo que el modelo cree que se equivoca frente a lo que se equivoca, en logaritmos
z95 <- qnorm(0.975)
c3 <- t(sapply(T0:(n - h), function(T) {
  fc <- forecast(Arima(subset(y, end = T), order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0),
                 h = h, level = 95)
  e <- log(y[(T + 1):(T + h)]) - log(as.numeric(fc$mean))          # error en log
  s <- (log(as.numeric(fc$upper)) - log(as.numeric(fc$mean))) / z95 # sigma_h del modelo
  c(e[c(1, 12)], s[c(1, 12)])
}))
colnames(c3) <- c("e_h1", "e_h12", "s_h1", "s_h12")
round(rbind(sigma_del_modelo = colMeans(c3[, 3:4]),
            error_real_rmse  = sqrt(colMeans(c3[, 1:2]^2)),
            sesgo_medio      = colMeans(c3[, 1:2])), 4)
#>                     s_h1  s_h12
#> sigma_del_modelo  0.0350 0.0998
#> error_real_rmse   0.0668 0.1682
#> sesgo_medio      -0.0018 0.0006
