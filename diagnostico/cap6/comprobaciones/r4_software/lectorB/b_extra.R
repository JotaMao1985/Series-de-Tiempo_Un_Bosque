# Lector B · M3: el patrón «siempre» de la intro del simulador (los 10 orígenes en conflicto)
suppressMessages(library(forecast))
ap <- AirPassengers
fecha <- function(y, i) { tt <- time(y)[i]; sprintf("%d-%02d", floor(tt + 1e-8), round((tt - floor(tt + 1e-8)) * 12) + 1) }
r <- lapply(72:132, function(Tt) {
  tr <- subset(ap, start = 1, end = Tt); real <- as.numeric(ap)[(Tt + 1):(Tt + 12)]
  es <- real - as.numeric(snaive(tr, h = 12)$mean); ed <- real - as.numeric(rwf(tr, h = 12, drift = TRUE)$mean)
  c(T = Tt, rs = sqrt(mean(es^2)), rd = sqrt(mean(ed^2)), ms = mean(abs(es)), md = mean(abs(ed)),
    med_s = median(abs(es)), med_d = median(abs(ed)), max_s = max(abs(es)), max_d = max(abs(ed)),
    n_d_menor_que_min_s = sum(abs(ed) < min(abs(es))), n_d_mayor_que_max_s = sum(abs(ed) > max(abs(es))),
    sd_s = sd(abs(es)), sd_d = sd(abs(ed)))
})
r <- as.data.frame(do.call(rbind, r))
r$conf <- sign(r$rs - r$rd) != sign(r$ms - r$md)
c10 <- r[r$conf, ]
cat("conflictos:", nrow(c10), "\n")
cat("mediana de |e| de la deriva < la del snaive en:", sum(c10$med_d < c10$med_s), "de", nrow(c10), "\n")
cat("máximo de |e| de la deriva > el del snaive en:", sum(c10$max_d > c10$max_s), "de", nrow(c10), "\n")
cat("dispersión de |e| (sd) de la deriva > la del snaive en:", sum(c10$sd_d > c10$sd_s), "de", nrow(c10), "\n")
cat("errores de la deriva menores que el menor del snaive, por origen:", c10$n_d_menor_que_min_s, "\n")
cat("errores de la deriva mayores que el mayor del snaive, por origen:", c10$n_d_mayor_que_max_s, "\n")
print(round(c10[, c("T", "med_s", "med_d", "max_s", "max_d", "sd_s", "sd_d")], 2), row.names = FALSE)
