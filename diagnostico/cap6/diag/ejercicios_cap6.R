# Diagnóstico cap. 6 · recalcula las soluciones de los tres ejercicios guiados
# (M12), las claves y retros del quiz cap6 y las cifras del taller del M11
# (quiz «auditoria»). Implementación propia, independiente de precalculo/: las
# series salen de `datasets` (AirPassengers, USAccDeaths, co2, Nile) y la TRM de
# precalculo/salidas/datos_series.json (solo lectura).
#
#   Rscript diagnostico/cap6/diag/ejercicios_cap6.R > diagnostico/cap6/diag/ejercicios_cap6.out 2>&1
suppressPackageStartupMessages({ library(forecast); library(tseries); library(jsonlite) })
raiz <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE)[1])), "../../.."))
cat(R.version.string, "| forecast", as.character(packageVersion("forecast")),
    "| tseries", as.character(packageVersion("tseries")), "\n")
r4 <- function(x) round(as.numeric(x), 4)
B <- fromJSON(file.path(raiz, "precalculo/salidas/datos_series.json"))
trm <- ts(B$trm$valores, start = B$trm$inicio, frequency = B$trm$frecuencia)
cat("¿Las series de datasets coinciden con datos_series.json?",
    "AP", isTRUE(all.equal(as.numeric(AirPassengers), B$airpassengers$valores)),
    "| USAccDeaths", isTRUE(all.equal(as.numeric(USAccDeaths), B$usaccdeaths$valores)),
    "| co2", isTRUE(all.equal(as.numeric(co2), B$co2$valores)),
    "| Nile", isTRUE(all.equal(as.numeric(Nile), B$nilo$valores)), "| TRM n", length(trm), "\n")

completos <- function(e) e[which(rowSums(!is.na(e)) == ncol(e)), , drop = FALSE]
om <- function(y, f, T0, h) {             # origen móvil, ventana expansiva, reajuste en cada origen
  O <- T0:(length(y) - h)
  E <- t(sapply(O, function(T) as.numeric(y)[(T + 1):(T + h)] - as.numeric(f(subset(y, end = T), h))))
  list(O = O, E = E)
}

cat("\n================ EJERCICIO 1 · USAccDeaths ================\n")
metodos <- list(
  snaive  = function(x, h) snaive(x, h = h),
  airline = function(x, h) forecast(Arima(x, order = c(0,1,1), seasonal = c(0,1,1)), h = h),
  auto    = function(x, h) forecast(auto.arima(x), h = h),
  media   = function(x, h) meanf(x, h = h))
E <- lapply(metodos, function(f) completos(tsCV(USAccDeaths, f, h = 12, initial = 35)))
cat("orígenes completos por método:", sapply(E, nrow), "| errores:", sapply(E, length), "\n")
cat("(a) RMSE origen móvil:\n"); print(round(sort(sapply(E, function(e) sqrt(mean(e^2)))), 4))
# comprobación con un bucle propio (T0 = 36 .. 60)
E2 <- lapply(metodos, function(f) om(USAccDeaths, function(x, h) f(x, h)$mean, 36, 12)$E)
cat("    bucle propio, máx |tsCV − bucle|:", max(sapply(names(E), function(k) max(abs(E[[k]] - E2[[k]])))), "\n")
tr <- subset(USAccDeaths, start = 1, end = 60); te <- as.numeric(USAccDeaths)[61:72]
cat("(b) RMSE partición única:\n")
print(round(sort(sapply(metodos, function(f) sqrt(mean((te - as.numeric(f(tr, 12)$mean))^2)))), 4))
cat("    auto.arima sobre los 60 de entrenamiento elige:", as.character(auto.arima(tr)), "\n")
cat("(c) DM airline vs snaive:\n")
for (h in c(1, 6, 12)) { p <- dm.test(E$airline[, h], E$snaive[, h], alternative = "two.sided", h = h, power = 2)
  cat(sprintf("    h = %2d  DM = %7.4f  p = %.4f\n", h, p$statistic, p$p.value)) }
