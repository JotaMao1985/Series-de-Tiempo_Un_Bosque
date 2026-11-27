# Verificador A · R4 cap. 5 (M1-M7): repite, con guion propio, las cifras de
# las entradas `propia` y las de R dentro de las citables. No llama a
# genera_cap5.R ni a los guiones de los lectores.
# Rscript diagnostico/cap5/comprobaciones/v4A_software.R > .../v4A_software.out
suppressPackageStartupMessages({library(forecast); library(tseries)})
cat(R.version.string, "| forecast", as.character(packageVersion("forecast")),
    "| tseries", as.character(packageVersion("tseries")), "\n")
sec <- function(t) cat("\n========", t, "========\n")
r4 <- function(x, d = 4) round(x, d)
ap  <- log(AirPassengers); uad <- USAccDeaths
RAIZ <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), "../../.."))
trm <- ts(read.csv(file.path(RAIZ, "Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv"))$trm,
          start = c(2015, 1), frequency = 12)
air <- function(y, D = 1, ...) Arima(y, order = c(0, 1, 1), seasonal = list(order = c(0, D, 1), period = 12), ...)
acfk <- function(x, k) { a <- acf(x, lag.max = max(k), plot = FALSE)$acf; a[k + 1] }

sec("M1 · c5-m1-01: ARIMA no estacional exhaustivo")
a5 <- auto.arima(ap, seasonal = FALSE, stepwise = FALSE, approximation = FALSE)
print(a5$arma); f5 <- Arima(ap, order = c(0, 1, 5))
cat("coef iguales:", isTRUE(all.equal(unname(coef(a5)), unname(coef(f5)), tolerance = 1e-6)), "\n")
r5 <- acfk(residuals(f5), 1:36)
cat("rho12, rho24, rho36:", r4(r5[c(12, 24, 36)]), "\n")
b <- 1.96 / sqrt(length(residuals(f5)))
cat("banda", r4(b), "| rezagos fuera:", which(abs(r5) > b), "\n")
cat("mayor |r| fuera de multiplos de 12:", which.max(abs(r5[-c(12, 24, 36)])), "\n")
lb5 <- Box.test(residuals(f5), lag = 24, type = "Ljung-Box", fitdf = 5)
cat("Q(24) =", round(lb5$statistic, 1), " p =", signif(lb5$p.value, 3), "\n")
a5b <- auto.arima(ap, seasonal = FALSE, stepwise = FALSE, approximation = FALSE,
                  max.p = 5, max.q = 5, max.order = 10)
f313 <- Arima(ap, order = c(3, 1, 3)); cat("Arima(3,1,3): AICc", r4(f313$aicc, 2), " rho12 resid", r4(acfk(residuals(f313), 12)), " rho24", r4(acfk(residuals(f313), 24)), "\n")
cat("auto.arima con tope ampliado: drift?", "drift" %in% names(coef(a5b)), "\n")
cat("Sin el tope p+q<=5 (max.order = 10):", a5b$arma[c(1, 6, 2)], " AICc", r4(a5b$aicc, 2),
    "frente a", r4(f5$aicc, 2), "\n")

sec("M1 · c5-m1-02 / M6 / M7: airline")
fit <- air(ap)
print(r4(coef(fit))); print(r4(sqrt(diag(fit$var.coef))))
cat("sigma2", round(fit$sigma2, 6), " nobs", nobs(fit), " length(resid)", length(residuals(fit)), "\n")
ra <- acfk(residuals(fit), 1:36)
cat("resid rho12, rho24:", r4(ra[c(12, 24)]), "| rho3, rho9, rho23:", round(ra[c(3, 9, 23)], 3), "\n")
for (L in c(10, 20, 24, 36)) cat("LB(", L, ") p =", r4(Box.test(residuals(fit), lag = L, type = "Ljung-Box", fitdf = 2)$p.value), "\n")
cat("LB(24) sin los 13 de arranque p =", r4(Box.test(residuals(fit)[-(1:13)], lag = 24, type = "Ljung-Box", fitdf = 2)$p.value), "\n")
cat("Shapiro p =", r4(shapiro.test(residuals(fit))$p.value), "\n")
cat("t:", round(coef(fit) / sqrt(diag(fit$var.coef)), 2), " distancia de Theta a -1 en e.e.:",
    r4((coef(fit)[2] + 1) / sqrt(fit$var.coef[2, 2]), 2), "\n")
