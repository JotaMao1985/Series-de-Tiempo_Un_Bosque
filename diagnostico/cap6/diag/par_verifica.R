# Recalculo independiente de las cifras del cap. 6 (par academico).
# No lee cap6_evaluacion.json ni cap6_datos.js: replica los procedimientos desde cero.
# Uso: Rscript par_verifica.R  (desde diagnostico/cap6/diag/)
suppressMessages({library(forecast); library(tseries); library(jsonlite)})
options(width = 140)
raiz <- normalizePath(file.path(getwd(), "../../.."))
trm_csv <- read.csv(file.path(raiz, "Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv"))
trm <- ts(trm_csv$trm, start = c(2015, 1), frequency = 12)
js <- fromJSON(file.path(raiz, "precalculo/salidas/datos_series.json"))
cat("TRM del CSV publicado == TRM de datos_series.json:", isTRUE(all.equal(as.numeric(trm), js$trm$valores)), "\n")
ap <- AirPassengers; nilo <- Nile
sec <- function(x) cat("\n==================== ", x, " ====================\n")
winkler <- function(y, li, ls, nivel) { a <- 1 - nivel/100
  (ls - li) + (2/a) * ((li - y) * (y < li) + (y - ls) * (y > ls)) }

# Motor propio de origen movil: devuelve pronostico, bandas y errores (filas = origenes)
om <- function(y, f, T0, h, ventana = NULL) {
  orig <- T0:(length(y) - h)
  P <- L80 <- U80 <- L95 <- U95 <- R <- matrix(NA, length(orig), h); fallos <- 0
  for (i in seq_along(orig)) {
    Tt <- orig[i]; desde <- if (is.null(ventana)) 1 else Tt - ventana + 1
    fc <- tryCatch(f(subset(y, start = desde, end = Tt), h), error = function(e) NULL)
    if (is.null(fc)) { fallos <- fallos + 1; next }
    P[i, ] <- as.numeric(fc$mean); L80[i, ] <- fc$lower[, 1]; U80[i, ] <- fc$upper[, 1]
    L95[i, ] <- fc$lower[, 2]; U95[i, ] <- fc$upper[, 2]
    R[i, ] <- as.numeric(y)[(Tt + 1):(Tt + h)]
  }
  list(orig = orig, P = P, R = R, E = R - P, L80 = L80, U80 = U80, L95 = L95, U95 = U95, fallos = fallos)
}
enlog <- function(fc) { fc$mean <- exp(fc$mean); fc$lower <- exp(fc$lower); fc$upper <- exp(fc$upper); fc }
LV <- c(80, 95)
f_media  <- function(x, h) meanf(x, h = h, level = LV)
f_naive  <- function(x, h) naive(x, h = h, level = LV)
f_snaive <- function(x, h) snaive(x, h = h, level = LV)
f_deriva <- function(x, h) rwf(x, h = h, drift = TRUE, level = LV)
f_sarima <- function(x, h) forecast(Arima(x, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0), h = h, level = LV)
f_ets    <- function(x, h) enlog(forecast(ets(log(x)), h = h, level = LV))
f_stl    <- function(x, h) enlog(forecast(stlm(log(x), s.window = "periodic", method = "arima"), h = h, level = LV))
f_auto   <- function(x, h) forecast(auto.arima(x, lambda = 0), h = h, level = LV)
resumen <- function(o, Q) {
  e <- o$E; r <- o$R; p <- o$P
  c(rmse = sqrt(mean(e^2, na.rm = TRUE)), mae = mean(abs(e), na.rm = TRUE),
    mape = 100 * mean(abs(e / r), na.rm = TRUE), smape = 200 * mean(abs(e) / (abs(r) + abs(p)), na.rm = TRUE),
    mase = mean(abs(e), na.rm = TRUE) / Q, me = mean(e, na.rm = TRUE),
    cob80 = 100 * mean(r >= o$L80 & r <= o$U80, na.rm = TRUE), cob95 = 100 * mean(r >= o$L95 & r <= o$U95, na.rm = TRUE),
    w95 = mean(winkler(r, o$L95, o$U95, 95), na.rm = TRUE), ancho95 = mean(o$U95 - o$L95, na.rm = TRUE),
    fallos = o$fallos)
}

