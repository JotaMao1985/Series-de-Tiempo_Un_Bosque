# R5 del capitulo 5 · la pagina de ayuda de R de cada serie que nombra la ronda (enunciados, pistas y quiz).
# Lo que el capitulo dice de una serie (que mide, años, unidades, frecuencia) sale de aqui, no de memoria.
# Se guardan solo las secciones descriptivas: las de fuentes y referencias copiarian literales bibliograficos.
# Uso: Rscript r5_ayuda_datasets.R > r5_ayuda_datasets.out
invisible(Sys.setlocale("LC_CTYPE", "en_US.UTF-8"))
ayuda <- function(tema, paquete) {
  cat("\n==================== ?", tema, " {", paquete, "} ====================\n", sep = "")
  rd <- tools::Rd_db(paquete)
  hit <- Filter(function(r) tema %in% tools:::.Rd_get_metadata(r, "alias"), rd)
  if (!length(hit)) { cat("(sin pagina)\n"); return(invisible()) }
  txt <- capture.output(tools::Rd2txt(hit[[1]], options = list(underline_titles = FALSE)))
  # Solo lo que describe la serie: titulo, Description, Usage, Format y Details. Se omiten Source, References,
  # See Also y Examples, que traen referencias bibliograficas literales (y no hacen falta aqui).
  cab <- grepl("^[A-Z][A-Za-z() ]*:$", txt)
  seccion <- cumsum(cab); nombre <- c("", txt[cab])[seccion + 1]
  fuera <- nombre %in% c("Source:", "References:", "See Also:", "Examples:", "Author(s):")
  writeLines(txt[!fuera])
}
ayuda("Seatbelts", "datasets")
ayuda("wineind", "forecast")
ayuda("woolyrnq", "forecast")
ayuda("PBS", "tsibbledata")
ayuda("aus_retail", "tsibbledata")
for (t in c("canadian_gas", "souvenirs", "us_employment", "us_gasoline", "ny_childcare", "nsw_offences",
            "aus_inbound"))
  ayuda(t, "fpp3")
cat("\nR:", R.version.string, "| forecast", as.character(packageVersion("forecast")),
    "| fpp3", as.character(packageVersion("fpp3")), "| tsibbledata", as.character(packageVersion("tsibbledata")), "\n")