p12 <- sapply(1:12, function(h) dm.test(E$airline[, h], E$snaive[, h], h = h, power = 2)$p.value)
cat("    p por h:", r4(p12), "\n    menor p:", r4(min(p12)), "en h =", which.min(p12), "\n")
Q <- mean(abs(diff(as.numeric(subset(USAccDeaths, start = 1, end = 36)), lag = 12)))
cat("    MASE:\n"); print(round(sort(sapply(E, function(e) mean(abs(e)) / Q)), 4)); cat("    Q =", round(Q, 1), "\n")
print(round(tapply(abs(diff(as.numeric(USAccDeaths), lag = 12)), rep(1974:1978, each = 12), mean), 1))
cat("    % de orígenes en que el airline gana al snaive (RMSE del origen):",
    r4(100 * mean(sqrt(rowMeans(E$airline^2)) < sqrt(rowMeans(E$snaive^2)))), "\n")
cat("    n efectivo del airline en el primer origen (36 − 13):", 36 - 13, "\n")

cat("\n================ EJERCICIO 2 · co2 ================\n")
n <- length(co2); h <- 24
tr <- subset(co2, start = 1, end = n - h); te <- as.numeric(co2)[(n - h + 1):n]
print(round(c(minimo = min(co2), maximo = max(co2), variacion_pct = 100 * (max(co2) / min(co2) - 1)), 2))
Q <- mean(abs(diff(as.numeric(tr), lag = 12))); cat("Q =", r4(Q), "\n")
cands <- list(media = meanf(tr, h), naive = naive(tr, h), snaive = snaive(tr, h),
              deriva = rwf(tr, h, drift = TRUE),
              airline = forecast(Arima(tr, order = c(0,1,1), seasonal = c(0,1,1)), h = h))
T2 <- t(sapply(cands, function(fc) { e <- te - as.numeric(fc$mean)
  c(RMSE = sqrt(mean(e^2)), MAE = mean(abs(e)), MAPE = 100 * mean(abs(e / te)), MASE = mean(abs(e)) / Q) }))
print(round(T2, 4))
cat("razón peor/mejor MAPE", r4(max(T2[, "MAPE"]) / min(T2[, "MAPE"])), "| MASE", r4(max(T2[, "MASE"]) / min(T2[, "MASE"])), "\n")
cat("orden por métrica:\n"); for (k in colnames(T2)) cat("   ", k, ":", names(sort(T2[, k])), "\n")
cat("MAPE de la media sobre la prueba de AirPassengers (M2, 15.52 del snaive):",
    r4(100 * mean(abs((as.numeric(AirPassengers)[121:144] - mean(AirPassengers[1:120])) / as.numeric(AirPassengers)[121:144]))), "\n")

cat("\n================ EJERCICIO 3 · Nile ================\n")
fitN <- Arima(Nile, order = c(1,1,1))
cat("Shapiro p (residuales del ARIMA(1,1,1) con toda la serie):", r4(shapiro.test(residuals(fitN))$p.value),
    "| theta", r4(coef(fitN)["ma1"]), "| phi", r4(coef(fitN)["ar1"]), "\n")
cobertura <- function(ajusta, niveles, T0 = 60, h = 5) sapply(niveles, function(nv) {
  d <- c(); for (T in T0:(length(Nile) - h)) { fc <- ajusta(subset(Nile, start = 1, end = T), h, nv)
    real <- as.numeric(Nile)[(T + 1):(T + h)]; d <- c(d, real >= fc$lower[, 1] & real <= fc$upper[, 1]) }
  round(100 * mean(d), 4) })