sec("M1 · residual frente a error")
fit <- Arima(ap, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0)
res <- as.numeric(residuals(fit, type = "response"))
cat("RMSE residuales 144:", round(sqrt(mean(res^2)), 4), "| sin los 13 primeros:", round(sqrt(mean(res[14:144]^2)), 4), "\n")
cat("coeficientes R (6 dec):", round(coef(fit), 6), "\n")
cat("razon 18.9154/10.155:", round(18.9154 / 10.155, 4), "\n")
for (kn in list(c(2, 144), c(20, 60))) { k <- kn[1]; n <- kn[2]
  cat(sprintf("k=%d n=%d: (1+k/n)/(1-k/n) = %.4f ; su raiz (razon de RMSE) = %.4f\n", k, n, (1+k/n)/(1-k/n), sqrt((1+k/n)/(1-k/n)))) }
cortes <- seq(72, 132, by = 6)
cv <- t(sapply(cortes, function(Tt) {
  ff <- Arima(subset(ap, start = 1, end = Tt), order = c(0,1,1), seasonal = c(0,1,1), lambda = 0)
  rr <- as.numeric(residuals(ff, type = "response"))
  e <- as.numeric(ap)[(Tt+1):(Tt+12)] - as.numeric(forecast(ff, h = 12)$mean)
  c(T = Tt, dentro = sqrt(mean(rr^2)), fuera = sqrt(mean(e^2)), razon = sqrt(mean(e^2)) / sqrt(mean(rr^2)))
}))
print(round(cv, 4))
cat("rango dentro:", round(range(cv[, "dentro"]), 4), "| rango fuera:", round(range(cv[, "fuera"]), 4),
    "| rango razon:", round(range(cv[, "razon"]), 4), "| cortes con razon < 1:", sum(cv[, "razon"] < 1), "de", nrow(cv), "\n")

sec("M2 · metodos de referencia como ARIMA")
tr <- window(ap, end = c(1958, 12)); te <- window(ap, start = c(1959, 1))
mf <- meanf(tr, h = 24); a000 <- forecast(Arima(tr, order = c(0,0,0), include.mean = TRUE), h = 24)
cat("meanf == ARIMA(0,0,0)+media (puntual):", isTRUE(all.equal(as.numeric(mf$mean), as.numeric(a000$mean), tolerance = 1e-6)), "\n")
cat("semiancho 95 % meanf h=1,12,24:", round((mf$upper[c(1,12,24), 2] - mf$mean[c(1,12,24)]), 3),
    "| ARIMA(0,0,0):", round((a000$upper[c(1,12,24), 2] - a000$mean[c(1,12,24)]), 3), "\n")
rw <- rwf(tr, h = 24, drift = TRUE); a010 <- forecast(Arima(tr, order = c(0,1,0), include.drift = TRUE), h = 24)
cat("rwf(drift) puntual == ARIMA(0,1,0)+deriva:", isTRUE(all.equal(as.numeric(rw$mean), as.numeric(a010$mean), tolerance = 1e-6)), "\n")
cat("semiancho 95 % rwf(drift) h=1,12,24:", round(rw$upper[c(1,12,24), 2] - rw$mean[c(1,12,24)], 3),
    "| ARIMA(0,1,0)+deriva:", round(a010$upper[c(1,12,24), 2] - a010$mean[c(1,12,24)], 3), "\n")
nv <- naive(tr, h = 24)
cat("naive: semiancho95(h)/semiancho95(1) en h=4,9,16:", round((nv$upper[c(4,9,16),2]-nv$mean[c(4,9,16)]) / (nv$upper[1,2]-nv$mean[1]), 4), "\n")

