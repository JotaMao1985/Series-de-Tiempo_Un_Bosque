# Verificador A, R5 cap. 6: cifras de prosa y lecturas de los «Para practicar» que no estan bajo #>, y
# comprobaciones de juicio, con codigo propio (no copiado de los bloques).
suppressPackageStartupMessages(library(forecast))
rmse <- function(e) sqrt(mean(e^2)); mae <- function(e) mean(abs(e))
cat("== M1 · gas: razon residual/pronostico en mas origenes (diciembre de 1975 a 1993)\n")
r <- sapply(1975:1993, function(a) {
  tr <- window(gas, end = c(a, 12)); te <- window(gas, start = c(a + 1, 1), end = c(a + 1, 12))
  f <- Arima(log(tr), order = c(0, 1, 1), seasonal = c(0, 1, 1))
  res <- tr - exp(fitted(f))                       # residuales en la escala original, a mano
  pr <- te - exp(forecast(f, h = 12)$mean)
  c(res = rmse(res), pro = rmse(pr), razon = rmse(pr) / rmse(res))
})
colnames(r) <- 1975:1993; print(round(r, 2))
cat("orígenes con razon < 1:", sum(r["razon", ] < 1), "de", ncol(r), "\n")
f0 <- Arima(log(gas), order = c(0, 1, 1), seasonal = c(0, 1, 1))
cat("RMSE residuales toda la serie, en log:", round(rmse(residuals(f0)), 4),
    " en gas:", round(rmse(gas - exp(fitted(f0))), 2), "\n")

cat("\n== M2 · aus_livestock Victoria\n")
lv <- tsibbledata::aus_livestock
for (a in c("Calves", "Lambs")) {
  x <- lv[lv$Animal == a & lv$State == "Victoria", ]; x <- x[order(x$Month), ]
  y <- ts(x$Count, start = c(1972, 7), frequency = 12)
  tr <- head(as.numeric(y), -24); te <- tail(as.numeric(y), 24)
  p <- list(media = rep(mean(tr), 24), naive = rep(tail(tr, 1), 24),
            snaive = rep(tail(tr, 12), 2),
            deriva = tail(tr, 1) + (1:24) * (tail(tr, 1) - tr[1]) / (length(tr) - 1))
  print(round(sapply(p, function(f) c(RMSE = rmse(te - f), MAE = mae(te - f)))))
  st <- feasts::feat_stl(as.numeric(y), .period = 12)
  cat(a, " fuerza estacional STL:", round(st[grep("seasonal_strength", names(st))], 3), " nsdiffs:", nsdiffs(y),
      " ACF lag 12 de diff:", round(acf(diff(y), 12, plot = FALSE)$acf[13], 3), "\n")
}

cat("\n== M3 · aus_vehicle_sales Passenger, 60 origenes\n")
av <- fpp3::aus_vehicle_sales
y <- as.numeric(av$Count[av$Type == "Passenger"][order(av$Month[av$Type == "Passenger"])])
O <- (length(y) - 12 - 59):(length(y) - 12)
em <- t(sapply(O, function(T) y[T + 1:12] - mean(y[1:T]))); en <- t(sapply(O, function(T) y[T + 1:12] - y[T]))
cat("n errores:", length(em), " RMSE", round(c(rmse(em), rmse(en))), " MAE", round(c(mae(em), mae(en))), "\n")
cat("discrepan:", sum((apply(em, 1, rmse) < apply(en, 1, rmse)) != (apply(em, 1, mae) < apply(en, 1, mae))), "\n")
print(round(rbind(media = quantile(abs(em), c(.5, .9, 1)), naive = quantile(abs(en), c(.5, .9, 1)))))

cat("\n== M4 · aus_migration WA\n")
mg <- fpp3::aus_migration; x <- mg[mg$State == "WA", ]; x <- x[order(x$Quarter), ]
y <- x$NOM; te <- tail(y, 12); tr <- head(y, -12)
cat("prueba:", te, "\n negativos:", sum(te < 0), " min |y| en la prueba:", min(abs(te)), "\n")
ape_m <- 100 * abs((te - mean(tr)) / te)
cat("MAPE media", round(mean(ape_m), 2), " max", round(max(ape_m), 2), " cuota del maximo en la suma",
    round(max(ape_m) / sum(ape_m), 3), " MAPE sin ese trimestre", round(mean(ape_m[-which.max(ape_m)]), 2), "\n")
