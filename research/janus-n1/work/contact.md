# From the smooth wall to a line integral

Fix the harmonic mean $\lambda$ and use $\lambda_\pm=\lambda/(1\mp\gamma)$ at zero theta angle. At distance $d=x^3>0$ choose the sign of the local improved Lagrangian insertion so that

$$
C_+=\frac{16\pi^2d^4}{3(N^2-1)}\langle\mathcal O_{\mathcal L}(x)\rangle_+,\qquad
[\gamma]C_+=1.
$$

Only the cubic response $f_3=[\gamma^3]C_+$ is at issue. We work on the branch connected to the transparent interface, with the fermion bilinear and scalar cubic required by supersymmetry. Write the inverse coupling profile in units of its mean as $q=1-\gamma h_\epsilon(x^3)$, where $h_\epsilon$ increases smoothly from $-1$ to $1$. The term linear in the gradient improves the scalar kinetic term. The term quadratic in the gradient also enters the cubic response. Both belong to the same regulated action. See [D’Hoker, Estes and Gutperle, Eq. (5.15)](https://arxiv.org/pdf/hep-th/0603013#page=26).

## Isolating the three flavours

The preserved supercharge relates the expectation of the improved marginal operator to a normal derivative of its dimension-three partner. In a convention where $\langle F\rangle=-i e^{i\alpha}\partial_3\langle A\rangle$, the real top $F+\bar F$ inserts $-\partial_3$ on the expectation of $i(e^{i\alpha}A-e^{-i\alpha}\bar A)$. Here $\alpha$ is the phase of the preserved spinor. Planar translation invariance removes the tangential derivatives.

Keep one common supercharge and deform the diagonal coupling to $\mathrm{diag}(1,m_1,m_2,m_3)$. At cubic order it has degree at most three in the $m_i$ since the linear vertices are at most linear and the quadratic-gradient vertices contain single-flavour squares. Permutations and simultaneous sign changes of two flavours leave

$$
[\gamma^3]C_+(m)=A_0+A_2\sum_i m_i^2+A_3m_1m_2m_3.
$$

The localized choices $(1,0,0)$ and $(1,1,1)$ have vanishing cubic term [He, Uhlemann and Vallarino, ``3.1 and 5.1](https://arxiv.org/pdf/2609.09303#page=30). Thus $A_2=-A_0$, $A_3=2A_0$ and the desired value at $m=0$ is half the coefficient of the three different flavours. This selects three linear insertions. At one loop, two differentiated lines ending at the wall cubic each give $(1+h)/2$. Their profile average is $\int_{-1}^{1}(1+h)^2dh/8=1/3$. The three choices of cubic, the factor $1/2$ above and the contracted factor $2a$ give $f_3=a+O(a^2)$.

## The projection

With $U=x^2+y^2$, $V=(1-x)^2+y^2$ set $B=V\mathcal T/U$ in the [Chester–Pufu notation, Appendix C.1](https://arxiv.org/pdf/2003.08412#page=36). For two distinct scalar flavours only their third tensor structure survives. Changing variables in the Ward operator gives

$$
\mathbf R_3\mathcal T=\frac{U^3}{32}\Delta_4B,\qquad
\Delta_4=\partial_x^2+\partial_y^2+\frac{2}{y}\partial_y.
$$

Let $G_L$ be the signed reduced graph coefficient, $[a^L]\mathcal T=8U^2G_L/(N^2-1)$. We write $\mathcal H_L=2G_L$ for the ambient reduced function with the free term removed. The angular calculation below gives $2\pi^4\Delta_4 B/4$. The ratio to the Gaussian two-point normalization contributes $(N^2-1)/(32\pi^6)$ including the flavour projection. Using $dU\,dV=4y\,dx\,dy$, integration by parts gives $-4\int_{\mathbb R}B(x,0)\,dx$. The three crossed real intervals have equal integrals. Reflection halves the middle interval. Combining these factors gives the fixed-order rule

$$
c_L=-\frac{3}{4\pi^2}\int_0^1dt\,t^2(1-t)^2\mathcal H_L(t^2,(1-t)^2)
=-\frac{3}{\pi^2}\int_0^{1/2}dt\,t^2(1-t)^2G_L(t^2,(1-t)^2).
$$

## Why a contact survives

For concentric layers of radii $R_i$, set $b=(VR_1^2,R_2^2,UR_3^2)$ and $H(b)=2\sum_{i<j}b_ib_j-\sum_i b_i^2$. The two angular square roots from the Gram determinant are $\sqrt{H(V,1,U)}$ and $\sqrt{H(b)_+}$. Radial differentiation of the two bottom descendants sums over pairs of distinct derivatives. For a function of $H$ this operator acts as $4H\partial_H^2+6\partial_H$, giving $2\,\mathbf 1_{H>0}/\sqrt H$ on the second root in the distributional sense. At unit radius the first root cancels its denominator, giving $2(4/32)=1/4$ in the Ward operator. Fixing the domain before differentiating loses the motion of its boundary.

The parallel-plane computation at six loops provides another way to see the contact. With the dimension-three probe sent to infinity put $k=\Delta_4[a^6]B/32$, $(D_{12},D_{13},D_{23})=s(U,1,V)$ for the squared distances, and $\Psi=s^{-3}k$. The correlator for bottoms $i,j$ is $D_{ij}\Psi$. For distinct points at equal heights the mixed derivatives sum to zero by the homogeneity of $\Psi$. The limit of the integral near a triple collision requires a separate calculation.

Write $t=(x_1^3-x_3^3,x_2^3-x_3^3)^T$ and

$$
M=\begin{pmatrix}1&(1+V-U)/2\\(1+V-U)/2&V\end{pmatrix},\quad
L=\begin{pmatrix}2&-1\\-1&2\end{pmatrix},\quad C=\mathrm{tr}(ML).
$$

The tangential Gram matrix is $sM-tt^T$. For fixed cutoff $S$ on the sum of the three tangential squared distances, $s$ ranges from $t^TM^{-1}t$ to $(S+t^TLt)/C$ when this interval exists. Its length is $(S-E)_+/C$, with $E=t^TNt$ and $N=CM^{-1}-L$. The normal derivatives act as $-M_{\alpha\beta}\partial_{t_\alpha}\partial_{t_\beta}$ on this length. Since $\mathrm{tr}(MN)=C$ the result is

$$
2\,\mathbf 1_{E<S}-4t^TNMNt\,\delta(S-E)/C.
$$

The second term vanishes after shrinking the smooth layer at fixed $S$. Indeed $NMN\le CN$, and the radial average of $E\delta(S-E)$ against a smooth rapidly decreasing profile is bounded and tends to zero for every fixed shape. The fixed-order OPE bound $k=O(r^{-2}(1+|\log r|^p))$ at $U=r^2$ is integrable because the $V$ interval has width $O(r)$ and $dU=2r\,dr$. Crossing treats the other endpoints. The first term gives the contact weight 2.

After transforming the separated contribution to the unit sphere, the shape integral has weight $H(V,1,U)\mathscr Dk$ with

$$
\mathscr D=-U\partial_U^2-V\partial_V^2+(1-U-V)\partial_U\partial_V-4(\partial_U+\partial_V).
$$

Its formal adjoint gives $\mathscr D^\dagger H=6$. The second derivative matrix times $\nabla H$ is $-H(1,1)^T$, so the Gram boundary has zero flux. In the same units the contact adds 2, recovering the concentric result 8. With the separated part defined at distinct wall points the contact therefore contributes $c_6/4$. The quoted line integral already includes it.
