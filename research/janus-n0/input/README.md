# Inputs and provenance

**Scope.** This unit treats the interface with no preserved supercharges in planar $SU(N)$ $\mathcal N=4$ SYM at vanishing theta angle. The supersymmetric calculation uses a different projection. The integrated correlator from localization enters only in the candidate.

## Public inputs

| Input | Role |
| --- | --- |
| [Clark, Freedman, Karch and Schnabl, Eq. (6.3)](https://arxiv.org/pdf/hep-th/0407073#page=18) | The scalar change of variables produces an interface term at quadratic order in the jump. The cubic prescription and mass tuning used here are additional project choices. |
| [Drummond et al.](https://arxiv.org/abs/1303.6909) and [Eden et al., Sections 5–6](https://arxiv.org/abs/1201.5329) | The separated three-loop integrals and the signed four- and five-loop graph combinations. The Janus integration of these inputs is project work. |
| [He, Uhlemann and Vallarino, Eqs. (5.54)–(5.56)](https://arxiv.org/pdf/2609.09303#page=38) | Parametric classical one-point function and jump. |
| Alday and Hansen, Eq. (5.14), [v2](https://arxiv.org/pdf/2306.12786v2#page=17) and [v3](https://arxiv.org/pdf/2306.12786v3#page=17) | Planar string corrections to the ambient Mellin amplitude. Only the final polynomial at the displayed order changes between these versions. |
| [Caron-Huot, Coronado and Zahraee, Eq. (2.25a)](https://arxiv.org/pdf/2412.00249#page=9) and [Dorigoni, Green and Wen, Eqs. (5.26)–(5.27)](https://arxiv.org/pdf/2102.09537#page=30) | The planar localization integral and its strong series. |

## Project records and limits of reproducibility

The [three-loop table](../data/three-loop.csv), [five-loop summaries](../data/five-loop.csv) and [historical candidate](../predictions/README.md) transcribe the non-supersymmetric part of the 9 December 2026 record *The cubic jump coefficient of non-supersymmetric and supersymmetric Janus*. These are project calculations. They should be cited separately from the source papers for the ambient theory.

The [portable check](../scripts/check.py) uses rational arithmetic for the weights and 60 decimal digits for transcendental evaluations. It reads the CSV files relative to the script. The three-loop columns multiply $\pi^4,\zeta(3),\pi^2,1$. In the numerical file the count is per batch if `batches` is supplied and otherwise covers the run. The quoted errors are empirical. The Monte Carlo engine, individual histories and both sets of batch errors are absent from this release. The record supports verification of the arithmetic and of the input dependence, with no claim that these checks reproduce the large integrations.

[Back to the unit](../README.md)