niv <- c(50, 80, 90, 95, 99)
fa <- function(tr, h, nv) forecast(Arima(tr, order = c(1,1,1)), h = h, level = nv)
fn <- function(tr, h, nv) naive(tr, h = h, level = nv)
ca <- cobertura(fa, niv); cn <- cobertura(fn, niv)
print(rbind(nominal = niv, arima = ca, naive = cn, exceso_arima = ca - niv, exceso_naive = cn - niv))
cat("orígenes:", length(60:(100 - 5)), "\n")
anchos <- function(aj) { a <- c(); for (T in 60:95) { fc <- aj(subset(Nile, start = 1, end = T), 5, 95); a <- c(a, fc$upper[, 1] - fc$lower[, 1]) }; r4(mean(a)) }
cat("ancho medio 95 %: arima", anchos(fa), "naive", anchos(fn), "\n")
paso1 <- function(aj) { s <- e1 <- c(); D <- NULL
  for (T in 60:95) { fc <- aj(subset(Nile, start = 1, end = T), 5, 50); real <- as.numeric(Nile)[(T + 1):(T + 5)]
    s <- c(s, (fc$upper[1, 1] - fc$mean[1]) / qnorm(0.75)); e1 <- c(e1, real[1] - fc$mean[1])
    D <- rbind(D, real >= fc$lower[, 1] & real <= fc$upper[, 1]) }
  round(c(sigma = mean(s), error = sqrt(mean(e1^2)), setNames(100 * colMeans(D), paste0("h", 1:5))), 1) }
print(rbind(arima = paso1(fa), naive = paso1(fn)))
x <- as.numeric(Nile); print(round(c(d_1872_1930 = sd(diff(x[1:60])), d_1931_1970 = sd(diff(x[60:100]))), 1))
# Winkler al 95 % = ancho si nunca se sale
wk <- function(aj) { w <- c(); for (T in 60:95) { fc <- aj(subset(Nile, start = 1, end = T), 5, 95); real <- x[(T + 1):(T + 5)]
  l <- fc$lower[, 1]; u <- fc$upper[, 1]; w <- c(w, (u - l) + 40 * pmax(l - real, 0) + 40 * pmax(real - u, 0)) }; r4(mean(w)) }
cat("Winkler 95 %: arima", wk(fa), "naive", wk(fn), "\n")
cat("Nile: ¿la respuesta está ya en el M10? (5 métodos, 36 orígenes, h = 5) cobertura 95 % de media, deriva, auto.arima:\n")
fm <- function(tr, h, nv) meanf(tr, h = h, level = nv); fd <- function(tr, h, nv) rwf(tr, h = h, drift = TRUE, level = nv)
fau <- function(tr, h, nv) forecast(auto.arima(tr), h = h, level = nv)
print(c(media = cobertura(fm, 95), deriva = cobertura(fd, 95), auto = cobertura(fau, 95)))

cat("\n================ QUIZ cap6 ================\n")
cat("--- Q1 (M1) ---\n")
fitA <- Arima(AirPassengers, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0)
print(round(accuracy(fitA)[, c("RMSE", "MAE", "MAPE", "MASE")], 4))
fsar <- function(tr, h) forecast(Arima(tr, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0), h = h)$mean
omS <- om(AirPassengers, fsar, 72, 12)
rm_om <- sqrt(mean(omS$E^2))
cat("orígenes", length(omS$O), "| RMSE origen móvil", r4(rm_om), "| razón con 10.155:", r4(rm_om / accuracy(fitA)[1, "RMSE"]), "\n")
raz <- sapply(seq(72, 132, by = 6), function(T) {
  f <- Arima(subset(AirPassengers, end = T), order = c(0,1,1), seasonal = c(0,1,1), lambda = 0)
  hh <- min(12, 144 - T); e <- as.numeric(AirPassengers)[(T + 1):(T + hh)] - as.numeric(forecast(f, h = hh)$mean)
  sqrt(mean(e^2)) / sqrt(mean(residuals(f, type = "response")^2)) })
cat("razón fuera/dentro en los 11 cortes:", r4(raz), "\n   mín", r4(min(raz)), "máx", r4(max(raz)), "| cortes < 1:", sum(raz < 1), "\n")
cat("Ljung-Box del airline completo (p, lag 24, df 2):", r4(Box.test(residuals(fitA), lag = 24, type = "Ljung", fitdf = 2)$p.value), "\n")

cat("--- Q2 (M5) --- 20/25 =", 20 / 25, "| inversa 25/20 =", 25 / 20, "\n")

