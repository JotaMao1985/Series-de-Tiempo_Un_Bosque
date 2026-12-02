# Verificador A · R1 del cap. 6 · recálculo independiente (no reutiliza genera_cap6.R
# ni los guiones r1_*). Se ejecuta desde la raíz del worktree:
#   Rscript diagnostico/cap6/comprobaciones/vA_comprobaciones.R > diagnostico/cap6/comprobaciones/vA_comprobaciones.out 2>&1
suppressPackageStartupMessages({ library(forecast); library(tseries) })
options(width = 120, warn = 1)
cat("R", R.version$major, R.version$minor, "| forecast", as.character(packageVersion("forecast")), "\n")
sec <- function(s) cat("\n==================== ", s, " ====================\n")
ap   <- AirPassengers
nilo <- Nile
trm  <- ts(read.csv("Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")$trm,
           start = c(2015, 1), frequency = 12)

# Motor propio de origen móvil (ventana expansiva). Devuelve lista de matrices.
om <- function(y, f, T0, h) {
  n <- length(y); org <- T0:(n - h)
  E <- P <- L95 <- U95 <- L80 <- U80 <- matrix(NA, length(org), h); mods <- character(length(org))
  for (i in seq_along(org)) {
    tr <- window(y, end = time(y)[org[i]])
    fc <- f(tr, h)
    P[i, ] <- as.numeric(fc$mean)
    L95[i, ] <- as.numeric(fc$lower[, "95%"]); U95[i, ] <- as.numeric(fc$upper[, "95%"])
    L80[i, ] <- as.numeric(fc$lower[, "80%"]); U80[i, ] <- as.numeric(fc$upper[, "80%"])
    E[i, ] <- as.numeric(y)[org[i] + 1:h] - P[i, ]
    if (!is.null(fc$model$arma)) mods[i] <- paste(arimaorder(fc$model), collapse = ",")
  }
  list(E = E, P = P, L95 = L95, U95 = U95, L80 = L80, U80 = U80, org = org, mods = mods,
       R = E + P)
}
rmse <- function(e) sqrt(mean(e^2, na.rm = TRUE))
wink <- function(y, l, u, a) mean((u - l) + (2 / a) * pmax(l - y, 0) + (2 / a) * pmax(y - u, 0))

# ---------------------------------------------------------------------------
sec("M1 · razón (1+k/n)/(1-k/n)")
r <- function(k, n) (1 + k / n) / (1 - k / n)
cat("k=2,n=144:", round(r(2, 144), 4), " raíz:", round(sqrt(r(2, 144)), 4),
    "| k=20,n=60:", round(r(20, 60), 4), "\n")

# ---------------------------------------------------------------------------
sec("M3 · biasadj: mecanismo y efecto")
fit_tr <- Arima(window(ap, end = c(1958, 12)), order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)
f0 <- forecast(fit_tr, h = 24); f1 <- forecast(fit_tr, h = 24, biasadj = TRUE)
# sigma_h^2 en logaritmos a partir del intervalo del 95 %
s2 <- ((log(f0$upper[, "95%"]) - log(f0$mean)) / qnorm(0.975))^2
cat("max |f1/f0 - (1+s2/2)| :", signif(max(abs(as.numeric(f1$mean / f0$mean) - (1 + s2 / 2))), 3),
    " | max |f1 - (f0 + s2/2)| :", round(max(abs(as.numeric(f1$mean - (f0$mean + s2 / 2)))), 4), "\n")
te <- as.numeric(window(ap, start = c(1959, 1)))
cat("partición MAE sin/con:", round(mean(abs(te - f0$mean)), 4), round(mean(abs(te - f1$mean)), 4),
    "| RMSE sin/con:", round(rmse(te - f0$mean), 4), round(rmse(te - f1$mean), 4), "\n")
fs <- function(ba) function(tr, h) forecast(Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1),
                                                lambda = 0), h = h, biasadj = ba)
o0 <- om(ap, fs(FALSE), 72, 12); o1 <- om(ap, fs(TRUE), 72, 12)
cat("61 orígenes (", nrow(o0$E), ") MAE sin/con:", round(mean(abs(o0$E)), 4), round(mean(abs(o1$E)), 4),
    "| RMSE sin/con:", round(rmse(o0$E), 4), round(rmse(o1$E), 4), "\n")

