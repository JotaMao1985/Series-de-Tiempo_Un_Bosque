# R5 del capitulo 6 · la ayuda de R de cada serie de la practica nueva (solo las secciones descriptivas).
# La salida va FUERA de git (bibliografia/_local/herramientas/cap6/r5_ayuda_datasets.out): la descripcion de
# aus_arrivals repite diez palabras seguidas de FPP3 y el repo no guarda tramos de la cache (sin_literales_diagnostico.py).
# Uso: Rscript r5_ayuda_datasets.R > ../../../bibliografia/_local/herramientas/cap6/r5_ayuda_datasets.out
for (x in list(c("gas","forecast"), c("gold","forecast"), c("aus_livestock","tsibbledata"), c("aus_production","tsibbledata"),
               c("aus_vehicle_sales","fpp3"), c("aus_migration","fpp3"), c("aus_accommodation","fpp3"), c("aus_arrivals","fpp3"),
               c("aus_outbound","fpp3"), c("aus_births","fpp3"), c("us_change","fpp3"), c("nsw_offences","fpp3"), c("aus_tobacco","fpp3"))) {
  cat("\n==========", x[1], "(", x[2], ")\n")
  txt <- capture.output(tools::Rd2txt(utils:::.getHelpFile(help(x[1], package = (x[2]))), options = list(underline_titles = FALSE)))
  corte <- grep("^(Source|References|Examples|See Also):", txt)[1]
  cat(txt[seq_len(if (is.na(corte)) length(txt) else corte - 1)], sep = "\n")
}