sec("M3 · biasadj en forecast")
cat("Cuerpo de forecast::InvBoxCox:\n"); print(body(forecast::InvBoxCox))
cat("Cuerpo de forecast:::InvBoxCoxf:\n"); print(body(forecast:::InvBoxCoxf))
fit_tr <- Arima(tr, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0)
f0 <- forecast(fit_tr, h = 24, biasadj = FALSE); f1 <- forecast(fit_tr, h = 24, biasadj = TRUE)
flog <- forecast(Arima(log(tr), order = c(0,1,1), seasonal = c(0,1,1)), h = 24)
s2 <- ((flog$upper[, 1] - flog$lower[, 1]) / (2 * qnorm(0.5 + 80/200)))^2
cat("h=1,12,24  mediana exp(mu):", round(f0$mean[c(1,12,24)], 4), "\n")
cat("           biasadj=TRUE   :", round(f1$mean[c(1,12,24)], 4), "\n")
cat("           exp(mu)*(1+s2/2):", round(exp(flog$mean[c(1,12,24)]) * (1 + s2[c(1,12,24)]/2), 4), "\n")
cat("           exp(mu+s2/2)    :", round(exp(flog$mean[c(1,12,24)] + s2[c(1,12,24)]/2), 4), "\n")
cat("           exp(mu)+s2/2    :", round(exp(flog$mean[c(1,12,24)]) + s2[c(1,12,24)]/2, 4), "\n")
for (lam in c(0.5)) {
  fl <- forecast(Arima(tr, order = c(0,1,1), seasonal = c(0,1,1), lambda = lam), h = 12, biasadj = FALSE)
  fb <- forecast(Arima(tr, order = c(0,1,1), seasonal = c(0,1,1), lambda = lam), h = 12, biasadj = TRUE)
  cat("lambda =", lam, ": biasadj/mediana en h=1,12:", round(fb$mean[c(1,12)] / fl$mean[c(1,12)], 6), "\n") }
e0 <- as.numeric(te) - as.numeric(f0$mean); e1 <- as.numeric(te) - as.numeric(f1$mean)
cat("Particion 1959-60 · MAE mediana", round(mean(abs(e0)), 4), "| MAE con biasadj", round(mean(abs(e1)), 4),
    "| RMSE mediana", round(sqrt(mean(e0^2)), 4), "| RMSE biasadj", round(sqrt(mean(e1^2)), 4), "\n")
fb_s <- function(x, h) forecast(Arima(x, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0), h = h, biasadj = TRUE, level = LV)
o_sar <- om(ap, f_sarima, 72, 12); o_sarb <- om(ap, fb_s, 72, 12)
cat("61 origenes · MAE mediana", round(mean(abs(o_sar$E)), 4), "| MAE biasadj", round(mean(abs(o_sarb$E)), 4),
    "| RMSE mediana", round(sqrt(mean(o_sar$E^2)), 4), "| RMSE biasadj", round(sqrt(mean(o_sarb$E^2)), 4), "\n")
cat("origenes en que biasadj baja el MAE del origen:", sum(rowMeans(abs(o_sarb$E)) < rowMeans(abs(o_sar$E))), "de 61\n")

sec("M3 · RMSE frente a MAE en 61 origenes (snaive vs deriva)")
o_sn <- om(ap, f_snaive, 72, 12); o_dr <- om(ap, f_deriva, 72, 12)
rs <- sqrt(rowMeans(o_sn$E^2)); rd <- sqrt(rowMeans(o_dr$E^2)); as_ <- rowMeans(abs(o_sn$E)); ad <- rowMeans(abs(o_dr$E))
conf <- sign(rs - rd) != sign(as_ - ad)
fecha <- function(Tt) sprintf("%d-%02d", 1949 + (Tt - 1) %/% 12, (Tt - 1) %% 12 + 1)
cat("conflictos:", sum(conf), "de", length(conf), "(", round(100 * mean(conf), 1), "% )\n")
tab <- data.frame(origen = fecha(o_sn$orig), rmse_sn = rs, rmse_dr = rd, mae_sn = as_, mae_dr = ad,
                  gana_rmse = ifelse(rs < rd, "snaive", "deriva"), gana_mae = ifelse(as_ < ad, "snaive", "deriva"))[conf, ]
print(transform(tab, rmse_sn = round(rmse_sn, 2), rmse_dr = round(rmse_dr, 2), mae_sn = round(mae_sn, 2), mae_dr = round(mae_dr, 2)), row.names = FALSE)

sec("M4 · TRM log-retornos y sMAPE")
ret <- diff(log(trm)) * 100; n <- length(ret)
trr <- subset(ret, start = 1, end = n - 24); ter <- as.numeric(ret)[(n - 23):n]; p <- rep(mean(trr), 24)
cat("n retornos:", n, "| sMAPE (200 media |e|/(|y|+|f|)):", round(200 * mean(abs(ter - p) / (abs(ter) + abs(p))), 4), "\n")
cat("MASE con Q naive (m=1):", round(mean(abs(ter - p)) / mean(abs(diff(as.numeric(trr)))), 4),
    "| con Q naive estacional (m=12):", round(mean(abs(ter - p)) / mean(abs(diff(as.numeric(trr), lag = 12))), 4), "\n")
