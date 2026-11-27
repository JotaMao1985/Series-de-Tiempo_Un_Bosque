# Lector B · R4 del capítulo 5 · Módulos 3 y 4. R 4.6.0, forecast 9.0.2.
# Solo comprueba cifras y comportamientos de software; ningún literal de cita.
suppressMessages(library(forecast))
cat("R", as.character(getRversion()), "forecast", as.character(packageVersion("forecast")), "\n\n")

cat("== 1. Raíces de 1 - B^12 y de (1-B)^12 (c5-m3-02, -03, -04) ==\n")
r12 <- polyroot(c(1, rep(0, 11), -1))
cat("modulos de las 12 raíces de 1-B^12:", paste(round(Mod(r12), 10), collapse = " "), "\n")
cat("raíces distintas (a 1e-8):", length(unique(round(r12, 8))), "\n")
# multiplicación de polinomios (coeficientes en potencias ascendentes de B)
pmul <- function(a, b) { r <- numeric(length(a) + length(b) - 1)
  for (i in seq_along(a)) for (j in seq_along(b)) r[i + j - 1] <- r[i + j - 1] + a[i] * b[j]; r }
p <- 1; for (i in 1:12) p <- pmul(p, c(1, -1))
cat("(1-B)^12 = coeficientes binomiales con signo:", isTRUE(all.equal(p, (-1)^(0:12) * choose(12, 0:12))), "\n")
cat("(1-B)^12 se anula en B=1 (valor):", sum(p), " y 1-B^12 también:", sum(c(1, rep(0, 11), -1)), "\n")
# factorización 1 - B^12 = (1-B)(1+B+...+B^11)
prod <- pmul(c(1, -1), rep(1, 12))
cat("(1-B)(1+B+...+B^11) =", prod, "\n")
cat("coincide con 1 - B^12:", isTRUE(all.equal(prod, c(1, rep(0, 11), -1))), "\n")
# 1-B^12 tiene en B=1 una raíz simple (derivada -12 B^11 = -12 en B=1, distinta de cero)
cat("derivada de 1-B^12 en B=1:", sum((0:12) * c(1, rep(0, 11), -1) * 1^(c(0, 0:11))) , "(coef. j*a_j sumados; ver abajo)\n")
cat("derivada exacta -12 B^11 en B=1:", -12 * 1^11, "\n")
# (1-B)^12 en B = 1 + h es exactamente h^12 (identidad; se comprueba en h = 1/2, exacto en binario)
h <- 0.5; cat("p(1+h) vs h^12 con h=0.5:", sum(p * (1 + h)^(0:12)), h^12, "\n")
# Las 11 raíces restantes: B^k con k != 0 y frecuencias 2*pi*k/12
cat("argumentos (en vueltas de 2pi/12) de las 12 raíces:", paste(sort(round(Arg(r12) / (2 * pi / 12)) %% 12), collapse = " "), "\n\n")

cat("== 2. ∇_12 anula un patrón determinista de periodo 12 y deja una constante con tendencia lineal ==\n")
patron <- c(-6, -8, -4, -2, 0, 4, 6, 4, 0, -2, 2, 6)
t <- 1:48
y <- 100 + (t - 1) + patron[(t - 1) %% 12 + 1]
cat("diff(y, 12) únicos:", unique(diff(y, lag = 12)), "\n")
solo_patron <- patron[(t - 1) %% 12 + 1]
cat("diff(patrón puro, 12) únicos:", unique(diff(solo_patron, lag = 12)), "\n\n")

ap <- log(AirPassengers); uad <- USAccDeaths
cat("== 3. Cocientes de varianza de la tabla de las cuatro combinaciones (c5-m3-12) ==\n")
v <- c(v00 = var(ap), v10 = var(diff(ap)), v01 = var(diff(ap, lag = 12)), v11 = var(diff(diff(ap, lag = 12))))
print(round(v, 6))
cat("var(y)/var(∇y) =", round(v[["v00"]] / v[["v10"]], 2), " var(y)/var(∇12 y) =", round(v[["v00"]] / v[["v01"]], 2), "\n")
r <- function(w, k) acf(w, lag.max = max(12, k), plot = FALSE)$acf[k + 1]
cat("r1 y r12 de ∇y:", round(r(diff(ap), 1), 4), round(r(diff(ap), 12), 4), " | de ∇12 y: r1 =", round(r(diff(ap, lag = 12), 1), 4), "\n")
cat("2(1-r1) para la serie sin diferenciar vs cociente medido var(∇y)/var(y):",
    round(2 * (1 - r(ap, 1)), 4), "vs", round(v[["v10"]] / v[["v00"]], 4), "(la cuenta es para series estacionarias)\n\n")

