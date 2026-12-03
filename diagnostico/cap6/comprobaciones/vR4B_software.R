# Verificador B · R4 del cap. 6 (M7–M12): recalcula desde cero las cifras de las
# entradas `propia` (y de las citables que llevan cifras) con un bucle de origen
# móvil escrito aquí, sin leer el JSON ni reutilizar genera_cap6.R ni los guiones
# de los lectores. Solo comparte con el generador la especificación de los
# métodos (la que el capítulo declara en sus bloques de código).
#
# Uso: Rscript diagnostico/cap6/comprobaciones/vR4B_software.R > diagnostico/cap6/comprobaciones/vR4B_software.out
suppressPackageStartupMessages({ library(forecast); library(jsonlite) })
cat(R.version.string, "· forecast", as.character(packageVersion("forecast")), "\n\n")
f4 <- function(x) formatC(x, digits = 4, format = "f")

raiz <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE)[1])), "../../.."))
dat <- fromJSON(file.path(raiz, "precalculo/salidas/datos_series.json"))
trm <- ts(dat$trm$valores, start = dat$trm$inicio, frequency = dat$trm$frecuencia)
ap <- AirPassengers; nilo <- Nile
stopifnot(all.equal(as.numeric(ap), as.numeric(dat$airpassengers$valores)),
          all.equal(as.numeric(nilo), as.numeric(dat$nilo$valores)))

# ---- métodos: devuelven media y bandas 80/95 en la escala original ----------
banda <- function(fc, trans = identity) list(
  m = trans(as.numeric(fc$mean)),
  l80 = trans(as.numeric(fc$lower[, "80%"])), u80 = trans(as.numeric(fc$upper[, "80%"])),
  l95 = trans(as.numeric(fc$lower[, "95%"])), u95 = trans(as.numeric(fc$upper[, "95%"])))
LV <- c(80, 95)
met <- list(
  media  = function(y, h) banda(meanf(y, h = h, level = LV)),
  naive  = function(y, h) banda(naive(y, h = h, level = LV)),
  snaive = function(y, h) banda(snaive(y, h = h, level = LV)),
  deriva = function(y, h) banda(rwf(y, h = h, drift = TRUE, level = LV)),
  sarima = function(y, h) banda(forecast(Arima(y, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0), h = h, level = LV)),
  ets    = function(y, h) banda(forecast(ets(log(y)), h = h, level = LV), exp),
  stl    = function(y, h) banda(forecast(stlm(log(y), s.window = "periodic", method = "arima"), h = h, level = LV), exp),
  auto   = function(y, h) { a <- auto.arima(y, lambda = 0); r <- banda(forecast(a, h = h, level = LV))
                            r$orden <- paste(arimaorder(a), collapse = ","); r })