cat("accuracy(meanf, ts de prueba) MASE:", round(accuracy(meanf(trr, h = 24), window(ret, start = time(ret)[n-23]))["Test set", "MASE"], 4), "\n")
cat("sMAPE una observacion y=100: f=50 ->", round(200*50/150, 4), "| f=150 ->", round(200*50/250, 4), "\n")
cat("MAPE una observacion y=100: f=50 ->", 50, "| f=150 ->", 50, "\n")
cat("min(AirPassengers):", min(ap), "| min de la prueba 1959-60:", min(te), "\n")

sec("M5 · como decide accuracy() la escala del MASE")
src <- c(deparse(forecast:::accuracy.forecast), deparse(forecast:::testaccuracy))
print(grep("frequency|lag|scale|seasonal|d <-|D <-", src, value = TRUE))
cat("Q seasonal tr:", round(mean(abs(diff(as.numeric(tr), lag = 12))), 4), "| Q no estacional:", round(mean(abs(diff(as.numeric(tr)))), 4), "\n")

sec("M6 · fuga: k-fold, origen movil de un paso y bloque final")
set.seed(2026)
y <- as.numeric(log(ap)); P <- 13
X <- as.data.frame(embed(y, P + 1)); colnames(X) <- c("y", paste0("l", 1:P)); X$t <- (P + 1):length(y)
dev <- X[1:(nrow(X) - 24), ]; fin <- X[(nrow(X) - 23):nrow(X), ]
pl <- sample(rep(1:5, length.out = nrow(dev)))
knn <- function(trd, ted, k) sapply(seq_len(nrow(ted)), function(i) {
  A <- as.matrix(trd[, paste0("l", 1:P)]); b <- as.numeric(ted[i, paste0("l", 1:P)])
  dd <- sqrt(rowSums((A - matrix(b, nrow(A), P, byrow = TRUE))^2)); mean(trd$y[order(dd)[1:k]]) })
mont <- list(rezagos = function(a, b) predict(lm(y ~ . - t, data = a), b),
             vecinos1 = function(a, b) knn(a, b, 1), vecinos3 = function(a, b) knn(a, b, 3),
             tendencia_mes = function(a, b) predict(lm(y ~ t + factor((t - 1) %% 12), data = a), b),
             polinomio8 = function(a, b) predict(lm(y ~ poly(t, 8), data = a), b))
fg <- t(sapply(mont, function(f) {
  ek <- unlist(lapply(1:5, function(k) dev$y[pl == k] - f(dev[pl != k, ], dev[pl == k, ])))
  ini <- floor(nrow(dev) / 2)
  eo <- sapply(ini:(nrow(dev) - 1), function(i) dev$y[i + 1] - f(dev[1:i, ], dev[i + 1, , drop = FALSE]))
  ef <- fin$y - f(dev, fin)
  # error del bloque final solo en su primer mes (horizonte 1 real de los modelos en t)
  c(kfold = sqrt(mean(ek^2)), origen_movil_1paso = sqrt(mean(eo^2)), bloque_final = sqrt(mean(ef^2)),
    bloque_final_mes1a6 = sqrt(mean(ef[1:6]^2)), bloque_final_mes19a24 = sqrt(mean(ef[19:24]^2)))
}))
fg <- cbind(fg, optimismo_kfold = 100 * (1 - fg[, 1] / fg[, 3]), optimismo_origen_movil = 100 * (1 - fg[, 2] / fg[, 3]))
print(round(fg, 4))
cat("Seleccion sobre la prueba (36 SARIMA, d=D=1):\n")
rej <- expand.grid(p = 0:2, q = 0:2, P = 0:1, Q = 0:1)
trs <- subset(ap, start = 1, end = 96); val <- as.numeric(ap)[97:120]; tst <- as.numeric(ap)[121:144]
sl <- t(sapply(seq_len(nrow(rej)), function(i) { g <- rej[i, ]
  a1 <- Arima(trs, order = c(g$p, 1, g$q), seasonal = c(g$P, 1, g$Q), lambda = 0)
  a2 <- Arima(subset(ap, start = 1, end = 120), order = c(g$p, 1, g$q), seasonal = c(g$P, 1, g$Q), lambda = 0)
  c(aicc = a1$aicc, val = sqrt(mean((val - forecast(a1, h = 24)$mean)^2)), test = sqrt(mean((tst - forecast(a2, h = 24)$mean)^2))) }))
