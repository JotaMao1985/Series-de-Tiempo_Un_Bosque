set.seed(2026)
y <- as.numeric(log(AirPassengers)); n <- length(y); P <- 13

X <- as.data.frame(embed(y, P + 1))
colnames(X) <- c("y", paste0("l", 1:P))
X$t <- (P + 1):n
dev <- X[1:(nrow(X) - 24), ]      # 107 filas
fin <- X[(nrow(X) - 23):nrow(X), ]   # bloque final intacto
pliegue <- sample(rep(1:5, length.out = nrow(dev)))

evalua <- function(predice) {
  e_k <- unlist(lapply(1:5, function(k)
    dev$y[pliegue == k] - predice(dev[pliegue != k, ], dev[pliegue == k, ])))
  e_f <- fin$y - predice(dev, fin)
  c(kfold = sqrt(mean(e_k^2)), bloque_final = sqrt(mean(e_f^2)))
}

rezagos   <- function(tr, te) predict(lm(y ~ . - t, data = tr), te)
polinomio <- function(tr, te) predict(lm(y ~ poly(t, 8), data = tr), te)

round(evalua(rezagos), 4)
#>        kfold bloque_final
#>       0.0476       0.0391      <- el k-fold NO miente aqui
round(evalua(polinomio), 4)
#>        kfold bloque_final
#>       0.1351      12.8984      <- aqui miente, y no por poco
round(unname(evalua(polinomio)[2] / evalua(polinomio)[1]), 2)
#> [1] 95.46                      <- el error real es 95 veces el prometido