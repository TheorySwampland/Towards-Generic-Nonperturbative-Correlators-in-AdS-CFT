# Reading the coupling plots

[Home](../README.md) · [Plotting code](curves.py) · [Numerical tests](results.md)

![Endpoint expansions and three trial formulas](coupling.png)

Each horizontal axis shows the same positive coupling $\lambda$ on a logarithmic scale. Blue dashes are partial sums at weak coupling. Orange dots are partial sums at strong coupling. Green shows one example of a formula connecting the two limits. Where curves overlap, the dashes or dots are drawn last.

The windows below make the departures of the partial sums visible. Their edges carry **no estimate of validity**. The vertical scales differ between panels. None of the three green curves is an exact solution.

| Panel | Vertical axis | Weak curve | Strong curve |
|---|---|---|---|
| Left | Supersymmetric cubic response $f_3$ | Through $a^4$, $\lambda\leq 6$ | Through $\lambda^{-4}$, $\lambda\geq18$ |
| Middle | Non-supersymmetric cubic response $f_3$ | Through $a^3$, $\lambda\leq5.2$ | Through $\lambda^{-4}$, $\lambda\geq27$ |
| Right | Dynamical four-point function $\mathcal H(0.1,0.9;\lambda)$ | Through $a^4$, $\lambda\leq6$ | Through $\lambda^{-9/2}$, $\lambda\geq20$ |

Here $a=\lambda/(16\pi^2)$. Both Janus strong curves use [the corrected v3 input](../shared/README.md). The earlier trial curves retain their original parameters.

## Left panel · A two-point Padé model

With $u=(1+\lambda/\pi^2)^{-1/2}$, the model is

$$
\widehat f_3^{(1)}=\frac1{35}+u^3(1+u)^2\,\frac{P_5(u)}{Q_4(u)}.
$$

The [historical selection](../research/janus-n1/predictions/README.md) used the six-loop estimate to choose this form. Its coefficients match the weak data through three loops and the **old** strong data through $\lambda^{-4}$. With $Q_4(0)=1$, impose these conditions by expanding $Q_4(f_3-1/35)-u^3(1+u)^2P_5$ about both ends and setting the corresponding coefficients to zero. The [code](curves.py) uses the recorded decimal coefficients.

The model predicts $c_4\simeq-12161.89$, compared with the later analytic $-12158.10\ldots$. That difference is hard to see on this scale. It rules out an exact identification with this Padé form. The [graph continuation](../research/janus-n1/work/reconstruction.md) is a separate proposal.

## Middle panel · An early rational fit

This panel uses the earlier decimal fit from the Janus figure calculations, with $w=1-u$,

$$
\widehat f_3^{(0)}=\frac{1-u^3 P_6(w)/Q_3(w)}{21}
+0.09732341647\,w^4 u^9.
$$

The full decimal coefficients are in `historical0` in [curves.py](curves.py). The weak partial sum ends at three loops because the four-loop coefficient is still unknown. The fourth coefficient of this fit, approximately $-27025.63$, is a property of the curve. The maximum and minimum in the middle panel are unverified.

The later [Bessel proposal](../research/janus-n0/predictions/README.md) has an undetermined four-loop input. Its historical five-loop test is a relation between $c_4$ and $c_5$. Using the decimal fit as the missing measurement would obscure that dependence.

## Right panel · A five-loop prediction from four weak inputs

The [four-point calculator](../research/stress-tensor-four-point/work/model.md) evaluates the Bessel approximation $\mathcal H_{[4]}$ with the free piece removed. Both cross ratios are held fixed. A separate graph integration tests the next weak order. The [later spectral revisions](../research/stress-tensor-four-point/work/revised.md) address the short-distance behavior and have different tests.

## Numerical landmarks

These numbers identify the plotted models. They do not measure their accuracy.

| $\lambda$ | Padé model | Rational fit | Bessel model |
|---:|---:|---:|---:|
| 1 | 0.00543031 | 0.01081796 | −0.56086295 |
| 10 | 0.02222369 | 0.04073471 | −2.48937972 |
| 100 | 0.02830684 | 0.04683388 | −3.30939228 |

The [reproduction guide](../REPRODUCING.md) gives the plotting commands. The program compares three Padé values with the historical record, tests the fourth coefficient of the early rational fit, and checks two values of the Bessel model against the saved forecast. It also compares two numerical quadrature orders wherever the integral representation is used.