cat("negativos en el entrenamiento:", sum(tr < 0), " de", length(tr), "\n")

cat("\n== M5 · aus_accommodation: la escala que usa accuracy() con la prueba como vector\n")
ac <- fpp3::aus_accommodation
x <- ac[ac$State == "New South Wales", ]; x <- x[order(x$Date), ]
y <- ts(x$Takings, start = c(1998, 1), frequency = 4); tr <- head(y, -8); te <- tail(as.numeric(y), 8)
e <- te - as.numeric(snaive(tr, h = 8)$mean)
cat("MAE/Q4 =", round(mae(e) / mean(abs(diff(as.numeric(tr), 4))), 3),
    " MAE/Q1 =", round(mae(e) / mean(abs(diff(as.numeric(tr), 1))), 3), "\n")

cat("\n== M6 · aus_arrivals Japan: ¿el k-fold de la regresion sobre rezagos es optimista con otras semillas?\n")
ar <- fpp3::aus_arrivals; x <- ar[ar$Origin == "Japan", ]; x <- x[order(x$Quarter), ]
yy <- log(x$Arrivals); P <- 5
X <- as.data.frame(embed(yy, P + 1)); colnames(X) <- c("y", paste0("l", 1:P)); X$t <- (P + 1):length(yy)
dev <- X[1:(nrow(X) - 16), ]; fin <- X[(nrow(X) - 15):nrow(X), ]
rz <- function(tr, te) predict(lm(y ~ . - t, data = tr), te)
pl <- function(tr, te) predict(lm(y ~ poly(t, 8), data = tr), te)
real_rz <- rmse(fin$y - rz(dev, fin)); real_pl <- rmse(fin$y - pl(dev, fin))
kf <- sapply(1:200, function(s) { set.seed(s); g <- sample(rep(1:5, length.out = nrow(dev)))
  c(rz = rmse(unlist(lapply(1:5, function(k) dev$y[g == k] - rz(dev[g != k, ], dev[g == k, ])))),
    pl = rmse(unlist(lapply(1:5, function(k) dev$y[g == k] - pl(dev[g != k, ], dev[g == k, ]))))) })
cat("bloque final: rezagos", round(real_rz, 4), " polinomio", round(real_pl, 4), "\n")
cat("k-fold rezagos (200 semillas): rango", round(range(kf["rz", ]), 4), "; semillas con k-fold < real:",
    sum(kf["rz", ] < real_rz), "de 200\n")
cat("k-fold polinomio (200 semillas): rango", round(range(kf["pl", ]), 4), "\n")

cat("\n== M7 · aus_outbound Fiji Holiday: ¿cambio la pendiente?\n")
ob <- fpp3::aus_outbound; x <- ob[ob$Country == "Fiji" & ob$Purpose == "Holiday", ]; x <- x[order(x$Month), ]
y <- ts(log(x$Count), start = c(2005, 1), frequency = 12)
print(round(tapply(x$Count, format(as.Date(x$Month), "%Y"), sum)))
for (rg in list(c(2005, 2008), c(2009, 2012), c(2013, 2017))) {
  w <- window(y, start = c(rg[1], 1), end = c(rg[2], 12))
  cat(sprintf("pendiente anual (log) %d-%d: %.4f\n", rg[1], rg[2], 12 * coef(tslm(w ~ trend + season))["trend"]))
}
cat("rango de origenes: datos de entrenamiento expansiva desde 2005-01; el primer origen es",
    format(time(y)[103]), "\n")

cat("\n== M8 · aus_births QLD: dm.test con varestimator por defecto (acf), para contraste\n")
bi <- fpp3::aus_births; x <- bi[bi$State == "QLD", ]; x <- x[order(x$Month), ]
y <- ts(x$Births, start = c(1975, 1), frequency = 12); n <- length(y); O <- (n - 12 - 59):(n - 12)
esn <- t(sapply(O, function(T) y[T + 1:12] - y[T - 12 + 1:12]))
e60 <- t(sapply(O, function(T) { tr <- ts(y[(T - 59):T], start = time(y)[T - 59], frequency = 12)
  y[T + 1:12] - as.numeric(forecast(tslm(tr ~ trend + season), h = 12)$mean) }))
