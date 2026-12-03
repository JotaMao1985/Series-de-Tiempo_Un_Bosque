# Lector D (R4, cap. 6) · Modulo 8: lo que hace forecast::dm.test (9.0.2, R 4.6.0) que su ayuda
# no dice, y las cifras de DM del capitulo. Todo sobre los errores de tsCV (initial = 71,
# solo origenes con los 12 horizontes), como el bloque R del M8.
suppressMessages(library(forecast))
cat("R:", R.version.string, "| forecast", as.character(packageVersion("forecast")), "\n\n")
completos <- function(e) e[which(rowSums(!is.na(e)) == ncol(e)), ]
f_sarima <- function(y, h) forecast(Arima(y, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = h)
f_snaive <- function(y, h) snaive(y, h = h)
f_ets    <- function(y, h) { fc <- forecast(ets(log(y)), h = h); fc$mean <- exp(fc$mean); fc }
e_sar <- completos(tsCV(AirPassengers, f_sarima, h = 12, initial = 71))
e_sna <- completos(tsCV(AirPassengers, f_snaive, h = 12, initial = 71))
e_ets <- completos(tsCV(AirPassengers, f_ets,    h = 12, initial = 71))
saveRDS(list(sar = e_sar, sna = e_sna, ets = e_ets), "d_errores_tscv.rds")
cat("RMSE global sarima, snaive, ets:", round(c(sqrt(mean(e_sar^2)), sqrt(mean(e_sna^2)), sqrt(mean(e_ets^2))), 4), "\n\n")

con_avisos <- function(expr) {
  av <- character(0)
  r <- withCallingHandlers(try(expr, silent = TRUE),
         warning = function(w) { av <<- c(av, conditionMessage(w)); invokeRestart("muffleWarning") })
  list(r = r, avisos = av)
}

cat("== [m8-05..m8-08, m8-10] cifras del capitulo y signo ==\n")
for (h in c(1, 6, 12)) {
  z <- con_avisos(dm.test(e_sar[, h], e_sna[, h], alternative = "two.sided", h = h, power = 2))
  cat(sprintf("sarima vs snaive h = %2d  DM = %9.4f  p = %.4f  avisos: %d\n", h,
              z$r$statistic, z$r$p.value, length(z$avisos)))
}
for (v in c("acf", "bartlett")) {
  z <- con_avisos(dm.test(e_sar[, 12], e_ets[, 12], alternative = "two.sided", h = 12, power = 2, varestimator = v))
  cat(sprintf("sarima vs ets h = 12 %-8s DM = %.4f  p = %.4f  avisos: %d\n", v,
              z$r$statistic, z$r$p.value, length(z$avisos)))
}
cat("RMSE a h = 12: sarima", round(sqrt(mean(e_sar[, 12]^2)), 4), "| ets", round(sqrt(mean(e_ets[, 12]^2)), 4),
    "| (DM > 0: el metodo 1 tiene MAYOR perdida)\n")
cat("RMSE global sarima 18.9154 frente a ets 23.1706:", round(sqrt(mean(e_sar^2)), 4), round(sqrt(mean(e_ets^2)), 4), "\n")

cat("\n-- signo: con e1 pequeno y e2 grande, DM < 0 y la alternativa 'less' tiene p pequeno --\n")
set.seed(1); e1 <- rnorm(60, 0, 1); e2 <- rnorm(60, 0, 3)
r <- dm.test(e1, e2, h = 1); cat("DM =", round(r$statistic, 4), "(negativo: metodo 1 mas exacto)\n")
cat("alternative = less    p =", round(dm.test(e1, e2, alternative = "less", h = 1)$p.value, 6), "\n")
cat("alternative = greater p =", round(dm.test(e1, e2, alternative = "greater", h = 1)$p.value, 6), "\n")
r2 <- dm.test(e2, e1, h = 1); cat("intercambiados: DM =", round(r2$statistic, 4), "(positivo: el metodo 1 es ahora el peor)\n")

cat("\n== [m8-07] el estimador de la varianza: autocovarianzas hasta el rezago h - 1 ==\n")
dm_manual <- function(e1, e2, h, power = 2, bartlett = FALSE) {
  d <- abs(e1)^power - abs(e2)^power; n <- length(d); dbar <- mean(d)
  g <- sapply(0:(h - 1), function(k) sum((d[1:(n - k)] - dbar) * (d[(1 + k):n] - dbar)) / n)
  w <- if (bartlett) c(1, 2 * (1 - seq_len(h - 1) / h)) else c(1, rep(2, h - 1))
  V <- sum(w * g) / n
  list(V = V, dm = dbar / sqrt(V) * sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n), n = n)
}
for (h in c(1, 6, 12)) for (b in c(FALSE, TRUE)) {
  m <- dm_manual(e_sar[, h], e_ets[, h], h, bartlett = b)
  r <- dm.test(e_sar[, h], e_ets[, h], h = h, varestimator = if (b) "bartlett" else "acf")
  cat(sprintf("h = %2d %-8s manual DM = %9.4f (V = %9.4f) | dm.test DM = %9.4f | dif = %.2e\n", h,
              if (b) "bartlett" else "acf", m$dm, m$V, r$statistic, abs(m$dm - r$statistic)))
}
cat("rezagos usados a h = 12: autocovarianzas 0..11 (", 12 - 1, "rezagos), n =", nrow(e_sar), "\n")

