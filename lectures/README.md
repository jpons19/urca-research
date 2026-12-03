# EOS y espectros para cálculos de Urca

Este repositorio reúne tablas de CompOSE y comprueba si permiten reconstruir la composición y el espectro nucleónico en materia homogénea. La primera prueba usa materia fría en equilibrio beta con electrones y muones y neutrinos libres.

## Inventario inicial

| Tabla | Campos para neutrones y protones | Estado |
| --- | --- | --- |
| [BCP(NLRMF-N), 350](https://compose.obspm.fr/eos/350) | Masa de Dirac y autoenergía vectorial | [Primera ficha](eos/bcp-nlrmf-n.md) |
| [PT(GRDF2-DD2), 301](https://compose.obspm.fr/eos/301) | Autoenergías escalar y vectorial | Referencia del proyecto previo |
| [PCP(BSk22), 256](https://compose.obspm.fr/eos/256) | Masa de Landau y potencial de partícula individual | Tabla fría. El proyecto previo encontró una discrepancia al reconstruir el potencial químico protónico |
| [SFHo con electrones](https://compose.obspm.fr/download/3D/Hempel_SchaffnerBielich/sfho_compose/with_electrons/eos.pdf#page=4) | Masa de Dirac y autoenergía vectorial | Campos documentados |
| [RG(SLy4) con opacidades, 148](https://compose.obspm.fr/eos/148) | Masa de Landau y potencial de partícula individual | Siguiente candidato. Incluye opacidades de corriente cargada en RPA |
| [LS220](https://compose.obspm.fr/eos/32) | Masa de Landau y potencial de partícula individual | Campos documentados |

La primera entrega será una trayectoria BCP reproducible, con procedencia, unidades y dominio de validez. El proyecto de emisividades podrá identificar la versión de esa trayectoria que utiliza. Los archivos originales de CompOSE se pueden guardar localmente en `external_eos/`.
