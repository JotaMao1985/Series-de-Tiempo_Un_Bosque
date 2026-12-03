# Lector A · R4 del capítulo 6 · comprobaciones por ejecución de los Módulos 1 y 2
# (R 4.6.0, forecast 9.0.2). No lee nada del repo (AirPassengers viene de R base) y no escribe nada.
# Uso: Rscript a_comprueba.R > a_comprueba.out 2>&1
suppressMessages(library(forecast))
options(warn = 1)
cat(R.version.string, "· forecast", as.character(packageVersion("forecast")), "\n")

tr <- window(AirPassengers, end = c(1958, 12))
te <- window(AirPassengers, start = c(1959, 1))
fit <- Arima(AirPassengers, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0)

cat("\n[m1-05] accuracy(fit) con un solo argumento y con prueba\n")
av <- character(0)
a1 <- withCallingHandlers(accuracy(fit),
  warning = function(w) { av <<- c(av, paste("AVISO:", conditionMessage(w))); invokeRestart("muffleWarning") },
  message = function(m) { av <<- c(av, paste("MENSAJE:", conditionMessage(m))); invokeRestart("muffleMessage") })
cat("filas de accuracy(fit):", paste(rownames(a1), collapse = " | "), "\n")
cat("avisos o mensajes al llamar accuracy(fit):", if (length(av)) paste(av, collapse = " ; ") else "ninguno", "\n")
fc <- forecast(Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = 24)
a2 <- withCallingHandlers(accuracy(fc, te),
  warning = function(w) { av <<- c(av, paste("AVISO:", conditionMessage(w))); invokeRestart("muffleWarning") })
cat("filas de accuracy(fc, te):", paste(rownames(a2), collapse = " | "), "\n")
cat("filas de accuracy(fc) sin prueba:", paste(rownames(accuracy(fc)), collapse = " | "), "\n")
cat(sprintf("RMSE de la fila Training set de accuracy(fit) = %.4f ; sqrt(mean((x - fitted)^2)) = %.4f\n",
            a1["Training set", "RMSE"], sqrt(mean((as.numeric(AirPassengers) - as.numeric(fitted(fit)))^2))))
cat(sprintf("RMSE fila Test set = %.4f ; Training set del objeto de pronostico = %.4f ; razon = %.3f\n",
            a2["Test set", "RMSE"], a2["Training set", "RMSE"], a2["Test set", "RMSE"] / a2["Training set", "RMSE"]))

cat("\n[m1-16/17] 144 residuales, 13 de arranque\n")
r <- as.numeric(AirPassengers) - as.numeric(fitted(fit))
cat(sprintf("n = %d ; NA en fitted: %d ; RMSE con los 144: %.4f ; sin los 13 primeros: %.4f\n",
            length(r), sum(is.na(fitted(fit))), sqrt(mean(r^2)), sqrt(mean(r[-(1:13)]^2))))

cat("\n[m1-15] Ljung-Box del airline con 24 rezagos y 2 parametros descontados\n")
lb <- Box.test(residuals(fit), lag = 24, type = "Ljung-Box", fitdf = 2)
cat(sprintf("Q = %.4f, gl = %d, p = %.4f\n", lb$statistic, lb$parameter, lb$p.value))

cat("\n[m1-19/20/21/22] razon (1 + k/n)/(1 - k/n) y la regresion por minimos cuadrados\n")
razon <- function(k, n) (1 + k / n) / (1 - k / n)
cat(sprintf("k = 2, n = 144: %.4f (raiz %.4f) ; k = 20, n = 60: %.4f\n",
            razon(2, 144), sqrt(razon(2, 144)), razon(20, 60)))
cat(sprintf("razon creciente en k (k = 2, 5, 10, 20 con n = 60): %s ; decreciente en n (n = 30, 60, 144 con k = 5): %s\n",
            paste(sprintf("%.4f", sapply(c(2, 5, 10, 20), razon, n = 60)), collapse = " "),
            paste(sprintf("%.4f", sapply(c(30, 60, 144), function(n) razon(5, n))), collapse = " ")))
