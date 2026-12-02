library(forecast)

# 1. El supuesto, antes que nada
round(shapiro.test(residuals(Arima(Nile, order = c(1,1,1))))$p.value, 4)
#> [1] 0.7312     <- la normalidad NO se rechaza

# 2. Cobertura empirica nivel por nivel
cobertura <- function(ajusta, niveles, T0 = 60, h = 5) {
  sapply(niveles, function(nv) {
    dentro <- c()
    for (T in T0:(length(Nile) - h)) {
      fc <- ajusta(subset(Nile, start = 1, end = T), h, nv)
      real <- as.numeric(Nile)[(T + 1):(T + h)]
      dentro <- c(dentro, real >= fc$lower[, 1] & real <= fc$upper[, 1])
    }
    round(100 * mean(dentro), 4)
  })
}
niv <- c(50, 80, 90, 95, 99)
ca <- cobertura(function(tr, h, nv) forecast(Arima(tr, order = c(1,1,1)), h = h, level = nv), niv)
cn <- cobertura(function(tr, h, nv) naive(tr, h = h, level = nv), niv)
rbind(nominal = niv, arima = ca, naive = cn, exceso_arima = ca - niv, exceso_naive = cn - niv)
#>                  [,1]    [,2]    [,3] [,4] [,5]
#> nominal      50.0000 80.0000 90.0000   95   99
#> arima        63.8889 87.7778 97.2222  100  100
#> naive        79.4444 96.1111 99.4444  100  100
#> exceso_arima 13.8889  7.7778  7.2222    5    1
#> exceso_naive 29.4444 16.1111  9.4444    5    1

# 3. El ancho medio del intervalo del 95 %, que es lo que explica el exceso
anchos <- function(ajusta, T0 = 60, h = 5) {
  a <- c()
  for (T in T0:(length(Nile) - h)) {
    fc <- ajusta(subset(Nile, start = 1, end = T), h, 95)
    a <- c(a, fc$upper[, 1] - fc$lower[, 1])
  }
  round(mean(a), 4)
}
c(arima = anchos(function(tr,h,nv) forecast(Arima(tr, order=c(1,1,1)), h=h, level=nv)),
  naive = anchos(function(tr,h,nv) naive(tr, h=h, level=nv)))
#>     arima     naive
#>  631.1552 1138.3547

# 4. De donde sale el ancho: la sigma del primer paso frente al error real,
#    y la cobertura del 50 % horizonte a horizonte
paso1 <- function(ajusta, T0 = 60, h = 5) {
  s <- e1 <- c(); dentro <- NULL
  for (T in T0:(length(Nile) - h)) {
    fc <- ajusta(subset(Nile, start = 1, end = T), h, 50)
    real <- as.numeric(Nile)[(T + 1):(T + h)]
    s  <- c(s, (fc$upper[1, 1] - fc$mean[1]) / qnorm(0.75))
    e1 <- c(e1, real[1] - fc$mean[1])
    dentro <- rbind(dentro, real >= fc$lower[, 1] & real <= fc$upper[, 1])
  }
  round(c(sigma = mean(s), error = sqrt(mean(e1^2)),
          setNames(100 * colMeans(dentro), paste0("h", 1:h))), 1)
}
rbind(arima = paso1(function(tr, h, nv) forecast(Arima(tr, order = c(1,1,1)), h = h, level = nv)),
      naive = paso1(function(tr, h, nv) naive(tr, h = h, level = nv)))
#>       sigma error   h1   h2   h3   h4   h5
#> arima 148.3 112.3 58.3 66.7 66.7 66.7 61.1
#> naive 173.2 136.7 55.6 77.8 86.1 91.7 86.1
x <- as.numeric(Nile)
round(c(d_1872_1930 = sd(diff(x[1:60])), d_1931_1970 = sd(diff(x[60:100]))), 1)
#> d_1872_1930 d_1931_1970
#>       186.9       138.1