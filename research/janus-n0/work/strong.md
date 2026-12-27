# The strong expansion and its change of input

## Classical limit

In the notation of [He, Uhlemann and Vallarino, Eqs. (5.54)–(5.56)](https://arxiv.org/pdf/2609.09303#page=38), divide the classical coefficient $cN^2/(8\pi^2)$ by the planar normalization $3N^2/(16\pi^2)$. This gives $\xi=2c/3$. The first two terms of the dilaton jump give $\delta=\xi+2\xi^3/7+O(\xi^5)$. Since $\gamma=\tanh\delta=\xi-\xi^3/21+O(\xi^5)$, inversion yields $f_3(\infty)=1/21$.

## Contact polynomials

Use the centered Mellin variables of [Alday and Hansen, Section 2](https://arxiv.org/pdf/2306.12786v3#page=5). Set $\sum s_k=0$, $\sigma_2=\sum s_k^2$, $\sigma_3=s_1s_2s_3$ and $x_k=4/3-s_k/2$. The project prescription for a polynomial $P$ is
$$
\begin{aligned}
G_P(u,v)&=\frac12\int\frac{dx_1\,dx_2}{(2\pi i)^2}
u^{-x_1}v^{-x_2}\prod_{k=1}^3\Gamma(x_k)^2\,P,\\
\mathcal J[P]&=\frac1{12\pi^2}\int_{\mathbb R}dt\,
\left[(1-12t(1-t))G_P+3t^2(1-t)^2\partial_wG_P\right]_{w=0},
\end{aligned}
$$
where $u=t^2+w$, $v=(1-t)^2+w$ and $\Re x_k=4/3$. The prefactor $1/2$ converts to the reduced-function convention of [the weak calculation](weak.md). A polynomial has no twist-two exchange pole. Its logarithmic singularity does not supply the leading polynomial in $uvG_P$, so the separate weak endpoint term vanishes here. The normal derivative still contributes. Applying this functional term by term to the string expansion is a physical assumption of this calculation.

## Reproducing the rational projection

Expand $P$ in $(x_1)_i(x_2)_j$, the rising factorials, and let $n=i+j$. The Mellin transform of the denominator and a simplex beta integral give
$$
G_{ij}=\frac{\Gamma(4)\Gamma(4+n)}2
\int_{\alpha,\beta,\eta\ge0,\ \alpha+\beta+\eta=1}
\frac{\alpha^3\beta^{3+j}\eta^{3+i}\,d\alpha\,d\beta}
{(\alpha\beta u+\alpha\eta v+\beta\eta)^4}.
$$
Set $\alpha=r$, $\eta=(1-r)h$, $\beta=(1-r)(1-h)$, $H=h(1-h)$ and $q=H/r$. The denominator before taking its fourth power becomes $r(1-r)[(t-h)^2+w+q]$. With $D=(t-h)^2+q$, the derivative gives $-4D^{-5}$. Integrating the even powers of $t-h$ gives
$$
\begin{aligned}
&\int_{\mathbb R}\left[\frac{1-12t(1-t)}{D^4}
-\frac{12t^2(1-t)^2}{D^5}\right]dt\\
&\qquad=\frac{5\pi}{32}
\left[3q^{-5/2}-(1+6H)q^{-7/2}-21H^2q^{-9/2}\right].
\end{aligned}
$$
Replace each $H^m q^{-p}$ in the square bracket by $B(p,4+n)B(4+i+m-p,4+j+m-p)$ from the $r,h$ integrals, then multiply the bracket by $5\Gamma(4)\Gamma(4+n)/(768\pi)$. This gives
$$
\begin{aligned}
(\mathcal J[1],\mathcal J[\sigma_2],\mathcal J[\sigma_3])
&=\left(-\frac5{1001},-\frac{320}{74613},-\frac{85760}{8729721}\right),\\
(\mathcal J[\sigma_2^2],\mathcal J[\sigma_2\sigma_3])
&=\left(\frac{1868800}{66927861},\frac{8192}{221697}\right).
\end{aligned}
$$

## What changes at order $\lambda^{-4}$?

For Eq. (5.14) in [v2](https://arxiv.org/pdf/2306.12786v2#page=17) and [v3](https://arxiv.org/pdf/2306.12786v3#page=17) the polynomials multiplying $\zeta_3\zeta_5/\lambda^4$ are
$$
\begin{aligned}
P_8^{(2)}&=10(11340\sigma_2\sigma_3-25893\sigma_2^2+529200\sigma_3-473529\sigma_2-928448),\\
P_8^{(3)}&=70(1620\sigma_2\sigma_3-2619\sigma_2^2+66960\sigma_3-53247\sigma_2-111424).
\end{aligned}
$$
The [projection check](../../../shared/check_mellin.py) gives
$$
\mathcal J[P_8^{(2)}]=\frac{86685465600}{7436429},\qquad
\mathcal J[P_8^{(3)}]=\frac{8466508800}{1062347}.
$$
With $t=\lambda^{-1/2}$ now denoting the strong expansion parameter, the revised series is
$$
\begin{aligned}
f_3={}&\frac1{21}-\frac{600}{1001}\zeta_3 t^3
-\frac{463950}{46189}\zeta_5 t^5+\frac{2073600}{46189}\zeta_3^2 t^6\\
&-\frac{14033694825}{16997552}\zeta_7 t^7
+\frac{8466508800}{1062347}\zeta_3\zeta_5t^8+O(t^9).
\end{aligned}
$$
The coefficients of $t,t^2,t^4$ vanish in the input amplitude. This comparison keeps the same Janus functional in both calculations. It changes one of the [Bessel matching conditions](../predictions/README.md).