cat("\n== [m8-12, m7-20] varianza negativa con h > 1: aviso y recalculo con h = 1 ==\n")
# Se busca (semillas 1..400) una muestra simulada con 61 errores a h = 12 cuya varianza 'acf' sea negativa
hallado <- NULL
for (s in 1:400) {
  set.seed(s); n <- 61
  e1 <- as.numeric(arima.sim(list(ma = rep(-0.9, 11)), n)) * 3; e2 <- rnorm(n, 0, 4)
  m <- dm_manual(e1, e2, 12)
  if (m$V <= 0) { hallado <- s; break }
}
cat("semilla con varianza acf <= 0 a h = 12:", hallado, "\n")
set.seed(hallado); n <- 61
e1 <- as.numeric(arima.sim(list(ma = rep(-0.9, 11)), n)) * 3; e2 <- rnorm(n, 0, 4)
mb <- dm_manual(e1, e2, 12, bartlett = TRUE)
cat("varianza acf (rectangular) =", signif(dm_manual(e1, e2, 12)$V, 5), "| varianza bartlett =", signif(mb$V, 5), "\n")
z12 <- con_avisos(dm.test(e1, e2, h = 12))
z1  <- dm.test(e1, e2, h = 1)
cat("dm.test(h = 12, acf): avisos =", length(z12$avisos), "\n  mensaje:", z12$avisos, "\n")
cat("  su estadistico y p:", round(z12$r$statistic, 4), round(z12$r$p.value, 4),
    "| los de dm.test(h = 1):", round(z1$statistic, 4), round(z1$p.value, 4),
    "| parametro devuelto (h, power):", z12$r$parameter, "\n")
zb <- con_avisos(dm.test(e1, e2, h = 12, varestimator = "bartlett"))
cat("dm.test(h = 12, bartlett): avisos =", length(zb$avisos), "| DM =", round(zb$r$statistic, 4),
    "| p =", round(zb$r$p.value, 4), "| parametro:", zb$r$parameter, "\n")

cat("\n== [m8-13] Bartlett: nunca negativa en 2000 muestras; nula (y aviso) si d es cero en todo origen ==\n")
minb <- Inf
for (s in 1:2000) { set.seed(s); n <- 61
  e1 <- as.numeric(arima.sim(list(ma = rep(-0.9, 11)), n)) * 3; e2 <- rnorm(n, 0, 4)
  minb <- min(minb, dm_manual(e1, e2, 12, bartlett = TRUE)$V) }
cat("minimo de la varianza bartlett en 2000 simulaciones a h = 12:", signif(minb, 4), "\n")
cat("minimo de la varianza acf: ver arriba (negativa en la semilla", hallado, ")\n")
set.seed(3); e <- rnorm(40)
zc <- con_avisos(dm.test(e, e, h = 12, varestimator = "bartlett"))
cat("e1 = e2 (d = 0), bartlett, h = 12: varianza =", dm_manual(e, e, 12, bartlett = TRUE)$V,
    "| avisos:", zc$avisos, "| resultado:", if (inherits(zc$r, "try-error")) trimws(conditionMessage(attr(zc$r, "condition"))) else "sin error", "\n")
zd <- con_avisos(dm.test(e, e, h = 12))
cat("e1 = e2, acf, h = 12: avisos:", zd$avisos, "| resultado:", if (inherits(zd$r, "try-error")) trimws(conditionMessage(attr(zd$r, "condition"))) else "sin error", "\n")
