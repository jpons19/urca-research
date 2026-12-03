# BCP(NLRMF-N)

**Fuente.** CompOSE 350, tabla de propósito general en densidad bariónica, temperatura y fracción de carga. El proyecto previo documenta una extracción a 0,1 MeV con masas de Dirac (10041 y 11041) y autoenergías vectoriales (10051 y 11051). [Descarga original indicada por el proyecto](https://compose.obspm.fr/download/3D/Barman/Nucleonic/eos.zip)

**Referencia previa.** `docs/NUMERICS.md` de `urca-dd2-research` informa de una apertura de Urca directa electrónica cerca de 0,507 fm⁻³ en equilibrio beta frío con muones. Se usará como referencia de reproducción.

## Primera validación

1. Registrar la procedencia y la suma de comprobación de la tabla. Identificar los campos, las unidades y el dominio de materia homogénea.
2. Reconstruir el espectro con la masa de Dirac y la autoenergía vectorial. Comparar las densidades y los potenciales químicos obtenidos con los de la tabla antes de resolver el equilibrio beta.
3. Resolver la neutralidad de carga y el equilibrio beta con electrones y muones. Evaluar por separado el desajuste de momentos de Fermi de cada canal leptónico y localizar sus posibles cruces por cero.
4. Si las comprobaciones concuerdan, guardar la trayectoria junto con las convenciones empleadas y los residuos de validación.

**Estado.** La ficha recoge evidencia del proyecto previo. La trayectoria y las comprobaciones numéricas de este repositorio están pendientes.

## Extracto local identificado

El repositorio previo conserva `numerics/data/BCP_NLRMF_N_T0.npz`. SHA-256 del extracto disponible:

`3111a530cccb92ebd1bd974485a4a5822a80b750ceafff2590c37a151f382069`

La suma identifica el extracto. La procedencia del ZIP original y la validación del espectro siguen pendientes.
