# Lector B · R4 del capítulo 6 · Módulos 3 y 4 (RMSE y MAE; MAPE y sMAPE)
# Comprobaciones por ejecución (R 4.6.0, forecast 9.0.2). Sin literales de citas.
suppressMessages(library(forecast))
cat(R.version.string, "· forecast", as.character(packageVersion("forecast")), "\n")
ap <- AirPassengers

fecha <- function(y, i) {
  tt <- time(y)[i]
  sprintf("%d-%02d", floor(tt + 1e-8), round((tt - floor(tt + 1e-8)) * 12) + 1)
}

# ---------------------------------------------------------------- [m3-10]
cat("\n== [m3-10] snaive frente a deriva en los 61 orígenes (T = 72..132, h = 12) ==\n")
orig <- 72:132
cmp <- do.call(rbind, lapply(orig, function(Tt) {
  tr <- subset(ap, start = 1, end = Tt)
  real <- as.numeric(ap)[(Tt + 1):(Tt + 12)]
  es <- real - as.numeric(snaive(tr, h = 12)$mean)
  ed <- real - as.numeric(rwf(tr, h = 12, drift = TRUE)$mean)
  data.frame(T = Tt, fecha = fecha(ap, Tt),
             rmse_s = sqrt(mean(es^2)), rmse_d = sqrt(mean(ed^2)),
             mae_s = mean(abs(es)), mae_d = mean(abs(ed)))
}))
cmp$conf <- sign(cmp$rmse_s - cmp$rmse_d) != sign(cmp$mae_s - cmp$mae_d)
cat("orígenes:", nrow(cmp), "· en conflicto:", sum(cmp$conf),
    sprintf("· proporción %.4f", mean(cmp$conf)), "\n")
cat("fechas en conflicto:", paste(cmp$fecha[cmp$conf], collapse = " "), "\n")
cc <- cmp[cmp$conf, ]
cat("en cuántos gana la deriva por MAE y el naive estacional por RMSE:",
    sum(cc$mae_d < cc$mae_s & cc$rmse_s < cc$rmse_d), "de", nrow(cc), "\n")
cat("en cuántos ocurre lo contrario:",
    sum(cc$mae_s < cc$mae_d & cc$rmse_d < cc$rmse_s), "\n")
cat("conflictos entre 1955-01 y 1956-05:", sum(cc$fecha >= "1955-01" & cc$fecha <= "1956-05"),
    "· entre 1959-03 y 1959-05:", sum(cc$fecha >= "1959-03" & cc$fecha <= "1959-05"),
    "· otros:", sum(!((cc$fecha >= "1955-01" & cc$fecha <= "1956-05") |
                      (cc$fecha >= "1959-03" & cc$fecha <= "1959-05"))), "\n")
cat("cuatro primeros (RMSE snaive, RMSE deriva, MAE snaive, MAE deriva):\n")
print(cbind(fecha = cc$fecha[1:4], round(cc[1:4, c("rmse_s", "rmse_d", "mae_s", "mae_d")], 2)), row.names = FALSE)
# dos orígenes vecinos comparten 11 de sus 12 meses de prueba
print(length(intersect(73:84, 74:85)))

# ---------------------------------------------------------------- [m3-biasadj]
cat("\n== [m3-07/08/60] biasadj en forecast() con lambda = 0 ==\n")
tr <- subset(ap, start = 1, end = 120)
fit <- Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)
f0 <- forecast(fit, h = 24, level = c(80, 95))
f1 <- forecast(fit, h = 24, level = c(80, 95), biasadj = TRUE)
fl <- forecast(Arima(log(tr), order = c(0, 1, 1), seasonal = c(0, 1, 1)), h = 24, level = c(80, 95))
s2 <- ((fl$upper[, "95%"] - fl$lower[, "95%"]) / (2 * qnorm(0.975)))^2
mu <- as.numeric(fl$mean)
cat("forecast() sin biasadj es exp(mu) (la mediana):",
    isTRUE(all.equal(as.numeric(f0$mean), exp(mu))), "\n")
cat("max |biasadj - exp(mu)(1 + s2/2)| en h = 1..24:",
    signif(max(abs(as.numeric(f1$mean) - exp(mu) * (1 + s2 / 2))), 3), "\n")
cat("max |biasadj - (exp(mu) + s2/2)| (si 'sumara'):",
    signif(max(abs(as.numeric(f1$mean) - (exp(mu) + s2 / 2))), 3), "\n")
