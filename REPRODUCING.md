# Reproducing the calculations

[Overview](README.md) · [What the tests establish](overview/results.md) · [Assumptions](overview/conventions.md)

The checks use files in this repository. They run offline once the Python packages are installed. Use ordinary Python with assertions enabled. No GPU or computer algebra system other than the listed Python packages is required for the bundled checks.

## Start with one exact comparison

From the repository root with Python 3.10 or later, run

```sh
python -B shared/check_mellin.py
```

This uses only the standard library. The corrected row should give $55987200/62491$ for the corrected supersymmetric coefficient and $8466508800/1062347$ for the corrected non-supersymmetric coefficient. Both versions give $(0,4320)$ in the two localization columns. See [definitions and the table](shared/README.md).

## Run the complete set of short checks

Use a fresh environment. On Windows, for example, run the following commands in PowerShell from the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -B verify.py
```

On Linux or macOS, use `python3 -m venv .venv` and substitute `.venv/bin/python` for the virtual environment executable. The [package versions](requirements.txt) were exercised with Python 3.10. The commands below assume `python` refers to the prepared environment.

[verify.py](verify.py) runs one process at a time. It stops at the first failed check. A successful run ends with “All bundled checks completed.” The checks cover the following parts of the calculation.

| Script | What is recalculated | What is taken as input |
|---|---|---|
| [Shared projection](shared/check_mellin.py) | Rational moments and a polynomial invisible to both localization integrals | Mellin polynomials and wall kernels |
| [Supersymmetric response](research/janus-n1/checks/verify.py) | Endpoint recurrence, four-loop reductions, Barnes projection and six-loop aggregate | Reduced four-loop integrals and historical summaries |
| [Positivity](research/janus-n1/checks/positivity.py) | Cancellation in 391 orbits from 390 squares | Integer certificate and graph seeds |
| [Non-supersymmetric response](research/janus-n0/scripts/check.py) | Lower-order sums, Bessel prediction and printed contour statistics | Graph reductions and the available error columns |
| [Four-point tests](research/stress-tensor-four-point/scripts/check.py) | Spin-two forecast, four known contributions, spin-four conversion and numerical comparisons | Reduced graph values, spectral inputs and integration batches |
| [Angular comparison](overview/five_loop.py) | Pointwise and normalized discrepancies with covariance propagation | Same forecast and batches as the preceding check |

The non-supersymmetric contour check prints a **different** historical mean as well as the value obtained from the surviving columns. See the [comparison and missing error data](research/janus-n0/work/five-loop.md). A successful run means that the documented operations agree with the bundled records. It does not establish the physical identification of a candidate or regenerate the large integration campaigns.

## Evaluate an example

```sh
python -B research/stress-tensor-four-point/scripts/evaluate.py --uv 0.1 0.9 --g 0.1 0.5
```

Here $g=\sqrt{\lambda}/(4\pi)$. Expect approximately $-0.82472539$ and $-3.19545502$ respectively for the **original four-loop Bessel model**. The change under quadrature refinement concerns numerical integration only. See [the model](research/stress-tensor-four-point/work/model.md) for its input data, and [later revisions](research/stress-tensor-four-point/work/attempts.md) for its limitations.

## Rebuild figures and short reports

With `pdflatex`, TikZ, Latin Modern fonts and Poppler's `pdftoppm` on the executable path, these commands replace the two PNGs with freshly rendered plots.

```sh
python -B overview/curves.py
python -B overview/five_loop.py --plot
```

To build any note, change into its source directory and run `pdflatex -no-shell-escape -halt-on-error main-results.tex` twice. For the shared note substitute `projections.tex`. The reports were built with TeX Live 2024.

| Research note | Source | PDF |
|---|---|---|
| Supersymmetric Janus | [TeX](research/janus-n1/output/main-results.tex) | [PDF](research/janus-n1/output/main-results.pdf) |
| Non-supersymmetric Janus | [TeX](research/janus-n0/output/main-results.tex) | [PDF](research/janus-n0/output/main-results.pdf) |
| Four-point function | [TeX](research/stress-tensor-four-point/output/main-results.tex) | [PDF](research/stress-tensor-four-point/output/main-results.pdf) |
| Two Janus projections | [TeX](shared/projections.tex) | [PDF](shared/projections.pdf) |

The input registers for [supersymmetric Janus](research/janus-n1/input/README.md), [non-supersymmetric Janus](research/janus-n0/input/README.md) and [four points](research/stress-tensor-four-point/input/README.md) describe data provenance and missing stages. Full production samplers, unrecovered intermediate files, the entire higher-spin evaluator and large sparse reductions are outside this snapshot.
