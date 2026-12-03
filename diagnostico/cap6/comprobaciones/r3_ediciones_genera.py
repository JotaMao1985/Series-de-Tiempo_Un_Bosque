"""R3 · `precalculo/genera_cap6.R`.

D5 (un solo MASE): la escala del MASE de la TRM pasa a ser la del naïve a UN PASO en el primer entrenamiento
(m = 1), porque la TRM no tiene estacionalidad; es la regla que el M5 declara una vez (naïve estacional para las
series con estación, naïve a un paso para las que no la tienen). Se guarda además la escala del Nilo (anual, m = 1),
que el generador ya usaba sin guardarla, y los periodos de la selección del M6, para que la prosa no los cuente a
mano. Vocabulario: «Naive» → «Naïve» en los nombres que ve el estudiante (tablas y simuladores)."""


def registra(c, mover, entre, despues, esc, GEN, **_):
    # ------------------------------------------------------------------ nombres
    c("genera · nombres de las referencias del M2", GEN,
      r'''  c("Media", "Naive", "Naive estacional", "Deriva"))''',
      r'''  c("Media", "Naïve", "Naïve estacional", "Deriva"))''')
    c("genera · nombre del método de la verificación", GEN,
      r'''  metodo = "Naive estacional sobre AirPassengers, entrenamiento 1949-1958",''',
      r'''  metodo = "Naïve estacional sobre AirPassengers, entrenamiento 1949-1958",''')
    c("genera · ganadores del M3", GEN,
      r'''      gana_rmse = if (r1 < r2_) "Naive estacional" else "Deriva",
      gana_mae  = if (a1 < a2)  "Naive estacional" else "Deriva")''',
      r'''      gana_rmse = if (r1 < r2_) "Naïve estacional" else "Deriva",
      gana_mae  = if (a1 < a2)  "Naïve estacional" else "Deriva")''')
    c("genera · nombres del backtest", GEN,
      r'''  list(id = "naive",  nombre = "Naive",            f = m_naive,   ref = TRUE),
  list(id = "snaive", nombre = "Naive estacional", f = m_snaive,  ref = TRUE),''',
      r'''  list(id = "naive",  nombre = "Naïve",            f = m_naive,   ref = TRUE),
  list(id = "snaive", nombre = "Naïve estacional", f = m_snaive,  ref = TRUE),''')
    c("genera · nombres de la TRM", GEN,
      r'''  list(id = "naive",  nombre = "Naive",            f = m_naive),
  list(id = "media",  nombre = "Media",            f = m_media),
  list(id = "deriva", nombre = "Deriva",           f = m_deriva),
  list(id = "snaive", nombre = "Naive estacional", f = m_snaive),''',
      r'''  list(id = "naive",  nombre = "Naïve",            f = m_naive),
  list(id = "media",  nombre = "Media",            f = m_media),
  list(id = "deriva", nombre = "Deriva",           f = m_deriva),
  list(id = "snaive", nombre = "Naïve estacional", f = m_snaive),''')
    c("genera · nombres del Nilo (partición)", GEN,
      r'''nilo_particion <- lapply(list(
  list(id = "arima111", nombre = "ARIMA(1,1,1)", f = m_arima_n),
  list(id = "naive",    nombre = "Naive",        f = m_naive),''',
      r'''nilo_particion <- lapply(list(
  list(id = "arima111", nombre = "ARIMA(1,1,1)", f = m_arima_n),
  list(id = "naive",    nombre = "Naïve",        f = m_naive),''')
    c("genera · nombres del Nilo (origen móvil)", GEN,
      r'''tabla_nilo <- lapply(list(
  list(id = "arima111", nombre = "ARIMA(1,1,1)", f = m_arima_n),
  list(id = "naive",    nombre = "Naive",        f = m_naive),''',
      r'''tabla_nilo <- lapply(list(
  list(id = "arima111", nombre = "ARIMA(1,1,1)", f = m_arima_n),
  list(id = "naive",    nombre = "Naïve",        f = m_naive),''')

    # ------------------------------------------------------------------ D5: la escala de la TRM
    c("genera · TRM: MASE con el naïve a un paso (m = 1)", GEN,
      r'''  c(list(id = mt$id, metodo = mt$nombre), resume_om(om, trm, T0_TRM, M))''',
      r'''  # R3 (D5): la TRM no tiene estacionalidad, así que la escala del MASE es la del
  # naïve a UN PASO en el primer entrenamiento (m = 1), la regla del Módulo 5.
  c(list(id = mt$id, metodo = mt$nombre), resume_om(om, trm, T0_TRM, 1))''')
    c("genera · TRM: MASE del naïve por horizonte con la misma escala", GEN,
      r'''# R1: la escala del MASE de esta tabla es la del naive ESTACIONAL sobre el primer
# entrenamiento (resume_om con m = 12), no la del naive a un paso.
entrena_trm <- subset(trm, start = 1, end = T0_TRM)
q_trm <- escala_mase(entrena_trm, M); q_trm_1 <- escala_mase(entrena_trm, 1)
mase_naive_h_trm <- r4(colMeans(abs(oms_trm[["naive"]]$error), na.rm = TRUE) / q_trm)''',
      r'''# R1 la dejó en el naive ESTACIONAL; R3 (D5) la pasa al naive a UN PASO sobre el
# primer entrenamiento (resume_om con m = 1), porque la TRM no tiene estación. Se
# guardan las dos escalas, y el MASE del naive por horizonte con la que se usa.
entrena_trm <- subset(trm, start = 1, end = T0_TRM)
q_trm <- escala_mase(entrena_trm, M); q_trm_1 <- escala_mase(entrena_trm, 1)
mase_naive_h_trm <- r4(colMeans(abs(oms_trm[["naive"]]$error), na.rm = TRUE) / q_trm_1)''')
    c("genera · TRM: la escala que se usa, con nombre", GEN,
      r'''escala_trm <- list(q_estacional = r4(q_trm), q_un_paso = r4(q_trm_1),
                   mase_naive_h = mase_naive_h_trm)''',
      r'''escala_trm <- list(q_estacional = r4(q_trm), q_un_paso = r4(q_trm_1),
                   m_usado = 1, mase_naive_h = mase_naive_h_trm)''')

    # ------------------------------------------------------------------ escalas y periodos guardados
    c("genera · Nilo: la escala del MASE (m = 1), guardada", GEN,
      r'''                dm_escalon = dm_nilo_escalon,
                particion_deriva_frente_naive_pct = particion_deriva_frente_naive_pct)''',
      r'''                dm_escalon = dm_nilo_escalon,
                particion_deriva_frente_naive_pct = particion_deriva_frente_naive_pct,
                # R3 (D5): serie anual, m = 1: la escala es el naive a un paso del primer entrenamiento
                escala_mase = list(m_usado = 1, q = r4(escala_mase(subset(nilo, start = 1, end = T0_NILO), 1))))''')
    c("genera · selección del M6: los periodos", GEN,
      r'''  rmse_medio_prueba    = r4(mean(rp, na.rm = TRUE)),''',
      r'''  rmse_medio_prueba    = r4(mean(rp, na.rm = TRUE)),
  # R3: los tres tramos, para que la prosa no los cuente a mano
  periodos = list(
    entrenamiento = c(etiqueta_fecha(ap, 1), etiqueta_fecha(ap, n_ap - n_val - n_test)),
    validacion    = c(etiqueta_fecha(ap, n_ap - n_val - n_test + 1), etiqueta_fecha(ap, n_ap - n_test)),
    prueba        = c(etiqueta_fecha(ap, n_ap - n_test + 1), etiqueta_fecha(ap, n_ap))),''')
