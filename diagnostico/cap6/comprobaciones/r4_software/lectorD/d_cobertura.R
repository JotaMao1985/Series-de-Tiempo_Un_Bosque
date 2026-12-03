# Lector D (R4, cap. 6) · ciclo del M7, vuelta de la etapa 4: ¿una cobertura del 80 % que falla con un 95 %
# que no falla implica sesgo? Simulacion: intervalos normales de nivel nominal 80 % y 95 % (±1.2816 sd, ±1.96 sd)
# sobre errores de pronostico de distintas formas. R 4.6.0.
set.seed(2026); n <- 1e6
cob <- function(e, sd = 1) c(c80 = mean(abs(e) < qnorm(0.9) * sd), c95 = mean(abs(e) < qnorm(0.975) * sd))
sd1 <- function(e) sd(e)
u <- runif(n, -sqrt(3), sqrt(3))            # uniforme, media 0, sd 1: SIN sesgo
cat("errores uniformes sin sesgo (sd 1):          cobertura 80 / 95 = ", round(100 * cob(u), 1), "\n")
b <- rnorm(n, 0.5, 1)                       # normal con sesgo de 0.5 sd
cat("errores normales con sesgo 0.5 (sd 1):       cobertura 80 / 95 = ", round(100 * cob(b), 1), "\n")
b2 <- rnorm(n, 0.3, 1)
cat("errores normales con sesgo 0.3 (sd 1):       cobertura 80 / 95 = ", round(100 * cob(b2), 1), "\n")
t5 <- rt(n, 5) / sqrt(5 / 3)                # t de 5 gl con sd 1 (colas gruesas), sin sesgo
cat("errores t(5) con sd 1, sin sesgo:            cobertura 80 / 95 = ", round(100 * cob(t5), 1), "\n")
s <- rnorm(n, 0, 1.15)                      # varianza subestimada, sin sesgo
cat("errores normales, sd real 1.15 veces la usada, sin sesgo: cobertura 80 / 95 = ", round(100 * cob(s), 1), "\n")
