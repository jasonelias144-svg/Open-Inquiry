[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 308](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=308) · [Previous](chapter-44.md) · [Next](chapter-46.md)

# CHAPTER 45 Exact Coarse Dynamics

A present report can leave the fine state unresolved and still determine its own next value. The omitted distinctions then matter for identifying the fine state but not for predicting that report. Exact coarse dynamics states the condition under which this happens.

The condition concerns the chosen update and the chosen aggregation together. Neither a small description nor a deterministic fine law supplies it automatically.

<a name="section-45-1"></a>

## 45.1 The Commuting Condition

Concepts · [Semiconjugacy](appendix-i.md#term-semiconjugacy)

**[Definition 45.1.1](chapter-45.md#section-45-1).** Let $X,Y$ be nonempty carriers. Declare total maps $F:X\to X$ and $T:Y\to Y$, with a surjective aggregation $h:X\to Y$. One application of each update represents the same declared time step. Exactness means

$$
h\circ F=T\circ h.
$$

For every fine state, updating and then reporting agrees with reporting and then updating the coarse label. The equation concerns all admitted states.

It preserves the selected sequence of reports without requiring $h$ to be invertible. When $h$ is bijective, $T=h\circ F\circ h^{-1}$ gives an invertible change of state description. With nontrivial fibers, exactness instead permits several fine states to share the same predicted reports.

<a name="section-45-2"></a>

## 45.2 Existence and Uniqueness

Concepts · [Semiconjugacy](appendix-i.md#term-semiconjugacy)

**[Result 45.2.1](chapter-45.md#section-45-2) (G08).** An exact total $T$ exists precisely when

$$
h(x)=h(x')\quad\Longrightarrow\quad
h(F(x))=h(F(x'))
\qquad(x,x'\in X).
$$

Thus $h\circ F$ must be constant on every fiber of $h$.

For necessity, assume $T$ exists. Equal current reports give

$$
h(F(x))=T(h(x))=T(h(x'))=h(F(x')).
$$

For sufficiency, suppose the fiber condition holds. For $y\in Y$, define $T(y)$ to be $h(F(x))$ for any $x$ with $h(x)=y$. Surjectivity supplies a preimage, and constancy on its fiber makes the result independent of which preimage is used. The rule is total and satisfies the commuting equation.

The rule is also unique. Any exact update must send $y=h(x)$ to $h(F(x))$; no alternative value remains.

Equivalently, if $x\sim x'$ means equal $h$-reports, the fine update must preserve this equivalence: $x\sim x'$ implies $F(x)\sim F(x')$. Then the quotient update $[x]\mapsto[F(x)]$ is well defined.

<a name="section-45-3"></a>

## 45.3 What the Domain Assumptions Do

Concepts · [Semiconjugacy](appendix-i.md#term-semiconjugacy)

Surjectivity makes every coarse label represent an admitted fine state. If $h$ initially takes values in a larger syntax carrier, the theorem determines the coarse update uniquely only on $h[X]$. Assignments at unused labels are extra choices.

Totality of $F$ ensures that every admitted fine state has a next state. Totality of $T$ makes every coarse trajectory continue. A model with unavailable actions or undefined updates must first specify the domain on which its trajectory claim is being made.

One legitimate restriction chooses a nonempty $K\subseteq X$ with $F[K]\subseteq K$, restricts $F$ to $K$, and uses $h[K]$ as the realized coarse carrier. The theorem can then be applied to that restricted system.

Agreement at a few fine points is insufficient. If two fine states in one admitted fiber demand different next labels, matching one does not define an exact rule for that whole fiber. A proposed partial rule must declare its domain and satisfy the corresponding requirements there.

<a name="section-45-4"></a>

## 45.4 Iterating the Equation

Concepts · [Semiconjugacy](appendix-i.md#term-semiconjugacy)

Write $F^{0}$ and $T^{0}$ for the identity maps. Exactness gives

$$
h\circ F^n=T^n\circ h
\qquad\text{for every }n\ge0.
$$

At $n=0$ this is immediate. If it holds at $n$, then

$$
h\circ F^{n+1}
=T\circ h\circ F^n
=T^{n+1}\circ h.
$$

Induction proves the result for all nonnegative integer times. A one-step condition covering every fine state therefore controls every subsequent report. It need not be independently assumed at each horizon.

<a name="section-45-5"></a>

## 45.5 Lifting an Entire Coarse Trajectory

Concepts · [Semiconjugacy](appendix-i.md#term-semiconjugacy)

**[Result 45.5.1](chapter-45.md#section-45-5).** Take any coarse initial state $y_{0}$ and its trajectory $y_{n}=T^{n}(y_{0})$. Surjectivity supplies at least one $x_{0}$ with $h(x_{0})=y_{0}$. Fix any such preimage and set $x_{n}=F^{n}(x_{0})$. Then

$$
h(x_n)=h(F^n(x_0))
=T^n(h(x_0))=y_n.
$$

This constructs a fine lift of the whole coarse trajectory. The result holds for every compatible $x_{0}$, not merely for a conveniently chosen representative.

Once $x_{0}$ is fixed, determinism of $F$ gives its unique forward lift. Different initial preimages may give different fine trajectories projecting to the same coarse sequence.

Independent representative choices at later steps need not form a fine trajectory. Exactness identifies the next fiber; $F$ selects the actual next state within it. The lifting proof retains one initial state and follows its updates throughout.

Conversely, every fine trajectory projects to a $T$-trajectory under the exact equation. A claimed fine lift whose reports violate that $T$ cannot occur under these same retained maps.

<a name="section-45-6"></a>

## 45.6 The Exact Sign Example

For EX05, take $X=\mathbb{R}$, $Y=\{-1,0,1\}$, and

$$
F_a(x)=-ax,\qquad h(x)=\operatorname{sign}(x),
\qquad a>0,\qquad T(s)=-s.
$$

Multiplication by a positive number preserves sign, and negation reverses it, including the value zero. Hence $h(F_{a}(x))=T(h(x))$ for every real $x$.

Every nonzero initial value gives alternating signs. Its complete fine trajectory is $x_n=(-a)^n x_0$.

| Gain    | Nonzero fine magnitude | Coarse signs |
|---------|------------------------|--------------|
| $0<a<1$ | Decreases toward zero  | Alternate    |
| $a=1$   | Remains constant       | Alternate    |
| $a>1$   | Grows without bound    | Alternate    |

Every positive initial magnitude lifts the same coarse trajectory starting at sign 1. Exactness makes the sign prediction complete while leaving those magnitudes unresolved.

The same coarse rule is exact for each fixed positive gain. The report therefore cannot distinguish these gain regimes by their sign sequences alone. Knowledge of a parameter can be part of the model without being recoverable from its reports.

<!-- FIGURE_INSERT_BEGIN 12 -->

<a name="figure-12"></a>

### Figure 12. Lost detail can coexist with exact prediction

<img src="../images/plate-12.svg" alt="Figure 12. Lost detail can coexist with exact prediction. The full reading and scope follow this plate.">

Keep Chapter 44’s sign report, and use the [Chapter 45](chapter-45.md) fine update and coarse update: $$ F_a(x)=-ax\quad(a>0),\qquad h(x)=\operatorname{sign}(x),\qquad T(s)=-s. $$

**Reading the figure.** The commuting square makes report-level prediction exact; the plot reveals different fine magnitudes under different positive gains. Identical sign sequences do not imply identical fine trajectories, boundedness, or convergence.

**Scope.** The plot records $n=0,\ldots,4$, with $x_0=1$. It compares two distinct fine updates, both of which induce the same exact sign update; the log magnitude excludes the zero orbit.

\[Drawing: see [Figure 12](chapter-45.md#figure-12) in the PDF.\]

<!-- FIGURE_INSERT_END 12 -->

<a name="section-45-7"></a>

## 45.7 Periodic Reports and Periodic States

If $F^m(x)=x$ for a positive integer $m$, then

$$
T^m(h(x))=h(F^m(x))=h(x).
$$

The projected state is periodic. Its least period divides $m$: divide $m$ by the least coarse period $d$, writing $m=qd+r$ with $0\leq r<d$. Periodicity reduces the return at $m$ to a return at $r$, so minimality forces $r=0$.

The least period can shrink. On $X_{0}=\{u,v,w\}$, let $F_{0}$ exchange $u,v$ and fix $w$. Set $h_{0}(u)=h_{0}(v)=0$ and $h_{0}(w)=1$. The exact coarse update is identity. A moving fine two-cycle has become a fixed coarse label.

The converse periodicity inference also fails. In the sign example with $a\ne1$ and $x_{0}\ne0$, signs repeat after two steps, but the fine magnitudes never return. The entire repeating coarse trajectory lifts, although its lifts are not periodic fine trajectories.

A coarse equilibrium similarly need not contain a fine equilibrium. Exactness guarantees agreement of reports; it does not reconstruct erased state distinctions or compare distances. Convergence and stability claims require their stated observables and metrics.

<a name="section-45-8"></a>

## 45.8 Transferring Target Questions

Let $G\subseteq Y$ be a coarse target and $H=h^{-1}(G)$ its fine counterpart. For every $x$ and $n$,

$$
F^n(x)\in H
\quad\Longleftrightarrow\quad
T^n(h(x))\in G.
$$

Membership at a specified time, eventual entry, and first entry time therefore agree for these corresponding targets. The equality of entry times includes the possibility of never entering.

Forward invariance transfers in both directions:

$$
T[G]\subseteq G
\quad\Longleftrightarrow\quad
F[h^{-1}(G)]\subseteq h^{-1}(G).
$$

The forward direction follows by applying the commuting equation. For the reverse, choose a fine preimage of each $y\in G$; fine invariance puts its successor over $G$, forcing $T(y)\in G$.

The target must retain its inverse-image form. A fine property cutting through a fiber does not acquire exact coarse recovery merely because the update is exact.

Likewise, if an observable $q$ descends as $q=\bar{q}\circ h$, its future values obey $q(F^{n}(x))=\bar{q}(T^{n}(h(x)))$. Exactness supports the selected recoverable observables, not every property of a fine state.

<a name="section-45-9"></a>

## 45.9 A Separate Failure of Closure

Retain the four-state EX05 case from [Chapter 44](chapter-44.md):

| $x$ | $F(x)$ | $h(x)$ | $h(F(x))$ |
|-----|--------|--------|-----------|
| $a$ | $b$    | 0      | 1         |
| $b$ | $b$    | 1      | 1         |
| $c$ | $d$    | 1      | 2         |
| $d$ | $d$    | 2      | 2         |

The fiber $\{b,c\}$ demands next labels 1 and 2. No exact deterministic $T$ exists on these three labels.

**[Definition 45.9.1](chapter-45.md#section-45-9).** The possible-successor function remains well defined:

$$
\Gamma(y)=\{h(F(x)):h(x)=y\}.
$$

Here $\Gamma(0)=\{1\}$, $\Gamma(1)=\{1,2\}$, and $\Gamma(2)=\{2\}$.

**[Result 45.9.2](chapter-45.md#section-45-9).** In general, every $\Gamma(y)$ is nonempty under the totality and surjectivity assumptions. An exact $T$ exists precisely when every such set is a singleton.

**[Result 45.9.3](chapter-45.md#section-45-9) (G09).** The graph path $0\to1\to2$ is permitted by its separate edges, witnessed by $a\to b$ and $c\to d$. Its only possible fine start is $a$, which instead continues $a\to b\to b$. The path has no fine lift.

This failure belongs to an aggregation that violates closure. It cannot serve as a counterexample to lifting under the exact commuting condition.

<a name="section-45-10"></a>

## 45.10 One History Rather Than Separate Witnesses

For a proposed finite record $y_{0},\ldots,y_{n}$, retain the compatible fine possibilities by

$$
I_0=h^{-1}(\{y_0\}),\qquad
I_{t+1}=F[I_t]\cap h^{-1}(\{y_{t+1}\}).
$$

Inductively, $I_{t}$ contains exactly the fine states reachable after the whole reported prefix. The update follows a previously compatible state and filters by the next reported label; every fine realization satisfies both requirements.

Thus $I_{n}$ is nonempty exactly when some fine trajectory realizes this finite record. In the failed $0,1,2$ case, the retained sets are $\{a\}$, then $\{b\}$, then $\varnothing$.

When exact closure holds, the iterated equation already ensures that the actual coarse trajectory lifts from every compatible initial state. When closure fails, a particular projected record may still have a fine realization. That individual success establishes no exact rule for every fiber.

The compatible-set construction records information from history. [Chapter 46](chapter-46.md) considers when such a record supplies a sufficient state for a task.

<a name="section-45-11"></a>

## 45.11 Composing Exact Descriptions

**[Result 45.11.1](chapter-45.md#section-45-11).** Suppose $h:X\to Y$ and $k:Y\to Z$ are surjective, with total updates $F,T,U$ satisfying $hF=Th$ and $kT=Uk$. Then

$$
(k\circ h)\circ F
=k\circ T\circ h
=U\circ(k\circ h).
$$

The combined description is therefore exact, and it is surjective because both component maps are.

Each stage needs its own closure condition. An arbitrary further aggregation $k$ does not inherit exactness merely because $h$ was exact. It must retain enough information about $T$ to determine its own next report.

The relevant preservation claim travels through the equations actually established.

<a name="section-45-12"></a>

## 45.12 The Exactness Claim

An exact coarse model retains its fine carrier, total update, surjective report, coarse carrier, and the proved fiber condition. It supplies a unique deterministic coarse update, all iterated reports, and whole-trajectory lifts from every compatible fine initial state.

Those guarantees coexist with hidden magnitudes, shorter observed periods, and unresolved fine properties. Where the fiber condition fails, distinguish possible one-step labels from jointly realizable sequences.

The next question concerns what to retain when the current report is insufficient: a finer present observation, a compatible-state estimate, or relevant history and memory.
