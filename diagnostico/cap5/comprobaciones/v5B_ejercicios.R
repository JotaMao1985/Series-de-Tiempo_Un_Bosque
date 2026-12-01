# Verificador B · R5 del cap. 5 · resolución propia de los ejercicios 1-3 del M11
# (no reutiliza el código del redactor; las cifras se comparan con la página a mano en el informe).
# Rscript --vanilla v5B_ejercicios.R > v5B_ejercicios.out 2>&1
suppressPackageStartupMessages({ library(forecast); library(fpp3) })
options(width = 110)
cat("R", R.version$major, R.version$minor, "· forecast", as.character(packageVersion("forecast")),
    "· tsibbledata", as.character(packageVersion("tsibbledata")), "· fpp3", as.character(packageVersion("fpp3")), "\n")
lb <- function(f, lag, k) Box.test(residuals(f), lag = lag, type = "Ljung-Box", fitdf = k)$p.value
banda <- function(x) 1.96 / sqrt(length(x))

# ============================== E1 · PBS, ATC2 A10 ==============================
cat("\n#### E1\n")
pbs <- as_tibble(PBS)
cat("descripciones de A10:", unique(pbs$ATC2_desc[pbs$ATC2 == "A10"]), "\n")
a <- pbs |> filter(ATC2 == "A10") |> group_by(Month) |> summarise(Cost = sum(Cost), .groups = "drop") |> arrange(Month)
cat("primer y último mes:", format(min(a$Month)), format(max(a$Month)), "· n =", nrow(a),
    "· meses consecutivos:", all(diff(as.numeric(as.Date(a$Month))) %in% 28:31), "\n")
y1 <- ts(a$Cost, start = c(1991, 7), frequency = 12); z1 <- log(y1)
cat("lambda Guerrero:", BoxCox.lambda(y1), "· lambda loglik:", BoxCox.lambda(y1, method = "loglik"), "\n")
cat("cor(media anual, desv. anual):", cor(tapply(y1, floor(time(y1) - 0.5), mean), tapply(y1, floor(time(y1) - 0.5), sd)), "\n")
cat("nsdiffs(log): seas", nsdiffs(z1), "ocsb", nsdiffs(z1, test = "ocsb"), "\n")
cat("nsdiffs(y crudo): seas", nsdiffs(y1), "ocsb", nsdiffs(y1, test = "ocsb"), "\n")
r <- acf(diff(z1), lag.max = 36, plot = FALSE)$acf[-1]
cat("ACF de diff(log y) en 12, 24, 36:", round(r[c(12, 24, 36)], 4), "· banda", round(banda(diff(z1)), 4), "\n")
s12 <- diff(z1, lag = 12)
cat("ndiffs sobre diff12(log y): kpss", ndiffs(s12), "adf", ndiffs(s12, test = "adf"), "pp", ndiffs(s12, test = "pp"), "\n")
cat("ndiffs sobre log y: kpss", ndiffs(z1), "· media de diff12(log y):", mean(s12), "\n")
# rejilla propia, con ML y con el método por defecto
rejilla1 <- function(metodo) {
  out <- NULL
  for (p in 0:3) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
    f <- tryCatch(Arima(z1, order = c(p, 0, q), seasonal = c(P, 1, Q), include.drift = TRUE, method = metodo),
                  error = function(e) NULL)
    if (is.null(f)) { out <- rbind(out, data.frame(p, q, P, Q, aicc = NA, bic = NA, n = NA, lb = NA)); next }
    out <- rbind(out, data.frame(p, q, P, Q, aicc = f$aicc, bic = f$bic, n = f$nobs, lb = lb(f, 24, p + q + P + Q)))
  }
  out[order(out$aicc), ]
}
g1 <- rejilla1("ML"); g1b <- rejilla1("CSS-ML")
cat("ML: ajustados", sum(!is.na(g1$aicc)), "de", nrow(g1), "\n"); print(head(g1, 6), digits = 6)
cat("a menos de 2 del mejor:", sum(g1$aicc - min(g1$aicc, na.rm = TRUE) < 2, na.rm = TRUE),
    "· pasan LB24 al 5 %:", sum(g1$lb > 0.05, na.rm = TRUE), "· mejor BIC:",
    with(g1[which.min(g1$bic), ], sprintf("(%d,0,%d)(%d,1,%d)", p, q, P, Q)), "\n")
