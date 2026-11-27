# comprueba_A2.R · lector A · complemento: ¿«toda la estructura sobrante» del ARIMA(0,1,5) está en los múltiplos de 12?
# Sin literales de ninguna obra. Uso: Rscript <este archivo> desde la raíz del repo.
suppressMessages(library(forecast))
ap <- log(AirPassengers)
f5 <- Arima(ap, order = c(0, 1, 5))
r5 <- Acf(residuals(f5), lag.max = 36, plot = FALSE)$acf[-1]
banda <- 1.96 / sqrt(length(ap))
fuera <- which(abs(r5) > banda)
cat("banda:", round(banda, 4), "\n")
cat("rezagos fuera de banda y su valor:\n"); print(round(setNames(r5[fuera], fuera), 4))
cat("múltiplos de 12 (12, 24, 36):", round(r5[c(12, 24, 36)], 4), "\n")
cat("máximo |rho| fuera de los múltiplos de 12 y de sus vecinos (11, 13, 23, 25, 35):",
    round(max(abs(r5[setdiff(1:36, c(11, 12, 13, 23, 24, 25, 35, 36))])), 4), " en el rezago",
    setdiff(1:36, c(11, 12, 13, 23, 24, 25, 35, 36))[which.max(abs(r5[setdiff(1:36, c(11, 12, 13, 23, 24, 25, 35, 36))]))], "\n")
cat("vecinos 11 y 13:", round(r5[c(11, 13)], 4), "\n")
cat("fuera de banda salvo múltiplos de 12:", setdiff(fuera, c(12, 24, 36)), " · tres mayores |rho|:", names(sort(abs(setNames(r5, 1:36)), decreasing = TRUE))[1:5], "\n")
