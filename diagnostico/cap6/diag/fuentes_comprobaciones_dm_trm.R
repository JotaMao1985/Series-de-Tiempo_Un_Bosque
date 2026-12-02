# Comprueba, con el código fuente de forecast::dm.test (9.0.2), lo que el M10 afirma del «hueco» del
# contraste naïve contra naïve estacional sobre la TRM (37 orígenes, h = 12): que con el estimador por
# defecto la varianza sale negativa, que con el de Bartlett sale exactamente cero y que dm.test() devuelve error.
# Solo lee precalculo/trm_mensual_2015-01_2026-06.csv. No escribe nada del repo.
suppressMessages(library(forecast))
raiz <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), "..", "..", ".."))
d <- read.csv(file.path(raiz, "precalculo", "trm_mensual_2015-01_2026-06.csv"))
trm <- ts(d$trm, start = c(2015, 1), frequency = 12)
cat("n =", length(trm), "\n")
completos <- function(e) e[which(rowSums(!is.na(e)) == ncol(e)), ]
en <- completos(tsCV(trm, function(x, h) naive(x, h = h), h = 12, initial = 89))
es <- completos(tsCV(trm, function(x, h) snaive(x, h = h), h = 12, initial = 89))
cat("orígenes completos:", nrow(en), "\n")
h <- 12
dd <- c(abs(en[, h]))^2 - c(abs(es[, h]))^2
cv <- acf(dd, lag.max = h - 1, type = "covariance", plot = FALSE)$acf[, , 1]
n <- length(dd)
cat("var larga (acf)     :", sum(c(cv[1], 2 * cv[-1])) / n, "\n")
cat("var larga (bartlett):", sum(c(cv[1], 2 * (1 - seq_len(h - 1) / h) * cv[-1])) / n, "\n")
r1 <- withCallingHandlers(try(dm.test(en[, h], es[, h], h = h, power = 2), silent = TRUE),
  warning = function(w) { cat("AVISO (acf):", conditionMessage(w), "\n"); invokeRestart("muffleWarning") })
cat("acf      ->", if (inherits(r1, "try-error")) paste("ERROR:", r1) else sprintf("DM = %.4f p = %.4f parámetro = %s", r1$statistic, r1$p.value, paste(r1$parameter, collapse = "/")), "\n")
r2 <- withCallingHandlers(try(dm.test(en[, h], es[, h], h = h, power = 2, varestimator = "bartlett"), silent = TRUE),
  warning = function(w) { cat("AVISO (bartlett):", conditionMessage(w), "\n"); invokeRestart("muffleWarning") })
cat("bartlett ->", if (inherits(r2, "try-error")) paste("ERROR:", r2) else sprintf("DM = %.4f p = %.4f parámetro = %s", r2$statistic, r2$p.value, paste(r2$parameter, collapse = "/")), "\n")