cat("== 4. ndiffs / nsdiffs (c5-m3-13, -21, -23) ==\n")
cat("USAccDeaths: ndiffs(crudo) =", ndiffs(uad), " nsdiffs =", nsdiffs(uad), " ndiffs(diff(uad, lag = 12)) =", ndiffs(diff(uad, lag = 12)), "\n")
cat("log(AirPassengers): nsdiffs seas =", nsdiffs(ap), " ocsb =", nsdiffs(ap, test = "ocsb"), "\n")
cat("USAccDeaths:        nsdiffs seas =", nsdiffs(uad), " ocsb =", nsdiffs(uad, test = "ocsb"), "\n")
cat("args por defecto de nsdiffs (test, max.D):\n"); print(formals(nsdiffs)[c("test", "max.D")])
cat("fuerza estacional (seas.heuristic) de log(AirPassengers) y USAccDeaths:",
    round(forecast:::seas.heuristic(ap), 4), round(forecast:::seas.heuristic(uad), 4), "(umbral 0.64)\n")
cat("seas.heuristic usa mstl:", any(grepl("mstl", deparse(forecast:::seas.heuristic))), "\n")
cat("ggseasonplot existe:", exists("ggseasonplot"), " BoxCox.lambda method por defecto:", eval(formals(BoxCox.lambda)$method)[1], "\n\n")

cat("== 5. diff(x, differences = 0) (c5-m3-18) ==\n")
print(tryCatch(diff(ap, differences = 0), error = function(e) conditionMessage(e)))
cat("\n")

cat("== 6. Sobrediferenciación estacional (c5-m3-15, -16) ==\n")
for (D in 0:2) {
  f <- Arima(ap, order = c(0, 1, 1), seasonal = list(order = c(0, D, 1), period = 12))
  Th <- coef(f)[["sma1"]]; ee <- sqrt(diag(f$var.coef))[["sma1"]]
  cat(sprintf("D=%d  Theta=%+.4f e.e.=%.4f  (Theta+1)/ee=%5.2f  |Theta|^(1/12)=%.4f\n", D, Th, ee, (Th + 1) / ee, abs(Th)^(1 / 12)))
}
# módulo de las raíces de 1 + Θ B^12
Th <- -0.5569; cat("módulo de las raíces de 1+Θ B^12 con Θ=-0.5569:", round(abs(Th)^(-1 / 12), 4), " inverso:", round(abs(Th)^(1 / 12), 4), "\n\n")

cat("== 7. log(lynx): reducción de la varianza al diferenciar (c5-m3-17) ==\n")
ll <- log(lynx)
cat("var(log lynx) =", round(var(ll), 3), " var(diff) =", round(var(diff(ll)), 3), " reducción =", round(100 * (1 - var(diff(ll)) / var(ll)), 1), "%\n")
cat("ndiffs(log(lynx)) =", ndiffs(ll), "\n\n")

