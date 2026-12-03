# Lector C · R4 del capítulo 6 · Módulo 5 (MASE). R 4.6.0, forecast 9.0.2.
# Comprueba ejecutando lo que la prosa del M5 dice y que ninguna fuente leída dice por sí sola.
# No escribe nada en el repo. Uso:  Rscript c_m5.R > c_m5.out
suppressMessages(library(forecast))
cat(R.version.string, "· forecast", as.character(packageVersion("forecast")), "\n\n")

ap <- AirPassengers
tr <- window(ap, end = c(1958, 12)); te <- window(ap, start = c(1959, 1))
fc <- snaive(tr, h = 24)
Qf <- function(y, m) mean(abs(diff(as.numeric(y), lag = m)))

cat("[m5-07/61] Q (m = 12) del entrenamiento que crece: 72, 120 y 132 primeros meses\n")
cat(sprintf("  n = 72: %.2f · n = 120: %.2f · n = 132: %.2f\n\n",
            Qf(window(ap, end = c(1954, 12)), 12), Qf(tr, 12), Qf(window(ap, end = c(1959, 12)), 12)))
cat("  (los 132 primeros meses terminan en 1959-12; los 120, en 1958-12; los 72, en 1954-12)\n\n")

cat("[m5-60/06] Q es el MAE del naive estacional a un paso DENTRO del entrenamiento\n")
ajus <- as.numeric(fitted(snaive(tr)))              # valores ajustados = pronósticos a un paso
y <- as.numeric(tr)
cat("  valores ajustados del snaive == y_{t-12} (t = 13..120):", isTRUE(all.equal(ajus[13:120], y[1:108])), "\n")
cat(sprintf("  MAE de los residuos del snaive (t = 13..120) = %.4f ; Q = %.4f\n", mean(abs(y[13:120] - ajus[13:120])), Qf(tr, 12)))
cat("  con h <= 12 el snaive pronostica y_{T+h-12} (k = 0):",
    isTRUE(all.equal(as.numeric(snaive(tr, h = 12)$mean), y[109:120])), "\n")
cat("  con h = 13..24 repite el último año otra vez (k = 1):",
    isTRUE(all.equal(as.numeric(snaive(tr, h = 24)$mean)[13:24], y[109:120])), "\n\n")

cat("[m5-02] Q vale cero solo si el entrenamiento se repite exactamente cada m periodos\n")
per <- ts(rep(c(1, 5, 3, 2, 8, 4, 6, 9, 2, 7, 3, 5), 6), frequency = 12)
cat(sprintf("  serie exactamente periódica (m = 12): Q = %.6f\n", Qf(per, 12)))
cat(sprintf("  constante: Q = %.6f\n", Qf(ts(rep(3, 72), frequency = 12), 12)))
set.seed(1); per2 <- per + rnorm(72, sd = 1e-3)
cat(sprintf("  casi periódica (ruido de sd 0.001): Q = %.6f  (pequeña, no cero)\n\n", Qf(per2, 12)))

cat("[m5-65/66] El MASE del naive estacional sobre 1959-1960, partido por años, y en los 61 orígenes\n")
Q <- Qf(tr, 12); e <- as.numeric(te) - as.numeric(fc$mean)
cat(sprintf("  Q = %.4f · MAE = %.4f · MASE = %.4f\n", Q, mean(abs(e)), mean(abs(e)) / Q))
cat(sprintf("  h1a12 = %.4f · h13a24 = %.4f · (h1a12 - 1) = %.1f %%\n", mean(abs(e[1:12])) / Q, mean(abs(e[13:24])) / Q, 100 * (mean(abs(e[1:12])) / Q - 1)))
e_sn <- tsCV(ap, function(y, h) snaive(y, h = h), h = 12, initial = 71)
e_sn <- e_sn[which(rowSums(!is.na(e_sn)) == 12), ]
Q72 <- Qf(window(ap, end = c(1954, 12)), 12)
cat(sprintf("  orígenes completos: %d · MASE de h = 1 a 12 entre %.3f y %.3f\n", nrow(e_sn), min(colMeans(abs(e_sn)) / Q72), max(colMeans(abs(e_sn)) / Q72)))
cat("  MASE por horizonte: ", paste(round(colMeans(abs(e_sn)) / Q72, 3), collapse = " "), "\n\n")

cat("[m5-10/11] La trampa de accuracy(): frequency(x) decide la escala\n")
cod <- deparse(getAnywhere("accuracy.forecast")$objs[[1]])
cat(paste(grep("frequency\\(x\\)", cod, value = TRUE), collapse = "\n"), "\n")
avisos <- character()
a_ts <- withCallingHandlers(accuracy(fc, te), warning = function(w) { avisos <<- c(avisos, conditionMessage(w)); invokeRestart("muffleWarning") },
                            message = function(m) { avisos <<- c(avisos, conditionMessage(m)); invokeRestart("muffleMessage") })