cat("T/5 con 144 y con 131:", 144 / 5, 131 / 5, "\n")

sec("M1 · c5-m1-09: rezagos por defecto")
cat("acf():", length(acf(ap, plot = FALSE)$lag) - 1, " Acf():", length(Acf(ap, plot = FALSE)$lag) - 1,
    " 10*log10(144) =", r4(10 * log10(144), 2), "\n")

sec("M1 · tabla y c5-m1-12 / -50: ACF en 1, 12, 24, 36 y fuerza estacional (STL)")
fuerza <- function(x) { s <- stl(x, s.window = "periodic", robust = TRUE)$time.series
  max(0, 1 - var(s[, "remainder"]) / var(s[, "remainder"] + s[, "seasonal"])) }
fuerza_mstl <- function(x) { s <- mstl(x); max(0, 1 - var(s[, "Remainder"]) / var(s[, "Remainder"] + s[, "Seasonal12"])) }
for (nm in c("ap", "uad", "co2", "trm", "dtrm")) {
  x <- switch(nm, ap = ap, uad = uad, co2 = co2, trm = trm, dtrm = diff(trm))
  cat(sprintf("%-5s n=%3d  r1,12,24,36 = %s  banda %.3f  fuerza(mstl) %.3f\n", nm, length(x),
              paste(round(acfk(x, c(1, 12, 24, 36)), 3), collapse = " "), 1.96 / sqrt(length(x)), fuerza_mstl(x)))
}
cat("TRM rezagos 1, 6, 12, 18, 24, 30, 36:", round(acfk(trm, c(1, 6, 12, 18, 24, 30, 36)), 3), "\n")
cat("diff(TRM) rho12, 24, 36:", r4(acfk(diff(trm), c(12, 24, 36))), "\n")

sec("M2 · c5-m2-06 / M4: ACF teóricas")
expande <- function(phi = numeric(0), Phi = 0, theta = numeric(0), Theta = 0, m = 12) {
  pe <- function(c0) { v <- numeric(m + 1); v[1] <- 1; v[m + 1] <- c0; v }
  ar <- -convolve(c(1, -phi), rev(pe(-Phi)), type = "open")[-1]
  ma <-  convolve(c(1, theta), rev(pe(Theta)), type = "open")[-1]
  tr <- function(v) { nz <- which(abs(v) > 1e-12); if (!length(nz)) numeric(0) else v[seq_len(max(nz))] }
  list(ar = tr(ar), ma = tr(ma)) }
acft <- function(..., L = 36) { e <- expande(...); ARMAacf(ar = e$ar, ma = e$ma, lag.max = L)[-1] }
r <- acft(phi = 0.6, Phi = 0.7)
cat("AR(1)xSAR(1) .6/.7: r1, r11, r12, r13, r24 =", round(r[c(1, 11, 12, 13, 24)], 7), " r1*r12 =", round(r[1] * r[12], 7), "\n")
cat("coeficientes AR expandidos (no nulos):", which(abs(expande(phi = .6, Phi = .7)$ar) > 1e-12), "->",
    round(expande(phi = .6, Phi = .7)$ar[c(1, 12, 13)], 4), "\n")
