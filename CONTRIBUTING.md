# Contributing to the calculations

[Open problems](overview/open-problems.md) · [Reproducing the checks](REPRODUCING.md) · [History](CHANGELOG.md)

Corrections, independent calculations and counterexamples are welcome. For a small correction, identify the file, equation or table row, give the proposed change and explain its effect on the result. For a new calculation, state the observable, coupling convention, inputs and the precise claim under test. An issue is a convenient place to discuss the scope before preparing a substantial change.

## Reporting a comparison

- Give the formula or program version, parameter values, expected output and observed output. For numerical work distinguish sampling, discretization, truncation and model error.
- Identify any inputs common to the prediction and the comparison. Keep forecasts unchanged. Put a later test or revised conjecture in a separate dated record.
- For a negative result, identify the weakest assumption contradicted by the calculation and the range over which the contradiction holds.
- Include small reproducible inputs, a command and an expected result. Link large data to a persistent archive and cite the precise source version. Share only material you have permission to distribute.

## Research credit

Dongming He maintains this research collection. The project notes distinguish previously published work, project calculations, numerical evidence and open conjectures. The cited papers retain their own authorship. Contributions to a calculation should be credited in the corresponding research unit.

ChatGPT and Codex assisted with developing candidate expressions, deriving and checking formulas, writing and running code, and preparing the research records. The scope of each verification is described in the relevant unit. Some records rely on earlier numerical summaries whose full calculation is unavailable in this collection. Readers can follow the individual derivations and checks without access to the original conversations.

## Citation and reuse

Use [CITATION.cff](CITATION.cff) for the collection. To identify a specific result, cite the research unit, note or equation and the commit or release used, together with the primary papers supplying its inputs. Contributions should identify accompanying code and documents and respect their [respective licenses](LICENSE-CC-BY-4.0.md).
