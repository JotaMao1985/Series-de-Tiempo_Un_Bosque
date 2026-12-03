library(forecast)
ac <- fpp3::aus_accommodation               # ingresos trimestrales de alojamiento
serie <- function(estado) {
  x <- ac[ac$State == estado, ]; x <- x[order(x$Date), ]
  ts(x$Takings, start = c(1998, 1), frequency = 4)
}
act <- serie("Australian Capital Territory"); nsw <- serie("New South Wales")
length(act); end(act)
#> [1] 74
#> [1] 2016    2

h <- 8
mase_a_mano <- function(y) {
  n <- length(y); tr <- subset(y, end = n - h); te <- subset(y, start = n - h + 1)
  Q <- mean(abs(diff(as.numeric(tr), lag = 4)))           # naive estacional, m = 4
  e_sn <- as.numeric(te) - as.numeric(snaive(tr, h = h)$mean)
  e_dr <- as.numeric(te) - as.numeric(rwf(tr, h = h, drift = TRUE)$mean)
  c(Q = Q, MAE_snaive = mean(abs(e_sn)), MAE_deriva = mean(abs(e_dr)),
    MASE_snaive = mean(abs(e_sn)) / Q, MASE_deriva = mean(abs(e_dr)) / Q,
    MASE_sn_h1a4 = mean(abs(e_sn[1:4])) / Q, MASE_sn_h5a8 = mean(abs(e_sn[5:8])) / Q)
}
# (a) y (c)
round(cbind(ACT = mase_a_mano(act), NSW = mase_a_mano(nsw)), 3)
#>                 ACT     NSW
#> Q             3.363  38.675
#> MAE_snaive   11.841 104.198
#> MAE_deriva   13.669 142.446
#> MASE_snaive   3.521   2.694
#> MASE_deriva   4.064   3.683
#> MASE_sn_h1a4  2.717   1.869
#> MASE_sn_h5a8  4.325   3.520

# (b) La misma cuenta con accuracy(), con la prueba como ts y como vector
n <- length(nsw); tr <- subset(nsw, end = n - h); te <- subset(nsw, start = n - h + 1)
fc <- snaive(tr, h = h)
round(c(ts = accuracy(fc, te)["Test set", "MASE"],
        numeric = accuracy(fc, as.numeric(te))["Test set", "MASE"]), 3)
#>      ts numeric 
#>   2.694   2.149 