# Verificador B · R5 del cap. 5 · E3: ¿es d = 1 con D = 1 lo que el orden del Módulo 3 daría?,
# ¿qué dice Phi del ganador con D = 0? y ¿aguanta la lección fuera de muestra desde muchos orígenes?
# Rscript --vanilla v5B_e3_extra.R > v5B_e3_extra.out 2>&1
suppressPackageStartupMessages({ library(forecast); library(fpp3) })
options(width = 110)
lb <- function(f, lag, k) Box.test(residuals(f), lag = lag, type = "Ljung-Box", fitdf = k)$p.value
s3 <- aus_retail |> filter(State == "South Australia", Industry == "Cafes, restaurants and takeaway food services")
y <- ts(s3$Turnover, start = c(1982, 4), frequency = 12); z <- log(y)

cat("## 1. El orden del Módulo 3 sobre esta serie\n")
cat("nsdiffs(log y): seas", nsdiffs(z), "ocsb", nsdiffs(z, test = "ocsb"), "\n")
cat("ndiffs(diff(log y, 12)): kpss", ndiffs(diff(z, 12)), "adf", ndiffs(diff(z, 12), test = "adf"),
    "pp", ndiffs(diff(z, 12), test = "pp"), "\n")
k <- tseries::kpss.test(diff(z, 12)); cat("KPSS (nivel) sobre diff12 log y: estadístico", k$statistic, "p", k$p.value, "\n")
cat("auto.arima(log y):", capture.output(print(auto.arima(z)))[2], "\n")
cat("auto.arima(log y, stepwise = FALSE, approximation = FALSE):",
    capture.output(print(auto.arima(z, stepwise = FALSE, approximation = FALSE)))[2], "\n")

cat("\n## 2. Rejilla con d = 0 y D = 1 (con deriva), p, q <= 2; P, Q <= 1\n")
out <- NULL
for (p in 0:2) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
  f <- tryCatch(Arima(z, order = c(p, 0, q), seasonal = c(P, 1, Q), include.drift = TRUE, method = "ML"), error = function(e) NULL)
  if (is.null(f)) next
  out <- rbind(out, data.frame(p, q, P, Q, aicc = f$aicc, n = f$nobs, lb24 = lb(f, 24, p + q + P + Q)))
}
out <- out[order(out$aicc), ]; print(head(out, 5), digits = 6)

cat("\n## 3. Raíces MA de los de d = 1, D = 1 con MA regular (¿sobra d?)\n")
for (o in list(c(0, 1, 2), c(2, 1, 1), c(1, 1, 2), c(0, 1, 1))) {
  f <- Arima(z, order = o, seasonal = c(1, 1, 1), method = "ML")
  th <- coef(f)[grep("^ma", names(coef(f)))]
  cat(sprintf("(%d,1,%d)(1,1,1): ma =", o[1], o[3]), round(th, 4), "· |raíz MA| mín", round(min(Mod(polyroot(c(1, th)))), 4),
      "· AICc", round(f$aicc, 2), "\n")
}

cat("\n## 4. El ganador con D = 0: Phi\n")
m0 <- Arima(z, order = c(2, 1, 0), seasonal = c(1, 0, 1), method = "ML")
cat("sar1 =", coef(m0)["sar1"], "ee", sqrt(m0$var.coef["sar1", "sar1"]), "· (1 - Phi)/ee =",
    (1 - coef(m0)["sar1"]) / sqrt(m0$var.coef["sar1", "sar1"]), "\n")

cat("\n## 5. Fuera de muestra desde muchos orígenes (órdenes fijos, reestimados en cada origen)\n")
evalua <- function(origenes, H) {
  t(sapply(origenes, function(o) {
    trn <- window(y, end = o - 1/12 + 1e-6)
    tst <- window(y, start = o - 1e-6); tst <- tst[seq_len(min(H, length(tst)))]
    h <- length(tst)
    e0 <- tst - forecast(Arima(trn, order = c(2, 1, 0), seasonal = c(1, 0, 1), lambda = 0), h = h)$mean
    e1 <- tst - forecast(Arima(trn, order = c(2, 1, 0), seasonal = c(1, 1, 1), lambda = 0), h = h)$mean
    c(r0 = sqrt(mean(e0^2)), r1 = sqrt(mean(e1^2)))
  }))
}
for (cfg in list(list(a = 2005, b = 2017, H = 24), list(a = 2010, b = 2017, H = 24), list(a = 2005, b = 2018 + 11/12, H = 12))) {
  o <- seq(cfg$a, cfg$b, by = 1/12)
  if (cfg$H == 24) o <- o[o <= 2017 + 1e-6]
  E <- evalua(o, cfg$H)
  cat(sprintf("orígenes %s a %s, h <= %d: %d orígenes · RMSE medio D0 %.3f · D1 %.3f · D1 gana en %.1f %%\n",
              format(min(o), nsmall = 2), format(max(o), nsmall = 2), cfg$H, nrow(E), mean(E[, "r0"]), mean(E[, "r1"]),
              100 * mean(E[, "r1"] < E[, "r0"])))
}
cat("\n## 6. La partición del enunciado, error medio (sesgo) de cada uno\n")
tr <- window(y, end = c(2016, 12)); te <- window(y, start = c(2017, 1))
p0 <- forecast(Arima(tr, order = c(2, 1, 0), seasonal = c(1, 0, 1), lambda = 0), h = 24)
p1 <- forecast(Arima(tr, order = c(2, 1, 0), seasonal = c(1, 1, 1), lambda = 0), h = 24)
cat("ME D0", mean(te - p0$mean), "D1", mean(te - p1$mean), "· RMSE D0", sqrt(mean((te - p0$mean)^2)), "D1", sqrt(mean((te - p1$mean)^2)), "\n")
cat("coef D0 en entrenamiento:", round(coef(p0$model), 4), "\n")