# ---------------------------------------------------------------------------
sec("M2 · media y deriva como ARIMA (intervalos)")
trp <- window(ap, end = c(1958, 12))
mf <- meanf(trp, h = 24); af <- forecast(Arima(trp, order = c(0, 0, 0), include.mean = TRUE), h = 24)
rf <- rwf(trp, h = 24, drift = TRUE); ad <- forecast(Arima(trp, order = c(0, 1, 0), include.drift = TRUE), h = 24)
cat("semiancho 95 % h=1,24 meanf:", round((mf$upper[c(1, 24), 2] - mf$mean[c(1, 24)]), 2),
    "| Arima(0,0,0):", round((af$upper[c(1, 24), 2] - af$mean[c(1, 24)]), 2), "\n")
cat("semiancho 95 % h=24 rwf drift:", round(rf$upper[24, 2] - rf$mean[24], 2),
    "| Arima(0,1,0)+drift:", round(ad$upper[24, 2] - ad$mean[24], 2),
    "| puntuales iguales (max dif):", round(max(abs(rf$mean - ad$mean)), 4), "\n")

# ---------------------------------------------------------------------------
sec("M4 · sMAPE, asimetría, MASE de los retornos de la TRM")
ret <- diff(log(trm)) * 100; n <- length(ret)
trr <- window(ret, end = time(ret)[n - 24]); ter <- as.numeric(ret)[(n - 23):n]
p <- rep(mean(trr), 24)
cat("sMAPE retornos (200*mean|e|/(|y|+|p|)):", round(200 * mean(abs(ter - p) / (abs(ter) + abs(p))), 4), "\n")
cat("error porcentual del mes culpable:", round(max(100 * abs((ter - p) / ter)), 2),
    "| ¿121.80 es el ape de algún mes?:",
    paste(round(sort(100 * abs((ter - p) / ter)), 2)[abs(sort(100 * abs((ter - p) / ter)) - 121.8) < 1], collapse = " "), "\n")
sm <- function(y, f) 200 * abs(y - f) / (abs(y) + abs(f))
cat("una obs. y=100: f=50 ->", round(sm(100, 50), 4), " f=150 ->", round(sm(100, 150), 4),
    "| par intercambiado (100,200)/(200,100):", round(sm(100, 200), 4), round(sm(200, 100), 4), "\n")
xtr <- as.numeric(trr)
cat("MASE m=1:", round(mean(abs(ter - p)) / mean(abs(diff(xtr))), 4),
    "| MASE m=12:", round(mean(abs(ter - p)) / mean(abs(diff(xtr, lag = 12))), 4), "\n")
cat("MAE media:", round(mean(abs(ter - p)), 4), "| MAE naive (último valor, 24 meses):",
    round(mean(abs(ter - tail(xtr, 1))), 4), "\n")

# ---------------------------------------------------------------------------
sec("M5 · Q de AirPassengers según el entrenamiento")
for (k in c(72, 132)) cat("Q con y_1..y_", k, ":", round(mean(abs(diff(as.numeric(ap)[1:k], lag = 12))), 4), "\n")

# ---------------------------------------------------------------------------
sec("M6 · fuga: k-fold, origen móvil de un paso y bloque final (código propio)")
y <- as.numeric(log(ap)); P <- 13
X <- embed(y, P + 1); D <- data.frame(y = X[, 1], X[, -1]); names(D)[-1] <- paste0("r", 1:P)
D$t <- (P + 1):length(y)
nf <- 24; dev <- D[1:(nrow(D) - nf), ]; fin <- D[(nrow(D) - nf + 1):nrow(D), ]
set.seed(2026); fold <- sample(rep(1:5, length.out = nrow(dev)))
rz <- paste0("r", 1:P)
knn <- function(tr, te, k) apply(as.matrix(te[, rz]), 1, function(v) {
  d <- rowSums(sweep(as.matrix(tr[, rz]), 2, v)^2); mean(tr$y[order(d)[1:k]]) })
