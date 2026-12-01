# Verificador B · R5 del cap. 5 · reverificación del E3 rehecho (código propio).
# Rscript --vanilla v5B_e3_2.R > v5B_e3_2.out 2>&1
suppressPackageStartupMessages({ library(forecast); library(fpp3) })
options(width = 110)
lb <- function(f, lag, k) Box.test(residuals(f), lag = lag, type = "Ljung-Box", fitdf = k)$p.value
s <- aus_retail |> filter(State == "South Australia", Industry == "Cafes, restaurants and takeaway food services")
y <- ts(s$Turnover, start = c(1982, 4), frequency = 12); z <- log(y)
cat("d con D = 0 (kpss/adf/pp):", ndiffs(z), ndiffs(z, test = "adf"), ndiffs(z, test = "pp"),
    "· d con D = 1:", ndiffs(diff(z, 12)), ndiffs(diff(z, 12), test = "adf"), ndiffs(diff(z, 12), test = "pp"), "\n")
rej <- function(d, D, deriva = TRUE) {
  out <- NULL
  for (p in 0:2) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
    f <- tryCatch(Arima(z, order = c(p, d, q), seasonal = c(P, D, Q), include.drift = deriva, method = "ML"), error = function(e) NULL)
    if (is.null(f)) next
    out <- rbind(out, data.frame(p, d, q, P, D, Q, aicc = f$aicc, n = f$nobs, lb24 = lb(f, 24, p + q + P + Q), lb36 = lb(f, 36, p + q + P + Q)))
  }
  out[order(out$aicc), ]
}
R0 <- rej(1, 0); R1 <- rej(0, 1)
cat("D = 0, d = 1, con deriva:", nrow(R0), "ajustados; pasan LB24:", sum(R0$lb24 > 0.05), "\n"); print(head(R0, 3), digits = 6)
cat("D = 1, d = 0, con deriva:", nrow(R1), "ajustados; pasan LB24:", sum(R1$lb24 > 0.05), "\n"); print(head(R1, 3), digits = 6)
cat("diferencia de AICc:", R1$aicc[1] - R0$aicc[1], "\n")
f0 <- Arima(z, order = c(2, 1, 0), seasonal = c(1, 0, 1), include.drift = TRUE)
cat("Phi del ganador D = 0:", coef(f0)["sar1"], "ee", sqrt(f0$var.coef["sar1", "sar1"]),
    "(1-Phi)/ee", (1 - coef(f0)["sar1"]) / sqrt(f0$var.coef["sar1", "sar1"]), "\n")
f1 <- Arima(z, order = c(1, 0, 2), seasonal = c(1, 1, 1), include.drift = TRUE)
cat("ganador D = 1:", round(coef(f1), 4), "· sma1 a", round((1 + coef(f1)["sma1"]) / sqrt(f1$var.coef["sma1", "sma1"]), 2), "e.e. de -1\n")
# partición
tr <- window(y, end = c(2016, 12)); te <- window(y, start = c(2017, 1))
m0 <- function(x) Arima(x, order = c(2, 1, 0), seasonal = c(1, 0, 1), include.drift = TRUE, lambda = 0)
m1 <- function(x) Arima(x, order = c(1, 0, 2), seasonal = c(1, 1, 1), include.drift = TRUE, lambda = 0)
e0 <- te - forecast(m0(tr), h = 24)$mean; e1 <- te - forecast(m1(tr), h = 24)$mean
cat("partición: RMSE D0", sqrt(mean(e0^2)), "D1", sqrt(mean(e1^2)), "\n")
# orígenes: entrenamiento hasta dic-2006 ... dic-2017, error de los 12 meses siguientes
fin <- seq(2006 + 11/12, 2017 + 11/12, by = 1/12)
E <- t(sapply(fin, function(o) {
  trn <- window(y, end = o + 1e-6); tst <- window(y, start = o + 1/12 - 1e-6); tst <- tst[1:min(12, length(tst))]
  a <- tst - forecast(m0(trn), h = length(tst))$mean; b <- tst - forecast(m1(trn), h = length(tst))$mean
  c(r0 = sqrt(mean(a^2)), r1 = sqrt(mean(b^2)), h = length(tst), se0 = sum(a^2), se1 = sum(b^2))
}))
cat("orígenes:", nrow(E), "(h = 12 en todos:", all(E[, "h"] == 12), ") · RMSE medio D0", mean(E[, "r0"]), "D1", mean(E[, "r1"]),
    "· D0 gana en", sum(E[, "r0"] < E[, "r1"]), "y D1 en", sum(E[, "r1"] < E[, "r0"]),
    "· RMSE agregado D0", sqrt(sum(E[, "se0"]) / sum(E[, "h"])), "D1", sqrt(sum(E[, "se1"]) / sum(E[, "h"])), "\n")
