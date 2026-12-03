# Verificador B, R5 cap. 6: cifras de las retros del taller y del quiz, y comprobaciones de los
# ejercicios que el HTML no imprime. Implementación propia salvo donde se indica.
# Uso: Rscript --vanilla vR5B_cifras.R <ruta al bloque del análisis del taller (taller_analisis/bloque.R)>
suppressPackageStartupMessages(library(forecast))
args <- commandArgs(trailingOnly = TRUE)
cat("R", R.version.string, "| forecast", as.character(packageVersion("forecast")),
    "| fpp3", as.character(packageVersion("fpp3")), "| tsibbledata", as.character(packageVersion("tsibbledata")), "\n")
rmse <- function(e) sqrt(mean(e^2))

## ---------- 0. Fechas de inicio y huecos de las cuatro series ----------
cat("\n## 0. Inicio, fin y huecos\n")
chk <- function(nombre, x, idx) {
  v <- x[[idx]]; d <- diff(as.numeric(v))
  cat(sprintf("%-28s primero=%s ultimo=%s n=%d pasos_distintos=%s\n", nombre, format(v[1]), format(v[length(v)]),
              length(v), paste(unique(d), collapse = ",")))
}
tb <- fpp3::aus_tobacco; x <- tb[tb$State == "VIC", ]; x <- x[order(x$Quarter), ]; chk("aus_tobacco VIC", x, "Quarter")
uc <- fpp3::us_change; uc <- uc[order(uc$Quarter), ]; chk("us_change", uc, "Quarter")
ap <- tsibbledata::aus_production; ap <- ap[order(ap$Quarter), ]; chk("aus_production", ap, "Quarter")
cat("aus_production Beer NA:", sum(is.na(ap$Beer)), "\n")
of <- fpp3::nsw_offences; th <- of[of$Type == "Theft", ]; th <- th[order(th$Month), ]; chk("nsw_offences Theft", th, "Month")
ab <- fpp3::aus_births; cat("aus_births estados:", paste(unique(ab$State), collapse = ","), "\n")

## ---------- 1. Taller: avisos al ejecutar el análisis ----------
cat("\n## 1. Taller: avisos y mensajes al ejecutar el análisis\n")
nav <- 0; nmsg <- 0; avisos <- character()
pdf(NULL)
e <- new.env()
withCallingHandlers(sys.source(args[1], envir = e),
  warning = function(w) { nav <<- nav + 1; avisos <<- c(avisos, conditionMessage(w)); invokeRestart("muffleWarning") },
  message = function(m) { nmsg <<- nmsg + 1; invokeRestart("muffleMessage") })
cat("avisos:", nav, " mensajes:", nmsg, "\n"); if (nav) print(unique(avisos))
y <- e$y; tr <- e$tr; te <- e$te; fit <- e$fit; fc <- e$fc; rejilla <- e$rejilla

## ---------- 2. Paso 3: d según el procedimiento del cap. 5 ----------
cat("\n## 2. Paso 3\n")
cat("nsdiffs(log(tr)) =", nsdiffs(log(tr)), " ndiffs(log(tr)) =", ndiffs(log(tr)),
    " ndiffs(diff(log(tr), 4)) =", ndiffs(diff(log(tr), 4)), "\n")
cat("ndiffs(diff(log(tr),4)) con test kpss/adf/pp:",
    sapply(c("kpss", "adf", "pp"), function(t) ndiffs(diff(log(tr), 4), test = t)), "\n")
r <- rejilla[order(rejilla$aicc), ]; r$pos <- seq_len(nrow(r))
cat("mejor por d:\n"); print(aggregate(aicc ~ d, data = rejilla, FUN = min))
cat("coeficientes del modelo elegido:", names(coef(fit)), "\n")

## ---------- 3. Paso 4: Ljung-Box y checkresiduals ----------
cat("\n## 3. Paso 4\n")
for (k in 3:5) cat("fitdf =", k, " df =", 8 - k, " p =", round(Box.test(residuals(fit), lag = 8, type = "Ljung-Box", fitdf = k)$p.value, 4), "\n")
cr <- checkresiduals(fit, plot = FALSE)
cat("checkresiduals: df =", cr$parameter, " p =", round(cr$p.value, 4), "\n")

## ---------- 4. Pasos 5-7: origen móvil y particiones ----------
cat("\n## 4. Pasos 5, 6, 7\n")
h <- 8; n <- length(y); T0 <- n - h - 39
orig <- T0:(n - h); cat("orígenes:", length(orig), " T0 =", T0, "\n")
err <- function(f) t(sapply(orig, function(T) y[(T + 1):(T + h)] - as.numeric(f(window(y, end = time(y)[T])))))
fm <- function(z) forecast(Arima(z, order = c(2, 0, 1), seasonal = c(0, 1, 1), lambda = 0, include.drift = TRUE), h = h)$mean
em <- err(fm); es <- err(function(z) snaive(z, h = h)$mean)
cat("RMSE modelo", round(rmse(em), 4), " snaive", round(rmse(es), 4), "\n")
cat("razón paso 5:", round(rmse(em) / accuracy(fit)[, "RMSE"], 4), " (RMSE residual", round(accuracy(fit)[, "RMSE"], 4), ")\n")
gana <- apply(em, 1, rmse) < apply(es, 1, rmse)
cat("el modelo gana al snaive en", round(100 * mean(gana), 1), "% de los orígenes (RMSE por origen)\n")
cat("gana por horizonte (pérdida cuadrática, % de orígenes):", round(100 * colMeans(em^2 < es^2), 1), "\n")
cat("Particiones de dos años con el entrenamiento hasta el 4.º trimestre de:\n")
for (A in c(2013, 2015, 2017, 2019, 2021)) {
  trA <- window(y, end = c(A, 4)); teA <- window(y, start = c(A + 1, 1), end = c(A + 2, 4))
  fA <- forecast(Arima(trA, order = c(2, 0, 1), seasonal = c(0, 1, 1), lambda = 0, include.drift = TRUE), h = 8)
  cat(sprintf("  %d: RMSE modelo %.4f  snaive %.4f\n", A, rmse(teA - fA$mean), rmse(teA - snaive(trA, h = 8)$mean)))
}
d1 <- rejilla[rejilla$d == 1, ]; d1 <- d1[order(d1$aicc), ]; d1$pos <- seq_len(nrow(d1))
cat("filas con d = 1:", nrow(d1), "; (0,1,0)(1,1,0) es el", d1$pos[d1$p == 0 & d1$q == 0 & d1$P == 1 & d1$Q == 0], "º por AICc\n")

