# Verificador A · R4 cap. 6 (M1-M6): repite con código propio las cifras de las
# entradas propias y las de R dentro de las citables. Rscript vR4A_software.R
suppressPackageStartupMessages(library(forecast))
cat(R.version.string, "| forecast", as.character(packageVersion("forecast")), "\n")
ap <- AirPassengers
f4 <- function(x) round(x, 4)
sec <- function(s) cat("\n====", s, "====\n")

sec("M1 · c6-m1-05 / -60: filas y avisos de accuracy()")
fit <- Arima(ap, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)
avisos <- character(0)
a1 <- withCallingHandlers(accuracy(fit),
  warning = function(w) { avisos <<- c(avisos, conditionMessage(w)); invokeRestart("muffleWarning") },
  message = function(m) { avisos <<- c(avisos, conditionMessage(m)); invokeRestart("muffleMessage") })
print(rownames(a1)); cat("avisos/mensajes:", length(avisos), "\n")
cat("RMSE residuales (144):", f4(a1[, "RMSE"]), " a mano:", f4(sqrt(mean((ap - fitted(fit))^2))), "\n")
tr <- window(ap, end = c(1958, 12)); te <- window(ap, start = c(1959, 1))
fc <- forecast(Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = 24)
a2 <- accuracy(fc, te); print(rownames(a2)); print(f4(a2[, c("RMSE", "MAE", "MAPE", "MASE")]))
cat("razón 43.18/8.84:", f4(a2[2, "RMSE"] / a2[1, "RMSE"]), "\n")

sec("M1 · c6-m1-22 y M3 · c6-m3-60: 61 orígenes, h = 12")
far <- function(y, h, ba = FALSE) forecast(Arima(y, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0,
                                             biasadj = ba), h = h, biasadj = ba)
E  <- tsCV(ap, far, h = 12, initial = 71)
E2 <- tsCV(ap, function(y, h) far(y, h, TRUE), h = 12, initial = 71)
comp <- which(rowSums(!is.na(E)) == 12)
cat("orígenes completos:", length(comp), " errores:", sum(!is.na(E[comp, ])), "\n")
r_out <- sqrt(mean(E[comp, ]^2)); cat("RMSE fuera:", f4(r_out), " razón con residuales:", f4(r_out / a1[, "RMSE"]), "\n")
cat("MAE fuera:", f4(mean(abs(E[comp, ]))), " biasadj RMSE:", f4(sqrt(mean(E2[comp, ]^2))),
    " biasadj MAE:", f4(mean(abs(E2[comp, ]))), "\n")
fcb <- forecast(Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0, biasadj = TRUE), h = 24, biasadj = TRUE)
cat("partición, biasadj: RMSE", f4(sqrt(mean((te - fcb$mean)^2))), " MAE", f4(mean(abs(te - fcb$mean))), "\n")
# factor de biasadj (c6-m3-08)
fl <- forecast(Arima(log(tr), order = c(0, 1, 1), seasonal = c(0, 1, 1)), h = 24, level = 95)
s2 <- ((fl$upper[, 1] - fl$mean) / qnorm(0.975))^2
cat("máx |biasadj − exp(mu)(1+s2/2)|:", signif(max(abs(fcb$mean - exp(fl$mean) * (1 + s2 / 2))), 3),
    "  máx |sin biasadj − exp(mu)|:", signif(max(abs(fc$mean - exp(fl$mean))), 3), "\n")

sec("M1 · c6-m1-18/-20/-21/-25: identidades")
set.seed(11)
sim <- function(n, k, R = 20000) { X <- cbind(1, matrix(rnorm(n * (k - 1)), n)); H <- X %*% solve(crossprod(X), t(X))
  mean(replicate(R, { e <- rnorm(n); sum(((diag(n) - H) %*% e)^2) / n })) }
cat("E[SSR/n] n=60,k=5:", f4(sim(60, 5, 4000)), " vs", f4(1 - 5 / 60), "\n")
razon <- function(k, n) (1 + k / n) / (1 - k / n)
cat("razón k=2,n=144:", f4(razon(2, 144)), " raíz:", f4(sqrt(razon(2, 144))), " k=20,n=60:", f4(razon(20, 60)), "\n")
cat("log razón vs 2k/n (k=2,n=144):", f4(log(razon(2, 144))), f4(4 / 144), "\n")
# Cryer y Chan p. 203-204: factor exacto a un paso con tendencia lineal, n = 144
n <- 144; X <- cbind(1, 1:n); x0 <- c(1, n + 1)
cat("factor exacto tendencia lineal, h=1:", f4(1 + drop(t(x0) %*% solve(crossprod(X)) %*% x0)), " 1+4/n:", f4(1 + 4 / n), "\n")

