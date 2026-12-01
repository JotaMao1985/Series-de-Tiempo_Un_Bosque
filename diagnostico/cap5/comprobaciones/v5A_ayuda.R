# Verificador A, R5 cap. 5: paginas de ayuda de las series de los diez «Para practicar»
ayuda <- function(tema, pkg) {
  cat("\n==========", tema, "(", pkg, ")==========\n")
  db <- tools::Rd_db(pkg)
  hit <- Filter(function(rd) tema %in% tools:::.Rd_get_metadata(rd, "alias"), db)
  if (!length(hit)) { cat("NO HAY ALIAS\n"); return(invisible()) }
  txt <- capture.output(tools::Rd2txt(hit[[1]], options = list(underline_titles = FALSE)))
  # solo titulo, Description, Format y Details: las secciones Source/References citan libros
  corte <- grep("^(Source|References|Examples|Usage|See Also):", txt)
  if (length(corte)) { fin <- c(corte, length(txt) + 1)
    quita <- unlist(lapply(seq_along(corte), function(i) { sig <- grep("^[A-Z][A-Za-z ]+:$", txt); s <- sig[sig > corte[i]]
      corte[i]:(if (length(s)) s[1] - 1 else length(txt)) })); txt <- txt[-quita] }
  cat(txt, sep = "\n")
}
ayuda("Seatbelts", "datasets")
ayuda("ny_childcare", "fpp3"); ayuda("ny_childcare", "tsibbledata")
ayuda("woolyrnq", "forecast")
ayuda("souvenirs", "tsibbledata"); ayuda("souvenirs", "fpp3")
ayuda("wineind", "forecast")
ayuda("us_employment", "fpp3"); ayuda("us_employment", "tsibbledata")
ayuda("canadian_gas", "fpp3"); ayuda("canadian_gas", "tsibbledata")
ayuda("us_gasoline", "fpp3"); ayuda("us_gasoline", "tsibbledata")
ayuda("monthdays", "forecast")
