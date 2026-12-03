# Lector C · R4 del capítulo 6 · Módulo 6 (partición temporal y fuga). R 4.6.0, forecast 9.0.2.
# Replica, sin ejecutar el generador del repo, los cinco montajes, la selección sobre 36 modelos y lo que la
# prosa del M6 dice de ellos. No escribe nada en el repo. Uso:  Rscript c_m6.R > c_m6.out
suppressMessages(library(forecast))
cat(R.version.string, "· forecast", as.character(packageVersion("forecast")), "\n\n")
ap <- AirPassengers
y_log <- as.numeric(log(ap)); n_ap <- length(y_log); P <- 13; K <- 5; n_fin <- 24
X <- as.data.frame(embed(y_log, P + 1)); colnames(X) <- c("y", paste0("l", 1:P)); X$t <- (P + 1):n_ap
cols_rez <- paste0("l", 1:P)
dev <- X[1:(nrow(X) - n_fin), ]; fin <- X[(nrow(X) - n_fin + 1):nrow(X), ]
cat(sprintf("filas: %d · desarrollo: %d · bloque final: %d\n", nrow(X), nrow(dev), nrow(fin)))
set.seed(2026); pliegue <- sample(rep(1:K, length.out = nrow(dev)))

vecinos <- function(tr, te, k) sapply(seq_len(nrow(te)), function(i) {
  d <- sqrt(colSums((t(as.matrix(tr[, cols_rez])) - as.numeric(te[i, cols_rez]))^2)); mean(tr$y[order(d)[1:k]]) })
evalua <- function(nombre, predice) {
  e_k <- unlist(lapply(1:K, function(k) dev$y[pliegue == k] - predice(dev[pliegue != k, ], dev[pliegue == k, ])))
  inicio <- floor(nrow(dev) / 2)
  e_o <- unlist(lapply(inicio:(nrow(dev) - 1), function(i) dev$y[i + 1] - predice(dev[1:i, ], dev[i + 1, , drop = FALSE])))
  e_f <- fin$y - predice(dev, fin)
  rk <- sqrt(mean(e_k^2)); ro <- sqrt(mean(e_o^2)); rf <- sqrt(mean(e_f^2))
  c(kfold = rk, origen_movil = ro, bloque_final = rf, opt_kfold = 100 * (1 - rk / rf), opt_om = 100 * (1 - ro / rf))
}
cat("\n[m6-07/08/09] Los cinco montajes: RMSE (k-fold, origen móvil de un paso, bloque final) y optimismo (%)\n")
res <- rbind(
  rezagos = evalua("rezagos", function(tr, te) predict(lm(y ~ . - t, data = tr), te)),
  vecinos1 = evalua("v1", function(tr, te) vecinos(tr, te, 1)),
  vecinos3 = evalua("v3", function(tr, te) vecinos(tr, te, 3)),
  estacionales = evalua("est", function(tr, te) predict(lm(y ~ t + factor(((t - 1) %% 12) + 1), data = tr), te)),
  polinomio = evalua("pol", function(tr, te) predict(lm(y ~ poly(t, 8), data = tr), te)))
print(round(res, 4))
cat("\n  k-fold promete de más (optimismo > 0) en", sum(res[, "opt_kfold"] > 0), "de 5; origen móvil en", sum(res[, "opt_om"] > 0), "de 5\n")
cat("  entre los cuatro con optimismo > 0 del k-fold, el origen móvil también > 0 en:", sum(res[res[, "opt_kfold"] > 0, "opt_om"] > 0), "\n")
cat(sprintf("  optimismo del origen móvil en esos cuatro: de %.1f %% a %.1f %%\n", min(res[res[, "opt_kfold"] > 0, "opt_om"]), max(res[res[, "opt_kfold"] > 0, "opt_om"])))
cat("  en cuáles el origen móvil promete MÁS que el k-fold:", paste(rownames(res)[res[, "opt_om"] > res[, "opt_kfold"] & res[, "opt_kfold"] > 0], collapse = ", "), "\n")
cat(sprintf("  regresión sobre rezagos: k-fold %.1f %% (negativo = se equivoca hacia el lado seguro), origen móvil %.1f %%\n", res["rezagos", "opt_kfold"], res["rezagos", "opt_om"]))
cat(sprintf("  polinomio: real / prometido por el k-fold = %.2f\n", res["polinomio", "bloque_final"] / res["polinomio", "kfold"]))

