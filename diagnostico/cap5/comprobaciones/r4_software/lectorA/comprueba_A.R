# comprueba_A.R · lector A, R4 «fuentes» del capítulo 5 (M0, M1 y M2)
# Comprueba ejecutando (R 4.6.0, forecast 9.0.2) lo que el Módulo 1 y el Módulo 2 dicen de R y de
# sus cifras. No escribe nada; la salida va a comprueba_A_r.out. No hay literales de ninguna obra.
# Uso:  cd <raíz del repo> && Rscript diagnostico/cap5/comprobaciones/r4_software/lectorA/comprueba_A.R
suppressMessages(library(forecast))
cat("R:", R.version.string, "· forecast", as.character(packageVersion("forecast")), "\n")
ap <- log(AirPassengers)

cat("\n== A. M1: el ARIMA(0,1,5) del cap. 4, su ACF residual y la búsqueda exhaustiva\n")
f5 <- Arima(ap, order = c(0, 1, 5))
r5 <- Acf(residuals(f5), lag.max = 36, plot = FALSE)$acf[-1]     # rezagos 1..36
banda <- 1.96 / sqrt(length(ap))
cat("rho12, rho24:", round(r5[12], 4), round(r5[24], 4), " · banda 1.96/sqrt(144):", round(banda, 4), "\n")
cat("rezagos 1..36 fuera de banda en los residuales del ARIMA(0,1,5):", which(abs(r5) > banda), "\n")
cat("los múltiplos de 12 hasta 36 que quedan fuera:", intersect(which(abs(r5) > banda), c(12, 24, 36)), "\n")
cat("rezago 36:", round(r5[36], 4), "\n")
mejor <- auto.arima(ap, seasonal = FALSE, stepwise = FALSE, approximation = FALSE)
cat("auto.arima(seasonal = FALSE, stepwise = FALSE, approximation = FALSE):", as.character(mejor), "\n")
cat("   mismos coeficientes que el Arima(0,1,5):", isTRUE(all.equal(unname(coef(mejor)), unname(coef(f5)), tolerance = 1e-3)), "\n")
lb5 <- Box.test(residuals(f5), lag = 24, type = "Ljung-Box", fitdf = 5)
cat("Ljung-Box(24, fitdf = 5) de los residuales del ARIMA(0,1,5): Q =", round(unname(lb5$statistic), 1), " p =", format(lb5$p.value, digits = 3), "\n")

cat("\n== B. M1/M2: el airline sobre log(AirPassengers)\n")
fit <- Arima(ap, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))
cat("coef:", round(coef(fit), 4), " · sigma2:", round(fit$sigma2, 6), " · nobs:", fit$nobs, "\n")
ra <- Acf(residuals(fit), lag.max = 36, plot = FALSE)$acf[-1]
cat("rho12 de los residuales del airline:", round(ra[12], 4), "\n")
cat("Ljung-Box(24, fitdf = 2) p =", round(Box.test(residuals(fit), lag = 24, type = "Ljung-Box", fitdf = 2)$p.value, 3), "\n")
th <- unname(coef(fit)["ma1"]); Th <- unname(coef(fit)["sma1"]); s2 <- fit$sigma2
cat("B13 = th*Th:", round(th * Th, 4), "\n")
cat("gamma0/sigma2 = (1+th^2)(1+Th^2):", round((1 + th^2) * (1 + Th^2), 4), "\n")
cat("gamma0 = sigma2 * ...:", round(s2 * (1 + th^2) * (1 + Th^2), 6), " · var(diff(diff(ap), lag = 12)):", round(var(diff(diff(ap), lag = 12)), 6),
    " · longitud de la serie diferenciada:", length(diff(diff(ap), lag = 12)), "\n")
# rho1 sin dependencia de Theta (convenio de signo del capítulo: MA con signo más)
rho <- function(th, Th) ARMAacf(ma = c(th, rep(0, 10), Th, th * Th), lag.max = 13)
cat("rho1 = th/(1+th^2) con Theta = -0.9, -0.5, 0, 0.5, 0.9 (th = -0.4018):",
    round(sapply(c(-0.9, -0.5, 0, 0.5, 0.9), function(T) unname(rho(th, T)["1"])), 6), " · th/(1+th^2):", round(th / (1 + th^2), 6), "\n")