r9 <- acft(phi = 0.9, Phi = 0.7); cat("phi=.9: r13 =", r4(r9[13]), " r1*r12 =", r4(r9[1] * r9[12]), "\n")
cat("SAR(1) .7: r12, r24, r36 =", round(acft(Phi = .7)[c(12, 24, 36)], 3), " max|r| fuera de 12k:", max(abs(acft(Phi = .7)[-c(12, 24, 36)])), "\n")
cat("SMA(1) -.6: r12 =", r4(acft(Theta = -.6)[12]), " max|r| resto:", max(abs(acft(Theta = -.6)[-12])), "\n")
ra_t <- acft(theta = -0.4018, Theta = -0.5569)
cat("airline teórica: r1, r11, r12, r13 =", round(ra_t[c(1, 11, 12, 13)], 5), " r1*r12 =", round(ra_t[1] * ra_t[12], 5), "\n")
cat("  r11 - r13 =", ra_t[11] - ra_t[13], "| r11 - r1*r12 =", ra_t[11] - ra_t[1] * ra_t[12],
    "| identical(r11, r13):", identical(ra_t[11], ra_t[13]), "\n")
cat("  max|r| fuera de 1, 11, 12, 13 (hasta 36):", max(abs(ra_t[-c(1, 11, 12, 13)])), "\n")
# Con el producto por bucle del bloque de R del Módulo 4 (sin FFT):
mult <- function(a, b) { r <- numeric(length(a) + length(b) - 1)
  for (i in seq_along(a)) for (j in seq_along(b)) r[i+j-1] <- r[i+j-1] + a[i]*b[j]; r }
pe <- function(c0) { v <- numeric(13); v[1] <- 1; v[13] <- c0; v }
rb <- unname(ARMAacf(ma = mult(c(1, -0.4018), pe(-0.5569))[-1], lag.max = 13)[-1])
cat("  bucle: r11 - r13 =", rb[11] - rb[13], " r11 - r1*r12 =", rb[11] - rb[1] * rb[12], "\n")
rs <- acft(phi = 0.5, Theta = -0.7)
cat("AR(1)xSMA(1) .5/-.7: r1, r11, r12, r13, r24 =", round(rs[c(1, 11, 12, 13, 24)], 4), " r1*r12 =", r4(rs[1] * rs[12]), "\n")
cat("rho1 airline con varios Theta:", sapply(c(-.9, -.5, 0, .5, .9), function(T) round(acft(theta = -0.4018, Theta = T)[1], 6)),
    " theta/(1+theta^2) =", round(-0.4018 / (1 + 0.4018^2), 6), "\n")

sec("M2 · c5-m2-20 / -54: el peaje de la parte AR regular")
psiw <- function(ar = numeric(0), ma = numeric(0), n = 20000) c(1, ARMAtoMA(ar = ar, ma = ma, lag.max = n))
for (ph in c(0.6, 0.8, 0.9, 0.95)) {
  e <- expande(phi = ph, Phi = 0.7); p <- psiw(e$ar)
  ex <- sum(p^2); fa <- 1 / ((1 - ph^2) * (1 - 0.49))
  cat(sprintf("phi=%.2f  phi^12=%.3f  psi12=%.5f (phi^12+Phi=%.5f)  exacta=%.3f  factorizada=%.3f  error=%.1f%%\n",
              ph, ph^12, p[13], ph^12 + 0.7, ex, fa, 100 * (fa / ex - 1)))
}
e <- expande(Phi = 0.7, theta = 0.5); p <- psiw(e$ar, e$ma)
cat("SAR(1) x MA(1) (sin AR regular): exacta", r4(sum(p^2), 6), " factorizada", r4((1 + .25) / (1 - .49), 6), "\n")
rr <- acft(Phi = 0.7, theta = 0.5); cat("  r13 - r1*r12 =", rr[13] - rr[1] * rr[12], "  r25 - r1*r24 =", rr[25] - rr[1] * rr[24], "\n")

