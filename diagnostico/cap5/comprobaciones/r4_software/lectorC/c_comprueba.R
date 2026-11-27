# Lector C · R4 del capítulo 5 · comprobaciones en R (R 4.6.0, forecast 9.0.2)
# Módulos 5, 6 y 7. Guion de lectura: no escribe nada; sin literales de cita.
suppressMessages(library(forecast))
cat("R", as.character(getRversion()), " forecast", as.character(packageVersion("forecast")), "\n")
ap <- log(AirPassengers)
cab <- function(x) cat("\n==", x, "\n")

cab("[m5-05] el airline sobre log(AirPassengers) y sobre USAccDeaths; auto.arima exhaustivo")
sar <- list(order = c(0,1,1), period = 12)
f1 <- Arima(ap, order = c(0,1,1), seasonal = sar)
f2 <- Arima(USAccDeaths, order = c(0,1,1), seasonal = sar)
print(round(rbind(AirPassengers = coef(f1), USAccDeaths = coef(f2)), 4))
a1 <- auto.arima(ap, stepwise = FALSE, approximation = FALSE)
a2 <- auto.arima(USAccDeaths, stepwise = FALSE, approximation = FALSE)
cat("auto.arima(log(AirPassengers)):", as.character(a1), "\n")
cat("auto.arima(USAccDeaths):       ", as.character(a2), "\n")
cat("n:", length(ap), length(USAccDeaths), "\n")

cab("[m5-07..11] pesos psi del airline")
th <- coef(f1)[["ma1"]]; TH <- coef(f1)[["sma1"]]
psi_de <- function(th, TH, lag.max = 240)
  c(1, ARMAtoMA(ar = c(1, rep(0, 10), 1, -1), ma = c(th, rep(0, 10), TH, th * TH), lag.max = lag.max))
psi <- psi_de(th, TH)
cat("psi_1..psi_11 (todos iguales a 1+th?):", all(abs(psi[2:12] - (1 + th)) < 1e-12), " 1+th =", round(1 + th, 4), "\n")
cat("psi_12 =", round(psi[13], 4), "  psi_13 =", round(psi[14], 4), "  (psi_12 - psi_11) =", round(psi[13] - psi[12], 4), "  1+TH =", round(1 + TH, 4), "\n")
cat("psi_j (j=13..23) todos iguales:", round(range(psi[14:24]), 4), "\n")
cat("subida anual psi_240 - psi_228 =", round(psi[241] - psi[229], 4), "  (1+th)(1+TH) =", round((1 + th) * (1 + TH), 4), "\n")
sh <- sqrt(cumsum(psi^2))
cat("sigma_h/sigma  h=1,12,24:", round(sh[c(1, 12, 24)], 3), "  caminata sqrt(h):", round(sqrt(c(1, 12, 24)), 3), "\n")
cat("cociente sigma_12/sigma_1 =", round(sh[12] / sh[1], 3), " frente a sqrt(12) =", round(sqrt(12), 3), "\n")
cat("sigma_h (escala log) h=1,12,24:", round(sqrt(f1$sigma2) * sh[c(1, 12, 24)], 4), "\n")
cat("primer h en que airline supera a la caminata:", min(which(sh > sqrt(seq_along(sh)))), "\n")
cat("sigma_240/sigma =", round(sh[240], 2), "  sqrt(240) =", round(sqrt(240), 2), "\n")
# crecimiento como h^3: pendiente log-log de sigma_h^2 en horizontes grandes
h <- 120:240; pend <- coef(lm(log(sh[h]^2) ~ log(h)))[2]
cat("pendiente log-log de sigma_h^2 entre h=120 y 240:", round(pend, 3), " (3 = crece como h^3)\n")
# ¿los dos MA amortiguan? comparar con theta = Theta = 0 (solo las dos diferencias)
psi0 <- psi_de(0, 0, 240); sh0 <- sqrt(cumsum(psi0^2))
cat("SIN MA (theta = Theta = 0): sigma_12/sigma_1 =", round(sh0[12] / sh0[1], 3), "  sigma_24/sigma_1 =", round(sh0[24], 3), "\n")
psiA <- psi_de(th, 0, 240); shA <- sqrt(cumsum(psiA^2))
psiB <- psi_de(0, TH, 240); shB <- sqrt(cumsum(psiB^2))
cat("solo theta: sigma_12/sigma_1 =", round(shA[12], 3), "  solo Theta:", round(shB[12], 3), "\n")
# escalón al llevar Theta hacia 0 y hacia -1
for (T0 in c(0, -0.5569, -0.95, -0.999)) {
  p <- psi_de(th, T0, 30)
  cat(sprintf("Theta = %7.4f  salto psi_12 - psi_11 = %.4f  1 + Theta = %.4f\n", T0, p[13] - p[12], 1 + T0))
}
# Theta = -1 cancela la diferencia estacional: (1-B^12)/(1+Theta B^12) con Theta=-1 -> psi = psi del MA(1) integrado una vez
p1 <- psi_de(th, -1, 30)
cat("Theta = -1: psi_1..psi_3, psi_12, psi_13, psi_25 =", round(p1[c(2, 3, 4, 13, 14, 26)], 4), " 1+th =", round(1 + th, 4), "\n")
# "el error de pronosticar el próximo julio se parece más al del julio siguiente que al del mes que viene"
# Errores de pronóstico desde un mismo origen: e(h) = sum_{j<h} psi_j eps_{T+h-j}; cov(e(h), e(k)) = sigma^2 sum_{i<min} psi_i psi_{i+|h-k|}
cov_e <- function(h, k, ps = psi) { m <- min(h, k); d <- abs(h - k); i <- 0:(m - 1); sum(ps[i + 1] * ps[i + d + 1]) }
cor_e <- function(h, k) cov_e(h, k) / sqrt(cov_e(h, h) * cov_e(k, k))
cat("correlaciones entre errores de pronóstico (mismo origen):\n")
for (h0 in c(1, 6, 7, 12)) {
  cat(sprintf("  h=%2d: con h+1 = %.3f   con h+12 = %.3f   con h+2 = %.3f\n", h0, cor_e(h0, h0 + 1), cor_e(h0, h0 + 12), cor_e(h0, h0 + 2)))
}
cat("  (julio desde un origen en diciembre: h = 7; julio siguiente: h = 19; el mes que viene: h = 1)\n")
cat(sprintf("  cor(e7, e19) = %.3f ; cor(e7, e1) = %.3f ; cor(e7, e8) = %.3f\n", cor_e(7, 19), cor_e(7, 1), cor_e(7, 8)))

