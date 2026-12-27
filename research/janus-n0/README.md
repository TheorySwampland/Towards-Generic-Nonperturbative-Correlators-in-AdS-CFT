# Non-supersymmetric Janus · cubic response

**Problem 13.** How does the one-point function of the improved Lagrangian change at third order in a jump of the gauge coupling? The bulk theory is planar $\mathcal N=4$ super Yang–Mills. The $SO(6)$-invariant interface preserves no supersymmetry. In the notation of this unit the positive-side normalized response is $f_3(\lambda)=[\gamma^3]C_+$. We use the same harmonic mean and one-point normalization as for the [supersymmetric interface](../janus-n1/README.md). The wall interactions and the contact prescription differ.

[Research note (PDF)](output/main-results.pdf) · [LaTeX](output/main-results.tex) · [Status](STATUS.md) · [Research entry](ENTRY.md)

| Question | Evidence |
| --- | --- |
| What do the weak data fix? | The [weak expansion](work/weak.md) starts at $2a$, with $a=\lambda/(16\pi^2)$. The project has analytic values through three loops. The four-loop integral remains unevaluated. |
| How large is the fifth coefficient? | The [numerical record](work/five-loop.md) gives $c_5\simeq(5.2\pm0.2)\times10^5$ with empirical errors. The individual contour runs allow a separate arithmetic check. |
| Which strong input enters? | The classical answer is $1/21$. With the project projection the corrected Mellin polynomial changes the [order $\lambda^{-4}$ term](work/strong.md). |
| Did the extrapolation work? | The [historical Bessel candidate](predictions/README.md) needs an anomalously large negative $c_4$ to match the numerical $c_5$. Its strong input has since changed. The all-coupling function remains open. |

## Reproduce the small checks

Run from the repository root with Python 3.10 or later and `mpmath` (tested with 1.3.0).

```sh
python -B research/janus-n0/scripts/check.py
```

The script sums the three-loop family weights, recombines the printed contour rows, expands the Bessel integral at weak coupling and tests the historical interpolation. It also checks the change required in $Q(8)$. It exits with a nonzero status on failure. The [input register](input/README.md) records the distinction between rechecking these operations and regenerating the underlying integrals.

The [shared Mellin calculation](../../shared/check_mellin.py) checks the projections. To compile the short note, run `pdflatex main-results.tex` twice in `output/`.