recorre <- function(y, f, origenes, h, ventana = NULL) {
  out <- list(e = matrix(NA, length(origenes), h), l80 = NULL)
  E <- L80 <- U80 <- L95 <- U95 <- matrix(NA, length(origenes), h); ord <- character(length(origenes))
  for (i in seq_along(origenes)) {
    Tt <- origenes[i]; ini <- if (is.null(ventana)) 1 else Tt - ventana + 1
    fc <- f(window(y, start = time(y)[ini], end = time(y)[Tt]), h)
    real <- as.numeric(y)[(Tt + 1):(Tt + h)]
    E[i, ] <- real - fc$m; L80[i, ] <- fc$l80; U80[i, ] <- fc$u80; L95[i, ] <- fc$l95; U95[i, ] <- fc$u95
    if (!is.null(fc$orden)) ord[i] <- fc$orden
  }
  R <- t(sapply(origenes, function(Tt) as.numeric(y)[(Tt + 1):(Tt + h)]))
  list(e = E, real = R, l80 = L80, u80 = U80, l95 = L95, u95 = U95, orden = ord)
}
wink <- function(r, l, u, a) (u - l) + (2 / a) * pmax(l - r, 0) + (2 / a) * pmax(r - u, 0)
resume <- function(o, Q) {
  e <- o$e; r <- o$real
  c(rmse = sqrt(mean(e^2)), mae = mean(abs(e)), mape = 100 * mean(abs(e / r)),
    smape = 200 * mean(abs(e) / (abs(r) + abs(r - e))), mase = mean(abs(e)) / Q,
    me = mean(e), cob80 = 100 * mean(r >= o$l80 & r <= o$u80), cob95 = 100 * mean(r >= o$l95 & r <= o$u95),
    wink95 = mean(wink(r, o$l95, o$u95, 0.05)), ancho95 = mean(o$u95 - o$l95),
    sigma95 = mean((o$u95 - o$l95) / (2 * qnorm(0.975))))
}
dmp <- function(e1, e2, h, est = "acf") {
  w <- NULL
  z <- withCallingHandlers(tryCatch(dm.test(e1, e2, h = h, power = 2, varestimator = est), error = function(x) x),
                           warning = function(x) { w <<- conditionMessage(x); invokeRestart("muffleWarning") })
  if (inherits(z, "error")) return(sprintf("ERROR (%s) aviso=%s", conditionMessage(z), w))
  sprintf("DM %s p %s h_usado %s%s", f4(z$statistic), f4(z$p.value), z$parameter, if (is.null(w)) "" else paste0(" AVISO: ", w))
}

# ============================================================================
cat("== M7 · simulador del M1: RMSE fuera de muestra del airline desde los cortes 72, 78, ..., 132\n")
rf <- sapply(seq(72, 132, 6), function(Tt) {
  fit <- Arima(window(ap, end = time(ap)[Tt]), order = c(0,1,1), seasonal = c(0,1,1), lambda = 0)
  sqrt(mean((as.numeric(ap)[(Tt + 1):(Tt + 12)] - as.numeric(forecast(fit, h = 12)$mean))^2)) })
cat("   mín", f4(min(rf)), "máx", f4(max(rf)), "\n")

cat("\n== M7–M9 · backtest de AirPassengers: orígenes 72..132, h = 12\n")
orig <- 72:132; cat("   orígenes:", length(orig), "· primero", format(time(ap)[72]), "(", floor(time(ap)[72]), "mes", cycle(ap)[72], ")\n")
Qap <- mean(abs(diff(as.numeric(ap)[1:72], lag = 12)))
t_ini <- list(); res <- list()
for (k in names(met)) { t0 <- proc.time()[3]; res[[k]] <- recorre(ap, met[[k]], orig, 12); t_ini[[k]] <- proc.time()[3] - t0 }
tab <- t(sapply(res, resume, Q = Qap)); tab <- cbind(tab, sesgo_rel = tab[, "me"] / tab[, "rmse"], seg = unlist(t_ini))
print(round(tab, 4))
for (mm in c("rmse", "mae", "mape", "smape", "mase")) cat("   orden", mm, ":", paste(rownames(tab)[order(tab[, mm])], collapse = " "), "\n")
cat("   orden por |cob95 - 95|:", paste(rownames(tab)[order(abs(tab[, "cob95"] - 95))], collapse = " "), "\n")
cat("   orden por Winkler95:", paste(rownames(tab)[order(tab[, "wink95"])], collapse = " "), "\n")
cat("   orden por ancho95:", paste(rownames(tab)[order(tab[, "ancho95"])], collapse = " "), "\n")
cat("   orden por segundos:", paste(rownames(tab)[order(tab[, "seg"])], collapse = " "), "\n")
cat("   naïve estacional: sesgo medio", f4(tab["snaive", "me"]), "· sigma media", f4(tab["snaive", "sigma95"]),
    "· cociente", f4(tab["snaive", "me"] / tab["snaive", "sigma95"]), "· con los redondeados 38.68/31.84 =", f4(38.68 / 31.84), "\n")
