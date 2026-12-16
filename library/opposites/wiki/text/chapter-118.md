[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 892](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=892) · [Previous](chapter-117.md) · [Next](chapter-119.md)

# CHAPTER 118 Invariance, Universality, and Stability

A quantity can remain unchanged under a transformation while the state moves without bound. A family of models can share a qualitative behavior while selecting different amplitudes. A target can be stable without attracting nearby states, and an attracting orbit can retain a phase difference.

These findings concern different comparisons. The word unchanged needs an operation; shared needs a class; stable needs an evolution, target, distance, and perturbation question.

This chapter gathers those requirements around the product and oscillation examples already developed. It then adds estimates showing how parameter margins and continuing disturbances affect the scope of a recovery claim.

<a name="section-118-1"></a>

## 118.1 State What Is Preserved and under Which Operation

Concepts · [Invariant](appendix-i.md#term-invariant)

Let $T$ be a declared state transformation, $I$ an observable, and $\Phi_{t}$ a specified forward evolution. Several familiar preservation statements have different forms:

| Statement                 | Required relation             | What it concerns                                   |
|---------------------------|-------------------------------|----------------------------------------------------|
| Observable invariance     | $I(Tx)=I(x)$                  | A report under the selected transformation         |
| Conservation              | $I(\Phi_{t}(x))=I(x)$         | A quantity along the actual evolution              |
| Forward-invariant set $A$ | $\Phi_{t}(A)\subseteq A$      | States that remain within a set                    |
| Symmetry of the dynamics  | $\Phi_{t}(Tx)=T(\Phi_{t}(x))$ | Compatibility of the transformation with evolution |

Each relation is asserted on specified admitted points and, where applicable, all admitted forward times. One equation does not supply the others automatically.

In the cycle model below, rotations preserve radius and commute with the dynamics. Radius nevertheless changes along most trajectories. Invariance under rotations and conservation during evolution are distinct claims.

An invariant set can contain continuing motion. Its members need not be fixed points. A useful account records which object is preserved: a value, set, relation, or dynamical rule.

<a name="section-118-2"></a>

## 118.2 Keep the Invariant Separate from the Full Configuration

On positive ordered pairs, define the compensated scaling and product report

$$
T_c(x,y)=(cx,y/c),\qquad c>0,
\qquad I(x,y)=xy.
$$

The product is invariant because $(cx)(y/c)=xy$. If a chosen $c>1$ is repeatedly applied, the states are $(c^{n}x,c^{-n}y)$. The first coordinate grows without bound while the second approaches zero.

The same positive finite product remains throughout. It neither bounds both coordinates nor recovers their separate values. The product level is unbounded in the ordinary geometry of the positive quadrant.

An invariant can still help establish stability when its levels control the relevant distance. Chapter 30’s orthogonal-map example preserves the norm, directly bounding distance from zero. The product example lacks that control.

The useful question is therefore how the invariant constrains the state in the selected geometry. Its existence alone does not settle stability or restoration.

<a name="section-118-3"></a>

## 118.3 Name What Is Shared Across the Model Family

Concepts · [Universal](appendix-i.md#term-universal)

A universality claim needs a declared family and a specified shared feature: a value, relation, limiting exponent, normalized form, or qualitative property. For a proposed common scalar value, one precise assertion is $J(\lambda)=C$ for every admitted model parameter $\lambda$ in a stated class $\Lambda$.

The scope belongs to the result. Constancy under a transformation within one model does not establish constancy under every parameter change across models.

The linked family $a(t)=At$ and $b(t)=B/t$ has product $AB$ at every positive $t$. Changing $t$ preserves that product. Allowing $A$ and $B$ to vary independently changes it. The invariant within each family is not a common raw value across all such families.

Normalizing by $AB$ gives one throughout. As Chapters 113–114 showed, the reference then retains the amplitude information removed from the normalized report. A common normalized value can be valid without establishing a common unnormalized magnitude.

Robustness asks whether a stated property or acceptable performance persists under declared variations. It need not require exact numerical constancy. A stable orbit can persist while its radius changes, as the following model demonstrates.

<a name="section-118-4"></a>

## 118.4 Distinguish Stability from Attraction

For a total discrete evolution $F:X\to X$ on a state carrier with a declared metric, let $p$ be a fixed point. Lyapunov stability means

$$
\forall\varepsilon>0\ \exists\delta>0:\quad
d(x_0,p)<\delta
\ \Longrightarrow\ 
d(F^n(x_0),p)<\varepsilon
\quad\text{for all }n\ge0.
$$

Every sufficiently small admitted initial perturbation must remain small at every later stage. The analogous continuous-time condition uses all real $t\geq0$ and a forward evolution defined on those times.

Local attraction requires a neighborhood of initial states whose distances from $p$ tend to zero. Asymptotic stability requires both stability and local attraction. Eventual convergence and control of intermediate excursions are separate requirements, as Chapter 52’s counterexample established.

For a closed invariant target set $A$, replace distance to $p$ by distance to $A$. Attraction to a set need not select one member or restore a prescribed timing along a periodic orbit.

These definitions concern initial perturbations under fixed dynamics. Parameter changes and continuing disturbances require additional questions and bounds.

<a name="section-118-5"></a>

## 118.5 Use a Coarse Recurrence as a Control

Return to the real update and sign report from Chapters 30 and 51:

$$
e_{n+1}=-ae_n,\qquad a>0,
\qquad e_n=(-a)^n e_0,
\qquad |e_n|=a^n|e_0|.
$$

For every nonzero start, the sign alternates at each step. The magnitude and stability classification differ:

| Parameter | Magnitude behavior  | Zero in ordinary distance |
|-----------|---------------------|---------------------------|
| $0<a<1$   | Tends to zero       | Stable and attracting     |
| $a=1$     | Remains constant    | Stable, not attracting    |
| $a>1$     | Grows without bound | Unstable                  |

For $a\leq1$, the initial distance bounds every later distance. For $a<1$, $a^{n}$ tends to zero. For $a>1$, any nonzero start eventually exceeds a fixed distance bound, however small it began.

The shared sign pattern does not determine full-state stability. Nor is sign itself conserved: its report follows a two-step cycle. The observable and the claim about its behavior must remain explicit.

<a name="section-118-6"></a>

## 118.6 Recover a Stable Orbit Without Fixing Its Moving State

Use a dimensionless version of EX07’s declared complex model:

$$
\dot z=(\mu-g|z|^2+i\omega)z,
\qquad\mu,g,\omega>0.
$$

For positive radius $r=|z|$, its equations are $\dot{r}=r(\mu-gr^{2})$ and $\dot{\theta}=\omega$. Put $r_{*}=\sqrt{\mu/g}$ and $\Gamma=\{z:|z|=r_{*}\}$.

Below $r_{*}$, radius increases; above it, radius decreases. Uniqueness prevents crossing the constant-radius solution, so $r$ stays between its initial value and $r_{*}$. The exact solution in §50.7 supplies forward existence and convergence $r\to r_{*}$ for every positive initial radius.

Consequently,

$$
d(z(t),\Gamma)=|r(t)-r_*|
\le |r(0)-r_*|,
\qquad d(z(t),\Gamma)\longrightarrow0.
$$

An initial distance smaller than $\min(\varepsilon,r_{*}/2)$ excludes the origin and remains smaller than $\varepsilon$. This proves stability of $\Gamma$ as a set and attraction from every nonzero initial state. On the circle, phase continues at rate $\omega$, so no point there is an equilibrium. The orbit’s period is $2\pi/\omega$.

The origin is a separate equilibrium and is unstable in this positive-$\mu$ model, as §52.7 proved. Bounded trajectories throughout the model do not establish stability of every state.

<a name="section-118-7"></a>

## 118.7 Compare the Orbit’s Values Across Its Parameter Family

Concepts · [Universal](appendix-i.md#term-universal)

The existence of an attracting circle holds throughout the declared positive-parameter family. Its numerical radius and period need not be shared:

| $(\mu,g,\omega)$ | Attracting radius $\sqrt{\mu/g}$ | Period $2\pi/\omega$ |
|------------------|----------------------------------|----------------------|
| $(1,1,1)$        | 1                                | $2\pi$               |
| $(4,1,1)$        | 2                                | $2\pi$               |
| $(1,1,2)$        | 1                                | $\pi$                |

Holding $\omega$ fixed gives a common period while $\mu$ or $g$ changes. Enlarging the comparison to varying $\omega$ removes that common value. The allowed parameter variations determine the scope.

The orbit’s existence and attraction are shared qualitative properties. Its amplitude depends on $\mu/g$. Exact parameter-independent amplitude and persistence of an attracting orbit are therefore different assertions.

The positivity conditions matter. At $\mu=0$ with $g>0$, $\dot{r}=-gr^{3}$ has no positive constant-radius solution. At $\omega=0$, points of the positive-radius circle are stationary rather than traversing a periodic orbit. Extending the family requires checking these changed cases.

<!-- FIGURE_INSERT_BEGIN 89 -->

<a name="figure-89"></a>

### Figure 89. The attracting shape need not have one amplitude

<img src="../images/plate-89.svg" alt="Figure 89. The attracting shape need not have one amplitude. The full reading and scope follow this plate.">

A family of dynamical systems can share the existence of an attracting periodic orbit while assigning different sizes to that orbit. Radial recovery does not restore a specific phase on it. $$ \dot z=(\mu-g|z|^2+i\omega)z,\quad r_*=\sqrt{\mu/g},\quad T=\frac{2\pi}{\omega}, \qquad \mu,g,\omega>0. $$

**Reading the figure.** The two circles attract radial trajectories starting with $r>0$, but their radii are $1$ and $2$. Both have the same physical period here because $\omega=1$. The normalized radial equation is shared, while the normalized angular speed remains parameter dependent.

**Scope.** Chapter 118.6–118.8. The diagram is schematic in its inward/outward arrows; the existence and radial attraction of each circle follow from the declared differential equation. Orbit attraction is not convergence to one timed phase, nor a universal amplitude claim.

\[Drawing: see [Figure 89](chapter-118.md#figure-89) in the PDF.\]

<!-- FIGURE_INSERT_END 89 -->

<a name="section-118-8"></a>

## 118.8 Retain the Parameters Left After Normalization

Concepts · [Normalization](appendix-i.md#term-normalization) · [Universal](appendix-i.md#term-universal)

**[Result 118.8.1](chapter-118.md#section-118-8) (G22).** Normalize radius by $r_{*}$ and time by $\mu$. With $u=r/r_{*}$ and $\tau=\mu t$, the equations become

$$
\frac{du}{d\tau}=u(1-u^2),
\qquad
\frac{d\theta}{d\tau}=\frac\omega\mu.
$$

The normalized radial equation is shared throughout the positive family, and its attracting radius is one. The full normalized evolution still contains $\omega/\mu$. Amplitude normalization and time rescaling have not made every model identical.

Recovery also retains its target. Two points on $\Gamma$ with phase difference $\Delta\theta$ keep the separation $2r_*|\sin(\Delta \theta/2)|$ while advancing at the same angular rate. Their distances to $\Gamma$ are zero throughout, but their timed states do not converge to one another.

Attraction to the orbit therefore establishes radial recovery without selecting a former phase. A stronger synchronization or phase-restoration claim needs a rule that controls that difference.

<a name="section-118-9"></a>

## 118.9 Distinguish Parameterwise Attraction from a Uniform Recovery Rate

Concepts · [Universal](appendix-i.md#term-universal)

For every fixed $0<a<1$ in the scalar model, the error tends to zero. Across a bounded parameter range $0<a\leq \rho<1$, one estimate works throughout:

$$
|e_n|\le\rho^n|e_0|.
$$

For bounded initial errors $|e_{0}|\leq M$, the same sufficiently large $n$ makes $\rho^{n}M$ smaller than any prescribed positive tolerance. The margin between $\rho$ and one supplies uniform control of the recovery time.

Over the entire open range $0<a<1$, there is no such uniform convergence from $e_{0}=1$. At every fixed finite $n$, $a^{n}$ approaches one as $a$ approaches one. Its supremum over that range is therefore one.

Stability of zero still has the common choice $\delta=\varepsilon$ throughout that family. What fails is a uniform time to reduce the initial error by a chosen factor. Stability, attraction for each parameter, and a uniform rate must be distinguished.

<a name="section-118-10"></a>

## 118.10 Bound Continuing Disturbances Explicitly

Now add disturbances to the scalar model: $e_{n+1}=-ae_{n} + \eta_{n}$. Assume $0<a\leq \rho<1$ and $|\eta_{n}|\leq\varepsilon$ for every $n$, with $\varepsilon\geq0$. Iterating the recurrence and bounding its geometric sum gives

$$
\left|e_n\right|
\le\rho^n|e_0|
+\varepsilon\frac{1-\rho^n}{1-\rho}.
$$

The bound holds for every disturbance sequence satisfying the assumption. Its limiting allowance is $\varepsilon/(1-\rho)$. Continuing bounded disturbances can therefore support a small-error guarantee without guaranteeing return to exactly zero.

For a constant positive disturbance $\eta_{n}=\varepsilon$, the fixed error is $\varepsilon/(1+a)$. The margin dependence of the general bound can also be attained: with $e_{0}=0$ and $\eta_{n}=(-1)^{n+1}\varepsilon$, the magnitude is $\varepsilon(1-a^{n})/(1-a)$.

These are results for declared additive disturbances. Changing a parameter, delaying an action, or perturbing a phase defines another problem. A robustness claim states which changes are covered and which performance bound survives them.

<a name="section-118-11"></a>

## 118.11 Transport the Distance as Well as the Dynamics

Concepts · [Metric](appendix-i.md#term-metric)

Let $\chi:X\to X'$ be a bijection. If dynamics and target are transported, define the new metric by

$$
d'(\chi(x),\chi(y))=d(x,y).
$$

Distances along corresponding trajectories then agree exactly. Stability, attraction, and the associated bounds transfer under this complete correspondence.

Adopting a new ordinary coordinate distance can change a numerical rate. Write the old scalar state as $x$ and use the real coordinate $y=x^{3}$. The update $x\mapsto-ax$ becomes $y\mapsto-a^{3}y$. In ordinary absolute distance, its displayed decay factor is $a^{3}$ rather than $a$. The underlying update count has not changed.

The distinction also applies to time rescaling. A rate per normalized time unit must be translated before comparison with a rate in another clock. State coordinates, metrics, time conventions, and parameter references belong with quantitative recovery claims.

<a name="section-118-12"></a>

## 118.12 Keep the Scope Beside the Conclusion

For an invariant, retain the observable and transformations. For conservation, identify the actual evolution. For universality, name the model class, allowed parameter variations, shared feature, and normalization conventions.

For stability, retain the dynamics, state carrier, target, metric, forward-existence assumptions, and admitted initial perturbations. For robustness, add the parameter or disturbance class, performance criterion, and any margin needed for a uniform estimate.

These records allow strong results without making one achievement stand for another. A conserved product, a common normalized equation, an attracting orbit, and a disturbance bound can all be valid while answering different questions.\[118\]

[Chapter 119](chapter-119.md) turns to controls, counterexamples, and alternative models, examining how a failed claim can guide a corrected construction or a more precise comparison.

SOURCE NOTE

\[118\] The invariant-product and coarse-sign controls return to [Chapter 30](chapter-30.md); stability definitions and the distinction between set attraction and phase recovery return to [Chapter 52](chapter-52.md). The EX07 equations and forward solution are developed in §50.7. Chapters 113–114 supply the amplitude and normalization distinctions. The parameter table, normalized equations, uniform scalar-rate comparison, geometric disturbance estimate, and coordinate-rate example are explicit mathematical calculations under the stated assumptions. Their proofs and bounds concern these models; no empirical oscillator, universal physical amplitude, or unrestricted disturbance tolerance is inferred.
