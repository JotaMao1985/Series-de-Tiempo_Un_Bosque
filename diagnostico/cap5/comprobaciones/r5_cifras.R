# R5 del capitulo 5 · cifras de enunciados, pistas, lecturas, retros y claves que NO salen bajo un `#>`
# del capitulo. Cada una lleva su etiqueta, que se cita en R5_cambios.md.
# Uso: Rscript r5_cifras.R > r5_cifras.out
suppressPackageStartupMessages({library(forecast); library(fpp3)})
options(width = 120, warn = 1)
et <- function(tag, ...) cat(sprintf("[%s] ", tag), ..., "\n")
lb <- function(f, h, k) Box.test(residuals(f), lag = h, type = "Ljung-Box", fitdf = k)$p.value
tots <- function(idx, v) ts(v, start = c(lubridate::year(as.Date(idx[1])), lubridate::month(as.Date(idx[1]))), frequency = 12)

## ---------------- Para practicar
# M4: ACF teorica del SARIMA(0,0,1)(1,0,0)_12 con theta = 0.5 y Phi = 0.6
r <- ARMAacf(ar = c(rep(0, 11), 0.6), ma = 0.5, lag.max = 36)
et("M4-01", "ACF teorica en 1, 2, 11, 12, 13, 24, 36:", round(r[c(1, 2, 11, 12, 13, 24, 36) + 1], 3))
p <- ARMAacf(ar = c(rep(0, 11), 0.6), ma = 0.5, lag.max = 36, pacf = TRUE)
et("M4-02", "PACF teorica en 1, 2, 3, 11, 12, 13, 24:", round(p[c(1, 2, 3, 11, 12, 13, 24)], 3))
# M4: con que frecuencia la lectura de la semilla 2026 sale igual (200 semillas)
ok <- 0
for (s in 1:200) {
  set.seed(s); y <- arima.sim(list(ar = c(rep(0, 11), 0.6), ma = 0.5), n = 240); b <- 1.96 / sqrt(240)
  a <- acf(y, 36, plot = FALSE)$acf[-1]; pp <- pacf(y, 36, plot = FALSE)$acf
  ok <- ok + (abs(a[2]) < b && abs(a[3]) < b && a[12] > b && a[24] > b && pp[12] > b && abs(pp[24]) < b)
}
et("M4-03", "semillas 1-200 con r1 fuera, r2 y r3 dentro, r12 y r24 fuera, PACF12 fuera y PACF24 dentro:", ok, "de 200")
ok2 <- 0
for (s in 1:200) {
  set.seed(s); y <- arima.sim(list(ar = c(rep(0, 11), 0.6), ma = 0.5), n = 240); b <- 1.96 / sqrt(240)
  a <- acf(y, 36, plot = FALSE)$acf[-1]; pp <- pacf(y, 36, plot = FALSE)$acf
  ok2 <- ok2 + (abs(a[2]) < b && abs(a[3]) < b && a[12] > b && a[24] > b && pp[12] > b && abs(pp[24]) < b &&
                a[12] > a[24] && a[24] > a[36] && pp[1] > 0 && pp[2] < 0 && pp[3] > 0)
}
et("M4-04", "las mismas, y ademas la ACF decae en 12 > 24 > 36 y la PACF alterna en 1, 2, 3:", ok2, "de 200")
# M5: sigma_h de la caminata con la misma sigma, para comparar
f <- Arima(woolyrnq, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 4))
et("M5-01", "woolyrnq: 1 + theta =", round(1 + coef(f)[[1]], 4), "; (1 + theta) + (1 + Theta) =", round(2 + sum(coef(f)), 4),
   "; 1 + Theta =", round(1 + coef(f)[[2]], 4))
et("M5-02", "woolyrnq: n =", length(woolyrnq), "; T/5 =", length(woolyrnq) / 5, "; 2m =", 8)
# M6: el AICc del modelo del companero frente al mejor de la rejilla
et("M6-01", "diferencia -34.63 - (-38.78) con los valores sin redondear:",
   round(Arima(log(ts(souvenirs$Sales, start = c(1987, 1), frequency = 12)), order = c(1,1,0), seasonal = list(order = c(0,1,1), period = 12))$aicc -
         Arima(log(ts(souvenirs$Sales, start = c(1987, 1), frequency = 12)), order = c(0,0,2), seasonal = list(order = c(1,1,1), period = 12), include.drift = TRUE)$aicc, 2))
# M7: asimetria relativa
fw <- forecast(Arima(wineind, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12), lambda = 0), h = 24, level = 95)
et("M7-01", "wineind h = 12: (superior - mediana)/(mediana - inferior) =", round((fw$upper[12] - fw$mean[12]) / (fw$mean[12] - fw$lower[12]), 3),
   "; h = 24:", round((fw$upper[24] - fw$mean[24]) / (fw$mean[24] - fw$lower[24]), 3))
