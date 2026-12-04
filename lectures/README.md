# urca-eos

Abre [index.html](index.html) en un navegador para consultar el inventario, las curvas y los resultados de las pruebas. Las ecuaciones de las fichas usan MathML y se pueden consultar sin conexión.

El [documento de continuidad del proyecto](urca-eos-handoff.md) recoge los cálculos, las decisiones y las tareas abiertas para retomar el trabajo en otra sesión.

## Charla de posgrado

El material está pensado para dos sesiones. La primera explica cómo se construyen las EOS (potenciales realistas y fuerzas de tres cuerpos, EFT quiral, funcionales de Skyrme, lagrangianos RMF), qué se deriva y qué se ajusta, y qué necesita una tasa de reacción. La segunda trata la dispersión en el medio y el Urca modificado.

- `talk/urca-talk.tex`: transparencias Beamer (56 páginas, dos lecciones).
- `talk/lecture_notes.tex`: notas de clase en LaTeX que acompañan a las transparencias, con las derivaciones y la procedencia de cada modelo (18 páginas).
- [graduate-talk.html](graduate-talk.html): notas HTML anteriores. Siguen la numeración antigua de 14 diapositivas y no incluyen la Parte 0.

`python3 talk/make_figures.py` regenera `talk/figures/` a partir de los CSV versionados y escribe `talk/saturation-pgf.tex` (figura pgfplots de E/A). Para compilar en Overleaf (pdfLaTeX), subir los dos `.tex`, `saturation-pgf.tex` y la carpeta `figures/`. El documento principal es `urca-talk.tex`; para compilar las notas, cambiar el documento principal a `lecture_notes.tex`.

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