cat("--- Q3 (M4) · TRM log-retornos, media, 24 de prueba ---\n")
ret <- diff(log(trm)) * 100; nr <- length(ret)
trr <- as.numeric(ret)[1:(nr - 24)]; ter <- as.numeric(ret)[(nr - 23):nr]
pm <- mean(trr); e <- ter - pm; ape <- 100 * abs(e / ter)
Qr <- mean(abs(diff(trr)))
cat("n retornos", nr, "| MAPE", r4(mean(ape)), "| mediana APE", r4(median(ape)), "| APE máx", r4(max(ape)),
    "en retorno", r4(ter[which.max(ape)]), "\n")
cat("MAE", r4(mean(abs(e))), "| RMSE", r4(sqrt(mean(e^2))), "| MASE (Q naive no estacional del entrenamiento)", r4(mean(abs(e)) / Qr),
    "| sMAPE", r4(200 * mean(abs(e) / (abs(ter) + abs(pm)))), "\n")
cat("meses con |ret| < 0.1 en toda la serie:", sum(abs(as.numeric(ret)) < 0.1), "| en la prueba:", sum(abs(ter) < 0.1), "\n")
en <- ter - trr[length(trr)]
cat("Naive de verdad sobre la misma prueba (último retorno del entrenamiento): MAE", r4(mean(abs(en))),
    "→ la media le gana al naive fuera de muestra:", mean(abs(e)) < mean(abs(en)), "\n")
Qs <- mean(abs(diff(trr, lag = 12)))
cat("MASE con escala estacional (m = 12):", r4(mean(abs(e)) / Qs), "\n")

cat("--- Q4 (M6) · k-fold aleatorio frente a bloque final, log(AP), rezagos 1..13 ---\n")
P <- 13; yl <- as.numeric(log(AirPassengers)); X <- as.data.frame(embed(yl, P + 1))
colnames(X) <- c("y", paste0("l", 1:P)); X$t <- (P + 1):length(yl)
dev <- X[1:(nrow(X) - 24), ]; fin <- X[(nrow(X) - 23):nrow(X), ]
set.seed(2026); pl <- sample(rep(1:5, length.out = nrow(dev)))
cr <- paste0("l", 1:P)
vec <- function(tr, te, k) sapply(seq_len(nrow(te)), function(i) {
  d <- sqrt(colSums((t(as.matrix(tr[, cr])) - as.numeric(te[i, cr]))^2)); mean(tr$y[order(d)[1:k]]) })
mont <- list(rezagos = function(tr, te) predict(lm(y ~ . - t, data = tr), te),
             vecinos1 = function(tr, te) vec(tr, te, 1), vecinos3 = function(tr, te) vec(tr, te, 3),
             estacionales = function(tr, te) predict(lm(y ~ t + factor(((t - 1) %% 12) + 1), data = tr), te),
             polinomio = function(tr, te) predict(lm(y ~ poly(t, 8), data = tr), te))
for (nm in names(mont)) { f <- mont[[nm]]
  ek <- unlist(lapply(1:5, function(k) dev$y[pl == k] - f(dev[pl != k, ], dev[pl == k, ])))
  ef <- fin$y - f(dev, fin)
  cat(sprintf("   %-12s k-fold %.4f  bloque final %.4f  optimismo %+.1f %%\n", nm, sqrt(mean(ek^2)), sqrt(mean(ef^2)),
              100 * (1 - sqrt(mean(ek^2)) / sqrt(mean(ef^2))))) }
cat("   (el paso 6 del taller valida «la matriz de rezagos» con sample(): con regresión lineal sobre rezagos el k-fold NO es optimista)\n")
# Sensibilidad a la semilla del reparto aleatorio, regresión sobre rezagos
opt <- sapply(1:200, function(s) { set.seed(s); p2 <- sample(rep(1:5, length.out = nrow(dev)))
  ek <- unlist(lapply(1:5, function(k) dev$y[p2 == k] - mont$rezagos(dev[p2 != k, ], dev[p2 == k, ])))
  100 * (1 - sqrt(mean(ek^2)) / sqrt(mean((fin$y - mont$rezagos(dev, fin))^2))) })
