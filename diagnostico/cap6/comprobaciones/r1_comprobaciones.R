# R1 del capítulo 6 · comprobaciones de cada corrección de T1.1–T1.3
#
# Cada sección corresponde a un hallazgo del diagnóstico (par_academico.md y la
# tabla de §1 de PLAN_Mejora_Cap6.md). Calcula de forma independiente del
# generador lo que la prosa nueva afirma, con las series de R (AirPassengers,
# Nile) y la copia publicada de la TRM (Htmls_Series/datos/).
# Uso, desde la raíz del repo:
#   Rscript diagnostico/cap6/comprobaciones/r1_comprobaciones.R \
#     > diagnostico/cap6/comprobaciones/r1_comprobaciones.out 2>&1
suppressMessages({library(forecast); library(tseries); library(jsonlite)})
options(warn = 1)
cat(R.version.string, "· forecast", as.character(packageVersion("forecast")),
    "· tseries", as.character(packageVersion("tseries")), "\n")
trm <- ts(read.csv("Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")$trm,
          start = c(2015, 1), frequency = 12)
J <- fromJSON("precalculo/salidas/datos_series.json")
cat("TRM del CSV publicado idéntica a la de datos_series.json:",
    isTRUE(all.equal(as.numeric(trm), J$trm$valores, tolerance = 0)), "\n")
completos <- function(e) e[which(rowSums(!is.na(e)) == ncol(e)), ]
f_sarima <- function(y, h) forecast(Arima(y, order = c(0, 1, 1), seasonal = c(0, 1, 1),
                                          lambda = 0), h = h)

cat("\n== M1 · paso 4 y 5 de la derivación ==\n")
razon <- function(k, n) (1 + k / n) / (1 - k / n)
cat(sprintf("k = 2, n = 144: %.4f (raíz %.4f) | k = 20, n = 60: %.4f\n",
            razon(2, 144), sqrt(razon(2, 144)), razon(20, 60)))
cat(sprintf("razón medida de RMSE 18.9154 / 10.155 = %.4f\n", 18.9154 / 10.155))

cat("\n== M2 · la media y la deriva como ARIMA, y sus intervalos ==\n")
tr <- window(AirPassengers, end = c(1958, 12))
sem <- function(fc, h) as.numeric(fc$upper[h, "95%"] - fc$mean[h])
cat(sprintf("meanf frente a Arima(0,0,0) con media, h = 1 y h = 24: %.2f %.2f | %.2f %.2f\n",
            sem(meanf(tr, h = 24), 1), sem(meanf(tr, h = 24), 24),
            sem(forecast(Arima(tr, order = c(0, 0, 0)), h = 24), 1),
            sem(forecast(Arima(tr, order = c(0, 0, 0)), h = 24), 24)))
cat(sprintf("rwf(drift) frente a Arima(0,1,0) con deriva, semiancho 95%% a h = 24: %.2f | %.2f\n",
            sem(rwf(tr, h = 24, drift = TRUE), 24),
            sem(forecast(Arima(tr, order = c(0, 1, 0), include.drift = TRUE), h = 24), 24)))
cat("puntuales iguales (media):",
    isTRUE(all.equal(as.numeric(meanf(tr, h = 3)$mean),
                     as.numeric(forecast(Arima(tr, order = c(0, 0, 0)), h = 3)$mean))), "\n")

cat("\n== M3 · biasadj multiplica por (1 + sigma^2/2) ==\n")
fit <- Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)
f0 <- forecast(fit, h = 24); f1 <- forecast(fit, h = 24, biasadj = TRUE)
fl <- forecast(Arima(log(tr), order = c(0, 1, 1), seasonal = c(0, 1, 1)), h = 24)
s2 <- ((fl$upper[, "95%"] - fl$lower[, "95%"]) / (2 * qnorm(0.975)))^2
cat(sprintf("h = 1: mediana %.4f | biasadj %.4f | exp(mu)(1+s2/2) %.4f | exp(mu)+s2/2 %.4f\n",
            f0$mean[1], f1$mean[1], exp(fl$mean[1]) * (1 + s2[1] / 2), exp(fl$mean[1]) + s2[1] / 2))
te <- as.numeric(window(AirPassengers, start = c(1959, 1)))
e0 <- te - as.numeric(f0$mean); e1 <- te - as.numeric(f1$mean)
cat(sprintf("partición 1959-60: MAE %.4f -> %.4f | RMSE %.4f -> %.4f\n",
            mean(abs(e0)), mean(abs(e1)), sqrt(mean(e0^2)), sqrt(mean(e1^2))))