cat("max |biasadj - exp(mu + s2/2)| (media exacta lognormal):",
    signif(max(abs(as.numeric(f1$mean) - exp(mu + s2 / 2))), 3), "\n")
cat("cociente biasadj / mediana: h = 1", round(f1$mean[1] / f0$mean[1], 6),
    "· h = 24", round(f1$mean[24] / f0$mean[24], 6), "\n")
te <- as.numeric(ap)[121:144]
e0 <- te - as.numeric(f0$mean); e1 <- te - as.numeric(f1$mean)
cat(sprintf("partición 1959-60: MAE %.4f -> %.4f | RMSE %.4f -> %.4f\n",
            mean(abs(e0)), mean(abs(e1)), sqrt(mean(e0^2)), sqrt(mean(e1^2))))
E0 <- E1 <- NULL
for (Tt in 72:132) {
  tr <- subset(ap, start = 1, end = Tt)
  fi <- Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)
  real <- as.numeric(ap)[(Tt + 1):(Tt + 12)]
  E0 <- rbind(E0, real - as.numeric(forecast(fi, h = 12, level = c(80, 95))$mean))
  E1 <- rbind(E1, real - as.numeric(forecast(fi, h = 12, level = c(80, 95), biasadj = TRUE)$mean))
}
cat(sprintf("61 orígenes (%d): MAE %.4f -> %.4f | RMSE %.4f -> %.4f\n", nrow(E0),
            mean(abs(E0)), mean(abs(E1)), sqrt(mean(E0^2)), sqrt(mean(E1^2))))

# ---------------------------------------------------------------- [m3-argmin]
cat("\n== [m3-04/05] la media minimiza el error cuadrático y la mediana el absoluto ==\n")
set.seed(2026)
Y <- rlnorm(200000)
rej <- seq(0.5, 3, length.out = 501)
f_rmse <- rej[which.min(sapply(rej, function(f) mean((Y - f)^2)))]
f_mae  <- rej[which.min(sapply(rej, function(f) mean(abs(Y - f))))]
print(round(c(min_rmse = f_rmse, media = mean(Y), min_mae = f_mae, mediana = median(Y)), 3))
cat("exp(0.5) / 1 - 1 =", round(exp(0.5) - 1, 4), "\n")

# ---------------------------------------------------------------- [m4-escenario]
cat("\n== [m4-08/09/60] escenario 100 o 200 con probabilidad 1/2 ==\n")
f <- seq(80, 220, by = 2)
mape <- 100 * (0.5 * abs(100 - f) / 100 + 0.5 * abs(200 - f) / 200)
mae  <- 0.5 * abs(100 - f) + 0.5 * abs(200 - f)
rmse <- sqrt(0.5 * (100 - f)^2 + 0.5 * (200 - f)^2)
cat("f que minimiza el MAPE:", f[which.min(mape)], "· el RMSE:", f[which.min(rmse)], "\n")
cat("MAE esperado en f = 100, 150, 200:", mae[f %in% c(100, 150, 200)],
    "· constante en [100, 200]:", length(unique(round(mae[f >= 100 & f <= 200], 10))) == 1,
    "· mínimo global del MAE:", min(mae), "\n")
cat("MAPE esperado en f = 100, 150, 200:", mape[f %in% c(100, 150, 200)], "\n")
cat("un error de 50 sobre un real de 100:", 100 * 50 / 100, "% · sobre un real de 200:", 100 * 50 / 200, "%\n")
# el MAPE esperado en la rejilla fina: el mínimo exacto está en 100
g <- seq(100, 200, by = 0.01)
mg <- 100 * (0.5 * abs(100 - g) / 100 + 0.5 * abs(200 - g) / 200)
cat("rejilla fina: mínimo del MAPE en", g[which.min(mg)], "\n")

# ---------------------------------------------------------------- [m4-mpe-smape]
cat("\n== [m4-03/04/05/06/12/13/14] MPE, sMAPE y la TRM ==\n")
archivo <- "Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv"
trm <- ts(read.csv(archivo)$trm, start = c(2015, 1), frequency = 12)
ret <- diff(log(trm)) * 100
n <- length(ret)
tr <- subset(ret, start = 1, end = n - 24)
te <- as.numeric(ret)[(n - 23):n]
fc <- meanf(tr, h = 24)
p <- as.numeric(fc$mean)
acc <- accuracy(fc, te)
cat("accuracy() · MPE:", round(acc["Test set", "MPE"], 4), "· MAPE:", round(acc["Test set", "MAPE"], 4), "\n")
cat("a mano     · MPE:", round(mean(100 * (te - p) / te), 4), "· MAPE:", round(mean(abs(100 * (te - p) / te)), 4), "\n")
cat("MPE de accuracy() = media de los errores porcentuales con signo:",
    isTRUE(all.equal(unname(acc["Test set", "MPE"]), mean(100 * (te - p) / te))), "\n")
