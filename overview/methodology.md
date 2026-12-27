# From two expansions to a prediction

[Conventions](conventions.md) · [Results and limits](results.md) · [Open questions](open-problems.md)

For both Janus walls we ask for one function of the coupling. For the four-point problem we ask for a function of the coupling and two cross ratios. In all three cases we can calculate parts of the weak and strong expansions by different methods. How much do these data determine at finite coupling?

## Relation to earlier work

### Precision tests and exact information

In the [D3-brane example of AdS/CFT](https://arxiv.org/pdf/hep-th/9711200#page=4), large ’t Hooft coupling suppresses string corrections to supergravity. [Lee, Minwalla, Rangamani and Seiberg](https://arxiv.org/abs/hep-th/9806074) obtained the same normalized three-point coefficients for chiral primaries in free field theory and in the supergravity limit. [Baggio, de Boer and Papadodimas, section 5](https://arxiv.org/pdf/1203.1036#page=17) explain the non-renormalization of half-BPS three-point functions in four dimensions. Even when each external operator is protected, the four-point function can depend on the coupling through the exchange of unprotected operators.

[Supersymmetric localization](https://arxiv.org/abs/0712.2824) requires a compatible supercharge and observable. For the four-point function studied here it fixes particular integrals. The [quantum spectral curve](https://arxiv.org/abs/1305.1939) determines planar scaling dimensions using integrability. Reconstructing the four-point function also requires the strengths with which the exchanged operators couple to the external pair. The [spin-two test](../research/stress-tensor-four-point/work/spin-two.md) illustrates the distinction. We supplied the five-loop dimension and withheld the five-loop squared OPE coefficient.

### From a coupling jump to a four-point function

[He, Uhlemann and Vallarino, sections 5.1–5.2](https://arxiv.org/pdf/2609.09303#page=30) obtained exact linear responses for particular Janus interfaces with more supersymmetry and gave holographic one-point functions for the two walls studied here. We isolate the cubic response at fixed harmonic mean coupling. This lets us compare a specific coefficient in the supergravity predictions with a quantity accessible order by order in field theory.

For the supersymmetric wall we obtain [four analytic weak coefficients](../research/janus-n1/work/weak.md), and for the non-supersymmetric wall we obtain [three](../research/janus-n0/work/weak.md). At strong coupling we apply both wall kernels to the Mellin amplitude of [Alday and Hansen, v3, Eq. (5.14)](https://arxiv.org/pdf/2306.12786v3#page=17). The [version comparison](../shared/README.md) gives a concrete example of information the walls can resolve. The change in the eighth-order polynomial leaves both localization integrals invariant but shifts the two Janus coefficients in opposite directions. This statement assumes the specified wall projections and termwise integration of the strong expansion.

### From interpolation to a test at general positions

[Banerjee, Chowdhury, Thakur and Yang, sections 2 and 4](https://arxiv.org/pdf/1812.07331#page=5) matched weak and strong expansions to approximate twist-two anomalous dimensions as functions of coupling and spin. [Caron-Huot, Coronado and Zahraee, section 3.4](https://arxiv.org/pdf/2412.00249#page=23) combined dispersive sum rules, spectral information and localization to bound the four-point function at selected cross ratios and couplings.

Our [Bessel construction](../research/stress-tensor-four-point/work/model.md) matches functions of both cross ratios through four weak orders, including the [four-loop input of He and Jiang](https://arxiv.org/abs/2612.18437). It preserves crossing and two localization integrals. This gives an explicit estimate at general Euclidean positions, with a different purpose from a bound. We can expand it one order further and compare the entire fifth-order coefficient at a given point with [separate graph integrations](results.md). The six sampled positions passed the 0.5% target. Ratios between positions still resolve small discrepancies.

A more sensitive comparison asks how the correlator changes with angle. Including the leading scalar exchange reduced the relative discrepancy for [one seven-loop angular ratio](../research/stress-tensor-four-point/predictions/README.md#20-december-2026) from $4.105\%$ to $0.099\%$ against the same graph estimate. This measures the improvement over our original Bessel model for that ratio. It gives no uniform error estimate for the correlator. The [remaining tests](open-problems.md) include an independent determination of the full five-loop spin-two coefficient.

## Why matching both limits leaves an ambiguity

Even if the first $L$ weak terms and the strong expansion through $G^{-K}$ are known, the deformation

$$
\delta f(\lambda)=A\frac{\lambda^{L+1}}{(1+\lambda)^{L+1+m}},
\qquad 2m>K,
$$

preserves those data for any constant $A$. Indeed it starts at order $\lambda^{L+1}$ at small coupling and falls as $G^{-2m}$ at large coupling. This example illustrates the ambiguity of finite matching alone. Extra conditions on singularities, on the spectrum or on the allowed function space can disallow such a deformation.

The same issue arises with exact integrated data. The [common projection check](../shared/README.md) exhibits a polynomial invisible to two localization integrals that changes both Janus responses. The example concerns contact polynomials. Additional constraints on a physical amplitude can be stronger.

## What fixes the candidate in each case?

| Observable | Ingredients of the construction | Information that could distinguish alternatives |
|---|---|---|
| [Supersymmetric Janus](../research/janus-n1/README.md) | Signed planar integrals specify a formal series. A change of variable or a Borel mean supplies a continuation prescription under additional hypotheses. | Derive a tail estimate for the physical line and recover the strong benchmark from the same sum. |
| [Non-supersymmetric Janus](../research/janus-n0/README.md) | A Bessel integral supplies strong powers. A separate exponentially decaying term adjusts the weak coefficients. | Independently evaluate the four-loop integral and compare the resulting five-loop prediction with the graph estimate. Record the Mellin input version. |
| [Four-point function](../research/stress-tensor-four-point/README.md) | Match functions at weak coupling, impose crossing and two localization integrals, then improve the exchanged spectrum. | Withhold a higher loop, spin or angular moment. Test OPE limits separately from accuracy at fixed cross ratios. |

The graph sum and the finite ansätze have different logical status. Re-expanding a graph sum whose input is the entire sequence $c_L$ tests its algebra. It cannot predict one of those same coefficients independently. A finite ansatz can predict a withheld coefficient even when no theorem controls its error away from the two limits.

## How we record a test

1. Identify the candidate, operator normalization, parameter range and version of each input. Record any information already consulted, including nearby spins, earlier forecasts and external dimensions.
2. Give a number, formula or inequality for the withheld quantity and fix a criterion for agreement before evaluating it. If there was no prior tolerance, report the discrepancy directly.
3. Derive the comparison value from an independent calculation where possible. List common physical assumptions and shared numerical data. Quote sampling uncertainty separately from truncation or model error.
4. Preserve the original forecast. Put the comparison, corrections and any reformulation in a dated follow-up. A revised ansatz that used the comparison value needs a fresh test.

Historical records in this collection reconstruct the order of work from dated research files. A local date records when the calculation was documented. A public commit or archived version records when that material was made public.

## Why the failures matter

The early four-point Bessel approximation can give accurate values at sampled points while missing powers of the OPE logarithm. The distinction is measurable because a small pointwise error in a moderate range need not remain small in a singular limit. Conversely, a failure of a proposed higher-twist rule leaves a verified leading-twist coefficient intact. Each unit describes the scope of its exclusions and the remaining assumptions.

[Janus with supersymmetry](../research/janus-n1/predictions/README.md) · [Janus without supersymmetry](../research/janus-n0/predictions/README.md) · [Four-point forecasts](../research/stress-tensor-four-point/predictions/README.md)