f_sarima_ba <- function(y, h) forecast(Arima(y, order = c(0, 1, 1), seasonal = c(0, 1, 1),
                                             lambda = 0), h = h, biasadj = TRUE)
E0 <- completos(tsCV(AirPassengers, f_sarima, h = 12, initial = 71))
E1 <- completos(tsCV(AirPassengers, f_sarima_ba, h = 12, initial = 71))
cat(sprintf("61 orígenes (%d): MAE %.4f -> %.4f | RMSE %.4f -> %.4f\n", nrow(E1),
            mean(abs(E0)), mean(abs(E1)), sqrt(mean(E0^2)), sqrt(mean(E1^2))))

cat("\n== M4 · sMAPE de los log-retornos de la TRM y su asimetría ==\n")
ret <- diff(log(trm)) * 100; n <- length(ret)
trr <- subset(ret, start = 1, end = n - 24); ter <- as.numeric(ret)[(n - 23):n]
p <- as.numeric(meanf(trr, h = 24)$mean)
cat(sprintf("sMAPE %.4f | MAPE %.4f | APE del 7.º mes %.4f\n",
            200 * mean(abs(ter - p) / (abs(ter) + abs(p))), 100 * mean(abs((ter - p) / ter)),
            100 * abs((ter[7] - p[7]) / ter[7])))
smape1 <- function(y, f) 200 * abs(y - f) / (abs(y) + abs(f))
mape1 <- function(y, f) 100 * abs(y - f) / abs(y)
cat(sprintf("una observación y = 100: f = 50 -> sMAPE %.4f, MAPE %.4f | f = 150 -> sMAPE %.4f, MAPE %.4f\n",
            smape1(100, 50), mape1(100, 50), smape1(100, 150), mape1(100, 150)))
cat(sprintf("pares intercambiados (100, 200) y (200, 100): %.4f %.4f\n", smape1(100, 200), smape1(200, 100)))
q1 <- mean(abs(diff(as.numeric(trr)))); q12 <- mean(abs(diff(as.numeric(trr), lag = 12)))
cat(sprintf("MASE de los retornos con m = 1: %.4f | con m = 12: %.4f\n",
            mean(abs(ter - p)) / q1, mean(abs(ter - p)) / q12))
cat(sprintf("fuera de muestra: MAE de la media %.4f | del naive (último valor) %.4f\n",
            mean(abs(ter - p)), mean(abs(ter - as.numeric(tail(trr, 1))))))

cat("\n== M5 · Q depende del entrenamiento ==\n")
ap <- as.numeric(AirPassengers)
cat(sprintf("Q con y1..y72: %.4f | con y1..y120: %.4f | con y1..y132: %.4f\n",
            mean(abs(diff(ap[1:72], lag = 12))), mean(abs(diff(ap[1:120], lag = 12))),
            mean(abs(diff(ap[1:132], lag = 12)))))
x <- rep(c(1, 5, 3, 7, 2, 9, 4, 6, 8, 1, 2, 3), 4)
cat("serie no constante que se repite cada 12: Q =", mean(abs(diff(x, lag = 12))), "\n")

cat("\n== M6 · el optimismo del k-fold y el del origen móvil (datos del generador) ==\n")
D <- fromJSON("precalculo/salidas/cap6_evaluacion.json", simplifyVector = FALSE)
for (m in D$fuga$cv$montajes)
  cat(sprintf("%-13s k-fold %+6.1f %% | origen móvil %+6.1f %%\n", m$id, m$optimismo_kfold,
              m$optimismo_origen_movil))
cat("montajes con optimismo del k-fold > 0:",
    sum(sapply(D$fuga$cv$montajes, function(m) m$optimismo_kfold > 0)), "de",
    length(D$fuga$cv$montajes), "\n")
cat("montajes en que el origen móvil es tan optimista o más que el k-fold:",
    sum(sapply(D$fuga$cv$montajes, function(m) m$optimismo_origen_movil >= m$optimismo_kfold)), "\n")

cat("\n== M7 · tsCV con initial = 71 y 72: errores por horizonte ==\n")
e71 <- tsCV(AirPassengers, f_sarima, h = 12, initial = 71)
e72 <- tsCV(AirPassengers, f_sarima, h = 12, initial = 72)
cat("initial = 71:", colSums(!is.na(e71))[c(1, 12)], "| initial = 72:", colSums(!is.na(e72))[c(1, 12)], "\n")