sec("M2 · c5-m2-18 / -52: MA x SMA")
g0 <- function(ma) 1 + sum(ma^2)
th12 <- c(rep(0, 11), 0.5); e <- expande(theta = th12, Theta = 0.6)
cat("theta12=.5, Theta=.6: exacta", g0(e$ma), " factorizada", g0(th12) * g0(0.6), "\n")
set.seed(20261124)
for (q in c(3, 5, 7)) {
  th <- runif(q, -0.6, 0.6); e <- expande(theta = th, Theta = 0.5)
  rr <- ARMAacf(ma = e$ma, lag.max = 40)[-1]; rreg <- c(ARMAacf(ma = th, lag.max = 40)[-1])
  rest <- 0.5 / 1.25
  bad <- which(abs(rr[1:q] - rreg[1:q]) > 1e-12)
  cat(sprintf("q=%d: var exacta %.6f factorizada %.6f | rezagos 1..q donde rho != rho_reg: %s | rho12 = rho_est? %s\n",
      q, g0(e$ma), g0(th) * 1.25, paste(bad, collapse = ","), isTRUE(all.equal(unname(rr[12]), rest))))
}
th7 <- rep(0.3, 7); e <- expande(theta = th7, Theta = 0.5); rr <- ARMAacf(ma = e$ma, lag.max = 13)[-1]
cat("q=7, theta=0.3, Theta=0.5: rho5 exacto", r4(rr[5]), " regular", r4(ARMAacf(ma = th7, lag.max = 7)[6]), "\n")

sec("M2 · c5-m2-19: gamma0 del airline")
k <- (1 + 0.4018^2) * (1 + 0.5569^2); w <- diff(diff(ap), lag = 12)
cat("(1+th^2)(1+TH^2) =", r4(k), " * sigma2 =", round(k * fit$sigma2, 6), " var muestral =", round(var(w), 6), " n =", length(w), "\n")

sec("M3: raíces, tienda, tabla de las cuatro combinaciones")
z <- polyroot(c(1, rep(0, 11), -1)); cat("|raices 1-B^12|:", unique(round(Mod(z), 10)), " distintas:", length(unique(round(z, 8))), "\n")
cat("(1-B)^12 raíces:", unique(round(Mod(polyroot(choose(12, 0:12) * (-1)^(0:12))), 3)), " args de 1-B^12 / (2pi/12):", sort(round((Arg(z) %% (2*pi)) / (2*pi/12), 6)), "\n")
cat("(1-B)(1+...+B^11) = 1-B^12:", all.equal(convolve(c(1, -1), rev(rep(1, 12)), type = "open"), c(1, rep(0, 11), -1)), "\n")
t <- 1:48; patron <- c(-6, -8, -4, -2, 0, 4, 6, 4, 0, -2, 2, 6)   # el del bloque de Python del módulo
mes <- (t - 1) %% 12 + 1; y <- ts(100 + (t - 1) + patron[mes], start = c(2022, 1), frequency = 12)
cat("suma del patrón", sum(patron), "| diff(y,12) único:", unique(diff(y, lag = 12)), "| diff(y) en 2023:", window(diff(y), start = c(2023, 1), end = c(2023, 12)), "\n")
tend2 <- ifelse(t <= 24, t - 1, 23 + 3 * (t - 24)); y2 <- ts(100 + tend2 + patron[mes], start = c(2022, 1), frequency = 12)
cat("acelera: diff12 en 2024:", window(diff(y2, lag = 12), start = c(2024, 1), end = c(2024, 12)), "| ddiff por año:", tapply(diff(diff(y2, lag = 12)), floor(time(diff(diff(y2, lag = 12)))), unique), "| mar24:", window(y2, start=c(2024,3), end=c(2024,3)), window(y2, start=c(2024,2), end=c(2024,2)), window(y2, start=c(2023,3), end=c(2023,3)), window(y2, start=c(2023,2), end=c(2023,2)), "\n")
cat("patrón de diferencias periodo 12 puro:", max(abs(diff(ts(rep(patron, 4), frequency = 12), lag = 12))), "\n")
for (dd in list(c(0, 0), c(1, 0), c(0, 1), c(1, 1))) {
  x <- ap; if (dd[2]) x <- diff(x, lag = 12); if (dd[1]) x <- diff(x)
  cat(sprintf("d=%d D=%d n=%3d var=%.6f r1=%.4f r12=%.4f\n", dd[1], dd[2], length(x), var(x), acfk(x, 1), acfk(x, 12)))
}
cat("cocientes var:", round(var(ap) / var(diff(ap)), 2), round(var(ap) / var(diff(ap, lag = 12)), 2),
    " 2(1-r1):", r4(2 * (1 - acfk(ap, 1))), " var(dy)/var(y):", r4(var(diff(ap)) / var(ap)), "\n")
