# Verificador B · R5 del cap. 5 · las 11 preguntas de AUTOEVALUACIONES['cap5'], resueltas desde cero.
# Rscript --vanilla v5B_quiz.R > v5B_quiz.out 2>&1
suppressPackageStartupMessages({ library(forecast); library(fpp3) })
options(width = 110)
lb <- function(f, lag, k) Box.test(residuals(f), lag = lag, type = "Ljung-Box", fitdf = k)$p.value
acfk <- function(x, k) acf(x, lag.max = max(k), plot = FALSE)$acf[-1][k]

cat("## P1 · aus_inbound, India, Other\n")
ai <- aus_inbound |> filter(Country == "India", Purpose == "Other") |> as_tibble() |> arrange(Month)
cat("datos de", format(min(ai$Month)), "a", format(max(ai$Month)), "· filas", nrow(ai), "\n")
x <- ai |> filter(Month <= yearmonth("2020 Feb"))
y <- ts(x$Count, start = c(2005, 1), frequency = 12)
cat("tramo usado: n", length(y), "· rho1", round(acfk(y, 1), 4), "rho12", round(acfk(y, 12), 4), "banda", round(1.96 / sqrt(length(y)), 4), "\n")
cat("diff: 12/24/36", round(acfk(diff(y), c(12, 24, 36)), 4), "banda", round(1.96 / sqrt(length(y) - 1), 4),
    "· nsdiffs seas", nsdiffs(y), "ocsb", nsdiffs(y, test = "ocsb"), "· ndiffs", ndiffs(y), "\n")
cat("log: rho1", round(acfk(log(y), 1), 4), "rho12", round(acfk(log(y), 12), 4), "diff 12/24/36", round(acfk(diff(log(y)), c(12, 24, 36)), 4),
    "nsdiffs", nsdiffs(log(y)), nsdiffs(log(y), test = "ocsb"), "\n")
cat("rho24, rho36 en niveles:", round(acfk(y, c(24, 36)), 4), "· rho2..rho11:", round(acfk(y, 2:11), 3), "\n")
cat("¿hay estación? medias por mes de diff(y):", round(tapply(diff(y), cycle(diff(y)), mean), 1), "\n")

cat("\n## P2 · SARIMA(1,0,0)(0,0,1)_12, phi = 0.7, Theta = 0.5\n")
r <- ARMAacf(ar = 0.7, ma = c(rep(0, 11), 0.5), lag.max = 15)[-1]
cat("rho2", round(r[2], 4), "rho10", round(r[10], 4), "rho11", round(r[11], 4), "rho12", round(r[12], 4), "rho13", round(r[13], 4), "\n")

cat("\n## P3 · n efectivo de un (0,1,1)(0,1,1)_4 con n = 80\n")
set.seed(1); w <- ts(cumsum(rnorm(80)) + rep(c(1, -1, 2, 0), 20), frequency = 4)
f3 <- Arima(w, order = c(0, 1, 1), seasonal = c(0, 1, 1)); cat("nobs de Arima():", f3$nobs, "\n")

cat("\n## P4 · ACF de un SAR(1)_12 con Phi = -0.6\n")
r4 <- ARMAacf(ar = c(rep(0, 11), -0.6), lag.max = 36)[-1]
cat("12/24/36:", round(r4[c(12, 24, 36)], 4), "· distintos de 0 fuera de los múltiplos:", sum(abs(r4[-c(12, 24, 36)]) > 1e-8), "\n")

cat("\n## P5 · sigma13/sigma1 del airline theta = -0.5, Theta = -0.6\n")
psi <- c(1, ARMAtoMA(ar = c(1, rep(0, 10), 1, -1), ma = c(-0.5, rep(0, 10), -0.6, 0.3), lag.max = 13))
cat("psi_0..psi_13:", round(psi, 4), "\n")
cat("sigma13/sigma1 =", sqrt(sum(psi[1:13]^2)), "· sigma12 =", sqrt(sum(psi[1:12]^2)), "· con psi13 =", sqrt(sum(psi[1:14]^2)),
    "· sin escalón =", sqrt(1 + 12 * 0.25), "· caminata sqrt(13) =", sqrt(13), "\n")
cat("redondeos: sqrt(4.56) =", sqrt(4.56), "\n")