iv <- which.min(sl[, "val"]); ia <- which.min(sl[, "aicc"])
cat("gana validacion:", paste(rej[iv, ], collapse = ","), "val", round(sl[iv, "val"], 4), "test", round(sl[iv, "test"], 4),
    "| (test/val - 1)*100 =", round(100 * (sl[iv, "test"] / sl[iv, "val"] - 1), 2), "| 1 - val/test =", round(100 * (1 - sl[iv, "val"] / sl[iv, "test"]), 2), "\n")
cat("gana AICc:", paste(rej[ia, ], collapse = ","), "test", round(sl[ia, "test"], 4), "| media test 36:", round(mean(sl[, "test"]), 4), "\n")

sec("M7 · tsCV, ventanas, horizontes")
fs <- function(x, h) forecast(Arima(x, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0), h = h)
e72 <- tsCV(ap, fs, h = 12, initial = 72)
cat("initial=72 · errores por columna:", colSums(!is.na(e72)), "\n")
cat("initial=72 · RMSE sin filtrar:", round(sqrt(mean(e72^2, na.rm = TRUE)), 4),
    "| balanceado:", round(sqrt(mean(e72[rowSums(!is.na(e72)) == 12, ]^2)), 4), "| origenes completos:", sum(rowSums(!is.na(e72)) == 12), "\n")
Qap <- mean(abs(diff(as.numeric(subset(ap, start = 1, end = 72)), lag = 12)))
o_desl <- om(ap, f_sarima, 72, 12, ventana = 72)
for (nm in c("o_sar", "o_desl")) { o <- get(nm)
  cat(nm, ": RMSE", round(sqrt(mean(o$E^2)), 4), "MAE", round(mean(abs(o$E)), 4), "MASE(Q de y1..72)", round(mean(abs(o$E)) / Qap, 4),
      "RMSE h1", round(sqrt(mean(o$E[, 1]^2)), 4), "h12", round(sqrt(mean(o$E[, 12]^2)), 4), "\n") }
cat("snaive RMSE por h:", round(sqrt(colMeans(o_sn$E^2)), 2), "\n")
cat("MASE de un origen con Q de su propio entrenamiento (expansiva) · Q en T=72 y T=132:",
    round(mean(abs(diff(as.numeric(ap[1:72]), lag = 12))), 3), round(mean(abs(diff(as.numeric(ap[1:132]), lag = 12))), 3), "\n")

sec("M8/M9 · backtesting de 8 metodos sobre 61 origenes")
fns <- list(media = f_media, naive = f_naive, snaive = f_snaive, deriva = f_deriva, ets = f_ets, stl = f_stl, sarima = f_sarima, auto = f_auto)
O <- list(); tiempos <- c()
for (nm in names(fns)) { t0 <- Sys.time(); O[[nm]] <- om(ap, fns[[nm]], 72, 12); tiempos[nm] <- as.numeric(difftime(Sys.time(), t0, units = "secs")) }
BT <- t(sapply(O, resumen, Q = Qap)); BT <- cbind(BT, sesgo_rel = BT[, "me"] / BT[, "rmse"], segundos = tiempos)
print(round(BT, 4))
for (cl in c("rmse", "mae", "mape", "smape", "mase", "w95")) cat("orden", cl, ":", names(sort(BT[, cl])), "\n")
cat("orden |cob95-95| :", names(sort(abs(BT[, "cob95"] - 95))), "\n")
cat("razon segundos auto/sarima:", round(tiempos["auto"] / tiempos["sarima"], 1), "\n")
cat("cob80 por h del snaive:", round(100 * colMeans(O$snaive$R >= O$snaive$L80 & O$snaive$R <= O$snaive$U80), 2), "\n")
sig_sn <- (O$snaive$U80 - O$snaive$P) / qnorm(0.9)
cat("snaive: sigma media de su intervalo (h=1..12 promediado):", round(mean(sig_sn), 3), "| sesgo medio", round(mean(O$snaive$E), 3),
    "| sd de los errores", round(sd(as.numeric(O$snaive$E)), 3), "| sesgo/sigma_intervalo", round(mean(O$snaive$E) / mean(sig_sn), 3), "\n")
