# Interacción nuclear en la amplitud de Urca modificada

Para la rama neutrónica, el proceso de decaimiento es n+n → n+p+ℓ+antineutrino. El segundo nucleón participa en una colisión fuerte que permite compartir el momento. La emisividad contiene la integral de espacio de fases de la amplitud al cuadrado, con bloqueo de Pauli y ponderación por la energía del neutrino. Cambiar las masas de Landau y las fracciones modifica el espacio de fases. Cambiar la interacción residual modifica la amplitud.

## Dónde entra la interacción

En una aproximación de Born con corriente débil de un cuerpo, la amplitud nuclear se puede escribir esquemáticamente como

$$
\mathcal M^\mu_{\rm Born}
=\langle f|J_1^\mu G_i V_{NN}+V_{NN}G_f J_1^\mu|i\rangle_{\rm AS}.
$$

$J_1^\mu$ convierte un neutrón en protón. $G_i$ y $G_f$ representan la propagación virtual con las energías y cargas del orden temporal correspondiente. El primer término tiene la colisión fuerte antes de la conversión débil. El segundo invierte ese orden. El subíndice AS indica estados antisimetrizados. Hay que sumar las contribuciones de las patas y de intercambio antes de tomar el cuadrado, conservando la interferencia y sumando espines. En la rama neutrónica intervienen canales $nn$ y $np$. [Friman y Maxwell, secciones III y VI](https://adsabs.harvard.edu/pdf/1979ApJ...232..541F) · [Bottaro et al., sección 3](https://arxiv.org/abs/2406.18640)

FM79 usa intercambio de un pión en vacío y términos fenomenológicos de corto alcance parametrizados con parámetros de Landau. Simplifica la cinemática de los propagadores, el retroceso y la integración angular para la fórmula de uso habitual. Su estudio de intercambio por antisimetrización tiene alcance específico, con OPE y aproximación triangular para Urca. El factor histórico $\beta_n\simeq0{,}68$ corrige la **emisividad** por correlaciones de corto alcance en ese modelo. La evaluación explícita de intercambio de $\rho$ del artículo corresponde a bremsstrahlung y no se traslada directamente a la tasa MU. [Friman y Maxwell, secciones V–VIII](https://adsabs.harvard.edu/pdf/1979ApJ...232..541F)

## Qué cambiar y qué queda fuera

| Aproximación | Qué se calcula | Qué queda por añadir |
| --- | --- | --- |
| FM79 con las trayectorias actuales | Composición, masas de Landau y momentos de Fermi de cada EOS. Amplitud efectiva y correlaciones de FM79. | Propagación virtual y dispersión NN coherentes con cada EOS. |
| Ondas de cuasipartículas y Born explícito | Espectro de cada EOS en el espacio de fases y en el propagador virtual. Interacción explícita en los dos ordenamientos, con intercambio e interferencia. | Rescattering NN, corrientes de dos cuerpos y polarización colectiva. La coherencia con la EOS depende del origen de la interacción elegida. |
| Dispersión y espectro de una misma interacción | Matriz NN en el medio y autoenergía derivadas de la misma interacción en una aproximación especificada. | Corriente débil y correcciones de vértice compatibles con esa aproximación. Cerca de la apertura DU hay que tratar los estados intermedios casi en masa. |

Las autoenergías tabuladas son información de **un cuerpo**. Los potenciales $U_n$ y $U_p$ no determinan por sí solos la amplitud de **dos cuerpos** con sus dependencias de espín, isospín y transferencia de momento. Las derivadas de un funcional completo pueden proporcionar una interacción partícula–hueco en los canales definidos por el funcional. Para usarlas en la dispersión NN de MU hace falta especificar el operador, el canal y el tratamiento del intercambio. Las derivadas de la curva de equilibrio beta por sí solas dejan indeterminados canales como espín y tensor.

Shternin et al. ilustran cómo usar una matriz de Brueckner en el medio y un espectro compatible, incluidos los denominadores virtuales dependientes del momento. El aumento cerca del umbral depende de la interacción y de la aproximación de cuasipartículas. FM79 ya señala que las contribuciones con dispersión fuerte a ambos lados de la inserción débil pueden aparecer al mismo orden en temperatura. Para extender el cálculo a una respuesta con anchos o corrientes de dos cuerpos, hay que comprobar diagramas de interferencia, conservación del vector cuando corresponda y solapamiento con las contribuciones MU explícitas. [Shternin et al.](https://arxiv.org/abs/1807.06569) · [Alford et al.](https://arxiv.org/abs/2406.13717)

## Primera comparación controlada

1. Reproducir el límite triangular y de denominadores simplificados del modelo elegido, con su misma interacción y convenciones.
2. En la misma trayectoria y con la misma interacción, sustituir el propagador simplificado por $G(\omega,\mathbf p)=[\omega-E_i(\mathbf p)+i0^+]^{-1}$ y conservar los ángulos. Cambiar propagadores y cinemática angular en pruebas separadas.
3. Mantener fijo ese espectro y sustituir el operador NN por uno de corto y largo alcance definido explícitamente. Recalcular el cuadrado antisimetrizado. Aplicar el $\beta_n$ histórico solo como referencia de FM79 mientras se determina qué correlaciones cubre el nuevo operador.
4. Si el objetivo es autoconsistencia microscópica, elegir una interacción para la que podamos obtener tanto el espectro y la composición como la matriz de dispersión en el medio y una corriente débil compatible. Comenzar lejos del umbral y tratar la región próxima con una respuesta apropiada.

El primer producto de esta etapa sería una separación cuantitativa entre el efecto del propagador virtual y el de cambiar la interacción residual, sobre las mismas trayectorias y con una convención común de $Q/T_9^8$.
