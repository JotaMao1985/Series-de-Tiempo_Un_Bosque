# comprueba_A3.R · lector A · complemento: ¿cuándo se factoriza la varianza de un SARIMA con parte autorregresiva?
# (el capítulo dice «con parte autorregresiva no hay factorización»; Cryer da para AR estacional x MA regular una fórmula que sí factoriza)
# Y fuerza estacional de las cuatro series de la tabla del M1. Sin literales de ninguna obra.
suppressMessages(library(forecast))
psi_ss <- function(ar = 0, ma = 0, lag.max = 40000) sum(c(1, ARMAtoMA(ar = ar, ma = ma, lag.max = lag.max))^2)
m <- 12
cat("== (a) MA regular q = 1 x AR estacional P = 1 (el caso P = q = 1)\n")
for (par in list(c(-0.5, 0.7), c(0.4, 0.9), c(0.6, 0.95))) {
  th <- par[1]; Ph <- par[2]
  ar <- c(rep(0, 11), Ph)
  ex <- psi_ss(ar = ar, ma = th); fa <- (1 + th^2) / (1 - Ph^2)
  a <- ARMAacf(ar = ar, ma = th, lag.max = 25)
  cat(sprintf("   theta = %+.2f Phi = %.2f: gamma0/sigma2 exacta %.5f · (1+theta^2)/(1-Phi^2) = %.5f · rho13 = %.6f · rho1*rho12 = %.6f · rho25 = %.6f · rho1*rho24 = %.6f\n",
              th, Ph, ex, fa, a["13"], a["1"] * a["12"], a["25"], a["1"] * a["24"]))
}
cat("== (b) AR regular p = 1 x MA estacional Q = 1\n")
for (par in list(c(0.6, 0.5), c(0.9, 0.5), c(0.95, -0.7))) {
  ph <- par[1]; Th <- par[2]
  ex <- psi_ss(ar = ph, ma = c(rep(0, 11), Th)); fa <- (1 / (1 - ph^2)) * (1 + Th^2)
  a <- ARMAacf(ar = ph, ma = c(rep(0, 11), Th), lag.max = 13)
  cat(sprintf("   phi = %.2f Theta = %+.2f: gamma0/sigma2 exacta %.5f · factorizada %.5f · error %.1f %% · rho13 = %.6f · rho1*rho12 = %.6f\n",
              ph, Th, ex, fa, 100 * (fa / ex - 1), a["13"], a["1"] * a["12"]))
}
cat("== (c) AR regular x AR estacional (el caso del texto): ver comprueba_A_r.out §F (error -0.3 %, -9.2 %, -33.0 %, -54.9 %)\n")
cat("== (d) AR(p) regular con p = 2 x MA estacional (colisión con el tramo infinito del AR regular)\n")
ar2 <- c(0.5, 0.3); Th <- 0.6
ex <- psi_ss(ar = ar2, ma = c(rep(0, 11), Th)); fa <- (1 / (1 - 0)) # no se usa
cat("   gamma0/sigma2 exacta (AR(2) regular, SMA(1)):", round(ex, 5), " · var AR(2) regular x (1 + Theta^2):",
    round(psi_ss(ar = ar2) * (1 + Th^2), 5), "\n")

cat("\n== Fuerza estacional (FPP3 §4.3, STL periódica) de las series de la tabla del M1\n")
fuerza <- function(x) { s <- stl(x, "periodic"); r <- s$time.series[, "remainder"]; sc <- s$time.series[, "seasonal"]
  c(F_S = max(0, 1 - var(r) / var(r + sc))) }
trm <- ts(read.csv("Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv")$trm, start = c(2015, 1), frequency = 12)
cat("log(AirPassengers):", round(fuerza(log(AirPassengers)), 3), " · USAccDeaths:", round(fuerza(USAccDeaths), 3),
    " · co2:", round(fuerza(co2), 3), " · TRM:", round(fuerza(trm), 3), " · diff(TRM):", round(fuerza(diff(trm)), 3), "\n")