set.seed(20261203)
sim <- function(n, k, B = 20000) {
  # diseno aleatorio: k - 1 regresores N(0,1) mas la constante; la observacion nueva tiene regresores de la misma ley
  ssr <- numeric(B); err <- numeric(B)
  for (b in 1:B) {
    X <- cbind(1, matrix(rnorm(n * (k - 1)), n, k - 1)); beta <- rep(1, k)
    y <- X %*% beta + rnorm(n); bh <- solve(crossprod(X), crossprod(X, y))
    ssr[b] <- sum((y - X %*% bh)^2)
    x0 <- c(1, rnorm(k - 1)); y0 <- sum(x0 * beta) + rnorm(1)
    err[b] <- (y0 - sum(x0 * bh))^2
  }
  c(ssr_n = mean(ssr) / n, nuevo = mean(err))
}
for (par in list(c(60, 5), c(60, 20), c(144, 2))) {
  s <- sim(par[1], par[2], B = if (par[1] == 144) 40000 else 20000)
  cat(sprintf("n = %d, k = %d (sigma^2 = 1): E[SSR/n] simulado %.4f frente a 1 - k/n = %.4f ; E[error nuevo^2] simulado %.4f frente a 1 + k/n = %.4f\n",
              par[1], par[2], s["ssr_n"], 1 - par[2] / par[1], s["nuevo"], 1 + par[2] / par[1]))
}
# apalancamiento exacto 1 + x0'(X'X)^{-1}x0 en una tendencia lineal y en una coseno de periodo 12, n = 144
n <- 144; t <- 1:n
lev <- function(X, x0) as.numeric(t(x0) %*% solve(crossprod(X)) %*% x0)
Xl <- cbind(1, t); l1 <- lev(Xl, c(1, n + 1)); l12 <- lev(Xl, c(1, n + 12)); lm_en <- mean(sapply(t, function(s) lev(Xl, c(1, s))))
cat(sprintf("tendencia lineal, k = 2: factor exacto a 1 paso = %.4f (Cryer: 1 + 1/n + 3(n+1)^2/[n(n^2-1)] = %.4f ; 1 + 4/n = %.4f) ; a 12 pasos = %.4f ; media dentro de la muestra = %.4f = k/n = %.4f\n",
            1 + l1, 1 + 1 / n + 3 * (n + 1)^2 / (n * (n^2 - 1)), 1 + 4 / n, 1 + l12, lm_en, 2 / n))
Xc <- cbind(1, cos(2 * pi * t / 12), sin(2 * pi * t / 12)); lc <- lev(Xc, c(1, cos(2 * pi * (n + 1) / 12), sin(2 * pi * (n + 1) / 12)))
cat(sprintf("tendencia coseno de periodo 12, k = 3: factor exacto a 1 paso = %.4f ; 1 + k/n = %.4f ; Cryer: 1 + 3/n = %.4f\n",
            1 + lc, 1 + 3 / n, 1 + 3 / n))