a_nu <- withCallingHandlers(accuracy(fc, as.numeric(te)), warning = function(w) { avisos <<- c(avisos, conditionMessage(w)); invokeRestart("muffleWarning") },
                            message = function(m) { avisos <<- c(avisos, conditionMessage(m)); invokeRestart("muffleMessage") })
cat(sprintf("  MASE con ts = %.4f · con as.numeric = %.4f · diferencia = %.1f %%\n", a_ts["Test set", "MASE"], a_nu["Test set", "MASE"],
            100 * (a_nu["Test set", "MASE"] / a_ts["Test set", "MASE"] - 1)))
cat("  avisos o mensajes emitidos por las dos llamadas:", length(avisos), "\n")
cat(sprintf("  frequency(te) = %d · frequency(as.numeric(te)) = %d\n", frequency(te), frequency(as.numeric(te))))
cat(sprintf("  Q seasonal = %.4f · Q simple (lag 1) = %.4f\n", Q, Qf(tr, 1)))
cat(sprintf("  d = 1, D = 0 sobre el ts: %.4f ; d = 0, D = 1 sobre el vector: %.4f\n",
            accuracy(fc, te, d = 1, D = 0)["Test set", "MASE"], accuracy(fc, as.numeric(te), d = 0, D = 1)["Test set", "MASE"]))

cat("\n[m5-64] Sin d ni D, una serie mensual SIN estación recibe la escala del naive estacional\n")
trm <- read.csv("Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")
z <- ts(trm$trm, start = c(2015, 1), frequency = 12)
ztr <- window(z, end = c(2024, 12)); zte <- window(z, start = c(2025, 1))
zf <- naive(ztr, h = length(zte))
cat(sprintf("  TRM mensual, naive a h = %d. Q (lag 12) = %.4f · Q (lag 1) = %.4f\n", length(zte), Qf(ztr, 12), Qf(ztr, 1)))
ez <- as.numeric(zte) - as.numeric(zf$mean)
cat(sprintf("  MASE a mano con lag 12 = %.4f · con lag 1 = %.4f\n", mean(abs(ez)) / Qf(ztr, 12), mean(abs(ez)) / Qf(ztr, 1)))
cat(sprintf("  accuracy() por defecto = %.4f · con d = 1, D = 0 = %.4f\n", accuracy(zf, zte)["Test set", "MASE"], accuracy(zf, zte, d = 1, D = 0)["Test set", "MASE"]))

cat("\n[m5-08/09] Un cambio de unidades (x1000): qué se mueve\n")
smape <- function(r, p) 200 * mean(abs(r - p) / (abs(r) + abs(p)))
rmsse <- function(r, p, ent, m) sqrt(mean((r - p)^2)) / sqrt(mean(diff(ent, lag = m)^2))
a <- accuracy(fc, te)["Test set", c("RMSE", "MAE", "MAPE", "MASE")]
fk <- snaive(tr * 1000, h = 24); b <- accuracy(fk, te * 1000)["Test set", c("RMSE", "MAE", "MAPE", "MASE")]
cat("  cociente (x1000 / original):", paste(names(a), round(b / a, 4), collapse = " · "), "\n")
r0 <- as.numeric(te); p0 <- as.numeric(fc$mean); en <- as.numeric(tr)
cat(sprintf("  sMAPE: %.4f -> %.4f (cociente %.4f) · RMSSE: %.4f -> %.4f (cociente %.4f)\n",
            smape(r0, p0), smape(r0 * 1000, p0 * 1000), smape(r0 * 1000, p0 * 1000) / smape(r0, p0),
            rmsse(r0, p0, en, 12), rmsse(r0 * 1000, p0 * 1000, en * 1000, 12), rmsse(r0 * 1000, p0 * 1000, en * 1000, 12) / rmsse(r0, p0, en, 12)))

cat("\n[m5-12/14] Qué mira cada métrica cuando el error crece más que linealmente (un solo error grande)\n")
e1 <- rep(1, 12); e2 <- c(rep(0, 11), 12)       # mismo MAE (1) y reparto muy distinto
cat(sprintf("  e1: MAE = %.3f RMSE = %.3f · e2: MAE = %.3f RMSE = %.3f\n", mean(abs(e1)), sqrt(mean(e1^2)), mean(abs(e2)), sqrt(mean(e2^2))))