sec("M1 · c6-m1-15: Ljung-Box del airline (24 rezagos, fitdf 2)")
lb <- Box.test(residuals(Arima(log(ap), order = c(0, 1, 1), seasonal = c(0, 1, 1))), lag = 24, type = "Ljung", fitdf = 2)
cat("Q", f4(lb$statistic), " p", f4(lb$p.value), "\n")

sec("M2 · tabla, c6-m2-12/-13, equivalencias (c6-m2-60) y semianchos (c6-m2-09/-61)")
refs <- list(Media = meanf(tr, h = 24), Naive = naive(tr, h = 24), SNaive = snaive(tr, h = 24),
             Deriva = rwf(tr, h = 24, drift = TRUE))
print(round(t(sapply(refs, function(f) accuracy(f, te)["Test set", c("RMSE", "MAE", "MAPE")])), 2))
eq <- c(media = max(abs(meanf(tr, h = 24)$mean - forecast(Arima(tr, order = c(0, 0, 0), include.mean = TRUE), h = 24)$mean)),
        naive = max(abs(naive(tr, h = 24)$mean - forecast(Arima(tr, order = c(0, 1, 0)), h = 24)$mean)),
        snaive = max(abs(snaive(tr, h = 24)$mean - forecast(Arima(tr, order = c(0, 0, 0), seasonal = c(0, 1, 0)), h = 24)$mean)),
        deriva = max(abs(rwf(tr, h = 24, drift = TRUE)$mean - forecast(Arima(tr, order = c(0, 1, 0), include.drift = TRUE), h = 24)$mean)))
print(signif(eq, 2))
sa <- function(f) (f$upper[, 2] - f$mean)
nv <- sa(naive(tr, h = 24)); cat("naive semiancho h=1,4,12,24 / h=1:", f4(nv[c(1, 4, 12, 24)] / nv[1]), "\n")
sn <- sa(snaive(tr, h = 24)); cat("snaive h=13/h=1:", f4(sn[13] / sn[1]), " h=12/h=1:", f4(sn[12] / sn[1]), "\n")
mf <- sa(meanf(tr, h = 24)); ma <- sa(forecast(Arima(tr, order = c(0, 0, 0)), h = 24))
cat("media: meanf", round(mf[1], 2), " Arima", round(ma[1], 2), " cociente", f4(mf[1] / ma[1]),
    " sqrt(1+1/T)", f4(sqrt(1 + 1 / 120)), " t/z", f4(qt(0.975, 119) / qnorm(0.975)),
    " sd/sigmaML", f4(sd(tr) / sqrt(Arima(tr, order = c(0, 0, 0))$sigma2)), "\n")
dr <- sa(rwf(tr, h = 24, drift = TRUE)); da <- sa(forecast(Arima(tr, order = c(0, 1, 0), include.drift = TRUE), h = 24))
cat("deriva h=24: rwf", round(dr[24], 2), " Arima", round(da[24], 2), " cociente", f4(dr[24] / da[24]),
    " sqrt(1+h/(T-1))", f4(sqrt(1 + 24 / 119)), "\n")
cat("airline RMSE partición:", f4(a2[2, "RMSE"]), "\n")

sec("M3 · c6-m3-10: 61 orígenes, snaive frente a deriva")
Es <- tsCV(ap, function(y, h) snaive(y, h = h), h = 12, initial = 71)[comp, ]
Ed <- tsCV(ap, function(y, h) rwf(y, h = h, drift = TRUE), h = 12, initial = 71)[comp, ]
rm_s <- sqrt(rowMeans(Es^2)); rm_d <- sqrt(rowMeans(Ed^2)); ma_s <- rowMeans(abs(Es)); ma_d <- rowMeans(abs(Ed))
conf <- which((rm_s < rm_d) != (ma_s < ma_d))
org <- time(ap)[comp]
fechas <- sprintf("%d-%02d", floor(org + 1e-9), round((org - floor(org + 1e-9)) * 12) + 1)
cat("conflictos:", length(conf), "de", length(comp), "=", round(100 * length(conf) / length(comp), 2), "%\n")
cat("fechas (origen = último dato):", fechas[conf], "\n")
print(round(cbind(rmse_sn = rm_s, rmse_dr = rm_d, mae_sn = ma_s, mae_dr = ma_d)[conf[1:4], ], 2))
cat("¿en todos gana la deriva por MAE y snaive por RMSE?", all(ma_d[conf] < ma_s[conf] & rm_s[conf] < rm_d[conf]), "\n")

