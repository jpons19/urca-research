# Comparación piloto de Urca modificada con BCP y RG(SLy4)

Rama neutrónica de FM79 en la normalización NSCool del proyecto, a 10⁹ K. Se conserva la prescripción y sus parámetros. El factor alfa se evalúa con el momento de Fermi neutrónico de cada EOS, tal como hace `numerics.prescriptions.fm`. Las entradas se interpolan con PCHIP a partir de las trayectorias frías. En los tres puntos, la condición triangular de Urca directa queda cerrada para ambos canales y ambas EOS.

| nB (fm⁻³) | BCP e | BCP μ | RG(SLy4) e | RG(SLy4) μ | RG/BCP e | RG/BCP μ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0,2 | 5,108 × 10²⁰ | 3,309 × 10²⁰ | 3,739 × 10²⁰ | 2,204 × 10²⁰ | 0,732 | 0,666 |
| 0,3 | 3,317 × 10²⁰ | 2,588 × 10²⁰ | 2,372 × 10²⁰ | 1,693 × 10²⁰ | 0,715 | 0,654 |
| 0,4 | 2,732 × 10²⁰ | 2,287 × 10²⁰ | 1,518 × 10²⁰ | 1,169 × 10²⁰ | 0,556 | 0,511 |

Emisividades en erg cm⁻³ s⁻¹. La diferencia mide la sensibilidad al estado de la materia dentro de esta prescripción. Incluye la dependencia del factor alfa y de los momentos leptónicos, además de las masas de Landau.

## Reproducción

El cálculo lee los [CSV de equilibrio beta](../eos/data) del repositorio. La receta reproduce la implementación FM79 de `urca-dd2-research` (revisión `282ccf1`). Ejecutar desde la raíz con NumPy, SciPy y Matplotlib:

```sh
python3 emisividades/compare_fm79.py
```

[Datos de la comparación (CSV)](fm79.csv)

![Cociente RG(SLy4) sobre BCP para los canales electrónico y muónico](fm79.png)
