# The five-loop spin test

Write $O_J=\lambda_{\Delta,J}^2$ for the physical squared singlet OPE coefficient. The spin-two superprimary has classical dimension four. Its representative in the $\mathfrak{sl}(2)$ sector has spin four. We follow [Caron-Huot, Coronado and Zahraee, Eqs. (2.33) and (C.4)](https://arxiv.org/pdf/2412.00249v1#page=51).

## Constructing the forecast

Set $h=(\Delta_2-4)/2$ and $x=3+h$. Write the physical coefficient as $O_2=K(h)C$. Removing the kinematical factors gives a function whose logarithm has ordinary series at both endpoints. With $\operatorname{sinc} y=\sin(y)/y$,

$$
K(h)=\frac{12x\,\Gamma(x-1)^2\Gamma(x+2)^2(x+3)^2}
{768\,\Gamma(2x-3)\Gamma(2x+3)\operatorname{sinc}^2(\pi h)}.
$$

The map $s=(\sqrt{1+16a}-1)/(\sqrt{1+16a}+1)$ gives $a=s/[4(1-s)^2]$ and $1/\sqrt\lambda=(1-s)/(2\pi\sqrt s)$. The [script](../scripts/check.py) lists the four weak orders of $O_2$ and the strong coefficients of $\log C$ in the variable $1/\sqrt\lambda$. The fourth strong coefficient is conditional on a curvature ansatz. The constant terms are $O_2(0)=1/35$ and $\log C(1)=0$, with the argument of $C$ here denoting $s$.

Let $L_0(s)$ and $L_1(1-s)$ be the two fourth-degree Taylor polynomials of $\log C$. Solve for $P_4,Q_5$ with $Q_5(0)=1$ by requiring

$$
P_4-Q_5 L_0=O(s^5),\qquad P_4-Q_5 L_1=O((1-s)^5).
$$

The ten conditions give a linear system in ten coefficients. The computed Bernstein coefficients of $Q_5$ are positive, so the fitted denominator stays positive on the real interval. Expanding $K(h(a))\exp(P_4/Q_5)$ to fifth order uses the fifth coefficient of the [dimension](../input/README.md). The OPE coefficient at this order is a prediction. The [frozen targets](../predictions/README.md) include tests in the reduced normalization.

## Extracting the physical coefficient

For $A_L=UV[a^L]\mathcal H$, $y=1-V$, $\ell=\log U$, form the leading lightcone difference

$$
D_L(\ell)=[U^0y^2]A_L-\frac13[U^0y^0]A_L .
$$

Let $\delta_J=(\Delta_J-J-2)/2$ and $p=3+\delta_0$. In the leading block the scalar coefficient of $y^2$ comes from $(1-y){}_2F_1(p,p;2p;y)$. Its two terms are the second hypergeometric coefficient and minus the first. The subtraction removes another third of the scalar. The spinning block begins at $y^2$ with unit coefficient, so

$$
D_L=[a^L]\left[O_2 e^{\delta_2\ell}
+O_0 e^{\delta_0\ell}
\left(\frac{p(p+1)^2}{4(2p+1)}-\frac p2-\frac13\right)\right].
$$

At $\ell=0$ the second term fixes the conversion between the graph answer and $O_2$. The recorded scalar contribution uses [the five-loop scalar calculation](https://arxiv.org/abs/1710.06419). Subtract the middle numerical column below from the graph column in each row.

| Period | Graph $D_5(0)$ | [OPE subtraction](../data/shift5_ope.tsv) | Physical $[a^5]O_2$ |
|---|---:|---:|---:|
| $\zeta(9)$ | 0 | 10080 | −10080 |
| $\zeta(3)\zeta(5)$ | −640 | $11520/7$ | $-16000/7$ |
| $\zeta(7)$ | $144046/9$ | $173400/7$ | $-552278/63$ |
| $\zeta(3)^2$ | $36778/27$ | $-20064/49$ | $2343850/1323$ |

For the last row, add the endpoints and the $1+4$ and $2+3$ regions for each regulator in the [weight-six table](../data/shift5_weight_six.tsv). In both sums the poles cancel and the single logarithm gives $860/9$. Its agreement with the subtraction checks the block conventions. These arithmetic checks start from reduced graph data. The upstream signed graph identities are outside the released computation.

The sum of the four physical contributions is approximately $-19228.89182759$. The residual $R$ lies in the rational span of $1,\zeta(3),\zeta(5)$ in the explicit reduction. Its size is unknown. We do not assume numerical independence of the periods.

## Withheld spin four

For $q=\zeta(3)\zeta(5)$, the signed graph calculation at two regulator choices gave $[q]D_5^{(4)}=-27776/25$, where $D_5^{(4)}=[U^0 y^4]A_5-[U^0y^0]A_5/5$ at zero log power. For $f_p={}_2F_1(p,p;2p;y)$ the $y^4$ coefficient of $(1-y)f_3$ vanishes and the $y^2$ coefficient of $(1-y)f_5$ is $35/22$. Dimension shifts carry lower weight. Undoing the subtraction gives

$$
[a^5 q]O_4=-\frac{27776}{25}-\frac{35}{22}\left(-\frac{16000}{7}\right)
+\frac15(-13824)=-\frac{65856}{275}.
$$

This agrees with $-48(1372/275)$ from the four-loop weight. It checks one period at one withheld spin.
