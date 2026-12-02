# Lector-estudiante del capitulo 6 · ¿corre el bloque del M11 tal como lo ve el estudiante (solo `library(forecast)`)?
# El verificador del repo (precalculo/verifica_bloques_cap6.py, linea 113) arranca la sesion con
# library(forecast); library(tseries); library(jsonlite): un preludio que el estudiante no ve.
suppressMessages(library(forecast))
cat("adf.test visible tras library(forecast):", exists("adf.test"), "\n")
r <- try(adf.test(log(AirPassengers)), silent = TRUE)
cat(if (inherits(r, "try-error")) paste("ERROR:", trimws(as.character(r))) else "corre", "\n")
suppressMessages(library(tseries))
cat("tras library(tseries): p por defecto =", round(suppressWarnings(adf.test(log(AirPassengers)))$p.value, 4),
    "| k = 12:", round(suppressWarnings(adf.test(log(AirPassengers), k = 12))$p.value, 4), "\n")
