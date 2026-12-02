# vB · Réplica independiente del escalón de 1899 en los 36 orígenes del Nilo (T = 60..95,
# h = 5) y en la partición del cap. 4 (80 / 20), con tsCV de forecast en vez del motor
# del generador. Compara con precalculo/salidas/cap6_evaluacion.json.
suppressMessages({library(forecast); library(jsonlite)})
y <- Nile
esc <- function(x) as.numeric(time(x) >= 1899)
f0 <- function(x, h) forecast(Arima(x, order = c(0,0,0), xreg = esc(x)), xreg = rep(1, h), h = h)
f1 <- function(x, h) forecast(Arima(x, order = c(1,0,0), xreg = esc(x)), xreg = rep(1, h), h = h)
om <- function(f) {
  E <- t(sapply(60:95, function(T) { tr <- subset(y, start = 1, end = T)
    as.numeric(y)[(T+1):(T+5)] - as.numeric(f(tr, 5)$mean) }))
  c(rmse = sqrt(mean(E^2)), mae = mean(abs(E)), n = length(E), apply(E, 2, function(e) sqrt(mean(e^2))))
}
ev <- fromJSON("../../../precalculo/salidas/cap6_evaluacion.json", simplifyVector = FALSE)$casos$nilo
mio <- list(escalon = om(f0), escalon_ar1 = om(f1))
for (id in names(mio)) {
  z <- Filter(function(r) r$id == id, ev$tabla)[[1]]
  cat(sprintf("%-12s mio RMSE %.4f MAE %.4f n %d | JSON RMSE %.4f MAE %.4f n %d | rmse_h mio %s | JSON %s\n",
      id, mio[[id]]["rmse"], mio[[id]]["mae"], mio[[id]]["n"], z$rmse, z$mae, z$n_errores,
      paste(round(mio[[id]][4:8], 4), collapse = " "), paste(unlist(z$rmse_h), collapse = " ")))
}
# Con tsCV (misma idea, otro motor)
e_ts <- tsCV(y, function(x, h) f0(x, h), h = 5, initial = 59)
cat("tsCV escalón, orígenes con los 5 horizontes completos:", sum(complete.cases(e_ts)),
    "| RMSE:", round(sqrt(mean(e_ts[complete.cases(e_ts), ]^2)), 4), "\n")
# Partición del cap. 4: 1871-1950 / 1951-1970
tr <- window(y, end = 1950); te <- window(y, start = 1951)
for (k in list(list("escalon", f0), list("escalon_ar1", f1))) {
  p <- k[[2]](tr, 20)$mean; z <- Filter(function(r) r$id == k[[1]], ev$particion)[[1]]
  cat(sprintf("partición %-12s mio RMSE %.4f | JSON %.4f\n", k[[1]], sqrt(mean((te - p)^2)), z$rmse))
}
