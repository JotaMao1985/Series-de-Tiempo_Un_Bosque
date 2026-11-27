# Verificador B · R4 del cap. 5 · cifras de las entradas `propia` (y de las que llevan cifras)
# del lote c5-m8-* a c5-m11-*. Escrito desde cero por el verificador B (no reutiliza los guiones
# de la ronda); donde la cifra sale de un bloque del módulo, se recalcula con la misma
# especificación que dice la prosa.
# Uso: Rscript diagnostico/cap5/comprobaciones/v4B_software.R > diagnostico/cap5/comprobaciones/v4B_software.out 2>&1
suppressPackageStartupMessages(library(forecast))
cat("R", as.character(getRversion()), "· forecast", as.character(packageVersion("forecast")), "\n")
RAIZ <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), "../../.."))
sec <- function(x) cat("\n==== ", x, " ====\n", sep = "")
r4 <- function(x) round(x, 4)

# ---------------------------------------------------------------- M8
sec("M8 · USAccDeaths: n, periodo, amplitud (c5-m8-01, -50)")
u <- USAccDeaths
print(c(n = length(u), inicio = start(u), fin = end(u)))
anual <- function(y) { m <- matrix(as.numeric(y), nrow = 12); cbind(media = colMeans(m), rango = apply(m, 2, function(v) diff(range(v)))) }
au <- anual(u); aa <- anual(AirPassengers)
print(c(cor_USAcc = r4(cor(au[, 1], au[, 2])), cor_AirP = r4(cor(aa[, 1], aa[, 2]))))

sec("M8 · ndiffs/nsdiffs y el mecanismo (c5-m8-02, c5-m11-47)")
print(c(ndiffs_crudo = ndiffs(u), ndiffs_tras_D = ndiffs(diff(u, lag = 12))))
for (te in c("kpss", "adf", "pp")) cat(te, ": crudo", ndiffs(u, test = te), "· tras D", ndiffs(diff(u, 12), test = te), "\n")
st <- stl(u, s.window = "periodic")
aj <- u - st$time.series[, "seasonal"]
cat("var(estacional)/var(serie) =", r4(var(st$time.series[, "seasonal"]) / var(u)), "\n")
for (te in c("kpss", "adf", "pp")) cat(te, ": ndiffs(ajustada STL) =", ndiffs(aj, test = te), "\n")
mm <- u - ave(as.numeric(u), cycle(u))
cat("ndiffs(serie - media mensual) kpss =", ndiffs(ts(mm, frequency = 12), test = "kpss"), "\n")
suppressWarnings({
  k <- function(y) as.numeric(tseries::kpss.test(y, null = "Level")$statistic)
})
if (requireNamespace("tseries", quietly = TRUE)) {
  cat("KPSS nivel (tseries, lshort): crudo", r4(k(u)), "· ajustada STL", r4(k(aj)), "· diff12", r4(k(diff(u, 12))), "\n")
}
cat("urca KPSS (la de ndiffs, tipo mu, lags short):\n")
if (requireNamespace("urca", quietly = TRUE)) {
  ku <- function(y) urca::ur.kpss(y, type = "mu", lags = "short")@teststat
  print(r4(c(crudo = ku(u), ajustada_STL = ku(aj), diff12 = ku(diff(u, 12)))))
}

sec("M8 · matriz de pruebas, 4 series (c5-m8-04)")
trm <- ts(read.csv(file.path(RAIZ, "Htmls_Series/datos/trm_mensual_2015-01_2026-06.csv"))$trm, start = c(2015, 1), frequency = 12)
series <- list(`log(AirPassengers)` = log(AirPassengers), USAccDeaths = u, co2 = co2, TRM = trm)
print(t(sapply(series, function(y) c(ndiffs_crudo = ndiffs(y), ndiffs_tras_D = ndiffs(diff(y, lag = 12)),
                                     seas = nsdiffs(y), ocsb = nsdiffs(y, test = "ocsb")))))

sec("M8 · airline de USAccDeaths (c5-m8-05)")
fu <- auto.arima(u, stepwise = FALSE, approximation = FALSE)
print(fu); ee_u <- sqrt(diag(fu$var.coef))
cat("AICc", round(fu$aicc, 2), "· LB(24, fitdf 2) p =", r4(Box.test(residuals(fu), 24, "Ljung-Box", fitdf = 2)$p.value), "\n")
fa <- Arima(log(AirPassengers), order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))
ee_a <- sqrt(diag(fa$var.coef))
print(rbind(USAcc_coef = r4(coef(fu)), USAcc_ee = r4(ee_u), AirP_coef = r4(coef(fa)), AirP_ee = r4(ee_a), cociente_ee = round(ee_u / ee_a, 2)))

