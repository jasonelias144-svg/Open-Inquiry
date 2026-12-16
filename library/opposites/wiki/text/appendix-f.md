[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 1044](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=1044) · [Previous](appendix-e.md) · [Next](appendix-g.md)

# APPENDIX F Dynamics, Stability, and Control: Reference Models

<a name="section-f-1"></a>

## F.1 Read a model with its continuation conditions

A dynamic reference entry retains its state, time variable, parameters, initial data, available inputs, observation rule, and perturbation class. It also names the target: a fixed point, a periodic orbit, a bounded set, or eventual rest somewhere within an admitted region.

Discrete time $n\in \mathbb{N}_{0}$ counts updates; continuous time $t\geq0$ measures a declared time coordinate. A physical interpretation of one update requires its sampling convention.

An equilibrium remains fixed under every admitted time evolution. Lyapunov stability means sufficiently small initial perturbations remain small for all future times in the chosen metric. Attraction means approach to the target; asymptotic stability requires both. Forward invariance means that trajectories starting in a set remain there. These claims answer different questions.

The entries below are exact results for stipulated equations and controls. Their mathematical status remains attached to those conditions.

Use Chapters 50–60 and 118.

<a name="section-f-2"></a>

## F.2 Immediate scalar feedback

Let $x_{n},r\in \mathbb{R}$, with fixed reference $r$ and error $e_{n}=x_{n}-r$. Admit every real increment $u_{n}$, observe the current error exactly, and choose $u_{n}=-ke_{n}$ for a fixed dimensionless gain $k\in \mathbb{R}$. With $x_{n+1}=x_{n}+u_{n}$,

$$
e_{n+1}=(1-k)e_n,\qquad
e_n=(1-k)^n e_0\quad(n\ge1).
$$

The initial value $e_{0}$ is specified separately. There is no additional input bound, delay, measurement error, or disturbance in this construction.

For $e_{0}\ne0$:

| Gain    | Error behavior                      |
|---------|-------------------------------------|
| $k<0$   | Same-sign unbounded growth          |
| $k=0$   | Unchanged nonzero error             |
| $0<k<1$ | Same-sign decay to zero             |
| $k=1$   | Zero after one update               |
| $1<k<2$ | Alternating decay to zero           |
| $k=2$   | Alternation with constant magnitude |
| $k>2$   | Alternating unbounded growth        |

Zero remains zero for every gain. With the usual absolute-value distance, the zero equilibrium is Lyapunov stable exactly for $0\leq k\leq2$ and globally asymptotically stable exactly for $0<k<2$. The two boundary gains preserve small magnitudes without attracting nonzero starts.

The proof follows from $|e_{n}|=|1-k|^{n}|e_{0}|$. Equivalently, for $V(e)=e^{2}$,

$$
V(e_{n+1})-V(e_n)=k(k-2)e_n^2.
$$

Opposing the current error therefore does not ensure reduction: $k=3$ sends 1 to −2, then 4.

For $0<|1-k|<1$, convergence generally takes infinitely many updates, although every positive tolerance is eventually reached. Gain one is the separate finite-arrival case.

Use Chapters 51.2–51.6 and 52.4.

<a name="section-f-3"></a>

## F.3 A one-update observation delay

Retain the same additive plant but choose $u_{n}=-ke_{n-1}$. Supply both $e_{-1}$ and $e_{0}$ as initial history. The state is now $s_{n}=(e_{n},e_{n-1})$, with

$$
e_{n+1}=e_n-ke_{n-1},\qquad
s_{n+1}=A_ks_n,\qquad
A_k=\begin{pmatrix}1&-k\\1&0\end{pmatrix}.
$$

Use Euclidean distance on the pair space $\mathbb{R}^{2}$. Its characteristic equation and roots are

$$
\zeta^2-\zeta+k=0,\qquad
\zeta_\pm=\frac{1\pm\sqrt{1-4k}}2.
$$

Every initialized pair decays to zero exactly when $0<k<1$. For $0<k<1/4$, both roots lie in $(0,1)$. At $k=1/4$, the repeated-root form $(A+Bn)2^{-n}$ still decays. For $1/4<k<1$, the conjugate roots have modulus $\sqrt{k}<1$.

