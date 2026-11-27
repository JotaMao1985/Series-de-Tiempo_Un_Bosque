# ¿Están instalados en este entorno (R 4.6.0) los paquetes de Prophet y de redes? (la nota del M11 dice que no)
for (p in c("prophet", "fable.prophet", "keras", "keras3", "torch", "tensorflow", "nnet", "forecast"))
  cat(sprintf("%-14s %s\n", p, requireNamespace(p, quietly = TRUE)))

# ¿Se puede ajustar una red NNAR (la de FPP3 §12.4) en este entorno?
suppressMessages(library(forecast))
set.seed(1)
f <- nnetar(log(AirPassengers))
cat("nnetar sobre log(AirPassengers) ajustado; clase:", class(f)[1], "| ", f$method, "\n")
