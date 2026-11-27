# Lector D · R4 del capítulo 5 · comprobaciones en R (módulos 8 y 9)
# Rscript comprobaciones_D.R   (R 4.6.0, forecast 9.0.2)
suppressMessages(library(forecast))
RAIZ <- "."
cat("R:", R.version.string, " · forecast", as.character(packageVersion("forecast")), "\n")
trm <- ts(read.csv(file.path(RAIZ, "Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv"))$trm, start = c(2015, 1), frequency = 12)

cat("\n== 1. USAccDeaths: longitud, ndiffs, nsdiffs\n")
uad <- USAccDeaths
cat("n =", length(uad), " inicio", start(uad), " fin", end(uad), "\n")
cat("ndiffs crudo:", ndiffs(uad), " tras diff 12:", ndiffs(diff(uad, lag = 12)), "\n")
cat("nsdiffs seas:", nsdiffs(uad), " ocsb:", nsdiffs(uad, test = "ocsb"), "\n")

cat("\n== 2. Tabla de orden_pruebas (M8): ndiffs crudo, ndiffs tras D, nsdiffs seas, nsdiffs ocsb\n")
fila <- function(x) c(ndiffs(x), ndiffs(diff(x, lag = frequency(x))), nsdiffs(x), nsdiffs(x, test = "ocsb"))
print(rbind(logAP = fila(log(AirPassengers)), USAcc = fila(USAccDeaths), co2 = fila(co2), TRM = fila(trm)))

cat("\n== 3. Mecanismo de c5-m8-02: la prueba (KPSS de ndiffs) sobre USAccDeaths sin estacionalidad\n")
# estadístico KPSS (urca, nivel, lags cortos) como lo usa ndiffs, y decisión de ndiffs
kp <- function(x) { r <- urca::ur.kpss(x, type = "mu", lags = "short"); c(estadistico = unname(r@teststat), crit5 = r@cval[1, "5pct"]) }
cat("KPSS crudo           :", round(kp(uad), 4), "  ndiffs =", ndiffs(uad), "\n")
cat("KPSS tras diff 12    :", round(kp(diff(uad, lag = 12)), 4), "  ndiffs =", ndiffs(diff(uad, lag = 12)), "\n")
# quitar la estacionalidad SIN diferenciar: medias mensuales y STL
medias <- tapply(uad, cycle(uad), mean); sd_medias <- uad - medias[cycle(uad)]
sd_medias <- ts(as.numeric(sd_medias), start = start(uad), frequency = 12)
st <- stl(uad, s.window = "periodic"); ajust <- uad - st$time.series[, "seasonal"]
cat("KPSS sin medias mens.:", round(kp(sd_medias), 4), "  ndiffs =", ndiffs(sd_medias), "\n")
cat("KPSS ajust. por STL  :", round(kp(ajust), 4), "  ndiffs =", ndiffs(ajust), "\n")
cat("sd de la serie cruda:", round(sd(uad), 1), "· sd del componente estacional (STL):", round(sd(st$time.series[, "seasonal"]), 1),
    "· sd de la serie ajustada:", round(sd(ajust), 1), "\n")
cat("Var(crudo)=", round(var(uad)), " Var(ajust.)=", round(var(ajust)), " Var(estac.)=", round(var(st$time.series[, "seasonal"])), "\n")

cat("\n== 4. ¿La amplitud estacional de USAccDeaths crece con el nivel? (c5-m8-01, «no necesita logaritmo»)\n")
anio <- floor(time(uad)); media_a <- tapply(uad, anio, mean); rango_a <- tapply(uad, anio, function(z) max(z) - min(z))
cat("media anual :", round(media_a), "\nrango anual :", round(rango_a), "\n")
cat("correlación media-rango, USAccDeaths:", round(cor(media_a, rango_a), 3), "\n")
aa <- AirPassengers; an <- floor(time(aa)); ma <- tapply(aa, an, mean); ra <- tapply(aa, an, function(z) max(z) - min(z))
cat("correlación media-rango, AirPassengers:", round(cor(ma, ra), 3), "\n")
la <- log(aa); rl <- tapply(la, an, function(z) max(z) - min(z)); cat("correlación media-rango, log(AirPassengers):", round(cor(tapply(la, an, mean), rl), 3), "\n")