mods <- list(
  rezagos = function(tr, te) predict(lm(reformulate(rz, "y"), tr), te),
  vec1 = function(tr, te) knn(tr, te, 1), vec3 = function(tr, te) knn(tr, te, 3),
  tend_mes = function(tr, te) predict(lm(y ~ t + factor((t - 1) %% 12), tr), te),
  poli8 = function(tr, te) predict(lm(y ~ poly(t, 8), tr), te))
for (nm in names(mods)) {
  g <- mods[[nm]]
  ek <- unlist(lapply(1:5, function(k) dev$y[fold == k] - g(dev[fold != k, ], dev[fold == k, ])))
  i0 <- floor(nrow(dev) / 2)
  eo <- sapply(i0:(nrow(dev) - 1), function(i) dev$y[i + 1] - g(dev[1:i, ], dev[i + 1, , drop = FALSE]))
  ef <- fin$y - g(dev, fin)
  cat(sprintf("%-9s kfold %.4f | om %.4f | final %.4f | opt kfold %+.1f%% | opt om %+.1f%% | om filas %d-%d (t %d-%d)\n",
              nm, rmse(ek), rmse(eo), rmse(ef), 100 * (1 - rmse(ek) / rmse(ef)),
              100 * (1 - rmse(eo) / rmse(ef)), i0 + 1, nrow(dev), dev$t[i0 + 1], dev$t[nrow(dev)]))
}
cat("nivel máx. de log(ap) en desarrollo:", round(max(dev$y), 4), "| meses del bloque final por encima:",
    sum(fin$y > max(dev$y)), "de", nf, "\n")

# ---------------------------------------------------------------------------
sec("M7/M8 · auto.arima en los 61 orígenes")
t0 <- Sys.time()
oa <- om(ap, function(tr, h) forecast(auto.arima(tr, lambda = 0), h = h), 72, 12)
cat("tiempo:", round(as.numeric(difftime(Sys.time(), t0, units = "secs")), 1), "s\n")
print(sort(table(oa$mods), decreasing = TRUE))
osar <- o0
cat("RMSE sarima/auto:", round(rmse(osar$E), 4), round(rmse(oa$E), 4), "\n")
cat("% orígenes en que gana el SARIMA (RMSE 12 h):", round(100 * mean(sqrt(rowMeans(osar$E^2)) < sqrt(rowMeans(oa$E^2))), 1), "\n")
for (h in c(1, 6, 12)) cat("DM sarima vs auto h=", h, " p=",
  round(dm.test(osar$E[, h], oa$E[, h], h = h, power = 2)$p.value, 4), "\n")

sec("M8 · DM SARIMA vs ETS (log) a h=12, dos estimadores")
oe <- om(ap, function(tr, h) { f <- forecast(ets(log(tr)), h = h)
  f$mean <- exp(f$mean); f$lower <- exp(f$lower); f$upper <- exp(f$upper); f }, 72, 12)
for (v in c("acf", "bartlett")) { z <- dm.test(osar$E[, 12], oe$E[, 12], h = 12, power = 2, varestimator = v)
  cat(v, "DM =", round(z$statistic, 4), "p =", round(z$p.value, 4), "\n") }
osn <- om(ap, function(tr, h) snaive(tr, h = h), 72, 12)
for (v in c("acf", "bartlett")) cat("snaive h=12", v, "p =",
  round(dm.test(osar$E[, 12], osn$E[, 12], h = 12, power = 2, varestimator = v)$p.value, 4), "\n")
for (h in c(1, 6)) for (nm in c("snaive", "ets")) {
  e2 <- if (nm == "snaive") osn$E else oe$E
  cat("h=", h, nm, "p=", signif(dm.test(osar$E[, h], e2[, h], h = h, power = 2)$p.value, 3), "\n") }

sec("M9 · sigma del intervalo del naïve estacional y de la deriva")
sig <- function(o) mean((o$U95 - o$L95) / (2 * qnorm(0.975)))
cat("snaive: sesgo", round(mean(osn$E), 2), "RMSE", round(rmse(osn$E), 2), "sigma95 media", round(sig(osn), 2),
    "-> sesgo/sigma", round(mean(osn$E) / sig(osn), 3), "| cob80", round(100 * mean(osn$R >= osn$L80 & osn$R <= osn$U80), 1), "\n")
