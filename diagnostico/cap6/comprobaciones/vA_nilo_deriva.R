# Verificador A: ¿«la recta acertó» en 1951-1970? Errores de la deriva y del naïve en la partición
suppressPackageStartupMessages(library(forecast))
tn <- window(Nile, end = 1950); pn <- as.numeric(window(Nile, start = 1951))
fd <- as.numeric(rwf(tn, h = 20, drift = TRUE)$mean); fn <- rep(tail(tn, 1), 20)
rm <- function(e) sqrt(mean(e^2))
cat("y1950 =", tail(tn, 1), "| media 1951-70 =", mean(pn), "\n")
cat("RMSE deriva", round(rm(pn - fd), 2), "| naive", round(rm(pn - fn), 2),
    "| ventaja de la deriva:", round(100 * (1 - rm(pn - fd) / rm(pn - fn)), 2), "%\n")
cat("sesgo medio deriva", round(mean(pn - fd), 2), "| naive", round(mean(pn - fn), 2), "\n")
cat("RMSE de la mejor constante (media de la prueba):", round(rm(pn - mean(pn)), 2),
    "| de la recta MCO de la prueba:", round(rm(resid(lm(pn ~ seq_along(pn)))), 2), "\n")
cat("DM deriva vs naive en la partición (h=1 sobre los 20 errores, ilustrativo):",
    round(dm.test(pn - fd, pn - fn, h = 1, power = 2)$p.value, 4), "\n")
