# Inputs and reproducibility

| Input | Origin | Check included |
|---|---|---|
| Interface and normalization | [Interface action](https://arxiv.org/pdf/hep-th/0603013#page=26), [localization and supergravity](https://arxiv.org/pdf/2609.09303#page=30), [mixed Ward identity](https://arxiv.org/pdf/2003.08412#page=36) | [Derivation of the projection](../work/contact.md) and the one-loop normalization. |
| [Four-loop table](../data/phi4.json) | The reduced second logarithmic derivative computed by the project. The saved graph and Euclidean tables agree byte for byte. | [Endpoint recurrence](../checks/endpoint.py) checks its leading logarithms against Konishi data. See the [file format](../work/weak.md). |
| Two integrated four-loop reductions | Analytic finite parts and the diagonal integral given in [Weak coupling](../work/weak.md) | [Verifier](../checks/verify.py) reruns the endpoint and the final reduction of both answers. It takes the definite integrals as inputs. |
| [Five-loop integer witness](../data/nine_wedge.txt) | Project certificate for the seven numerator orbits of [Eden et al., §6](https://arxiv.org/pdf/1201.5329#page=42) | [Exact verifier](../checks/positivity.py) checks all 390 squares without an optimizer. |
| Higher-loop orbit counts | Local solution of the [cusp equations](https://arxiv.org/pdf/2410.09859#page=10), compared to [published ancillary data](https://arxiv.org/abs/2503.15593) | [Counts and scope](../work/graphs.md). The full search is outside this snapshot. |
| [Historical sampling summaries](../data/six-loop.csv) | Rounded production aggregates, including errors by integration class | The verifier recomputes the weighted mean and propagated error. The original sampling streams and some earlier scripts are unavailable. |
| Mellin inputs | [Alday and Hansen v3, Eq. (5.14)](https://arxiv.org/pdf/2306.12786v3#page=17), and v2 solely for comparison | [Barnes reduction](../checks/barnes.py) evaluates three functionals on the polynomials. The verifier also checks the conditional order-nine substitution. |

The computational boundary matters. In particular the projection code does not regenerate the worldsheet amplitude. The graph certificate proves positivity at separated points and gives no estimate of the full five-loop coefficient. The recorded integration errors describe sampling uncertainty, without a bound on systematic errors.