cat("   regresión sobre rezagos, 200 semillas: optimismo mín", r4(min(opt)), "máx", r4(max(opt)), "| semillas con optimismo > 0:", sum(opt > 0), "\n")

cat("--- Q5 (M7) --- orígenes:", length(72:(144 - 12)), "\n")

cat("--- Q6 (M9) y Q7 (M8) · backtest AirPassengers, 61 orígenes ---\n")
fsn <- function(tr, h) snaive(tr, h = h, level = c(80, 95))
omN <- list(O = 72:132, E = NULL, L80 = NULL, U80 = NULL, L95 = NULL, U95 = NULL, R = NULL)
for (T in 72:132) { fc <- fsn(subset(AirPassengers, end = T), 12); r <- as.numeric(AirPassengers)[(T + 1):(T + 12)]
  omN$E <- rbind(omN$E, r - as.numeric(fc$mean)); omN$R <- rbind(omN$R, r)
  omN$L80 <- rbind(omN$L80, fc$lower[, 1]); omN$U80 <- rbind(omN$U80, fc$upper[, 1])
  omN$L95 <- rbind(omN$L95, fc$lower[, 2]); omN$U95 <- rbind(omN$U95, fc$upper[, 2]) }
c80 <- 100 * colMeans(omN$R >= omN$L80 & omN$R <= omN$U80); c95 <- 100 * mean(omN$R >= omN$L95 & omN$R <= omN$U95)
cat("snaive: ME", r4(mean(omN$E)), "| RMSE", r4(sqrt(mean(omN$E^2))), "| ME/RMSE", r4(mean(omN$E) / sqrt(mean(omN$E^2))),
    "| cob80 global", r4(100 * mean(omN$R >= omN$L80 & omN$R <= omN$U80)), "| cob95", r4(c95), "\n")
cat("snaive cob80 por h:", round(c80, 1), "\n")
fau2 <- function(tr, h) forecast(auto.arima(tr, lambda = 0), h = h)$mean
t0 <- Sys.time(); omU <- om(AirPassengers, fau2, 72, 12); cat("auto.arima: segundos", round(as.numeric(difftime(Sys.time(), t0, units = "secs")), 1), "\n")
cat("RMSE SARIMA", r4(sqrt(mean(omS$E^2))), "| auto.arima", r4(sqrt(mean(omU$E^2))), "| diferencia", r4(sqrt(mean(omU$E^2)) - sqrt(mean(omS$E^2))), "\n")
for (h in c(1, 6, 12)) { p <- dm.test(omS$E[, h], omU$E[, h], alternative = "two.sided", h = h, power = 2)
  cat(sprintf("   DM SARIMA vs auto.arima h = %2d  DM = %7.4f  p = %.4f\n", h, p$statistic, p$p.value)) }
cat("   % orígenes que gana el SARIMA:", r4(100 * mean(sqrt(rowMeans(omS$E^2)) < sqrt(rowMeans(omU$E^2)))), "\n")
cat("   % orígenes que gana el SARIMA al snaive:", r4(100 * mean(sqrt(rowMeans(omS$E^2)) < sqrt(rowMeans(omN$E^2)))), "\n")

cat("--- Q8 (M10) · Nilo ---\n")
trn <- subset(Nile, end = 80); ten <- as.numeric(Nile)[81:100]
fpart <- list(arima111 = function(x, h) forecast(Arima(x, order = c(1,1,1)), h = h)$mean, naive = function(x, h) naive(x, h = h)$mean,
              media = function(x, h) meanf(x, h = h)$mean, deriva = function(x, h) rwf(x, h = h, drift = TRUE)$mean,
              auto = function(x, h) forecast(auto.arima(x), h = h)$mean)
cat("partición (1871–1950 / 1951–1970), RMSE:\n"); print(round(sort(sapply(fpart, function(f) sqrt(mean((ten - as.numeric(f(trn, 20)))^2)))), 2))
cat("origen móvil (T0 = 60, h = 5, 36 orígenes), RMSE:\n")
print(round(sort(sapply(fpart, function(f) sqrt(mean(om(Nile, f, 60, 5)$E^2)))), 2))
cat("Pendiente lineal de 1951–1970 (prueba de la partición):", r4(coef(lm(ten ~ seq_along(ten)))[2]),
    "| pendiente de la deriva (1871–1950):", r4((trn[80] - trn[1]) / 79), "\n")