cat("\n== 5. auto.arima exhaustivo sobre USAccDeaths (M8) y Ljung–Box(24)\n")
f <- auto.arima(uad, stepwise = FALSE, approximation = FALSE)
print(f)
cat("coef:", round(coef(f), 4), " ee:", round(sqrt(diag(f$var.coef)), 4), " AICc:", round(f$aicc, 2), "\n")
cat("Ljung-Box(24, fitdf=2) p:", round(Box.test(residuals(f), lag = 24, type = "Ljung-Box", fitdf = 2)$p.value, 4), "\n")
g0 <- Arima(log(AirPassengers), order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))
ee0 <- sqrt(diag(g0$var.coef)); cat("airline sobre log(AirPassengers): coef", round(coef(g0), 4), " ee", round(ee0, 4), " n =", length(AirPassengers), "\n")
cat("cociente de errores estándar (USAcc / AP):", round(sqrt(diag(f$var.coef)) / ee0, 3), "\n")

cat("\n== 6. TRM: las cuatro comprobaciones (M8)\n")
cat("n =", length(trm), " inicio", start(trm), " fin", end(trm), "\n")
cat("nsdiffs seas, ocsb:", nsdiffs(trm), nsdiffs(trm, test = "ocsb"), "\n")
a <- Acf(diff(trm), lag.max = 36, plot = FALSE)$acf
cat("r12, r24, r36, banda:", round(c(a[13], a[25], a[37], 1.96 / sqrt(length(diff(trm)))), 4), "\n")
g <- Arima(trm, order = c(0, 1, 0), seasonal = list(order = c(1, 0, 0), period = 12))
cat("Phi:", round(coef(g)[1], 4), " ee:", round(sqrt(diag(g$var.coef))[1], 4), " t:", round(coef(g)[1] / sqrt(diag(g$var.coef))[1], 4), "\n")
h <- Arima(trm, order = c(0, 1, 0))
cat("AICc forzado, simple:", round(c(g$aicc, h$aicc), 3), " diferencia:", round(g$aicc - h$aicc, 3), "\n")
cat("auto.arima(trm):", as.character(auto.arima(trm, stepwise = FALSE, approximation = FALSE)), "\n")
cat("observaciones efectivas: forzado (d=1, D=0) y simple (d=1, D=0): ", length(trm) - 1, "en ambos (nobs del ajuste:", g$nobs, h$nobs, ")\n")
# ¿«ensancha los intervalos» el modelo forzado? anchura del intervalo del 95 % a 12 meses
ff <- forecast(g, h = 12); fh <- forecast(h, h = 12)
cat("anchura IC95 a h=12, forzado y simple:", round(c(ff$upper[12, 2] - ff$lower[12, 2], fh$upper[12, 2] - fh$lower[12, 2]), 2), "\n")
# y con una diferencia estacional impuesta a la TRM (sobrediferenciación)
gs <- Arima(trm, order = c(0, 1, 0), seasonal = list(order = c(0, 1, 0), period = 12))
fs <- forecast(gs, h = 12)
cat("anchura IC95 a h=12 con D=1 impuesta:", round(fs$upper[12, 2] - fs$lower[12, 2], 2), "\n")
cat("sigma2 simple, forzado, con D=1:", round(c(h$sigma2, g$sigma2, gs$sigma2), 1), "\n")

cat("\n== 7. M9: ajustes del airline con regresores de calendario\n")
ap <- log(AirPassengers)
fechas <- seq(as.Date("1949-01-01"), by = "month", length.out = length(ap))
dias <- as.numeric(diff(c(fechas, seq(tail(fechas, 1), by = "month", length.out = 2)[2])))
cat("rango de días:", range(dias), "\n")
cat("diferencia de duración 31/28 - 1 (%):", round((31 / 28 - 1) * 100, 1), "\n")
pascua <- function(anio) {
  a <- anio %% 19; b <- anio %/% 100; cc <- anio %% 100
  d <- b %/% 4; e <- b %% 4; f <- (b + 8) %/% 25; g <- (b - f + 1) %/% 3
  h <- (19*a + b - d - g + 15) %% 30; i <- cc %/% 4; k <- cc %% 4
  l <- (32 + 2*e + 2*i - h - k) %% 7; m <- (a + 11*h + 22*l) %/% 451
  mes <- (h + l - 7*m + 114) %/% 31; dia <- ((h + l - 7*m + 114) %% 31) + 1
  as.Date(sprintf("%04d-%02d-%02d", anio, mes, dia))
}
pa <- sapply(1949:1960, function(a) format(pascua(a), "%Y-%m-%d")); print(pa)
cat("Pascua en marzo:", sum(substr(pa, 6, 7) == "03"), " en abril:", sum(substr(pa, 6, 7) == "04"), "\n")
es_pascua <- as.numeric(format(fechas, "%m") == sapply(as.numeric(format(fechas, "%Y")), function(a) format(pascua(a), "%m")))
cat("meses marcados:", sum(es_pascua), "\n")
xreg <- cbind(log_dias = log(dias), pascua = es_pascua)
mods <- list(sin = NULL, dias = xreg[, 1, drop = FALSE], dias_pascua = xreg)
aj <- lapply(mods, function(x) Arima(ap, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12), xreg = x))
cat("AICc:", round(sapply(aj, function(z) z$aicc), 4), "\n")
cat("BIC :", round(sapply(aj, function(z) z$bic), 4), "\n")
f2 <- aj$dias_pascua; ee2 <- sqrt(diag(f2$var.coef))
print(round(cbind(coef = coef(f2), ee = ee2, t = coef(f2) / ee2), 4))
cat("contraste beta=1: t =", round((coef(f2)["log_dias"] - 1) / ee2["log_dias"], 4), "\n")
cat("IC95 de beta(log_dias): [", round(coef(f2)["log_dias"] + c(-1, 1) * 1.96 * ee2["log_dias"], 3), "]\n")
cat("beta Pascua: exp(b)-1 (%):", round((exp(coef(f2)["pascua"]) - 1) * 100, 2), "\n")
cat("diferencia de AICc (sin menos dias_pascua):", round(aj$sin$aicc - aj$dias_pascua$aicc, 3), "\n")

