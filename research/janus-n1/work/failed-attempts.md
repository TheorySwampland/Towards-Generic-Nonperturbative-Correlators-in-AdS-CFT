# What the tests exclude

## Rational interpolation

The [six-loop comparison](../predictions/README.md) disfavours the two early Padé forms at the recorded integration precision. The later forms selected on that same datum miss the analytic four-loop coefficient and inherit the old strong input. The formal period obstruction in the early analysis concerned identities of formal periods. Turning that argument alone into a statement about real values would require a period conjecture. The subsequent direct four-loop value allows a separate comparison.

For any interpolant one can add $\kappa u^9(1-u)^7$ with $u=(1+\lambda/\pi^2)^{-1/2}$. Since $1-u=8a+O(a^2)$ near zero and $u\sim\pi/\sqrt\lambda$ at infinity, this preserves the series through $a^6$ and $\lambda^{-4}$. Endpoint matching alone gives no error estimate in between.

## Isolated octagon

For the zero-bridge octagon $M$ with vanishing diagonal R-charge parameters, the project growth analysis considered $B_L=\int_{\mathbb R}dt\,[(-a)^L]\big(M^2-1\big)$ at $0,t,1,\infty$. Its lower bound $B_L\ge L!/(2\lfloor\sqrt L\rfloor^L)$ already forces zero ordinary radius. This excludes separate summation of that power series as a convergent Taylor expansion. It leaves cancellations among other contributions possible. The estimate concerns the determinant. Identifying it with a subset of graphs at every order requires an additional uplift and null-limit argument.

## Joint positivity

Suppose the subtracted correlator at squared triangle sides $A,B,C$ and coupling variable $v$ had a single nonnegative Laplace measure in all four variables. Denote the coefficients of $(-v)^j$ by $h_j$ and put $Y_j=\partial_B\partial_C h_j(A,1,1)$. Differentiation inserts a product of two nonnegative Laplace variables. The variance inequality would require $2Y_2/Y_0-(Y_1/Y_0)^2\ge0$. The small-side calculation with $L=\log(1/A)$ gives

$$
\lim_{A\downarrow0}\frac{A Y_j}{L^j}
=\left(\frac45,\frac7{24},\frac{121}{2304}\right)_j,\qquad
\lim_{A\downarrow0}\frac{2Y_2/Y_0-(Y_1/Y_0)^2}{L^2}
=-\frac5{3072}.
$$

This excludes the joint measure. A [coupling measure on the integrated line](reconstruction.md) is a weaker hypothesis.

## Spectral weights

An attempted finite-volume normalization used a universal multiple of the fourth power of the bottom amplitude divided by a square root of a relative determinant. At $g=\sqrt a=0.4$ the required multiplier in the tested chart was approximately 1.00254 for Konishi and 0.00001136 for a heavier twist-four state. These are numerical stability checks. The discrepancy motivates retaining additional measure factors and checking absolute spectral normalization independently.

## Insufficient constraints

The two protected integrals are blind to the [difference of eighth-order Mellin polynomials](strong.md). At $G^{-10}$ a further calculation found a null deformation in the local scalar model, even after charged single-edge tests, permutation identities with logarithms and opposite-edge symmetry. In the project's normalization it changes $[G^{-10}]f_3$ by $879073689600\,t/323323$ for deformation parameter $t$. This is a degeneracy of the tested constraints. Existence of an associated finite-coupling field theory remains open.
