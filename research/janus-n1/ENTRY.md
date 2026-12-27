# Research entry

Determine $f_3(\lambda)$ for all finite $\lambda>0$ in the [smooth Janus prescription](work/contact.md). The outstanding step is to establish a continuation that computes the physical response and makes predictions beyond its inputs. A finite-order fit can be useful even when this stronger goal remains open.

1. Read the [status](STATUS.md), [input register](input/README.md) and [tests already seen](predictions/README.md). Run both checks in the [unit guide](README.md) before changing conventions.
2. Specify a candidate, its full inputs, and the domain on which it gives a number with controlled error. State the hypotheses on the spectrum or the growth of the graph sum. See [two possible constructions](work/reconstruction.md).
3. Recover the analytic series through $a^4$. Compare the signed integrals through $a^9$ where available. Separate equality of integrands from equality of evaluated coefficients.
4. Test that same prescription against the [strong expansion](work/strong.md) through $\lambda^{-4}$, including the three absent powers. Explain which parts of the comparison follow by construction.
5. Record a fresh prediction with an uncertainty target before inspecting the test data. Preserve the original calculation and report the comparison separately. Label the formula conjectural until the physical identification is established.

When reporting a failed test, give the specific assumption or formula it excludes. Distinguish a contradiction from a reduction that has yet to close. Document any additional input needed to reproduce the conclusion.
