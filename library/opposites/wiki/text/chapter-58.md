[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 407](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=407) · [Previous](chapter-57.md) · [Next](chapter-59.md)

# CHAPTER 58 Disturbance, Uncertainty, and Reserve

A balance can survive a specified disturbance while failing under a stronger one. A state can also lie within a preserved region while an imperfect observation leads the controller to choose an action that leaves it.

Reserve therefore belongs to a particular model, disturbance class, information condition, and task. EX09 allows these dependencies to be calculated. Building on Chapters 52 and 56–57, this chapter gives both a preserving policy and an outside impossibility result, then examines what changes when the policy receives an estimate.

<a name="section-58-1"></a>

## 58.1 Declaring the Disturbance Class

Consider the scalar divergent coordinate $\xi$ from the fixed-support model:

$$
\dot\xi=\omega_0(\xi-p)+d,\qquad
|p|\le b,\qquad |d(t)|\le D,
\qquad \omega_0>0,\ b>0,\ D\ge0.
$$

The state is initially known exactly and observed continuously. The pressure coordinate $p$ is selected by a causal controller; the current disturbance $d$ is not separately observed before that selection. Pressure may change without a rate limit. These are assumptions of the present theorem.

Take the admitted disturbances to be piecewise continuous histories on the nonnegative time axis, with finitely many discontinuities on each finite interval and the same amplitude bound $D$ throughout. In particular, constant histories $d=D$ and $d=-D$ are admitted. No total-energy, duration, or rate-of-change constraint is imposed.

One controller must work for every admitted history. Choosing a different control after being told the entire disturbance history would answer another question.

A bound need not be attained, and an available bound need not be the smallest valid bound. Here the declared class includes the extreme constant histories, which will matter for necessity as well as sufficiency.

<a name="section-58-2"></a>

## 58.2 Units and the Place Where a Disturbance Enters

The coordinates $\xi$, $p$, and $b$ have units of length. The parameter $\omega_{0}$ has units of inverse time. Consequently, $d$ and $D$ have units of length per time: they enter the equation for $\dot{\xi}$.

An acceleration bound cannot be inserted directly as $D$. If the underlying mechanical model is extended specifically to $\ddot{x}=\omega_{0}^{2}(x-p)+a_{\mathrm{ext}}$ while $\xi=x+\dot{x}/\omega_{0}$ and $\omega_{0}$ remains constant, differentiation gives $d=a_{\mathrm{ext}}/\omega_{0}$. A horizontal force $f$ on constant mass $M$ gives $d=f/(M\omega_{0})$ under those same assumptions.

Other disturbances can alter the pressure limits, the height, the observation, or the equations themselves. They require the corresponding model change. Equal numerical magnitudes in different units or different equations do not represent equal perturbations.

<a name="section-58-3"></a>

## 58.3 Deriving a Positive Preserved Interval

Seek a symmetric interval $[-r,r]$, with $r>0$. At its positive boundary, the largest outward disturbance is $d=D$, while the strongest available inward pressure choice is $p=b$. Even this choice must satisfy

$$
\omega_0(r-b)+D\le0.
$$

The negative boundary gives the same constraint. Define

$$
R=b-\frac{D}{\omega_0},\qquad
0\le D<\omega_0b,\qquad K=[-R,R].
$$

The strict upper bound gives $R>0$ and two distinct endpoints. The calculation identifies the largest possible symmetric interval boundary for this disturbance class. It still needs a whole policy and a proof that trajectories remain inside.

At $D=\omega_{0}b$, writing $R=0$ supplies no preserved singleton. At $\xi=0$, invariance of $\{0\}$ would require $p=d/\omega_{0}$. One ordinary single-valued choice made without observing the current disturbance cannot equal both $b$ and $-b$. At larger $D$, the displayed $R$ is negative and does not define a nonempty interval by $|\xi|\leq R$. No certificate at or above the threshold follows from this construction.

<a name="section-58-4"></a>

## 58.4 Specifying an Admitted Feedback

For the strict regime above, set $k=b/R$ and use

$$
p(\xi)=\max\{-b,\min\{b,k\xi\}\}.
$$

This clipped linear law is globally bounded by $b$ and globally Lipschitz. With the declared disturbance regularity, the resulting scalar differential equation has a unique solution continuing for all future times. Its growth outside the clipping region is at most linear in $|\xi|$, so finite-time escape is excluded.

Inside $K$, clipping is inactive, including at the endpoints. Define $\gamma=D/R$. Since $\omega_{0}(k-1)=D/R$, the equation there becomes