cab("[m7-sim] el abanico en logaritmos: incrementos de sigma_h")
s_log <- sqrt(f1$sigma2) * sh
cat("sigma_h h=10..16:", round(s_log[10:16], 4), "\n")
cat("incrementos h=11..15:", round(diff(s_log[10:16]), 4), "\n")

cab("[m6-02/03] AICc y nobs con D = 0 y D = 1 (d = 1 fijo)")
g <- function(p, q, P, Q, D) Arima(ap, order = c(p,1,q), seasonal = list(order = c(P,D,Q), period = 12), method = "ML")
for (D in 0:1) {
  f <- g(0, 1, 0, 1, D)
  cat(sprintf("(0,1,1)(0,%d,1)[12]: nobs = %d  aicc = %9.3f  bic = %9.3f  sigma2 = %.6f\n", D, f$nobs, f$aicc, f$bic, f$sigma2))
}
# mejor modelo de la rejilla con D = 0 (d = 1) frente al mejor con D = 1
rej <- function(D) {
  r <- data.frame()
  for (p in 0:2) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
    f <- tryCatch(g(p, q, P, Q, D), error = function(e) NULL)
    if (!is.null(f)) r <- rbind(r, data.frame(m = sprintf("(%d,1,%d)(%d,%d,%d)", p, q, P, D, Q), k = p+q+P+Q, nobs = f$nobs, aicc = f$aicc, bic = f$bic))
  }
  r
}
r1 <- rej(1); r0 <- rej(0)
cat("rejilla D=1:", nrow(r1), "modelos; nobs únicos:", unique(r1$nobs), "\n")
cat("rejilla D=0:", nrow(r0), "modelos; nobs únicos:", unique(r0$nobs), "\n")
cat("mín AICc D=1:", r1$m[which.min(r1$aicc)], round(min(r1$aicc), 3), " | mín BIC D=1:", r1$m[which.min(r1$bic)], round(min(r1$bic), 3), "\n")
cat("mín AICc D=0:", r0$m[which.min(r0$aicc)], round(min(r0$aicc), 3), " | mín BIC D=0:", r0$m[which.min(r0$bic)], round(min(r0$bic), 3), "\n")
cat("rango del AICc dentro de D=0:", round(range(r0$aicc), 1), " | dentro de D=1:", round(range(r1$aicc), 1), "\n")
cat("diferencia entre el mejor AICc de D=0 y el de D=1:", round(min(r0$aicc) - min(r1$aicc), 1), "\n")
cat("penalización por parámetro: 2 (AIC) ; AICc k=2 vs k=3 en n=131:", round(2 * 2 * 3 / (131 - 2 - 1), 3), round(2 * 3 * 4 / (131 - 3 - 1), 3), "\n")
cat("modelos de D=1 a menos de 2 puntos del mejor (sin él):", sum(r1$aicc - min(r1$aicc) < 2) - 1, "\n")
o <- r1[order(r1$aicc), ][1:5, ]; o$dif <- round(o$aicc - o$aicc[1], 2); print(o, row.names = FALSE)
# ¿cuánto de la diferencia es el tamaño de la serie? log-verosimilitud por observación
for (D in 0:1) { f <- g(0, 1, 0, 1, D); cat(sprintf("D=%d: loglik = %.2f ; por observación = %.3f ; var(serie diferenciada) = %.5f\n", D, f$loglik, f$loglik / f$nobs,
  var(if (D == 0) diff(ap) else diff(diff(ap, lag = 12)))))}
