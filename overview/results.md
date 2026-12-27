# What survived the tests?

[Home](../README.md) · [Methods](methodology.md) · [Open questions](open-problems.md)

## Two interfaces and one four-point function

At cubic order in the jump, each interface probes an integral of the ambient stress-tensor multiplet four-point function. The supersymmetric wall gives a line integral. The non-supersymmetric wall also probes a transverse derivative and requires an endpoint prescription. The common [Mellin calculation](../shared/projections.pdf) exhibits a change in the four-point amplitude that both walls detect, even though two integrated localization observables stay fixed.

| Quantity | Supersymmetric wall | Non-supersymmetric wall |
|---|---|---|
| First weak term | $a$ | $2a$ |
| Analytic weak coefficients | [One through four loops](../research/janus-n1/work/weak.md) | [One through three loops](../research/janus-n0/work/weak.md) |
| Higher-loop evidence | [Five-loop positivity and symbolic integrands](../research/janus-n1/work/graphs.md), [six-loop numerical record](../research/janus-n1/predictions/README.md) | [Five-loop numerical record](../research/janus-n0/work/five-loop.md) |
| Classical strong limit | $1/35$ | $1/21$ |
| Main limitation | [Physical continuation and error control](../research/janus-n1/work/reconstruction.md) | [Independent four-loop integral and revised matching](../research/janus-n0/predictions/README.md) |

## A test of the four-point function

The original Bessel approximation predicts the full number $h_5=[(-16a)^5]\mathcal H$ at six Euclidean positions. Its target was 0.5% relative accuracy. Two production runs used different graph groupings and sampling distributions. They share a graph source and a reduction. All twelve central values are within 0.09% of the predictions. This is a comparison of means at the sampled positions.

![Deviations of five-loop graph integrals and their normalized ratios from the Bessel prediction](five-loop.png)

The left panel shows $100(M_i/F_i-1)$, with $M_i$ the graph estimate and $F_i$ the frozen prediction. The right shows $100[(M_i/M_0)/(F_i/F_0)-1]$ with position 0 at $(1,1)$. The dashed lines on the right repeat the scale for comparison. Only the left panel has the stated pointwise target.

All positions in a batch share draws. For the ratio we propagate the covariance using

$$
\frac{\operatorname{Var}(M_i/M_0)}{(M_i/M_0)^2}
\simeq \frac{C_{ii}}{M_i^2}+\frac{C_{00}}{M_0^2}
-\frac{2C_{i0}}{M_i M_0}.
$$

Here $C$ is the sum of the within-batch covariance matrices divided by the square of the number of equally weighted independent batches. The bars display one estimated sampling standard error. They exclude systematic effects and uncertainty from the choice of model. The covariance cancellation makes some shape differences visible. At $(0.5,0.5)$ the normalized discrepancy is $-0.02363\%\pm0.00455\%$ in grouping 0 and $-0.01747\%\pm0.00940\%$ in grouping 4.

[Forecast](../research/stress-tensor-four-point/predictions/2026-12-20-1739-bessel.tsv) · [Grouping 0](../research/stress-tensor-four-point/data/mc50.tsv) · [Grouping 4](../research/stress-tensor-four-point/data/mc54.tsv) · [Plot and statistics](five_loop.py)

## Failed proposals and partial successes

| Claim under test | Outcome | What remains possible |
|---|---|---|
| Two early Padé models for supersymmetric Janus | [Six-loop discrepancies](../research/janus-n1/predictions/README.md) exceed ten estimated sampling errors. Later selected variants miss the analytic four-loop answer. | Other rational approximations can still be useful. |
| A positive measure jointly in coupling and spatial variables | A [variance inequality](../research/janus-n1/work/failed-attempts.md) fails. | The integrated coupling problem has weaker requirements. |
| Bessel matching for the non-supersymmetric wall | [The historical proposal](../research/janus-n0/predictions/README.md) uses a superseded strong coefficient. The old five-loop comparison needs an unusually large four-loop input. | The four-loop integral is open. A revised proposal would need its own tests. |
| One finite Bessel approximation captures the full operator product expansion | [Missing higher logarithms](../research/stress-tensor-four-point/work/attempts.md) obstruct an exact formula. | Small errors at fixed separated points remain compatible with this obstruction. |
| An exchange correction predicts an angular ratio | The [seven-loop comparison](../research/stress-tensor-four-point/predictions/README.md) met the preassigned 0.5% target. | The follow-up precision and eight-loop tests remain incomplete. |
| A five-loop relation extends across twists | [Spin four agrees](../research/stress-tensor-four-point/work/spin-two.md) for one product of zeta values at leading twist. Two higher-twist extensions fail. | The general leading-twist rule is unproved. |

The primary [spin-two comparison](../research/stress-tensor-four-point/predictions/README.md) remains open. The four known terms leave a remainder involving $1,\zeta(3),\zeta(5)$. No size estimate for that remainder follows from the partial sum.
