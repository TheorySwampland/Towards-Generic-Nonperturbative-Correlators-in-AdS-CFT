# The string benchmark

## Classical term

With the jump oriented as in the [line prescription](contact.md), use $h=e^{-3X_{\rm tp}}$ in [He, Uhlemann and Vallarino, §5.2.2, Eq. (5.51)](https://arxiv.org/pdf/2609.09303#page=38). On the positive branch we take $C_+=4h/(1+h^2)^3$, fixing the sign by $[\gamma]C_+=1$. The jump integral gives

$$
\operatorname{arctanh}\gamma=6h\int_0^1\frac{y^3\,dy}{\sqrt{1-y^2}}
\left[1+h^2(1+y^2+y^4-y^6)+O(h^4)\right]
=4h+\frac{788}{105}h^3+O(h^5).
$$

Thus $\gamma=4h-484h^3/35+O(h^5)$ and $C_+=4h-12h^3+O(h^5)$. Their difference yields $f_3(\infty)=1/35$.

## Mellin moments

In the centered variables of [Alday and Hansen v3, §2](https://arxiv.org/pdf/2306.12786v3#page=5) put $s_i=2/3-2h_i$, $\sum h_i=1$, $H=h_1h_2h_3$, $\sigma_2=\sum s_i^2$ and $\sigma_3=s_1s_2s_3$. The Mellin variables $h_i$ are independent of the previous turning point parameter. On $\mathrm{Re}\,h_i=1/3$ the full real line integral of $|t|^{-2h_1}|1-t|^{-2h_2}$ gives $\sqrt{\pi}\prod\Gamma(1/2-h_i)/\Gamma(h_i)$. Combining with the ambient Mellin factors gives

$$
J[P]=-\tfrac14 B_{1/2}[H^2P],\qquad
B_d[F]=\int\frac{dh_1dh_2}{(2\pi i)^2}F\prod_i\frac{\Gamma(h_i)\Gamma(d-h_i)}{\Gamma(d)}.
$$

For a product of rising factorials, the shifts in $\Gamma(h_i)$ give the Mellin transforms of $\Gamma(d+m_i)t^{m_i}/(1+t)^{d+m_i}$. Convolution at total Mellin argument one leaves an Euler beta integral. With $n=\sum_i m_i$ this gives

$$
B_d\left[\prod_i(h_i)_{m_i}\right]=\frac{n!\prod_i(d)_{m_i}}{(3d-1)_{n+1}}.
$$

In particular $J[-1/H]=1/35$ and $J[-2/H^2]=1$ check the classical and one-loop conventions. For comparison the two protected projections on symmetric polynomials in the [ambient conventions](https://arxiv.org/pdf/2412.00249) are

$$
\begin{aligned}
I_2[P]&=-B_1[HP]/2,\\
I_4[P]&=-48B_1\left[\left(\tfrac12 h_3(1-2h_3)
-(h_1-h_2)h_1h_2(\mathsf H_{h_1}+\mathsf H_{-h_1})\right)P\right],
\end{aligned}
$$

where $\mathsf H_z=\psi(1+z)-\psi(1)$. The [moment routine](../checks/barnes.py) differentiates the shifted beta identity for the harmonic term and reduces powers to rising factorials by Stirling numbers.

## The correction at eighth order

Write $G=\sqrt{\lambda}$. The five polynomials from [v3, Eq. (5.14)](https://arxiv.org/pdf/2306.12786v3#page=17) give

$$
\begin{aligned}
f_3={}&\frac1{35}-\frac{216\zeta_3}{1001G^3}
-\frac{270\zeta_5}{221G^5}+\frac{414720\zeta_3^2}{46189G^6}\\
&-\frac{74657295\zeta_7}{739024G^7}
+\frac{55987200\zeta_3\zeta_5}{62491G^8}+o(G^{-8}).
\end{aligned}
$$

The powers $G^{-1},G^{-2},G^{-4}$ are absent. At $G^{-8}$, stripping $\zeta_3\zeta_5$, compare the polynomial to the [superseded v2 expression](https://arxiv.org/pdf/2306.12786v2#page=17).

$$
\begin{aligned}
P_8^{(3)}&=70(1620\sigma_2\sigma_3-2619\sigma_2^2+66960\sigma_3-53247\sigma_2-111424),\\
P_8^{(2)}&=10(11340\sigma_2\sigma_3-25893\sigma_2^2+529200\sigma_3-473529\sigma_2-928448),\\
(I_2,I_4,J)[P_8^{(3)}-P_8^{(2)}]&=(0,0,114739200/323323).
\end{aligned}
$$

This explains why both localization checks were insensitive to the change. The project also reconstructed the benchmark from massive poles at fixed curvature order using worldsheet input. Both routes use the same string framework. Only the polynomial projection is reproduced here. Whether the graph continuation gives this expansion remains a [separate question](reconstruction.md).
