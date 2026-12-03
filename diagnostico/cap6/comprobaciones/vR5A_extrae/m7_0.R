library(forecast)
ob <- fpp3::aus_outbound                    # salidas mensuales de residentes, por destino y motivo
x <- ob[ob$Country == "Fiji" & ob$Purpose == "Holiday", ]; x <- x[order(x$Month), ]
y <- ts(log(x$Count), start = c(2005, 1), frequency = 12)
length(y); end(y)
#> [1] 150
#> [1] 2017    6

h <- 12; n <- length(y); T0 <- n - h - 35     # 36 origenes = 3h
c(primer_origen = T0, ultimo = n - h)
#> primer_origen        ultimo 
#>           103           138 

# Tendencia + indicadoras de mes, reajustada en cada origen
errores <- function(w = NULL) t(sapply(T0:(n - h), function(T) {
  a  <- if (is.null(w)) 1 else T - w + 1          # expansiva o deslizante
  tr <- ts(y[seq(a, T)], start = time(y)[a], frequency = 12)
  y[(T + 1):(T + h)] - as.numeric(forecast(tslm(tr ~ trend + season), h = h)$mean)
}))
E <- list(expansiva = errores(), deslizante_48 = errores(48))

# (a) RMSE global y por horizonte, en logaritmos
round(sapply(E, function(e) c(global = sqrt(mean(e^2)),
                              h1 = sqrt(mean(e[, 1]^2)), h6 = sqrt(mean(e[, 6]^2)),
                              h12 = sqrt(mean(e[, 12]^2)))), 4)
#>        expansiva deslizante_48
#> global    0.2483        0.0894
#> h1        0.2041        0.0743
#> h6        0.2394        0.0856
#> h12       0.2891        0.1034

# (b) El mismo recorrido con tsCV(): initial es el origen MENOS uno
Ecv <- tsCV(y, function(x, h) forecast(tslm(x ~ trend + season), h = h), h = h, initial = T0 - 1)
Ecv <- Ecv[which(rowSums(!is.na(Ecv)) == h), ]
c(filas = nrow(Ecv), diferencia_maxima = max(abs(Ecv - E$expansiva)))
#>             filas diferencia_maxima 
#>                36                 0 