cat("MAPE de accuracy() = media de sus valores absolutos:",
    isTRUE(all.equal(unname(acc["Test set", "MAPE"]), mean(abs(100 * (te - p) / te)))), "\n")
# MPE casi cero con errores grandes que se compensan
y <- c(100, 100); yh <- c(150, 50)
e <- y - yh
cat("dos observaciones, errores +50 y -50 sobre y = 100: MPE =", mean(100 * e / y),
    "· MAPE =", mean(100 * abs(e) / y), "\n")
# sMAPE del capítulo (|y|+|yhat|) y la forma de FPP3 (y+yhat, sin valores absolutos)
smape_cap  <- 200 * mean(abs(te - p) / (abs(te) + abs(p)))
smape_fpp3 <- mean(200 * abs(te - p) / (te + p))
cat("sMAPE del capítulo:", round(smape_cap, 4), "· forma sin valores absolutos en el denominador:", round(smape_fpp3, 4), "\n")
yy <- c(5, 8, 12); pp <- c(6, 7, 14)
cat("con y e yhat positivos las dos formas coinciden:",
    isTRUE(all.equal(200 * mean(abs(yy - pp) / (abs(yy) + abs(pp))), mean(200 * abs(yy - pp) / (yy + pp)))), "\n")
cat("sMAPE sin valores absolutos con y = 1 y yhat = -3:", 200 * abs(1 - (-3)) / (1 + (-3)), "\n")
# asimetría del sMAPE, y fijo: sMAPE(y, y - d) frente a sMAPE(y, y + d)
d <- c(10, 50, 90)
cat("y = 100, d = 10/50/90 · subpronóstico:", round(200 * d / (100 + (100 - d)), 4),
    "· sobrepronóstico:", round(200 * d / (100 + (100 + d)), 4), "\n")
cat("par intercambiado (100,200) y (200,100):", round(200 * 100 / 300, 4), round(200 * 100 / 300, 4), "\n")
cat("cota: max sobre una cuadrícula de pares con signo de 200|y-yh|/(|y|+|yh|):",
    max(outer(seq(-5, 5, 0.25), seq(-5, 5, 0.25), function(a, b) ifelse(abs(a) + abs(b) == 0, 0, 200 * abs(a - b) / (abs(a) + abs(b))))), "\n")
# la TRM: signos de los log-retornos
cat("log-retornos de la TRM:", n, "· negativos:", sum(ret < 0), "· positivos:", sum(ret > 0),
    "· cambios de signo:", sum(diff(sign(as.numeric(ret))) != 0), "· |retorno| < 0.1:", sum(abs(as.numeric(ret)) < 0.1), "\n")

# ---------------------------------------------------------------- [m4-18]
cat("\n== [m4-18] mínimo de AirPassengers y orden de las métricas ==\n")
cat("mínimo de AirPassengers:", min(ap), "· mínimo del bloque de prueba 1959-60:", min(as.numeric(ap)[121:144]), "\n")
metodos <- list(media = function(tr, h) meanf(tr, h = h), naive = function(tr, h) naive(tr, h = h),
                snaive = function(tr, h) snaive(tr, h = h), deriva = function(tr, h) rwf(tr, h = h, drift = TRUE))
tab <- do.call(rbind, lapply(names(metodos), function(nm) {
  Em <- Pm <- Rm <- NULL
  for (Tt in 72:132) {
    tr <- subset(ap, start = 1, end = Tt)
    real <- as.numeric(ap)[(Tt + 1):(Tt + 12)]
    pr <- as.numeric(metodos[[nm]](tr, 12)$mean)
    Em <- c(Em, real - pr); Rm <- c(Rm, real)
  }
  data.frame(metodo = nm, rmse = sqrt(mean(Em^2)), mae = mean(abs(Em)), mape = mean(100 * abs(Em) / Rm))
}))
print(tab, row.names = FALSE)
cat("orden por RMSE:", tab$metodo[order(tab$rmse)], "\n")
cat("orden por MAE: ", tab$metodo[order(tab$mae)], "\n")
cat("orden por MAPE:", tab$metodo[order(tab$mape)], "\n")