cat("   cobertura del naïve estacional por horizonte al 80:",
    f4(100 * colMeans(res$snaive$real >= res$snaive$l80 & res$snaive$real <= res$snaive$u80)), "\n")
cat("   ... al 95:", f4(100 * colMeans(res$snaive$real >= res$snaive$l95 & res$snaive$real <= res$snaive$u95)), "\n")
cat("   SARIMA cobertura por horizonte 80 (mín):", f4(min(100 * colMeans(res$sarima$real >= res$sarima$l80 & res$sarima$real <= res$sarima$u80))),
    " 95 (mín):", f4(min(100 * colMeans(res$sarima$real >= res$sarima$l95 & res$sarima$real <= res$sarima$u95))), "\n")
rh <- sapply(res, function(o) sqrt(colMeans(o$e^2)))
cat("   RMSE por horizonte (filas h = 1..12):\n"); print(round(rh, 4))
cat("   RMSE medio de los 61 RMSE por origen (SARIMA):", f4(mean(sqrt(rowMeans(res$sarima$e^2)))), "\n")
cat("   MASE del SARIMA", f4(tab["sarima", "mase"]), "· 1 - MASE =", f4(1 - tab["sarima", "mase"]), "\n")
po <- function(k) sqrt(rowMeans(res[[k]]$e^2))
cat("   SARIMA gana al naïve estacional por RMSE de origen en", sum(po("sarima") < po("snaive")), "de 61 =",
    f4(100 * mean(po("sarima") < po("snaive"))), "%\n")
cat("   SARIMA frente a auto.arima por RMSE de origen: gana", sum(po("sarima") < po("auto") - 1e-9),
    "· empata", sum(abs(po("sarima") - po("auto")) < 1e-9), "· pierde", sum(po("sarima") > po("auto") + 1e-9), "\n")
cat("   órdenes de auto.arima:"); print(table(res$auto$orden))
cat("   empates = orígenes con el airline:", all((abs(po("sarima") - po("auto")) < 1e-9) == (res$auto$orden == "0,1,1,0,1,1,12")), "\n")
for (hh in 1:12) cat("   ganadas del SARIMA frente a auto.arima a h =", hh, ":",
                     sum(abs(res$sarima$e[, hh]) < abs(res$auto$e[, hh]) - 1e-9), "· empates",
                     sum(abs(abs(res$sarima$e[, hh]) - abs(res$auto$e[, hh])) < 1e-9), "\n")

cat("\n   Diebold–Mariano (SARIMA = método 1):\n")
pmin_auto <- Inf
for (k in c("auto", "ets", "stl", "snaive", "deriva", "naive", "media")) for (hh in c(1, 6, 12)) for (est in c("acf", "bartlett"))
  cat("   ", k, "h =", hh, est, ":", dmp(res$sarima$e[, hh], res[[k]]$e[, hh], hh, est), "\n")
for (hh in 1:12) for (est in c("acf", "bartlett")) {
  z <- suppressWarnings(dm.test(res$sarima$e[, hh], res$auto$e[, hh], h = hh, varestimator = est)); pmin_auto <- min(pmin_auto, z$p.value) }
cat("   p mínimo SARIMA frente a auto.arima en h = 1..12 con los dos estimadores:", f4(pmin_auto), "\n")
d12 <- res$sarima$e[, 12]^2 - res$ets$e[, 12]^2
g <- acf(d12, lag.max = 11, type = "covariance", plot = FALSE, demean = TRUE)$acf[, 1, 1]
cat("   varianza de largo plazo sarima-ets h=12: acf", f4(g[1] + 2 * sum(g[-1])), "· autocovarianzas usadas:", length(g), "(rezagos 0..11)\n")

cat("\n== M7 · ventana deslizante w = 72 (SARIMA)\n")
rw <- recorre(ap, met$sarima, orig, 12, ventana = 72)
cat("   RMSE global", f4(sqrt(mean(rw$e^2))), "· h=1", f4(sqrt(mean(rw$e[, 1]^2))), "· h=12", f4(sqrt(mean(rw$e[, 12]^2))),
    "· cociente h=12", f4(sqrt(mean(rw$e[, 12]^2)) / rh[12, "sarima"]), "· diferencia h=1", f4(rh[1, "sarima"] - sqrt(mean(rw$e[, 1]^2))), "\n")