# Hábito 1: ¿el AICc con D = 0 se evalúa sobre 143 y con D = 1 sobre 131?
cat("nobs airline D=1:", f1$nobs, "; nobs d=1,D=0:", g(0,1,0,1,0)$nobs, "\n")

cab("[m6-04] Ljung-Box con distintos rezagos sobre el airline; tope T/5")
T <- length(ap)
for (L in c(10, 20, 24, 36)) cat(sprintf("lag %2d: p = %.4f\n", L, Box.test(residuals(f1), lag = L, type = "Ljung-Box", fitdf = 2)$p.value))
cat("T =", T, " T/5 =", T / 5, " 2m =", 24, "\n")
# residuales grandes en 12 y 24: ¿cuántos rezagos incluye cada ℓ?
cat("rezagos que entran en el estadístico: ℓ = 10 incluye el 12? ", 12 <= 10, " el 24? ", 24 <= 10, " | ℓ = 20 incluye el 12? ", 12 <= 20, " el 24? ", 24 <= 20, "\n")
f0 <- Arima(ap, order = c(0,1,0), seasonal = list(order = c(0,1,0), period = 12))
rr <- Acf(residuals(f0), lag.max = 24, plot = FALSE)$acf
cat("modelo sin ARMA: r12 =", round(rr[13], 4), " r24 =", round(rr[25], 4), "\n")
for (L in c(10, 20, 24)) cat(sprintf("  modelo sin ARMA, lag %2d: p = %.2e\n", L, Box.test(residuals(f0), lag = L, type = "Ljung-Box")$p.value))
cat("AICc modelo sin ARMA:", round(f0$aicc, 2), "\n")

cab("[m6-06/07] AICc y BIC del airline y sus competidores")
cat("Airline: aicc =", round(f1$aicc, 2), " bic =", round(f1$bic, 2), "\n")
print(head(r1[order(r1$aicc), ], 5), row.names = FALSE)
cat("el mínimo de la rejilla (36 modelos) por AICc y por BIC es el mismo:", r1$m[which.min(r1$aicc)] == r1$m[which.min(r1$bic)], "\n")
cat("BIC > AICc penaliza más por parámetro cuando log(n) > 2: log(131) =", round(log(131), 3), "\n")
# cuatro primeros dentro de 1.7 puntos
cat("el cuarto está a", round(sort(r1$aicc)[4] - min(r1$aicc), 2), "puntos del mejor\n")
# los tres competidores: parámetros extra y diagnóstico
cat("k de los tres siguientes:", r1$k[order(r1$aicc)][2:4], " (airline k = 2)\n")

