# Copia fija para `verifica_bloques_cap6.py`

Lo que hay aquí no lo lee el estudiante ni se publica: solo lo usa el verificador de bloques para correr
sin red.

`rdatasets/` es una copia de lo que `statsmodels.datasets.get_rdataset` baja del repositorio Rdatasets
(<https://github.com/vincentarelbundock/Rdatasets>, rama `master`), con la misma estructura de rutas:

- `csv/<paquete>/<serie>.csv`: los datos;
- `doc/<paquete>/rst/<serie>.rst`: la ayuda de R que `get_rdataset` guarda en `__doc__`;
- `datasets.csv`: la cabecera del índice de Rdatasets y solo las filas de estas series (el índice entero
  pesa varios megas).

Rdatasets redistribuye los conjuntos de datos de los paquetes de R que dan nombre a cada carpeta
(`datasets`, `forecast`, `fpp3`, `tsibbledata`).

- **Se rehace** con `python3 precalculo/verifica_bloques_cap6.py --actualiza-copia` (necesita red). Recorre
  los bloques de los seis capítulos y de `ensamblado/cap6/` y baja las series que piden.
- **Se vigila** con `python3 precalculo/verifica_bloques_cap6.py --red`: corre los bloques contra GitHub y, al
  final, avisa si GitHub ya no da los mismos datos que esta copia.

Bajada el 2026-12-08: 12 series y la consulta de la TRM diaria.

`web/www.datos.gov.co/resource/32sa-8pi3.json` es la respuesta de la API de datos.gov.co a la consulta que
hacen los dos bloques del cap. 2 (Módulo 6) que bajan la TRM diaria al día. Sin red, el verificador cambia en el
código que ejecuta —no en el capítulo— `https://www.datos.gov.co` por un servidor local que entrega este archivo
sin mirar la consulta; la consulta exacta está en `SITIOS`, dentro del verificador. Lo que esos bloques calculan
con la serie bajada no tiene marcas `#>` (cambia cada mes); las marcas salen de la copia fija de 138 meses. Con
`--red` no hay aviso de deriva para este archivo: la API crece cada día hábil.

La TRM mensual de 138 meses no está aquí: su copia fija es la que publica el curso, `Htmls_Series/datos/`.