r <- rho(th, Th)
cat("rho11, rho13, rho1*rho12:", round(unname(r["11"]), 6), round(unname(r["13"]), 6), round(unname(r["1"] * r["12"]), 6), "\n")
cat("ACF del airline distinta de cero solo en 1, 11, 12, 13 (rezagos 1..36):",
    which(abs(ARMAacf(ma = c(th, rep(0, 10), Th, th * Th), lag.max = 36)[-1]) > 1e-12), "\n")

cat("\n== C. M1: rezagos por defecto de acf() y Acf() con n = 144\n")
cat("acf():", length(acf(ap, plot = FALSE)$acf) - 1, " · Acf():", length(Acf(ap, plot = FALSE)$acf) - 1,
    " · floor(10*log10(144)):", floor(10 * log10(144)), "\n")
cat("3m = ", 3 * 12, "\n")

cat("\n== D. M1: la tabla de ACF (cinco series) y la TRM\n")
trm <- ts(read.csv("Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")$trm, start = c(2015, 1), frequency = 12)
tab <- function(x) { a <- Acf(x, lag.max = 36, plot = FALSE)$acf; c(round(a[c(2, 13, 25, 37)], 3), banda = round(1.96 / sqrt(length(x)), 3)) }
cat("log(AirPassengers):", tab(ap), "\n"); cat("USAccDeaths:", tab(USAccDeaths), "\n"); cat("co2:", tab(co2), "\n")
cat("TRM niveles:", tab(trm), "\n"); cat("diff(TRM):", tab(diff(trm)), "\n")
cat("n de la TRM:", length(trm), " · n de diff(TRM):", length(diff(trm)), "\n")
b <- Acf(diff(trm), lag.max = 36, plot = FALSE)$acf
cat("diff(TRM) en 12, 24, 36 (4 decimales):", round(b[c(13, 25, 37)], 4), "\n")
cat("TRM niveles: rho_k para k = 1, 6, 12, 18, 24, 30, 36 (decae despacio, sin escalones):",
    round(Acf(trm, lag.max = 36, plot = FALSE)$acf[c(2, 7, 13, 19, 25, 31, 37)], 3), "\n")
cat("log(AirPassengers): rho_k para k = 1, 6, 12, 18, 24, 30, 36 (escalonada):",
    round(Acf(ap, lag.max = 36, plot = FALSE)$acf[c(2, 7, 13, 19, 25, 31, 37)], 3), "\n")

cat("\n== E. M2: la heladería, AR(1) x SAR(1)_12 con phi = 0.6 y Phi = 0.7\n")
phi <- 0.6; Phi <- 0.7
cat("ruta 1:", phi * 10 + Phi * 20 - phi * Phi * 15, " · ruta 2:", phi * 10 + Phi * (20 - phi * 15), " · sin satélite:", phi * 10 + Phi * 20, "\n")
ar <- c(phi, rep(0, 10), Phi, -phi * Phi)
cat("coeficientes AR en los rezagos 1, 12, 13:", ar[c(1, 12, 13)], " · rezagos con coeficiente distinto de cero:", which(ar != 0), "\n")
a <- ARMAacf(ar = ar, lag.max = 13)
cat("rho1, rho11, rho12, rho13:", round(unname(a[c("1", "11", "12", "13")]), 6), " · rho1*rho12:", round(unname(a["1"] * a["12"]), 6), "\n")
cat("rho13 - rho1*rho12 (sin redondear):", format(unname(a["13"] - a["1"] * a["12"]), digits = 3), "\n")
cat("misma comparación con phi = 0.9, Phi = 0.7:", {
  a9 <- ARMAacf(ar = c(0.9, rep(0, 10), 0.7, -0.9 * 0.7), lag.max = 13); round(c(rho13 = unname(a9["13"]), prod = unname(a9["1"] * a9["12"])), 4) }, "\n")
cat("misma comparación con phi = 0.95, Phi = 0.7:", {
  a9 <- ARMAacf(ar = c(0.95, rep(0, 10), 0.7, -0.95 * 0.7), lag.max = 13); round(c(rho13 = unname(a9["13"]), prod = unname(a9["1"] * a9["12"])), 4) }, "\n")
pol1 <- c(1, -1); pol12 <- c(1, rep(0, 11), -1); prod_ <- numeric(14); for (i in 1:2) for (j in 1:13) prod_[i + j - 1] <- prod_[i + j - 1] + pol1[i] * pol12[j]
cat("coeficientes de (1-B)(1-B^12) en los rezagos 0, 1, 12, 13:", prod_[c(1, 2, 13, 14)], "\n")
cat("   con phi = Phi = 1 los pesos del AR multiplicado son:", c(1, rep(0, 10), 1, -1)[c(1, 12, 13)], "\n")
cat("   ARMAacf con phi = 0.6, Phi = 0.7: rezagos con ACF > 1e-3 hasta 24:", which(abs(ARMAacf(ar = ar, lag.max = 24)[-1]) > 1e-3), "\n")