sec("M8 · TRM (c5-m8-07, -09, -10, -58, -59, -06)")
cat("n =", length(trm), "· inicio", start(trm), "· fin", end(trm), "\n")
print(c(seas = nsdiffs(trm), ocsb = nsdiffs(trm, test = "ocsb")))
a <- Acf(diff(trm), lag.max = 36, plot = FALSE)$acf
print(r4(c(r12 = a[13], r24 = a[25], r36 = a[37], banda = 1.96 / sqrt(length(diff(trm))))))
g <- Arima(trm, order = c(0, 1, 0), seasonal = list(order = c(1, 0, 0), period = 12))
h <- Arima(trm, order = c(0, 1, 0))
print(r4(c(Phi = coef(g)[[1]], ee = sqrt(g$var.coef[1, 1]), t = coef(g)[[1]] / sqrt(g$var.coef[1, 1]))))
print(c(AICc_forzado = round(g$aicc, 3), AICc_simple = round(h$aicc, 3), nobs_forzado = g$nobs, nobs_simple = h$nobs))
cat("auto.arima(trm):", as.character(auto.arima(trm, stepwise = FALSE, approximation = FALSE)), "\n")
hD <- Arima(trm, order = c(0, 1, 0), seasonal = list(order = c(0, 1, 0), period = 12))
ancho <- function(f) { p <- forecast(f, h = 12, level = 95); as.numeric(p$upper[12] - p$lower[12]) }
print(round(c(ancho_simple = ancho(h), ancho_SAR = ancho(g), ancho_D1 = ancho(hD), razon_D1 = ancho(hD) / ancho(h),
              sigma2_razon_D1 = hD$sigma2 / h$sigma2), 3))

sec("M8 · ACF de las series diferenciadas y en niveles (c5-m8-57, -08)")
la <- log(AirPassengers)
aD <- Acf(diff(la), lag.max = 36, plot = FALSE)$acf
aN <- Acf(la, lag.max = 36, plot = FALSE)$acf; tN <- Acf(trm, lag.max = 36, plot = FALSE)$acf
print(rbind(dif_logAP = r4(aD[c(13, 25, 37)]), dif_TRM = r4(a[c(13, 25, 37)]),
            niv_logAP = r4(aN[c(13, 25, 37)]), niv_TRM = r4(tN[c(13, 25, 37)])))
cat("bandas: dif logAP", r4(1.96 / sqrt(143)), "· niv logAP", r4(1.96 / sqrt(144)), "· niv TRM", r4(1.96 / sqrt(138)), "\n")

# ---------------------------------------------------------------- M9
sec("M9 · calendario (c5-m9-09, -11, -12, -60, -52, -04)")
fechas <- seq(as.Date("1949-01-01"), by = "month", length.out = 144)
dias <- as.numeric(diff(seq(as.Date("1949-01-01"), by = "month", length.out = 145)))
cat("rango días", range(dias), "· 31/28 - 1 =", r4(31 / 28 - 1), "\n")
# Pascua: algoritmo independiente del bloque (método de Gauss con corrección gregoriana)
pascua_gauss <- function(Y) {
  a <- Y %% 19; b <- Y %% 4; c <- Y %% 7; k <- Y %/% 100; p <- (13 + 8 * k) %/% 25; q <- k %/% 4
  M <- (15 - p + k - q) %% 30; N <- (4 + k - q) %% 7; d <- (19 * a + M) %% 30; e <- (2 * b + 4 * c + 6 * d + N) %% 7
  dia <- 22 + d + e
  if (d == 29 && e == 6) dia <- 50 else if (d == 28 && e == 6 && (11 * M + 11) %% 30 < 19) dia <- 49
  as.Date("1949-03-01") + 0 # (sólo para el tipo)
  as.Date(sprintf("%d-03-01", Y)) + dia - 1
}
pas <- do.call(c, lapply(1949:1960, pascua_gauss)); print(format(pas))
cat("en marzo:", sum(format(pas, "%m") == "03"), "· en abril:", sum(format(pas, "%m") == "04"), "\n")
es_p <- as.numeric(format(fechas, "%Y-%m") %in% format(pas, "%Y-%m"))
X <- cbind(log_dias = log(dias), pascua = es_p)
m0 <- Arima(la, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))
m1 <- Arima(la, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12), xreg = X[, 1, drop = FALSE])
m2 <- Arima(la, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12), xreg = X)
print(rbind(AICc = round(c(m0$aicc, m1$aicc, m2$aicc), 4), BIC = round(c(m0$bic, m1$bic, m2$bic), 2)))
cf <- function(m, i) c(coef = coef(m)[[i]], ee = sqrt(m$var.coef[i, i]), t = coef(m)[[i]] / sqrt(m$var.coef[i, i]))
print(rbind(m1_logdias = r4(cf(m1, 3)), m2_logdias = r4(cf(m2, 3)), m2_pascua = r4(cf(m2, 4))))
b <- cf(m2, 3)
cat("t contra 1 =", r4((b[1] - 1) / b[2]), "· IC95 =", round(b[1] + c(-1, 1) * 1.96 * b[2], 2),
    "· exp(pascua)-1 =", r4(exp(coef(m2)[[4]]) - 1), "· ΔAICc =", r4(m0$aicc - m2$aicc), "\n")
