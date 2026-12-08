# Series de Tiempo (20948) · Universidad El Bosque

Fuente del material de estudio interactivo del curso **Series de Tiempo 2026-II** del programa de
Matemáticas y Ciencia de Datos: seis capítulos en HTML, de la descomposición de una serie al
*backtesting* de un pronóstico, con código en R y Python, simuladores, autoevaluación y ejercicios
resueltos; además, los talleres, los preparciales, la guía del proyecto de pronóstico y las
diapositivas de clase.

🌐 **Sitio publicado:** https://jotamao1985.github.io/Series-de-Tiempo_Un_Bosque/

Este README describe el **repositorio**. El contenido del sitio (capítulos, talleres, preparciales,
proyecto y componentes interactivos) está descrito en [`Htmls_Series/README.md`](Htmls_Series/README.md).

## Estructura

| Carpeta o archivo | Qué contiene | ¿Se publica? |
|---|---|:---:|
| [`Htmls_Series/`](Htmls_Series/) | El sitio tal como lo ven los estudiantes: portada, capítulos, talleres, preparciales, proyecto, diapositivas, datos y plantillas de entrega | Sí (rama `gh-pages`) |
| [`precalculo/`](precalculo/) | Los guiones de R que producen todas las cifras, y los verificadores y auditores en Python | No |
| [`ensamblado/`](ensamblado/) | Las fuentes de los capítulos 3 a 6 (`capN/`), los componentes compartidos (`componentes/`) y los ensambladores | No |
| [`bibliografia/`](bibliografia/) | El registro de obras (CSL-JSON exportado de Zotero), el estilo APA y el contraste de cada afirmación atribuida (`contraste/capN.yml`) | No |
| [`proyecto/`](proyecto/) | La fuente de la guía del proyecto de pronóstico: prosa por módulos, `datos.py` con sus cifras y su auditor | No |
| [`plantilla/`](plantilla/) | La plantilla de capítulo, base de la guía del proyecto | No |
| [`diagnostico/`](diagnostico/) | Las rondas de mejora de cada capítulo: cambios, verificaciones independientes y comprobaciones | No |
| [`entrega/`](entrega/) | Fuentes LaTeX de las plantillas de entrega de los talleres | No |
| [`talleres/`](talleres/) | Las sondas que comprobaron si Brightspace sirve el material entero | No |
| `PLAN_*.md` | Los planes de trabajo, uno por ronda o frente, con sus decisiones | No |
| [`CLAUDE.md`](CLAUDE.md) | Las reglas para quien trabaje en el repo, persona o agente | No |

## Las dos normas

1. **Ninguna cifra a mano.** Toda cifra que aparece en pantalla sale de ejecutar R
   (`precalculo/genera_*.R`), y un verificador la vuelve a calcular. Los cómputos pesados se
   precalculan y se incrustan como JSON; el navegador solo hace en vivo lo liviano.
2. **Ninguna cita de memoria.** Una obra entra por Zotero con su DOI o ISBN, y cada afirmación
   atribuida apunta a un pasaje leído, registrado en `bibliografia/contraste/` y verificado por
   alguien distinto de quien lo redactó. Lo que no se puede contrastar se declara `propia` o
   `pendiente`. El procedimiento completo está en [`bibliografia/README.md`](bibliografia/README.md).

## Requisitos

- **R** con `jsonlite`, `tseries`, `forecast` y `urca`.
- **Python 3** con `numpy`, `scipy`, `statsmodels`, `openpyxl` y `pyyaml`.
- **pandoc**, para generar las citas y las listas de referencias.
- **Node.js**, solo para recompilar la hoja de Tailwind.
- **Zotero** con la API local activada, solo para dar de alta obras o comprobar que el repo coincide
  con la biblioteca.

## Flujo de trabajo

**1. Editar en la fuente correcta.** Los capítulos 3 a 6 **se ensamblan**: se editan en
`ensamblado/capN/` y se reconstruyen. Editar solo el HTML de `Htmls_Series/` hace que el cambio se
pierda en el siguiente ensamblado. Los capítulos 1 y 2 se editan directamente; el 2 es la base del 3.

```bash
python3 ensamblado/ensambla_cap6.py
python3 precalculo/genera_referencias.py
```

Tras tocar el capítulo 2, hay que volver a ensamblar el 3 (`python3 ensamblado/ensambla_cap3.py --escribir`).
Si cambia el CSS de `plantilla/plantilla-capitulo.html`, hay que correr `python3 precalculo/ensambla_proyecto.py`.
Una clase de Tailwind que no se usaba antes exige `python3 precalculo/compila_tailwind.py`.

**2. Regenerar las cifras** cuando cambia un cálculo. Los guiones de R y su orden están en
[`precalculo/README.md`](precalculo/README.md).

**3. Verificar.** Un solo punto de entrada corre todos los verificadores que no escriben, y sale con
1 si alguno falla:

```bash
python3 precalculo/verifica_todo.py            # lo rápido (segundos)
python3 precalculo/verifica_todo.py --lento    # además, los que ejecutan R, Python y Excel
python3 precalculo/verifica_todo.py --red      # además, DOI y enlaces externos
python3 precalculo/verifica_todo.py --zotero   # además, el repo frente a Zotero (abierto)
```

**4. Revisar lo visual por HTTP**, no abriendo el archivo con `file://`:

```bash
python3 -m http.server 8766 --bind 127.0.0.1 --directory Htmls_Series
```

y abrir `http://127.0.0.1:8766/`.

## Publicar

El sitio se sirve con GitHub Pages desde la rama **`gh-pages`**, que contiene solo `Htmls_Series/`
(en su raíz). Un cambio en `main` no llega al sitio hasta que se empuja también esa carpeta:

```bash
git subtree push --prefix Htmls_Series origin gh-pages
```

Por eso todo enlace interno del sitio va relativo y plano (`capitulo-1-….html`): un
`Htmls_Series/…` o un `../…` funciona en local y da 404 publicado. Justo después de empujar, Pages
puede responder 404 durante uno o dos minutos mientras reconstruye.

`git push` y el despliegue publican para los estudiantes: se hacen solo con el visto bueno del
profesor del curso.

## Lo que no está en el repositorio

El repositorio es público, así que quedan fuera, por `.gitignore`:

- los PDF de los libros, su texto extraído y los literales de las citas (`bibliografia/_local/`);
- los generadores, claves y auditores de los talleres mientras estén abiertos;
- los quizzes, los parciales y la calificación, que viven en carpetas ignoradas o fuera del repo.

El `.gitignore` funciona como lista negra: todo archivo nuevo entra por defecto. Antes de cada
commit conviene revisar con `git add -An` qué entraría.

## Créditos

Diseñado por **Javier Mauricio Sierra** · Universidad El Bosque · 2026. Las obras de referencia y
cada pasaje citado están en [`bibliografia/`](bibliografia/).