The zero pair is Lyapunov stable for $0\leq k\leq1$. At $k=0$, residual current error can persist. At $k=1$, write $D_{1}(a,b)=(a-b,a)$; then

$$
D_1^3=-I_2,\qquad D_1^6=I_2,\qquad
Q(a,b)=a^2-ab+b^2,\quad Q(D_1(a,b))=Q(a,b).
$$

This positive-definite conserved quantity establishes bounded persistence, not attraction. Outside $[0,1]$, growing modes exist.

Even inside the decay range, the current-error magnitude need not decrease at every step. At $k=1/8$, history $e_{-1}=24$, $e_{0}=1$ gives $e_{1}=-2$ before eventual decay. At $k=1$, $D_{1}(0,1)=(-1,0)$: a zero current error does not make the delayed state stationary.

The open decay range has narrowed from $(0,2)$ to $(0,1)$ for this specified one-update delay. This comparison retains the update and initialization conventions.

Use Chapter 51.7–51.9.

<!-- FIGURE_INSERT_BEGIN 110 -->

<a name="figure-110"></a>

### Figure 110. One delayed observation changes the stability range

<img src="../images/plate-110.svg" alt="Figure 110. One delayed observation changes the stability range. The full reading and scope follow this plate.">

The same additive plant and gain lead to different continuation rules when the controller uses the current error or an error from the previous update. $$ \text{Immediate: }e_{n+1}=(1-k)e_n,\qquad \text{Delayed: }e_{n+1}=e_n-ke_{n-1}. $$

**Reading the figure.** At $k=1$, immediate feedback reaches zero in one update. With delayed history $e_{-1}=0$, $e_0=1$, the error returns in a six-step cycle. Equal gain does not imply equal stability when the observation contract changes.

**Scope.** Appendix F.2–F.3. Exact scalar additive models, real increments with no saturation or disturbance. Immediate initial data are $e_0$; the delayed system requires the pair $(e_{-1},e_0)$. For these models, asymptotic attraction holds for $0<k<2$ and $0<k<1$, respectively.

