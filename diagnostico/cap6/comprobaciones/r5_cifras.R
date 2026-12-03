# R5 del capitulo 6 · cifras de las retros del taller (T-..) y de la autoevaluacion (Q..)
# que no estan bajo un #> del capitulo. Cada una con su etiqueta; la prosa las cita por ella.
# Uso: Rscript r5_cifras.R > r5_cifras.out
suppressPackageStartupMessages(library(forecast))
options(width = 120)
et <- function(tag, ...) { cat(sprintf("[%s] ", tag)); cat(..., "\n") }
rmse <- function(e) sqrt(mean(e^2))

## ---------------- Taller: gasto en tabaco de Victoria ----------------
tb <- fpp3::aus_tobacco; x <- tb[tb$State == "VIC", ]; x <- x[order(x$Quarter), ]
y <- ts(x$Expenditure, start = c(1985, 3), frequency = 4); n <- length(y)
tr <- window(y, end = c(2021, 4)); te <- window(y, start = c(2022, 1))
rej <- expand.grid(p = 0:2, d = 0:1, q = 0:2, P = 0:1, Q = 0:1)
aj <- apply(rej, 1, function(o) { f <- Arima(tr, order = o[1:3], seasonal = c(o[4], 1, o[5]), lambda = 0, include.drift = o[2] == 0); c(f$aicc, f$nobs) })
rej$aicc <- aj[1, ]; rej$nobs <- aj[2, ]
for (d in 0:1) { b <- rej[rej$d == d, ][which.min(rej$aicc[rej$d == d]), ]
  et("T-03", sprintf("mejor con d = %d: (%d,%d,%d)(%d,1,%d) AICc %.4f sobre %d observaciones", d, b$p, b$d, b$q, b$P, b$Q, b$aicc, b$nobs)) }
et("T-03", "ndiffs(log(tr)) =", ndiffs(log(tr)), "; nsdiffs(log(tr)) =", nsdiffs(log(tr)))
fit <- Arima(tr, order = c(2, 0, 1), seasonal = c(0, 1, 1), lambda = 0, include.drift = TRUE)
et("T-04", "coeficientes:", paste(names(coef(fit)), collapse = " "), "| length(coef) =", length(coef(fit)))
for (k in c(length(coef(fit)), 4, 0)) { b <- Box.test(residuals(fit), lag = 8, type = "Ljung-Box", fitdf = k)
  et("T-04", sprintf("Ljung-Box lag 8, fitdf = %d: gl %d, p = %.4f", k, b$parameter, b$p.value)) }
cr <- capture.output(checkresiduals(fit, plot = FALSE)); et("T-04", "checkresiduals:", grep("Q\\*", cr, value = TRUE))
# origen movil, h = 8, 40 origenes (los ultimos incluyen la prueba)
h <- 8; T0 <- n - h - 39
movil <- function(f) { E <- t(sapply(T0:(n - h), function(T) y[(T + 1):(T + h)] - as.numeric(f(subset(y, end = T))))); E }
f_mod <- function(z) forecast(Arima(z, order = c(2, 0, 1), seasonal = c(0, 1, 1), lambda = 0, include.drift = TRUE), h = h)$mean
f_sn  <- function(z) snaive(z, h = h)$mean
f_tst <- function(z) forecast(Arima(z, order = c(0, 1, 0), seasonal = c(1, 1, 0), lambda = 0), h = h)$mean
E_mod <- movil(f_mod); E_sn <- movil(f_sn); E_tst <- movil(f_tst)
et("T-05", sprintf("origen movil: %d origenes (T0 = %d), h = %d", nrow(E_mod), T0, h))
et("T-05", sprintf("RMSE del entrenamiento (residuales) %.4f; RMSE por origen movil %.4f; razon %.2f", accuracy(fit)[, "RMSE"], rmse(E_mod), rmse(E_mod) / accuracy(fit)[, "RMSE"]))
et("T-05", sprintf("RMSE de los residuales en la escala del logaritmo (innovaciones) %.4f: accuracy() da %.4f en la escala original", sqrt(mean(residuals(fit)^2)), accuracy(fit)[, "RMSE"]))
et("T-06", sprintf("origen movil: modelo %.4f, naive estacional %.4f; el modelo gana en %.1f %% de los origenes", rmse(E_mod), rmse(E_sn), 100 * mean(sqrt(rowMeans(E_mod^2)) < sqrt(rowMeans(E_sn^2)))))
cortes <- sapply(c(2013, 2015, 2017, 2019), function(a) { trc <- window(y, end = c(a, 4)); tec <- window(y, start = c(a + 1, 1), end = c(a + 2, 4))
  c(a, accuracy(forecast(Arima(trc, order = c(2, 0, 1), seasonal = c(0, 1, 1), lambda = 0, include.drift = TRUE), h = 8), tec)[2, "RMSE"], accuracy(snaive(trc, h = 8), tec)[2, "RMSE"]) })