cat("\n== F. M2: «el regalo» (MA puro) y «el peaje» (AR)\n")
mult_ma <- function(th, Th, m) { # coeficientes del polinomio ya multiplicado, rezagos 1..(q + Q*m)
  q <- length(th); Q <- length(Th)
  A <- c(1, th); B <- c(1, Th)
  out <- numeric(q + Q * m + 1); for (i in 0:q) for (j in 0:Q) out[i + j * m + 1] <- out[i + j * m + 1] + A[i + 1] * B[j + 1]
  out }
gam <- function(w, k) sum(w[1:(length(w) - k)] * w[(1 + k):length(w)])   # sin sigma2
set.seed(11)
cat("Varianza: exacta frente a producto de sumas de cuadrados, q < m (MA(q) regular, MA(Q) estacional, m = 12):\n")
for (cas in list(c(1, 1), c(3, 2), c(5, 1), c(7, 2), c(11, 2))) {
  q <- cas[1]; Q <- cas[2]; th <- runif(q, -0.9, 0.9); Th <- runif(Q, -0.9, 0.9)
  w <- mult_ma(th, Th, 12)
  cat(sprintf("   q = %2d, Q = %d: gamma0 = %.6f · (sum th^2)(sum Th^2) = %.6f · iguales: %s\n", q, Q, gam(w, 0),
              (1 + sum(th^2)) * (1 + sum(Th^2)), isTRUE(all.equal(gam(w, 0), (1 + sum(th^2)) * (1 + sum(Th^2))))))
}
cat("ACF: rho_{i+jm} frente a rho_i^reg * rho_j^est, con 2q < m (q = 3, Q = 2) y con m/2 <= q < m (q = 7, Q = 1):\n")
for (cas in list(c(3, 2), c(5, 1), c(7, 1))) {
  q <- cas[1]; Q <- cas[2]; th <- runif(q, -0.9, 0.9); Th <- runif(Q, -0.9, 0.9)
  w <- mult_ma(th, Th, 12); g0 <- gam(w, 0)
  rreg <- sapply(0:q, function(i) sum(c(1, th)[1:(q + 1 - i)] * c(1, th)[(1 + i):(q + 1)])) ; rreg <- rreg / rreg[1]
  rest <- sapply(0:Q, function(j) sum(c(1, Th)[1:(Q + 1 - j)] * c(1, Th)[(1 + j):(Q + 1)])) ; rest <- rest / rest[1]
  ok <- TRUE; peor <- 0; rez_malo <- NULL
  for (i in 0:q) for (j in 0:Q) { k <- i + j * 12; if (k == 0 || k >= length(w)) next
    d <- abs(gam(w, k) / g0 - rreg[i + 1] * rest[j + 1]); if (d > 1e-10) { ok <- FALSE; rez_malo <- c(rez_malo, k) }; peor <- max(peor, d) }
  cat(sprintf("   q = %d, Q = %d (2q %s m): factoriza todos los rezagos i + jm: %s · rezagos que fallan: %s · peor diferencia %.4f\n",
              q, Q, ifelse(2 * q < 12, "<", ">="), ok, ifelse(is.null(rez_malo), "ninguno", paste(sort(unique(rez_malo)), collapse = ",")), peor))
}
cat("Caso q = 7, m = 12, theta_i = 0.3 para i = 1..7 y Theta_1 = 0.5: rho_5 exacta frente a rho_5^reg * rho_0^est y rho_7, rho_5 (el 5 se alcanza como 5 + 0*12 y como -7 + 1*12):\n")
th <- rep(0.3, 7); Th <- 0.5; w <- mult_ma(th, Th, 12); g0 <- gam(w, 0)
rreg <- sapply(0:7, function(i) sum(c(1, th)[1:(8 - i)] * c(1, th)[(1 + i):8])); rreg <- rreg / rreg[1]
cat("   rho_5 exacta:", round(gam(w, 5) / g0, 4), " · rho_5 solo regular:", round(rreg[6], 4), "\n")
cat("   gamma0 exacta frente a la factorizada (q = 7 < m = 12):", round(gam(w, 0), 6), round((1 + sum(th^2)) * (1 + Th^2), 6), "\n")
# q >= m: theta_12 = 0.5 y Theta = 0.6 (el ejemplo del texto)
ma12 <- c(rep(0, 11), 0.5 + 0.6, rep(0, 11), 0.5 * 0.6)
cat("q >= m (theta_12 = 0.5, Theta_1 = 0.6): exacta", round(1 + sum(ma12^2), 3), " · factorizada", round((1 + 0.5^2) * (1 + 0.6^2), 3), "\n")