cab("[m7] etapa 1-5")
cat("rango relativo (max-min)/media de AirPassengers =", round(diff(range(AirPassengers)) / mean(AirPassengers), 3), "\n")
cat("nsdiffs(log AP) =", nsdiffs(ap), "  ndiffs tras D =", ndiffs(diff(ap, lag = 12)), "\n")
a <- Acf(ap, lag.max = 36, plot = FALSE)$acf; cat("ACF de log(AP) en 12,24,36:", round(a[c(13,25,37)], 3), "\n")
ad <- Acf(diff(ap, lag = 12), lag.max = 12, plot = FALSE)$acf; cat("ACF de nabla12 log(AP) en el rezago 1:", round(ad[2], 3), "\n")
w <- diff(diff(ap, lag = 12)); aw <- Acf(w, lag.max = 36, plot = FALSE)$acf
cat("n =", length(w), " banda 1.96/sqrt(n) =", round(1.96 / sqrt(length(w)), 3), " 1.96/sqrt(144) =", round(1.96 / sqrt(144), 3), "\n")
cat("r1, r11, r12, r13:", round(aw[c(2, 12, 13, 14)], 4), "\n")
cat("barras fuera de ±", round(1.96 / sqrt(length(w)), 3), " entre los rezagos 1..24:", which(abs(aw[2:25]) > 1.96 / sqrt(length(w))), "\n")
cat("esperadas por azar entre 24 con 5 %:", 24 * 0.05, "\n")
cat("rezago 13 es la mayor entre los que no son 1, 12:", {k <- setdiff(1:24, c(1, 12)); k[which.max(abs(aw[k + 1]))]}, "\n")
se <- sqrt(diag(f1$var.coef)); names(se) <- names(coef(f1))
cat("coef:", round(coef(f1), 4), " e.e.:", round(se, 4), " t:", round(coef(f1) / se, 2), "\n")
cat("sigma2 =", round(f1$sigma2, 6), "\n")
cat("(1 - |Theta|)/ee =", round((1 - abs(TH)) / se[["sma1"]], 2), "  |Theta|^(1/12) =", round(abs(TH)^(1/12), 4), "\n")
# raíces del polinomio MA completo (1 + th B)(1 + TH B^12): módulo inverso máximo
ma <- c(1, th, rep(0, 10), TH, th * TH)
rts <- polyroot(ma); cat("módulo inverso máximo de las raíces MA:", round(max(1 / Mod(rts)), 4), "\n")
cat("raíces del MA estacional solo: módulo =", round(abs(1 / TH)^(1 / 12), 4), " (inverso", round(abs(TH)^(1/12), 4), ")\n")
# ACF teórica del airline ajustado
rt <- ARMAacf(ma = c(th, rep(0, 10), TH, th * TH), lag.max = 13)[-1]
cat("rho1, rho11, rho12, rho13:", round(rt[c(1, 11, 12, 13)], 4), " rho1*rho12 =", round(rt[1] * rt[12], 4), "\n")
cat("rho1 =", round(th / (1 + th^2), 4), "  rho12 =", round(TH / (1 + TH^2), 4), "  rho11 por la fórmula:", round(th * TH / ((1 + th^2) * (1 + TH^2)), 4), "\n")
cat("ACF teórica fuera de los rezagos 1, 11, 12, 13 (máx. |rho|, hasta 24):", signif(max(abs(ARMAacf(ma = c(th, rep(0, 10), TH, th * TH), lag.max = 24)[-1][-c(1, 11, 12, 13)])), 3), "\n")
# modelo aditivo MA(12) con theta_1 y theta_12 (sin theta*Theta en el 13)
rt_ad <- ARMAacf(ma = c(th, rep(0, 10), TH), lag.max = 13)[-1]
cat("modelo aditivo (sin el término del 13): rho11, rho13 =", round(rt_ad[c(11, 13)], 4), "\n")
# diagnóstico
cat("Ljung-Box(24), (36):", round(Box.test(residuals(f1), lag = 24, type = "Ljung-Box", fitdf = 2)$p.value, 4), round(Box.test(residuals(f1), lag = 36, type = "Ljung-Box", fitdf = 2)$p.value, 4), "\n")
cat("Shapiro-Wilk de los residuales: p =", round(shapiro.test(residuals(f1))$p.value, 4), "\n")
re <- Acf(residuals(f1), lag.max = 24, plot = FALSE)$acf; cat("r12, r24 de los residuales:", round(re[c(13, 25)], 4), "\n")
# airline con D=2 (Módulo 3)
fD2 <- Arima(ap, order = c(0,1,1), seasonal = list(order = c(0,2,1), period = 12))
seD2 <- sqrt(diag(fD2$var.coef))
cat("D = 2: Theta =", round(coef(fD2)[["sma1"]], 4), " e.e. =", round(seD2[["sma1"]], 4), " (1-|Theta|)/ee =", round((1 - abs(coef(fD2)[["sma1"]])) / seD2[["sma1"]], 3), "\n")
# Q de Ljung-Box y rho12 del ARIMA(0,1,5) del Capítulo 4
f5 <- Arima(ap, order = c(0,1,5)); cat("ARIMA(0,1,5) sobre log(AP): nobs =", f5$nobs, " LB(24) Q =", round(Box.test(residuals(f5), lag = 24, type = "Ljung-Box", fitdf = 5)$statistic, 1),
  " r12 resid =", round(Acf(residuals(f5), lag.max = 12, plot = FALSE)$acf[13], 4), "\n")