cat("   cocientes deslizante/expansiva por horizonte:", f4(sqrt(colMeans(rw$e^2)) / rh[, "sarima"]), "\n")

cat("\n== M7 · tsCV: recuentos, primer origen e initial frente a window\n")
fs <- function(x, h) forecast(Arima(x, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0), h = h)
lon <- integer(0)
fs2 <- function(x, h) { lon <<- c(lon, length(x)); fs(x, h) }
e71 <- tsCV(ap, fs, h = 12, initial = 71)
e72 <- tsCV(ap, fs, h = 12, initial = 72)
ew  <- tsCV(ap, fs2, h = 12, window = 72)
cat("   dim", dim(e71), "· errores por columna (initial = 71):", colSums(!is.na(e71)), "\n")
pri <- function(e) min(which(rowSums(!is.na(e)) > 0))
cat("   primer origen con error: initial 71 →", pri(e71), "· initial 72 →", pri(e72), "· window 72 →", pri(ew),
    "· longitudes de la ventana: ", paste(range(lon), collapse = "–"), "\n")
comp71 <- e71[complete.cases(e71), ]; comp72 <- e72[complete.cases(e72), ]
cat("   initial 71, filas completas", nrow(comp71), "RMSE", f4(sqrt(mean(comp71^2))),
    "· initial 72 completas", nrow(comp72), f4(sqrt(mean(comp72^2))), "sin filtrar", f4(sqrt(mean(e72^2, na.rm = TRUE))), "\n")
cat("   colMeans con na.rm: h=1", f4(sqrt(mean(e71[, 1]^2, na.rm = TRUE))), "(", sum(!is.na(e71[, 1])), ") · h=12",
    f4(sqrt(mean(e71[, 12]^2, na.rm = TRUE))), "· filas completas h=1", f4(sqrt(mean(comp71[, 1]^2))), "\n")
cat("   mis errores = los de tsCV en filas completas:", isTRUE(all.equal(unname(comp71), unname(res$sarima$e))), "\n")

# ============================================================================
cat("\n== M8 · aviso de dm.test: varianza acf negativa → recálculo con h = 1\n")
encontrado <- FALSE
for (s in 1:200) {
  set.seed(s); a <- rnorm(61); b <- rnorm(61, sd = 1.3)
  d <- a^2 - b^2; gg <- acf(d, lag.max = 11, type = "covariance", plot = FALSE)$acf[, 1, 1]
  if (gg[1] + 2 * sum(gg[-1]) < 0) { encontrado <- TRUE; break }
}
if (encontrado) {
  cat("   semilla", s, "varianza acf", f4(gg[1] + 2 * sum(gg[-1])), "\n")
  cat("   h = 12 acf      :", dmp(a, b, 12, "acf"), "\n")
  cat("   h = 1           :", dmp(a, b, 1, "acf"), "\n")
  cat("   h = 12 bartlett :", dmp(a, b, 12, "bartlett"), "\n")
  z <- suppressWarnings(dm.test(a, b, h = 12)); cat("   print del objeto devuelto:\n"); print(z)
}
cat("   cuerpo de dm.test: factor de Harvey–Leybourne–Newbold →",
    any(grepl("n + 1 - 2 * h", deparse(body(dm.test)), fixed = TRUE)), "\n")
cat("   signo: e1 pequeño, e2 grande →", dmp(rnorm(61, sd = 0.5), rnorm(61, sd = 2), 1), "\n")

