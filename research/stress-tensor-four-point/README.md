# The planar stress-tensor multiplet four-point function

How much of a correlator at separated points can we recover from finitely many terms of its weak and strong expansions? We study four dimension-two half-BPS primaries of the stress-tensor multiplet in planar $\mathcal N=4$ super Yang–Mills theory. The target is the dynamical function $\mathcal H(U,V;\lambda)$, with the free contribution removed. Throughout, $a=g^2=\lambda/(16\pi^2)$.

[Research note (PDF)](output/main-results.pdf) · [LaTeX](output/main-results.tex) · [Inputs and conventions](input/README.md) · [Revised formula](work/revised.md) · [Status](STATUS.md) · [Research task](ENTRY.md)

## Results and limits

| Test | Outcome |
|---|---|
| [Bessel approximation](work/model.md) | Five-loop predictions met the 0.5% target at six Euclidean points. The OPE already limits this finite approximation. |
| [Scalar exchange](work/attempts.md) | A seven-loop angular ratio changes from 3.97419 to 3.82124. The graph estimate is $3.81747\pm0.00293$. |
| [Leading twist](work/spin-two.md) | The five-loop spin-four coefficient of $\zeta(3)\zeta(5)$ agrees with a prediction based on lower spins. Two extensions beyond leading twist fail. |
| [Full spin-two test](predictions/README.md) | Four terms of the five-loop coefficient are known from the project reduction. Its remainder is undetermined. |

The same perturbative data enter several constructions. The [forecast record](predictions/README.md) specifies which data were available at each stage. An all-coupling solution remains open.

## Reproduce selected calculations

From this directory, use Python 3.10 or later. The [test script](scripts/check.py) requires mpmath. The [calculator](scripts/evaluate.py) also uses NumPy and SymPy. The commands use only the files in this directory. Use a Python environment with the versions in [requirements.txt](requirements.txt) or compatible packages.

```sh
python -B scripts/check.py
python -B scripts/evaluate.py --uv 0.1 0.9 --g 0.1 0.5
```

The first command reconstructs the forecast from the two endpoint expansions, checks exact arithmetic in the spin subtraction and compares graph batches with the dated predictions. The second evaluates the **original four-loop Bessel model** at general separated Euclidean points. At the two couplings it gives $-0.824725387945$ and $-3.19545502483$. The quadrature change is a diagnostic of the integral evaluation only. For $g<0.04$ the code uses sixteen weak orders of the model.

The later twist-two completion has separate predictions. This release includes the spin-two calculation for that model. It omits the full higher-spin evaluator, large graph systems and unfinished Monte Carlo runs. The supplied tables allow checks of the final reductions but cannot regenerate all the underlying integrals.

To build the research note, run `pdflatex main-results.tex` twice in `output/`.