ent <- window(la, end = c(1958, 12)); obs <- as.numeric(window(AirPassengers, start = c(1959, 1)))
cat("observaciones de entrenamiento:", length(ent), "· nobs del airline de entrenamiento:",
    Arima(ent, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))$nobs, "\n")
g0 <- Arima(ent, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))
g2 <- Arima(ent, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12), xreg = X[1:120, ])
p0 <- exp(as.numeric(forecast(g0, h = 24)$mean)); p2 <- exp(as.numeric(forecast(g2, xreg = X[121:144, ])$mean))
met <- function(p) { e <- obs - p; c(rmse = sqrt(mean(e^2)), mae = mean(abs(e)), mape = 100 * mean(abs(e / obs))) }
print(round(rbind(airline = met(p0), calendario = met(p2)), 2))
# días laborables (lunes a viernes) de los meses de 31 días, 2015-2026
f31 <- seq(as.Date("2015-01-01"), as.Date("2026-12-01"), by = "month")
lab <- sapply(f31, function(f) { dd <- seq(f, by = "day", length.out = 31); dd <- dd[format(dd, "%m") == format(f, "%m")]
  c(largo = length(dd), lab = sum(!format(dd, "%u") %in% c("6", "7"))) })
print(table(lab["lab", lab["largo", ] == 31]))

sec("M9 · Arima en niveles = Arima sobre las series diferenciadas (c5-m9-57)")
dd <- function(v) diff(diff(v, lag = 12))
Xs <- ts(X, start = start(la), frequency = 12)
mD <- Arima(dd(la), order = c(0, 0, 1), seasonal = list(order = c(0, 0, 1), period = 12), xreg = dd(Xs), include.mean = FALSE)
print(round(rbind(niveles = coef(m2), diferenciada = coef(mD)), 4))
cat("loglik niveles", round(m2$loglik, 3), "· diferenciada", round(mD$loglik, 3), "\n")

# ---------------------------------------------------------------- M10
sec("M10 · m grande (c5-m10-51, -04, -07)")
cat("156 - 52 =", 156 - 52, "· ncol(fourier(K=6), m=12) =", ncol(fourier(la, K = 6)), "· rango =", qr(fourier(la, K = 6))$rank, "\n")
set.seed(1); z <- ts(3 * sin(2 * pi * (1:800) / 365) + rnorm(800), frequency = 365)
cat("auto.arima(z):", as.character(auto.arima(z)), "· floor(800/1095) =", floor(800 / 1095), "\n")
cuerpo <- paste(deparse(auto.arima), collapse = "\n")
print(regmatches(cuerpo, gregexpr("max\\.[PQ] <- min\\([^\n]*", cuerpo))[[1]])
cat("nsdiffs max.D por defecto:", formals(nsdiffs)$max.D, "\n")
dm <- cbind(seasonaldummy(la)); fz <- fourier(la, K = 6)
cat("ajuste armónico K=6 frente a 11 indicadoras (máx. dif. de valores ajustados):",
    signif(max(abs(fitted(lm(as.numeric(la) ~ fz)) - fitted(lm(as.numeric(la) ~ dm)))), 3), "\n")