cat("\n== 8. «Regresar la serie diferenciada sobre los regresores diferenciados»: ¿lo hace Arima()?\n")
yd <- diff(diff(ap, lag = 12)); xd <- apply(xreg, 2, function(z) diff(diff(z, lag = 12)))
ex <- Arima(yd, order = c(0, 0, 1), seasonal = list(order = c(0, 0, 1), period = 12), xreg = xd, include.mean = FALSE)
cat("Arima sobre niveles con d=D=1 :", round(coef(f2), 4), "\n")
cat("Arima sobre datos diferenciados:", round(coef(ex), 4), "\n")
cat("diferencia máxima entre coeficientes:", round(max(abs(coef(f2) - coef(ex))), 5), "\n")
cat("ee (niveles):", round(ee2, 4), " ee (diferenciados):", round(sqrt(diag(ex$var.coef)), 4), "\n")
cat("log-verosimilitud (niveles, diferenciados):", round(f2$loglik, 3), round(ex$loglik, 3), "\n")

cat("\n== 9. Fuera de muestra (M9): RMSE del airline y del airline con calendario\n")
ent <- window(ap, end = c(1958, 12)); obs <- as.numeric(window(AirPassengers, start = c(1959, 1)))
g0 <- Arima(ent, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))
g2 <- Arima(ent, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12), xreg = xreg[1:120, ])
rmse <- function(p) sqrt(mean((obs - exp(p))^2))
cat("RMSE airline, calendario:", round(c(rmse(forecast(g0, h = 24)$mean), rmse(forecast(g2, xreg = xreg[121:144, ])$mean)), 2), "\n")
cat("observaciones de entrenamiento:", length(ent), " observaciones efectivas tras d=D=1:", length(ent) - 13, "\n")
cat("n total efectivas (144-13):", 144 - 13, "\n")

cat("\n== 10. Días laborables (lunes a viernes) de los meses de 31 días, 2015-2026\n")
fm <- seq(as.Date("2015-01-01"), as.Date("2026-12-01"), by = "month")
nd <- as.numeric(diff(c(fm, as.Date("2027-01-01")))); lab <- mapply(function(f, n) sum(!(weekdays(f + 0:(n - 1), abbreviate = FALSE) %in% c("Saturday", "Sunday", "sábado", "domingo"))), fm, nd)
print(table(dias = nd, laborables = lab))
cat("\n== 11. Sobre «seasonal ... mismo mes cada año»: ¿febrero bisiesto identifica beta de los días?\n")
cat("meses de 29 días en 1949-1960:", sum(dias == 29), " (febreros de 1952, 1956, 1960)\n")

cat("\n== 12. Fila del modelo con solo log(días) en la tabla del M9\n")
f1 <- aj$dias; ee1 <- sqrt(diag(f1$var.coef))
cat("coef log_dias:", round(coef(f1)["log_dias"], 4), " t:", round(coef(f1)["log_dias"] / ee1["log_dias"], 2), "\n")
cat("BIC sin regresores, dias, dias+pascua:", round(sapply(aj, function(z) z$bic), 2), "\n")
cat("AICc sin regresores, dias, dias+pascua:", round(sapply(aj, function(z) z$aicc), 2), "\n")
