# Lector D (R4, cap. 6) · Modulo 7: lo que hace tsCV con initial, h y window, y las
# cifras de las dos trampas del aviso del capitulo. R 4.6.0, forecast 9.0.2.
suppressMessages(library(forecast))
cat("R:", R.version.string, "| forecast", as.character(packageVersion("forecast")), "\n\n")

f_sarima <- function(y, h) forecast(
  Arima(y, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = h)

cat("== [m7-22] initial = 71: matriz desbalanceada ==\n")
e <- tsCV(AirPassengers, f_sarima, h = 12, initial = 71)
cat("dim(e):", dim(e), "\n")
cat("errores por horizonte (colSums(!is.na(e))):\n"); print(colSums(!is.na(e)))
cat("primer y ultimo origen con algun error:", range(which(rowSums(!is.na(e)) > 0)), "\n")
completas <- which(rowSums(!is.na(e)) == 12)
cat("origenes con los 12 horizontes:", length(completas), "| rango:", range(completas), "\n")
eb <- e[completas, ]
cat("RMSE de los 732 errores:", round(sqrt(mean(eb^2)), 4), "\n")
cat("RMSE medio de los 61 origenes:", round(mean(sqrt(rowMeans(eb^2))), 4), "\n")
cat("RMSE con na.rm sobre toda la matriz:", round(sqrt(mean(e^2, na.rm = TRUE)), 4), "\n")
cat("Jensen: el RMSE medio de los origenes es <= el RMSE global:",
    mean(sqrt(rowMeans(eb^2))) <= sqrt(mean(eb^2)), "\n")
cat("RMSE por horizonte (balanceado):\n"); print(round(sqrt(colMeans(eb^2)), 4))
cat("RMSE por horizonte con na.rm sobre la matriz sin filtrar (muestras distintas):\n")
print(round(sqrt(colMeans(e^2, na.rm = TRUE)), 4))

cat("\n== [m7-23] initial = 72 y window = 72 ==\n")
e72 <- tsCV(AirPassengers, f_sarima, h = 12, initial = 72)
cat("initial = 72, primer origen con algun error:", min(which(rowSums(!is.na(e72)) > 0)), "\n")
e72b <- e72[which(rowSums(!is.na(e72)) == 12), ]
cat("origenes completos:", nrow(e72b), "| RMSE completas:", round(sqrt(mean(e72b^2)), 4),
    "| sin filtrar:", round(sqrt(mean(e72^2, na.rm = TRUE)), 4), "\n")
ew <- tsCV(AirPassengers, f_sarima, h = 12, window = 72)
cat("window = 72, primer origen con algun error:", min(which(rowSums(!is.na(ew)) > 0)), "\n")
ewb <- ew[which(rowSums(!is.na(ew)) == 12), ]
cat("window = 72, origenes completos:", nrow(ewb), "| RMSE:", round(sqrt(mean(ewb^2)), 4),
    "| RMSE a h = 1 y h = 12:", round(sqrt(mean(ewb[, 1]^2)), 4), round(sqrt(mean(ewb[, 12]^2)), 4), "\n")
cat("expansiva (initial = 71) a h = 1 y h = 12:", round(sqrt(mean(eb[, 1]^2)), 4),
    round(sqrt(mean(eb[, 12]^2)), 4), "\n")

cat("\n== [m7-04] la serie que recibe la funcion de pronostico en cada origen ==\n")
reg <- NULL
f_rec <- function(y, h) {
  reg <<- rbind(reg, c(n = length(y), inicio = time(y)[1], fin = time(y)[length(y)]))
  naive(y, h = h)
}
invisible(tsCV(AirPassengers, f_rec, h = 12, initial = 71))
cat("sin window (expansiva): longitudes distintas:", length(unique(reg[, "n"])),
    "| primera y ultima:", reg[1, "n"], reg[nrow(reg), "n"],
    "| inicio siempre:", unique(reg[, "inicio"]), "\n")
reg <- NULL
invisible(tsCV(AirPassengers, f_rec, h = 12, window = 72))
cat("window = 72: longitudes distintas:", paste(unique(reg[, "n"]), collapse = ","),
    "| el inicio avanza 1 mes por origen:", all(diff(reg[, "inicio"]) > 0),
    "| fin - inicio + 1/12 = ventana de 72 meses:",
    all(abs((reg[, "fin"] - reg[, "inicio"]) * 12 + 1 - 72) < 1e-6), "\n")
# T - w + 1: en el origen T la ventana empieza en el mes T - w + 1
orig <- reg[, "fin"]; T_ <- round((orig - time(AirPassengers)[1]) * 12) + 1
ini_esp <- time(AirPassengers)[T_ - 72 + 1]
cat("inicio de la ventana = mes T - w + 1 en todos los origenes:",
    all(abs(reg[, "inicio"] - ini_esp) < 1e-6), "\n")
