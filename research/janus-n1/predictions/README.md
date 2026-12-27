# Predictions and comparisons

This is a retrospective record. The dates below describe the underlying project notes. They do not timestamp a public release. Values used to select or construct a formula count as inputs.

## Six-loop comparison recorded 9 December 2026

In the variable $u=(1+\lambda/\pi^2)^{-1/2}$, the two early rational interpolants predicted $c_6=-4749448.76$ and $-4746676.43$. These precede the six-loop comparison in the project record. Their strong endpoint used the historical amplitude. Both predictions concern the weak coefficient in powers of $a$, rather than powers of $\lambda$.

The [three production summaries](../data/six-loop.csv) give the sample counts, rounded central values, errors estimated by integration class, and fixed combination weights. With weights $w_i$ the mean is $\sum_iw_ix_i$ and the quoted error propagates independent run errors as $\sqrt{\sum_i w_i^2 s_i^2}$. The original aggregation reported $-4759371.04\pm959.60$. Rounded rows reproduce $-4759371.29\pm959.61$. The difference is due to rounding. The two forecasts lie 10.34 and 13.23 quoted standard errors above the original estimate. These are discrepancies relative to estimated integration errors.

Two subsequent forms used the same analytic matching orders (through $a^3$ and $G^{-8}$ at the time), but were selected from 28 possibilities after inspecting $c_6$. They had the form

$$
\widehat f_3=\frac1{35}+u^3(1+u)^{\nu-3-p+q}\frac{P_p(u)}{Q_q(u)},\qquad Q_q(0)=1.
$$

| $(p,q,\nu)$ | $c_4$ | $c_5$ | $c_6$ used for selection | Historical $c_7$ forecast |
|---|---:|---:|---:|---:|
| $(5,4,6)$ | −12161.89 | 244170.21 | −4759582.15 | 90780517.14 |
| $(3,6,5)$ | −12161.58 | 244158.56 | −4759646.40 | 90803193.27 |

Earlier integration estimates were $c_4=-12160\pm50$ and $c_5=244100\pm250$. The later analytic $c_4=-12158.101219320\ldots$ resolves both four-loop discrepancies. The old forms also use the superseded [v2 input](../work/strong.md). Keep the seven-loop numbers as historical forecasts. They are unsuitable as predictions of a newly fitted v3 construction.

## Ninth string order recorded in the 20 December assessment

The project reduction left one third-curvature coupling unfixed. Including the lower curvatures and the two protected moments gave

$$
[G^{-9}]f_3=\frac{3572640548175}{21633248}\zeta_9+
\frac{209165222400}{7436429}\zeta_3^3+
\frac{1589760}{323323}\alpha^{(3)}_{0,1}.
$$

The third-curvature prediction can be compared to the $STU$ term in [Alday, Eq. (3.28)](https://arxiv.org/pdf/2612.28047#page=12). In our convention this term supplies $2\alpha^{(3)}_{0,1}=-10313765\zeta_9/144-109420\zeta_3^3/9$. Substituting gives

$$
[G^{-9}]f_3=-\frac{18202051125}{1664096}\zeta_9
-\frac{13106188800}{7436429}\zeta_3^3 .
$$

This is a conditional consistency check with partly shared string inputs. The [verifier](../checks/verify.py) checks the substitution. A prediction from the unprotected graph continuation would require an additional argument.
