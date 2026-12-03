# RG(SLy4) con opacidades

[CompOSE 148](https://compose.obspm.fr/eos/148), edición extendida. El ZIP de la EOS coincide con el [SHA-256 publicado](https://compose.obspm.fr/download/3D/Raduta/Neutrinos/Extended_version/eos.zip_checksum.txt). Contiene masas de Landau y potenciales de partícula individual para neutrones y protones. CompOSE distribuye las opacidades en un archivo aparte.

## Reconstrucción del espectro

Se evaluaron 720 nodos a 0,1 MeV, entre 0,163124 y 1,5 fm⁻³, sin abundancias nucleares y con Yp = Yq. Se comprobó la dispersión degenerada E(p) = m + p²/(2mL) + U contra los potenciales químicos de la tabla.

| Error máximo | Neutrón | Protón |
| --- | ---: | ---: |
| Potencial químico absoluto | 0,05258 MeV | 0,02985 MeV |
| Densidad relativa al invertir la dispersión | 4,44 × 10⁻⁵ | 1,07 × 10⁻³ |

## Equilibrio beta frío y umbral

Se impuso neutralidad con electrones y muones libres. Las masas efectivas y los potenciales se interpolaron en logaritmo de densidad y fracción de carga.

| Canal | Interpolación cúbica | Interpolación lineal |
| --- | ---: | ---: |
| Electrónico | 1,41170 fm⁻³ | 1,45002 fm⁻³ |
| Muónico | 1,49671 fm⁻³ | 1,49823 fm⁻³ |

Son cruces cinemáticos de la tabla al límite degenerado. El electrónico es sensible a la interpolación y el muónico queda casi en el último nodo (1,5 fm⁻³). La evaluación no determina si se alcanzan en una estrella estable.

## Reproducción

La [trayectoria CSV](data/rg-sly4-beta.csv) usa interpolación cúbica y conserva los dos puntos de cruce. Hace falta el [ZIP de CompOSE](https://compose.obspm.fr/download/3D/Raduta/Neutrinos/Extended_version/eos.zip), NumPy, SciPy y las rutinas leptónicas del proyecto previo (revisión `282ccf1`).

```sh
PYTHONDONTWRITEBYTECODE=1 python3 tools/validate_rg_sly4.py external_eos/rg.zip ../urca-dd2-research eos/data/rg-sly4-beta.csv
```
