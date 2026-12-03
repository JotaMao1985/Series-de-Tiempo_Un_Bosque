# Guía del proyecto de pronóstico (Corte III)

Fuente de `Htmls_Series/proyecto-pronostico-corte-iii.html` y de la plantilla descargable
`Htmls_Series/proyecto-pronostico-plantilla.Rmd`. Las decisiones (D1–D14, P1–P3) están en
`PLAN_Proyecto_Pronostico.md`. Está calcada del proyecto aplicado de Diseño de Experimentos
(`../Diseno de experimentos/proyecto/`), que es el modelo.

| Archivo | Qué es |
|---|---|
| `datos.py` | **La única fuente de cifras**: calendario (semana 10 = del 5 al 10 de octubre), festivos, hitos, hora y canal de entrega, descuento, longitudes mínimas de la serie, pesos, rúbrica con sus descriptores y la exigencia del 6.12 de cada criterio, tope y las reglas de la conjunta |
| `modulos/m1…m10-*.html` | La prosa de los diez módulos, con marcadores `@@CLAVE@@` que el ensamblador resuelve desde `datos.py`. El código R va crudo: el ensamblador lo escapa |
| `plantilla-informe.Rmd` | La plantilla del informe que se descarga desde la guía (se copia tal cual al sitio) |
| `audita_proyecto.py` | El auditor, sobre el artefacto: ocho frentes (A calendario, B pesos, C decisiones, D estructura, E código R y plantilla, F contenido, G el módulo 6.12, H la conjunta) |
| `prueba_audita_proyecto.py` | El arnés: inyecta 64 defectos y exige que cada uno lo cace su frente; nueve van en la plantilla, que se le pasa al auditor por `PROYECTO_RMD`, y uno en la portada (un resto del calendario retirado), por `PROYECTO_PORTADA` |
| `RESISTENCIA_IA.md` | La medición del 2026-10-21: una entrega fabricada con IA, calificada en frío |
| `../precalculo/ensambla_proyecto.py` | El ensamblador, calcado del de Diseño; acepta `--revisar` |

## Construir y comprobar

```bash
python3 precalculo/ensambla_proyecto.py --revisar && python3 precalculo/ensambla_proyecto.py
python3 proyecto/audita_proyecto.py && python3 proyecto/prueba_audita_proyecto.py
```

Desde la carpeta `Series de tiempo/`. El auditor y su arnés leen la guía de `Htmls_Series/`: sin
construirla antes, fallan. El frente E necesita R con `forecast` y `rmarkdown`, y renderiza la plantilla
dos veces (sin serie y con una), una de ellas con R en el idioma C.

## Publicar un cambio

**Publicada el 2026-10-21**, con el visto bueno de Javier y con la cláusula de volver a descargar la serie
que él pidió tras la prueba de resistencia. Fuera de la guía, la publicación tocó el enlace del 6.12
(`ensamblado/cap6/templates_10_12.html`, y el cap. 6 reensamblado), la tarjeta de la portada, la sección del
README del sitio y la fila de `precalculo/cuenta_sitio.py`. Para publicar un cambio:

1. Construir y comprobar, como arriba, y `python3 precalculo/cuenta_sitio.py`.
2. `git status --short`: commitear **por ruta**. Otras sesiones trabajan en el mismo árbol, y un `git add -A`
   se llevaría lo suyo (memoria `sesiones-concurrentes-mismo-arbol`).
3. Push a `main` y `git subtree push --prefix Htmls_Series origin gh-pages` (memoria
   `series-tiempo-despliegue-gh-pages`); comprobar la página en el sitio publicado.

## Cambiar una fecha, el peso o una regla

Se toca **una línea** de `datos.py`, se reensambla y se vuelve a auditar. El auditor recalcula el día de la
semana, la semana del curso, los festivos, las sumas de la rúbrica, la tabla del tope y la de longitudes
mínimas, así que una fecha en otro día o un peso que no cuadra lo para.

La portada llevó un calendario del proyecto (`Htmls_Series/index.html`, sección `#calendario-proyecto`) del
2026-11-04 al 2026-12-03, cuando se retiró por haber terminado el Corte III. `frente_calendario_portada` sigue en
el auditor: sin la sección, comprueba que no quede ningún resto (marcado, estilos o guion); si un semestre la
vuelve a poner —escrita a mano, el ensamblador no la escribe—, la compara entera con `datos.py` (el cierre de
`data-cierre`, que usa el guion del «faltan N días»; la fecha del texto oculto y la que se ve; el peso, la semana y
el módulo enlazado), como antes. Sus siete defectos del arnés se cambiaron por uno: un hito suelto en la portada.

## Lo que no se deduce del código

- **La numeración de las semanas es la de Series, no la de Diseño.** Diseño llama semana 9 al receso del 5
  al 10 de octubre; Series y Espacial la llaman 10. Con la de Series, la 16 va del 16 al 21 de noviembre
  (P1, Javier, 2026-10-21).
- **El informe cierra un domingo** porque el lunes 16 de noviembre es festivo. El auditor lleva su propia
  lista de festivos y no la importa de `datos.py`.
- **Los orígenes mínimos son max(10, 3h), no 10 fijos** (Javier, 2026-10-23): con 10, el mínimo publicado
  para h = 12 (n = 69) no dejaba correr `dm.test` a horizonte 12, y con pocos más orígenes que h el contraste
  no distingue nada. La regla está en tres sitios: `datos.py`, la plantilla (que no tiene marcadores) y el
  auditor, que la lleva aparte como los festivos. Si cambia, cambian los tres.
- **El Diebold–Mariano va con `varestimator = "bartlett"`**, en la guía y en la plantilla. Con el estimador
  por defecto, `dm.test` puede avisar de una varianza negativa y seguir a horizonte 1, y el `setup` de la
  plantilla esconde los avisos: por eso la llamada va dentro de `withCallingHandlers`, que convierte el aviso
  en un error que para el Knit, y el texto da el horizonte que usó el contraste, no `h`.
- **Los bloques de R de la guía se corren encadenados**: el segundo usa `y`, `h` y `T0` del primero, como en
  el informe. El frente E escribe una serie mensual de prueba en `datos/serie.csv` de un directorio temporal.
- **La plantilla no escribe nada en `datos/`.** Sin serie, usa una simulada en memoria y lo avisa en el
  resumen. El aviso lleva `&iacute;` y no `í` porque con R en el idioma C el carácter sale como `<U+00ED>`;
  la fecha arma el mes a mano por la misma razón.
- **Las anclas `#modulo-N` sí valen aquí**: los capítulos de Series leen el hash (`moduloDelHash`). El
  auditor exige que el módulo exista y que el texto del enlace nombre ese módulo.
- **Las reglas de la conjunta viven solo en el módulo 8.** La guía de Espacial, en su repositorio, las
  enlaza (D12). Si Espacial cambia una regla, el cambio se hace aquí.