od <- om(ap, function(tr, h) rwf(tr, h = h, drift = TRUE), 72, 12)
cat("deriva: sesgo", round(mean(od$E), 2), "sesgo/RMSE", round(mean(od$E) / rmse(od$E), 3), "RMSE", round(rmse(od$E), 2),
    "sigma95", round(sig(od), 2), "cob80", round(100 * mean(od$R >= od$L80 & od$R <= od$U80), 1),
    "cob95", round(100 * mean(od$R >= od$L95 & od$R <= od$U95), 1), "ancho95", round(mean(od$U95 - od$L95), 1),
    "winkler95", round(wink(od$R, od$L95, od$U95, 0.05), 1), "\n")
rt <- as.numeric(residuals(Arima(trm, order = c(0, 1, 0)))); dt <- diff(as.numeric(trm))
for (v in list(list("Arima resid (n=138)", rt), list("diff (n=137)", dt))) {
  z <- (v[[2]] - mean(v[[2]])) / sd(v[[2]])
  cat(v[[1]], ": fuera 1.96", round(100 * mean(abs(z) > 1.96), 2), "| fuera 2.576", round(100 * mean(abs(z) > qnorm(.995)), 2), "\n") }

# ---------------------------------------------------------------------------
sec("M10 · TRM: escala del MASE y celda vacía")
tr0 <- as.numeric(trm)[1:90]
Qs <- mean(abs(diff(tr0, lag = 12))); Q1 <- mean(abs(diff(tr0)))
cat("Q estacional:", round(Qs, 4), "| Q a un paso:", round(Q1, 4), "| último mes del entrenamiento:",
    format(time(trm)[90]), "\n")
otn <- om(trm, function(tr, h) naive(tr, h = h), 90, 12); ots <- om(trm, function(tr, h) snaive(tr, h = h), 90, 12)
cat("orígenes:", nrow(otn$E), "| MASE naive por h:", round(colMeans(abs(otn$E)) / Qs, 2), "\n")
cat("MASE naive global con Qs:", round(mean(abs(otn$E)) / Qs, 4), "| con Q1:", round(mean(abs(otn$E)) / Q1, 4), "\n")
cat("max |pron naive - pron snaive| a h=12:", max(abs(otn$P[, 12] - ots$P[, 12])), "\n")
for (v in c("acf", "bartlett")) { z <- try(dm.test(otn$E[, 12], ots$E[, 12], h = 12, power = 2, varestimator = v), silent = TRUE)
  cat(v, ":", if (inherits(z, "try-error")) conditionMessage(attr(z, "condition")) else z$p.value, "\n") }
cat("cambios a 12 meses: MAE en entrenamiento", round(Qs, 1), "| MAE de y_{T+12}-y_T en los orígenes",
    round(mean(abs(otn$E[, 12])), 1), "\n")

# ---------------------------------------------------------------------------
sec("M10 · Nilo: fechas, pendientes, escalón en 36 orígenes")
tn <- window(nilo, end = 1950); pn <- window(nilo, start = 1951)
cat("entrenamiento", start(tn)[1], "-", end(tn)[1], "(n =", length(tn), ") | prueba", start(pn)[1], "-", end(pn)[1],
    "| años del escalón al inicio de la prueba:", 1951 - 1899, "\n")
cat("pendiente de la deriva (y1950-y1871)/79:", round((tn[80] - tn[1]) / 79, 4),
    "| rwf drift coef:", round(rwf(tn, drift = TRUE, h = 1)$model$par$drift, 4), "\n")
cat("MCO en 1871-1950:", round(coef(lm(as.numeric(tn) ~ time(tn)))[2], 4),
    "| MCO en 1951-1970:", round(coef(lm(as.numeric(pn) ~ time(pn)))[2], 4),
    "| (y1970-y1951)/19:", round((pn[20] - pn[1]) / 19, 4), "\n")
cat("medias 1871-1898 / 1899-1950 / 1951-1970:", round(mean(window(nilo, end = 1898)), 1),
    round(mean(window(nilo, 1899, 1950)), 1), round(mean(pn), 1), "\n")
