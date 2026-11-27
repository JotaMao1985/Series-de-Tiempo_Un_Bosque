# Verificador A · reverificación R4 cap. 5: el bloque de la rejilla del M6 tal
# como está hoy en la plantilla (method = "ML") y el tope de auto.arima.
suppressPackageStartupMessages(library(forecast))
cat(R.version.string, "| forecast", as.character(packageVersion("forecast")), "\n")
ap <- log(AirPassengers)
res <- data.frame()
for (p in 0:2) for (q in 0:2) for (P in 0:1) for (Q in 0:1) {
  f <- tryCatch(Arima(ap, order = c(p,1,q), seasonal = list(order = c(P,1,Q), period = 12), method = "ML"),
                error = function(e) NULL)
  if (is.null(f)) next
  res <- rbind(res, data.frame(modelo = sprintf("(%d,1,%d)(%d,1,%d)[12]", p, q, P, Q), k = p+q+P+Q,
    nobs = f$nobs, aicc = f$aicc, bic = f$bic,
    lb = Box.test(residuals(f), lag = 24, type = "Ljung-Box", fitdf = p+q+P+Q)$p.value))
}
cat("modelos ajustados:", nrow(res), "\n")
res$delta <- res$aicc - min(res$aicc)
cerca <- res[res$delta < 2, c("modelo", "k", "delta", "lb")]; cerca <- cerca[order(cerca$delta), ]
cerca[, c("delta", "lb")] <- round(cerca[, c("delta", "lb")], 4); print(cerca)
cat("a < 2 sin el ganador:", nrow(cerca) - 1, "| todos pasan LB al 5 %:", all(cerca$lb > 0.05),
    "| con k = 2 además del airline:", cerca$modelo[cerca$k == 2][-1], "\n")
cat("cuatro primeros dentro de 1.7:", all(cerca$delta[1:4] < 1.7), " quinto:", cerca$delta[5], "\n")
cat("max.order por defecto de auto.arima:", formals(auto.arima)$max.order, "\n")
