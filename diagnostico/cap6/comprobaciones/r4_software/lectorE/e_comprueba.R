# Lector E · ronda R4 del capítulo 6 · comprobaciones de los módulos 9 y 10 (R 4.6.0, forecast 9.0.2)
# Solo lee: Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv y los datos de R base.
# No escribe nada fuera de su carpeta (la salida va a e_comprueba.out).
suppressMessages(library(forecast))
raiz <- "."
d <- read.csv(file.path(raiz, "Htmls_Series", "datos", "trm_mensual_2015-01_2026-06.csv"))
trm <- ts(d$trm, start = c(2015, 1), frequency = 12)
completos <- function(e) e[which(rowSums(!is.na(e)) == ncol(e)), ]
cat("R:", R.version.string, "| forecast", as.character(packageVersion("forecast")), "\n")
cat("TRM n =", length(trm), "\n\n")

# ---------------------------------------------------------------- [m9-winkler]
cat("[m9-winkler] puntaje de Winkler con el observado fijo en 100 (como el simulador)\n")
winkler <- function(y, li, ls, nivel) {
  a <- 1 - nivel / 100
  (ls - li) + (2 / a) * ((li - y) * (y < li) + (y - ls) * (y > ls))
}
y <- 100; centro <- 96                      # centro a un lado del observado (distancia 4)
anchos <- seq(0.5, 40, by = 0.5)
W <- sapply(anchos, function(w) winkler(y, centro - w / 2, centro + w / 2, 95))
cat("  ancho que minimiza W:", anchos[which.min(W)], " (2 * |y - centro| =", 2 * abs(y - centro), ")\n")
cat("  W en el minimo:", min(W), "\n")
W_en <- function(w) winkler(y, centro - w / 2, centro + w / 2, 95)
cat("  estrechar el intervalo 1 unidad (de 4.5 a 3.5, a la IZQUIERDA del minimo, observado fuera) cambia W en:", W_en(3.5) - W_en(4.5), "\n")
cat("  ensancharlo 1 unidad (de 11.5 a 12.5, a la DERECHA del minimo, observado dentro) cambia W en:", W_en(12.5) - W_en(11.5), "\n")
cat("  2/alfa con alfa = 0.05:", 2 / 0.05, "\n")
cat("  ancho 10, observado 106 (una unidad fuera):", winkler(106, 95, 105, 95), "\n")
cat("  cobertura del intervalo (-Inf, Inf):", mean(-Inf <= 100 & 100 <= Inf), "; ancho del intervalo vacio (100, 100) con y = 100:", winkler(100, 100, 100, 95), "\n")
cat("  W con observado 100 y ancho 0 centrado en 96 (el vacio, fuera):", winkler(100, 96, 96, 95), "\n\n")

# ---------------------------------------------------------------- [m9-normalidad]
cat("[m9-normalidad] Shapiro-Wilk, curtosis, asimetria y colas de los residuales\n")
ra <- residuals(Arima(AirPassengers, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0))
rn <- residuals(Arima(Nile, order = c(1, 1, 1)))
rt <- residuals(Arima(trm, order = c(0, 1, 0)))
cat("  Shapiro p: airline", round(shapiro.test(ra)$p.value, 4), "| Nilo", round(shapiro.test(rn)$p.value, 4),
    "| TRM", round(shapiro.test(rt)$p.value, 4), "\n")
z <- (rt - mean(rt)) / sd(rt)
cat("  TRM: n residuales =", length(rt), "| curtosis", round(mean(z^4), 4), "| asimetria", round(mean(z^3), 4), "\n")
cat("  TRM: fuera de +-1.96:", round(100 * mean(abs(z) > 1.96), 4), "% | fuera de +-2.576:", round(100 * mean(abs(z) > 2.576), 4), "%\n")
cat("  TRM: primer residual de Arima(0,1,0):", as.numeric(rt)[1], " (primer valor de la serie:", as.numeric(trm)[1], ")\n")
cat("  curtosis teorica de una normal (momento 4 estandarizado):", integrate(function(x) x^4 * dnorm(x), -Inf, Inf)$value, "\n\n")

