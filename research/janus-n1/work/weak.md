# The four-loop coefficient

Use the [line normalization](contact.md), $a=\lambda/(16\pi^2)$ and $\zeta_j=\zeta(j)$. The two project reductions yield

$$
\begin{aligned}
c_1&=1,\quad c_2=-6-2\pi^2,\quad c_3=72+120\zeta_3+\frac{56\pi^4}{15},\\
c_4&=-1920-56\pi^2-\frac{104}{15}\pi^4-\frac{5942}{945}\pi^6\\
&\quad +(1104+32\pi^2)\zeta_3-288\zeta_3^2-4104\zeta_5.
\end{aligned}
$$

## Endpoint and discontinuity

Let $A_L(z)=z^2(1-z)^2\mathcal H_L(z^2,(1-z)^2)$ and $\ell=\log z$. The log derivative acts on explicit powers of $\ell$ holding the Taylor coefficients fixed. The discontinuity on the folded contour is $1-\cos(\pi\partial_\ell)$. First integrate the leading long contribution $C(a)z^{\gamma_K(a)}$ with measure $dz/z$. Its endpoint term is

$$
E=\frac{C(a)}{2\pi^2\gamma_K(a)}[1-\cos(\pi\gamma_K(a))]
=\frac{C\gamma_K}4-\frac{\pi^2 C\gamma_K^3}{48}+O(a^5).
$$

Here $C$ is one quarter of the squared coefficient in [Gonçalves, footnote 3](https://arxiv.org/pdf/1607.02195#page=7). The protected constant has zero discontinuity. Write $\Phi=\partial_\ell^2 A_4$. The finite part removes the $z^0$ polynomial in $\ell$ of the full weighted numerator at the origin. The powers of $z$ from $(1-z)^2$ are retained. At four loops the moment is

$$
\begin{aligned}
M_4&=\mathrm{FP}\int_0^1\frac{dz}{z}(1-z)^2
\left(\frac{\Phi}{4}-\frac{\pi^2}{48}\partial_\ell^2\Phi\right)\\
&=1600-2064\zeta_2-\frac{1248}{5}\zeta_2^2-\frac{47536}{35}\zeta_2^3
+192\zeta_2\zeta_3+1728\zeta_3-288\zeta_3^2-2784\zeta_5.
\end{aligned}
$$

Adding $[a^4]E=-3520-624\zeta_3-1320\zeta_5+288\pi^2$ gives $c_4$. This contour step assumes sufficient control at the crossed endpoint.

The [76-term table](../data/phi4.json) stores the graph calculation of $\Phi$. Each row is `[tag,word,p,q]`. The empty tag gives 1 and `3` gives $\zeta_3$. The two integer arrays define numerator and denominator in ascending powers of $1/z$. Multiply by the iterated integral with outermost letter first, based tangentially at zero. The kernels are $dz/z$, $dz/(1-z)$ for `0,1` and $dz/(z-b)$ with $b=-1,1/2,2$ for `m,h,t`. Keep terms together near the internal pole. The [endpoint recurrence](../checks/endpoint.py) expands just far enough to cancel the rational poles. It recovers

$$
[z^0]\Phi=3456\ell^2-13824\ell+16128+3456\zeta_3
=[a^4]C\gamma_K^2 e^{\gamma_K\ell}.
$$

## Direct Euclidean check

The second calculation starts from the correlator in [He and Jiang, supplement ``S1–S2](https://arxiv.org/pdf/2612.18437). On the diagonal their normalization gives $A_4=2H_4$. Crossing and integration by parts reduce the integral to endpoint values of iterated integrals. Reducing the resulting alternating Euler sums gives the following input to the final algebra.

$$
\begin{aligned}
3\int_0^1 H_4\,dz
={}&23040\zeta_2+4032\zeta_2^2+\frac{14976}{5}\zeta_2^3+\frac{570432}{35}\zeta_2^4\\
&-13248\zeta_2\zeta_3-2304\zeta_2^2\zeta_3
+3456\zeta_2\zeta_3^2+49248\zeta_2\zeta_5 .
\end{aligned}
$$

Multiplying by $-1/(12\zeta_2)$ reproduces the contour result without its endpoint assumption. The two routes share the line kernel. The [verifier](../checks/verify.py) starts from the reduced moments and checks the resulting algebra. Regenerating the HPL table or the full Euler-sum reduction requires the larger calculation.
