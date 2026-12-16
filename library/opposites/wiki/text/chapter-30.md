[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 217](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=217) · [Previous](chapter-29.md) · [Next](part-iv.md)

# CHAPTER 30 Invariants and Their Limits

An invariant identifies something that survives a change. Its value lies partly in that selectivity: one can follow a quantity, classification, or relation without retaining every detail of the changing configuration. The same selectivity limits the conclusions that follow.

An unchanged value can coexist with motion, lost information, divergent coordinates, or an unrepaired disturbance. To use an invariant, identify both the operation and the feature it leaves unchanged, then examine how that feature relates to the question being asked.

<a name="section-30-1"></a>

## 30.1 The Operation and the Observable

Concepts · [Invariant](appendix-i.md#term-invariant)

**[Definition 30.1.1](chapter-30.md#section-30-1).** Let $F:X\to X$ be a total map and $I:X\to Z$ an observable. Call $I$ invariant under $F$ when

$$
I\circ F=I.
$$

By induction, $I(F^n(x))=I(x)$ for every integer $n\geq0$. If $F$ is the specified time update, $I$ is conserved along its trajectories. A continuous-time flow requires $I(\Phi_{t}(x))=I(x)$ for every admitted time $t$.

For an acting group $G$, invariance instead means $I(g\cdot x)=I(x)$ for every $g\in G$. A quantity invariant under that family is conserved by a time evolution only when the evolution has the required preservation property. A symmetry family and the actual dynamics must each be identified.

The observable may be numerical, categorical, or structured. Every map has trivial constant observables. Useful invariants usually distinguish some possibilities while connecting to the task.

<a name="section-30-2"></a>

## 30.2 Preserved Description and Conserved Value

Concepts · [Invariant](appendix-i.md#term-invariant)

Chapter 29’s equation $hF=Th$ preserves a description of changing states. It does not require the observed value $h(x)$ to remain constant. Conservation is the special case in which the corresponding observed update is the identity.

An invariant is constant on each transformation orbit, but need not distinguish different orbits. Chapter 26’s unordered pair of complementary bit weights is invariant under its selected group while different group orbits can share it.

A complete orbit invariant does distinguish those orbits. Even then, it identifies an equivalence class rather than an individual state. Chapter 27’s product classifies the orbits of all positive compensated scalings; it does not recover the two contributors, a phase along an evolution, or the sequence of permitted actions.

<a name="section-30-3"></a>

## 30.3 The Same Coarse Cycle with Three Different Behaviors

Use EX05’s real update and sign observation:

$$
F_a(e)=-ae,
\qquad a>0,
\qquad h(e)=\operatorname{sign}(e),
\qquad T(s)=-s.
$$

The equation $hF_a=Th$ holds everywhere, including zero. For a nonzero initial state,

$$
e_n=(-a)^n e_0,
\qquad |e_n|=a^n|e_0|.
$$

The observed sign has exact period two in every row below.

| Parameter | Fine magnitude      | Stability of zero in ordinary distance |
|-----------|---------------------|----------------------------------------|
| $0<a<1$   | Tends to zero       | Stable and attracting                  |
| $a=1$     | Constant            | Stable, not attracting                 |
| $a>1$     | Grows without bound | Unstable                               |

For $a\leq1$, $|e_{n}|\leq|e_{0}|$ proves stability by choosing an initial tolerance equal to the desired distance bound. For $a<1$, $a^n\to0$ proves attraction. For $a>1$, an arbitrarily small nonzero start eventually leaves any fixed bounded neighborhood of zero, proving instability.

The sign alternation is an exactly represented evolution, not a conserved sign value. Its square $h(e)^{2}$ is invariant: it records whether the state is zero or nonzero. That invariant cannot distinguish decay from growth. The magnitude itself is conserved only at $a=1$; only there do nonzero fine states have the same two-step return as their sign observations.

<a name="section-30-4"></a>

## 30.4 A Finite Constant Does Not Bound the Configuration

On positive ordered pairs, let

$$
F_c(x,z)=(cx,z/c),
\qquad c>1,
\qquad I(x,z)=xz.
$$

Then $I(F_{c}(x,z))=I(x,z)$. Iterating gives $(c^n x,c^{-n}z)$. The first coordinate grows without bound and the second tends to zero, while their product remains the same finite positive number.

Thus finite value, exact conservation, and bounded state are separate claims. The product level $\{(x,z):xz=K\}$ is unbounded in the ordinary geometry of the positive quadrant. Its invariant value does not trap every coordinate in a bounded range.

The same product is preserved by every compensated scaling in [Chapter 27](chapter-27.md), but a chosen $F_{c}$ generates only its own discrete trajectory. From $(1,1)$ with $c=2$, no forward iterate reaches $(3,1/3)$, despite their equal products. Equality of invariant values does not by itself establish access between two states under that restricted evolution.

<!-- FIGURE_INSERT_BEGIN 7 -->

<a name="figure-7"></a>

### Figure 7. A conserved product does not bound the state

<img src="../images/plate-7.svg" alt="Figure 7. A conserved product does not bound the state. The full reading and scope follow this plate.">

Consider the positive-quadrant update and its conserved observable from [Chapter 30](chapter-30.md): $$ F_2(x,z)=(2x,z/2),\qquad I(x,z)=xz,\qquad I(F_2(x,z))=I(x,z). $$

**Reading the figure.** Every point on the curve shares the value $I=1$. That equality neither bounds $x$ nor supplies access between arbitrary points. The particular update visits a discrete subset: $(3,1/3)$ lies on the level curve but is not reached from $(1,1)$ by any nonnegative integer iterate.

**Scope.** The continuous curve is a *level set*, not the continuous-time trajectory of $F_2$. The display shows the first four forward iterates; the orbit extends without an upper bound in $x$.

\[Drawing: see [Figure 7](chapter-30.md#figure-7) in the PDF.\]

<!-- FIGURE_INSERT_END 7 -->

<a name="section-30-5"></a>

## 30.5 Invariant Sets and Limits

**[Definition 30.5.1](chapter-30.md#section-30-5).** For $K\subseteq X$, forward invariance means $F[K]\subseteq K$. Every level set of an invariant observable is forward invariant. This allows motion within the level; it does not mean that every point of the level is fixed. Equality $F[K]=K$ is a stronger set statement than forward inclusion.

A forward-invariant set need not contain the limit of a trajectory in it unless additional closure conditions hold. For $0<a<1$ in the sign model, the nonzero set is forward invariant, but its trajectories converge to zero outside that set.

Equivalently, the invariant $I(e)=h(e)^{2}$ has value one along every such nonzero trajectory and value zero at the limiting state. There is no contradiction: this observable is discontinuous at zero.

Continuity supplies a useful converse constraint. On a state carrier with a declared metric, let $I$ be a real-valued conserved observable continuous at a proposed limit $p$. If $F^n(x)\to p$, then

$$
I(x)=\lim_{n\to\infty}I(F^n(x))=I(p).
$$

A starting state with a different conserved value cannot converge to $p$ under these assumptions. If every neighborhood of $p$ contains a state with a different invariant value, $p$ cannot attract an entire neighborhood while conserving $I$. Conservation can constrain a proposed restoration process as well as describe it.

<a name="section-30-6"></a>

## 30.6 When an Invariant Does Help Prove Stability

**[Result 30.6.1](chapter-30.md#section-30-6).** An invariant can establish stability when it controls the relevant distance. Let $Q$ be an orthogonal real matrix and use $F(x)=Qx$ on $\mathbb R^d$, $d\geq1$, with Euclidean distance. Then

$$
I(x)=\|x\|^2,
\qquad
I(Qx)=I(x),
\qquad
\|F^n(x)\|=\|x\|.
$$

Zero is an equilibrium. Every sufficiently small initial norm remains equally small, so zero is stable. Nonzero states retain their positive distance from zero, so zero is not attracting.

The proof works because the invariant directly controls distance from the equilibrium. The finite product of the preceding example lacks that control. Neither “invariants imply stability” nor “invariants say nothing about stability” describes both cases accurately. The relationship must be established in the selected geometry.

<a name="section-30-7"></a>

## 30.7 Restoring a Radius Does Not Restore a Phase

EX07 gives a different connection among symmetry, changing observables, and stability. In the declared complex-plane model,

$$
\dot z=(\mu-g|z|^2+i\omega)z,
\qquad \mu,g,\omega>0.
$$

The radius $|z|$ is invariant under the rotation family $z\mapsto e^{i\varphi}z$. Along the actual dynamics, however, a positive radius satisfies $\dot r=\mu r-gr^3$. It is generally changing, not conserved.

As proved in [Chapter 24](chapter-24.md), the circle of radius $r_{*}=\sqrt{\mu/g}$ is stable as a set and attracts every positive initial radius. On that circle, the radius is constant while phase advances at rate $\omega$. Its points are not continuous-time equilibria.

Two solutions on the circle can be written

$$
z_1(t)=r_*e^{i\omega t},
\qquad
z_2(t)=r_*e^{i(\omega t+\Delta)},
\qquad
|z_2(t)-z_1(t)|=2r_*|\sin(\Delta/2)|.
$$

Their phase offset persists. Radial restoration does not select a former phase, and equality of the radius observations does not identify the full states. Recovery must specify the property or configuration being recovered.

<a name="section-30-8"></a>

## 30.8 Finiteness, Normalization, and Universality

The limiting products of EX18 require the same care. For positive $\varepsilon\downarrow0$, suppose $a\sim A\varepsilon^{\alpha}$ and $b\sim B\varepsilon^{-\beta}$, with $A,B,\alpha,\beta>0$. [Chapter 27](chapter-27.md) established

$$
a^{\beta/\alpha}b\longrightarrow A^{\beta/\alpha}B.
$$

The exponents select a finite positive limit; the amplitudes determine its value. Varying $A$ or $B$ can change that value while leaving the exponents unchanged. Normalizing by the retained amplitude gives a limit of one, but the chosen normalization can conceal the parameter dependence of the raw value.

An asymptotic limit also differs from exact conservation along the parameter family. The product may vary at every finite $\varepsilon$ while approaching its limit. A literal interaction assigned to endpoint symbols would require the further algebraic specification discussed in [Chapter 27](chapter-27.md).

| Claim            | What must be identified                                       |
|------------------|---------------------------------------------------------------|
| Finite limit     | Family, limiting process, and convergence conditions          |
| Exact invariant  | Observable and transformations preserving it                  |
| Normalized value | Reference quantities or normalization rule                    |
| Universal value  | Declared model class and allowed parameter variations         |
| Stable target    | Dynamics, metric, target, and admitted perturbations          |
| Restoration      | Starting disturbance, recovered feature, and recovery process |

**[Definition 30.8.1](chapter-30.md#section-30-8).** Universality here means an asserted independence across a specified class. It is stronger than finding one constant in one model, and its scope must be proved or supported for that class. Stability asks a different question about trajectories under perturbation. A result can satisfy one of these requirements while failing another.

<a name="section-30-9"></a>

## 30.9 From Transformations to Configurations

Part III has developed operations, their compositions, fixed structures, group actions, reciprocal geometry, linear spaces, and mappings between descriptions. Their connections become useful when the carrier, operation, retained feature, and inference direction remain explicit.

An invariant can identify a conserved constraint, classify possibilities, rule out a proposed transition, or support a stability estimate. It can also omit precisely the magnitude, phase, contributor, or availability condition that matters for a particular question. Its explanatory reach depends on those connections.

The next part moves from selected relations to configurations in which several relations operate together. Participants, positions, resources, constraints, and boundaries will enter the same account. The question expands from what one transformation preserves to how a whole arrangement makes its relations consequential.