# M8: n efectivo del ajuste forzado
s <- us_employment |> filter(Title == "Mining and Logging: Coal Mining", !is.na(Employed)); yc <- ts(s$Employed, start = c(1985, 1), frequency = 12)
g <- Arima(yc, order = c(0,1,0), seasonal = list(order = c(1,0,0), period = 12)); g0 <- Arima(yc, order = c(0,1,0))
et("M8-01", "nobs forzado y simple:", g$nobs, g0$nobs, "; diferencia de AICc:", round(g$aicc - g0$aicc, 2))
# M9: intervalo del 95 % del beta (canadian_gas)
yg <- ts(canadian_gas$Volume, start = c(1960, 1), frequency = 12)
f1 <- Arima(log(yg), order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12), xreg = log(monthdays(yg)))
b <- coef(f1)[["xreg"]]; se <- sqrt(f1$var.coef["xreg", "xreg"])
et("M9-01", "canadian_gas beta +- 1.96 ee:", round(b - 1.96 * se, 3), round(b + 1.96 * se, 3))
f0 <- Arima(log(yg), order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12))
et("M9-02", "ganancia de AICc al anadir log(dias):", round(f0$aicc - f1$aicc, 2), "; n =", length(yg))
# M10: lo que cuesta cada cosa
et("M10-01", "us_gasoline: n - nobs del SARIMA52 =", 1355 - 1302, "; n - nobs de la armonica =", 1355 - 1354,
   "; 3m con m = 52:", 3 * 52, "; floor(n / (3 * 52)) =", floor(1355 / 156))
yg2 <- ts(us_gasoline$Barrels, frequency = 365.25 / 7, start = c(1991, 6))
a12 <- auto.arima(yg2, xreg = fourier(yg2, K = 12), seasonal = FALSE)
s52 <- Arima(ts(as.numeric(yg2), frequency = 52), order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 52))
et("M10-02", "diferencia de AICc SARIMA52 - armonica K=12 (la comparacion invalida):", round(s52$aicc - a12$aicc, 2))

## ---------------- Ejercicios
# E1: distancia del elegido al mejor
za <- log(ts((PBS |> filter(ATC2 == "A10") |> summarise(Cost = sum(Cost)))$Cost, start = c(1991, 7), frequency = 12))
e1a <- Arima(za, order = c(3,0,0), seasonal = list(order = c(1,1,1), period = 12), include.drift = TRUE, method = "ML")
e1b <- Arima(za, order = c(3,0,0), seasonal = list(order = c(0,1,1), period = 12), include.drift = TRUE, method = "ML")
et("E1-01", "A10: AICc de (3,0,0)(0,1,1) menos el del mejor, (3,0,0)(1,1,1):", round(e1b$aicc - e1a$aicc, 2))
# E2: con que frecuencia aparece la trampa con el mismo generador (semillas 1-400)
trampa <- 0
for (s in 1:400) {
  set.seed(s); e <- rnorm(96 + 13)
  w <- e[14:109] - 0.4 * e[13:108] - 0.6 * e[2:97] + 0.24 * e[1:96]
  y <- diffinv(diffinv(w, lag = 1), lag = 12, xi = 100 + 10 * sin(2 * pi * (1:12) / 12)); y <- ts(y[-(1:13)], frequency = 12)
  trampa <- trampa + (ndiffs(y) == 0 && nsdiffs(y) == 1 && ndiffs(diff(y, lag = 12)) == 1)
}
et("E2-01", "semillas 1-400 en que ndiffs crudo = 0, nsdiffs = 1 y ndiffs tras D = 1:", trampa, "de 400")
# E2: quitada la estacion con STL, ndiffs pide la diferencia (el mismo mecanismo que en el M8)
set.seed(11); e <- rnorm(109); w <- e[14:109] - 0.4 * e[13:108] - 0.6 * e[2:97] + 0.24 * e[1:96]
y <- diffinv(diffinv(w, lag = 1), lag = 12, xi = 100 + 10 * sin(2 * pi * (1:12) / 12)); y <- ts(y[-(1:13)], start = c(2017, 1), frequency = 12)
et("E2-02", "semilla 11: ndiffs de la serie desestacionalizada con STL:", ndiffs(seasadj(stl(y, s.window = "periodic"))),
   "; nsdiffs ocsb:", nsdiffs(y, test = "ocsb"))
