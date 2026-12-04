# urca-eos

Abre [index.html](index.html) en un navegador para consultar el inventario, las curvas y los resultados de las pruebas. Las ecuaciones de las fichas usan MathML y se pueden consultar sin conexión.

El [documento de continuidad del proyecto](urca-eos-handoff.md) recoge los cálculos, las decisiones y las tareas abiertas para retomar el trabajo en otra sesión.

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