cat("\n== M8 · auto.arima en los 61 orígenes, DM con dos estimadores ==\n")
ords <- sapply(72:132, function(Tt) paste(arimaorder(auto.arima(
  subset(AirPassengers, start = 1, end = Tt), lambda = 0)), collapse = ","))
print(sort(table(ords), decreasing = TRUE))
f_ets <- function(y, h) { fc <- forecast(ets(log(y)), h = h); fc$mean <- exp(fc$mean); fc }
f_sna <- function(y, h) snaive(y, h = h)
Ee <- completos(tsCV(AirPassengers, f_ets, h = 12, initial = 71))
Es <- completos(tsCV(AirPassengers, f_sna, h = 12, initial = 71))
for (z in list(list("ETS", Ee), list("naive estacional", Es))) for (h in c(6, 12)) {
  a <- suppressWarnings(dm.test(E0[, h], z[[2]][, h], h = h, power = 2))
  b <- dm.test(E0[, h], z[[2]][, h], h = h, power = 2, varestimator = "bartlett")
  cat(sprintf("SARIMA vs %-16s h = %2d  acf: DM %8.4f p %.4f | bartlett: DM %8.4f p %.4f\n",
              z[[1]], h, a$statistic, a$p.value, b$statistic, b$p.value))
}
S <- D$backtest$tabla
seg <- setNames(sapply(S, function(z) z$segundos), sapply(S, function(z) z$id))
cat(sprintf("tiempos del JSON (los publicados): auto %.2f s, sarima %.2f s, razón %.1f\n",
            seg["auto"], seg["sarima"], seg["auto"] / seg["sarima"]))

cat("\n== M9 · colas de la TRM y sesgo del naive estacional en sigmas ==\n")
r <- as.numeric(residuals(Arima(trm, order = c(0, 1, 0)))); z <- (r - mean(r)) / sd(r)
cat(sprintf("fuera de +-1.96: %.4f %% (nominal 5) | fuera de +-2.576: %.4f %% (nominal 1)\n",
            100 * mean(abs(z) > 1.96), 100 * mean(abs(z) > qnorm(0.995))))
sig <- c(); for (Tt in 72:132) {
  fc <- snaive(subset(AirPassengers, start = 1, end = Tt), h = 12, level = 95)
  sig <- c(sig, (fc$upper[, 1] - fc$mean) / qnorm(0.975)) }
cat(sprintf("naive estacional: sesgo %.4f | RMSE %.4f | sesgo/RMSE %.4f | sigma media %.4f | sesgo/sigma %.4f\n",
            mean(Es), sqrt(mean(Es^2)), mean(Es) / sqrt(mean(Es^2)), mean(sig), mean(Es) / mean(sig)))

cat("\n== M10 · TRM: escala del MASE y la celda vacía ==\n")
ent <- subset(trm, start = 1, end = 90)
Q12 <- mean(abs(diff(as.numeric(ent), lag = 12))); Q1 <- mean(abs(diff(as.numeric(ent))))
cat(sprintf("Q estacional %.4f | Q a un paso %.4f\n", Q12, Q1))
En <- completos(tsCV(trm, function(y, h) naive(y, h = h), h = 12, initial = 89))
Esn <- completos(tsCV(trm, function(y, h) snaive(y, h = h), h = 12, initial = 89))
cat("orígenes:", nrow(En), "| MASE del naive (escala estacional):", round(mean(abs(En)) / Q12, 4),
    "| con la escala a un paso:", round(mean(abs(En)) / Q1, 4), "\n")
cat("MASE del naive por h:", round(colMeans(abs(En)) / Q12, 2), "\n")
cat("primer h con MASE > 1:", which(colMeans(abs(En)) / Q12 > 1)[1], "\n")
cat("max |d| naive - snaive a h = 12:", max(abs(En[, 12]^2 - Esn[, 12]^2)), "\n")
for (v in c("acf", "bartlett")) {
  avisos <- c()
  r1 <- tryCatch(withCallingHandlers(
    dm.test(En[, 12], Esn[, 12], h = 12, power = 2, varestimator = v),
    warning = function(w) { avisos <<- c(avisos, conditionMessage(w)); invokeRestart("muffleWarning") }),
    error = function(e) paste("error:", conditionMessage(e)))
  cat(" ", v, "-> avisos:", if (length(avisos)) avisos else "ninguno", "| resultado:",
      if (is.character(r1)) r1 else r1$p.value, "\n")
}
Em <- completos(tsCV(trm, function(y, h) meanf(y, h = h), h = 12, initial = 89))
for (v in c("acf", "bartlett")) cat(sprintf("naive vs media h = 6 (%s): p = %.6f\n", v,
  suppressWarnings(dm.test(En[, 6], Em[, 6], h = 6, power = 2, varestimator = v))$p.value))