cat("% de origenes que gana el SARIMA (RMSE del origen):\n")
ra <- sqrt(rowMeans(O$sarima$E^2))
print(round(sapply(setdiff(names(O), "sarima"), function(k) 100 * mean(ra < sqrt(rowMeans(O[[k]]$E^2)))), 2))
cat("Diebold-Mariano SARIMA contra cada rival (avisos capturados):\n")
dmw <- function(a, b, h, ve = "acf") { w <- NULL
  r <- withCallingHandlers(tryCatch(dm.test(a, b, alternative = "two.sided", h = h, power = 2, varestimator = ve), error = function(e) e),
                           warning = function(x) { w <<- conditionMessage(x); invokeRestart("muffleWarning") })
  if (inherits(r, "error")) return(sprintf("ERROR: %s", conditionMessage(r)))
  sprintf("DM=%8.4f p=%.6f%s", r$statistic, r$p.value, if (is.null(w)) "" else paste0("  AVISO: ", w)) }
for (k in c("snaive", "deriva", "ets", "stl", "auto")) for (h in c(1, 6, 12))
  cat(sprintf("  %-7s h=%2d acf: %s | bartlett: %s\n", k, h, dmw(O$sarima$E[, h], O[[k]]$E[, h], h), dmw(O$sarima$E[, h], O[[k]]$E[, h], h, "bartlett")))
cat("RMSE a h=12: sarima", round(sqrt(mean(O$sarima$E[, 12]^2)), 4), "deriva", round(sqrt(mean(O$deriva$E[, 12]^2)), 4), "\n")
cat("Modelos que elige auto.arima en los 61 origenes:\n")
ords <- sapply(O$sarima$orig, function(Tt) { a <- auto.arima(subset(ap, start = 1, end = Tt), lambda = 0)
  paste0(arimaorder(a), collapse = ",") })
print(sort(table(ords), decreasing = TRUE))
cat("Cuerpo relevante de dm.test:\n"); print(grep("Variance|d.var|warning|stop|k <-|pt\\(", deparse(forecast::dm.test), value = TRUE))

sec("M9 · normalidad")
for (z in list(list("airline", residuals(fit)), list("nilo", residuals(Arima(nilo, order = c(1,1,1)))), list("trm", residuals(Arima(trm, order = c(0,1,0)))))) {
  r <- as.numeric(z[[2]]); zz <- (r - mean(r)) / sd(r)
  cat(sprintf("%-7s n=%d shapiro p=%.4f curtosis=%.4f asimetria=%.4f fuera(+-1.96)=%.4f %% fuera(+-2.576)=%.4f %% primer residual=%.4f\n",
              z[[1]], length(r), shapiro.test(r)$p.value, mean(zz^4), mean(zz^3), 100 * mean(abs(zz) > 1.96), 100 * mean(abs(zz) > qnorm(0.995)), r[1])) }

sec("M10 · TRM, 37 origenes, h=12")
Qt12 <- mean(abs(diff(as.numeric(trm[1:90]), lag = 12))); Qt1 <- mean(abs(diff(as.numeric(trm[1:90]))))
ft <- list(naive = f_naive, media = f_media, deriva = f_deriva, snaive = f_snaive,
           ets = function(x, h) forecast(ets(x), h = h, level = LV), auto = function(x, h) forecast(auto.arima(x), h = h, level = LV))
OT <- lapply(ft, function(f) om(trm, f, 90, 12))
TT <- t(sapply(OT, resumen, Q = Qt12)); TT <- cbind(TT, mase_Q_m1 = TT[, "mae"] / Qt12 * Qt12 / Qt1)
print(round(TT, 4)); cat("Q estacional (m=12) sobre 1..90:", round(Qt12, 4), "| Q naive (m=1):", round(Qt1, 4), "| origenes:", length(OT$naive$orig), "\n")
cat("MASE del naive por horizonte (Q m=1):", round(colMeans(abs(OT$naive$E)) / Qt1, 3), "\n")
cat("MASE del naive por horizonte (Q m=12):", round(colMeans(abs(OT$naive$E)) / Qt12, 3), "\n")
cat("naive y snaive identicos a h=12:", isTRUE(all.equal(OT$naive$P[, 12], OT$snaive$P[, 12])), "| max |d_i| a h=12:",
    max(abs(OT$naive$E[, 12]^2 - OT$snaive$E[, 12]^2)), "\n")