cat("\n## P6 · aus_retail, New South Wales, Takeaway food services (log)\n")
s6 <- aus_retail |> filter(State == "New South Wales", Industry == "Takeaway food services")
z6 <- log(ts(s6$Turnover, start = c(1982, 4), frequency = 12)); cat("n", length(z6), "\n")
best0 <- NULL
for (p in 0:2) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
  f <- tryCatch(Arima(z6, order = c(p, 1, q), seasonal = c(P, 0, Q), method = "ML"), error = function(e) NULL)
  if (is.null(f)) next
  best0 <- rbind(best0, data.frame(p, q, P, Q, aicc = f$aicc, n = f$nobs, lb24 = lb(f, 24, p + q + P + Q)))
}
best0 <- best0[order(best0$aicc), ]; print(head(best0, 3), digits = 6)
a6 <- Arima(z6, order = c(0, 1, 1), seasonal = c(0, 1, 1))
cat("airline: AICc", a6$aicc, "n", a6$nobs, "LB24", lb(a6, 24, 2), "· diferencia", a6$aicc - best0$aicc[1], "\n")

cat("\n## P7 · e^6 y la lognormal\n")
cat("e^6", exp(6), "· media", exp(6 + 0.15^2 / 2), "· IC", exp(6 - 1.96 * 0.15), exp(6 + 1.96 * 0.15), "· e^6 + 0.15^2/2", exp(6) + 0.15^2 / 2, "\n")

cat("\n## P8 · nsw_offences, Other offences against the person\n")
o8 <- nsw_offences |> filter(Type == "Other offences against the person") |> as_tibble() |> arrange(Month)
cat("de", format(min(o8$Month)), "a", format(max(o8$Month)), "· n", nrow(o8), "\n")
y8 <- ts(o8$Count, start = c(year(min(o8$Month)), month(min(o8$Month))), frequency = 12)
for (nombre in c("crudo", "log")) {
  v <- if (nombre == "log") log(y8) else y8
  cat(nombre, ": nsdiffs seas", nsdiffs(v), "ocsb", nsdiffs(v, test = "ocsb"), "· ndiffs", ndiffs(v),
      "· ACF diff 12/24/36", round(acfk(diff(v), c(12, 24, 36)), 4), "banda", round(1.96 / sqrt(length(v) - 1), 4), "\n")
  f1 <- Arima(v, order = c(0, 1, 1), seasonal = c(0, 1, 1))
  cat("   (0,1,1)(0,1,1): ", round(coef(f1), 4), "ee", round(sqrt(diag(f1$var.coef)), 4), "AICc", round(f1$aicc, 2), "n", f1$nobs, "\n")
  for (s in list(c(0, 0, 1), c(1, 0, 1), c(0, 0, 0), c(1, 0, 0))) {
    f0 <- Arima(v, order = c(0, 1, 1), seasonal = s)
    cat(sprintf("   (0,1,1)(%d,0,%d): AICc %.2f n %d · diferencia %.2f\n", s[1], s[3], f0$aicc, f0$nobs, f0$aicc - f1$aicc))
  }
}

cat("\n## P9 · aus_retail, Victoria, Cafes, restaurants and catering services: log(días) con errores airline\n")
s9 <- aus_retail |> filter(State == "Victoria", Industry == "Cafes, restaurants and catering services")
y9 <- ts(s9$Turnover, start = c(1982, 4), frequency = 12)
dias <- log(as.numeric(lubridate::days_in_month(as.Date(s9$Month))))
f9 <- Arima(log(y9), order = c(0, 1, 1), seasonal = c(0, 1, 1), xreg = cbind(ldias = dias))
b <- coef(f9)["ldias"]; se <- sqrt(f9$var.coef["ldias", "ldias"])
cat("beta", b, "ee", se, "· t0", b / se, "· t1", (b - 1) / se, "· IC", b - 1.96 * se, b + 1.96 * se, "\n")
f9m <- Arima(log(y9), order = c(0, 1, 1), seasonal = c(0, 1, 1), xreg = cbind(ldias = dias), method = "ML")
cat("con ML: beta", coef(f9m)["ldias"], "ee", sqrt(f9m$var.coef["ldias", "ldias"]), "\n")

cat("\n## P10 · m semanal\n"); cat("365.25/7 =", 365.25 / 7, "\n")