# ---------------------------------------------------------------- [m10-hueco]
cat("[m10-hueco] naive frente a naive estacional, h = 12, 37 origenes\n")
en <- completos(tsCV(trm, function(x, h) naive(x, h = h), h = 12, initial = 89))
es <- completos(tsCV(trm, function(x, h) snaive(x, h = h), h = 12, initial = 89))
cat("  origenes completos:", nrow(en), "\n")
cat("  errores identicos a h = 12:", isTRUE(all.equal(c(en[, 12]), c(es[, 12]))), "| max |diferencia| =", max(abs(en[, 12] - es[, 12])), "\n")
cat("  errores identicos a h = 1 :", isTRUE(all.equal(c(en[, 1]), c(es[, 1]))), "\n")
f1 <- naive(trm[1:100] |> ts(start = c(2015, 1), frequency = 12), h = 12)$mean
f2 <- snaive(trm[1:100] |> ts(start = c(2015, 1), frequency = 12), h = 12)$mean
cat("  pronostico a h = 12 desde el origen 100: naive", as.numeric(f1)[12], " snaive", as.numeric(f2)[12], " (y_T =", trm[100], ")\n")
cat("  pronosticos de los 12 horizontes coinciden solo en h = 12:", which(abs(as.numeric(f1) - as.numeric(f2)) < 1e-9), "\n")
dd <- (en[, 12])^2 - (es[, 12])^2
cat("  max |d_i| =", max(abs(dd)), " varianza de d:", var(dd), "\n")
for (est in c("acf", "bartlett")) {
  r <- withCallingHandlers(try(dm.test(en[, 12], es[, 12], h = 12, power = 2, varestimator = est), silent = TRUE),
    warning = function(w) { cat("  AVISO (", est, "): ", conditionMessage(w), "\n", sep = ""); invokeRestart("muffleWarning") })
  cat("  dm.test varestimator =", est, "->", if (inherits(r, "try-error")) paste("ERROR:", trimws(as.character(r))) else paste("p =", r$p.value), "\n")
}
cat("\n")

# ---------------------------------------------------------------- [m10-mase-trm]
cat("[m10-mase-trm] escala del MASE de la TRM y accuracy()\n")
tr <- window(trm, end = c(2022, 6))            # primer entrenamiento (T0 = 90)
cat("  n del primer entrenamiento:", length(tr), "\n")
Q1 <- mean(abs(diff(tr)))
Q12 <- mean(abs(tr[13:90] - tr[1:78]))
cat("  Q (naive a un paso):", round(Q1, 2), "| Q (naive estacional, m = 12):", round(Q12, 2), "| cociente:", round(Q12 / Q1, 3), "\n")
mase_h <- sapply(1:12, function(h) mean(abs(en[, h])) / Q1)
cat("  MASE del naive por horizonte: h = 1:", round(mase_h[1], 4), " h = 12:", round(mase_h[12], 4), "\n")
fc <- naive(tr, h = 12)
prueba <- window(trm, start = c(2022, 7), end = c(2023, 6))
a_def <- accuracy(fc, prueba)["Test set", "MASE"]
a_d1 <- accuracy(fc, prueba, d = 1, D = 0)["Test set", "MASE"]
cat("  accuracy() por defecto, MASE:", round(a_def, 4), "| con d = 1, D = 0:", round(a_d1, 4), "| cociente:", round(a_d1 / a_def, 3), "\n")
cat("  MAE de la prueba / Q12 =", round(mean(abs(prueba - fc$mean)) / Q12, 4), "| / Q1 =", round(mean(abs(prueba - fc$mean)) / Q1, 4), "\n")
cat("  frequency(trm) =", frequency(trm), "\n\n")

# ---------------------------------------------------------------- [m10-auto]
cat("[m10-auto] cuantos modelos prueba auto.arima (busqueda escalonada) sobre la TRM\n")
n_modelos <- numeric(0)
for (T in 90:126) {                         # los 37 origenes del caso de la TRM
  x <- window(trm, end = time(trm)[T])
  out <- capture.output(fit <- auto.arima(x, trace = TRUE))
  n_modelos <- c(n_modelos, sum(grepl("^\\s*ARIMA", out) & !grepl("Best model", out)))
}
cat("  modelos probados por origen (busqueda escalonada, 37 origenes): minimo", min(n_modelos), "| maximo", max(n_modelos),
    "| mediana", median(n_modelos), "\n")
cat("  (con stepwise = FALSE)\n")
out <- capture.output(fit <- auto.arima(window(trm, end = time(trm)[90]), trace = TRUE, stepwise = FALSE, approximation = FALSE))
cat("  origen T = 90, no escalonada: modelos probados =", sum(grepl("^\\s*ARIMA", out) & !grepl("Best model", out)), "\n\n")

# ---------------------------------------------------------------- [nilo]
cat("[nilo] partición y fechas\n")
cat("  anios:", start(Nile)[1], "-", end(Nile)[1], "| n =", length(Nile), "| entrenamiento hasta 1950: n =", length(window(Nile, end = 1950)),
    "| prueba:", length(window(Nile, start = 1951)), "\n")
cat("  posicion de 1899:", which(time(Nile) == 1899), "| 1951 - 1899 =", 1951 - 1899, "\n")
tr <- window(Nile, end = 1950); te <- window(Nile, start = 1951)
rm <- function(p) round(sqrt(mean((as.numeric(te) - as.numeric(p))^2)), 4)
rn_ <- rm(rep(tail(tr, 1), 20)); rd <- rm(rwf(tr, h = 20, drift = TRUE)$mean)
cat("  RMSE naive:", rn_, " deriva:", rd, " ventaja de la deriva sobre el naive (%):", round(100 * (rn_ - rd) / rn_, 4), "\n")
cat("  Shapiro del ARIMA(1,1,1) del Nilo (default CSS-ML):", round(shapiro.test(residuals(Arima(Nile, order = c(1, 1, 1))))$p.value, 4), "\n")
