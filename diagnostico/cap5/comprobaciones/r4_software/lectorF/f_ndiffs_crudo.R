# Lector F · ¿por qué ndiffs() ve 0 sobre USAccDeaths sin diferenciar?  (E2 del M11)
# R 4.6.0, forecast 9.0.2. Sin literales de citas.
suppressMessages(library(forecast))
ua <- USAccDeaths
cat("forecast", as.character(packageVersion("forecast")), "\n")
cat("ndiffs(cruda, kpss)      =", ndiffs(ua), "\n")
cat("ndiffs(cruda, adf)       =", ndiffs(ua, test = "adf"), "\n")
cat("ndiffs(cruda, pp)        =", ndiffs(ua, test = "pp"), "\n")
cat("ndiffs(diff(ua, 12), kpss)=", ndiffs(diff(ua, lag = 12)), "\n")
cat("nsdiffs(cruda, seas)     =", nsdiffs(ua), "\n")
cat("nsdiffs(cruda, ocsb)     =", nsdiffs(ua, test = "ocsb"), "\n")
# la serie sin su componente estacional (STL), conserva la tendencia
aj <- seasadj(stl(ua, s.window = "periodic"))
cat("ndiffs(desestacionalizada STL, kpss) =", ndiffs(aj), "\n")
sm <- ua - rep(tapply(ua, cycle(ua), mean), 6)
cat("ndiffs(media por mes restada, kpss)  =", ndiffs(sm), "\n")
for (t in c("kpss", "adf", "pp"))
  cat(sprintf("ndiffs con %-4s  cruda = %d   desestacionalizada(STL) = %d   media mensual restada = %d\n",
              t, ndiffs(ua, test = t), ndiffs(aj, test = t), ndiffs(sm, test = t)))
# estadístico KPSS (tseries) sobre cruda y desestacionalizada
suppressMessages(library(tseries))
k <- function(x) suppressWarnings(kpss.test(x, null = "Level")$statistic)
cat("KPSS nivel, cruda:", round(k(ua), 4), "  desestacionalizada:", round(k(aj), 4), "  (crítico 5%: 0.463)\n")
# E2: modelos de cada camino
fa <- Arima(ua, order = c(0, ndiffs(ua), 1), seasonal = list(order = c(0, nsdiffs(ua), 1), period = 12))
cat("camino (a): d =", ndiffs(ua), " D =", nsdiffs(ua), " nobs =", fa$nobs, "\n")
