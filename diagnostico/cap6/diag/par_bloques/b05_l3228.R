library(forecast)

# El origen 1955-01 (T = 73): las dos metricas dan ganadores distintos
Tt <- 73
tr <- subset(AirPassengers, start = 1, end = Tt)
real <- as.numeric(AirPassengers)[(Tt + 1):(Tt + 12)]

e_sn <- real - as.numeric(snaive(tr, h = 12)$mean)
e_dr <- real - as.numeric(rwf(tr, h = 12, drift = TRUE)$mean)

c(rmse_snaive = sqrt(mean(e_sn^2)), rmse_deriva = sqrt(mean(e_dr^2)))
#> rmse_snaive rmse_deriva
#>    46.21057    50.82060      <- gana el naive estacional
c(mae_snaive = mean(abs(e_sn)), mae_deriva = mean(abs(e_dr)))
#>  mae_snaive  mae_deriva
#>    45.41667    39.40741      <- gana la deriva

# Por que: la deriva tiene mas errores pequenos y unos pocos muy grandes
round(sort(abs(e_sn)), 2)
#>  [1] 32 34 36 42 42 45 45 49 51 53 54 62
round(sort(abs(e_dr)), 2)
#>  [1]  10.81  15.75  16.14  20.33  20.78  21.39
#>  [7]  21.58  23.06  55.56  63.97  92.36 111.17

# Ocho de los doce errores de la deriva son MENORES que el menor del naive
# estacional; sus cuatro ultimos, mucho mayores. El MAE promedia y gana la
# deriva; el RMSE eleva al cuadrado primero, y el 111.17 basta para invertirlo.