# Diagnóstico cap. 6 · series candidatas para la práctica que falta (§7 de ejercicios.md).
# Ninguna aparece en la práctica (ejercicio-guiado ni quiz) de los caps. 1–5
# (ejercicios_series_usadas.out). Para cada una, con 60 orígenes de ventana expansiva:
#   (B) M2  · RMSE y MAE por origen móvil de media, naïve, naïve estacional y deriva: quién gana
#   (C) M3  · en cuántos orígenes RMSE y MAE nombran ganadores distintos entre las dos mejores referencias
#   (A) M1  · RMSE de los residuales del modelo ajustado con toda la serie frente al RMSE de pronóstico
#             por origen móvil, y la razón fuera/dentro en 11 cortes (mín, máx, cuántos < 1)
#   (E1) M7, M8, M10 · partición única (los últimos h) frente al origen móvil: orden de snaive,
#             modelo, media y naïve; DM modelo vs snaive en h = 1, h/2, h
#   (E2) M4, M5 · variación de la serie (máx/mín − 1), MAPE y MASE de la media sobre los últimos 2h
#   (E3) M9 · cobertura empírica del modelo y del naïve al 50, 80 y 95 % y Shapiro de los residuales
#   (F) M6  · k-fold aleatorio y origen móvil de un paso frente a bloque final sobre los rezagos (regresión, 3 vecinos, polinomio 8)
# Modelo: airline (0,1,1)(0,1,1)_m con lambda = 0 si la serie es estacional y positiva;
# ARIMA(0,1,1) si no lo es. Sin auto.arima, para que el barrido dure poco.
#   Rscript diagnostico/cap6/diag/ejercicios_series_candidatas.R > diagnostico/cap6/diag/ejercicios_series_candidatas.out 2>&1
suppressPackageStartupMessages({ library(forecast); library(fpp3) })
set.seed(2026)
r4 <- function(x) round(as.numeric(x), 4)
a_ts <- function(tb, var, freq) { d <- tb |> as_tibble(); v <- d[[var]]
  i <- d[[tsibble::index_var(tb)]]; st <- if (freq == 12) c(lubridate::year(min(i)), lubridate::month(min(i))) else
    if (freq == 4) c(lubridate::year(min(i)), lubridate::quarter(min(i))) else c(lubridate::year(min(i)), 1)
  ts(v, start = st, frequency = freq) }
C <- list(
  gas          = list(y = forecast::gas, nota = "forecast::gas, producción mensual de gas en Australia 1956–1995"),
  cerveza      = list(y = a_ts(aus_production, "Beer", 4), nota = "aus_production, Beer (trimestral 1956–2010)"),
  electricidad = list(y = a_ts(aus_production, "Electricity", 4), nota = "aus_production, Electricity (trimestral 1956–2010)"),
  suv          = list(y = a_ts(filter(aus_vehicle_sales, Type == "SUV"), "Count", 12), nota = "aus_vehicle_sales, SUV (mensual)"),
  pasajeros    = list(y = a_ts(filter(aus_vehicle_sales, Type == "Passenger"), "Count", 12), nota = "aus_vehicle_sales, Passenger (mensual)"),
  nac_vic      = list(y = a_ts(filter(aus_births, State == "VIC"), "Births", 12), nota = "aus_births, Victoria (mensual 1975–2021)"),
  hurtos       = list(y = a_ts(filter(nsw_offences, Type == "Theft"), "Count", 12), nota = "nsw_offences, Theft (mensual)"),
  japon        = list(y = a_ts(filter(aus_arrivals, Origin == "Japan"), "Arrivals", 4), nota = "aus_arrivals, Japan (trimestral 1981–2012)"),
  consumo      = list(y = a_ts(us_change, "Consumption", 4), nota = "us_change, Consumption (variación % trimestral; cruza el cero)"),
  oro          = list(y = ts(na.interp(forecast::gold)), nota = "forecast::gold, oro diario (34 NA interpolados)")
)
for (k in names(C)) { y <- C[[k]]$y; C[[k]]$y <- if (any(is.na(y))) na.omit(y) else y }

ajusta <- function(y) { m <- frequency(y); pos <- all(y > 0)
  if (m > 1) function(x, h, lv = c(80, 95)) forecast(Arima(x, order = c(0,1,1), seasonal = c(0,1,1), lambda = if (pos) 0 else NULL), h = h, level = lv)
  else function(x, h, lv = c(80, 95)) forecast(Arima(x, order = c(0,1,1)), h = h, level = lv) }
