# Historical Bessel construction · 9 December 2026

This is a retrospective record of the model built with [the earlier strong data](../work/strong.md). Its input version refers to the Mellin amplitude. The original record already contains the five-loop test. The date here documents the local calculation and does not establish a public forecast.

## Input and ansatz

Let $a=\lambda/(16\pi^2)$. The [planar localization integral, Eq. (2.25a)](https://arxiv.org/pdf/2412.00249#page=9) is
$$
I_2=\int_0^\infty\frac{t e^{-t}}{(1-e^{-t})^2}
\left[J_1(2\sqrt a\,t)^2-J_2(2\sqrt a\,t)^2\right]dt .
$$
It samples the same ambient correlator with a different measure. The relation below is a model. Define $D=-2\lambda\partial_\lambda$, $X=1-4I_2$, $V=X^2/(2-X)$ and $\rho=\lambda/\sinh^2\sqrt{\lambda}$. Put
$$
f_3^{\rm cand}=\frac1{21}+P(D)X+Q(D)V+H(D)\rho .
$$
Each operator acts on the next function only. The degrees of $P,Q,H$ are at most $2,1,4$, respectively. The nonlinear term produces products of odd zeta values. The last term is exponentially small at strong coupling.

## Strong matching using v2

For $t=\lambda^{-1/2}$, [Eqs. (5.26)–(5.27)](https://arxiv.org/pdf/2102.09537#page=30) imply
$$
\begin{aligned}
X&\sim12\zeta_3 t^3-45\zeta_5t^5-\frac{4725}{32}\zeta_7t^7
-\frac{99225}{64}\zeta_9t^9+O(t^{11}),\\
V&\sim72\zeta_3^2t^6-540\zeta_3\zeta_5t^8+432\zeta_3^3t^9+O(t^{10}).
\end{aligned}
$$
Since $Dt^j=jt^j$, the old conditions are
$$
\begin{aligned}
(P(3),P(5),P(7))&=\left(-\frac{50}{1001},\frac{10310}{46189},\frac{41581318}{7436429}\right),\\
(Q(6),Q(8))&=\left(\frac{28800}{46189},-\frac{160528640}{7436429}\right).
\end{aligned}
$$
These fix the historical next term without using $c_4$,
$$
[t^9]f_3^{\rm cand}
=-\frac{846196285725}{33995104}\zeta_9
-\frac{105024107520}{7436429}\zeta_3^3.
$$
This is an unverified consequence of the old fit.

## Weak matching and the five-loop test

Let $s_n=[a^n]\left(1/21+P(D)X+Q(D)V\right)$ and $r_n=[a^n]\rho$. From $Da^n=-2na^n$ one needs $H(-2n)=(c_n-s_n)/r_n$ at $n=0,\ldots,4$, with $c_0=0$. The input $c_4$ is an [unevaluated integral](../work/weak.md). The fifth finite difference of a quartic vanishes, so
$$
c_5^{\rm cand}=s_5+r_5\sum_{n=0}^4(-1)^{4-n}\binom{5}{n}\frac{c_n-s_n}{r_n}.
$$
Termwise weak expansion of the thermal Bessel integral multiplies $[x^{2n}]\left(J_1(2x)^2-J_2(2x)^2\right)$ by $(2n+1)!\zeta(2n+1)$. In particular $[a^5]I_2=914760\zeta_{11}$. Using $[\lambda^4]\rho=1/675$ and $[\lambda^5]\rho=-2/10395$, the slope is $5r_5/r_4=-800\pi^2/77$. The [check](../scripts/check.py) computes the intercept by direct Lagrange interpolation,
$$
c_5^{\rm cand}=-\frac{800\pi^2}{77}c_4-14257962803.67169\ldots .
$$
Agreement with the [numerical estimate](../work/five-loop.md) would require $c_4=-139051062\pm195$ if one propagates only the quoted five-loop uncertainty. This is in tension with the scale of the lower coefficients. The four-loop value has not been measured here.

## Effect of the correction

The [v3 projection](../work/strong.md) requires $Q(8)=-15678720/1062347$ because the $t^8$ coefficient contributed by $V$ is $-540\zeta_3\zeta_5$. The old ansatz therefore misses a strong input. Refitting $Q$ changes $s_n$, so the matching values of $H$ must also be recalculated. The old intercept, required $c_4$ and ninth-order strong prediction belong to v2 only. No revised fit is claimed. The existing numerical $c_5$ is known to any future fit in this unit.
