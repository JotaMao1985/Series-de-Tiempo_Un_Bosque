library(forecast)
lv <- tsibbledata::aus_livestock          # sacrificios mensuales por especie y estado
serie <- function(animal) {
  x <- lv[lv$Animal == animal & lv$State == "Victoria", ]
  x <- x[order(x$Month), ]
  ts(x$Count, start = c(1972, 7), frequency = 12)
}
terneros <- serie("Calves"); corderos <- serie("Lambs")
length(terneros); end(terneros)
#> [1] 558
#> [1] 2018   12

# (a) Las cuatro referencias con los ultimos 24 meses como prueba
referencias <- function(y, h = 24) {
  n <- length(y)
  tr <- subset(y, end = n - h); te <- subset(y, start = n - h + 1)
  fc <- list(Media = meanf(tr, h = h), Naive = naive(tr, h = h),
             "Naive estacional" = snaive(tr, h = h), Deriva = rwf(tr, h = h, drift = TRUE))
  t(sapply(fc, function(f) round(accuracy(f, te)["Test set", c("RMSE", "MAE")])))
}
referencias(terneros)
#>                   RMSE   MAE
#> Media            35456 32071
#> Naive            26505 20529
#> Naive estacional  9184  7021
#> Deriva           29204 23580
referencias(corderos)
#>                    RMSE    MAE
#> Media            372222 355724
#> Naive            112566  89958
#> Naive estacional 149004 128283
#> Deriva           113227  90251

# (b) Cuanto pesa la estacion en cada serie (Capitulo 5): la ACF de la serie
# diferenciada en el rezago 12 y la diferencia estacional que pide nsdiffs()
sapply(list(terneros = terneros, corderos = corderos), function(y)
  c(acf12 = round(Acf(diff(y), lag.max = 12, plot = FALSE)$acf[13], 3), nsdiffs = nsdiffs(y)))
#>         terneros corderos
#> acf12      0.927    0.413
#> nsdiffs    1.000    0.000