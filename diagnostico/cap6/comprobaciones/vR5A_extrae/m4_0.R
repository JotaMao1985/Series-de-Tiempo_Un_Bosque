library(forecast)
mg <- fpp3::aus_migration                   # migracion neta trimestral por estado
x <- mg[mg$State == "WA", ]; x <- x[order(x$Quarter), ]
y <- ts(x$NOM, start = c(1981, 2), frequency = 4)
length(y); end(y)
#> [1] 170
#> [1] 2023    3

h <- 12; n <- length(y)
tr <- subset(y, end = n - h); te <- as.numeric(subset(y, start = n - h + 1))
te                                          # la prueba: tres anos
#>  [1] -2155  -633    12  -701   110  7179  8749 14748 15028 19537 14942 18122

pron <- list(media = meanf(tr, h = h), naive = naive(tr, h = h), snaive = snaive(tr, h = h))
ape <- sapply(pron, function(f) 100 * abs((te - as.numeric(f$mean)) / te))

# (a) El MAPE de la media, su mediana y el trimestre que lo arrastra
round(c(MAPE = mean(ape[, "media"]), mediana = median(ape[, "media"]),
        maximo = max(ape[, "media"]), y_en_el_maximo = te[which.max(ape[, "media"])]), 2)
#>           MAPE        mediana         maximo y_en_el_maximo 
#>        3713.72          75.59       38155.80          12.00 

# (b) Los tres metodos ordenados por MAPE y por MAE
round(rbind(MAPE = colMeans(ape),
            MAE  = sapply(pron, function(f) mean(abs(te - as.numeric(f$mean))))), 2)
#>        media   naive  snaive
#> MAPE 3713.72  1912.4 1074.56
#> MAE  7707.55 10228.5 9299.58