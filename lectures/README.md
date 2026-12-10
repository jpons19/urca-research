# urca-eos

Abre [index.html](index.html) en un navegador para consultar el inventario, las curvas y los resultados de las pruebas. Las ecuaciones de las fichas usan MathML y se pueden consultar sin conexión.

El [documento de continuidad del proyecto](urca-eos-handoff.md) recoge los cálculos, las decisiones y las tareas abiertas para retomar el trabajo en otra sesión.

## Redacción de notas y artículos científicos

Cuando la tarea consista en escribir o revisar notas científicas, un artículo o un manuscrito, leer primero [WRITING_STYLE.md](WRITING_STYLE.md) y seguir sus pautas de estilo, organización, rigor y revisión, preservando la terminología y la notación del proyecto.

## Charla de posgrado

El material está pensado para dos sesiones. La primera explica cómo se construyen las EOS (potenciales realistas y fuerzas de tres cuerpos, EFT quiral, funcionales de Skyrme, lagrangianos RMF), qué se deriva y qué se ajusta, y qué necesita una tasa de reacción. La segunda trata la dispersión en el medio y el Urca modificado.

- `talk/urca-lecture1.tex` y `talk/urca-lecture2.tex`: transparencias Beamer, un archivo por lección (38 y 28 páginas, cada una con el apéndice). Comparten `talk/urca-preamble.tex` (preámbulo) y `talk/urca-appendix.tex` (apéndice y referencias).
- `talk/lecture_notes.tex`: notas de clase en LaTeX que acompañan a las transparencias, con las derivaciones y la procedencia de cada modelo (35 páginas).
- [graduate-talk.html](graduate-talk.html): notas HTML de las dos lecciones (en inglés). Siguen la estructura de las diapositivas: Lección 1 (Partes 0 y I) y Lección 2 (Partes II y III), con apéndices.

`python3 talk/make_figures.py` regenera `talk/figures/` a partir de los CSV versionados y escribe `talk/saturation-pgf.tex` (figura pgfplots de E/A). Para compilar en Overleaf (pdfLaTeX), subir los `.tex` de `talk/` y la carpeta `figures/`. Para compilar cada pieza, elegir como documento principal `urca-lecture1.tex`, `urca-lecture2.tex` o `lecture_notes.tex`.

## Reproducción

Los CSV dentro de `eos/data/` son las trayectorias versionadas. Las fichas de cada EOS identifican los archivos de CompOSE y el procedimiento de extracción. Los ZIP originales se pueden guardar en `external_eos/`.

Desde la raíz, con NumPy, SciPy y Matplotlib:

```sh
python3 tools/plot_trajectories.py
python3 emisividades/compare_fm79.py
```

Las pruebas microscópicas reusan las trazas y parámetros de `urca-dd2-research` (revisión `282ccf1`):

```sh
python3 emisividades/pruebas_interaccion.py ../urca-dd2-research
python3 emisividades/propagador_amplitud.py ../urca-dd2-research
python3 emisividades/reevaluar_beta.py ../urca-dd2-research
python3 emisividades/resumen_estudio.py ../urca-dd2-research
```

## Sincronización con Overleaf

La copia local configurada de `urca-eos` puede publicar en el proyecto de
Overleaf existente mediante Git. La fuente es la rama `main` de GitHub.
El comando comprueba los tres archivos LaTeX y los seis PDF que usa el
proyecto, y se detiene si una edición en Overleaf sería sobrescrita.

```sh
python3 tools/sync_overleaf.py          # previsualización
python3 tools/sync_overleaf.py --apply  # publicación
```

La URL Git del proyecto y la última revisión verificada de Overleaf se
guardan en la configuración local (`overleaf.remote` y `overleaf.baseline`).
La autenticación usa el gestor de credenciales de Git. Al configurar otra
copia local, verifica el contenido de Overleaf antes de fijar la revisión de
referencia. Las ediciones de Overleaf se revisan e incorporan a GitHub antes
de reanudar la publicación si hay diferencias en un archivo compartido.