cat("\nEl peaje: AR(1) x SAR(1), Phi = 0.7\n")
Phi <- 0.7
for (phi in c(0.6, 0.8, 0.9, 0.95)) {
  psi <- c(1, ARMAtoMA(ar = c(phi, rep(0, 10), Phi, -phi * Phi), lag.max = 20000))
  ex <- sum(psi^2); fa <- 1 / ((1 - phi^2) * (1 - Phi^2))
  cat(sprintf("   phi=%.2f  phi^12=%.3f  exacta=%7.3f  factorizada=%7.3f  error=%6.1f %%  · psi_12 = %.5f · phi^12 + Phi = %.5f\n",
              phi, phi^12, ex, fa, 100 * (fa / ex - 1), psi[13], phi^12 + Phi))
}
cat("¿ψ_12 = φ^12 + Φ para cualquier φ y Φ (muestra de 5 pares)?",
    all(sapply(1:5, function(i) { p <- runif(1, 0, .95); P <- runif(1, 0, .95); ps <- ARMAtoMA(ar = c(p, rep(0, 10), P, -p * P), lag.max = 12); isTRUE(all.equal(ps[12], p^12 + P)) })), "\n")
cat("Sin parte AR (MA puro) el cociente exacta/factorizada vale 1; con parte AR y phi = 0.6 el error es", round(100 * (1 / ((1 - .6^2) * (1 - .7^2)) / sum(c(1, ARMAtoMA(ar = c(.6, rep(0, 10), .7, -.42), lag.max = 20000))^2) - 1), 1), "%\n")

cat("\n== G. M2: comentarios de los bloques de código\n")
g <- arima(ap, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))
cat("sigma2 Arima (forecast):", round(fit$sigma2, 6), " · sigma2 arima (stats):", round(g$sigma2, 6), " · SSR/(n-2), n = 131:", round(sum(residuals(fit)^2) / (fit$nobs - 2), 6),
    " · SSR/n:", round(sum(residuals(fit)^2) / fit$nobs, 6), " · SSR/(n - 3):", round(sum(residuals(fit)^2) / (fit$nobs - 3), 6), "\n")
cat("sum(residuals^2) con los 144 residuales:", round(sum(residuals(fit)^2), 6), " · los dos primeros periodos de arranque casi nulos: |res[1:12]| máx:", round(max(abs(residuals(fit)[1:12])), 4), "\n")
cat("nobs de Arima:", fit$nobs, " · de arima:", g$nobs, "\n")
cat("periodo por defecto de arima(): frequency(AirPassengers) =", frequency(AirPassengers), " · arima(order = c(0,1,1), seasonal = c(0,1,1)) sin periodo da los mismos coeficientes:",
    isTRUE(all.equal(unname(coef(arima(ap, order = c(0, 1, 1), seasonal = c(0, 1, 1)))), unname(coef(g)), tolerance = 1e-6)), "\n")
aplano <- as.numeric(ap)   # sin frecuencia: ts con frequency 1
gx <- tryCatch(arima(ts(aplano), order = c(0, 1, 1), seasonal = c(0, 1, 1)), error = function(e) conditionMessage(e))
cat("   con una serie sin frecuencia el periodo por defecto es 1, y el modelo 'estacional' no es el airline: coef =", if (is.character(gx)) gx else round(coef(gx), 4), "\n")
# fixed=
fijos <- c(NA, rep(0, 10), NA, NA)
f13 <- arima(diff(diff(ap), lag = 12), order = c(0, 0, 13), include.mean = FALSE, fixed = fijos, transform.pars = FALSE, method = "CSS")
cat("MA(13) con fixed=: coeficientes totales", length(coef(f13)), " · libres", sum(is.na(fijos)), "(theta1, theta12, theta13) · valores:", round(coef(f13)[c(1, 12, 13)], 4), "\n")
cat("   el multiplicativo tiene 2 libres y el rezago 13 vale", round(unname(coef(fit)["ma1"] * coef(fit)["sma1"]), 4), "\n")
