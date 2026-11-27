library(forecast)
apb <- AirPassengers; ap <- log(apb)
ent  <- window(ap,  end = c(1958, 12))           # 120 meses para entrenar
ento <- window(apb, end = c(1958, 12))
obs  <- as.numeric(window(apb, start = c(1959, 1)))   # los 24 meses de prueba
mediana <- function(p) exp(as.numeric(p))       # exp() del pronostico en log

# --- 1. Una sola particion ---------------------------------------------------
# La armonica usa el K = 6 de la tabla del Modulo 10. El SARIMA con calendario
# (RMSE 45.48) lo calcula el bloque del Modulo 9.
pron <- list(
  ets_log  = mediana(forecast(ets(ent), h = 24)$mean),
  armonica = mediana(forecast(auto.arima(ent, xreg = fourier(ent, K = 6), seasonal = FALSE,
                                         stepwise = FALSE, approximation = FALSE),
                              xreg = fourier(ent, K = 6, h = 24))$mean),
  stl      = mediana(forecast(stlm(ent, s.window = "periodic", method = "arima"), h = 24)$mean),
  sarima   = mediana(forecast(Arima(ent, order = c(0, 1, 1),
                                    seasonal = list(order = c(0, 1, 1), period = 12)), h = 24)$mean),
  ets      = as.numeric(forecast(ets(ento), h = 24)$mean),
  snaive   = as.numeric(snaive(ento, h = 24)$mean))
as.character(auto.arima(ent, stepwise = FALSE, approximation = FALSE))   # el mismo airline
#> [1] "ARIMA(0,1,1)(0,1,1)[12]"
metricas <- function(p) { e <- obs - p
  c(rmse = sqrt(mean(e^2)), mae = mean(abs(e)), mape = 100 * mean(abs(e / obs)), sesgo = mean(e)) }
round(t(sapply(pron, metricas)), 2)
#>           rmse   mae  mape sesgo
#> ets_log  19.43 16.12  3.55  8.92
#> armonica 19.51 14.69  3.15  3.22
#> stl      35.48 30.29  6.33 28.29
#> sarima   43.18 39.45  8.52 39.45
#> ets      72.55 63.21 13.30 63.21
#> snaive   76.99 71.25 15.52 71.25
all(obs > pron$sarima)        # el SARIMA se queda corto los 24 meses: sesgo = MAE
#> [1] TRUE

# --- 2. El anio en que el trafico casi no crecio ------------------------------
tot <- setNames(colSums(matrix(as.numeric(apb), nrow = 12)), 1949:1960)
round(100 * (tot[-1] / tot[-12] - 1), 1)       # crecimiento del total anual, %
#> 1950 1951 1952 1953 1954 1955 1956 1957 1958 1959 1960
#> 10.3 21.8 15.8 14.2  6.2 18.9 15.6 12.2  3.4 12.4 11.2
crece <- function(p) round(100 * c(en_1959 = sum(p[1:12]) / tot[["1958"]] - 1,
                                   en_1960 = sum(p[13:24]) / sum(p[1:12]) - 1), 1)
rbind(sarima = crece(pron$sarima), ets_log = crece(pron$ets_log), armonica = crece(pron$armonica))
#>          en_1959 en_1960
#> sarima       4.7     6.9
#> ets_log      9.4    12.8
#> armonica    10.6    13.1

# --- 3. La misma comparacion desde 61 origenes --------------------------------
# Cada origen k entrena con los meses 1..k y pronostica los 24 siguientes, o los
# que queden. Los 12 primeros sirven para h = 12 (origenes 72 a 132, de 1954-12 a
# 1959-12) y los 24 para h = 24 (72 a 120). Tarda menos de un minuto: para eso la
# armonica se busca aqui por pasos (el valor por defecto de auto.arima), no de forma
# exhaustiva como en la particion; con la exhaustiva su RMSE medio a h = 12 baja a
# 21.06, por delante del ETS sobre el log (lo calcula el generador de los datos
# del capitulo; tarda minuto y medio).
metodos <- list(
  sarima   = function(l, o, h) mediana(forecast(Arima(l, order = c(0, 1, 1),
                 seasonal = list(order = c(0, 1, 1), period = 12)), h = h)$mean),
  ets_log  = function(l, o, h) mediana(forecast(ets(l), h = h)$mean),
  stl      = function(l, o, h) mediana(forecast(stlm(l, s.window = "periodic",
                                                     method = "arima"), h = h)$mean),
  armonica = function(l, o, h) mediana(forecast(auto.arima(l, xreg = fourier(l, K = 6),
                 seasonal = FALSE), xreg = fourier(l, K = 6, h = h))$mean),
  ets      = function(l, o, h) as.numeric(forecast(ets(o), h = h)$mean),
  snaive   = function(l, o, h) as.numeric(snaive(o, h = h)$mean))
origenes <- 72:132
E <- lapply(origenes, function(k) {            # errores: una matriz h x 6 por origen
  h <- min(24, 144 - k)
  l <- window(ap, end = time(ap)[k]); o <- window(apb, end = time(ap)[k])
  sapply(metodos, function(f) as.numeric(apb)[k + 1:h] - f(l, o, h))
})
rmse <- function(H) t(sapply(E[origenes <= 144 - H], function(e) sqrt(colMeans(e[1:H, ]^2))))
R12 <- rmse(12); R24 <- rmse(24)               # un RMSE por origen y metodo
c(h12 = nrow(R12), h24 = nrow(R24))
#> h12 h24
#>  61  49
round(colMeans(R12), 2)                        # el promedio de los 61 RMSE
#>   sarima  ets_log      stl armonica      ets   snaive
#>    16.81    21.42    21.85    22.38    26.38    41.24
round(100 * colMeans(R12 < R12[, "sarima"]), 1)   # % de origenes en que le gana
#>   sarima  ets_log      stl armonica      ets   snaive
#>      0.0      8.2      8.2      9.8     14.8     11.5
mes <- format(seq(as.Date("1949-01-01"), by = "month", length.out = 144), "%Y-%m")
mes[origenes[apply(R12, 1, which.min) != 1]]   # donde el SARIMA no es el mejor
#>  [1] "1955-05" "1956-06" "1957-05" "1957-06" "1957-07" "1957-08" "1957-09"
#>  [8] "1957-10" "1957-11" "1957-12" "1958-01" "1958-11" "1958-12" "1959-01"

# --- 4. A 24 meses, y midiendo solo el error del mes 12 -----------------------
round(colMeans(R24), 2)
#>   sarima  ets_log      stl armonica      ets   snaive
#>    26.00    26.61    27.80    28.30    34.84    59.53
round(100 * colMeans(R24 < R24[, "sarima"]), 1)
#>   sarima  ets_log      stl armonica      ets   snaive
#>      0.0     49.0     32.7     32.7     40.8      8.2
round(colMeans(abs(t(sapply(E, function(e) e[12, ])))), 2)
#>   sarima  ets_log      stl armonica      ets   snaive
#>    18.22    15.96    16.27    16.17    23.61    38.61