# BCP(NLRMF-N)

**Fuente.** CompOSE 350, tabla de propósito general en densidad bariónica, temperatura y fracción de carga. El proyecto previo documenta una extracción a 0,1 MeV con masas de Dirac (10041 y 11041) y autoenergías vectoriales (10051 y 11051). [Descarga original indicada por el proyecto](https://compose.obspm.fr/download/3D/Barman/Nucleonic/eos.zip)

**Referencia previa.** `docs/NUMERICS.md` de `urca-dd2-research` informa de una apertura de Urca directa electrónica cerca de 0,507 fm⁻³ en equilibrio beta frío con muones. Se usará como referencia de reproducción.

## Primera validación

1. Registrar la procedencia y la suma de comprobación de la tabla. Identificar los campos, las unidades y el dominio de materia homogénea.
2. Reconstruir el espectro con la masa de Dirac y la autoenergía vectorial. Comparar las densidades y los potenciales químicos obtenidos con los de la tabla antes de resolver el equilibrio beta.
3. Resolver la neutralidad de carga y el equilibrio beta con electrones y muones. Evaluar por separado el desajuste de momentos de Fermi de cada canal leptónico y localizar sus posibles cruces por cero.
4. Si las comprobaciones concuerdan, guardar la trayectoria junto con las convenciones empleadas y los residuos de validación.

**Estado.** La trayectoria y las comprobaciones numéricas se reprodujeron con el extracto local.

## Extracto local identificado

El repositorio previo conserva `numerics/data/BCP_NLRMF_N_T0.npz`. SHA-256 del extracto disponible:

`3111a530cccb92ebd1bd974485a4a5822a80b750ceafff2590c37a151f382069`

La suma identifica el extracto. El ZIP original de CompOSE tiene SHA-256 `24922729bc299e6db30fbb13c9e509f1fa811b42b99b4013b3abca5cbabfb6eb`. El extractor del proyecto previo regeneró todos los arrays con igualdad exacta frente al extracto versionado.

## Resultados

En los 97 nodos de densidad desde 0,162959 hasta 1,125 fm⁻³, la fracción de protones coincide con la fracción de carga en los 60 nodos de carga. Ese intervalo se eligió para la prueba de materia homogénea. En el archivo original `eos.compo`, a 0,1 MeV, los núcleos individuales y el grupo 999 tienen abundancia cero en todos esos nodos y fracciones de carga. Esta comprobación delimita el dominio analizado.

| Comprobación | Neutrón | Protón |
| --- | ---: | ---: |
| Error absoluto máximo del potencial químico | 0,000291 MeV | 0,001942 MeV |
| Error relativo máximo de densidad al invertir el espectro | 0,00000891 | 0,000676 |

La inversión usa el límite degenerado con campos tabulados a 0,1 MeV. La trayectoria resuelve equilibrio beta y neutralidad con leptones fríos. En el intervalo de 0,16 a 1,125 fm⁻³, el cruce electrónico está en 0,506482 fm⁻³ con interpolación cúbica y en 0,506543 fm⁻³ con interpolación lineal. El desajuste muónico se mantiene positivo en los puntos evaluados (mínimo 13,16 MeV). Los errores de cierre por fila figuran en el CSV.

## Reproducción

El [CSV](data/bcp-beta.csv) usa interpolación cúbica. El script requiere NumPy, SciPy y el proyecto original (revisión usada: `282ccf1`) con su extracto BCP. Ejecutar desde la raíz de este repositorio:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 tools/validate_bcp.py ../urca-dd2-research eos/data/bcp-beta.csv
```
