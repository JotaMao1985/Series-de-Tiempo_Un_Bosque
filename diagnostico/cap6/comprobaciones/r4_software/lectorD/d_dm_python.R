suppressMessages(library(forecast))
x <- readRDS("d_errores_tscv.rds")
write.csv(cbind(sar12 = x$sar[, 12], ets12 = x$ets[, 12], sar6 = x$sar[, 6], ets6 = x$ets[, 6],
                sar1 = x$sar[, 1], ets1 = x$ets[, 1]), "d_errores_h.csv", row.names = FALSE)
cat("R dm.test, errores de tsCV (SARIMA contra ETS):\n")
for (h in c(12, 6, 1)) { r <- dm.test(x$sar[, h], x$ets[, h], h = h)
  cat(sprintf("  h = %2d: DM = %.4f  p = %.4f\n", h, r$statistic, r$p.value)) }