$$
\dot\xi=-\gamma\xi+d.
$$

The case $D=0$ is included: $R=b$, $k=1$, and $\gamma=0$. No division by $D$ is required. The full feedback law specifies actions away from $K$ as well, although the preservation guarantee concerns initial states in $K$.

<a name="section-58-5"></a>

## 58.5 A Trajectory Certificate

For $D>0$, the linear candidate solution is

$$
\xi(t)=e^{-\gamma t}\xi_0+
 \int_0^t e^{-\gamma(t-s)}d(s)\,ds,
\qquad
|\xi(t)|\le e^{-\gamma t}|\xi_0|
 +R(1-e^{-\gamma t}).
$$

**[Result 58.5.1](chapter-58.md#section-58-5) (G19).** The inequality uses $D/\gamma=R$. If $|\xi_{0}|\leq R$, its right side is at most $R$ for every $t\geq0$. Thus this candidate never activates clipping, solves the globally specified feedback equation, and by uniqueness is its actual solution. This establishes preservation without assuming preservation in advance.

The two boundary margins give another useful expression of the same proof. Put $h_{+}=R-\xi$ and $h_{-}=R+\xi$. Along this solution, $\gamma R=D$ yields

$$
\dot h_+=D-\gamma h_+-d\ge-\gamma h_+,\qquad
\dot h_-=D-\gamma h_-+d\ge-\gamma h_-,
\qquad
h_\pm(t)\ge e^{-\gamma t}h_\pm(0).
$$

Nonnegative initial margins remain nonnegative. For $D=0$, the disturbance is identically zero and the prescribed feedback gives $\dot{\xi}=0$, so $K$ remains invariant directly.

The conclusion has explicit quantifiers: this one feedback preserves $K$ for every initial state in $K$ and every admitted disturbance history. No probability distribution or prediction of $d$ was needed.

<a name="section-58-6"></a>

## 58.6 Preservation and Recovery

Concepts · [Recovery](appendix-i.md#term-recovery)

Preservation of $K$ does not mean convergence to $\xi=0$. For $D>0$, the admitted history $d=D$ keeps the initial state $\xi_{0}=R$ fixed at $R$. The opposite boundary has the corresponding history $d=-D$. Constant disturbances of smaller amplitude can produce nonzero interior equilibria under this feedback.

If the actual disturbance is zero while $D>0$ is the design bound, the same law gives $\xi(t)=e^{-\gamma t}\xi_{0}$. This conditional convergence does not establish convergence for every disturbance in the larger class.

At $D=0$, the selected policy $p=\xi$ leaves $\xi$ constant. In the underlying nominal EX09 model, the remaining coordinate can settle into rest at that constant pressure location, as [Chapter 56](chapter-56.md) showed. That is distinct from driving $\xi$ to the support center.

The present robust result certifies boundedness and interval preservation for $\xi$. It is not, by itself, a theorem of recovery to rest under disturbances that continue indefinitely.

<a name="section-58-7"></a>

## 58.7 An Exact Outside Limit for Robust Boundedness

Suppose $\xi_{0}>R$. Choose the admitted constant disturbance $d=D$. Every control satisfying $p\leq b$ then obeys

$$
\dot\xi\ge\omega_0(\xi-R),\qquad
\xi(t)\ge R+(\xi_0-R)e^{\omega_0t}.
$$

Hence $\xi$ grows without bound, regardless of the controller’s permitted pressure choices. For $\xi_{0}<-R$, the constant disturbance $d=-D$ gives the corresponding negative divergence using $p\geq-b$.

**[Result 58.7.1](chapter-58.md#section-58-7).** Combined with the preserving policy, this proves that $K$ is exactly the set of initial scalar states from which an admitted controller can guarantee bounded $\xi$ against the entire declared disturbance class, within $0\leq D<\omega_{0}b$. This is stronger than an inner sufficient certificate for that task.

Its exactness remains task-specific. It does not identify an exact robust resting-capture region for a richer mechanical system. Its necessity proof also uses the persistent extreme disturbances: if the allowed histories exclude them through duration or energy constraints, this argument cannot simply be transferred.

<a name="section-58-8"></a>

## 58.8 The Width and the Remaining Reserve

The relation $R=b-D/\omega_{0}$ contains three different lengths. The original half-width is $b$. The amount $D/\omega_{0}$ accounts for the declared disturbance demand. The resulting $R$ is the certified half-width.

At a particular known state $\xi\in K$, the remaining distance to the nearest boundary is

$$
m(\xi)=R-|\xi|.
$$

Every state in $K$ shares the same $R$, but its remaining margin $m$ can range from $R$ at the center to zero at an endpoint. Calling $R$ the current reserve would conceal that difference.

The trajectory bound gives $m(\xi(t))\geq e^{-\gamma t}m(\xi_{0})$ for $D>0$. This is sharp when $\xi_{0}\geq0$ and $d=D$. A positive initial margin then remains positive at every finite time but can tend to zero. The theorem does not promise a fixed positive margin indefinitely.

As $D$ approaches $\omega_{0}b$ from below, $R$ shrinks and the chosen gain $k=b/R$ increases without bound. This policy therefore combines a smaller certified interval with greater sensitivity to state errors near the threshold. It was constructed to prove invariance; no claim of optimal settling speed or practical gain selection has been established.

<a name="section-58-9"></a>

## 58.9 An Interval of Possible States

Concepts · [Policy](appendix-i.md#term-policy) · [Uncertainty](appendix-i.md#term-uncertainty)

Now suppose an observation supplies an estimate $\hat{\xi}$ and a guaranteed error radius $\varepsilon\geq0$. Its information interval is $I=[\hat{\xi}-\varepsilon,\hat{\xi}+\varepsilon]$, with the true state known to belong to $I$. Then

$$
I\subseteq K
\quad\Longleftrightarrow\quad
|\hat\xi|+\varepsilon\le R
\quad\Longleftrightarrow\quad
|\hat\xi|+\varepsilon+\frac{D}{\omega_0}\le b.
$$

This follows because the largest absolute value in $I$ is $|\hat{\xi}|+\varepsilon$. Define the interval margin $m_{I}=R-|\hat{\xi}|-\varepsilon$. It is the smallest present boundary margin among the candidate states.

The equivalence is a geometric membership test. Its truth requires the stated error bound to contain the true state; a nominal estimate or an uncalibrated confidence label does not supply that guarantee.

Even when membership holds, the earlier policy receives $\xi$, not $\hat{\xi}$. Knowing that every candidate state lies in $K$ does not reveal which exact-state action the actual state requires. A controller based on observations needs its own proof.

<a name="section-58-10"></a>

## 58.10 Why Direct Estimate Substitution Can Fail

Concepts · [Policy](appendix-i.md#term-policy)

Take $D>0$ and $0<\varepsilon<R/2$. Let the actual state be $\xi=R$ while the estimate is $\hat{\xi}=R-\varepsilon$. The information interval is $[R-2\varepsilon,R]$, entirely inside $K$, so the membership test passes.

Replace $\xi$ by $\hat{\xi}$ in the feedback. Clipping is inactive at this estimate, and the selected pressure $p=k(R-\varepsilon)=b-k\varepsilon$ is admitted. Nevertheless, with $d=D$ the actual state satisfies

$$
\dot\xi=\omega_0\bigl(R-(b-k\varepsilon)\bigr)+D
=\omega_0k\varepsilon>0.
$$

It moves outside $K$. For example, an estimator that continues to underread the true state by $\varepsilon$ produces a continuous outward vector field near this initial point, so the failure is an actual trajectory departure, not merely an isolated derivative calculation.

There is no hardware imperfection in this counterexample. The mathematical feedback was changed by replacing its argument. Nor does the counterexample prove that every controller using uncertain observations must fail.

Where an unsaturated estimate-based law $p=k\hat{\xi}$ is used, write $e=\hat{\xi}-\xi$. Its equation is

$$
\dot\xi=-\gamma\xi+d-\omega_0ke.
$$

An error bound $|e|\leq\varepsilon$ therefore contributes an additional forcing magnitude $\omega_{0}k\varepsilon$. The pressure bound must also be checked; clipping changes the equation when it becomes active. Treating this extra forcing as harmless, or substituting a larger $D$ into the old formula without redesigning and verifying the policy, supplies no theorem.

<a name="section-58-11"></a>

## 58.11 A Numerical Reserve Budget

Use $b=0.10$ m and, for the original fixed-height model, gravitational acceleration $G=9.81$ m/s² and height $h=1$ m. Then $\omega_{0}=\sqrt{G/h}\approx3.1321$ s⁻¹. With $D=0.10$ m/s, the disturbance allowance is $D/\omega_{0}\approx0.03193$ m and $R\approx0.06807$ m.

The following values are rounded for display:

| $D$ (m/s) | $\hat{\xi}$ (m) | $\varepsilon$ (m) | $R$ (m) | $m_{I}$ (m) | Interval membership |
|-----------|-----------------|-------------------|---------|-------------|---------------------|
| 0         | 0.040           | 0.010             | 0.10000 | 0.05000     | Passes              |
| 0.100     | 0.040           | 0.010             | 0.06807 | 0.01807     | Passes              |
| 0.100     | 0.060           | 0.010             | 0.06807 | −0.00193    | Fails               |

In the last row, every candidate lies within the nominal interval $[-0.10,0.10]\,\mathrm{m}$, yet some lie outside the interval preserved against the declared disturbances. In the middle row, membership passes with about 1.81 cm remaining, but the table still does not certify a feedback implementation using $\hat{\xi}$.

These are consequences of the chosen scalar model and units. They are not measured thresholds for a person or robot. Exact expressions, rather than rounded table entries, define the mathematical controller and boundary.

<!-- FIGURE_INSERT_BEGIN 26 -->

<a name="figure-26"></a>

### Figure 26. Disturbance and uncertainty consume different margins

<img src="../images/plate-26.svg" alt="Figure 26. Disturbance and uncertainty consume different margins. The full reading and scope follow this plate.">

The certified interval shrinks as the admitted disturbance grows. A bounded observation interval uses further room inside it; membership and an implementable controller remain distinct claims. $$ K=[-R,R],\quad R=b-\frac{D}{\omega_0},\qquad I=[\hat\xi-\varepsilon,\hat\xi+\varepsilon],\qquad m_I=R-|\hat\xi|-\varepsilon. $$

**Reading the figure.** The dark interval marks $K$, the upper gray segment is the unchanged candidate set $I$, and the arrow marks the nearest remaining margin. Increasing $D$ reduces $R$ while leaving this reported $I$ unchanged.

**Scope.** [Chapter 58.3](chapter-58.md#section-58-3), 58.8–58.11: $b=0.100\,$m, $\omega_0=\sqrt{9.81}\,$s$^{-1}$, $\hat\xi=0.040\,$m, $\varepsilon=0.010\,$m, and either $D=0$ or $0.100\,$m/s. The certificate assumes exact-state feedback for invariance; uncertain-state implementation is a separate problem. Displayed decimals are rounded.

\[Drawing: see [Figure 26](chapter-58.md#figure-26) in the PDF.\]

<!-- FIGURE_INSERT_END 26 -->

<a name="section-58-12"></a>

## 58.12 What the Bound Says About Uncertainty

A stochastic disturbance can also satisfy a hard amplitude bound. A random variable with unbounded support concerns a different assumption. An unbounded history need not tend toward infinite magnitude; it can have increasingly large excursions and repeated returns.

The present guarantee is pathwise across the admitted bounded histories. The bound alone assigns no probabilities to their occurrence. A probabilistic claim would additionally require a probability law and a specified event over a specified time horizon.

A conservative $D$ can shrink the certified region unnecessarily for the actual disturbance family. Conversely, a bound that is valid only on a finite interval supports only that interval’s application of the argument. Changes in disturbance structure, sensing accuracy, and input authority should each appear explicitly in the revised certificate.

Barrier-function methods provide a broader framework linking preservation of sets to inequalities enforced by admitted feedback. Robust versions retain the structure of uncertainty when formulating those inequalities.\[22,23\] The two affine margins above give a direct scalar instance of that style of reasoning; the proof here does not require an optimization solver.

<a name="section-58-13"></a>

## 58.13 Reserve Through Time

Reserve quantifies the room between these opposing demands. Greater disturbance allowance consumes some available width; greater present state uncertainty consumes another part of the membership budget. Their additive appearance here follows from this scalar linear model and interval geometry. It is not a universal law that every kind of uncertainty subtracts from every capacity in the same units.

An interval that fits inside $K$ describes the present. Whether it remains suitable while an estimate is held, an observation is delayed, or a pressure command is updated intermittently depends on the evolution during that gap.

SOURCE NOTES

\[22\] Aaron D. Ames, Xiangru Xu, Jessy W. Grizzle, and Paulo Tabuada, “Control Barrier Function Based Quadratic Programs for Safety Critical Systems,” arXiv:1609.06408, version 2, 2016. <https://arxiv.org/abs/1609.06408>. Framework reference for set invariance, control barrier inequalities, and their integration with control objectives.

\[23\] Anil Alan, Tamas G. Molnar, Aaron D. Ames, and Gábor Orosz, “Parameterized Barrier Functions to Guarantee Safety under Uncertainty,” arXiv:2303.11385, 2023. <https://arxiv.org/abs/2303.11385>. Framework reference for uncertainty-dependent robust barrier conditions. The scalar interval, feedback, and exact boundedness argument in this chapter are derived explicitly above.