\[Drawing: see [Figure 110](appendix-f.md#figure-110) in the PDF.\]

<!-- FIGURE_INSERT_END 110 -->

<a name="section-f-4"></a>

## F.4 An exact sign report can hide three regimes

EX05 uses $F_{a}(e)=-ae$ on $\mathbb{R}$, with $a>0$, and $h(e)=\operatorname{sign}(e)$, including $h(0)=0$. On $Y=\{-1,0,1\}$, let $T(s)=-s$. Then

$$
h\circ F_a=T\circ h,\qquad
h(F_a^n(e))=T^n(h(e)).
$$

This is an exact deterministic report. Every nonzero sign alternates, while the fine magnitude is $a^{n}|e_{0}|$. It decays for $a<1$, persists for $a=1$, and grows for $a>1$.

The same two-label recurrence therefore accompanies convergence, constant-amplitude alternation, or divergence. For a nonzero fine start, the full state has period two only at $a=1$. Predicting the report does not recover the discarded magnitude.

Use Chapters 30, 45, and 51; EX05.

<a name="section-f-5"></a>

## F.5 An attracting circle with a persistent phase

On $\mathbb{C}$ with Euclidean distance, take fixed $\mu,g,\omega>0$ and

$$
\dot z=[\mu-g|z|^2+i\omega]z.
$$

If $z$ has amplitude units, $\mu$ and $\omega$ have units of inverse time, while $g$ has units of inverse time per amplitude squared. For $z\ne0$, use $z=r \exp(i\theta)$, with phase modulo $2\pi$:

$$
\dot r=\mu r-gr^3,\qquad
\dot\theta=\omega,\qquad
r_*=\sqrt{\mu/g}.
$$

For $q_{0}=r_{0}^{2}>0$ and $q_{*}=\mu/g$, the exact forward solution is

$$
r(t)^2=\frac{q_*}{1+(q_*/q_0-1)e^{-2\mu t}},
\qquad
\theta(t)=\theta_0+\omega t.
$$

Every positive radius approaches $r_{*}$. The circle $\Gamma=\{z:|z|=r_{*}\}$ is an asymptotically stable periodic orbit, with basin $\mathbb{C}\setminus\{0\}$ and fundamental period $2\pi/\omega$. Its distance is $d(z,\Gamma)=||z|-r_{*}|$. The origin is a separate unstable equilibrium; phase is undefined there.

Attraction to $\Gamma$ does not restore a prescribed timing. Against $z_{\mathrm{ref}}(t)=r_{*}\exp(i\omega t)$, an initial phase offset $\eta$ gives

$$
\lim_{t\to\infty}|z(t)-z_{\mathrm{ref}}(t)|
=2r_*|\sin(\eta/2)|.
$$

The radius recovers while that offset persists. An off-circle trajectory approaches periodic motion without becoming exactly periodic in finite time.

Use Chapters 52–53; EX07.

<a name="section-f-6"></a>

## F.6 Two coupled phases

Take $\theta_{1},\theta_{2}$ modulo $2\pi$, fixed natural frequencies $\omega_{1},\omega_{2}>0$, and $K>0$:

$$
\dot\theta_1=\omega_1+K\sin(\theta_2-\theta_1),\qquad
\dot\theta_2=\omega_2+K\sin(\theta_1-\theta_2).
$$

Phases are dimensionless; $\omega_{i}$ and $K$ have units of inverse time. Use circular distance for relative phase. On continuous real lifts, define $\Delta=\theta_{1}-\theta_{2}$, $\delta=\omega_{1}-\omega_{2}$, $\varphi=(\theta_{1}+\theta_{2})/2$, and $\Omega=(\omega_{1}+\omega_{2})/2$. Then

$$
\dot\Delta=\delta-2K\sin\Delta,\qquad
\dot\varphi=\Omega.
$$

The lift fixes the meaning of $\varphi$; it need not define a global angular coordinate on the torus.

For $|\delta|<2K$, the two fixed relative phases modulo $2\pi$ are

$$
\Delta_s=\arcsin\!\left(\frac{\delta}{2K}\right),\qquad
\Delta_u=\pi-\Delta_s.
$$

The derivative $-2K \cos\Delta$ is negative at $\Delta_{s}$ and positive at $\Delta_{u}$. Thus $\Delta_{s}$ is locally asymptotically stable and $\Delta_{u}$ is unstable. Every initial relative phase except the unstable fixed phase converges to $\Delta_{s}$ modulo $2\pi$. An exactly initialized unstable fixed phase remains locked.

The local recovery rate is $\kappa=\sqrt{4K^{2}-\delta^{2}}$. It tends to zero near the locking boundary, so the strict locking condition supplies no uniform rapid-recovery bound across that parameter range.

At $|\delta|=2K$, a fixed phase exists but requires separate nonlinear analysis. For $\delta=2K$ and $u=\Delta-\pi/2$, $\dot{u}=2K(1-\cos u)$: the fixed point attracts from one side and repels from the other. It is not Lyapunov stable on the circle. For $|\delta|>2K$, there is no fixed relative phase.

At exact locking, both actual phase rates equal $\Omega$; their natural frequencies can still differ. This phase-only model has no amplitude variable.

Use [Chapter 54](chapter-54.md); EX08.

<a name="section-f-7"></a>

## F.7 Nominal support and asymptotic capture

EX09 stipulates a planar point mass at fixed height $h>0$ above stationary level ground, gravity $G>0$, and a fixed support region $[-b,b]$, with $b>0$. The state is $(x,v)\in \mathbb{R}^{2}$. A pressure coordinate $p(t)$ may be selected within $|p|\leq b$, with piecewise continuous histories and no pressure-rate limit. Contact is assumed to realize the required zero-moment force.

Define $\omega_{0}=\sqrt{G/h}$. The equations and capture coordinate are

$$
\dot x=v,\qquad
\dot v=\omega_0^2(x-p),\qquad
\xi=x+\frac v{\omega_0},\qquad
\dot\xi=\omega_0(\xi-p).
$$

$x,p,b,\xi$ have units of length; $v$ has units of length per time; $\omega_{0}$ has units of inverse time.

Nominal capture means an admitted pressure history makes $(x,v)$ approach some $(c,0)$, with $c\in[-b,b]$, under this fixed-support model and without additional state constraints.

If $|\xi_{0}|\leq b$, choose the constant pressure $c=\xi_{0}$. The exact solution is

$$
x(t)=c+(x_0-c)e^{-\omega_0t},\qquad
v(t)=-\omega_0(x_0-c)e^{-\omega_0t}.
$$

It approaches rest at $c$. Except for an already resting start, this is asymptotic capture rather than finite-time arrival.

Necessity follows from the integrating-factor identity. Any captured trajectory must satisfy

$$
\xi_0=\omega_0\int_0^\infty e^{-\omega_0s}p(s)\,ds.
$$

The weights integrate to one and $|p|\leq b$, so $|\xi_{0}|\leq b$. Nominal capture is therefore possible exactly on the full-state strip $|x+v/\omega_{0}|\leq b$.

Position alone does not determine membership in this strip. Nor does selecting one constant pressure stabilize arbitrary state perturbations: $\xi-p$ grows exponentially unless it initially vanishes.

Use Chapters 56–57; EX09.

<a name="section-f-8"></a>

## F.8 Disturbance reserve under an explicit feedback

Now stipulate the scalar model

$$
\dot\xi=\omega_0(\xi-p)+d,\qquad |p|\le b,\qquad |d(t)|\le D.
$$

Admit piecewise continuous disturbances, including persistent constants $\pm D$. The controller observes $\xi$ exactly and continuously, does not separately observe the current disturbance before selecting $p$, and can change pressure without a rate limit.

$d$ and $D$ have units of length per time because they enter $\dot{\xi}$. If an underlying extension instead adds acceleration $a_{\mathrm{ext}}$ to $\ddot{x}$, then $d=a_{\mathrm{ext}}/\omega_{0}$. An acceleration bound $A$ consequently corresponds to $D=A/\omega_{0}$ and a reserve term $A/\omega_{0}^{2}$.

For $0\leq D<\omega_{0}b$, set

$$
R=b-\frac D{\omega_0}>0,\qquad
K=[-R,R],\qquad
p(\xi)=\max\{-b,\min\{b,(b/R)\xi\}\}.
$$

The clipped law is globally Lipschitz and gives unique global forward solutions for the declared disturbances. Inside $K$, clipping is inactive. With $\gamma=D/R$, the equation becomes $\dot{\xi}=-\gamma\xi+d$. For $D>0$,

$$
|\xi(t)|\le e^{-\gamma t}|\xi_0|
+R(1-e^{-\gamma t})\le R
\qquad(|\xi_0|\le R).
$$

This bound keeps the candidate solution inside the unclipped region and proves invariance under the globally specified feedback. For $D=0$, $d=0$ and $p=\xi$ inside $K$ give $\dot{\xi}=0$ directly.

Invariance does not imply convergence to zero: $d=D$ keeps $\xi_{0}=R$ at $R$. If the actual disturbance is zero while the design bound $D>0$ remains fixed, the same policy instead gives exponential decay.

For $\xi_{0}>R$, the admitted disturbance $d=D$ forces every admissible controller to satisfy $\xi(t)\geq R+(\xi_{0}-R)\exp(\omega_{0}t)$. The reflected argument applies below $-R$. Thus $K$ is exactly the scalar initial-state set from which boundedness can be guaranteed against this entire disturbance class.

At $D=\omega_{0}b$, substituting $R=0$ does not produce a preserved singleton: holding $\xi=0$ would require $p=d/\omega_{0}$ for both unobserved extreme disturbances. For larger $D$, the displayed radius is negative. The strict-domain result remains attached to its control and observation assumptions.

Use [Chapter 58](chapter-58.md); EX09.

<a name="section-f-9"></a>

## F.9 An uncertainty interval does not implement a controller

Suppose a report supplies $\hat{\xi}$ and a guaranteed error bound $\varepsilon\geq0$. The possible-state interval is $I=[\hat{\xi}-\varepsilon,\hat{\xi}+\varepsilon]$. Its membership test is

$$
I\subseteq K
\iff |\hat\xi|+\varepsilon\le R.
$$

This establishes where every candidate lies. The feedback in §F.8 still receives the actual $\xi$.

Directly substituting the estimate can defeat invariance. For $D>0$, take $0<\varepsilon<R/2$, actual $\xi=R$, and $\hat{\xi}=R-\varepsilon$. The information interval $[R-2\varepsilon,R]$ lies inside $K$. Yet $p=(b/R)\hat{\xi}$ with $d=D$ gives $\dot{\xi}=\omega_{0}(b/R)\varepsilon>0$ at the boundary.

An observation-based policy needs its own evolution and proof. A valid state enclosure and an admissible input alone do not supply that proof.

Use Chapter 58.9–58.10.

<a name="section-f-10"></a>

## F.10 A specified observation gap and handover

At time zero, assume $|\xi(0)-\hat{\xi}|\leq\varepsilon$ and hold $p(t)=\hat{\xi}$, requiring $|\hat{\xi}|\leq b$. Keep the estimate fixed during the gap. At time $\tau$, a current exact observation and the continuous exact-state feedback of §F.8 become available immediately and continue afterward.

During the hold, $e=\xi-\hat{\xi}$ satisfies $\dot{e}=\omega_{0}e+d$. Its possible interval has center $\hat{\xi}$ and half-width

$$
w(t)=\varepsilon e^{\omega_0t}
+\frac D{\omega_0}(e^{\omega_0t}-1).
$$

When every initial error in $[-\varepsilon,\varepsilon]$ and every stated bounded disturbance are admitted, this interval is exact: its endpoints use the extreme initial errors and constant disturbances of matching sign.

All candidates remain in $K$ through the gap and enter the preserved regime at handover exactly when

$$
|\hat\xi|+w(\tau)\le R.
$$

The endpoint test also covers earlier times because $w$ is nondecreasing. Continued preservation then uses the specified exact-state feedback, rather than the fact that one exact measurement arrived.

Put $H=R-|\hat{\xi}|$ and $a=D/\omega_{0}$. If $\varepsilon+a>0$ and $H\geq \varepsilon$, the permitted gap is

$$
0\le\tau\le
\frac1{\omega_0}
\log\!\left(\frac{H+a}{\varepsilon+a}\right).
$$

The logarithm’s argument is dimensionless. If $H<\varepsilon$, even the initial interval fails the test. Equality $H=\varepsilon$ permits only $\tau=0$ in this nondegenerate case.

If $\varepsilon=D=0$, the half-width remains zero and this test imposes no finite deadline, provided $|\hat{\xi}|\leq R$. Otherwise uncertainty or disturbance grows during the hold.

This time budget belongs to the declared hold, information class, and handover. Replacing $R$ by $b$ tests nominal capture membership if future disturbances cease; it does not retain the continuing-disturbance guarantee.

Use [Chapter 59](chapter-59.md); EX09.

<a name="section-f-11"></a>

## F.11 Preserve the status of the result

| Result type                | What must remain attached                                        |
|----------------------------|------------------------------------------------------------------|
| Exact solution or identity | Equation, domain, parameters, and initial data                   |
| Stability and attraction   | Metric, target, perturbations, and basin                         |
| Robust preservation        | One admitted policy and its quantified disturbance class         |
| Static optimum             | Objective and admissible comparison class                        |
| Numerical simulation       | Algorithm, step convention, finite horizon, and error assessment |

A static optimum does not by itself establish a dynamic route to that configuration. A numerical trajectory illustrates the chosen calculation; finite agreement does not replace an all-initial-state or all-disturbance proof.

The scalar gain, delayed history, radial phase, capture coordinate, disturbance entry, and observation contract each determine which conclusion follows. A compressed reference remains useful when those conditions survive with the equations.\[F1\]

SOURCE NOTE

\[F1\] The reference develops this book’s Chapters 50–60 and the shared EX05, EX07, EX08, and EX09 models. Selected derivations were checked for gain boundaries, delayed initialization and conserved quadratic form, radial recovery, relative-phase conventions, exact nominal capture, disturbance units, the preserving feedback, estimate substitution, and the held-observation interval. The equations are stipulated models and conditional mathematical results. No new empirical control, biomechanical, or universal response-time result is asserted.
