# Towards Generic Nonperturbative Correlators in AdS/CFT

Can we predict how a correlation function behaves between weak and strong coupling if we know its expansion at both ends?

## Introduction

One of the main challenges in testing AdS/CFT is that the two descriptions are simplest in opposite limits. In planar $\mathcal N=4$ super Yang–Mills theory, we can compute Feynman diagrams at weak coupling. At strong coupling, we can use the dual string theory to compute corrections to supergravity.

Some early precision tests compared [protected three-point functions](https://arxiv.org/abs/hep-th/9806074), whose values are independent of the coupling. For unprotected correlators, the coupling dependence itself is what we would like to determine. All existing methods require additional good properties of the theory and the operator, which are mainly supersymmetric localization and integrability. Even together, these data leave considerable freedom in the correlator at separated points.

With the help of AI, we extend the weak and strong expansions, look for patterns and conjecture formulas valid at any coupling for correlators without such good properties. We then test their predictions against data left out of the construction.

We start with the Lagrangian one-point function across two Janus interfaces, one preserving $\mathcal N=1$ supersymmetry and one preserving none. Conformal symmetry fixes the position dependence. At cubic order in the coupling jump, **each loop gives a single number** for each interface.

These numbers probe different integrals of the same stress-tensor multiplet four-point function. This is our third example. Each loop now gives a function of two cross ratios, constrained by crossing symmetry, localization and the behavior of the operators as they approach one another.

[Earlier work](overview/methodology.md#relation-to-earlier-work) used interpolation to study scaling dimensions and the conformal bootstrap to bound the four-point function. We combine the weak expansion through four loops with strong-coupling data to construct an explicit approximation at general positions. We then test its five-loop prediction against a separate calculation.

## Three tests of the same idea

[![Weak and strong expansions compared with a Padé model for supersymmetric Janus, a rational fit for non-supersymmetric Janus and a Bessel model for the four-point function.](overview/coupling.png)](overview/curves.md)

The solid curves are trial formulas. The two Janus examples show earlier fits. In particular, the dip in the middle panel is a feature of the fit and remains unconfirmed. [How to read the plots](overview/curves.md)

| Project | What have we learned? | Research note |
|---|---|---|
| [Supersymmetric Janus](research/janus-n1/README.md) | A four-loop calculation rules out two earlier formulas that closely match the numerical data. | [PDF](research/janus-n1/output/main-results.pdf) |
| [Non-supersymmetric Janus](research/janus-n0/README.md) | A correction to the strong-coupling input changes the test of an earlier proposal. | [PDF](research/janus-n0/output/main-results.pdf) |
| [Four-point function](research/stress-tensor-four-point/README.md) | The five-loop prediction met its target at six points. Including scalar exchange reduced the discrepancy in [one seven-loop test](research/stress-tensor-four-point/predictions/README.md#20-december-2026) from 4.1% to 0.10%. | [PDF](research/stress-tensor-four-point/output/main-results.pdf) |

All three problems remain open. [Results and failed tests](overview/results.md) · [Open questions](overview/open-problems.md) · [How the three calculations connect](shared/README.md)

## Using this repository

[Research strategy](overview/methodology.md) · [Conventions](overview/conventions.md) · [Reproduce the calculations](REPRODUCING.md) · [References](overview/references.bib) · [Contribute](CONTRIBUTING.md)

**Dongming He** · [Citation](CITATION.cff) · [Contributions and AI assistance](CONTRIBUTING.md#research-credit) · [Code license](LICENSE) · [Research materials](LICENSE-CC-BY-4.0.md)
