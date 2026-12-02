library(forecast)

# La funcion recibe la serie hasta el origen y devuelve un pronostico a h
f_sarima <- function(y, h) forecast(
  Arima(y, order = c(0, 1, 1), seasonal = c(0, 1, 1), lambda = 0), h = h)

e <- tsCV(AirPassengers, f_sarima, h = 12, initial = 71)

# TRAMPA 1: la matriz es desbalanceada
dim(e)                                   #> [1] 144  12
colSums(!is.na(e))                       # errores por horizonte
#>  [1] 72 71 70 69 68 67 66 65 64 63 62 61
round(sqrt(mean(e^2, na.rm = TRUE)), 4)  # mezcla origenes distintos por columna
#> [1] 18.7452

# La version balanceada: solo los origenes con los 12 horizontes completos
completas <- which(rowSums(!is.na(e)) == 12)
range(completas)                         #> [1]  72 132
length(completas)                        #> [1] 61
eb <- e[completas, ]

round(sqrt(mean(eb^2)), 4)                        # RMSE de los 732 errores
#> [1] 18.9154
round(mean(sqrt(rowMeans(eb^2))), 4)              # RMSE medio de los 61 origenes
#> [1] 16.8123
round(sqrt(colMeans(eb^2)), 4)                    # RMSE por horizonte
#>  [1] 10.3506 12.8143 16.3744 17.9966 18.3120 19.2849 20.2057 20.5660
#>  [9] 20.7259 21.8897 21.7161 22.6138

# TRAMPA 2: initial y window no empiezan en el mismo sitio
e72 <- tsCV(AirPassengers, f_sarima, h = 12, initial = 72)
min(which(rowSums(!is.na(e72)) > 0))     #> [1] 73    <- initial = 72 empieza en 73
ew <- tsCV(AirPassengers, f_sarima, h = 12, window = 72)
min(which(rowSums(!is.na(ew)) > 0))      #> [1] 72    <- window = 72 empieza en 72

# Ventana deslizante, sobre los mismos 61 origenes
ewb <- ew[which(rowSums(!is.na(ew)) == 12), ]
round(sqrt(mean(ewb^2)), 4)              #> [1] 20.0956