# E3: la diferencia de AICc que un lector ingenuo leeria
s3 <- aus_retail |> filter(State == "South Australia", Industry == "Cafes, restaurants and takeaway food services")
y3 <- ts(s3$Turnover, start = c(1982, 4), frequency = 12); z3 <- log(y3)
e30 <- Arima(z3, order = c(2,1,0), seasonal = list(order = c(1,0,1), period = 12), include.drift = TRUE, method = "ML")
e31 <- Arima(z3, order = c(1,0,2), seasonal = list(order = c(1,1,1), period = 12), include.drift = TRUE, method = "ML")
et("E3-01", "SA cafes: AICc del mejor con D = 1 menos el del mejor con D = 0:", round(e31$aicc - e30$aicc, 2))
# E3 (c): los dos ganadores desde muchos origenes (corte de 2006-12 a 2017-12, RMSE de los 12 meses siguientes)
r0 <- r1 <- c()
for (fin in seq(2006 + 11/12, 2017 + 11/12, by = 1/12)) {
  tr <- window(y3, end = fin); te <- window(y3, start = fin + 1/12, end = fin + 1)
  p0 <- forecast(Arima(tr, order = c(2,1,0), seasonal = list(order = c(1,0,1), period = 12), include.drift = TRUE, lambda = 0), h = 12)$mean
  p1 <- forecast(Arima(tr, order = c(1,0,2), seasonal = list(order = c(1,1,1), period = 12), include.drift = TRUE, lambda = 0), h = 12)$mean
  r0 <- c(r0, sqrt(mean((te - p0)^2))); r1 <- c(r1, sqrt(mean((te - p1)^2)))
}
et("E3-02", "SA cafes, origenes 2006-12 a 2017-12:", length(r0), "; RMSE medio a 12 meses D=0", round(mean(r0), 2), "D=1", round(mean(r1), 2),
   "; el de D = 1 gana en", round(100 * mean(r1 < r0), 1), "% de los origenes")

## ---------------- Fechas de los enunciados que no imprime ningun bloque
et("FECHAS", "souvenirs desde", format(souvenirs$Month[1]), "(", nrow(souvenirs), "meses ) · A10 desde",
   format(min(PBS$Month[PBS$ATC2 == "A10"])), "hasta", format(max(PBS$Month[PBS$ATC2 == "A10"])),
   "· aus_retail SA cafes desde", format(min(s3$Month)), "hasta", format(max(s3$Month)), "(", nrow(s3), "meses )",
   "· ny_childcare desde", format(ny_childcare$Month[1]), "hasta", format(ny_childcare$Month[nrow(ny_childcare)]),
   "· canadian_gas desde", format(canadian_gas$Month[1]), "(", nrow(canadian_gas), "meses )",
   "· woolyrnq", paste(start(woolyrnq), collapse = "T"), "a", paste(end(woolyrnq), collapse = "T"),
   "· wineind", paste(start(wineind), collapse = "-"), "a", paste(end(wineind), collapse = "-"),
   "· us_gasoline semanas", format(us_gasoline$Week[1]), "a", format(us_gasoline$Week[nrow(us_gasoline)]))

## ---------------- Autoevaluacion
# P1 (M1): llegadas de la India, motivo "Other"
s <- aus_inbound |> filter(Country == "India", Purpose == "Other"); yi <- tots(s$Month, s$Count)
a <- Acf(yi, lag.max = 36, plot = FALSE)$acf; d <- Acf(diff(yi), lag.max = 36, plot = FALSE)$acf
et("P1-01", "India: n", length(yi), "desde", format(s$Month[1]), "hasta", format(s$Month[nrow(s)]), "; niveles r1 r12 r24 r36:", round(a[c(2,13,25,37)], 3),
   "; banda", round(1.96 / sqrt(length(yi)), 3))
et("P1-02", "India: diff r12 r24 r36:", round(d[c(13,25,37)], 3), "; banda", round(1.96 / sqrt(length(yi) - 1), 3),
   "; nsdiffs seas/ocsb:", nsdiffs(yi), nsdiffs(yi, test = "ocsb"))
# P2 (M2): SARIMA(1,0,0)(0,0,1)_12 con phi = 0.7 y Theta = 0.5
r <- ARMAacf(ar = 0.7, ma = c(rep(0, 11), 0.5), lag.max = 14)
et("P2-01", "ACF teorica en 1, 2, 10, 11, 12, 13:", round(r[c(1, 2, 10, 11, 12, 13) + 1], 4))
# P3 (M3): observaciones que quedan
set.seed(1); yq <- ts(cumsum(rnorm(80)) + rep(c(5, -3, 2, -4), 20), frequency = 4)
et("P3-01", "nobs de un SARIMA(0,1,1)(0,1,1)_4 sobre 80 trimestres:", Arima(yq, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 4))$nobs,
   "; rutas: 80 - 2 =", 80 - 2, "; 80 - 4 =", 80 - 4, "; 80 - 1 - 12 =", 80 - 13)
