# The cubic response of the $\mathcal N=1$ Janus interface

[Research note (PDF)](output/main-results.pdf) · [LaTeX](output/main-results.tex) · [Status](STATUS.md) · [Research entry](ENTRY.md)

How does the improved Lagrangian one-point function change when the two bulk couplings differ? We study its first nonlinear response in planar $SU(N)$ $\mathcal N=4$ SYM. The three-dimensional interface preserves $\mathcal N=1$ supersymmetry and $SU(3)$ flavour symmetry.

At fixed harmonic mean $\lambda$ let $\lambda_\pm=\lambda/(1\mp\gamma)$. The normalized positive-side one-point function has the expansion

$$
C_+=\gamma+f_3(\lambda)\gamma^3+O(\gamma^4),\qquad
f_3(\lambda)\sim\sum_{L\ge1}c_L a^L,\quad a=\frac{\lambda}{16\pi^2}.
$$

We obtain $c_1=1$ and $f_3(\infty)=1/35$. These values refer to different limits of the same response. **Its determination for general positive coupling remains open.**

| Question | Current answer |
|---|---|
| What does the interface measure? | [A line integral of the ambient four-point function](work/contact.md), including a finite contact in the sharp-wall limit. |
| How much is known at small coupling? | [Four analytic coefficients](work/weak.md), [an integer certificate for the five-loop integrand](work/graphs.md) and a comparison of graph coefficients through nine loops. |
| Can the two localization integrals fix the answer? | [The two versions of a string correction](work/strong.md) give equal localization integrals and different Janus responses. |
| Can the graph series be continued? | [Two prescriptions](work/reconstruction.md) agree order by order. Their application to the physical interface requires further control. |
| What has been tested? | [Forecasts and data already seen](predictions/README.md) · [Failed tests and their scope](work/failed-attempts.md) |

## Reproduce selected results

From this directory run the following commands with Python 3.10 or later. The first requires SymPy (tested with 1.13.3). The second uses only the standard library. Both run offline.

~~~sh
python -B checks/verify.py
python -B checks/positivity.py
~~~

Look for $c_4=-12158.101219320\ldots$, the change $114739200/323323$ in the rational multiplier of the eighth string order, and the exact cancellation of 391 orbit coefficients. [Input provenance](input/README.md) specifies where each check starts and which computations are absent.
