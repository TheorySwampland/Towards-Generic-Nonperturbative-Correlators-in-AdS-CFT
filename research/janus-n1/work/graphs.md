# Signed graphs and a five-loop certificate

## Which objects are counted?

Let $n=L+4$ and $d_{ij}=|X_i-X_j|^2$. A graph orbit $G$ has a symmetric integer matrix of exponents $e_{ij}\le1$, with zero diagonal and row sums four. The denominator uses the positive edges. Its negative entries encode numerator powers. For each orbit let $a_G$ be its automorphism order and $c_G$ its signed weight. The integrand is

$$
F_n=\sum_G\frac{c_G}{a_G}\sum_{\pi\in S_n}\prod_{i<j}d_{\pi(i)\pi(j)}^{-e_{ij}}.
$$

The five-vertex seed has $c_G/a_G=1/120$. The project solved the [cusp equations, Eq. (3.10)](https://arxiv.org/pdf/2410.09859#page=10) by grouping pinches and lower-order cusps into marked isomorphism classes. If $m(G,H)$ counts pinches giving $H$ and $b(B,H)$ counts cusps in a lower graph $B$, each row reads $\sum_Gm(G,H)c_G/a_G=\sum_B b(B,H)c_B/a_B$. The octahedron gives $12/48=30/120$.

| Loops | Candidate orbits | Marked equations | Nonzero weights |
|---:|---:|---:|---:|
| 1 | 1 | — | 1 |
| 2 | 1 | 1 | 1 |
| 3 | 1 | 2 | 1 |
| 4 | 3 | 6 | 3 |
| 5 | 7 | 25 | 7 |
| 6 | 36 | 187 | 26 |
| 7 | 220 | 2,030 | 127 |
| 8 | 2,708 | 30,762 | 1,060 |
| 9 | 42,980 | 581,989 | 10,525 |

The last two counts include one disconnected candidate each with zero coefficient. A direction left free at eight loops is fixed by the ninth-order equations. The comparison to [the published ancillary tables](https://arxiv.org/abs/2503.15593) used the same cusp rule with separate enumeration and linear algebra. This checks the signed integrands. The higher Janus periods require integration after choosing the external points. The enumeration itself is summarized here.

## Exact sign test

For nine distinct Euclidean points put $D=\prod_{i<j}d_{ij}$ and let $N_i$ be the averaged numerator monomials in [Eden et al., §6](https://arxiv.org/pdf/1201.5329#page=42). The [integer verifier](../checks/positivity.py) stores the seven lower triangles of exponents, in row order with zero-based labels. Then

$$
T=168\,DF_9/9!=-84N_1+42N_2+42N_3+28N_4-21N_5+6N_6+14N_7.
$$

The [witness](../data/nine_wedge.txt) expresses $dT-g(4N_1+N_5)$ as a sum of positive semidefinite forms with positive integer weights. The first line gives $d,g$ with $4g>d>0$. Thus $T>(4N_1+N_5)/4>0$.

To see the sign, realize the squared distances as inner products of null vectors $v_i=((1+|X_i|^2)/\sqrt2,(1-|X_i|^2)/\sqrt2,\sqrt2 X_i)$ with the first component timelike and positive. In exterior degree $k=3,5$ restrict to wedges with a fixed null factor $v_r$. Choose a second null vector $w$ with $v_r\cdot w=1$. Terms with only transverse factors besides $v_r$ lie in the radical. For the other terms the null plane contributes determinant $-1$ and the negative definite transverse complement sign $(-1)^{k-2}$, giving a positive product.

Each G row specifies a background distance monomial, a vertex count, $k$, the common index $r$, a positive weight and the integer coefficients of the wedge combination. For each increasing $k$-subset containing $r$, multiply the wedge by every perfect matching of the remaining vertices. Expanding the Gram form gives determinants of pairwise distances. The verifier averages these terms by canonical relabeling and checks the 391 coefficients against the left side exactly. Run `python -B checks/positivity.py` from the unit directory.

At five loops the graph measure carries $(-1)^5/5!$ and the [Janus kernel](contact.md) carries a minus sign. The certificate therefore supports the positive sign of the integrated coefficient with that prescription. It does not fix its magnitude.