# ============================================================================
cat("\n== M9 · normalidad de residuales\n")
skw <- function(x) { x <- x - mean(x); mean(x^3) / mean(x^2)^1.5 }
krt <- function(x) { x <- x - mean(x); mean(x^4) / mean(x^2)^2 }
r_ap <- residuals(Arima(ap, order = c(0,1,1), seasonal = c(0,1,1), lambda = 0))
r_ni <- residuals(Arima(nilo, order = c(1,1,1)))
r_tr <- residuals(Arima(trm, order = c(0,1,0)))
cat("   Shapiro p: airline", f4(shapiro.test(r_ap)$p.value), "· Nilo", f4(shapiro.test(r_ni)$p.value), "· TRM", f4(shapiro.test(r_tr)$p.value), "\n")
cat("   TRM: n", length(r_tr), "curtosis", f4(krt(r_tr)), "asimetría", f4(skw(r_tr)), "\n")
z <- as.numeric(r_tr) / sd(r_tr)
cat("   fuera de ±1.96:", sum(abs(z) > 1.96), "=", f4(100 * mean(abs(z) > 1.96)), "% · fuera de ±2.576:", sum(abs(z) > 2.576), "=", f4(100 * mean(abs(z) > 2.576)), "%\n")
cat("   (con la escala sqrt(sigma2) del modelo:", f4(100 * mean(abs(r_tr) / sqrt(Arima(trm, order = c(0,1,0))$sigma2) > 1.96)), "% y",
    f4(100 * mean(abs(r_tr) / sqrt(Arima(trm, order = c(0,1,0))$sigma2) > 2.576)), "%)\n")
cat("   Winkler: 2/0.05 =", 2 / 0.05, "· intervalo (95,105) con y = 106 →", wink(106, 95, 105, 0.05), "\n")
an <- seq(0, 20, 0.5); wv <- sapply(an, function(w) wink(100, 96 - w / 2, 96 + w / 2, 0.05))
im <- which.min(wv); cat("   y = 100, centro 96: ancho óptimo", an[im], "· W", wv[im], "· estrechar 1:", wink(100, 96 - (an[im] - 1) / 2, 96 + (an[im] - 1) / 2, 0.05) - wv[im],
    "· ensanchar 1:", wink(100, 96 - (an[im] + 1) / 2, 96 + (an[im] + 1) / 2, 0.05) - wv[im], "\n")

# ============================================================================
cat("\n== M10 · TRM: T0 = 90, h = 12\n")
ot <- 90:(length(trm) - 12); cat("   orígenes", length(ot), "· primero", floor(time(trm)[90]), "mes", cycle(trm)[90], "\n")
mt <- list(naive = met$naive, media = met$media, deriva = met$deriva, snaive = met$snaive,
           ets = function(y, h) banda(forecast(ets(y), h = h, level = LV)),
           auto = function(y, h) { a <- auto.arima(y); r <- banda(forecast(a, h = h, level = LV)); r$orden <- paste(arimaorder(a), collapse = ","); r })
Q1 <- mean(abs(diff(as.numeric(trm)[1:90]))); Q12 <- mean(abs(diff(as.numeric(trm)[1:90], lag = 12)))
cat("   Q a un paso", f4(Q1), "· Q estacional", f4(Q12), "· cociente", f4(Q12 / Q1), "· entrenamiento", format(time(trm)[1]), "a", floor(time(trm)[90]), cycle(trm)[90], "\n")
rt <- lapply(mt, function(f) recorre(trm, f, ot, 12))
tt <- t(sapply(rt, resume, Q = Q1)); print(round(tt, 4))
cat("   ETS/naïve", f4(tt["ets", "rmse"] / tt["naive", "rmse"]), "· auto/naïve", f4(tt["auto", "rmse"] / tt["naive", "rmse"]), "\n")
cat("   MASE del naïve por horizonte:", f4(colMeans(abs(rt$naive$e)) / Q1), "\n")
cat("   naïve estacional = naïve a h = 12:", max(abs(rt$naive$e[, 12] - rt$snaive$e[, 12])), "· a h = 1:", max(abs(rt$naive$e[, 1] - rt$snaive$e[, 1])), "\n")
for (k in c("media", "deriva", "snaive", "ets", "auto")) for (hh in c(1, 6, 12))
  cat("   naïve vs", k, "h =", hh, ":", dmp(rt$naive$e[, hh], rt[[k]]$e[, hh], hh), "\n")
