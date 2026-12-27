# Couplings, sources and normalizations

[Projects](../README.md) · [Reconstruction strategy](methodology.md) · [Projection formulas](../shared/README.md)

We work in the planar limit of four-dimensional $SU(N)$ $\mathcal N=4$ super Yang–Mills theory at zero theta angle. The labels $\mathcal N=1$ and $\mathcal N=0$ refer to the supersymmetry preserved by the **interface**. Throughout, a loop order is a power of $a$, and an inverse string scale is a power of $1/\sqrt{\lambda}$.

## Janus on the positive side

Let $d=x^3>0$. We vary the coupling jump keeping the harmonic mean fixed,

$$
\lambda_\pm=\frac{\lambda}{1\mp\gamma},\qquad
\gamma=\frac{\lambda_+-\lambda_-}{\lambda_++\lambda_-},\qquad
\frac{1}{\lambda}=\frac{1}{2}\left(\frac{1}{\lambda_+}+\frac{1}{\lambda_-}\right).
$$

For the improved Lagrangian insertion in each unit, define the dimensionless response and its cubic coefficient by

$$
C_+=\frac{16\pi^2d^4}{3(N^2-1)}
\langle\mathcal O_{\mathcal L}(x)\rangle_+,\qquad
f_3(\lambda)=[\gamma^3]C_+,\qquad [\gamma]C_+=1.
$$

The last equality fixes the sign of the jump relative to the operator. The extraction divides the third derivative at $\gamma=0$ by $3!$. When comparing the two branches in [He, Uhlemann and Vallarino, §5.2](https://arxiv.org/pdf/2609.09303#page=38), align the orientation of the wall and the linear response before comparing the cubic terms. Reversing the jump without changing the insertion reverses the odd coefficients.

The [supersymmetric unit](../research/janus-n1/README.md) uses the $SU(3)$-invariant smooth wall. The [non-supersymmetric unit](../research/janus-n0/README.md) uses the $SO(6)$-invariant conformal branch connected to the transparent interface, with a tuned interface mass. The contact prescriptions are different. In both units the measured insertion is away from the wall. Other differentiated insertions can still coincide with one another.

## The ambient four-point function

The external states are four dimension-two half-BPS superconformal primaries in the stress-tensor multiplet. We remove the free correlator and factor out the superconformal prefactor as in [Caron-Huot, Coronado and Zahraee, Eqs. (2.4)–(2.6)](https://arxiv.org/pdf/2412.00249#page=5). For separated Euclidean points,

$$
U=\frac{x_{12}^2x_{34}^2}{x_{13}^2x_{24}^2}=z\bar z,\qquad
V=\frac{x_{14}^2x_{23}^2}{x_{13}^2x_{24}^2}=(1-z)(1-\bar z).
$$

The dynamical function satisfies $\mathcal H(U,V)=\mathcal H(V,U)=U^{-4}\mathcal H(1/U,V/U)$. On the real line we use $\mathcal H(t^2,(1-t)^2)$ in cross-ratio variables. In complex coordinates the same restriction is often denoted by $\mathcal H(t,t)$. The older Janus graph convention is $G_{\rm orig}=\mathcal H/2$. In particular, the external dimension is two even though the crossing weight of $\mathcal H$ is four.

## Conversion table

| Symbol | Meaning |
|---|---|
| $a=g^2=\lambda/(16\pi^2)$ | Planar loop parameter. The variable $g$ in the four-point calculator is $\sqrt{\lambda}/(4\pi)$. |
| $v=16a$ | Resummation variable. Lowercase $v$ in some source papers denotes the cross ratio $V$ instead. |
| $G=\sqrt{\lambda}$ | Strong-coupling scale. Its inverse eighth power is $\lambda^{-4}$. |
| $c_L=[a^L]f_3$ | Janus coefficient at $L$ loops. Specify the wall for each value. |
| $O_J$ | Physical squared OPE coefficient of the indicated spin-$J$ superprimary. A reduced OPE coefficient requires its own conversion. |
| $\zeta_k$ | Riemann zeta value $\zeta(k)$. A coefficient of a product of zeta values refers to the displayed reduction. |

In [the common check](../shared/README.md), $s_i$ are centered Mellin variables with zero sum. If $\mathsf{s}_i$ denote the variables summing to 16 in the four-point convention, $h_i=3-\mathsf{s}_i/2$ and $s_i=2/3-2h_i$. We use $\sigma_2=\sum_i s_i^2$ without the factor $1/2$ that occurs in the flat-space hatted invariant. See [Alday and Hansen, Eqs. (2.3)–(2.7)](https://arxiv.org/pdf/2306.12786v3#page=5).