## ---------- 5. Pasos 8 y 9 ----------
cat("\n## 5. Pasos 8 y 9\n")
cat("min(y) =", min(y), " min(te) =", min(te), " which.min(y) en", format(time(y)[which.min(y)]), "\n")
mae <- mean(abs(te - fc$mean))
cat("MASE escala lag 1:", round(mae / mean(abs(diff(tr))), 4), " escala lag 4:", round(mae / mean(abs(diff(tr, 4))), 4), "\n")
cat("MAPE prueba:", round(100 * mean(abs((te - fc$mean) / te)), 2), "\n")

## ---------- 6. Quiz Q7 (M7): tsCV e initial ----------
cat("\n## 6. Q7 tsCV\n")
set.seed(1); z <- ts(cumsum(rnorm(120)), frequency = 4)
for (ini in c(59, 60)) {
  E <- tsCV(z, function(x, h) rwf(x, h = h), h = 8, initial = ini)
  compl <- which(rowSums(!is.na(E)) == 8); alguna <- which(rowSums(!is.na(E)) > 0)
  cat("initial =", ini, ": primera fila con algo", min(alguna), "; filas completas", min(compl), "a", max(compl), "=", length(compl), "\n")
}

## ---------- 7. Quiz Q8 (M8): nacimientos de Victoria ----------
cat("\n## 7. Q8 aus_births Victoria\n")
vb <- ab[ab$State == "VIC", ]; if (!nrow(vb)) vb <- ab[ab$State == "Victoria", ]
vb <- vb[order(vb$Month), ]
cat("estado usado:", unique(vb$State), " n =", nrow(vb), " inicio", format(vb$Month[1]), "\n")
yb <- ts(vb$Births, start = c(as.integer(format(as.Date(vb$Month[1]), "%Y")), as.integer(format(as.Date(vb$Month[1]), "%m"))), frequency = 12)
h <- 12; n <- length(yb); T0 <- n - h - 59; ob <- T0:(n - h)
eb <- function(f) t(sapply(ob, function(T) yb[(T + 1):(T + h)] - as.numeric(f(subset(yb, end = T)))))
ea <- eb(function(x) forecast(Arima(x, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = h)$mean)
en <- eb(function(x) snaive(x, h = h)$mean)
cat("RMSE airline", round(rmse(ea), 2), " snaive", round(rmse(en), 2), "\n")
cat("airline gana en", round(100 * mean(apply(ea, 1, rmse) < apply(en, 1, rmse)), 1), "% de los orígenes\n")
cat("RMSE h=1: airline", round(rmse(ea[, 1]), 2), " snaive", round(rmse(en[, 1]), 2), "\n")
for (k in c(1, 6, 12)) cat("h =", k, " p bartlett (power 2) =", round(dm.test(ea[, k], en[, k], h = k, power = 2, varestimator = "bartlett")$p.value, 4),
                          " p acf =", round(dm.test(ea[, k], en[, k], h = k, power = 2)$p.value, 4),
                          " signo DM =", sign(dm.test(ea[, k], en[, k], h = k, power = 2, varestimator = "bartlett")$statistic), "\n")

## ---------- 8. E1: la partición por MASE ----------
cat("\n## 8. E1: partición por MAE/MASE (el enunciado pide RMSE y MASE en las dos)\n")
y1 <- ts(uc$Consumption, start = c(1970, 1), frequency = 4)
h <- 8; n <- length(y1); T0 <- n - h - 59
orden <- arimaorder(auto.arima(subset(y1, end = T0)))
met <- list(media = function(x) meanf(x, h = h)$mean, naive = function(x) naive(x, h = h)$mean,
            deriva = function(x) rwf(x, h = h, drift = TRUE)$mean,
            modelo = function(x) forecast(Arima(x, order = orden, include.mean = TRUE), h = h)$mean)
te1 <- as.numeric(y1)[(n - h + 1):n]
Q1 <- mean(abs(diff(as.numeric(subset(y1, end = T0)))))
Qp <- mean(abs(diff(as.numeric(subset(y1, end = n - h)))))
ep <- sapply(met, function(f) te1 - as.numeric(f(subset(y1, end = n - h))))
cat("partición RMSE:"); print(round(sort(apply(ep, 2, rmse)), 4))
cat("partición MASE (escala del 1.er entrenamiento):"); print(round(sort(colMeans(abs(ep)) / Q1), 4))
cat("partición MASE (escala del entrenamiento de la partición):"); print(round(sort(colMeans(abs(ep)) / Qp), 4))
cat("auto.arima sobre el entrenamiento de la partición:", arimaorder(auto.arima(subset(y1, end = n - h))), "\n")
cat("nsdiffs no aplica (frecuencia 4); ACF rezago 4 de la serie:", round(Acf(y1, plot = FALSE)$acf[5], 3), "\n")
