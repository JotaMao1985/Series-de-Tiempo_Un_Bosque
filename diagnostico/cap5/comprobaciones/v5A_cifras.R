# Verificador A, R5 cap. 5: cifras de enunciados, pistas y lecturas de c5m1..c5m10 que no estan
# bajo un #>, y comprobaciones de juicio (codigo propio, no el de los bloques).
suppressPackageStartupMessages({library(forecast); library(fpp3)})
et <- function(x) cat("\n####", x, "\n")
et("M1 Seatbelts: periodo, rezagos por defecto")
print(tsp(Seatbelts)); print(colnames(Seatbelts))
N <- nrow(Seatbelts); cat("10*log10(N) =", 10 * log10(N), " max(2m, 10log10 N) =", max(24, 10 * log10(N)), "\n")
pp <- Seatbelts[, "PetrolPrice"]
r <- acf(pp, lag.max = 48, plot = FALSE)$acf[-1]
cat("PetrolPrice niveles, rho 1..48 (cada 6):\n"); print(round(r[c(1, 6, 12, 18, 24, 30, 36, 42, 48)], 3))
cat("PetrolPrice: anio de max y min (media anual):\n"); print(round(tapply(pp, floor(time(pp)), mean), 4))
cat("PetrolPrice ajuste lineal R2:", round(summary(lm(pp ~ time(pp)))$r.squared, 3), "\n")

et("M2 rear: el modelo pedido frente a otros")
rear <- Seatbelts[, "rear"]
f <- Arima(rear, order = c(1, 0, 1), seasonal = list(order = c(0, 1, 1), period = 12))
print(f)
cat("ee ar1:", round(sqrt(f$var.coef[1, 1]), 4), " (1-phi)/ee:", round((1 - coef(f)[1]) / sqrt(f$var.coef[1, 1]), 3), "\n")
cat("LB(24) fitdf 3:", round(Box.test(residuals(f), 24, "Ljung-Box", fitdf = 3)$p.value, 4), "\n")
print(auto.arima(rear))
g <- Arima(rear, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))
cat("airline sobre rear: theta", round(coef(g), 4), " LB(24):", round(Box.test(residuals(g), 24, "Ljung-Box", fitdf = 2)$p.value, 4), "\n")
cat("coeficientes distintos de 0 por lado (sin contar el rezago 0): lado_y 3 (uno fijo, -1), lado_e 3\n")
cat("theta*Theta =", round(coef(f)[["ma1"]] * coef(f)[["sma1"]], 4), "\n")

et("M3 ny_childcare: ¿hace falta la constante tras nabla_12?")
y <- ts(ny_childcare$Count, start = c(1990, 1), frequency = 12)
print(range(ny_childcare$Month)); print(round(range(y), 2))
d12 <- diff(y, 12)
cat("media de nabla12 y:", round(mean(d12), 4), " sd:", round(sd(d12), 4), " n:", length(d12), "\n")
f1 <- Arima(y, order = c(1, 0, 1), seasonal = list(order = c(0, 1, 1), period = 12))
print(round(coef(f1), 4)); cat("ee:", round(sqrt(diag(f1$var.coef)), 4), " AICc", round(f1$aicc, 2), "\n")
f1d <- Arima(y, order = c(1, 0, 1), seasonal = list(order = c(0, 1, 1), period = 12), include.drift = TRUE)
print(round(coef(f1d), 4)); cat("ee:", round(sqrt(diag(f1d$var.coef)), 4), " AICc", round(f1d$aicc, 2), "\n")
cat("Theta con deriva, distancia a -1:", round((coef(f1d)[["sma1"]] + 1) / sqrt(diag(f1d$var.coef))[["sma1"]], 3), "\n")
cat("LB(24) sin deriva:", round(Box.test(residuals(f1), 24, "Ljung-Box", fitdf = 3)$p.value, 4),
    " con deriva:", round(Box.test(residuals(f1d), 24, "Ljung-Box", fitdf = 3)$p.value, 4), "\n")
