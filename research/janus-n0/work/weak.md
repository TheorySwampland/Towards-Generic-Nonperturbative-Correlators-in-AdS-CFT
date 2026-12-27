# Weak coupling and the contact prescription

## The insertion and the wall

Let $d=x^3>0$ and vary the jump $\gamma$ at fixed harmonic mean coupling. We use
$$
\lambda_\pm=\frac{\lambda}{1\mp\gamma},\qquad
a=\frac{\lambda}{16\pi^2},\qquad
C_+=\frac{16\pi^2 d^4}{3(N^2-1)}
   \langle\mathcal O_{\mathcal L}(x)\rangle_+.
$$
The insertion is conjugate to the local coupling and includes the local inverse-coupling factor. Its sign gives $[\gamma]C_+=1$. We seek $f_3=[\gamma^3]C_+\sim\sum_{L\ge1}c_La^L$. The subscript on $f_3$ counts powers of the jump, whereas $L$ counts loops.

Choose the improved scalar term $X D^2 X$ and smooth the inverse-coupling source as $q=1-\gamma\tanh(x^3/w)$. The change to canonical fields produces a singular term [of the type in Eq. (6.3)](https://arxiv.org/pdf/hep-th/0407073#page=18). In the Euclidean convention for the project the quadratic density of $S_{\rm imp}-S_{\rm can}$ is
$$
-\frac{\gamma^2}{8w^2}\operatorname{sech}^4(x^3/w)\,Y_I^2 .
$$
Integrating the profile gives $-\gamma^2/(6w)$ since the integral of $\operatorname{sech}^4$ is $4/3$ on the line. Tune this mass term away on the conformal branch connected to the transparent interface. The first moment vanishes by parity. The remaining contribution scales as $w^{3-\Delta_{\mathcal K}}$ in the cubic calculation, which vanishes at each fixed weak order where $\Delta_{\mathcal K}=2+O(a)$. Extrapolating this argument to arbitrary coupling requires care.

Coincident marginal insertions still contribute. For $W_n=\delta^n(-\log Z)/\delta q^n$, the protected two-point function at separated points scales as $q^{-2}$. At a constant source one and two derivatives of this identity give
$$
\int d^4z\,W_3(x,y,z)=-2W_2(x,y)/q,\qquad
\int d^4z\,d^4w\,W_4(x,y,z,w)=6W_2(x,y)/q^2 .
$$
These identities check the homogeneous limit. They leave the response to an inhomogeneous source to be determined.

## The folded integral

For $z=t+iy$, put $u=t^2+y^2$, $v=(1-t)^2+y^2$. The signed reduced function $G_L$ uses the frame $(0,z,1,\infty)$, measure $d^4X/\pi^2$ per internal vertex, and the prefactor $(-1)^L/L!$ on the decompleted graph sum. The four- and five-loop relative weights are $(1,1,-1)$ and $(-1,1,1,1,-1,1,1)$ in the [Eden et al. ordering](https://arxiv.org/abs/1201.5329). In the four-point unit's normalization the dynamical function is twice the reduced function used here.

The project applies the descendant operator to the regulated function $[8uv/(1+u+v)^3]^\sigma G_L$ before taking the finite part at $\sigma=0$. Keeping derivatives of the regulator, the resulting prescription after folding is
$$
\begin{aligned}
12\pi^2 c_L &=\operatorname{FP}\int_0^{1/2} A_L(t)\,dt+E_L,\\
A_L(t)&=4[1+6(t^2-t)+10(t^2-t)^3]G_L(t,0)\\
&\quad+12t^2(1-t)^2(1-t+t^2)^2\partial_{y^2}G_L(t,0).
\end{aligned}
$$
The derivative acts on the full dependence on both cross ratios before restriction to the line. The finite part is the constant in the expansion with a lower cutoff in $t$. Write $F_L(\ell)$ for the leading polynomial of $uvG_L$ near $t=0$, with $\ell=\log u$. Then $E_L=6F_L'(0)-10F_L(0)$. This is the project prescription for the regulated integral. A derivation from an independent regulator would be a valuable check.

To remove the lower endpoint before integrating, let $D=\partial_\ell$ and use
$$
H_L(t)=\left[\frac{(2D-1)^{-1}(12D-8)F_L}{t}
    +(6D-10)F_L\right]_{\ell=\log t^2}.
$$
Here $(2D-1)^{-1}=-\sum_{j=0}^{L}(2D)^j$ on polynomials of degree at most $L$. Differentiating the first term restores $(12D-8)F_L/t^2$, while the second supplies the singular $1/t$ terms. The lower finite part of $H_L$ is $E_L$. Its subtraction thus gives
$$
12\pi^2c_L=H_L(1/2)+\int_0^{1/2}(A_L-H'_L)\,dt,
$$
with at most integrable logarithms at zero. The recorded higher endpoint pieces, before division by $12\pi^2$, are
$$
\begin{aligned}
 E_4={}&-70880-10304\zeta_3-1440\zeta_3^2-27520\zeta_5-29400\zeta_7,\\
 E_5={}&874336+189888\zeta_3-30528\zeta_3^2+318720\zeta_5\\
       &+69120\zeta_3\zeta_5+418320\zeta_7+423360\zeta_9 .
\end{aligned}
$$
We abbreviate $\zeta(j)$ by $\zeta_j$. Evaluating $E_4$ alone does not determine $c_4$.

## Lower-order checks

At one loop the finite part is $24\pi^2-26$ and $E_1=26$. Equivalently, in the canonical calculation the coefficient of $a$ in $C_+$ is
$$
\frac{2\gamma^2}{1-\gamma}+4\left(1-\frac{1}{\sqrt{1-\gamma^2}}\right)
=2\gamma^3+O(\gamma^4).
$$
The two quadratic terms cancel. The three-loop project calculation uses the [separated integrals](https://arxiv.org/abs/1303.6909). Summing the [five contributions](../data/three-loop.csv) gives the third entry in
$$
c_1=2,\qquad c_2=-4\pi^2-\frac{122}{9},\qquad
c_3=\frac{112\pi^4}{15}+\frac{736}{3}\zeta_3+\frac{188\pi^2}{27}+\frac{1460}{9}.
$$
The four-loop integral is open. See the [five-loop checks](five-loop.md) and [provenance](../input/README.md).