sec("M10 · armónica, airline, STL (c5-m10-54, -09, -58)")
arm <- lapply(1:6, function(K) auto.arima(la, xreg = fourier(la, K = K), seasonal = FALSE, stepwise = FALSE, approximation = FALSE))
print(data.frame(K = 1:6, modelo = sapply(arm, as.character), aicc = round(sapply(arm, `[[`, "aicc"), 2), nobs = sapply(arm, `[[`, "nobs")))
cat("airline AICc", round(m0$aicc, 2), "nobs", m0$nobs, "· K=5 − airline:", round(arm[[5]]$aicc - m0$aicc, 2), "\n")
s <- stlm(la, s.window = "periodic", method = "arima"); cat("stlm:", as.character(s$model), "\n")

# ---------------------------------------------------------------- M11
sec("M11 · una partición, ocho métodos (c5-m11-04, -85, -07, -84, -89)")
apb <- AirPassengers; ento <- window(apb, end = c(1958, 12))
md <- function(p) exp(as.numeric(p))
F6 <- auto.arima(ent, xreg = fourier(ent, K = 6), seasonal = FALSE, stepwise = FALSE, approximation = FALSE)
aa_ent <- auto.arima(ent, stepwise = FALSE, approximation = FALSE)
pron <- list(ets_log = md(forecast(ets(ent), h = 24)$mean),
             armonica = md(forecast(F6, xreg = fourier(ent, K = 6, h = 24))$mean),
             stl = md(forecast(stlm(ent, s.window = "periodic", method = "arima"), h = 24)$mean),
             sarima = p0, auto_arima = md(forecast(aa_ent, h = 24)$mean), calendario = p2,
             ets = as.numeric(forecast(ets(ento), h = 24)$mean), snaive = as.numeric(snaive(ento, h = 24)$mean))
cat("auto.arima(ent):", as.character(aa_ent), "\n")
M <- t(sapply(pron, function(p) c(met(p), sesgo = mean(obs - p)))); print(round(M, 2))
cat("rango por RMSE:", names(sort(M[, "rmse"])), "\n"); cat("rango por MAE:", names(sort(M[, "mae"])), "\n"); cat("rango por MAPE:", names(sort(M[, "mape"])), "\n")
cat("RMSE sarima / ets_log =", round(M["sarima", "rmse"] / M["ets_log", "rmse"], 3), "· all(obs > sarima):", all(obs > p0), "\n")
tot <- colSums(matrix(as.numeric(apb), nrow = 12)); names(tot) <- 1949:1960
cr <- round(100 * (tot[-1] / tot[-12] - 1), 1); print(cr)
cat("sin 1958: min", min(cr[names(cr) != "1958"]), "max", max(cr[names(cr) != "1958"]), "\n")
crece <- function(p) round(100 * c(sum(p[1:12]) / tot[["1958"]] - 1, sum(p[13:24]) / sum(p[1:12]) - 1), 1)
print(rbind(sarima = crece(p0), ets_log = crece(pron$ets_log), armonica = crece(pron$armonica)))
aicK <- sapply(1:6, function(K) auto.arima(ent, xreg = fourier(ent, K = K), seasonal = FALSE, stepwise = FALSE, approximation = FALSE)$aicc)
print(round(aicK, 2)); Kb <- which.min(aicK)
FK <- auto.arima(ent, xreg = fourier(ent, K = Kb), seasonal = FALSE, stepwise = FALSE, approximation = FALSE)
cat("K elegido sin fuga:", Kb, "· RMSE", round(met(md(forecast(FK, xreg = fourier(ent, K = Kb, h = 24))$mean))[1], 2), "\n")
cat("K de la serie completa (mínimo AICc del M10):", which.min(sapply(arm, `[[`, "aicc")), "\n")

sec("M11 · origen móvil (c5-m11-05, -06, -85, -08)")
metodos <- list(
  sarima = function(l, o, h) md(forecast(Arima(l, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12)), h = h)$mean),
  ets_log = function(l, o, h) md(forecast(ets(l), h = h)$mean),
  stl = function(l, o, h) md(forecast(stlm(l, s.window = "periodic", method = "arima"), h = h)$mean),
  armonica = function(l, o, h) md(forecast(auto.arima(l, xreg = fourier(l, K = 6), seasonal = FALSE), xreg = fourier(l, K = 6, h = h))$mean),
  ets = function(l, o, h) as.numeric(forecast(ets(o), h = h)$mean),
  snaive = function(l, o, h) as.numeric(snaive(o, h = h)$mean))
