# Lector F · E1 del M11: ¿sale de la rejilla la diferencia que el bloque teclea a mano?
# Reproduce la etapa 2 del bloque del Ejercicio 1 (co2, rejilla p 0:2, q 0:3, P y Q 0:1,
# d = 1 y D = 1 fijos) y calcula la diferencia entre el airline y el mejor AICc.
suppressMessages(library(forecast))
res <- data.frame()
for (p in 0:2) for (q in 0:3) for (P in 0:1) for (Q in 0:1) {
  f <- tryCatch(Arima(co2, order = c(p,1,q),
                      seasonal = list(order = c(P,1,Q), period = 12), method = "ML"),
                error = function(e) NULL, warning = function(w) NULL)
  if (is.null(f)) next
  res <- rbind(res, data.frame(m = sprintf("(%d,1,%d)(%d,1,%d)[12]", p,q,P,Q),
    aicc = f$aicc, bic = f$bic, nobs = f$nobs))
}
cat("modelos que convergen:", nrow(res), "\n")
cat("mejor AICc:", as.character(res$m[which.min(res$aicc)]), round(min(res$aicc), 4), "\n")
ai <- res$aicc[res$m == "(0,1,1)(0,1,1)[12]"]
cat("airline AICc:", round(ai, 4), "\n")
cat("diferencia (propuesta, sale de la rejilla):",
    round(res$aicc[res$m == "(0,1,1)(0,1,1)[12]"] - min(res$aicc), 3), "\n")