cat("\n[m1-22] razon medida de RMSE en AirPassengers con 61 origenes (initial = 71)\n")
f_sarima <- function(y, h) forecast(Arima(y, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = h)
E <- tsCV(AirPassengers, f_sarima, h = 12, initial = 71)
E <- E[which(rowSums(!is.na(E)) == ncol(E)), ]
rm_fuera <- sqrt(mean(E^2)); rm_dentro <- accuracy(fit)["Training set", "RMSE"]
cat(sprintf("origenes completos = %d ; RMSE fuera de muestra (pooled h = 1..12) = %.4f ; RMSE de residuales = %.4f ; razon = %.4f\n",
            nrow(E), rm_fuera, rm_dentro, rm_fuera / rm_dentro))

cat("\n[m2-03..06] formulas de los cuatro metodos\n")
m <- 12; h <- 1:48
cat("ceiling(h/m) == floor((h-1)/m) + 1 para h = 1..48:", all(ceiling(h / m) == floor((h - 1) / m) + 1), "\n")
Tn <- length(tr); y <- as.numeric(tr)
f_media <- rep(mean(y), 24); f_naive <- rep(y[Tn], 24)
f_sn <- sapply(1:24, function(hh) y[Tn + hh - m * ceiling(hh / m)])
f_der <- y[Tn] + (1:24) * (y[Tn] - y[1]) / (Tn - 1)
cat("a mano frente a meanf/naive/snaive/rwf(drift): ",
    paste(c(isTRUE(all.equal(f_media, as.numeric(meanf(tr, h = 24)$mean))),
            isTRUE(all.equal(f_naive, as.numeric(naive(tr, h = 24)$mean))),
            isTRUE(all.equal(f_sn, as.numeric(snaive(tr, h = 24)$mean))),
            isTRUE(all.equal(f_der, as.numeric(rwf(tr, h = 24, drift = TRUE)$mean)))), collapse = " "), "\n")

cat("\n[m2-07/08/09/10] los cuatro metodos frente a su ARIMA\n")
pm <- function(a, b) max(abs(as.numeric(a$mean) - as.numeric(b$mean)))
cat(sprintf("max |diferencia| de pronosticos puntuales, h = 1..24: media/Arima(0,0,0) %.2e ; naive/Arima(0,1,0) %.2e ; snaive/Arima(0,0,0)(0,1,0)12 %.2e ; deriva/Arima(0,1,0) con deriva %.2e\n",
            pm(meanf(tr, h = 24), forecast(Arima(tr, order = c(0, 0, 0)), h = 24)),
            pm(naive(tr, h = 24), forecast(Arima(tr, order = c(0, 1, 0)), h = 24)),
            pm(snaive(tr, h = 24), forecast(Arima(tr, order = c(0, 0, 0), seasonal = c(0, 1, 0)), h = 24)),
            pm(rwf(tr, h = 24, drift = TRUE), forecast(Arima(tr, order = c(0, 1, 0), include.drift = TRUE), h = 24))))
sem <- function(fc, hh) as.numeric(fc$upper[hh, "95%"] - fc$mean[hh])
cat(sprintf("semiancho 95%% del naive: h = 1, 4, 12, 24 -> razon con h = 1: %s ; sqrt(h): %s\n",
            paste(sprintf("%.4f", sapply(c(1, 4, 12, 24), function(hh) sem(naive(tr, h = 24), hh) / sem(naive(tr, h = 24), 1))), collapse = " "),
            paste(sprintf("%.4f", sqrt(c(1, 4, 12, 24))), collapse = " ")))
cat(sprintf("semiancho 95%% de Arima(0,1,0): razon h = 24 / h = 1: %.4f (sqrt(24) = %.4f) ; de Arima(0,0,0): %.4f\n",
            sem(forecast(Arima(tr, order = c(0, 1, 0)), h = 24), 24) / sem(forecast(Arima(tr, order = c(0, 1, 0)), h = 24), 1), sqrt(24),
            sem(forecast(Arima(tr, order = c(0, 0, 0)), h = 24), 24) / sem(forecast(Arima(tr, order = c(0, 0, 0)), h = 24), 1)))
sn <- snaive(tr, h = 24)
cat(sprintf("semiancho 95%% del naive estacional: razon h = 13 / h = 1: %.4f (sqrt(2) = %.4f) ; h = 24 / h = 12: %.4f\n",
            sem(sn, 13) / sem(sn, 1), sqrt(2), sem(sn, 24) / sem(sn, 12)))
mf <- meanf(tr, h = 24); ar0 <- forecast(Arima(tr, order = c(0, 0, 0)), h = 24)
cat(sprintf("semiancho 95%% de meanf: h = 1 %.2f, h = 24 %.2f (constante: %s) ; de Arima(0,0,0): %.2f ; razon meanf/Arima = %.4f ; sqrt(1 + 1/T) = %.4f ; cociente t(T-1)/z = %.4f\n",
            sem(mf, 1), sem(mf, 24), isTRUE(all.equal(sem(mf, 1), sem(mf, 24))), sem(ar0, 1), sem(mf, 1) / sem(ar0, 1),
            sqrt(1 + 1 / Tn), qt(0.975, Tn - 1) / qnorm(0.975)))
rd <- rwf(tr, h = 24, drift = TRUE); ad <- forecast(Arima(tr, order = c(0, 1, 0), include.drift = TRUE), h = 24)
cat(sprintf("deriva h = 24: semiancho de rwf %.2f frente a Arima %.2f ; razon %.4f ; sqrt(1 + h/(T-1)) = %.4f\n",
            sem(rd, 24), sem(ad, 24), sem(rd, 24) / sem(ad, 24), sqrt(1 + 24 / (Tn - 1))))
cat(sprintf("semiancho de la deriva en h = 1 y h = 24 dividido entre el del naive: %.4f %.4f (Tabla 5.2: sqrt(1 + h/(T-1)) = %.4f %.4f)\n",
            sem(rd, 1) / sem(naive(tr, h = 24), 1), sem(rd, 24) / sem(naive(tr, h = 24), 24), sqrt(1 + 1 / (Tn - 1)), sqrt(1 + 24 / (Tn - 1))))

cat("\n[m2-12] la tabla de los cuatro metodos sobre 1959-1960\n")
refs <- list(Media = meanf(tr, h = 24), Naive = naive(tr, h = 24), `Naive estacional` = snaive(tr, h = 24), Deriva = rwf(tr, h = 24, drift = TRUE))
tab <- t(sapply(refs, function(f) accuracy(f, te)["Test set", c("RMSE", "MAE", "MAPE")]))
print(round(tab, 2))
cat("el menor RMSE es el de:", rownames(tab)[which.min(tab[, "RMSE"])], "\n")

cat("\n[m2-02] cuantos parametros estima cada metodo (modelo ajustado)\n")
cat("naive: parametros de coeficiente en Arima(0,1,0):", length(coef(Arima(tr, order = c(0, 1, 0)))), "\n")
cat("snaive: Arima(0,0,0)(0,1,0)12:", length(coef(Arima(tr, order = c(0, 0, 0), seasonal = c(0, 1, 0)))), "\n")
cat("media: Arima(0,0,0) con media, coeficientes:", paste(names(coef(Arima(tr, order = c(0, 0, 0)))), collapse = ","), "\n")
cat("deriva: Arima(0,1,0) con deriva:", paste(names(coef(Arima(tr, order = c(0, 1, 0), include.drift = TRUE))), collapse = ","), "\n")

cat("\n[m1-23] la formula 1 + k/n solo vale si el modelo es correcto: tendencia lineal ajustada a una media cuadratica\n")
set.seed(20261203)
B <- 20000; n <- 144; t <- 1:n; X <- cbind(1, t)
err_ok <- numeric(B); err_mal <- numeric(B)
for (b in 1:B) {
  e <- rnorm(n); e0 <- rnorm(1)
  y_ok <- 1 + 0.01 * t + e;  y0_ok <- 1 + 0.01 * (n + 1) + e0
  y_mal <- 2e-4 * t^2 + e;   y0_mal <- 2e-4 * (n + 1)^2 + e0
  bh <- solve(crossprod(X), crossprod(X, y_ok)); err_ok[b] <- (y0_ok - sum(c(1, n + 1) * bh))^2
  bm <- solve(crossprod(X), crossprod(X, y_mal)); err_mal[b] <- (y0_mal - sum(c(1, n + 1) * bm))^2
}
cat(sprintf("n = 144, k = 2, sigma^2 = 1: modelo correcto (lineal), error de la observacion siguiente: %.4f (1 + 4/n = %.4f) ; modelo incorrecto (media cuadratica): %.4f\n",
            mean(err_ok), 1 + 4 / n, mean(err_mal)))

cat("\n[m1-25] la penalizacion del AIC y el logaritmo de la razon del paso 4\n")
for (par in list(c(2, 144), c(5, 144), c(2, 60), c(5, 60), c(20, 60))) {
  k <- par[1]; n <- par[2]
  cat(sprintf("k = %2d, n = %3d: log((1 + k/n)/(1 - k/n)) = %.5f ; 2k/n (penalizacion del AIC por observacion, (n + 2k)/n - 1) = %.5f\n",
              k, n, log((1 + k / n) / (1 - k / n)), 2 * k / n))
}

cat("\n[m2-13] el SARIMA frente a la media en AirPassengers, prueba 1959-1960\n")
fc_air <- forecast(Arima(tr, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = 24)
cat(sprintf("RMSE del airline: %.4f ; RMSE de la media: %.4f ; RMSE del naive estacional: %.4f\n",
            accuracy(fc_air, te)["Test set", "RMSE"], accuracy(meanf(tr, h = 24), te)["Test set", "RMSE"], accuracy(snaive(tr, h = 24), te)["Test set", "RMSE"]))
