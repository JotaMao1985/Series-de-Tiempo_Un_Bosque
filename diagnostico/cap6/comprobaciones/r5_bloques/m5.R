library(forecast)
ac <- fpp3::aus_accommodation               # ingresos trimestrales de alojamiento
serie <- function(estado) {
  x <- ac[ac$State == estado, ]; x <- x[order(x$Date), ]
  ts(x$Takings, start = c(1998, 1), frequency = 4)
}
act <- serie("Australian Capital Territory"); nsw <- serie("New South Wales")
length(act); end(act)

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

# (b) La misma cuenta con accuracy(), con la prueba como ts y como vector
n <- length(nsw); tr <- subset(nsw, end = n - h); te <- subset(nsw, start = n - h + 1)
fc <- snaive(tr, h = h)
round(c(ts = accuracy(fc, te)["Test set", "MASE"],
        numeric = accuracy(fc, as.numeric(te))["Test set", "MASE"]), 3)
