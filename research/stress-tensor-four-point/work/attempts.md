# What changed after each test?

The [Bessel construction](model.md) fixes all nine basis weights independently at each point. Finite sums of these angular functions preserve crossing, but at fixed twist the input functions contain only finitely many leading logarithms. To see the problem, write $\delta_J=(\Delta_J-J-2)/2$ and $p=J+3+\delta_J$. In $UV(\mathcal H-\mathcal H_{\rm sg})$ a leading-twist exchange contributes

$$
O_J\,U^{\delta_J}\,V(1-V)^J\,{}_2F_1(p,p;2p;1-V).
$$

For nonzero first-order anomalous dimension the exponential $U^{\delta_J}$ generates a new highest power of $\log U$ at each order. Thus six successful pointwise tests at five loops coexist with a failure of exact equality as a function of the cross ratios.

## Conditional spectral test

At $(U,V)=(0.1,0.9)$ the original model lies above the project upper bound for $g=0.5,0.6,0.7,0.8,0.9$. At $g=0.6$ the recorded interval is $(-3.25884558,-3.25853191)$. This check assumes positive planar dispersion, crossing, inversion through spin zero, localization, the numerical certificate conditions and the conjectural [Konishi input](https://arxiv.org/abs/2611.21843). It constrains the finite model under those hypotheses. The spectral certificates are outside the portable subset.

## Restoring scalar exchange

Let $K$ be a crossing sum of the three Konishi exchange channels with their integrated components removed. Write $\mathcal B_4$ for the linear interpolation of the endpoint rows of a subtracted function. Then

$$
\mathcal H_{\rm ex}=\mathcal H_{[4]}+K-\mathcal B_4[K].
$$

The subtraction removes the part of the new exchange already represented by the matched rows. This restores the leading scalar exchange while preserving the four weak rows and two integrated constraints. The [seven-loop angular test](../predictions/README.md) strongly favors this change.

Two difficulties survive. At $G^{-10}$ the coefficient of $X^2Y$ differs from the flat-amplitude input by 0.01699%. At $G^{-11}$ a spin-two weak logarithm survives where a local Mellin polynomial is required. This motivates a correction to the strong expansion.

## Local strong expansion and twist-two completion

The project uses an interval operator with the first five weak powers removed,

$$
\mathcal D_4[f]=\int_0^1 \frac{G\,dt}{\sinh G}
\left[\frac{\sinh((1-t)G)}{G}
-\sum_{j=0}^4\frac{G^{2j}(1-t)^{2j+1}}{(2j+1)!}\right]f(t).
$$

The bracket begins at $G^{10}$, so adding this operator preserves the input through $a^4$. At large $G$ its first term localizes the integral near $t=0$, where the Taylor coefficients of $f$ determine the inverse powers of $G$. This allows the odd tail to be removed and the maximal Mellin degrees to be restored. The subsequent construction supplies the second string level and a sum over even twist-two spins starting at four, each with the integrated projections subtracted. An attempted replacement of the spin-two exchange by a lightcone extension was rejected using finite-coupling intervals. These intervals are consequently model-selection data.

The [revised formula and numerical comparison](revised.md) describe a finite-coupling approximation. The [spin-two forecast](spin-two.md) isolates a testable part of it. Its complete higher-spin implementation and proofs of convergence of its separate sums are outside this subset. Full finite-coupling unitarity and the higher-twist OPE remain open.

## A counterexample at higher twist

The ratio $-48$ between two specified period coefficients passed a test at leading twist. Stronger proposals attempted to determine higher-twist data from the same ratio or from the second logarithm at two loops. For $z=r e^{i\theta}$, take the scalar Gegenbauer harmonic of $A_5=UV[a^5]\mathcal H$ at degree two. Put $q=\zeta(3)\zeta(5)$. The weight-eight reduction before inserting two marked integrals was $2624q-120c_- -(248/3)c_0$, with

$$
c_-=324q+\frac{864}{5}\zeta(5,3)-\frac{2088}{5}\zeta(8),
\qquad c_0=12q .
$$

Hence the harmonic equals

$$
-37248q-20736\zeta(5,3)+50112\zeta(8)\simeq3106.79137 .
$$

Here $\zeta(5,3)=\sum_{n>m\ge1}n^{-5}m^{-3}$. Neither $-3456q$ nor $28800q$ agrees with this result. The extra double sum survives in this channel and cancels from the primary spin-two combination. These two exclusions leave the leading-twist mixed-product test intact.
