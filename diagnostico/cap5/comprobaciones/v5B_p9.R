suppressPackageStartupMessages({ library(forecast); library(fpp3) })
for (ind in c("Cafes, restaurants and catering services", "Cafes, restaurants and takeaway food services")) {
  s9 <- aus_retail |> filter(State == "Victoria", Industry == ind)
  y9 <- ts(s9$Turnover, start = c(1982, 4), frequency = 12)
  dias <- log(as.numeric(lubridate::days_in_month(as.Date(s9$Month))))
  pas <- as.numeric(easter(y9))
  for (x in list(cbind(ldias = dias), cbind(ldias = dias, pascua = pas))) {
    f <- Arima(log(y9), order = c(0,1,1), seasonal = c(0,1,1), xreg = x)
    b <- coef(f)["ldias"]; se <- sqrt(f$var.coef["ldias","ldias"])
    cat(ind, ncol(x), "regresores · n", length(y9), ": beta", round(b,4), "ee", round(se,4), "t0", round(b/se,3), "t1", round((b-1)/se,3), "\n")
  }
}
