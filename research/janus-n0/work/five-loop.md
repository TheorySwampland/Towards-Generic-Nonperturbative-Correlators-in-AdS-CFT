# Five loops · separate analytic and numerical checks

All coefficients here multiply $a^5$ with $a=\lambda/(16\pi^2)$. The full graph sum and the partial ladder results use the [same normalization](weak.md).

## A tractable contribution

For a scalar ladder $\Phi_5$ take the three orientations with unit weight in the combination
$$
uvG=-\left[\Phi_5(z)+\Phi_5(1-z)+v^{-1}\Phi_5\left(\frac{z}{z-1}\right)\right].
$$
Using $x=t/(1-t)$ in the third orientation and joining the first two at $t=1/2$ gives signed Euler sums $D_\sigma(r,s)=\sum_{m>n\ge1}\sigma^m/(m^r n^s)$. The recorded reduction of the contact-corrected moment is
$$
\begin{aligned}
12\pi^2J_5={}&\tfrac{1545}{8}\zeta_2+\tfrac{915}{4}\zeta_4-945\zeta_6
 +12240\zeta_8-\tfrac{32193}{16}\zeta_9+147312\zeta_{10}\\
 &+\sum_{r=2}^6 b_r[D_{-1}(r,9-r)-D_{+1}(r,9-r)],\\
(b_2,\ldots,b_6)={}&(224,448,576,512,256).
\end{aligned}
$$
The project obtained
$$
J_5=\frac{124\pi^8}{945}+\frac{34\pi^6}{315}-\frac{\pi^4}{12}
+\frac{61\pi^2}{288}+\frac{515}{192}
-\frac89\pi^2\zeta_5-\frac{28}{3}\zeta_7.
$$
The same normalization at three loops gives $6J_3=24\pi^4/5+3\pi^2+1/2-8\zeta_3$, the first [family in the lower-order table](../data/three-loop.csv).

| Contribution | Multiplicity | Moment per unit |
| --- | ---: | ---: |
| Five-loop ladder | 70 | 1326.97201033 |
| One-loop times four-loop ladders | 20 | 2814.18112092 |
| Two-loop times three-loop ladders | 12 | 4010.31964792 |

The counts of external subsets in graphs 2, 3 and 6 of [Eden et al.](https://arxiv.org/abs/1201.5329) are $(15,17,21)$, $(4,5,7)$ and $(2,3,7)$ for the respective rows. For example, $8(15/4+17/4+21/28)=70$ with $8=4!/3$ after accounting for the three orientations. The subtotal $197295.50$ gives no bound on the remaining classes. The separately recorded Konishi block contribution, $437380.77$, belongs to a different decomposition of the same correlator. Adding it to the ladder subtotal would double count.

## Full signed sum

The numerical integrations used $z=4w/(1+w)^2$, $w=r+ib$, $R=3-2\sqrt2$ and $K(r,b)=G_5(z,\bar z)/|1+w|^{16}$. After transferring the radial derivative to the measure, the project formula is
$$
12\pi^2c_5=\operatorname{FP}\int_0^R
  [p(r)K(r,0)+q(r)r^2\partial_{b^2}K(r,0)]\,dr+B(R)K(R,0),
$$
where $s=r^2$ and
$$
\begin{aligned}
p(r)&=16(1-s)(1-159s+1704s^2-3934s^3+3153s^4+237s^5+22s^6),\\
q(r)&=48(1-s)^3(1+14s+s^2)^2,\\
B(r)&=48s(r-2)(1-s)^2(1+14s+s^2)^2 .
\end{aligned}
$$
The integrand has a leading $r^{-2}$ times a polynomial in $\log(16r^2)$. Reflection removes the $r^{-1}$ term. The finite change of variable already includes $E_5$ from the folded prescription. Adding it again would double count it. The upper boundary remains essential.

Both calculations used all seven graphs. For an even residual function $\phi$ the real method replaces a singular gap by
$$
\operatorname{FP}\int_0^1\frac{\phi(x)}{x^2}dx
=\int_0^1\frac{\phi(x)-\phi(0)}{x^2}dx-\phi(0).
$$
The contour method instead evaluates the finite part below $h$ by integrating $-\phi(x)/(2x^2)$ on the upper semicircle from $h$ to $-h$ where the residual is analytic. The two methods share the graph data and physical kernel.

## Numerical audit

The [run summaries](../data/five-loop.csv) give $517030\pm15354$ from 90 independent blocks of 10,000 real-subtraction samples with no lower radial cutoff. The bulk and boundary contributions were 485123 and 31907. The within-block error estimate was 14655. The two halves gave 534968 and 499093. A different sampler gave $579913\pm25754$, about 2.1 combined empirical standard errors above the primary value.

The three contour runs used 215,863,296 histories. Their printed errors give **$557769\pm41612$** by inverse-variance weighting. The earlier record reports **$556564\pm41985$**, using the larger of two error estimates per run. The printed table does not supply both columns. The [check](../scripts/check.py) can reproduce only the first combination. These two summaries use the same samples.

For comparison the lower-order contour runs gave $2.001\pm0.011$, $-53.47\pm1.17$ and $1238\pm14$ at one, two and three loops. The working estimate $c_5=(5.2\pm0.2)\,10^5$ rounds the primary real result and its empirical error. A finite second moment has not been established. The uncertainty is insufficient for identifying an exact combination of periods.

[Back to the unit](../README.md)