# P4 (M4): SAR(1)_12 con Phi = -0.6
r <- ARMAacf(ar = c(rep(0, 11), -0.6), lag.max = 36)
et("P4-01", "ACF teorica en 1, 11, 12, 13, 24, 36:", round(r[c(1, 11, 12, 13, 24, 36) + 1], 3))
# P5 (M5): airline con theta = -0.5 y Theta = -0.6
th <- -0.5; Th <- -0.6
psi <- c(1, ARMAtoMA(ar = c(1, rep(0, 10), 1, -1), ma = c(th, rep(0, 10), Th, th * Th), lag.max = 13))
et("P5-01", "psi0..psi13:", round(psi, 4))
et("P5-02", "sigma13/sigma1 =", round(sqrt(sum(psi[1:13]^2)), 5), "; sin el escalon (psi12 = 1 + theta):", round(sqrt(1 + 12 * (1 + th)^2), 4),
   "; caminata sqrt(13):", round(sqrt(13), 4), "; sigma12/sigma1:", round(sqrt(sum(psi[1:12]^2)), 4), "; con psi13 dentro:", round(sqrt(sum(psi[1:14]^2)), 4))
# P6 (M6): Nueva Gales del Sur, comida para llevar (log)
s <- aus_retail |> filter(State == "New South Wales", Industry == "Takeaway food services"); yn <- log(tots(s$Month, s$Turnover))
f0 <- Arima(yn, order = c(0,1,1), seasonal = list(order = c(1,0,1), period = 12)); f1 <- Arima(yn, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12))
et("P6-01", "NSW comida para llevar: n", length(yn), "; D=0 (0,1,1)(1,0,1): AICc", round(f0$aicc, 2), "nobs", f0$nobs, "LB24", round(lb(f0, 24, 3), 3),
   "; airline: AICc", round(f1$aicc, 2), "nobs", f1$nobs, "LB24", round(lb(f1, 24, 2), 3), "; diferencia", round(f1$aicc - f0$aicc, 2))
# P7 (M7): pronostico en logaritmos
mu <- 6; sh <- 0.15
et("P7-01", "mediana", round(exp(mu), 2), "; media", round(exp(mu + sh^2 / 2), 2), "; intervalo", round(exp(mu - 1.96 * sh), 2), round(exp(mu + 1.96 * sh), 2),
   "; e^mu + sh^2/2 =", round(exp(mu) + sh^2 / 2, 4), "; e^mu +- 1.96 sh =", round(exp(mu) - 1.96 * sh, 2), round(exp(mu) + 1.96 * sh, 2))
# P8 (M8): Nueva Gales del Sur, otras ofensas contra la persona
s <- nsw_offences |> filter(Type == "Other offences against the person"); yo <- tots(s$Month, s$Count)
g1 <- Arima(yo, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12)); g0 <- Arima(yo, order = c(0,1,1), seasonal = list(order = c(0,0,1), period = 12))
d <- Acf(diff(yo), lag.max = 36, plot = FALSE)$acf
et("P8-01", "NSW ofensas: n", length(yo), "desde", format(s$Month[1]), "; nsdiffs seas/ocsb", nsdiffs(yo), nsdiffs(yo, test = "ocsb"),
   "; diff r12 r24 r36", round(d[c(13, 25, 37)], 3), "banda", round(1.96 / sqrt(length(yo) - 1), 3))
et("P8-02", "con D = 1: Theta", round(coef(g1)[[2]], 4), "ee", round(sqrt(g1$var.coef[2, 2]), 4), "AICc", round(g1$aicc, 2), "nobs", g1$nobs,
   "; con D = 0: AICc", round(g0$aicc, 2), "nobs", g0$nobs, "; diferencia", round(g0$aicc - g1$aicc, 2))
# P9 (M9): Victoria, cafes y restaurantes (log), log(dias) con errores airline
s <- aus_retail |> filter(State == "Victoria", Industry == "Cafes, restaurants and takeaway food services"); yv <- tots(s$Month, s$Turnover)
fv <- Arima(log(yv), order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12), xreg = log(monthdays(yv)))
b <- coef(fv)[["xreg"]]; se <- sqrt(fv$var.coef["xreg", "xreg"])
et("P9-01", "Victoria cafes: beta", round(b, 4), "ee", round(se, 4), "t0", round(b / se, 2), "t1", round((b - 1) / se, 2),
   "IC95", round(b - 1.96 * se, 2), round(b + 1.96 * se, 2), "LB24", round(lb(fv, 24, 2), 3))
# P10 (M10)
et("P10-01", "365.25/7 =", round(365.25 / 7, 2), "; terminos de Fourier con K = 10:", 2 * 10, "; m/2 =", round(365.25 / 7 / 2, 2))