cat("Media 1871–1898:", r4(mean(Nile[1:28])), "| 1899–1950:", r4(mean(Nile[29:80])), "| 1951–1970:", r4(mean(ten)), "\n")
cat("Años entre el escalón (1899) y el inicio de la prueba (1951):", 1951 - 1899, "\n")

cat("\n================ TALLER M11 · quiz «auditoria» ================\n")
cat("--- Paso 2: rejilla p, d, q en 0:2 sobre el Nilo ---\n")
G <- expand.grid(p = 0:2, d = 0:2, q = 0:2)
G$aicc <- NA; G$nobs <- NA
for (i in seq_len(nrow(G))) { f <- try(Arima(Nile, order = c(G$p[i], G$d[i], G$q[i])), silent = TRUE)
  if (!inherits(f, "try-error")) { G$aicc[i] <- f$aicc; G$nobs[i] <- f$nobs } }
G <- G[order(G$aicc), ]; print(head(G, 8), row.names = FALSE)
cat("modelos que no ajustan:", sum(is.na(G$aicc)), "\n")
for (d in 0:2) { g <- G[G$d == d & !is.na(G$aicc), ]; cat(sprintf("   mejor con d = %d: (%d,%d,%d) AICc %.4f, nobs %d\n", d, g$p[1], d, g$q[1], g$aicc[1], g$nobs[1])) }
cat("   AICc de (1,d,1), d = 0,1,2:", r4(sapply(0:2, function(d) Arima(Nile, order = c(1, d, 1))$aicc)), "\n")
f122 <- Arima(Nile, order = c(1, 2, 2))
cat("   (1,2,2): coeficientes", r4(coef(f122)), "| |raíz MA| mínima", r4(min(Mod(polyroot(c(1, coef(f122)[c("ma1", "ma2")]))))), "\n")
cat("--- Paso 3: ADF sobre log(AirPassengers) ---\n")
la <- log(AirPassengers)
cat("   k por defecto:", trunc((length(la) - 1)^(1/3)), "| p defecto", r4(suppressWarnings(adf.test(la))$p.value),
    "| p k = 12", r4(suppressWarnings(adf.test(la, k = 12))$p.value), "| p k = 13", r4(suppressWarnings(adf.test(la, k = 13))$p.value), "\n")
cat("   (adf.test incluye tendencia: rechazar H0 = estacionaria ALREDEDOR DE UNA TENDENCIA, no «estacionaria»)\n")
cat("   ndiffs(log AP):", ndiffs(la), "| nsdiffs:", nsdiffs(la), "\n")
cat("--- Paso 5: accuracy(fit) ---  RMSE", r4(accuracy(fitA)[1, "RMSE"]), "frente al origen móvil", r4(rm_om), "\n")
cat("--- Paso 8: MASE con ts y con as.numeric ---\n")
trA <- window(AirPassengers, end = c(1958, 12)); teA <- window(AirPassengers, start = c(1959, 1)); fcA <- snaive(trA, h = 24)
cat("   ts", r4(accuracy(fcA, teA)["Test set", "MASE"]), "| numeric", r4(accuracy(fcA, as.numeric(teA))["Test set", "MASE"]),
    "| diferencia %", r4(100 * (accuracy(fcA, as.numeric(teA))["Test set", "MASE"] / accuracy(fcA, teA)["Test set", "MASE"] - 1)), "\n")
cat("--- Paso 9: MAPE de la TRM (ver Q3) ---\n")
cat("--- Paso 7: una sola partición frente al origen móvil (¿«correcto»?) ---\n")
fit7 <- Arima(trA, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0)
cat("   RMSE de la partición única 1959–1960:", r4(sqrt(mean((teA - forecast(fit7, h = 24)$mean)^2))), "| origen móvil:", r4(rm_om), "\n")
