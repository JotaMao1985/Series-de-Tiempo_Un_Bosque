# Lector A · R4 del capitulo 6 · c6-m1-15: «en el Capitulo 5 el airline pasaba Ljung-Box, era el minimo de AICc de su
# familia y aun asi quedaba cuarto en la comparacion sobre los ultimos veinticuatro meses».
# Reproduce con el mismo codigo del Modulo 11 del capitulo 5 (registrado en c5-m11-04) la particion de 24 meses y,
# aparte, el AICc de la rejilla de los 36 modelos del Modulo 6 del capitulo 5 (c5-m6-06) acotada a los ordenes
# (p, q, P, Q) con p, q, P, Q en 0..2 y d = D = 1, m = 12 sobre log(AirPassengers).
# R 4.6.0, forecast 9.0.2. No lee ni escribe nada del repo. Uso: Rscript a_cap5_cuarto.R > a_cap5_cuarto.out 2>&1
suppressMessages(library(forecast))
options(warn = 1)
cat(R.version.string, "· forecast", as.character(packageVersion("forecast")), "\n")
apb <- AirPassengers; ap <- log(apb)
ent <- window(ap, end = c(1958, 12)); obs <- as.numeric(window(apb, start = c(1959, 1)))
mediana <- function(p) exp(as.numeric(p))
pron <- list(
  ets_log  = mediana(forecast(ets(ent), h = 24)$mean),
  armonica = mediana(forecast(auto.arima(ent, xreg = fourier(ent, K = 6), seasonal = FALSE,
                                         stepwise = FALSE, approximation = FALSE),
                              xreg = fourier(ent, K = 6, h = 24))$mean),
  stl      = mediana(forecast(stlm(ent, s.window = "periodic", method = "arima"), h = 24)$mean),
  sarima   = mediana(forecast(Arima(ent, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12)), h = 24)$mean))
metricas <- function(p) { e <- obs - p
  c(rmse = sqrt(mean(e^2)), mae = mean(abs(e)), mape = 100 * mean(abs(e / obs))) }
tab <- round(t(sapply(pron, metricas)), 2)
print(tab)
for (m in colnames(tab)) cat(sprintf("posicion del sarima por %s (1 = menor error): %d de %d\n", m, rank(tab[, m])[["sarima"]], nrow(tab)))

cat("\nAICc del airline frente a otros ordenes (p, q, P, Q) en 0..2 con d = D = 1, log(AirPassengers) completo\n")
res <- NULL
for (p in 0:2) for (q in 0:2) for (P in 0:2) for (Q in 0:2) {
  f <- try(suppressWarnings(Arima(ap, order = c(p, 1, q), seasonal = list(order = c(P, 1, Q), period = 12))), silent = TRUE)
  if (!inherits(f, "try-error")) res <- rbind(res, data.frame(p, q, P, Q, aicc = f$aicc, bic = f$bic))
}
res <- res[order(res$aicc), ]
cat("modelos ajustados:", nrow(res), "\n")
print(head(res, 4), row.names = FALSE)
cat("el airline (0,1,1)(0,1,1) es el minimo de AICc de esta rejilla:", with(res[1, ], p == 0 && q == 1 && P == 0 && Q == 1), "\n")