cat("media de diff(ap,12) por año:", round(tapply(diff(ap, lag = 12), floor(time(diff(ap, lag = 12))), mean), 3), "\n")
cat("max|ddiff orden|: ap", max(abs(diff(diff(ap, lag = 12)) - diff(diff(ap), lag = 12))),
    " uad", max(abs(diff(diff(uad, lag = 12)) - diff(diff(uad), lag = 12))), "\n")
cat("uad: ndiffs", ndiffs(uad), " nsdiffs", nsdiffs(uad), " ndiffs(diff12)", ndiffs(diff(uad, lag = 12)), "\n")
for (D in 0:2) { f <- air(ap, D = D); se <- sqrt(f$var.coef[2, 2])
  cat(sprintf("D=%d nobs=%d Theta=%.4f se=%.4f dist=%.2f |Theta|^(1/12)=%.4f\n", D, nobs(f), coef(f)[2], se, (coef(f)[2] + 1) / se, abs(coef(f)[2])^(1/12))) }
cat("lynx: var(log)", r4(var(log(lynx)), 3), " var(diff)", r4(var(diff(log(lynx))), 3),
    " reducción", round(100 * (1 - var(diff(log(lynx))) / var(log(lynx))), 1), "%  ndiffs", ndiffs(log(lynx)), "\n")
cat("nsdiffs seas:", nsdiffs(ap), nsdiffs(uad), " ocsb:", nsdiffs(ap, test = "ocsb"), nsdiffs(uad, test = "ocsb"), "\n")
cat("formals(nsdiffs)$test:", deparse(formals(nsdiffs)$test), " max.D:", formals(nsdiffs)$max.D, "\n")
cat("seas.heuristic usa mstl:", any(grepl("mstl", deparse(forecast:::seas.heuristic))), "\n")
cat("cuerpo de seas.heuristic:\n"); print(forecast:::seas.heuristic)

sec("M3 · c5-m3-57: Theta verdadero -0.9, D = 1 bien puesta, n = 144 (200 réplicas)")
set.seed(57)
dist <- replicate(200, {
  e <- rnorm(144 + 13 + 50)
  w <- stats::filter(e, c(1, -0.4, rep(0, 10), -0.9, 0.36), sides = 1)[-(1:13)]
  w <- c(stats::filter(e, c(1, -0.4, rep(0, 10), -0.9, 0.36), sides = 1))
  # integrar (1-B)(1-B^12)
  y <- diffinv(diffinv(w[!is.na(w)], lag = 12), lag = 1)
  y <- ts(tail(y, 144), frequency = 12)
  f <- tryCatch(air(y), error = function(e) NULL)
  if (is.null(f)) NA else (coef(f)[2] + 1) / sqrt(f$var.coef[2, 2]) })
cat("réplicas válidas:", sum(!is.na(dist)), " fracción con distancia < 1.96 e.e.:", r4(mean(dist < 1.96, na.rm = TRUE), 3),
    " mediana de la distancia:", r4(median(dist, na.rm = TRUE), 2), "\n")

sec("M5: auto.arima exhaustivo, pesos psi y sigma_h")
for (nm in c("ap", "uad")) { x <- if (nm == "ap") ap else uad
  a <- auto.arima(x, stepwise = FALSE, approximation = FALSE); fx <- air(x)
  cat(nm, "n =", length(x), " auto.arima:", a$arma[c(1, 6, 2, 3, 7, 4)], " theta, Theta =", r4(coef(fx)), "\n") }
