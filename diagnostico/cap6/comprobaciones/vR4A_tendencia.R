# Verificador A · R4 cap. 6: ¿la tendencia con indicadoras «no llega» al bloque final (c6-m6-60)?
y <- as.numeric(log(AirPassengers)); P <- 13; X <- as.data.frame(embed(y, P + 1)); colnames(X) <- c("y", paste0("l", 1:P))
X$t <- (P + 1):length(y); dev <- X[1:(nrow(X) - 24), ]; fin <- X[(nrow(X) - 23):nrow(X), ]
m <- lm(y ~ t + factor(((t - 1) %% 12) + 1), data = dev); pr <- predict(m, fin); e <- fin$y - pr
cat("tendencia + indicadoras: meses del bloque final sobrepronosticados:", sum(e < 0), "de 24; error medio (log):", round(mean(e), 4), "\n")
cat("pendiente anual ajustada (log):", round(12 * coef(m)["t"], 4), "\n")
cat("pronóstico por encima del máximo global del desarrollo:", sum(pr > max(dev$y)), "de 24\n")
cat("crecimiento anual medio real, 1950-1958 frente a 1958-1960 (log):",
    round(mean(diff(tapply(y[14:120], rep(1950:1958, each = 12)[1:107], mean))), 4),
    round(mean(y[133:144]) - mean(y[109:120]), 4) / 2, "\n")
v <- function(k) sapply(seq_len(nrow(fin)), function(i) { d <- sqrt(colSums((t(as.matrix(dev[, paste0("l", 1:P)])) - as.numeric(fin[i, paste0("l", 1:P)]))^2)); mean(dev$y[order(d)[1:k]]) })
cat("1 vecino: máximo pronóstico frente al máximo del desarrollo:", round(max(v(1)), 4), round(max(dev$y), 4), "\n")
mp <- lm(y ~ poly(t, 8), data = dev); cat("polinomio: pronóstico mínimo y máximo en el bloque final (log):", round(range(predict(mp, fin)), 2), "\n")
