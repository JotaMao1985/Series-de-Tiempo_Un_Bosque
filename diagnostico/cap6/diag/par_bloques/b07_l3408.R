# Fallo 1: el MAPE esperado se minimiza en el valor BAJO, no en la media
f <- seq(80, 220, by = 2)
mape <- 100 * (0.5 * abs(100 - f) / 100 + 0.5 * abs(200 - f) / 200)
rmse <- sqrt(0.5 * (100 - f)^2 + 0.5 * (200 - f)^2)

c(f_optimo_mape = f[which.min(mape)], f_optimo_rmse = f[which.min(rmse)])
#> f_optimo_mape f_optimo_rmse
#>           100           150
round(c(mape_en_100 = mape[f == 100], mape_en_150 = mape[f == 150],
        mape_en_200 = mape[f == 200]), 4)
#> mape_en_100 mape_en_150 mape_en_200
#>        25.0        37.5        50.0

# Fallo 2: la misma metrica sobre una serie que cruza el cero
library(forecast)
serie <- jsonlite::fromJSON("salidas/datos_series.json")$trm
trm <- ts(serie$valores, start = serie$inicio, frequency = 12)
ret <- diff(log(trm)) * 100          # log-retornos mensuales, en %

n <- length(ret)
tr <- subset(ret, start = 1, end = n - 24)
te <- as.numeric(ret)[(n - 23):n]
p <- as.numeric(meanf(tr, h = 24)$mean)

ape <- 100 * abs((te - p) / te)
round(c(mape = mean(ape), mediana = median(ape), maximo = max(ape)), 4)
#>      mape  mediana   maximo
#>  1093.288  116.729 16091.648
round(te[which.max(ape)], 4)         # el mes culpable
#> [1] -0.0029
round(c(mae = mean(abs(te - p)), rmse = sqrt(mean((te - p)^2))), 4)
#>    mae   rmse
#> 2.1698 2.6375
sum(abs(as.numeric(ret)) < 0.1)      # meses con retorno casi nulo
#> [1] 6