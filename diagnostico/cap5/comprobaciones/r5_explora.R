# R5 del capitulo 5 · exploracion previa de las series de cada practica (no es fuente de cifras del capitulo:
# las cifras que se publican salen de r5_bloques/*.R y de r5_cifras.R).
suppressPackageStartupMessages({library(forecast); library(fpp3)})
options(width = 150, warn = 1)
lb <- function(f, h, k) Box.test(residuals(f), lag = h, type = "Ljung-Box", fitdf = k)$p.value
tots <- function(idx, v) ts(v, start = c(lubridate::year(as.Date(idx[1])), lubridate::month(as.Date(idx[1]))), frequency = 12)
rejilla <- function(z, d, D, m, pmax = 2, qmax = 2, deriva = FALSE, h = min(2*m, floor(length(z)/5))) {
  res <- NULL
  for (p in 0:pmax) for (q in 0:qmax) for (P in 0:1) for (Q in 0:1) {
    f <- tryCatch(Arima(z, order = c(p,d,q), seasonal = list(order = c(P,D,Q), period = m), include.drift = deriva, method = "ML"),
                  error = function(e) NULL)
    if (is.null(f)) next
    res <- rbind(res, data.frame(m = sprintf("(%d,%d,%d)(%d,%d,%d)", p,d,q,P,D,Q), k = p+q+P+Q, aicc = f$aicc, bic = f$bic, nobs = f$nobs,
                                 lb = lb(f, h, p+q+P+Q)))
  }
  res[order(res$aicc), ]
}
seccion <- commandArgs(TRUE)[1]
if (seccion == "souv") {
  y <- log(as.ts(souvenirs))
  cat("souvenirs n", length(y), "start", start(y), "\n")
  for (dd in list(c(0, TRUE), c(1, FALSE))) { g <- rejilla(y, dd[1], 1, 12, deriva = as.logical(dd[2])); print(head(g, 8)); cat("lb pass", sum(g$lb > .05), "/", nrow(g), "\n") }
}
if (seccion == "a10") {
  a10 <- PBS |> filter(ATC2 == "A10") |> summarise(Cost = sum(Cost)) |> as.ts(); y <- log(a10)
  cat("A10 n", length(y), "start", start(y), "\n")
  g <- rejilla(y, 0, 1, 12, pmax = 3, deriva = TRUE); print(head(g, 10)); cat("lb pass", sum(g$lb > .05), "/", nrow(g), "\n")
  g <- rejilla(y, 1, 1, 12); print(head(g, 6)); cat("lb pass", sum(g$lb > .05), "/", nrow(g), "\n")
}
if (seccion == "cafes") {
  s <- aus_retail |> filter(State == "South Australia", Industry == "Cafes, restaurants and takeaway food services")
  y <- log(tots(s$Month, s$Turnover)); cat("SA cafes n", length(y), "start", start(y), "end", end(y), "\n")
  cat("nsdiffs", nsdiffs(y), nsdiffs(y, test = "ocsb"), "ndiffs tras D", ndiffs(diff(y, 12)), "ndiffs crudo", ndiffs(y), "\n")
  g0 <- rejilla(y, 1, 0, 12); print(head(g0, 5)); g1 <- rejilla(y, 1, 1, 12); print(head(g1, 5))
  # fuera de muestra: ultimos 24
  tr <- window(y, end = c(2016, 12)); te <- window(y, start = c(2017, 1))
  f0 <- Arima(tr, order = c(0,1,1), seasonal = list(order = c(1,0,1), period = 12))
  f1 <- Arima(tr, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12))
  e0 <- exp(te) - exp(forecast(f0, h = length(te))$mean); e1 <- exp(te) - exp(forecast(f1, h = length(te))$mean)
  cat("test n", length(te), "RMSE D0", sqrt(mean(e0^2)), "airline", sqrt(mean(e1^2)), "\n")
}
if (seccion == "births") {
  s <- aus_births |> filter(State == "NSW"); y <- tots(s$Month, s$Births); cat("NSW births n", length(y), start(y), end(y), "\n")
  dias <- monthdays(y)
  for (lg in c(TRUE)) {
    z <- log(y)
    for (ord in list(c(0,1,1,0,1,1), c(2,0,1,0,1,1), c(1,0,1,1,1,1))) {
      f0 <- Arima(z, order = ord[1:3], seasonal = list(order = ord[4:6], period = 12), include.drift = ord[2] == 0)
      f1 <- Arima(z, order = ord[1:3], seasonal = list(order = ord[4:6], period = 12), xreg = cbind(ldias = log(dias)), include.drift = ord[2] == 0)
      b <- coef(f1)["ldias"]; se <- sqrt(diag(f1$var.coef))["ldias"]
      cat(paste(ord, collapse = ""), "AICc", round(f0$aicc, 2), round(f1$aicc, 2), "beta", round(b, 4), "ee", round(se, 4), "t0", round(b/se, 2), "t1", round((b-1)/se, 2),
          "LB0", round(lb(f0, 24, sum(ord[c(1,3,4,6)])), 4), "LB1", round(lb(f1, 24, sum(ord[c(1,3,4,6)])), 4), "\n")
    }
  }
}
if (seccion == "gas") {
  y <- ts(us_gasoline$Barrels, frequency = 365.25/7, start = c(1991, 6)); cat("us_gasoline n", length(y), "freq", frequency(y), "start", start(y), "\n")
  for (K in c(1, 4, 8, 10, 12, 14, 16)) {
    f <- auto.arima(y, xreg = fourier(y, K = K), seasonal = FALSE)
    cat("K", K, "aicc", round(f$aicc, 2), "nobs", f$nobs, as.character(f), "LB", round(lb(f, floor(length(y)/5) , sum(f$arma[1:2])), 4), "\n")
  }
  y52 <- ts(as.numeric(y), frequency = 52, start = c(1991, 6))
  t0 <- Sys.time(); s <- Arima(y52, order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 52)); cat("SARIMA52 aicc", s$aicc, "nobs", s$nobs, "seg", as.numeric(Sys.time()-t0), "\n")
}
if (seccion == "coal") {
  s <- us_employment |> filter(Title == "Mining and Logging: Coal Mining", !is.na(Employed)); y <- tots(s$Month, s$Employed)
  cat("coal n", length(y), start(y), end(y), "\n")
  cat("nsdiffs", nsdiffs(y), nsdiffs(y, test = "ocsb"), "\n"); a <- Acf(diff(y), lag.max = 36, plot = FALSE)$acf; print(round(a[c(2,13,25,37)], 4)); print(1.96/sqrt(length(y)-1))
  g <- Arima(y, order = c(0,1,0), seasonal = list(order = c(1,0,0), period = 12)); print(round(c(coef(g), sqrt(diag(g$var.coef))), 4)); print(c(g$aicc, Arima(y, order = c(0,1,0))$aicc))
  print(auto.arima(y, stepwise = FALSE, approximation = FALSE))
}
if (seccion == "cgas") {
  y <- as.ts(canadian_gas); a <- Acf(diff(y), lag.max = 36, plot = FALSE)$acf; print(round(a[c(13,25,37)], 4))
  for (D in 0:2) { f <- Arima(y, order = c(0,0,1), seasonal = list(order = c(0,D,1), period = 12), include.drift = D == 1)
    cat("D", D, round(coef(f)[c("ma1","sma1")], 4), "ee", round(sqrt(diag(f$var.coef))[2], 4), "nobs", f$nobs, "\n") }
}
if (seccion == "quiz") {
  ser <- list(
    india = {s <- aus_inbound |> filter(Country == "India", Purpose == "Other"); tots(s$Month, s$Count)},
    homicidio = {s <- nsw_offences |> filter(Type == "Homicide"); tots(s$Month, s$Count)},
    persona = {s <- nsw_offences |> filter(Type == "Other offences against the person"); tots(s$Month, s$Count)})
  for (nm in names(ser)) { y <- ser[[nm]]
    a <- Acf(y, lag.max = 36, plot = FALSE)$acf; b <- Acf(diff(y), lag.max = 36, plot = FALSE)$acf
    cat(nm, "n", length(y), start(y), end(y), "niv", round(a[c(2,13,25,37)], 3), "dif", round(b[c(2,13,25,37)], 3), "bandas", round(1.96/sqrt(length(y)), 3), round(1.96/sqrt(length(y)-1), 3), "nsd", nsdiffs(y), nsdiffs(y, test = "ocsb"), "\n")
    for (D in 0:1) { f <- Arima(y, order = c(0,1,1), seasonal = list(order = c(0,D,1), period = 12)); se <- sqrt(diag(f$var.coef))
      cat("   (0,1,1)(0,", D, ",1) Th", round(coef(f)[2], 4), "ee", round(se[2], 4), "dist", round((coef(f)[2]+1)/se[2], 2), "aicc", round(f$aicc, 2), "nobs", f$nobs, "\n") }
  }
  vc <- {s <- aus_retail |> filter(State == "Victoria", Industry == "Cafes, restaurants and takeaway food services"); tots(s$Month, s$Turnover)}
  f <- Arima(log(vc), order = c(0,1,1), seasonal = list(order = c(0,1,1), period = 12), xreg = log(monthdays(vc)))
  cat("vic cafes beta", coef(f)[3], "ee", sqrt(diag(f$var.coef))[3], "LB", lb(f, 24, 2), "\n")
  nt <- {s <- aus_retail |> filter(State == "New South Wales", Industry == "Takeaway food services"); tots(s$Month, s$Turnover)}
  g0 <- rejilla(log(nt), 1, 0, 12); g1 <- rejilla(log(nt), 1, 1, 12); print(head(g0, 3)); print(head(g1, 3))
  print(head(g1[g1$m == "(0,1,1)(0,1,1)", ], 1))
}
