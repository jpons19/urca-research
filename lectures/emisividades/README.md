# Comparación piloto de Urca modificada con BCP y RG(SLy4)

Rama neutrónica de FM79 en la normalización NSCool del proyecto, a 10⁹ K. Se conserva la prescripción y sus parámetros. El factor alfa se evalúa con el momento de Fermi neutrónico de cada EOS, tal como hace `numerics.prescriptions.fm`. Las entradas se interpolan con PCHIP a partir de las trayectorias frías. La figura y el CSV cubren 311 densidades de 0,17 a 0,48 fm⁻³, con paso de 0,001 fm⁻³. Se eligió ese intervalo dentro del dominio común, con un margen respecto a la apertura electrónica de BCP a 0,5065 fm⁻³. Se comprobó que la condición triangular de Urca directa queda cerrada en toda la malla para ambos canales y ambas EOS. En BCP, el mínimo de Δp electrónico es 2,03 MeV/c. La tabla conserva los tres puntos de referencia.

| nB (fm⁻³) | BCP e | BCP μ | RG(SLy4) e | RG(SLy4) μ | RG/BCP e | RG/BCP μ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0,2 | 5,108 × 10²⁰ | 3,309 × 10²⁰ | 3,739 × 10²⁰ | 2,204 × 10²⁰ | 0,732 | 0,666 |
| 0,3 | 3,317 × 10²⁰ | 2,588 × 10²⁰ | 2,372 × 10²⁰ | 1,693 × 10²⁰ | 0,715 | 0,654 |
| 0,4 | 2,732 × 10²⁰ | 2,287 × 10²⁰ | 1,518 × 10²⁰ | 1,169 × 10²⁰ | 0,556 | 0,511 |

Emisividades en erg cm⁻³ s⁻¹. La diferencia mide la sensibilidad al estado de la materia dentro de esta prescripción. Incluye la dependencia del factor alfa y de los momentos leptónicos, además de las masas de Landau.

## Qué cambia en FM79

La misma fórmula de la rama neutrónica se aplica a ambas trayectorias:

$$
Q_\ell^{(n)} \propto
\left(\frac{m_{L,n}}{m_n}\right)^3
\left(\frac{m_{L,p}}{m_p}\right)
k_{F\ell}\,\alpha_n\,\beta_n\,T_9^8,
\qquad
\alpha_n=1.76-0.63\left(\frac{1.68\,\mathrm{fm}^{-1}}{k_{Fn}}\right)^2 .
$$

Se mantienen la normalización, la temperatura y el factor de correlación $\beta_n = 0{,}68$. Cambian las masas de Landau y los momentos de Fermi. $k_{F\ell}$ entra directamente en cada canal y $k_{Fn}$ determina $\alpha_n$.

- **BCP(NLRMF-N).** CompOSE tabula la masa de Dirac $m_{D,i}^*$ y la autoenergía vectorial $V_i$. Con $E_i(p)=\sqrt{p^2+(m_{D,i}^*)^2}+V_i$, en unidades naturales, la pendiente en la superficie de Fermi da $m_{L,i}=p_{Fi}/(\partial E_i/\partial p)_{p_{Fi}}=\sqrt{p_{Fi}^2+(m_{D,i}^*)^2}$. La derivada es a estado termodinámico fijo y $V_i$ es independiente del momento en este modelo. [Ficha BCP](../eos/bcp-nlrmf-n.md)
- **RG(SLy4).** CompOSE tabula las masas de Landau. Se interpolan sobre la trayectoria de equilibrio beta. [Ficha RG(SLy4)](../eos/rg-sly4.md)

Las autoenergías de BCP y los potenciales $U_n,U_p$ de RG(SLy4) entran al resolver el equilibrio beta. La composición resultante fija los momentos de Fermi y, en BCP, también interviene en la conversión a masa de Landau. La fórmula FM79 de esta comparación carece de un término explícito en la diferencia de potenciales. La amplitud residual nucleón–nucleón se conserva según la prescripción FM79, con el factor $\alpha_n$ evaluado para cada estado.

### Descomposición del cociente RG(SLy4)/BCP

Para obtener el cociente de emisividades de un canal, multiplica el factor combinado de masas, el factor $\alpha_n$ y el factor de momento de Fermi de ese canal.

| $n_B$ (fm⁻³) | Masas | $\alpha_n$ | $k_{Fe}$ | $k_{F\mu}$ | $Q_e$ total | $Q_\mu$ total |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0,2 | 0,772 | 1,005 | 0,943 | 0,858 | 0,732 | 0,666 |
| 0,3 | 0,794 | 1,009 | 0,893 | 0,817 | 0,715 | 0,654 |
| 0,4 | 0,641 | 1,010 | 0,857 | 0,788 | 0,556 | 0,511 |

A 0,4 fm⁻³, el cambio de masas deja ambos canales en el 64 % del valor BCP. Con la composición completa, quedan en el 56 % (electrónico) y el 51 % (muónico). El cambio en $\alpha_n$ compensa alrededor de un 1 %.

## Interacción nuclear

La [nota sobre la amplitud de Urca modificada](interaccion-mu.md) distingue la dispersión de dos nucleones, la propagación virtual y la corriente débil. Incluye una propuesta para variar estos ingredientes de forma controlada.

## Reproducción

El cálculo lee los [CSV de equilibrio beta](../eos/data) del repositorio. La receta reproduce la implementación FM79 de `urca-dd2-research` (revisión `282ccf1`). Ejecutar desde la raíz con NumPy, SciPy y Matplotlib:

```sh
python3 emisividades/compare_fm79.py
```

[Datos de la comparación (CSV)](fm79.csv)

La figura muestra $Q_\ell/T_9^8$ para cada EOS, con $T_9=T/(10^9\,\mathrm{K})$ y una escala vertical común. Se usa la trayectoria fría de cada EOS, de modo que la normalización elimina el factor explícito de temperatura de FM79. A $T_9=1$, los valores coinciden con las emisividades del CSV.

![Emisividades FM79 normalizadas por temperatura, con un panel por canal](fm79.png)