cat("\n== M10 · Nilo: fechas de la partición y medias por tramo ==\n")
cat("años:", start(Nile)[1], "a", end(Nile)[1], "| prueba:", time(Nile)[81], "a", time(Nile)[100], "\n")
x <- as.numeric(Nile); yr <- as.numeric(time(Nile))
cat(sprintf("medias 1871-1898 %.1f | 1899-1950 %.1f | 1951-1970 %.1f\n",
            mean(x[yr < 1899]), mean(x[yr >= 1899 & yr <= 1950]), mean(x[yr >= 1951])))
cat("años entre el escalón y el inicio de la prueba:", 1951 - 1899, "\n")
trn0 <- as.numeric(window(Nile, end = 1950)); ten0 <- as.numeric(window(Nile, start = 1951))
cat(sprintf("pendiente de la deriva (1871-1950): %.4f | pendiente lineal de 1951-1970: %.4f\n",
            (trn0[80] - trn0[1]) / 79, coef(lm(ten0 ~ seq_along(ten0)))[2]))

cat("\n== M10 · Nilo: los dos modelos del escalón del Capítulo 4 ==\n")
esc <- function(y) as.numeric(time(y) >= 1899)
fs <- list(
  arima111 = function(x, h) forecast(Arima(x, order = c(1, 1, 1)), h = h),
  escalon = function(x, h) forecast(Arima(x, order = c(0, 0, 0), xreg = esc(x)), xreg = rep(1, h)),
  escalon_ar1 = function(x, h) forecast(Arima(x, order = c(1, 0, 0), xreg = esc(x)), xreg = rep(1, h)),
  naive = function(x, h) naive(x, h = h), media = function(x, h) meanf(x, h = h),
  deriva = function(x, h) rwf(x, h = h, drift = TRUE))
trn <- window(Nile, end = 1950); ten <- as.numeric(window(Nile, start = 1951))
cat("partición (RMSE):\n"); print(round(sapply(fs, function(f)
  sqrt(mean((ten - as.numeric(f(trn, 20)$mean))^2))), 2))
EN <- lapply(fs, function(f) completos(tsCV(Nile, f, h = 5, initial = 59)))
cat("36 orígenes, h = 5 (RMSE):", nrow(EN$arima111), "orígenes\n")
print(round(sort(sapply(EN, function(e) sqrt(mean(e^2)))), 4))
cat("RMSE por horizonte:\n"); print(round(sapply(EN, function(e) sqrt(colMeans(e^2))), 2))
for (b in c("escalon", "escalon_ar1")) for (h in c(1, 3, 5)) {
  p <- dm.test(EN$arima111[, h], EN[[b]][, h], h = h, power = 2)
  cat(sprintf("ARIMA(1,1,1) vs %-12s h = %d  DM %7.4f  p %.4f\n", b, h, p$statistic, p$p.value))
}
nords <- sapply(60:95, function(Tt) paste(arimaorder(auto.arima(subset(Nile, start = 1, end = Tt))),
                                           collapse = ","))
cat("auto.arima en los 36 orígenes del Nilo:\n"); print(sort(table(nords), decreasing = TRUE))

cat("\n== M11 · paso 3: adf.test avisa ==\n")
w <- NULL; withCallingHandlers(adf.test(log(AirPassengers)),
                               warning = function(x) { w <<- conditionMessage(x); invokeRestart("muffleWarning") })
cat("aviso:", w, "\n")

cat("\n== M12 · ejercicio 1: la partición única empata airline y auto.arima ==\n")
tru <- subset(USAccDeaths, start = 1, end = 60); teu <- as.numeric(USAccDeaths)[61:72]
cat("auto.arima elige:", paste(arimaorder(auto.arima(tru)), collapse = ","), "\n")
cat(sprintf("RMSE airline %.4f | auto %.4f\n",
            sqrt(mean((teu - forecast(Arima(tru, order = c(0,1,1), seasonal = c(0,1,1)), h = 12)$mean)^2)),
            sqrt(mean((teu - forecast(auto.arima(tru), h = 12)$mean)^2))))