th <- coef(fit)[[1]]; TH <- coef(fit)[[2]]
psi <- c(1, ARMAtoMA(ar = c(1, rep(0, 10), 1, -1), ma = c(th, rep(0, 10), TH, th * TH), lag.max = 2400))
cat("psi_1, psi_11, psi_12, psi_13, psi_23:", r4(psi[c(1, 11, 12, 13, 23) + 1]), "\n")
cat("psi12 - psi11 =", r4(psi[13] - psi[12]), " 1+Theta =", r4(1 + TH), "\n")
cat("subida anual =", r4(psi[241] - psi[229]), " (1+th)(1+TH) =", r4((1 + th) * (1 + TH)), " psi240 =", round(psi[241], 2), "\n")
sh <- sqrt(cumsum(psi^2))
cat("sigma_h/sigma en 1, 12, 24, 240:", r4(sh[c(1, 12, 24, 240)], 3), " sqrt(12) =", r4(sqrt(12), 2), " sqrt(240) =", r4(sqrt(240), 2), "\n")
cat("sigma_1, 12, 24 =", r4(sqrt(fit$sigma2) * sh[c(1, 12, 24)]), "\n")
cat("primer h en que supera a la caminata:", min(which(sh > sqrt(seq_along(sh)))), "\n")
cat("pendiente log-log de sigma_h^2 entre 120 y 240:", r4(log(sh[240]^2 / sh[120]^2) / log(2), 2),
    " entre 1200 y 2400:", r4(log(sh[2400]^2 / sh[1200]^2) / log(2), 3), "\n")
cat("theta solo (Theta = 0): sigma12/sigma1 =", r4(sqrt(sum(c(1, ARMAtoMA(ar = c(1, rep(0, 10), 1, -1), ma = th, lag.max = 11))^2)), 3), "\n")
cat("psi con Theta = 0, saltos en 12, 24, 36:", { p0 <- c(1, ARMAtoMA(ar = c(1, rep(0, 10), 1, -1), ma = th, lag.max = 40)); r4(p0[c(13, 25, 37)] - p0[c(12, 24, 36)]) }, "\n")
for (nm in c("ap", "uad")) { x <- if (nm == "ap") ap else uad; w <- diff(diff(x, lag = 12))
  cat(nm, ": nsdiffs", nsdiffs(x), " ndiffs(d12)", ndiffs(diff(x, lag = 12)), " ndiffs(ddiff)", ndiffs(w),
      " nsdiffs(ddiff)", nsdiffs(w), " KPSS p(ddiff)", suppressWarnings(kpss.test(w)$p.value), "\n") }
amp <- function(x) { yr <- floor(time(x)); cor(tapply(x, yr, mean), tapply(x, yr, function(v) diff(range(v)))) }
cat("cor(media anual, recorrido anual): AirPassengers", r4(amp(AirPassengers), 2), " USAccDeaths", r4(amp(uad), 2), "\n")
cat("rango relativo AirPassengers:", r4(diff(range(AirPassengers)) / mean(AirPassengers), 3), "\n")

sec("M6: rejilla de 36 modelos con d = D = 1")
g <- expand.grid(p = 0:2, q = 0:2, P = 0:1, Q = 0:1)
res <- do.call(rbind, lapply(seq_len(nrow(g)), function(i) { o <- g[i, ]
  f <- Arima(ap, order = c(o$p, 1, o$q), seasonal = list(order = c(o$P, 1, o$Q), period = 12))
  k <- o$p + o$q + o$P + o$Q
  data.frame(o, k = k, aicc = f$aicc, bic = f$bic, nobs = nobs(f),
             lb = Box.test(residuals(f), lag = 24, type = "Ljung-Box", fitdf = k)$p.value,
             r12 = acfk(residuals(f), 12)) }))