sec("M4 · escenario de dos valores y TRM")
f <- seq(100, 200, by = 0.01)
mape <- 100 * (0.5 * abs(100 - f) / 100 + 0.5 * abs(200 - f) / 200); rmse <- sqrt(0.5 * (100 - f)^2 + 0.5 * (200 - f)^2)
mae <- 0.5 * abs(100 - f) + 0.5 * abs(200 - f)
cat("min MAPE en", f[which.min(mape)], "(", min(mape), "%) | MAPE(150)", mape[f == 150], " MAPE(200)", mape[f == 200],
    "| min RMSE en", f[which.min(rmse)], "| MAE rango en [100,200]:", range(mae), "\n")
trm <- ts(read.csv("Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")$trm, start = c(2015, 1), frequency = 12)
ret <- diff(log(trm)) * 100; nr <- length(ret)
trr <- subset(ret, end = nr - 24); ter <- as.numeric(ret)[(nr - 23):nr]; p <- as.numeric(meanf(trr, h = 24)$mean)
ape <- 100 * abs((ter - p) / ter)
cat("n ret", nr, "| MAPE", f4(mean(ape)), " mediana", f4(median(ape)), " máx", f4(max(ape)), " mes", f4(ter[which.max(ape)]), "\n")
cat("MPE", f4(mean(100 * (ter - p) / ter)), " MAE", f4(mean(abs(ter - p))), " RMSE", f4(sqrt(mean((ter - p)^2))),
    " MASE(m=1, Q del entrenamiento)", f4(mean(abs(ter - p)) / mean(abs(diff(as.numeric(trr))))), "\n")
cat("sMAPE capítulo", f4(200 * mean(abs(ter - p) / (abs(ter) + abs(p)))), " forma FPP3", f4(200 * mean(abs(ter - p) / (ter + p))),
    " min |y|+|yhat|", f4(min(abs(ter) + abs(p))), " min |y|", f4(min(abs(ter))), "\n")
cat("signos de los ret: neg", sum(ret < 0), " pos", sum(ret > 0), " cambios de signo", sum(diff(sign(ret)) != 0),
    " |ret|<0.1:", sum(abs(ret) < 0.1), "\n")
cat("sMAPE con y = 100: abajo 50", f4(200 * 50 / 150), " arriba 50", f4(200 * 50 / 250),
    "| con ŷ = 150 fijo: y=100", f4(200 * 50 / 250), " y=200", f4(200 * 50 / 350), "\n")
cat("MAPE con y = 100 fijo: ŷ=50", 50, " ŷ=150", 50, "| MAPE con ŷ = 150 fijo: y=100", 50, " y=200", 25, "\n")
cat("min AirPassengers:", min(ap), "\n")

sec("M5 · Q, MASE, accuracy() con ts y sin ts")
Qf <- function(x, m) mean(abs(diff(as.numeric(x), lag = m)))
cat("Q m=12 con 72/120/132:", f4(Qf(window(ap, end = c(1954, 12)), 12)), f4(Qf(tr, 12)), f4(Qf(window(ap, end = c(1959, 12)), 12)), "\n")
fs <- snaive(tr, h = 24); e <- as.numeric(te) - as.numeric(fs$mean)
cat("MASE snaive", f4(mean(abs(e)) / Qf(tr, 12)), " años:", f4(mean(abs(e[1:12])) / Qf(tr, 12)), f4(mean(abs(e[13:24])) / Qf(tr, 12)), "\n")
cat("accuracy ts", f4(accuracy(fs, te)["Test set", "MASE"]), " numeric", f4(accuracy(fs, as.numeric(te))["Test set", "MASE"]),
    " Q m=1", f4(Qf(tr, 1)), " d=1,D=0", f4(accuracy(fs, te, d = 1, D = 0)["Test set", "MASE"]), "\n")
