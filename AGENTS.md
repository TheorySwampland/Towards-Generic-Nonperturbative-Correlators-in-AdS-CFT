# Working on the research collection

Start with the [project index](README.md), [common conventions](overview/conventions.md) and the relevant research unit. Read its `ENTRY.md`, `STATUS.md` and `input/README.md` before starting calculations.

- [Supersymmetric Janus](research/janus-n1/ENTRY.md)
- [Non-supersymmetric Janus](research/janus-n0/ENTRY.md)
- [Planar four-point function](research/stress-tensor-four-point/ENTRY.md)

## Research practice

Write in English and keep the front page accessible. Put detailed calculations in the relevant unit. Leave the author's Introduction to the author unless asked to edit it.

State the observable, normalization, fixed parameters, regime and precision. Cite primary sources near imported results, with equation numbers and specific versions where they affect a coefficient. Preserve the distinction between the two wall prescriptions. Shared calculations belong in `shared/`.

Distinguish a proof, a result conditional on stated assumptions, numerical evidence, a conjecture, a failed test and an incomplete calculation. Identify common inputs when reporting independent checks. Avoid priority claims based solely on local timestamps. Keep the hypotheses and scope of a negative result explicit.

Before testing a new formula, record its inputs, choices, parameters, information already seen, withheld quantities and test criterion in the unit's `predictions/` directory. Keep this record intact. Put later results, corrections and revised forecasts in separate dated entries. Do not tune a candidate on a withheld quantity and count that quantity as an independent success.

## Reproduction and handoff

Use relative links, machine-independent commands and named data sources. Keep generated caches, personal paths, credentials and private discussions out of the collection. Include only materials authorized for distribution. For a substantive note, include LaTeX source and a compiled PDF. Use Markdown for working derivations. A small script with stated inputs and an expected outcome is preferable to an unexplained dump of intermediates.

Run the relevant [checks](REPRODUCING.md) and verify links before reporting a change. Update the unit's status with evidence, assumptions, failed tests and the next unresolved calculation. Keep the [change record](CHANGELOG.md) aligned with scientific revisions. A request for review does not start a new research run or authorize publication.
