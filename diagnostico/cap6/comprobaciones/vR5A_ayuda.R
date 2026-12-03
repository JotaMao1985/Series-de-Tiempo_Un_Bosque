# Verificador A, R5 cap. 6: que lo que dicen los enunciados de cada serie esta en su ayuda (rasgo por rasgo,
# sin volcar la ayuda) y, desde los datos, primer y ultimo periodo, n, huecos y NA.
suppressPackageStartupMessages({library(forecast); library(tsibble)})
# La ayuda se lee en memoria y NO se vuelca: solo se imprime si contiene cada rasgo que el enunciado atribuye
# a la serie (TRUE/FALSE), para que ningun texto de una ayuda quede en el repo. Incluye el TITULO de la
# ayuda: la primera lectura lo dejo fuera, y por eso dio por no respaldado lo que el titulo de aus_outbound dice.
texto_ayuda <- function(tema, paquete) {
  rd <- tools::Rd_db(paquete)[[paste0(tema, ".Rd")]]
  t <- paste(capture.output(tools::Rd2txt(rd, options = list(underline_titles = FALSE))), collapse = " ")
  tolower(gsub("[[:space:]]+", " ", gsub("_\b", "", t, fixed = TRUE)))   # titulo incluido, sin el subrayado
}
rasgos <- list(
  gas = list("forecast", c("australian", "monthly", "gas production", "1956", "1995")),
  gold = list("forecast", c("daily", "morning", "gold", "us dollars", "1985", "1989")),
  aus_livestock = list("tsibbledata", c("slaughtered", "state")),
  aus_vehicle_sales = list("fpp3", c("new motor vehicles", "passenger", "suv", "other", "1994", "2017")),
  aus_migration = list("fpp3", c("net", "1981 q2", "2023 q3")),
  aus_accommodation = list("fpp3", c("takings", "millions of australian dollars", "1998", "2016")),
  aus_arrivals = list("fpp3", c("quarterly", "japan", "1981", "2012")),
  aus_outbound = list("fpp3", c("departing australia", "purpose", "2005", "2017", "resident departures", "short term", "<1 year")),
  aus_births = list("fpp3", c("births", "1975", "2021")))
for (k in names(rasgos)) {
  t <- texto_ayuda(k, rasgos[[k]][[1]])
  r <- sapply(rasgos[[k]][[2]], function(w) grepl(w, t, fixed = TRUE))
  cat(sprintf("%-18s %s\n", k, paste(sprintf("«%s» %s", names(r), r), collapse = " · ")))
}
cat("\n== datos\n")
print(c(gas = tsp(gas), gold = tsp(gold)))
cat("gold NA:", sum(is.na(gold)), " class:", class(gold), " frequency:", frequency(gold), "\n")
d <- list(
  livestock_Calves = subset(tsibbledata::aus_livestock, Animal == "Calves" & State == "Victoria"),
  livestock_Lambs  = subset(tsibbledata::aus_livestock, Animal == "Lambs" & State == "Victoria"),
  vehicles_Passenger = subset(fpp3::aus_vehicle_sales, Type == "Passenger"),
  vehicles_Other     = subset(fpp3::aus_vehicle_sales, Type == "Other"),
  migration_WA = subset(fpp3::aus_migration, State == "WA"),
  accom_ACT = subset(fpp3::aus_accommodation, State == "Australian Capital Territory"),
  accom_NSW = subset(fpp3::aus_accommodation, State == "New South Wales"),
  arrivals_Japan = subset(fpp3::aus_arrivals, Origin == "Japan"),
  outbound_Fiji_Hol = subset(fpp3::aus_outbound, Country == "Fiji" & Purpose == "Holiday"),
  births_QLD = subset(fpp3::aus_births, State == "QLD"))
for (k in names(d)) {
  x <- d[[k]]; idx <- x[[tsibble::index_var(x)]]
  cat(sprintf("%-20s n=%d  %s .. %s  huecos=%s  NA=%d\n", k, nrow(x), format(min(idx)), format(max(idx)),
              tsibble::has_gaps(x)$.gaps, sum(is.na(x[[tsibble::measured_vars(x)[length(tsibble::measured_vars(x))]]]))))
}
cat("Tipos de aus_vehicle_sales:", unique(as.character(fpp3::aus_vehicle_sales$Type)), "\n")
cat("Columnas de aus_migration:", names(fpp3::aus_migration), "\n")
cat("Columnas de aus_accommodation:", names(fpp3::aus_accommodation), "\n")