et("T-06", "otras particiones de 8 trimestres (fin del entrenamiento, RMSE modelo, RMSE snaive):", paste(apply(round(cortes, 4), 2, paste, collapse = " / "), collapse = " | "))
con1 <- rej[rej$d == 1, ]; con1$orden_aicc <- rank(con1$aicc)
et("T-07", sprintf("el (0,1,0)(1,1,0) es el %d.o de %d modelos con d = 1 por AICc", con1$orden_aicc[con1$p == 0 & con1$q == 0 & con1$P == 1 & con1$Q == 0], nrow(con1)))
et("T-07", sprintf("origen movil: (0,1,0)(1,1,0) %.4f frente al modelo del paso 3 %.4f; en la prueba prometia 0.0405", rmse(E_tst), rmse(E_mod)))
et("T-08", sprintf("minimo de la prueba %.3f; minimo de toda la serie %.3f", min(te), min(y)))
fc <- forecast(fit, h = 8)
et("T-09", sprintf("MASE con la prueba como ts %.4f y como vector %.4f", accuracy(fc, te)[2, "MASE"], accuracy(fc, as.numeric(te))[2, "MASE"]))
et("T-09", sprintf("escalas: naive estacional (m = 4) %.4f; naive (m = 1) %.4f", mean(abs(diff(as.numeric(tr), lag = 4))), mean(abs(diff(as.numeric(tr))))))

## ---------------- Autoevaluacion ----------------
# Q3: dos pronosticos sobre los mismos seis meses
eA <- c(2, -2, 3, -3, 2, -2); eB <- c(0, 1, 0, -1, 0, 9)
et("Q3", sprintf("A: RMSE %.3f MAE %.3f | B: RMSE %.3f MAE %.3f", rmse(eA), mean(abs(eA)), rmse(eB), mean(abs(eB))))
# Q4: el error porcentual de un dato, en Celsius y en Fahrenheit
f_de_c <- function(c) 1.8 * c + 32
et("Q4", sprintf("C: observado 10, pronostico 12 -> %.1f %% | F: observado %.1f, pronostico %.1f -> %.1f %%",
   100 * abs(12 - 10) / 10, f_de_c(10), f_de_c(12), 100 * abs(f_de_c(12) - f_de_c(10)) / f_de_c(10)))
# Q5: escala del MASE con m = 4 a mano
tr5 <- c(20, 31, 18, 25, 22, 30, 21, 27, 23, 34, 19, 28)
Q4 <- mean(abs(diff(tr5, lag = 4))); Q1 <- mean(abs(diff(tr5)))
et("Q5", sprintf("Q con m = 4: %.4f; MASE con MAE 3: %.4f | con m = 1: Q %.4f, MASE %.4f | al reves 1/MASE %.4f", Q4, 3 / Q4, Q1, 3 / Q1, Q4 / 3))
# Q7: initial de tsCV para que el primer origen sea T0 = 60, con n = 120 y h = 8
set.seed(1); z <- ts(cumsum(rnorm(120)), frequency = 4)
for (ini in c(59, 60)) { E <- tsCV(z, function(x, h) naive(x, h = h), h = 8, initial = ini)
  comp <- which(rowSums(!is.na(E)) == 8)
  et("Q7", sprintf("initial = %d: primera fila completa %d, filas completas %d", ini, min(comp), length(comp))) }
et("Q7", "origenes de 60 a n - h:", 120 - 8 - 60 + 1)
# Q8: nacimientos de Victoria, airline frente al naive estacional
bi <- fpp3::aus_births; xb <- bi[bi$State == "VIC", ]; xb <- xb[order(xb$Month), ]
yb <- ts(xb$Births, start = c(1975, 1), frequency = 12); nb <- length(yb); hb <- 12; T0b <- nb - hb - 59
Eb <- lapply(list(airline = function(z) forecast(Arima(z, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = hb)$mean,
                  snaive = function(z) snaive(z, h = hb)$mean),
             function(f) t(sapply(T0b:(nb - hb), function(T) yb[(T + 1):(T + hb)] - as.numeric(f(subset(yb, end = T))))))
et("Q8", sprintf("%d origenes; RMSE airline %.2f, snaive %.2f; el airline gana en %.1f %% de los origenes", nrow(Eb$airline), rmse(Eb$airline), rmse(Eb$snaive), 100 * mean(sqrt(rowMeans(Eb$airline^2)) < sqrt(rowMeans(Eb$snaive^2)))))
for (k in c(1, 6, 12)) { d <- dm.test(Eb$airline[, k], Eb$snaive[, k], h = k, power = 2, varestimator = "bartlett")
  et("Q8", sprintf("h = %d: DM %.3f, p %.4f; RMSE a ese horizonte airline %.2f, snaive %.2f", k, d$statistic, d$p.value, rmse(Eb$airline[, k]), rmse(Eb$snaive[, k]))) }
# Q9: Winkler de un intervalo del 95 %
wk <- function(yv, l, u, a) (u - l) + (2 / a) * ((l - yv) * (yv < l) + (yv - u) * (yv > u))
et("Q9", sprintf("[90, 110], y = 115: %.2f | y = 100: %.2f | con 1/alfa en vez de 2/alfa: %.2f | sin el ancho: %.2f", wk(115, 90, 110, 0.05), wk(100, 90, 110, 0.05), 20 + 5 / 0.05, 2 / 0.05 * 5))
