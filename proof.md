# Collision rates need not identify oriented attachment

## Scope and result

Consider a pair crossing a finite solvent layer, with a reservoir at one end and absorbing contact at the other. Assume reversible overdamped motion in gap and angle. We ask which interfacial information can be discarded if a model fits the **entire steady collision rate as a function of rotational diffusivity**. In this setting the following data together are insufficient for predicting orientation at first contact.

* The orientation-averaged radial potential of mean force at every gap.
* The integrated equilibrium angular distribution and both endpoint distributions.
* The frozen-rotation contact distribution and the entire steady collision rate curve.

In an explicit pair of smooth bounded potentials sharing those data, the mean registry cosine at one common diffusivity exceeds $0.049$ in one and is below $-0.036$ in the other. Under the same registry-dependent post-contact rule the probabilities of fusion per collision differ by more than 4.25 percentage points. This holds even though the common steady collision rate increases strictly with rotational diffusivity. More generally, the ordering of orientation biases between a matched pair can reverse arbitrarily many times as rotational diffusivity varies.

These results address information needed for a kinetic model in [PC-4114](https://openrsi.foundation/openrsi-physics/#commons/p/PC-4114). They apply to a steady ensemble of first contacts under replenishment. They give no material-specific calibration or identification of the physical potential from atomic coordinates.

## Model and an exact invariance

Let $x\in[0,1]$ be dimensionless gap and $\theta\in\mathbb R/(2\pi\mathbb Z)$ the angle modulo facet symmetry, with zero indicating registry. For symmetry order $m$ one can take $\theta=m\phi$ with physical angle $\phi$. Put $q=\cos\theta$. Use the angular average as integration measure, also integrating over the unit gap when no boundary is indicated. Define
$$
 a(x,\theta)=1+\epsilon p(x)q,\qquad
 U=-k_BT\log a,\qquad |\epsilon|\max|p|<1.
$$
Here $p$ is smooth with $p(0)=p(1)=0$. The equilibrium Boltzmann weight is $a$. The physical gap force and torque follow by differentiating $-U$ in gap and physical angle respectively. The sign of $p$ can vary between layers. Use unit dimensionless translational diffusivity and angular diffusivity $k^2$ with $k>0$, including the factor $m^2$ in this last coefficient.

Writing steady concentration as $a u$, the Smoluchowski equation and boundary conditions are
$$
 \partial_x(a u_x)+k^2\partial_\theta(a u_\theta)=0,\qquad
 u(0,\theta)=0,\qquad u(1,\theta)=1.
$$
Write $\nabla_k f=(f_x,k f_\theta)$ and $\langle\cdot\rangle$ for angular averaging. The contact flux density is $j=a(0,\theta)u_x(0,\theta)$, nonnegative by the maximum principle. Let
$$
 J=\langle j\rangle,\qquad N=\langle qj\rangle,\qquad Q=N/J.
$$
Conservation and integration by parts give
$$
 J=\int a|\nabla_k u|^2=
 \min_{v(0)=0,\,v(1)=1}\int a|\nabla_k v|^2 .
$$
Indeed the cross term with a zero-boundary variation vanishes. Uniform ellipticity and the Dirichlet conditions give the unique solution. The trial $v=x$ yields $J\le1$. Cauchy–Schwarz on each radial line gives $J\ge 1-|\epsilon|\max|p|$.

Reflecting the layer by $p(x)\mapsto p(1-x)$ sends $u(x,\theta)$ to $1-u(1-x,\theta)$. This preserves $J$ at **every** $k$ and exchanges contact and reservoir flux distributions. The angle-averaged weight is identically one. The integrated equilibrium angular distribution is unchanged by reflection. At $k=0$ each angle has the same contact flux for both profiles, namely $1/\int_0^1 a(x,\theta)^{-1}\,dx$. These identities do not require equal angular potentials at intermediate gaps.

For $\epsilon p$ not identically zero the common $J$ is strictly increasing in $k$. Indeed a minimizer at the larger $k$ must have a nonzero angular derivative, otherwise angular averaging gives $u=x$ and the equation forces $p'=0$. Evaluating at this minimizer with the smaller $k$ strictly reduces energy. The minimum is concave as a function of $k^2$ since it is the infimum of affine functions.

## An angular contact observable with error control

Use the test function
$$
 g=q\frac{\sinh k(1-x)}{\sinh k},
 \qquad \| \nabla_k g\|_2^2=\frac{k\coth k}{2}.
$$
It has boundary values $q,0$ and solves the homogeneous constant-coefficient equation. Integration by parts gives $N=-\int a\nabla_k u\cdot\nabla_k g$. The term without $a-1$ vanishes because $u-x$ has zero boundary values and $g$ is harmonic in this metric, while $\int g_x=0$. Thus
$$
 N=\frac{\epsilon}{2}L_k(p)+R,\qquad
 L_k(p)=\int_0^1 p(x)\frac{k\cosh k(1-x)}{\sinh k}\,dx .
$$
With $M=\|p\|_\infty$ or any upper bound satisfying $|\epsilon|M<1$, $D=\|p q\|_2$, and $H=\|\nabla_k g\|_2$, the error obeys
$$
 |R|\le \frac{|\epsilon|^3 M^2 D H}{1-\epsilon^2 M^2}.
$$
To prove this let $P$ project orthogonally onto gradients $\nabla_k v$ of zero-boundary functions in the vector $L^2$ space. This subspace is closed by the radial Poincaré inequality. The weak equation gives $\nabla_k u=e_x-\epsilon P(pq\nabla_k u)$. In the convergent Neumann expansion of $\nabla_k u$, the coefficient of order $n\ge1$ therefore has norm at most $D M^{n-1}$. In $N$ this contributes at order $n+1$ with coefficient bounded by $D M^n H$. Translation by $\pi$ in angle sends $\epsilon$ to $-\epsilon$ and reverses $N$, so only even $n\ge2$ enter the remainder. Summing gives the bound.

The kernel also shows why contact can forget the bulk at high $k$. For $k\ge1$, $|\nabla_k g|\le C k e^{-kx}$ with an absolute $C$. Since $|p(x)|\le x\|p'\|_\infty$, $\|p q\nabla_k g\|_2=O(k^{-1/2})$. The energy bound controls $\|\nabla_k u\|_2$, so $N$ and $Q$ tend to zero. This conclusion uses the exact flux identity, without taking a nonuniform large-$k$ limit of the remainder estimate.

## A finite-amplitude pair

Set
$$
 p_\pm(x)=\tfrac18\sin(\pi x)\ \pm\sin(2\pi x),\qquad
 \epsilon=\tfrac14,\qquad k=2\pi .
$$
These are reflected profiles. Both have the same positive integrated first angular harmonic in the equilibrium weight. They cannot be interchanged by a global angle shift. Here $M\le 9/8$, $D^2=65/256$, and $H<1.78$. Direct integration gives
$$
 L_{2\pi}(\sin\pi x)=\tfrac25\coth\pi,\qquad
 L_{2\pi}(\sin 2\pi x)=\tfrac12\tanh\pi.
$$
For example, $3<\pi<22/7$ and $e^6>400$ give $\tanh\pi>399/401$. Substitution with the error bound yields $|R|<0.0193$, $N_+>0.049$, $N_-<-0.036$. Since $0<J\le1$ these one-sided bounds also hold for $Q_\pm$. The conditional fusion rule $f(\theta)=(1+q)/2$ applied once at first contact gives a fusion probability $(1+Q)/2$. The difference exceeds $0.0425$ and the fusion fluxes differ by more than $0.0425$ in these units. This rule is explicit and illustrative. Neither multiple encounters nor chemical fusion barriers are included.

## Prescribing reversals

Take any finite list of distinct positive $k_i$ and desired signs $s_i\in\{-1,1\}$. On gaps $0<x<1/2$ the antisymmetric part of the linear kernel, formed by subtracting its reflected value, is
$$
 d_i(x)=\frac{k_i\sinh[k_i(1/2-x)]}{\cosh(k_i/2)}.
$$
The functions $d_i$ are linearly independent on every open subinterval there. Analytic continuation to the midpoint and the first consecutive odd derivatives give a Vandermonde system in $k_i^2$ after nonzero column scalings. Choose any nonnegative smooth weight $\omega$ supported strictly inside the half interval and positive on a subinterval. Its Gram matrix $G_{ij}=\int_0^{1/2}\omega d_i d_j\,dx$ is positive definite. Use $b=\omega\sum_j (G^{-1}s)_j d_j$ on the half interval and extend antisymmetrically to the other half. Then $L_{k_i}(b)=s_i$.

Use profiles $p_\pm=h\pm b$ where $h$ is any smooth symmetric function vanishing at the endpoints. For sufficiently small positive $\epsilon$, the matched rate curves remain identical, and $N_+-N_-=\epsilon s_i+O(\epsilon^3)$ at each $k_i$. The desired signs of $Q_+-Q_-$ follow simultaneously. Solutions and boundary moments are continuous in $k>0$ by local uniform coercivity and the flux identity. Alternating signs force at least one crossing between every consecutive pair of increasing test points. There is no uniform claim about the size of the gaps. One may choose $h\ge|b|$ so both profiles favor registry at every gap where angular forces act. The ordering can then reverse even with no local preference for misregistry. The profiles can also be identical on whole neighborhoods of both endpoints.

## Nonconstant radial structure

For an extension, let physical gap $y$ run from zero to a fixed $Y$. Take smooth positive functions $B(y)$ and $D_y(y)$ and total weight $B(y)a(x(y),\theta)$. Put
$$
 I=\int_0^Y\frac{dy}{D_y(y)B(y)},\qquad
 x(y)=I^{-1}\int_0^y\frac{dt}{D_y(t)B(t)} .
$$
For the specific choice $D_\theta(y)=k^2/[I^2D_y(y)B(y)^2]$, substitution into the steady dissipation integral gives the previous energy divided by $I$. All fluxes scale by $1/I$, and $Q$ is unchanged. The two models still have the same radial equilibrium marginal, which can now be layered or contain a longer-range interaction. The integrated angular equilibrium marginal in physical coordinates need not match after this general change of variables. It does match if the Jacobian weight $B(y(x))\,dy/dx$ is reflection-symmetric, for example with $D_y\propto B^{-2}$. No arbitrary-mobility transfer is asserted.

For distinguishing such models, angle-resolved approach data at intermediate gaps or the angles of first contact convey information missing from scalar collision rates. The counterexample does not preclude a model retaining those data. Testing across solvents and materials still requires measured force, mobility and attachment statistics.