for (k in c("media", "snaive", "deriva", "ets", "auto")) for (h in c(1, 6, 12))
  cat(sprintf("  naive vs %-7s h=%2d acf: %s | bartlett: %s\n", k, h, dmw(OT$naive$E[, h], OT[[k]]$E[, h], h), dmw(OT$naive$E[, h], OT[[k]]$E[, h], h, "bartlett")))

sec("M10 · Nilo")
fn <- list(arima111 = function(x, h) forecast(Arima(x, order = c(1,1,1)), h = h, level = LV), naive = f_naive, media = f_media,
           deriva = f_deriva, auto = function(x, h) forecast(auto.arima(x), h = h, level = LV))
trn <- subset(nilo, start = 1, end = 80); ten <- as.numeric(nilo)[81:100]
cat("particion (entrena", start(trn)[1], "-", end(trn)[1], ", prueba", time(nilo)[81], "-", time(nilo)[100], ") RMSE:\n")
print(round(sapply(fn, function(f) sqrt(mean((ten - as.numeric(f(trn, 20)$mean))^2))), 4))
cat("auto.arima sobre 1871-1950:", arimaorder(auto.arima(trn)), "\n")
ON <- lapply(fn, function(f) om(nilo, f, 60, 5))
NN <- t(sapply(ON, resumen, Q = mean(abs(diff(as.numeric(nilo[1:60])))))); print(round(NN, 4))
cat("origenes:", length(ON$naive$orig), "primero:", time(nilo)[60], "ultimo:", time(nilo)[95], "\n")
for (k in c("naive", "media", "deriva", "auto")) for (h in c(1, 3, 5))
  cat(sprintf("  arima111 vs %-6s h=%d acf: %s\n", k, h, dmw(ON$arima111$E[, h], ON[[k]]$E[, h], h)))
cat("modelos de auto.arima en los 36 origenes del Nilo:\n")
print(table(sapply(60:95, function(Tt) paste0(arimaorder(auto.arima(subset(nilo, start = 1, end = Tt))), collapse = ","))))
x <- as.numeric(nilo)
cat("pendiente de la deriva con entrenamiento 1871-1950:", round((x[80] - x[1]) / 79, 3), "| media 1951-1970 menos ultimo valor 1950:", round(mean(x[81:100]) - x[80], 2), "\n")
cat("medias por tramo 1871-1898 / 1899-1950 / 1951-1970:", round(c(mean(x[1:28]), mean(x[29:80]), mean(x[81:100])), 1), "\n")
cat("coef ARIMA(1,1,1) Nilo completo:", round(coef(Arima(nilo, order = c(1,1,1))), 4), "\n")

sec("M11 · rejilla AICc del Nilo y ADF")
rj <- expand.grid(p = 0:2, d = 0:2, q = 0:2)
aic <- t(sapply(seq_len(nrow(rj)), function(i) { a <- tryCatch(Arima(nilo, order = unlist(rj[i, ])), error = function(e) NULL)
  if (is.null(a)) c(unlist(rj[i, ]), aicc = NA, nobs = NA) else c(unlist(rj[i, ]), aicc = a$aicc, nobs = a$nobs) }))
aic <- aic[order(aic[, "aicc"]), ]; print(round(head(aic, 6), 4))
for (d in 0:2) { s <- aic[aic[, "d"] == d, , drop = FALSE]; cat("mejor con d =", d, ":", s[1, 1:3], "AICc", round(s[1, "aicc"], 4), "nobs", s[1, "nobs"], "\n") }
cat("ADF log(AP) defecto: k =", adf.test(log(ap))$parameter, "p =", suppressWarnings(adf.test(log(ap)))$p.value,
    "| k=12 p =", round(suppressWarnings(adf.test(log(ap), k = 12))$p.value, 4), "\n")
cat("\nFIN\n")
