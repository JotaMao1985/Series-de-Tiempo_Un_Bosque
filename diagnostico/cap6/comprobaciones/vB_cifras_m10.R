# vB · Comprueba cifras nuevas de la prosa del M10 contra R y contra el JSON generado
suppressMessages({library(forecast); library(jsonlite)})
y <- Nile
a <- window(y, end = 1950); b <- window(y, start = 1951)
cat("pendiente MCO 1871-1950:", round(coef(lm(as.numeric(a) ~ as.numeric(time(a))))[2], 2),
    "| deriva (y_T - y_1)/(T-1) 1871-1950:", round((a[80] - a[1]) / 79, 2),
    "| pendiente MCO 1951-1970:", round(coef(lm(as.numeric(b) ~ as.numeric(time(b))))[2], 2), "\n")
ev <- fromJSON("../../../precalculo/salidas/cap6_evaluacion.json", simplifyVector = FALSE)
e <- ev$casos$trm$escala_mase
cat("TRM Q estacional", e$q_estacional, "| a un paso", e$q_un_paso, "| MASE naive por h:",
    paste(unlist(e$mase_naive_h), collapse = " "), "\n")
cat("primer h con MASE > 1:", which(unlist(e$mase_naive_h) > 1)[1], "\n")
cat("DM vacía:", toJSON(ev$casos$trm$dm_sin_varianza, auto_unbox = TRUE), "\n")
for (z in ev$casos$trm$dm) if (z$h == 6 && z$b %in% c("media")) cat("TRM DM naive~media h=6:", toJSON(z, auto_unbox = TRUE), "\n")
for (z in ev$casos$trm$dm) if (isTRUE(abs(z$p - 0.05) < 0.001)) cat("TRM DM con p=0.05:", toJSON(z, auto_unbox = TRUE), "\n")
cat("n orígenes TRM:", sapply(ev$casos$trm$tabla, function(z) z$n_origenes), "\n")
cat("deriva (extremos) 1951-1970:", round((b[20] - b[1]) / 19, 2), "\n")
cat("¿-2.91 o -3.18 en el JSON del generador?",
    any(grepl("-2\\.91|-3\\.18", readLines("../../../precalculo/salidas/cap6_evaluacion.json", warn = FALSE))),
    "| ¿en genera_cap6.R?", any(grepl("2\\.91|3\\.18|lm\\(", readLines("../../../precalculo/genera_cap6.R", warn = FALSE))), "\n")
