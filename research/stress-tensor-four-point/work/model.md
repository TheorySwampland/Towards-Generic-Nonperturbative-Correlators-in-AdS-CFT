# A four-loop Bessel approximation at general Euclidean cross ratios

At a fixed pair of [cross ratios](../input/README.md), let $G=\sqrt\lambda$, $v=G^2/\pi^2$ and $H=\mathcal H-\mathcal H_{\rm sg}$. Following the localization normalizations of [Caron-Huot, Coronado and Zahraee, Eqs. (2.23)–(2.25)](https://arxiv.org/pdf/2412.00249v1#page=9), define

$$
d=\frac14-I_2,\qquad
D=\frac{24(2\zeta(3)-1)-I_4}{128}-d .
$$

The angular projection pair $\mathcal I=(-I_2,I_2-I_4/128)$ sends $H$ to $(d,D)$. The first component is also the $n=1$ member of the following Bessel basis, motivated by [Brown, Heslop, Wen and Xie](https://arxiv.org/abs/2308.07219).

$$
\begin{aligned}
b_n(v)&=\frac{1}{2n(n+1)}
-\int_0^\infty \frac{w\,dw}{\sinh^2 w}
\left[J_n(w\sqrt v)^2-J_{n+1}(w\sqrt v)^2\right],\\
e_p(v)&=\int_0^1 t^{p-1}(-\log t)\,d(vt)\,dt,\\
\mathcal H_{[4]}&=\mathcal H_{\rm sg}+BD+\sum_{p=3}^4 E_p e_p+\sum_{n=1}^9 c_n b_n .
\end{aligned}
$$

Here $B,E_p,c_n$ depend on both cross ratios. The logarithmic integral multiplies a weak monomial $v^j$ by $(j+p)^{-2}$. It supplies separate parameters for the two even inverse powers in the strong expansion.

## Contact terms and determination of the weights

Denote by $T_k$ the coefficient of $G^{-k}$ in $H$. The [strong input](../scripts/strong.py) is a Mellin polynomial $P_k(X,Y)$ with $X=\sum s_i^2$, $Y=s_1s_2s_3$ and $s_i=2/3-2u_i$. For $u_1+u_2+u_3=1$ and real parts $1/3$,

$$
T_k=\mathcal M[P_k]=\int\frac{du_1\,du_2}{(2\pi i)^2}
U^{-1-u_1}V^{-1-u_2}\prod_{i=1}^{3}\Gamma(1+u_i)^2\,P_k(X,Y).
$$

The [contact evaluator](../scripts/contacts.py) obtains the moments by differentiating the one-loop box. The projected constant and quadratic polynomials give $(1/40,0)$ and $(-8/105,1/280)$. Thus $B=280\mathcal M[X+64/21]$ has $\mathcal I B=(0,1)$. The even strong powers fix

$$
E_3=\frac{T_6-BD_6^{\rm s}}{32\pi^6/189},\qquad
E_4=\frac{T_8-BD_8^{\rm s}}{384\pi^8/3375}.
$$

Here the superscripts $\mathrm s$ and $\mathrm w$ indicate coefficients of $G^{-k}$ and $(-v)^j$, respectively. Both $E_p$ have zero projection. For each remaining power divide by the corresponding coefficient of $d$. The normalized coefficients of $b_n$ are $\phi_n(x)=(1-x)_{n-1}/(3+x)_{n-1}$ at the corresponding nodes. This gives the [nine equations](../scripts/bessel_rule.py)

$$
\begin{aligned}
R(x)&=\sum_{n=1}^{9} c_n\phi_n(x)+\sum_{p=3}^4\frac{E_p}{(x+p)^2},\\
R(j)&=\frac{h_j-BD_j^{\rm w}}{d_j^{\rm w}},\quad j=0,1,2,3,4,\\
R(-k/2)&=\frac{T_k-BD_k^{\rm s}}{d_k^{\rm s}},\quad k=3,5,7,9 .
\end{aligned}
$$

Multiplying the first sum by $(3+x)_8$ gives a polynomial of degree at most eight. The nine basis functions are independent since $\phi_n(j)$ vanishes at positive integers $j<n$ while $\phi_n(n)$ is nonzero. None of the nine interpolation nodes is a pole. This proves uniqueness **within the chosen basis**. Applying the projections to the same linear system gives $\mathcal I c_1=(1,0)$ and zero for the other $c_n$, since $\phi_1=1$. This explains how both integrated constraints are retained.

## What the numerical implementation tests

The [calculator](../scripts/evaluate.py) inserts the normalized weak rows, evaluates the contact terms, solves the system and predicts $h_j=d_j^{\rm w}R(j)+BD_j^{\rm w}$ for $j\ge5$. At moderate coupling it uses a [thermal integral](../scripts/thermal.py) with two quadrature resolutions. The [comparison to graph integrals](../predictions/README.md) probes the prediction at a new order. Agreement at the input nodes is a check on implementation. The finite basis cannot generate the necessary OPE logarithms at arbitrary weak order.
