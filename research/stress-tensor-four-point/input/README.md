# Inputs, conventions and provenance

At fixed 't Hooft coupling $\lambda$ we take the planar limit of $SU(N)$ $\mathcal N=4$ SYM. For separated Euclidean points set $U=|z|^2$, $V=|1-z|^2$. The symbol $\mathcal H$ denotes the dynamical coefficient of the superconformal prefactor, following [Caron-Huot, Coronado and Zahraee, §§2.1–2.3](https://arxiv.org/pdf/2412.00249v1#page=5). For the weak expansion we use

$$
a=g^2=\frac{\lambda}{16\pi^2},\qquad v=16a,\qquad
h_j=[(-v)^j]\big(\mathcal H-\mathcal H_{\rm sg}\big).
$$

Thus $h_0=-\mathcal H_{\rm sg}$ and $h_j=[a^j]\mathcal H/(-16)^j$ for positive $j$. The variables $v$ and $V$ refer to the coupling and a cross ratio, respectively.

## Input to the angular model

- The [radial table](../data/radial.json) is an export of the project expansion of supergravity and the four weak functions. It incorporates the [three-loop functions](https://arxiv.org/abs/2607.11645) and [four-loop result](https://arxiv.org/abs/2612.18437). The four-loop input includes the elliptic contribution. We have checked the assembly against projections and lower orders. A fresh integration of all the four-loop graphs is outside this check.
- [Weak evaluation](../scripts/weak.py) folds the point by crossing, uses $p=z/(1+\sqrt{1-z})^2$ in that frame, and sums powers of $p,\bar p$ through total degree 64. In each table the rows give loop order, logarithm power, even total degree and rational coefficients up to reflection. The tags denote $1,\zeta(3),\zeta(5),\zeta(3)^2,\zeta(7)$. The two-loop box square is restored separately. The table is truncated even when the reference functions are exact.
- The localization constraints use [Caron-Huot, Coronado and Zahraee, Eq. (2.25)](https://arxiv.org/pdf/2412.00249v1#page=9). The strong polynomials through $\lambda^{-4}$ use [Alday and Hansen, v3, Eq. (5.14)](https://arxiv.org/pdf/2306.12786v3#page=17). At $\lambda^{-9/2}$ the [polynomial reconstruction](../scripts/strong.py) combines the flat and curvature data, including [Alday, Eq. (3.28)](https://arxiv.org/pdf/2612.28047#page=12), then solves for the two lowest powers using localization. This entire row is input.

## Data used to test the models

[Five-loop graph integrations, series 50](../data/mc50.tsv) and [series 54](../data/mc54.tsv) summarize 16 and 6 batches, respectively. The graph representation uses the [planar integrands](https://arxiv.org/abs/2503.15593). These runs share a Schwinger reduction and graph data. They differ in grouping, sampling weights and random streams. Columns `h0` through `h5` label the six **positions** of the [forecast table](../predictions/2026-12-20-1739-bessel.tsv) in order. The `cov` columns are the lower triangle of each batch's covariance matrix. The standard error in the check uses the sum of those matrices divided by the squared batch count.

For the spin-two forecast the independent dimension input comes from the [QSC perturbative data](https://github.com/julius-julius/qsc/blob/main/local%20operators%20N4%20SYM/data/perturbative/perturbative_data_Delta04_b10_b22_f11_f21_f31_f41_a12_a20_sol1.mx), Git blob `b0a2b560dc03bb673350d0742fbe8792cb6efdfd`. The [check](../scripts/check.py) uses the numerical fifth-order coefficient of the dimension. It uses the project's exact lower-order dimension and OPE rows. The fourth strong term of the logarithm is conditional on the project’s curvature calculation. The graph comparison uses [two regulator sums](../data/shift5_weight_six.tsv) and a [separate OPE subtraction](../data/shift5_ope.tsv). Digits in the period column are the odd zeta arguments, with `1` for the rational part. All numerical coefficients refer to the normalization just specified.