# partición, con los modelos del escalón
esc <- function(x) as.numeric(time(x) >= 1899)
fE  <- function(ord, method = "CSS-ML") function(tr, h) forecast(Arima(tr, order = ord, xreg = esc(tr), method = method), xreg = rep(1, h))
fP <- list(arima111 = function(tr, h) forecast(Arima(tr, order = c(1, 1, 1)), h = h),
           naive = function(tr, h) naive(tr, h = h), media = function(tr, h) meanf(tr, h = h),
           deriva = function(tr, h) rwf(tr, h = h, drift = TRUE),
           auto = function(tr, h) forecast(auto.arima(tr), h = h),
           escalon = fE(c(0, 0, 0)), escalon_ar1 = fE(c(1, 0, 0)))
for (nm in names(fP)) { f <- fP[[nm]](tn, 20); cat(sprintf("partición %-12s RMSE %.2f\n", nm, rmse(as.numeric(pn) - f$mean))) }
# 36 orígenes, T0 = 60 (1930), h = 5
ON <- lapply(fP, function(f) om(nilo, f, 60, 5))
cat("orígenes:", length(ON$arima111$org), "| primer origen:", time(nilo)[60], "| último:", time(nilo)[95], "\n")
for (nm in names(ON)) { o <- ON[[nm]]
  cat(sprintf("%-12s RMSE %.4f | RMSE h: %s | cob95 %.1f | Winkler95 %.2f\n", nm, rmse(o$E),
              paste(round(sqrt(colMeans(o$E^2)), 2), collapse = " "),
              100 * mean(o$R >= o$L95 & o$R <= o$U95), wink(o$R, o$L95, o$U95, 0.05))) }
cat("auto.arima en Nilo elige:\n"); print(sort(table(ON$auto$mods), decreasing = TRUE))
for (b in c("escalon", "escalon_ar1")) for (h in c(1, 3, 5)) for (v in c("acf", "bartlett")) {
  z <- dm.test(ON$arima111$E[, h], ON[[b]]$E[, h], h = h, power = 2, varestimator = v)
  cat(sprintf("DM arima111 vs %-11s h=%d %-8s p=%.4f\n", b, h, v, z$p.value)) }
cat("¿«superan con claridad al naïve y a la deriva»? DM escalón vs naive/deriva:\n")
for (b in c("escalon", "escalon_ar1")) for (r2 in c("naive", "deriva")) for (h in c(1, 3, 5))
  cat(sprintf("  %-11s vs %-6s h=%d p=%.4f (bartlett %.4f)\n", b, r2, h,
              dm.test(ON[[b]]$E[, h], ON[[r2]]$E[, h], h = h, power = 2)$p.value,
              dm.test(ON[[b]]$E[, h], ON[[r2]]$E[, h], h = h, power = 2, varestimator = "bartlett")$p.value))
# misma especificación que el ajuste del cap. 4 (arima, method = "ML"): ¿cambia algo?
ONml <- lapply(list(escalon = fE(c(0, 0, 0), "ML"), escalon_ar1 = fE(c(1, 0, 0), "ML")), function(f) om(nilo, f, 60, 5))
for (nm in names(ONml)) cat(sprintf("con method='ML' %-12s RMSE %.4f\n", nm, rmse(ONml[[nm]]$E)))
# ¿fuga? El año del escalón, estimado solo con el entrenamiento de cada origen (cambio de media por MCO)
quiebre <- function(x) { yrs <- time(x); cand <- 1880:1925; cand <- cand[cand <= max(yrs) - 5]
  sse <- sapply(cand, function(a) sum(resid(lm(as.numeric(x) ~ I(yrs >= a)))^2)); cand[which.min(sse)] }
qb <- sapply(60:95, function(T) quiebre(window(nilo, end = time(nilo)[T])))
cat("año del quiebre estimado con el entrenamiento de cada origen:"); print(table(qb))
cat("¿el escalón queda dentro del entrenamiento en los 36 orígenes?:", all(time(nilo)[60:95] >= 1899), "\n")
cat("¿la banda del escalón+AR(1) se ensancha con h? semiancho 95 % h=1..5 en el último origen:",
    round(ON$escalon_ar1$U95[36, ] - ON$escalon_ar1$P[36, ], 1), "| escalón solo:",
    round(ON$escalon$U95[36, ] - ON$escalon$P[36, ], 1), "\n")
cat("theta del ARIMA(1,1,1) con toda la serie:", round(coef(Arima(nilo, order = c(1, 1, 1)))["ma1"], 4), "\n")