cat("== 8. M4: ACF teóricas (c5-m4-03, -07, -08, -09) ==\n")
acf_sarima <- function(phi = numeric(0), Phi = 0, theta = numeric(0), Theta = 0, m = 12, lag.max = 36) {
  poli_est <- function(c0) { v <- numeric(m + 1); v[1] <- 1; v[m + 1] <- c0; v }
  mult <- function(a, b) { r <- numeric(length(a) + length(b) - 1)
    for (i in seq_along(a)) for (j in seq_along(b)) r[i+j-1] <- r[i+j-1] + a[i]*b[j]; r }
  recorta <- function(v) { nz <- which(abs(v) > 1e-12); if (!length(nz)) numeric(0) else v[seq_len(max(nz))] }
  ar <- recorta(-mult(c(1, -phi), poli_est(-Phi))[-1])
  ma <- recorta(mult(c(1, theta), poli_est(Theta))[-1])
  unname(ARMAacf(ar = ar, ma = ma, lag.max = lag.max)[-1])
}
s1 <- acf_sarima(Phi = 0.7); cat("SAR(1)_12 Φ=0.7: rho12, rho24, rho36 =", round(s1[c(12, 24, 36)], 3), " intermedios (1:11) máx |rho| =", max(abs(s1[1:11])), "\n")
m1 <- acf_sarima(Theta = -0.6); cat("SMA(1)_12 Θ=-0.6: rho12 =", round(m1[12], 4), " rho24, rho36 =", m1[c(24, 36)], " fórmula Θ/(1+Θ²) =", round(-0.6 / (1 + 0.36), 4), "\n")
a1 <- acf_sarima(phi = 0.6, Phi = 0.7); cat("AR(1)xSAR(1): rho1,11,12,13,24 =", round(a1[c(1, 11, 12, 13, 24)], 5), " rho1*rho12 =", round(a1[1] * a1[12], 7), "\n")
air <- acf_sarima(theta = -0.4018, Theta = -0.5569); cat("airline: rho1,11,12,13,24 =", round(air[c(1, 11, 12, 13, 24)], 5), " rho1*rho12 =", round(air[1] * air[12], 5), " |rho11-rho13| =", signif(abs(air[11] - air[13]), 3), "\n")
am <- acf_sarima(phi = 0.5, Theta = -0.7); cat("AR(1)xSMA(1) φ=0.5 Θ=-0.7: rho1,11,12,13,24 =", round(am[c(1, 11, 12, 13, 24)], 4), "\n")
# MA(1) x SMA(1): ρ11 = ρ13 = ρ1 ρ12 exacto (fórmula del libro con la convención +)
th <- -0.4; Th2 <- -0.5
ma11 <- acf_sarima(theta = th, Theta = Th2)
cat("MA(1)xSMA(1) θ=-0.4 Θ=-0.5: |rho11 - rho13| =", signif(abs(ma11[11] - ma11[13]), 3), " |rho11 - rho1*rho12| =", signif(abs(ma11[11] - ma11[1] * ma11[12]), 3), "\n")
# lags distintos de {1,11,12,13} son cero
cat("MA(1)xSMA(1): lags no nulos:", paste(which(abs(ma11) > 1e-12), collapse = " "), "\n")
# SAR(1) x MA(1) (P = q = 1): rho_{12k±1} iguales entre sí
sm <- acf_sarima(theta = -0.4, Phi = 0.75)
cat("MA(1)xSAR(1) θ=-0.4 Φ=0.75: |rho11-rho13| =", signif(abs(sm[11] - sm[13]), 3), " |rho23-rho25| =", signif(abs(sm[23] - sm[25]), 3), "\n")
# correlaciones Cryer p.231, convención de signo contraria: ρ_{12k-1}=ρ_{12k+1}= (-θ_C/(1+θ_C²)) Φ^k con θ_C = -theta
cat("fórmula con θ chapter=-0.4: -(-θ)/(1+θ²)... rho1 =", round(sm[1], 4), " = ", round(-(0.4) / (1 + 0.16) * -1, 4), "\n")
# MA(7) x SMA(1) m=12 (no se usa aquí): fuera.
cat("\n== 9. Banda ±1.96/√n con n = 144 y 143 ==\n")
cat(round(1.96 / sqrt(144), 4), round(1.96 / sqrt(143), 4), " (±2/√n:", round(2 / sqrt(144), 4), ")\n")
cat("diferencia ρ11 − ρ13 en el AR×SAR frente a la banda (n=144):", round(a1[11] - a1[13], 5), "frente a", round(1.96 / sqrt(144), 4), "\n")

cat("\n== 10. Varianza exacta frente a factorizada, AR(1) x SAR(1), phi = 0.9, Phi = 0.7 (cifra del 33 %, c5-m4-51) ==\n")
phi <- 0.9; Phi <- 0.7
ar_pol <- numeric(13); ar_pol[1] <- 1; ar_pol[2] <- -phi; ar_pol[13] <- -Phi; ar_pol[14] <- phi * Phi   # (1 - phi B)(1 - Phi B^12)
psi <- ARMAtoMA(ar = -ar_pol[-1], ma = numeric(0), lag.max = 4000)
exacta <- 1 + sum(psi^2)
fact <- 1 / (1 - phi^2) * 1 / (1 - Phi^2)
cat(sprintf("exacta = %.3f  factorizada = %.3f  error relativo = %.1f %%\n", exacta, fact, 100 * (fact - exacta) / exacta))
r <- acf_sarima(phi = 0.6, Phi = 0.7)
cat("rho11, rho13, rho1*rho12 con 7 decimales (c5-m4-50):", round(c(r[11], r[13], r[1] * r[12]), 7), "\n")
