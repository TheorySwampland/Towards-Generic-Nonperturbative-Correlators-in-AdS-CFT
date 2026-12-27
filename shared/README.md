# Two Janus projections of one Mellin amplitude

[Derivation (PDF)](projections.pdf) · [LaTeX source](projections.tex) · [Exact check](check_mellin.py) · [Notation](../overview/conventions.md)

At order $\lambda^{-4}$ the planar stress-tensor four-point function supplies the same contact polynomial to two different interface calculations. The change from [Alday and Hansen v2, Eq. (5.14)](https://arxiv.org/pdf/2306.12786v2#page=17) to [v3, Eq. (5.14)](https://arxiv.org/pdf/2306.12786v3#page=17) illustrates which observables can detect a change of the input.

The polynomial $P_n$ multiplies $Z_n\lambda^{-n/2}$, with the zeta factor $Z_n$ listed separately. The entries are **rational prefactors**. The $J_1$ and $J_0$ columns use the smooth supersymmetric and mass-tuned non-supersymmetric prescriptions respectively. The last two columns use the localization convention of [Caron-Huot, Coronado and Zahraee, Eq. (2.24)](https://arxiv.org/pdf/2412.00249#page=8).

| $n$ | $Z_n$ | $J_1[P_n]$ | $J_0[P_n]$ | $I_2[P_n]$ | $I_4[P_n]$ |
|---|---|---:|---:|---:|---:|
| 3 | $\zeta(3)$ | $-216/1001$ | $-600/1001$ | $-3$ | $-384$ |
| 5 | $\zeta(5)$ | $-270/221$ | $-463950/46189$ | $45/4$ | $1152$ |
| 6 | $\zeta(3)^2$ | $414720/46189$ | $2073600/46189$ | $0$ | $576$ |
| 7 | $\zeta(7)$ | $-74657295/739024$ | $-14033694825/16997552$ | $4725/128$ | $3375$ |
| 8, v2 (historical) | $\zeta(3)\zeta(5)$ | $4023475200/7436429$ | $86685465600/7436429$ | $0$ | $4320$ |
| 8, v3 (current) | $\zeta(3)\zeta(5)$ | $55987200/62491$ | $8466508800/1062347$ | $0$ | $4320$ |

## Run the comparison

From the repository root, with Python 3.10 or later and no third-party dependencies, run

```sh
python -B shared/check_mellin.py
```

The script builds the polynomial moments using finite differences and rational arithmetic. It checks both Janus columns, both localization values at order eight, and the following direction in the common kernel of the localization functionals,

$$
P_\perp=\sigma_3-\frac23\sigma_2-\frac{416}{189},\qquad
(I_2,I_4,J_1,J_0)[P_\perp]
=\left(0,0,\frac{2208}{2263261},\frac{480}{119119}\right).
$$

This test concerns linear functionals on crossing-symmetric contact polynomials. It does not establish that an arbitrary multiple of this polynomial occurs in a physical amplitude. The Janus kernels, including the treatment of contact terms, enter as inputs. A separate [symbolic implementation](../research/janus-n1/checks/barnes.py) uses a three-variable polynomial expansion for the supersymmetric projection and the same Barnes integral identity.

## Consequences for the three projects

- [Supersymmetric wall](../research/janus-n1/README.md). The v3 coefficient is a strong-coupling benchmark for the proposed graph prescription. Reproducing it from that prescription still requires control of the physical continuation.
- [Non-supersymmetric wall](../research/janus-n0/README.md). The v3 projection changes the matching condition for the Bessel candidate. Keep the original prediction with the v2 input.
- [Four-point function](../research/stress-tensor-four-point/README.md). A reconstruction can agree with both integrated observables while missing information visible to a Janus wall. The comparison tests sensitivity to the polynomial input, without assuming an all-coupling solution.
