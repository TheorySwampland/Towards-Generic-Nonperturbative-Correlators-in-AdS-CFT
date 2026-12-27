# Two continuations of the graph expansion

Put $v=\lambda/\pi^2=16a$ and $y=v/(1+v)$. The graph input at order $j$ is the signed integrated coefficient $c_j$ in the [line prescription](contact.md). Define

$$
k_n=\frac1{35}-\sum_{j=1}^n\binom nj\frac{c_j}{16^j},\qquad
f_{\rm gr}=\frac1{35}-(1-y)\sum_{n\ge0}k_n y^n.
$$

The identity $(1-y)\sum_{n\ge j}\binom nj y^n=v^j$ proves matching order by order. The constant $1/35$ cancels as a formal series and does not enforce the physical strong limit. The [quick check](../checks/verify.py) tests each basis vector through degree nine without supplying any unknown higher integral.

For comparison, define the first Borel mean by

$$
B(t)=\sum_{j\ge1}\frac{c_j(t/16)^j}{(j+1)!},\qquad
f_B(\pi^2/u)=u^2\int_0^\infty t\,e^{-ut}B(t)\,dt,\quad u=1/v.
$$

Termwise Laplace integration recovers $c_j(v/16)^j$. A prescription at general positive coupling requires existence and growth control along this ray.

## A sufficient condition

Suppose a nonnegative measure on $[0,\infty)$ has total mass $1/35$, moments $\int t^j d\sigma=j!(-1)^{j+1}c_j/16^j$ for $j>0$ and exponential moment $M=\int e^{t/2}d\sigma<\infty$. Then $k_n=\int L_n(t)d\sigma$ by the Laguerre polynomial expansion. The bound $|L_n(t)|\le e^{t/2}$ follows, for example, from the diagonal matrix element of a unitary oscillator displacement, $e^{-t/2}L_n(t)$. Hence the generating function gives

$$
f_{\rm gr}=\frac1{35}-\int e^{-vt}\,d\sigma,\qquad
|f_{\rm gr}-f_{{\rm gr},N}|\le M y^{N+1}.
$$

In this representation a mass at zero would change the strong limit. The all-order moment hypothesis and the identification of this Laplace transform with the Janus observable both remain open. The [mixed derivative counterexample](failed-attempts.md) excludes a stronger joint assumption.

## A conditional strong test

A separate project argument uses charged graph identities, locality of the scalar interaction, and the assumption that the strong expansion can be projected term by term. In units of $\zeta_3\zeta_5$, the unsummed constraints at order $G^{-8}$ give

$$
[\sigma_3]P_8+\frac{428}{15}[\sigma_2^2]P_8=-543816.
$$

The first-curvature calculation supplies $[\sigma_2^2]P_8=-183330$ under additional spectral and sphere assumptions. The relation gives $[\sigma_3]P_8=4687200$. These numbers agree with the [corrected benchmark](strong.md). No uniform physical continuation with these properties has been derived. In particular, pointwise control at fixed cross ratios does not bound a shrinking endpoint region of the line integral.