res <- res[order(res$aicc), ]; res$delta <- res$aicc - min(res$aicc)
print(head(transform(res, aicc = round(aicc, 2), bic = round(bic, 2), lb = round(lb, 4), r12 = round(r12, 4), delta = round(delta, 2)), 9), row.names = FALSE)
cat("mínimo BIC:", unlist(res[which.min(res$bic), 1:4]), " | nobs únicos:", unique(res$nobs), "\n")
cat("modelos a < 2 del mejor (sin el ganador):", sum(res$delta < 2) - 1, "\n")
f0 <- Arima(ap, order = c(0, 1, 0), seasonal = list(order = c(0, 1, 0), period = 12))
cat("(0,1,0)(0,1,0): AICc", r4(f0$aicc, 2), " BIC", r4(f0$bic, 2), " r12", r4(acfk(residuals(f0), 12)), "\n")
for (L in c(10, 20, 24)) cat("  Q*(", L, ") =", round(Box.test(residuals(f0), lag = L, type = "Ljung-Box")$statistic, 1), "\n")
fD0 <- Arima(ap, order = c(0, 1, 1), seasonal = list(order = c(0, 0, 1), period = 12))
cat("(0,1,1)(0,0,1): AICc", r4(fD0$aicc, 2), " nobs", nobs(fD0), " | airline AICc", r4(fit$aicc, 2), " nobs", nobs(fit), "\n")
gD0 <- expand.grid(p = 0:2, q = 0:2, P = 0:1, Q = 0:1)
aD0 <- sapply(seq_len(nrow(gD0)), function(i) { o <- gD0[i, ]
  tryCatch(Arima(ap, order = c(o$p, 1, o$q), seasonal = list(order = c(o$P, 0, o$Q), period = 12))$aicc, error = function(e) NA) })
cat("mejor AICc con D = 0:", r4(min(aD0, na.rm = TRUE), 2), " modelo", unlist(gD0[which.min(aD0), ]), "\n")
cat("penalización AICc de k=2 a k=3 con n=131 (k+1 parámetros con sigma):",
    r4((2 * 4 + 2 * 4 * 5 / (131 - 5)) - (2 * 3 + 2 * 3 * 4 / (131 - 4)), 3), "\n")

sec("M7: ciclo y pronóstico")
cat("nsdiffs", nsdiffs(ap), " ndiffs(d12)", ndiffs(diff(ap, lag = 12)), " ACF 12/24/36", round(acfk(ap, c(12, 24, 36)), 3),
    " r1(d12)", round(acfk(diff(ap, lag = 12), 1), 3), "\n")
w <- diff(diff(ap), lag = 12); rw <- acfk(w, 1:24); bw <- 1.96 / sqrt(length(w))
cat("ddiff: n", length(w), " banda", round(bw, 3), " fuera:", which(abs(rw) > bw), "=", round(rw[abs(rw) > bw], 3),
    " r11, r13:", round(rw[c(11, 13)], 3), "\n")
cat("resid fuera de 1.96/sqrt(144):", which(abs(ra[1:24]) > 1.96 / 12), "\n")
add <- ARMAacf(ma = c(-0.4018, rep(0, 10), -0.5569), lag.max = 13)[-1]
cat("aditivo (theta1, theta12, sin theta13): rho11, rho13 =", r4(add[c(11, 13)]), "\n")
fc <- forecast(Arima(AirPassengers, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12), lambda = 0), h = 24)
fb <- forecast(Arima(AirPassengers, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12), lambda = 0, biasadj = TRUE), h = 24)
fl <- forecast(fit, h = 24); s2 <- ((fl$upper[24, 2] - fl$mean[24]) / qnorm(0.975))^2
cat("h=24: mediana", r4(fc$mean[24], 2), " IC95", r4(fc$lower[24, 2], 2), r4(fc$upper[24, 2], 2),
    " abajo/arriba", r4(fc$mean[24] - fc$lower[24, 2], 2), r4(fc$upper[24, 2] - fc$mean[24], 2), "\n")
cat("  biasadj", r4(fb$mean[24], 2), " exp(mu)*(1+s2/2) =", r4(exp(fl$mean[24]) * (1 + s2 / 2), 2),
    " exacta exp(mu+s2/2) =", r4(exp(fl$mean[24] + s2 / 2), 2), "\n")
set.seed(1); z <- rlnorm(2e6, 1, 0.7); cat("lognormal(1, .7): media", r4(mean(z), 3), " e^(1+.245)", r4(exp(1.245), 3), " mediana", r4(median(z), 3), "\n")