cat("RMSE", round(c(snaive = rmse(esn), ult60 = rmse(e60)), 1), " gana %:",
    round(100 * mean(apply(e60, 1, rmse) < apply(esn, 1, rmse)), 1), "\n")
for (k in c(1, 6, 12)) cat("h", k, " p bartlett", round(dm.test(e60[, k], esn[, k], h = k, power = 2,
    varestimator = "bartlett")$p.value, 4), " p acf", round(dm.test(e60[, k], esn[, k], h = k, power = 2)$p.value, 4), "\n")

cat("\n== M9 · aus_vehicle_sales Other: cobertura y Winkler con codigo propio (40 = 2/0.05)\n")
y <- ts(av$Count[av$Type == "Other"][order(av$Month[av$Type == "Other"])], start = c(1994, 1), frequency = 12)
n <- length(y); O <- (n - 12 - 59):(n - 12)
cob <- function(fun) rowMeans(sapply(O, function(T) { tr <- ts(y[1:T], start = c(1994, 1), frequency = 12)
  f <- fun(tr); r <- y[T + 1:12]; c(c80 = mean(r >= f$lower[, 1] & r <= f$upper[, 1]),
  c95 = mean(r >= f$lower[, 2] & r <= f$upper[, 2]),
  w95 = mean((f$upper[, 2] - f$lower[, 2]) + 40 * ((f$lower[, 2] - r) * (r < f$lower[, 2]) + (r - f$upper[, 2]) * (r > f$upper[, 2])))) }))
M <- rbind(snaive = cob(function(tr) snaive(tr, h = 12, level = c(80, 95))),
           tslm = cob(function(tr) forecast(tslm(tr ~ trend + season), h = 12, level = c(80, 95))))
print(round(sweep(M, 2, c(100, 100, 1), "*"), 1))

cat("\n== M10 · gold\n")
y <- na.interp(gold); cat("na.interp == interpolacion lineal (approx):",
  isTRUE(all.equal(as.numeric(y), approx(seq_along(gold), gold, seq_along(gold))$y)), "\n")
h <- 5; n <- length(y); T0 <- n - h - 59; Q <- mean(abs(diff(as.numeric(y[1:T0]))))
met <- list(naive = function(x) rep(tail(x, 1), h), deriva = function(x) tail(x, 1) + (1:h) * (tail(x, 1) - x[1]) / (length(x) - 1),
            media = function(x) rep(mean(x), h), arima = function(x) as.numeric(forecast(Arima(x, order = c(0, 1, 1)), h = h)$mean))
te <- as.numeric(y[(n - h + 1):n]); tr <- as.numeric(y[1:(n - h)])
Qp <- mean(abs(diff(tr)))
una <- sapply(met, function(f) { e <- te - f(tr); c(RMSE = rmse(e), MAE = mae(e), MASE = mae(e) / Qp) })
cat("(a) una particion, ordenada por RMSE y por MASE (Q de su entrenamiento):\n"); print(round(una, 3))
cat("orden RMSE:", names(sort(una["RMSE", ])), " | orden MASE:", names(sort(una["MASE", ])), "\n")
E <- lapply(met, function(f) t(sapply(T0:(n - h), function(T) as.numeric(y[(T + 1):(T + h)]) - f(as.numeric(y[1:T])))))
mo <- sapply(E, function(e) c(RMSE = rmse(e), MASE = mae(e) / Q, MASE_h1 = mae(e[, 1]) / Q))
print(round(mo, 3))
cat("orden RMSE:", names(sort(mo["RMSE", ])), " | orden MASE:", names(sort(mo["MASE", ])), "\n")
cat("cambio medio diario |diff| en el primer entrenamiento (Q):", round(Q, 3), " en los ultimos 64 dias:",
    round(mean(abs(diff(as.numeric(y[T0:n])))), 3), "\n")