cab("[m7-15/16] pronóstico: mediana, media, intervalo")
p <- forecast(f1, h = 24, level = c(80, 95))
cat("exp(mean), exp(lo95), exp(hi95) en h = 24:", round(exp(c(p$mean[24], p$lower[24, 2], p$upper[24, 2])), 2), "\n")
cat("abajo, arriba:", round(exp(p$mean[24]) - exp(p$lower[24, 2]), 2), round(exp(p$upper[24, 2]) - exp(p$mean[24]), 2), "\n")
fl <- Arima(AirPassengers, order = c(0,1,1), seasonal = sar, lambda = 0)
cat("lambda = 0: mediana (forecast) y biasadj = TRUE:", round(forecast(fl, h = 24)$mean[24], 2), round(forecast(fl, h = 24, biasadj = TRUE)$mean[24], 2), "\n")
sh24 <- (p$upper[24, 2] - p$mean[24]) / qnorm(0.975)
cat("sigma_24 (log) =", round(sh24, 4), " aproximada =", round(exp(p$mean[24]) * (1 + sh24^2 / 2), 2), " exacta (lognormal) =", round(exp(p$mean[24] + sh24^2 / 2), 2), "\n")
# la media de una lognormal es exp(mu + sigma^2/2) y la mediana exp(mu): simulación
set.seed(1); x <- rlnorm(2e6, meanlog = 1, sdlog = 0.7)
cat("lognormal(1, 0.7): media simulada =", round(mean(x), 3), " exp(mu + s^2/2) =", round(exp(1 + 0.49 / 2), 3), " mediana simulada =", round(median(x), 3), " exp(mu) =", round(exp(1), 3), "\n")
# cuantiles bajo transformación monótona
q <- quantile(x, c(0.025, 0.975)); cat("cuantiles del log y de y:", round(quantile(log(x), c(0.025, 0.975)), 3), "->", round(log(q), 3), "(exp conserva el orden)\n")

cab("[m7-18] sigma2 de forecast::Arima = ssq / (n* - k)")
res <- residuals(f1); nstar <- f1$nobs
cat("nstar =", nstar, " suma de cuadrados =", round(sum(res^2, na.rm = TRUE), 6), "\n")
cat("ssq/nstar =", round(sum(res^2) / nstar, 6), "  ssq/(nstar - 2) =", round(sum(res^2) / (nstar - 2), 6), "  sigma2 de Arima =", round(f1$sigma2, 6), "\n")
cat("sigma2 de stats::arima (MLE):", round(arima(ap, order = c(0,1,1), seasonal = sar)$sigma2, 6), "\n")

cab("[m6-11] residuales de arranque en R")
cat("primeros 13 residuales de R (abs máx. de los 12 primeros, y el 13.º):", signif(max(abs(residuals(f1)[1:12])), 3), round(residuals(f1)[13], 4), "\n")
cat("desviación típica de los residuales 14..144:", round(sd(residuals(f1)[-(1:13)]), 4), "\n")
cat("LB(24) con y sin los 13 primeros residuales:", round(Box.test(residuals(f1), lag = 24, type = "Ljung-Box", fitdf = 2)$p.value, 4),
    round(Box.test(residuals(f1)[-(1:13)], lag = 24, type = "Ljung-Box", fitdf = 2)$p.value, 4), "\n")