print(auto.arima(y))
cat("ndiffs sobre nabla12 y, kpss/adf/pp:", ndiffs(d12), ndiffs(d12, test = "adf"), ndiffs(d12, test = "pp"), "\n")
f2 <- withCallingHandlers(Arima(y, order = c(1, 0, 1), seasonal = list(order = c(0, 2, 1), period = 12)),
                          warning = function(w) {cat("AVISO D=2:", conditionMessage(w), "\n"); invokeRestart("muffleWarning")})
print(f2$coef, digits = 10); print(sqrt(diag(f2$var.coef)), digits = 6)

et("M4 simulacion: satelites teoricos y frecuencia de los rasgos")
rho <- ARMAacf(ar = c(rep(0, 11), 0.6), ma = 0.5, lag.max = 36)
print(round(rho[c("1", "2", "11", "12", "13", "24", "36")], 4))
rasgos <- function(s) {
  set.seed(s); y <- ts(arima.sim(list(ar = c(rep(0, 11), 0.6), ma = 0.5), n = 240), frequency = 12)
  a <- Acf(y, lag.max = 36, plot = FALSE)$acf[-1]; p <- Pacf(y, lag.max = 36, plot = FALSE)$acf
  b <- 1.96 / sqrt(240)
  c(acf1 = a[1] > b, acf23 = all(abs(a[2:3]) < b), pacf_alt = p[1] > 0 && p[2] < 0 && p[3] > 0,
    acf_decae = a[12] > b && a[24] > b && a[12] > a[24] && a[24] > a[36],
    pacf_corta = p[12] > b && abs(p[24]) < b && abs(p[36]) < b)
}
M <- t(sapply(1:200, rasgos))
print(colSums(M)); cat("todos a la vez:", sum(apply(M, 1, all)), "de 200;  semilla 2026:", rasgos(2026), "\n")
cat("sin pacf_alt:", sum(apply(M[, -3], 1, all)), "  sin exigir 36 en la pacf: ")
M2 <- t(sapply(1:200, function(s) { r <- rasgos(s); r })); cat("\n")

et("M5 woolyrnq")
y <- woolyrnq; cat("n:", length(y), " T/5:", length(y) / 5, " tsp:", tsp(y), "\n")
f <- Arima(y, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 4))
psi <- c(1, ARMAtoMA(ar = c(1, 0, 0, 1, -1), ma = c(coef(f)[1], 0, 0, coef(f)[2], prod(coef(f))), lag.max = 8))
cat("psi4-psi3:", round(psi[5] - psi[4], 6), " psi8-psi7:", round(psi[9] - psi[8], 6), " 1+Theta:", round(1 + coef(f)[2], 6), "\n")
s <- sqrt(f$sigma2 * cumsum(psi^2))[1:8]; cat("cocientes sucesivos sigma_h/sigma_{h-1}:", round(s[-1] / s[-8], 4), "\n")
cat("unidades de sigma: toneladas por trimestre; sigma =", round(sqrt(f$sigma2), 2), "\n")

et("M6 souvenirs")
print(range(souvenirs$Month)); cat("n:", nrow(souvenirs), "\n")
y <- log(ts(souvenirs$Sales, start = c(1987, 1), frequency = 12))
rej <- NULL
for (p in 0:2) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
  f <- Arima(y, order = c(p, 1, q), seasonal = list(order = c(P, 1, Q), period = 12), method = "ML")
  rej <- rbind(rej, data.frame(p, q, P, Q, aicc = f$aicc, bic = f$bic))
}
rej <- rej[order(rej$aicc), ]; rej$delta <- rej$aicc - rej$aicc[1]
print(head(rej, 9), digits = 5)
cat("a menos de 2 sin contar el primero:", sum(rej$delta < 2) - 1, " contando el primero:", sum(rej$delta < 2), "\n")
g <- Arima(y, order = c(0, 0, 2), seasonal = list(order = c(1, 1, 1), period = 12), include.drift = TRUE)
cat("companero AICc:", round(g$aicc, 3), " diferencia con el primero:", round(rej$aicc[1] - g$aicc, 3), "\n")
g2 <- Arima(y, order = c(0, 0, 2), seasonal = list(order = c(1, 1, 1), period = 12), include.drift = TRUE, method = "ML")
cat("companero con method=ML:", round(g2$aicc, 3), "\n")