cat("CSS-ML (por defecto): mejores 4\n"); print(head(g1b, 4), digits = 6)
cat("¿qué pasan LB entre los 48 (ML)?\n"); print(g1[which(g1$lb > 0.05), ], digits = 6)
el <- Arima(z1, order = c(3, 0, 0), seasonal = c(0, 1, 1), include.drift = TRUE)
elML <- Arima(z1, order = c(3, 0, 0), seasonal = c(0, 1, 1), include.drift = TRUE, method = "ML")
cat("elegido (CSS-ML):\n"); print(round(cbind(coef(el), sqrt(diag(el$var.coef))), 5))
cat("elegido (ML):\n"); print(round(cbind(coef(elML), sqrt(diag(elML$var.coef))), 5))
cat("(Theta+1)/ee:", (coef(el)["sma1"] + 1) / sqrt(el$var.coef["sma1", "sma1"]), "\n")
cat("raíces AR del elegido (módulo):", Mod(polyroot(c(1, -coef(el)[1:3]))), "\n")
air1 <- Arima(z1, order = c(0, 1, 1), seasonal = c(0, 1, 1))
cat("airline: AICc", air1$aicc, "n", air1$nobs, "LB24", lb(air1, 24, 2), "LB36", lb(air1, 36, 2), "coef", coef(air1), "\n")
cat("elegido: LB24", lb(el, 24, 4), "LB36", lb(el, 36, 4), "\n")
fy <- Arima(y1, order = c(3, 0, 0), seasonal = c(0, 1, 1), include.drift = TRUE, lambda = 0)
fc <- forecast(fy, h = 24, level = 95)
# media a mano: exp(mu + s^2/2), con s sacado del intervalo en logaritmos
mu <- log(fc$mean); s <- (log(fc$upper[, 1]) - mu) / qnorm(0.975)
cat("h = 12 y 24 (millones): inf", round(fc$lower[c(12, 24)] / 1e6, 3), "med", round(fc$mean[c(12, 24)] / 1e6, 3),
    "sup", round(fc$upper[c(12, 24)] / 1e6, 3), "media a mano", round(exp(mu + s^2 / 2)[c(12, 24)] / 1e6, 3), "\n")
cat("asimetría h = 12: arriba", round((fc$upper[12] - fc$mean[12]) / 1e6, 3), "abajo", round((fc$mean[12] - fc$lower[12]) / 1e6, 3), "\n")

# ============================== E2 · airline simulado ===========================
cat("\n#### E2\n")
genera <- function(semilla) {
  set.seed(semilla); e <- rnorm(109)
  w <- e[14:109] - 0.4 * e[13:108] - 0.6 * e[2:97] + 0.24 * e[1:96]
  ts(diffinv(diffinv(w, lag = 1), lag = 12, xi = 100 + 10 * sin(2 * pi * (1:12) / 12))[-(1:13)],
     start = c(2017, 1), frequency = 12)
}
y2 <- genera(11)
cat("n", length(y2), "· inicio", start(y2), "· rango", range(y2), "\n")
# El polinomio del generador: (1 - 0.4B)(1 - 0.6B^12) = 1 - 0.4B - 0.6B^12 + 0.24B^13
cat("producto de polinomios:", round(convolve(c(1, -0.4), rev(c(1, rep(0, 11), -0.6)), type = "o"), 3)[c(1, 2, 13, 14)], "\n")
cat("ndiffs(y):", ndiffs(y2), "adf", ndiffs(y2, test = "adf"), "pp", ndiffs(y2, test = "pp"),
    "· nsdiffs(y): seas", nsdiffs(y2), "ocsb", nsdiffs(y2, test = "ocsb"), "\n")
cat("ndiffs(diff12 y):", ndiffs(diff(y2, lag = 12)), "adf", ndiffs(diff(y2, lag = 12), test = "adf"),
    "pp", ndiffs(diff(y2, lag = 12), test = "pp"), "\n")
