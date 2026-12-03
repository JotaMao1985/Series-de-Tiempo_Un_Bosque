library(forecast)
mg <- fpp3::aus_migration                   # migracion neta trimestral por estado
x <- mg[mg$State == "WA", ]; x <- x[order(x$Quarter), ]
y <- ts(x$NOM, start = c(1981, 2), frequency = 4)
length(y); end(y)

h <- 12; n <- length(y)
tr <- subset(y, end = n - h); te <- as.numeric(subset(y, start = n - h + 1))
te                                          # la prueba: tres anos

pron <- list(media = meanf(tr, h = h), naive = naive(tr, h = h), snaive = snaive(tr, h = h))
ape <- sapply(pron, function(f) 100 * abs((te - as.numeric(f$mean)) / te))

# (a) El MAPE de la media, su mediana y el trimestre que lo arrastra
round(c(MAPE = mean(ape[, "media"]), mediana = median(ape[, "media"]),
        maximo = max(ape[, "media"]), y_en_el_maximo = te[which.max(ape[, "media"])]), 2)

# (b) Los tres metodos ordenados por MAPE y por MAE
round(rbind(MAPE = colMeans(ape),
            MAE  = sapply(pron, function(f) mean(abs(te - as.numeric(f$mean))))), 2)