ben <- list(media = function(x, h) meanf(x, h = h), naive = function(x, h) naive(x, h = h),
            snaive = function(x, h) snaive(x, h = h), deriva = function(x, h) rwf(x, h = h, drift = TRUE))
om <- function(y, f, T0, h) t(sapply(T0:(length(y) - h), function(T)
  as.numeric(y)[(T + 1):(T + h)] - as.numeric(f(subset(y, end = T), h)$mean)))

for (k in names(C)) {
  y <- C[[k]]$y; m <- frequency(y); n <- length(y); h <- if (m == 12) 12 else if (m == 4) 8 else 5
  T0 <- n - h - 59
  cat("\n================", k, "·", C[[k]]$nota, "\n")
  cat(sprintf("n %d · m %d · h %d · T0 %d · 60 orígenes · mín %.2f · máx %.2f · variación máx/mín − 1 = %s · cruza el cero: %s\n",
      n, m, h, T0, min(y), max(y), if (min(y) > 0) sprintf("%.1f %%", 100 * (max(y) / min(y) - 1)) else "—", any(y <= 0)))
  usa <- if (m > 1) ben else ben[c("media", "naive", "deriva")]
  E <- lapply(usa, function(f) om(y, f, T0, h))
  rm <- sapply(E, function(e) sqrt(mean(e^2))); ma <- sapply(E, function(e) mean(abs(e)))
  cat("(B) RMSE:", paste(names(sort(rm)), r4(sort(rm)), collapse = " < "), "\n    MAE: ", paste(names(sort(ma)), r4(sort(ma)), collapse = " < "), "\n")
  top <- names(sort(rm))[1:2]
  rmo <- sapply(E[top], function(e) sqrt(rowMeans(e^2))); mao <- sapply(E[top], function(e) rowMeans(abs(e)))
  dis <- sum((rmo[, 1] < rmo[, 2]) != (mao[, 1] < mao[, 2]))
  cat(sprintf("(C) %s frente a %s: RMSE y MAE nombran ganadores distintos en %d de 60 orígenes; ganador agregado RMSE %s, MAE %s\n",
      top[1], top[2], dis, names(which.min(rm[top])), names(which.min(ma[top]))))
  if (m > 1) { pares <- combn(names(usa), 2); best <- NULL
    for (j in seq_len(ncol(pares))) { a <- pares[1, j]; b <- pares[2, j]
      d <- sum((sqrt(rowMeans(E[[a]]^2)) < sqrt(rowMeans(E[[b]]^2))) != (rowMeans(abs(E[[a]])) < rowMeans(abs(E[[b]]))))
      if (is.null(best) || d > best$d) best <- list(a = a, b = b, d = d) }
    cat(sprintf("    el par de referencias con más desacuerdos: %s frente a %s, %d de 60\n", best$a, best$b, best$d)) }
  f <- ajusta(y)
  fit <- if (m > 1) Arima(y, order = c(0,1,1), seasonal = c(0,1,1), lambda = if (all(y > 0)) 0 else NULL) else Arima(y, order = c(0,1,1))
  Em <- om(y, f, T0, h); res <- sqrt(mean(residuals(fit, type = "response")^2, na.rm = TRUE))
  cortes <- round(seq(T0, n - h, length.out = 11))
  raz <- sapply(cortes, function(T) { ft <- if (m > 1) Arima(subset(y, end = T), order = c(0,1,1), seasonal = c(0,1,1), lambda = if (all(y > 0)) 0 else NULL) else Arima(subset(y, end = T), order = c(0,1,1))
    e <- as.numeric(y)[(T + 1):(T + h)] - as.numeric(forecast(ft, h = h)$mean)
    sqrt(mean(e^2)) / sqrt(mean(residuals(ft, type = "response")^2, na.rm = TRUE)) })
  cat(sprintf("(A) modelo %s: RMSE residuales (serie completa) %.4f · RMSE origen móvil %.4f · razón %.2f · 11 cortes: mín %.2f, máx %.2f, cortes < 1: %d\n",
      if (m > 1) "airline" else "ARIMA(0,1,1)", res, sqrt(mean(Em^2)), sqrt(mean(Em^2)) / res, min(raz), max(raz), sum(raz < 1)))
  ref <- if (m > 1) "snaive" else "naive"
  todos <- c(E, list(modelo = Em)); rmt <- sapply(todos, function(e) sqrt(mean(e^2)))
  trp <- subset(y, end = n - h); tep <- as.numeric(y)[(n - h + 1):n]
  part <- sapply(c(usa, list(modelo = f)), function(g) sqrt(mean((tep - as.numeric(g(trp, h)$mean))^2)))
  cat("(E1) partición única (últimos", h, "):", paste(names(sort(part)), r4(sort(part)), collapse = " < "), "\n     origen móvil:           ",
      paste(names(sort(rmt)), r4(sort(rmt)), collapse = " < "), "\n")
  gana <- 100 * mean(sqrt(rowMeans(Em^2)) < sqrt(rowMeans(E[[ref]]^2)))
  dm <- sapply(unique(c(1, h %/% 2, h)), function(hh) { p <- try(dm.test(Em[, hh], E[[ref]][, hh], h = hh, power = 2, varestimator = "bartlett"), silent = TRUE)
    if (inherits(p, "try-error")) NA else p$p.value })
  cat(sprintf("     modelo frente a %s: gana en %.1f %% de los orígenes; DM (Bartlett) p en h = %s: %s\n", ref, gana,
      paste(unique(c(1, h %/% 2, h)), collapse = ", "), paste(r4(dm), collapse = ", ")))
  h2 <- 2 * h; tr2 <- subset(y, end = n - h2); te2 <- as.numeric(y)[(n - h2 + 1):n]; e2 <- te2 - mean(tr2)
  Q <- if (m > 1) mean(abs(diff(as.numeric(tr2), lag = m))) else mean(abs(diff(as.numeric(tr2))))
  cat(sprintf("(E2) media sobre los últimos %d: MAPE %s · MASE %.4f\n", h2, if (all(te2 > 0)) sprintf("%.2f %%", 100 * mean(abs(e2 / te2))) else "— (prueba con ceros o negativos)", mean(abs(e2)) / Q))
  cob <- function(g) { niv <- c(50, 80, 95); sapply(niv, function(lv) { D <- c()
    for (T in seq(T0, n - h, by = 3)) { fc <- g(subset(y, end = T), h, lv); r <- as.numeric(y)[(T + 1):(T + h)]
      D <- c(D, r >= fc$lower[, 1] & r <= fc$upper[, 1]) }; round(100 * mean(D), 1) }) }
  gn <- function(x, hh, lv) naive(x, h = hh, level = lv)
  sh <- shapiro.test(as.numeric(na.omit(residuals(fit)))[1:min(5000, length(na.omit(residuals(fit))))])$p.value
  cat(sprintf("(E3) cobertura (orígenes de 3 en 3) al 50/80/95 %%: modelo %s · naïve %s · Shapiro p residuales %.4f\n",
      paste(cob(f), collapse = "/"), paste(cob(gn), collapse = "/"), sh))
  if (all(y > 0)) {
    P <- if (m > 1) m + 1 else 5; yl <- as.numeric(log(y)); X <- as.data.frame(embed(yl, P + 1))
    colnames(X) <- c("y", paste0("l", 1:P)); X$t <- (P + 1):length(yl); nf <- 2 * h
    dev <- X[1:(nrow(X) - nf), ]; fin <- X[(nrow(X) - nf + 1):nrow(X), ]; pl <- sample(rep(1:5, length.out = nrow(dev))); cr <- paste0("l", 1:P)
    vec <- function(tr, te, kk) sapply(seq_len(nrow(te)), function(i) { d <- sqrt(colSums((t(as.matrix(tr[, cr])) - as.numeric(te[i, cr]))^2)); mean(tr$y[order(d)[1:kk]]) })
    mont <- list(rezagos = function(tr, te) predict(lm(y ~ . - t, data = tr), te), vecinos3 = function(tr, te) vec(tr, te, 3),
                 polinomio8 = function(tr, te) predict(lm(y ~ poly(t, 8), data = tr), te))
    op <- sapply(mont, function(g) { ek <- unlist(lapply(1:5, function(kk) dev$y[pl == kk] - g(dev[pl != kk, ], dev[pl == kk, ])))
      ef <- fin$y - g(dev, fin)
      ini <- floor(nrow(dev) / 2); eo <- sapply(ini:(nrow(dev) - 1), function(i) dev$y[i + 1] - g(dev[1:i, ], dev[i + 1, , drop = FALSE]))
      c(kfold = sqrt(mean(ek^2)), movil = sqrt(mean(eo^2)), final = sqrt(mean(ef^2)), optimismo = 100 * (1 - sqrt(mean(ek^2)) / sqrt(mean(ef^2)))) })
    cat("(F) log, rezagos 1..", P, ", bloque final de ", nf, ": ", paste(sprintf("%s k-fold %.4f / móvil 1 paso %.4f / final %.4f (optimismo k-fold %+.1f %%)", colnames(op), op[1, ], op[2, ], op[3, ], op[4, ]), collapse = " · "), "\n", sep = "")
  }
}
