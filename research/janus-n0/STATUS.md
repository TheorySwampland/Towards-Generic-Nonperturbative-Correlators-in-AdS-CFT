# Evidence and open calculations

The original record dates from **9 December 2026**. The comparison with the corrected amplitude was made later. These dates describe the research history and carry no claim about a public release date.

| Item | Status | What the check establishes |
| --- | --- | --- |
| Three-loop weak expansion | Analytic project result | [Family coefficients](data/three-loop.csv) sum to the reported $c_3$ exactly. The separate integrations are inputs to the check. |
| $c_4$ | Open | The [folded integral](work/weak.md) specifies the coefficient. No numerical value has been adopted. |
| $c_5$ | Numerical evidence | The full real-subtraction result is $517030\pm15354$. The [contour comparison](work/five-loop.md) records a discrepancy in the aggregation of the errors. |
| Classical supergravity | Published input, expanded here | The cubic term follows by series inversion. |
| Five string corrections | Conditional on the Janus functional | [Exact rational projection](work/strong.md) with the corrected Mellin amplitude. Rechecking the polynomial algebra leaves the field-theory derivation of the functional as a separate issue. |
| Bessel ansatz | Superseded input, incomplete test | The original formula fails the updated strong constraint at order $\lambda^{-4}$ if the projection is retained. The older weak test also requires a very large $c_4$. |
| All-coupling response | Open | Endpoint matching alone leaves freedom at intermediate coupling. |

## What failed, and what survives?

The old $Q(8)$ cannot reproduce the corrected strong coefficient. This excludes that specific choice under the stated projection. A revised fit must also change the polynomial used for weak matching. The need for that change leaves the broader Bessel construction undecided.

A separate threat to a smooth interpolant comes from the endpoint of the Konishi contribution. Its leading density behaves as $(6\Delta_{\mathcal K}-20)t^{\Delta_{\mathcal K}-4}$ times an OPE weight. At $\Delta_{\mathcal K}=3$ the integral develops a logarithm if the weight is nonzero. Whether the full regulated observable retains this singularity is unresolved. An isolated block cannot settle that question.

[Research entry](ENTRY.md) · [Versioned comparison](predictions/README.md) · [Overview](README.md)