cat("\n[m6-07] Qué pide el bloque final: sus 24 meses frente al máximo de su mes en el desarrollo\n")
mes_de <- function(t) ((t - 1) %% 12) + 1
max_mes <- tapply(dev$y, mes_de(dev$t), max)
cat("  meses del bloque final sobre el máximo de su mes en el desarrollo:", sum(fin$y > max_mes[as.character(mes_de(fin$t))]), "de", nrow(fin), "\n")
cat("  meses del bloque final sobre el máximo global del desarrollo:", sum(fin$y > max(dev$y)), "\n")
# los que superan el máximo del desarrollo, y de ellos los que además superan todo lo anterior a ellos (incluido el propio bloque)
sobre <- which(fin$y > max(dev$y))
cat("  posiciones (1..24) de los meses del bloque final sobre el máximo global del desarrollo:", sobre, "\n")
cat("  de ellos, por encima de TODO valor anterior (desarrollo y meses previos del bloque):",
    sum(sapply(sobre, function(i) fin$y[i] > max(c(dev$y, fin$y[seq_len(i - 1)])))), "\n")
cat("  de ellos, por encima de todo el desarrollo (sin contar el propio bloque):", length(sobre), "\n")

cat("\n[m6-10..13] Selección sobre 36 modelos SARIMA con d = D = 1\n")
rejilla <- expand.grid(p = 0:2, q = 0:2, P = 0:1, Q = 0:1)
n_val <- 24; n_test <- 24
tr_sel <- subset(ap, start = 1, end = n_ap - n_val - n_test)
val_sel <- as.numeric(ap)[(n_ap - n_val - n_test + 1):(n_ap - n_test)]
test_sel <- as.numeric(ap)[(n_ap - n_test + 1):n_ap]
sel <- lapply(seq_len(nrow(rejilla)), function(i) {
  g <- rejilla[i, ]
  aj <- try(Arima(tr_sel, order = c(g$p, 1, g$q), seasonal = c(g$P, 1, g$Q), lambda = 0), silent = TRUE)
  if (inherits(aj, "try-error")) return(NULL)
  fv <- forecast(aj, h = n_val)
  aj2 <- try(Arima(subset(ap, start = 1, end = n_ap - n_test), order = c(g$p, 1, g$q), seasonal = c(g$P, 1, g$Q), lambda = 0), silent = TRUE)
  rmse_t <- if (inherits(aj2, "try-error")) NA else sqrt(mean((test_sel - as.numeric(forecast(aj2, h = n_test)$mean))^2))
  data.frame(modelo = sprintf("(%d,1,%d)(%d,1,%d)[12]", g$p, g$q, g$P, g$Q), aicc = aj$aicc,
             rmse_val = sqrt(mean((val_sel - as.numeric(fv$mean))^2)), rmse_prueba = rmse_t, ncoef = length(coef(aj)))
})
sel <- do.call(rbind, Filter(Negate(is.null), sel))
cat("  modelos ajustados:", nrow(sel), "\n")
iv <- which.min(sel$rmse_val); ia <- which.min(sel$aicc)
cat(sprintf("  gana en validación: %s · promete %.2f · da %.2f · %.0f %% mayor · coeficientes estimados: %d\n",
            sel$modelo[iv], sel$rmse_val[iv], sel$rmse_prueba[iv], 100 * (sel$rmse_prueba[iv] / sel$rmse_val[iv] - 1), sel$ncoef[iv]))
cat(sprintf("  gana por AICc: %s · promete %.2f en validación · da %.2f · promedio de los 36 en el bloque nuevo: %.2f\n",
            sel$modelo[ia], sel$rmse_val[ia], sel$rmse_prueba[ia], mean(sel$rmse_prueba)))
cat("  el ganador por AICc tiene menor error en el bloque nuevo que el ganador de validación:", sel$rmse_prueba[ia] < sel$rmse_prueba[iv], "\n")
cat("  el ganador por AICc tiene mayor RMSE de validación que el ganador de validación:", sel$rmse_val[ia] > sel$rmse_val[iv], "\n")

cat("\n[m6-12] El ARIMA(0,1,0)(0,1,0)12 no estima coeficientes, pero sí la varianza (cuenta como parámetro en el AIC)\n")
aj <- Arima(tr_sel, order = c(0, 1, 0), seasonal = c(0, 1, 0), lambda = 0)
cat("  coeficientes estimados:", length(coef(aj)), "· sigma2 =", signif(aj$sigma2, 5), "\n")
cat("  df de logLik (parámetros que cuenta el AIC):", attr(logLik(aj), "df"), "\n")
cat(sprintf("  AIC = %.4f ; -2 logL + 2 * 1 = %.4f ; con 0 parámetros sería %.4f\n", aj$aic, -2 * aj$loglik + 2, -2 * aj$loglik))