et("M7 wineind")
print(tsp(wineind))
f <- Arima(wineind, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12), lambda = 0)
fc <- forecast(f, h = 24, level = 95); fb <- forecast(f, h = 24, level = 95, biasadj = TRUE)
ab <- fc$mean - fc$lower[, 1]; ar <- fc$upper[, 1] - fc$mean
cat("arriba/abajo a 12:", round(ar[12] / ab[12], 4), " a 24:", round(ar[24] / ab[24], 4), "\n")
cat("cociente con cifras redondeadas a 12:", round(5505 / 4545, 4), "\n")
fl <- forecast(Arima(log(wineind), order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12)), h = 24, level = 95)
sh <- (fl$upper[, 1] - fl$mean) / qnorm(0.975)
ex <- exp(fl$mean + sh^2 / 2)
cat("media exacta vs biasadj (2 decimales) h=12:", round(ex[12], 2), round(fb$mean[12], 2), " h=24:", round(ex[24], 2), round(fb$mean[24], 2), "\n")
cat("sigma_h a 12 y 24:", round(sh[c(12, 24)], 4), "\n")

et("M8 us_employment, carbon")
s <- us_employment |> filter(Title == "Mining and Logging: Coal Mining")
cat("filas:", nrow(s), " NA:", sum(is.na(s$Employed)), "\n")
nn <- which(!is.na(s$Employed)); cat("primer y ultimo no NA:", format(s$Month[range(nn)]), " ¿contiguos?", all(diff(nn) == 1), "\n")
cat("rango de Month en la tabla:", format(range(s$Month)), "\n")
y <- ts(s$Employed[nn], start = c(1985, 1), frequency = 12)
g <- Arima(y, order = c(0, 1, 0), seasonal = list(order = c(1, 0, 0), period = 12)); h <- Arima(y, order = c(0, 1, 0))
cat("nobs forzado:", g$nobs, " sin estacion:", h$nobs, "\n")
cat("unidades: rango", range(y), "\n")

et("M9 canadian_gas")
print(range(canadian_gas$Month))
y <- ts(canadian_gas$Volume, start = c(1960, 1), frequency = 12); x <- log(monthdays(y))
a <- list(order = c(0, 1, 1), period = 12)
f0 <- Arima(log(y), order = c(0, 1, 1), seasonal = a); f1 <- Arima(log(y), order = c(0, 1, 1), seasonal = a, xreg = x)
cat("mejora AICc sin redondear:", round(f0$aicc - f1$aicc, 4), "  con cifras redondeadas:", round(-2080.12 - -2093.89, 2), "\n")
cat("nobs:", f0$nobs, f1$nobs, "\n")
b <- coef(f1)[["xreg"]]; ee <- sqrt(diag(f1$var.coef))[["xreg"]]
cat("IC95:", round(b + c(-1, 1) * 1.96 * ee, 4), "\n")
g <- Arima(log(y), order = c(2, 1, 1), seasonal = list(order = c(2, 1, 1), period = 12), xreg = x)
cat("LB(24) del (2,1,1)(2,1,1), fitdf 6:", signif(Box.test(residuals(g), 24, "Ljung-Box", fitdf = 6)$p.value, 3), "\n")
cat("t del (2,1,1)(2,1,1): contra 0", round(coef(g)[["xreg"]] / sqrt(diag(g$var.coef))[["xreg"]], 3),
    " contra 1", round((coef(g)[["xreg"]] - 1) / sqrt(diag(g$var.coef))[["xreg"]], 3), "\n")
aa <- auto.arima(log(y), xreg = x)
cat("auto.arima con xreg:", as.character(aa), " beta", round(coef(aa)[["xreg"]], 4), " ee", round(sqrt(diag(aa$var.coef))[["xreg"]], 4),
    " LB(24):", signif(Box.test(residuals(aa), 24, "Ljung-Box", fitdf = length(coef(aa)) - 1)$p.value, 3), "\n")
cat("T/5:", length(y) / 5, "\n")

et("M10 us_gasoline")
print(range(us_gasoline$Week)); cat("n:", nrow(us_gasoline), " SARIMA - armonica:", round(193.17 - -25.72, 2), "\n")
