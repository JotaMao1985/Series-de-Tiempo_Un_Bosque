ar <- fpp3::aus_arrivals                    # llegadas trimestrales a Australia
x <- ar[ar$Origin == "Japan", ]; x <- x[order(x$Quarter), ]
y <- log(x$Arrivals); n <- length(y); P <- 5        # rezagos 1 a m + 1, con m = 4
n
#> [1] 127

X <- as.data.frame(embed(y, P + 1))
colnames(X) <- c("y", paste0("l", 1:P))
X$t <- (P + 1):n
dev <- X[1:(nrow(X) - 16), ]               # desarrollo
fin <- X[(nrow(X) - 15):nrow(X), ]         # bloque final: 16 trimestres que nadie toca
c(nrow(dev), nrow(fin))
#> [1] 106  16

rezagos   <- function(tr, te) predict(lm(y ~ . - t, data = tr), te)
polinomio <- function(tr, te) predict(lm(y ~ poly(t, 8), data = tr), te)
rmse <- function(e) sqrt(mean(e^2))

set.seed(2026)
pliegue <- sample(rep(1:5, length.out = nrow(dev)))
evalua <- function(predice, bloque = 16, inicio = 40) {
  kfold <- unlist(lapply(1:5, function(k)
    dev$y[pliegue == k] - predice(dev[pliegue != k, ], dev[pliegue == k, ])))
  movil1 <- sapply(inicio:(nrow(dev) - 1), function(i)
    dev$y[i + 1] - predice(dev[1:i, ], dev[i + 1, ]))
  lejos <- unlist(lapply(inicio:(nrow(dev) - bloque), function(i)
    dev$y[(i + 1):(i + bloque)] - predice(dev[1:i, ], dev[(i + 1):(i + bloque), ])))
  final <- fin$y - predice(dev, fin)
  round(c(kfold = rmse(kfold), movil_1_paso = rmse(movil1),
          movil_bloques = rmse(lejos), bloque_final = rmse(final)), 4)
}
# (a) y (c)
rbind(rezagos = evalua(rezagos), polinomio = evalua(polinomio))
#>            kfold movil_1_paso movil_bloques bloque_final
#> rezagos   0.1317       0.1248        0.1376       0.1451
#> polinomio 0.1911       0.2439       31.1276       4.7643