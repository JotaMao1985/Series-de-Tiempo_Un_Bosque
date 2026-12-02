library(forecast)

# Caso 3: el Nilo con una particion (la del Capitulo 4) y con 36 origenes
tr <- subset(Nile, start = 1, end = 80)
te <- as.numeric(Nile)[81:100]
una <- sapply(list(arima111 = function(x, h) forecast(Arima(x, order = c(1,1,1)), h = h),
                   naive    = function(x, h) naive(x, h = h),
                   deriva   = function(x, h) rwf(x, h = h, drift = TRUE),
                   media    = function(x, h) meanf(x, h = h)),
              function(f) sqrt(mean((te - as.numeric(f(tr, 20)$mean))^2)))
round(sort(una), 4)
#>   deriva    naive arima111    media
#> 122.2814 123.0624 125.0452 133.3132

# El mismo codigo, 36 origenes con h = 5
completos <- function(e) e[which(rowSums(!is.na(e)) == ncol(e)), ]
movil <- sapply(list(arima111 = function(x, h) forecast(Arima(x, order = c(1,1,1)), h = h),
                     naive    = function(x, h) naive(x, h = h),
                     deriva   = function(x, h) rwf(x, h = h, drift = TRUE),
                     media    = function(x, h) meanf(x, h = h)),
                function(f) sqrt(mean(completos(tsCV(Nile, f, h = 5, initial = 59))^2)))
round(sort(movil), 4)
#> arima111    media    naive   deriva
#> 121.3709 132.5134 157.6873 161.2700

# La deriva pasa del PRIMER puesto al ULTIMO
c(puesto_particion = which(names(sort(una)) == "deriva"),
  puesto_movil     = which(names(sort(movil)) == "deriva"))
#> puesto_particion     puesto_movil
#>                1                4

# ¿Y la inversion resiste un contraste? Diebold-Mariano sobre los MISMOS
# origenes, con la correccion de Harvey-Leybourne-Newbold que dm.test aplica
# con el argumento h.
err <- function(f) completos(tsCV(Nile, f, h = 5, initial = 59))
ea <- err(function(x, h) forecast(Arima(x, order = c(1,1,1)), h = h))
eb <- err(function(x, h) rwf(x, h = h, drift = TRUE))
sapply(c(1, 3, 5), function(h)
  round(dm.test(ea[, h], eb[, h], h = h, power = 2)$p.value, 4))
#> [1] 0.0176 0.0278 0.0013     significativo a los tres horizontes