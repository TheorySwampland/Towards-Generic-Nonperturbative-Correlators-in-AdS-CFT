# Dated forecasts and subsequent tests

Dates below are the original working records in UTC. This public account was prepared later. A local date by itself does not establish a public priority date. “Withheld” identifies data excluded from a fit, irrespective of whether a result was already in the literature. Retain forecasts and later measurements separately.

## 20 December 2026

**17:39 · Four weak orders and the Bessel basis.** The [original table](2026-12-20-1739-bessel.tsv) specifies the six full five-loop coefficients $h_5$, including constants and lower logarithms. The primary target at each point was 0.5% relative accuracy. Orders six and seven were additional forecasts with no such guarantee. The lower-order checks already gave maximum deviations of 0.435% and 0.267% at orders three and four. The finite-coupling intervals at $(0.1,0.9)$ had been seen.

Two graph computations subsequently gave the following checks. We quote standard errors of the batch averages. The [test script](../scripts/check.py) computes them from the batch covariance matrices. The two sets share the same graph representation.

| $(U,V)$ | Predicted $h_5$ | Series 50 | Series 54 |
|---|---:|---:|---:|
| $(1,1)$ | 0.428206 | 0.428394 ± 0.000129 | 0.428196 ± 0.000222 |
| $(0.52,0.72)$ | 1.618181 | 1.618669 ± 0.000490 | 1.617980 ± 0.000884 |
| $(0.5,1.3)$ | 0.790804 | 0.790965 ± 0.000245 | 0.790660 ± 0.000478 |
| $(0.1,0.9)$ | 12.68275 | 12.68871 ± 0.00938 | 12.67169 ± 0.03400 |
| $(0.25,0.25)$ | 19.94585 | 19.94335 ± 0.00695 | 19.93884 ± 0.01400 |
| $(0.5,0.5)$ | 2.810926 | 2.811494 ± 0.000857 | 2.810371 ± 0.00156 |

All central values fall in the window. Some individual error bars, notably in series 54, limit the precision of that conclusion. An angular test can resolve discrepancies even where the pointwise target is met.

**20:49 · Scalar exchange.** For $P=(\sqrt U+\sqrt V)^2$, $q=1-1/P$ and $c=(\sqrt U-\sqrt V)^2/P$, write $H_{j,nm}=[q^nc^m]P^4 h_j/16$. The [forecast](2026-12-20-exchange7.tsv) was fixed before pilots for the seventh-order angular integration. Earlier positions through seven loops, derivatives through six loops and one seven-loop midpoint control were known. The primary target on $H_{7,41}/H_{7,40}$ was 0.5%.

| Model | Forecast | Deviation from graph estimate |
|---|---:|---:|
| Original Bessel | 3.97418826 | $+4.10523\%\pm0.07983\%$ |
| Scalar exchange | 3.82124309 | $+0.09878\%\pm0.07676\%$ |

The [angular calculation](../data/angle7_results.tsv) gave $3.817472\pm0.002927$. The ratio uncertainty uses correlated data. It cannot be reconstructed from the marginal standard errors alone. The scalar model passed. Of 19 additional entries with a 1% window, 12 passed, seven were inconclusive and none failed at the stated three-standard-error margin.

## 21 December 2026

**00:07 · Spin two.** The [two-endpoint construction](../work/spin-two.md) uses the physical OPE weight through four loops, a fifth-order dimension input and conditional strong data. The Konishi data and higher logarithms involving spin two were known. The fifth-order spin-two weight was withheld.

| Quantity | Prediction | Tolerance |
|---|---:|---:|
| $[a^5]O_2$ | −65633.97434169004 | 0.1% relative, primary |
| $[a^5]\log C$ | 27136.89422149428 | 5% relative |
| $[a^5]C$ | 77673.64257144987 | 5% relative |
| $[s^5]\log C$ | −0.1681812943573783 | 0.05 absolute |

Each row tests the same unknown in different variables. The degrees $(3,6)$ and $(5,4)$ gave −65634.08089 and −65494.35732. Omitting the conditional fourth strong term gave −65630.49221 with degrees $(3,5)$. These are sensitivity checks. Keep the original $(4,5)$ model for the primary decision.

**00:46 · Measurement protocol.** In radial variables $r=\rho\bar\rho$, $\xi=\rho+\bar\rho$ let $Z=(1+\xi+r)^2$, $U=16r/Z$ and $V=(1-\xi+r)^2/Z$. Select the constant and $\xi^2$ coefficients $P(r),Q(r)$ of $UV[a^5]\mathcal H/Z$. The leading response to the spin-two weight in $Q$ is 16. An extrapolation after subtracting known terms assumes a bound on the residual series in $r^j\log^k(16r)$, $j\ge1$, $0\le k\le5$. The assumed bound is $70000(j+1)^{5/2}2^{\max(0,j-30)}b_k$ with $b_P=(12,7,1.1,0.15,0.012,0.001)$ and $b_Q=(6,3,0.6,0.09,0.008,0.0006)$. The conditional bias allowance is about 12.6. Report a doubled-allowance comparison as well. Use 256 independent batches, exclude pilots, take the larger of covariance and batch-scatter errors, and require the interval including bias and three standard errors to fit inside the window. Use the comparison value in the relative denominator. A disjoint interval fails. Partial overlap is inconclusive.

**03:46 · Twist-two completion.** The eighth-order prediction is $h_8(1/4,1/4)/h_8(1,1)=50.83224976737$ with a 0.5% relative window. Use three standard errors with the covariance of both positions. Earlier angular measurements and spectral intervals informed model selection. The eight-loop integration was already underway, but production estimates had not been inspected.

**04:00 · Direct radial test.** Apply the [nine rows](../input/ope5_weights.txt) to the 20 values of $P$ followed by 20 values of $Q$ at the [fixed radii](../input/radial5_nodes.txt), dividing each row by 16 times its sum on the $Q$ columns. The [prediction for the second row](2026-12-21-direct5.tsv) is −490882.4058112615. Use an absolute tolerance of 65.63397434169 with an evaluation allowance of 0.1 and three standard errors. No radial tail assumption enters here. This test shares batches with the spin-two test. Both remain open.

**08:27 · Mixed product.** After seeing the scalar and spin-two five-loop coefficients, the conjecture was $[a^5\zeta(3)\zeta(5)]O_J=-48[a^4\zeta(3)^2]O_J$ on the leading trajectory. The 08:30 exposure record counts all four-loop spins through 64 as seen. Spin four at five loops was withheld. The [block conversion](../work/spin-two.md) confirms its predicted value $-65856/275$. The [extensions beyond leading twist](../work/attempts.md) failed. The spin-six prediction $-48(1158242/2627625)$ remains a distinct test.
