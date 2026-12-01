for (x in list(c("aus_retail","tsibbledata"), c("PBS","tsibbledata"), c("aus_inbound","fpp3"), c("nsw_offences","fpp3"))) {
  db <- tools::Rd_db(x[2]); f <- names(db)[names(db) == paste0(x[1], ".Rd")]
  cat("=====", x[1], "\n"); tools::Rd2txt(db[[f]], options = list(underline_titles = FALSE))
}