sa <- seasadj(stl(y2, s.window = "periodic")); sa7 <- seasadj(stl(y2, s.window = 7))
cat("ndiffs sobre la serie desestacionalizada con STL: periodic", ndiffs(sa), "· s.window = 7", ndiffs(sa7), "\n")
cat("nsdiffs(diff y): seas", nsdiffs(diff(y2)), "ocsb", nsdiffs(diff(y2), test = "ocsb"), "\n")
fa <- Arima(y2, order = c(0, 0, 1), seasonal = c(0, 1, 1)); fad <- Arima(y2, order = c(0, 0, 1), seasonal = c(0, 1, 1), include.drift = TRUE)
fb <- Arima(y2, order = c(0, 1, 1), seasonal = c(0, 1, 1))
cat("fa:", coef(fa), "LB19", lb(fa, 19, 2), "LB24", lb(fa, 24, 2), "aicc", fa$aicc, "n", fa$nobs, "\n")
cat("fa con deriva:", coef(fad), "LB19", lb(fad, 19, 3), "LB24", lb(fad, 24, 3), "\n")
cat("fb:", coef(fb), "ee", sqrt(diag(fb$var.coef)), "LB19", lb(fb, 19, 2), "LB24", lb(fb, 24, 2), "aicc", fb$aicc, "n", fb$nobs, "\n")
cat("max |diff(diff(y,12)) - diff(diff(y),12)|:", max(abs(diff(diff(y2, lag = 12)) - diff(diff(y2), lag = 12))), "\n")
cat("auto.arima:", capture.output(print(auto.arima(y2)))[2], "\n")
# ¿En cuántas semillas de 1 a 400 aparece la trampa?
tr <- t(sapply(1:400, function(s) { y <- genera(s); c(nd = ndiffs(y), ns = nsdiffs(y), nd12 = ndiffs(diff(y, lag = 12))) }))
cat("semillas 1-400: ndiffs(y)=0 y ndiffs(diff12)=1:", sum(tr[, "nd"] == 0 & tr[, "nd12"] == 1),
    "· además nsdiffs(y)=1:", sum(tr[, "nd"] == 0 & tr[, "nd12"] == 1 & tr[, "ns"] == 1),
    "· ndiffs(y)=0 a secas:", sum(tr[, "nd"] == 0), "· ¿la 11 entra?", tr[11, ], "\n")

# ============================== E3 · aus_retail SA cafés ========================
cat("\n#### E3\n")
s3 <- aus_retail |> filter(State == "South Australia", Industry == "Cafes, restaurants and takeaway food services")
cat("filas", nrow(s3), "· de", format(min(s3$Month)), "a", format(max(s3$Month)), "\n")
y3 <- ts(s3$Turnover, start = c(1982, 4), frequency = 12); z3 <- log(y3)
cat("nsdiffs(log): seas", nsdiffs(z3), "ocsb", nsdiffs(z3, test = "ocsb"), "· ndiffs(log)", ndiffs(z3), "\n")
cat("ndiffs(diff12 log): kpss", ndiffs(diff(z3, lag = 12)), "adf", ndiffs(diff(z3, lag = 12), test = "adf"),
    "pp", ndiffs(diff(z3, lag = 12), test = "pp"), "\n")
cat("nsdiffs(diff log): seas", nsdiffs(diff(z3)), "ocsb", nsdiffs(diff(z3), test = "ocsb"), "\n")
r3 <- acf(diff(z3), lag.max = 36, plot = FALSE)$acf[-1]
cat("ACF de diff(log) en 12, 24, 36:", round(r3[c(12, 24, 36)], 4), "· banda", round(banda(diff(z3)), 4), "\n")
rej3 <- function(D, metodo = "ML") {
  out <- NULL
  for (p in 0:2) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
    f <- tryCatch(Arima(z3, order = c(p, 1, q), seasonal = c(P, D, Q), method = metodo), error = function(e) NULL)
    if (is.null(f)) next
    out <- rbind(out, data.frame(p, q, P, D, Q, aicc = f$aicc, n = f$nobs, lb24 = lb(f, 24, p + q + P + Q),
                                 lb36 = lb(f, 36, p + q + P + Q), lb48 = lb(f, 48, p + q + P + Q)))
  }
  out[order(out$aicc), ]
}
R0 <- rej3(0); R1 <- rej3(1)
cat("D = 0: ajustados", nrow(R0), "\n"); print(head(R0, 5), digits = 6)
cat("D = 1: ajustados", nrow(R1), "\n"); print(head(R1, 5), digits = 6)
cat("diferencia de AICc entre ganadores:", R1$aicc[1] - R0$aicc[1], "\n")
cat("¿cuántos de D = 0 pasan LB24 al 5 %?", sum(R0$lb24 > 0.05), "de", nrow(R0), "· ¿y de D = 1?", sum(R1$lb24 > 0.05), "de", nrow(R1), "\n")
cat("¿pasa LB24 alguno de D = 0 a menos de 2 del mejor de D = 0?", any(R0$lb24[R0$aicc - R0$aicc[1] < 2] > 0.05), "\n")
cat("mejor de D = 0 que pasa LB24:\n"); print(head(R0[R0$lb24 > 0.05, ], 2), digits = 6)
R0b <- rej3(0, "CSS-ML"); R1b <- rej3(1, "CSS-ML")
cat("CSS-ML: ganador D0", with(R0b[1, ], sprintf("(%d,1,%d)(%d,0,%d) %.2f lb %.4f", p, q, P, Q, aicc, lb24)),
    "· ganador D1", with(R1b[1, ], sprintf("(%d,1,%d)(%d,1,%d) %.2f lb %.4f", p, q, P, Q, aicc, lb24)), "\n")
