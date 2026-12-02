import numpy as np, json

# Fallo 1
f = np.arange(80, 221, 2, dtype=float)
mape = 100 * (0.5 * np.abs(100 - f) / 100 + 0.5 * np.abs(200 - f) / 200)
rmse = np.sqrt(0.5 * (100 - f) ** 2 + 0.5 * (200 - f) ** 2)
print("f optimo MAPE:", f[mape.argmin()], "| f optimo RMSE:", f[rmse.argmin()])
#> f optimo MAPE: 100.0 | f optimo RMSE: 150.0

# Fallo 2
serie = json.load(open("salidas/datos_series.json"))["trm"]["valores"]
ret = np.diff(np.log(np.asarray(serie, dtype=float))) * 100
tr, te = ret[:-24], ret[-24:]
p = np.repeat(tr.mean(), 24)

ape = 100 * np.abs((te - p) / te)
print("MAPE   :", round(ape.mean(), 4))          #> MAPE   : 1093.2882
print("mediana:", round(float(np.median(ape)), 4))  #> mediana: 116.729
print("maximo :", round(ape.max(), 4))           #> maximo : 16091.6483
print("mes culpable:", round(te[ape.argmax()], 4))  #> mes culpable: -0.0029

# El sMAPE tampoco: mismo pronostico, valor comodo y sin sentido igual
smape = 200 * np.mean(np.abs(te - p) / (np.abs(te) + np.abs(p)))
print("sMAPE  :", round(smape, 4))               #> sMAPE  : 121.7959

# Y su asimetria, en el escenario del fallo 1: predecir 200 cuando el valor
# real es 100 no cuesta lo mismo que predecir 100 cuando el real es 200
alto = 200 * abs(100 - 200) / (100 + 200)
bajo = 200 * abs(200 - 100) / (200 + 100)
print("sMAPE arriba / abajo:", round(alto, 4), round(bajo, 4))
#> sMAPE arriba / abajo: 66.6667 66.6667
# Aqui si empatan; la asimetria del sMAPE aparece al PROMEDIAR sobre una
# distribucion, igual que la del MAPE, no en una sola observacion.