cat("diferencia %:", round(100 * (accuracy(fs, as.numeric(te))["Test set", "MASE"] / accuracy(fs, te)["Test set", "MASE"] - 1), 1), "\n")
Q72 <- Qf(window(ap, end = c(1954, 12)), 12)
cat("MASE por horizonte (61 orígenes, Q72):", round(range(colMeans(abs(Es)) / Q72), 3), "\n")
k <- accuracy(snaive(tr * 1000, h = 24), te * 1000)["Test set", c("RMSE", "MAE", "MAPE", "MASE")] /
     accuracy(fs, te)["Test set", c("RMSE", "MAE", "MAPE", "MASE")]; print(f4(k))
cat("periódica Q:", Qf(rep(1:12, 5), 12), " constante:", Qf(rep(3, 60), 1), "\n")

sec("M6 · montajes (reproduce el armado de la plantilla) y rejilla de 36")
y <- as.numeric(log(ap)); P <- 13; X <- as.data.frame(embed(y, P + 1)); colnames(X) <- c("y", paste0("l", 1:P))
X$t <- (P + 1):length(y); dev <- X[1:(nrow(X) - 24), ]; fin <- X[(nrow(X) - 23):nrow(X), ]
set.seed(2026); pl <- sample(rep(1:5, length.out = nrow(dev)))
cr <- paste0("l", 1:P)
vec <- function(tr, te, k) sapply(seq_len(nrow(te)), function(i) {
  d <- sqrt(colSums((t(as.matrix(tr[, cr])) - as.numeric(te[i, cr]))^2)); mean(tr$y[order(d)[1:k]]) })
ev <- function(pr) {
  ek <- unlist(lapply(1:5, function(k) dev$y[pl == k] - pr(dev[pl != k, ], dev[pl == k, ])))
  i0 <- floor(nrow(dev) / 2)
  eo <- unlist(lapply(i0:(nrow(dev) - 1), function(i) dev$y[i + 1] - pr(dev[1:i, ], dev[i + 1, , drop = FALSE])))
  ef <- fin$y - pr(dev, fin)
  r <- c(kfold = sqrt(mean(ek^2)), om = sqrt(mean(eo^2)), fin = sqrt(mean(ef^2)))
  c(round(r, 4), opt_k = round(100 * (1 - r[1] / r[3]), 1), opt_om = round(100 * (1 - r[2] / r[3]), 1), media_err_fin = round(mean(ef), 4))
}
mods <- list(rezagos = function(tr, te) predict(lm(y ~ . - t, data = tr), te),
             v1 = function(tr, te) vec(tr, te, 1), v3 = function(tr, te) vec(tr, te, 3),
             tend = function(tr, te) predict(lm(y ~ t + factor(((t - 1) %% 12) + 1), data = tr), te),
             poli = function(tr, te) predict(lm(y ~ poly(t, 8), data = tr), te))
print(t(sapply(mods, ev)))
mm <- function(t) ((t - 1) %% 12) + 1; mx <- tapply(dev$y, mm(dev$t), max)
cat("bloque final sobre el máximo de su mes:", sum(fin$y > mx[as.character(mm(fin$t))]), "/ 24; sobre el máximo global:",
    sum(fin$y > max(dev$y)), "\n")
# rejilla de 36
ly <- log(ap); trn <- window(ly, end = c(1956, 12)); val <- window(ap, start = c(1957, 1), end = c(1958, 12))
tv <- window(ly, end = c(1958, 12)); tst <- window(ap, start = c(1959, 1))
g <- expand.grid(p = 0:2, q = 0:2, P = 0:1, Q = 0:1)
res <- t(apply(g, 1, function(o) {
  f1 <- Arima(trn, order = c(o[1], 1, o[2]), seasonal = c(o[3], 1, o[4]))
  f2 <- Arima(tv, order = c(o[1], 1, o[2]), seasonal = c(o[3], 1, o[4]))
  c(aicc = f1$aicc, val = sqrt(mean((val - exp(forecast(f1, h = 24)$mean))^2)),
    tst = sqrt(mean((tst - exp(forecast(f2, h = 24)$mean))^2)))
}))
G <- cbind(g, round(res, 2))
cat("ganador validación:\n"); print(G[which.min(G$val), ]); cat("ganador AICc:\n"); print(G[which.min(G$aicc), ])
cat("promedio prueba de los 36:", round(mean(G$tst), 2), " razón real/prometido del ganador de validación:",
    round(100 * (G$tst[which.min(G$val)] / G$val[which.min(G$val)] - 1), 0), "%\n")