m0 <- Arima(z3, order = c(2, 1, 0), seasonal = c(1, 0, 1), method = "ML")
m1 <- Arima(z3, order = c(2, 1, 0), seasonal = c(1, 1, 1), method = "ML")
cat("m0:\n"); print(round(cbind(coef(m0), sqrt(diag(m0$var.coef))), 4))
cat("m1:\n"); print(round(cbind(coef(m1), sqrt(diag(m1$var.coef))), 4))
cat("m0: raíz SAR (|1/Phi|)", 1 / abs(coef(m0)["sar1"]), "\n")
cat("airline: ")
air3 <- Arima(z3, order = c(0, 1, 1), seasonal = c(0, 1, 1)); cat("AICc", air3$aicc, "LB24", lb(air3, 24, 2), "\n")
# Fuera de muestra: la partición del enunciado
tr3 <- window(y3, end = c(2016, 12)); te3 <- window(y3, start = c(2017, 1))
p0 <- forecast(Arima(tr3, order = c(2, 1, 0), seasonal = c(1, 0, 1), lambda = 0), h = 24)
p1 <- forecast(Arima(tr3, order = c(2, 1, 0), seasonal = c(1, 1, 1), lambda = 0), h = 24)
rm <- function(p) sqrt(mean((te3 - p$mean)^2))
cat("partición del enunciado: n prueba", length(te3), "RMSE D0", rm(p0), "D1", rm(p1),
    "· MAE D0", mean(abs(te3 - p0$mean)), "D1", mean(abs(te3 - p1$mean)), "\n")
p0m <- forecast(Arima(tr3, order = c(2, 1, 0), seasonal = c(1, 0, 1), lambda = 0, method = "ML"), h = 24)
p1m <- forecast(Arima(tr3, order = c(2, 1, 0), seasonal = c(1, 1, 1), lambda = 0, method = "ML"), h = 24)
cat("misma partición con method = ML: RMSE D0", rm(p0m), "D1", rm(p1m), "\n")
# Muchos orígenes (los dos órdenes fijos, reestimados en cada origen), h = 1..12
origenes <- seq(2008, 2017 + 11/12, by = 1/12)
errs <- sapply(origenes, function(o) {
  trn <- window(y3, end = o - 1/12 + 1e-6); tst <- window(y3, start = o - 1e-6, end = o + 11/12 + 1e-6)
  h <- length(tst)
  e0 <- tryCatch(tst - forecast(Arima(trn, order = c(2, 1, 0), seasonal = c(1, 0, 1), lambda = 0), h = h)$mean, error = function(e) rep(NA, h))
  e1 <- tryCatch(tst - forecast(Arima(trn, order = c(2, 1, 0), seasonal = c(1, 1, 1), lambda = 0), h = h)$mean, error = function(e) rep(NA, h))
  c(r0 = sqrt(mean(e0^2)), r1 = sqrt(mean(e1^2)), h = h)
})
cat("orígenes 2008-01 a 2017-12 (h hasta 12):", ncol(errs), "· RMSE medio D0", mean(errs["r0", ], na.rm = TRUE),
    "D1", mean(errs["r1", ], na.rm = TRUE), "· D1 gana en", mean(errs["r1", ] < errs["r0", ], na.rm = TRUE), "de los orígenes\n")
