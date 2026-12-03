# vR3: recálculo independiente de las cifras nuevas de la R3 del cap. 6
# (verificador; no usa genera_cap6.R). Rscript diagnostico/cap6/comprobaciones/vR3_cifras.R
suppressPackageStartupMessages({library(forecast); library(jsonlite)})
r4 <- function(x) round(x, 4)
Q <- function(x, m) { x <- as.numeric(x); if (m > 1) mean(abs(diff(x, lag = m))) else mean(abs(diff(x))) }
cat("== M5: AirPassengers\n")
ap <- AirPassengers
cat("Q(m=12) con 72/120/132 meses:", r4(c(Q(window(ap, end=c(1954,12)),12), Q(window(ap,end=c(1958,12)),12), Q(window(ap,end=c(1959,12)),12))), "\n")
tr <- window(ap, end = c(1958, 12)); te <- window(ap, start = c(1959, 1))
fc <- snaive(tr, h = 24); e <- as.numeric(te) - as.numeric(fc$mean)
q12 <- Q(tr, 12); q1 <- Q(tr, 1)
cat("Q12, Q1:", r4(c(q12, q1)), " MASE total:", r4(mean(abs(e))/q12), "\n")
cat("MASE h1-12, h13-24:", r4(c(mean(abs(e[1:12]))/q12, mean(abs(e[13:24]))/q12)), "\n")
cat("accuracy ts:", r4(accuracy(fc, te)["Test set","MASE"]),
    " as.numeric:", r4(accuracy(fc, as.numeric(te))["Test set","MASE"]),
    " d=1,D=0:", r4(accuracy(fc, te, d = 1, D = 0)["Test set","MASE"]), "\n")
cat("Pronóstico h=13..24 == valores de 1958?", all(as.numeric(fc$mean)[13:24] == as.numeric(window(ap, start=c(1958,1), end=c(1958,12)))), "\n")
cat("Pronóstico h=1..12 == valores de 1958?", all(as.numeric(fc$mean)[1:12] == as.numeric(window(ap, start=c(1958,1), end=c(1958,12)))), "\n")
cat("== M10: TRM\n")
d <- read.csv("Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")
cat("filas:", nrow(d), "de", d$mes[1], "a", d$mes[nrow(d)], "; T0=90 ->", d$mes[90], "\n")
trm <- ts(d$trm, start = c(2015, 1), frequency = 12)
ent <- as.numeric(trm)[1:90]
q1t <- Q(ent, 1); q12t <- Q(ent, 12)
cat("Q m=1:", r4(q1t), " Q m=12:", r4(q12t), " razón:", r4(q12t/q1t), "\n")
y <- as.numeric(trm); H <- 12; orig <- 90:(length(y) - H)
E <- t(sapply(orig, function(T) y[T + 1:H] - y[T]))
cat("orígenes completos:", length(orig), "\n")
cat("MAE naïve:", r4(mean(abs(E))), " RMSE naïve:", r4(sqrt(mean(E^2))), " MASE m=1:", r4(mean(abs(E))/q1t), "\n")
cat("MASE naïve por h (m=1):", r4(colMeans(abs(E))/q1t), "\n")
js <- fromJSON("precalculo/salidas/cap6_evaluacion.json", simplifyVector = FALSE)
tt <- js$casos$trm$tabla
for (f in tt) cat(sprintf("  %-18s MAE %8.2f  MASE json %.4f  MAE/Q1 %.4f  MAE/Q12 %.4f\n", f$metodo, f$mae, f$mase, f$mae/q1t, f$mae/q12t))
cat("== M9: colas TRM\n")
r <- residuals(Arima(trm, order = c(0,1,0))); z <- (r - mean(r))/sd(r)
cat("curtosis, asimetría:", r4(c(mean(z^4), mean(z^3))), "\n")
cat("== M10: Nilo\n")
cat("Q m=1 con 60 años:", r4(Q(window(Nile, end = 1930), 1)), "; T0=60 ->", time(Nile)[60], "; orígenes h=5:", length(60:(100-5)), "\n")
cat("== M3: media/mediana\n")
set.seed(2026); Y <- rlnorm(200000); rej <- seq(0.5, 3, length.out = 501)
f_rmse <- rej[which.min(sapply(rej, function(f) mean((Y - f)^2)))]
f_mae  <- rej[which.min(sapply(rej, function(f) mean(abs(Y - f))))]
print(round(c(min_rmse = f_rmse, media = mean(Y), min_mae = f_mae, mediana = median(Y)), 3))