orig <- 72:132
E <- lapply(orig, function(k) { hh <- min(24, 144 - k)
  l <- ts(as.numeric(la)[1:k], start = c(1949, 1), frequency = 12); o <- ts(as.numeric(apb)[1:k], start = c(1949, 1), frequency = 12)
  sapply(metodos, function(f) as.numeric(apb)[k + 1:hh] - f(l, o, hh)) })
mes <- format(seq(as.Date("1949-01-01"), by = "month", length.out = 144), "%Y-%m")
cat("primer y último origen:", mes[72], mes[132], "\n")
R12 <- t(sapply(E[orig <= 132], function(e) sqrt(colMeans(e[1:12, ]^2))))
R24 <- t(sapply(E[orig <= 120], function(e) sqrt(colMeans(e[1:24, ]^2))))
cat("orígenes h12:", nrow(R12), "· h24:", nrow(R24), "\n")
print(round(colMeans(R12), 2)); print(round(100 * colMeans(R12 < R12[, "sarima"]), 1))
nb <- orig[apply(R12, 1, which.min) != 1]; cat("SARIMA no es el mejor en", length(nb), ":", mes[nb], "\n")
cat("de ellos entre 1957-05 y 1959-01:", sum(mes[nb] >= "1957-05" & mes[nb] <= "1959-01"), "\n")
print(round(colMeans(R24), 2)); print(round(100 * colMeans(R24 < R24[, "sarima"]), 1))
print(round(colMeans(abs(t(sapply(E, function(e) e[12, ])))), 2))

sec("M11 · ets: parámetros y regresores (c5-m11-02, -87)")
e1 <- ets(la); e2 <- ets(apb)
cat(as.character(e1), length(e1$par), "parámetros ·", as.character(e2), length(e2$par), "parámetros\n")
cat("xreg en formals(ets):", "xreg" %in% names(formals(ets)), "· en auto.arima:", "xreg" %in% names(formals(auto.arima)), "\n")
cat("STL+ARIMA (ent) orden:", as.character(stlm(ent, s.window = "periodic", method = "arima")$model), "\n")
cat("armónica K=6 (ent):", as.character(F6), "· coeficientes", length(coef(F6)), "\n")

sec("M11 · ejercicios sobre co2 y USAccDeaths (c5-m11-42, -45, -46, -49, -51, -92, -93, -91)")
c1 <- Arima(co2, order = c(0, 1, 1), seasonal = list(order = c(0, 1, 1), period = 12))
c0 <- Arima(co2, order = c(0, 1, 1), seasonal = list(order = c(0, 0, 1), period = 12))
cat("airline co2 AICc", round(c1$aicc, 3), "nobs", c1$nobs, "· (0,1,1)(0,0,1) AICc", round(c0$aicc, 3), "nobs", c0$nobs,
    "· LB(24) p sin D", signif(Box.test(residuals(c0), 24, "Ljung-Box", fitdf = 2)$p.value, 3), "\n")
armc <- lapply(1:6, function(K) auto.arima(co2, xreg = fourier(co2, K = K), seasonal = FALSE))
lbp <- function(f) Box.test(residuals(f), 24, "Ljung-Box", fitdf = sum(f$arma[1:4]))$p.value
print(data.frame(K = 1:6, modelo = sapply(armc, as.character), aicc = round(sapply(armc, `[[`, "aicc"), 3),
                 nobs = sapply(armc, `[[`, "nobs"), LB = r4(sapply(armc, lbp))))
cat("airline LB(24, fitdf 2):", r4(Box.test(residuals(c1), 24, "Ljung-Box", fitdf = 2)$p.value), "\n")
ga <- auto.arima(diff(u, 12), d = 0, seasonal = TRUE)
cat("USAcc: nsdiffs seas", nsdiffs(u), "· ocsb", nsdiffs(u, test = "ocsb"), "\n")
pa <- Arima(u, order = c(0, 0, 1), seasonal = list(order = c(0, 1, 1), period = 12))
cat("camino (a) (0,0,1)(0,1,1): LB(24, fitdf 2) p =", signif(Box.test(residuals(pa), 24, "Ljung-Box", fitdf = 2)$p.value, 3), "\n")
