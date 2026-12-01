library(forecast)
kms <- Seatbelts[, "kms"]           # distancia recorrida
pp  <- Seatbelts[, "PetrolPrice"]   # precio de la gasolina
length(kms); start(kms); end(kms)

# (a) la ACF en 1, 12, 24 y 36, en niveles y sobre la serie diferenciada
firma <- function(y) round(Acf(y, lag.max = 36, plot = FALSE)$acf[c(2, 13, 25, 37)], 3)
tabla <- rbind(kms = firma(kms), "diff(kms)" = firma(diff(kms)),
               precio = firma(pp), "diff(precio)" = firma(diff(pp)))
colnames(tabla) <- c("r1", "r12", "r24", "r36")
tabla
round(c(banda_niveles = 1.96 / sqrt(length(kms)), banda_diff = 1.96 / sqrt(length(kms) - 1)), 3)

# (c) cuantos rezagos dibujan acf() y Acf() si no se les pide nada
c(acf = length(acf(kms, plot = FALSE)$acf) - 1, Acf = length(Acf(kms, plot = FALSE)$acf) - 1)
