# Lector E · R4 cap. 5 · comprobaciones del M10 (R 4.6.0, forecast 9.0.2)
suppressMessages(library(forecast))
cat("forecast", as.character(packageVersion("forecast")), "|", R.version.string, "\n\n")

cat("[1] fourier(): columnas devueltas para K = m/2 (m = 12)\n")
ap <- log(AirPassengers)
for (K in 1:6) cat(sprintf("K=%d  ncol=%d  rango=%d  (2K=%d)\n", K, ncol(fourier(ap, K = K)),
                           qr(fourier(ap, K = K))$rank, 2*K))
x6 <- fourier(ap, K = 6)
cat("columnas de K=6:", paste(colnames(x6), collapse = " "), "\n")
cat("el seno de frecuencia m/2 vale cero en todos los instantes enteros:",
    all(abs(sin(2*pi*6*(1:144)/12)) < 1e-12), "\n")
# equivalencia con indicadoras: mismo ajuste que 11 indicadoras mensuales
t_ <- 1:144
Xd <- model.matrix(~ factor(cycle(ap)))                # 12 niveles: constante + 11 indicadoras
Xf <- cbind(1, x6)
ajuste_d <- fitted(lm(as.numeric(ap) ~ Xd - 1)); ajuste_f <- fitted(lm(as.numeric(ap) ~ Xf - 1))
cat("max |ajuste armonico K=6 - ajuste con 11 indicadoras|:", signif(max(abs(ajuste_d - ajuste_f)), 3), "\n\n")

cat("[2] Bloque de R del M10 · «por que con m grande»\n")
set.seed(1); n <- 156
y <- ts(10 + 0.02*(1:n) + 2*sin(2*pi*(1:n)/52) + rnorm(n, 0, 0.5), frequency = 52)
cat("n - 52 =", n - 52, "\n")
cat("ncol(fourier(y, K = 3)) =", ncol(fourier(y, K = 3)), "\n")
z <- ts(3 * sin(2 * pi * (1:800) / 365) + rnorm(800), frequency = 365)
cat("auto.arima(z):", as.character(auto.arima(z)), "\n")
cat("floor(length(z) / (3 * 365)) =", floor(length(z) / (3 * 365)), "\n")
cat("floor(n/3/m) en el cuerpo de auto.arima:",
    any(grepl("max.P <- min(max.P, floor(serieslength/3/m))", deparse(auto.arima), fixed = TRUE)),
    any(grepl("max.Q <- min(max.Q, floor(serieslength/3/m))", deparse(auto.arima), fixed = TRUE)), "\n")
cat("y 3m = 1095 observaciones:", 3 * 365, "\n\n")

cat("[3] STL + ARIMA\n")
s <- stlm(ap, s.window = "periodic", method = "arima")
cat(as.character(s$model), "\n")
print(round(c(aic = s$model$aic, aicc = s$model$aicc), 2))

cat("[4] Nobs del airline (131) y de la armonica (143)\n")
cat(Arima(ap, order=c(0,1,1), seasonal=list(order=c(0,1,1), period=12))$nobs, "\n")
f5 <- auto.arima(ap, xreg = fourier(ap, K = 5), seasonal = FALSE, stepwise = FALSE, approximation = FALSE)
cat("armonica K=5:", as.character(f5), " nobs =", f5$nobs, " aicc =", round(f5$aicc, 2), "\n")
