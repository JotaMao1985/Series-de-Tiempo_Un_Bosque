library(forecast)
ap <- tsibbledata::aus_production           # produccion trimestral de Australia
ap <- ap[order(ap$Quarter), ]
y <- ts(ap$Beer, start = c(1956, 1), frequency = 4)    # cerveza, en megalitros
length(y); end(y)
#> [1] 218
#> [1] 2010    2

h <- 16; n <- length(y)
tr <- subset(y, end = n - h); te <- subset(y, start = n - h + 1)
fc <- list(media = meanf(tr, h = h), naive = naive(tr, h = h),
           snaive = snaive(tr, h = h), deriva = rwf(tr, h = h, drift = TRUE))

# (a) Tres metricas de las cuatro referencias (MASE con m = 4: la serie tiene estacion)
round(t(sapply(fc, function(f) accuracy(f, te)["Test set", c("MAE", "MAPE", "MASE")])), 2)
#>          MAE MAPE MASE
#> media  28.31 6.36 1.77
#> naive  40.19 8.84 2.51
#> snaive 10.44 2.49 0.65
#> deriva 37.15 8.16 2.32

# (b) Cuanto se mueve la serie respecto de su nivel, en la prueba
round(c(minimo = min(te), maximo = max(te), media = mean(te),
        recorrido_sobre_nivel = 100 * (max(te) - min(te)) / mean(te)), 1)
#>                minimo                maximo                 media recorrido_sobre_nivel 
#>                 374.0                 491.0                 424.3                  27.6 