cat("   hueco con bartlett:", dmp(rt$naive$e[, 12], rt$snaive$e[, 12], 12, "bartlett"), "\n")
fc1 <- naive(window(trm, end = time(trm)[90]), h = 12)
cat("   accuracy() por defecto, MASE:", f4(accuracy(fc1, trm)["Test set", "MASE"]), "· con d = 1, D = 0:",
    f4(accuracy(fc1, trm, d = 1, D = 0)["Test set", "MASE"]), "\n")
n_mod <- sapply(ot, function(Tt) { x <- capture.output(auto.arima(window(trm, end = time(trm)[Tt]), trace = TRUE)); sum(grepl("^ ARIMA", x)) })
cat("   modelos probados por auto.arima por origen: mín", min(n_mod), "mediana", median(n_mod), "máx", max(n_mod), "\n")

cat("\n== M10 · Nilo\n")
mn <- list(arima111 = function(y, h) banda(forecast(Arima(y, order = c(1,1,1)), h = h, level = LV)),
           naive = met$naive, media = met$media, deriva = met$deriva,
           auto = function(y, h) { a <- auto.arima(y); r <- banda(forecast(a, h = h, level = LV)); r$orden <- paste(arimaorder(a), collapse = ","); r },
           escalon = function(y, h) banda(forecast(Arima(y, order = c(0,0,0), xreg = as.numeric(time(y) >= 1899)), xreg = rep(1, h), level = LV)),
           escalon_ar1 = function(y, h) banda(forecast(Arima(y, order = c(1,0,0), xreg = as.numeric(time(y) >= 1899)), xreg = rep(1, h), level = LV)))
cat("   n", length(nilo), "· de", start(nilo)[1], "a", end(nilo)[1], "· 1899 es la observación", which(time(nilo) == 1899), "\n")
pp <- sapply(mn, function(f) { fc <- f(window(nilo, end = 1950), 20); r <- as.numeric(window(nilo, start = 1951))
  c(rmse = sqrt(mean((r - fc$m)^2)), cob95 = 100 * mean(r >= fc$l95 & r <= fc$u95)) })
cat("   partición 1871–1950 / 1951–1970 (n =", length(window(nilo, end = 1950)), "y", length(window(nilo, start = 1951)), "):\n"); print(round(pp, 4))
cat("   orden en la partición:", paste(colnames(pp)[order(pp["rmse", ])], collapse = " "), "\n")
cat("   deriva frente a naïve: (naive - deriva)/naive =", f4(100 * (pp["rmse", "naive"] - pp["rmse", "deriva"]) / pp["rmse", "naive"]), "%\n")
on <- 60:95; cat("   orígenes", length(on), "· primero", time(nilo)[60], "\n")
rn <- lapply(mn, function(f) recorre(nilo, f, on, 5))
Qn <- mean(abs(diff(as.numeric(nilo)[1:60])))
tn <- t(sapply(rn, resume, Q = Qn)); print(round(tn[, c("rmse", "mae", "mase", "cob95", "wink95")], 4))
cat("   orden por RMSE:", paste(rownames(tn)[order(tn[, "rmse"])], collapse = " "), "\n")
cat("   orden por Winkler:", paste(rownames(tn)[order(tn[, "wink95"])], collapse = " "), "\n")
cat("   órdenes de auto.arima:"); print(table(rn$auto$orden))
for (k in setdiff(names(mn), "arima111")) for (hh in c(1, 3, 5))
  cat("   ARIMA(1,1,1) vs", k, "h =", hh, ":", dmp(rn$arima111$e[, hh], rn[[k]]$e[, hh], hh), "\n")
cat("\nfin\n")
