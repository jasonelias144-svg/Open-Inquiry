[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 210](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=210) · [Previous](chapter-28.md) · [Next](chapter-30.md)

# CHAPTER 29 Preservation, Reflection, and Isomorphism

A correspondence can retain a pattern while losing distinctions among the things that exhibit it. It can preserve every source comparison while the target introduces additional comparisons. It can reproduce an observed sequence exactly without recovering the underlying states.

These possibilities do not make the correspondence useless. They determine which conclusions it supports. Preservation, reflection, and isomorphism give different strengths of connection, each relative to specified structure.

<a name="section-29-1"></a>

## 29.1 What the Map Connects

Let $X$ and $Y$ be nonempty carriers and $h:X\to Y$ a total map. A structure on a carrier can include selected predicates, relations, operations, and named elements. A comparison must identify which source feature corresponds to which target feature.

For example, a binary relation $R_{X}$ on $X$ may correspond to $R_{Y}$ on $Y$. A unary operation $F:X\to X$ may correspond to $T:Y\to Y$. A distinguished source element $c_{X}$ may correspond to $c_{Y}$. These assignments specify what the map is being asked to retain.

The existence of $h$ alone says little about those features. Even bijectivity establishes only unique translation between elements until further conditions connect their structures. Units, ordering, geometry, admissibility, and evaluation enter when they are included in the comparison.

<a name="section-29-2"></a>

## 29.2 Preservation and Reflection Have Opposite Directions

Concepts · [Preservation](appendix-i.md#term-preservation) · [Reflection](appendix-i.md#term-reflection)

**[Definition 29.2.1](chapter-29.md#section-29-2).** For the selected binary relations, preservation means

$$
R_X(x,x')\Longrightarrow R_Y(h(x),h(x')),
$$

while reflection means

$$
R_Y(h(x),h(x'))\Longrightarrow R_X(x,x').
$$

Both statements quantify over all $x,x'\in X$. Preservation sends a true source relation forward. Reflection permits a true target relation between the displayed images to be inferred back at those particular source elements. This use of “reflection” is different from geometric reflection in [Chapter 28](chapter-28.md).

**[Result 29.2.2](chapter-29.md#section-29-2).** For unary predicates $P_{X}\subseteq X$ and $P_{Y}\subseteq Y$, both directions hold exactly when

$$
P_X=h^{-1}[P_Y].
$$

Every source element then agrees with its image on membership and nonmembership. Preservation alone can send a nonmember into $P_{Y}$; reflection alone can send a member outside $P_{Y}$.

For example, take $h(a)=0,\ h(b)=1$. With $P_X=\{a\}$ and $P_Y=\{0,1\}$, membership is preserved but not reflected at $b$. With $P_X=\{a,b\}$ and $P_Y=\{0\}$, it is reflected but not preserved at $b$. Neither direction supplies the other.

<!-- FIGURE_INSERT_BEGIN 6 -->

<a name="figure-6"></a>

### Figure 6. Preservation is not always equivalence

<img src="../images/plate-6.svg" alt="Figure 6. Preservation is not always equivalence. The full reading and scope follow this plate.">

A bijection can preserve a chosen relation in the forward direction without reflecting all relations present in the target. Let $h$ be the identity bijection on two underlying labels, but change the order relation: $$ X=\{0,1\},\quad x\le_X y\iff x=y;\qquad Y=\{0,1\},\quad 0<_Y 1. $$

**Reading the figure.** The gray horizontal arrows give a one-to-one correspondence between elements. The black vertical arrow is a relation available only in the target. Every source comparison survives, but the target admits a comparison that has no source counterpart.

**Scope.** The absence of a vertical source edge denotes incomparability, not a failure of reflexivity. Diagrams use Hasse-cover conventions, omitting reflexive loops. An inverse bijection exists as a function but is not an order isomorphism.

\[Drawing: see [Figure 6](chapter-29.md#figure-6) in the PDF.\]

<!-- FIGURE_INSERT_END 6 -->

<a name="section-29-3"></a>

## 29.3 Embeddings and Isomorphisms

Concepts · [Isomorphism](appendix-i.md#term-isomorphism) · [Preservation](appendix-i.md#term-preservation)

**[Definition 29.3.1](chapter-29.md#section-29-3).** For the selected structure, an embedding is an injective map preserving operations and preserving and reflecting relations. It gives an exact copy of the source inside the target. An isomorphism is a bijection satisfying these requirements throughout the target as well.

For a binary operation $\mu_{X}$ corresponding to $\mu_{Y}$, the preservation equation is

$$
h(\mu_X(x,x'))=\mu_Y(h(x),h(x')),
$$

with analogous equations for other arities and named constants. An isomorphism also requires each selected relation to agree in both directions. Its inverse then preserves the same structure.

**[Result 29.3.2](chapter-29.md#section-29-3) (G10).** A bijective relation-preserving map need not be an isomorphism. On $X=\{0,1\}$, give the source the discrete partial order: $x\leq_X x'$ exactly when $x=x'$. Give $Y=\{0,1\}$ its usual chain order $0\leq_Y1$. The identity bijection preserves every source comparison. But the target comparison $0\leq_Y1$ does not reflect a source comparison. Its inverse exists as a function and fails to preserve that target order.

**[Result 29.3.3](chapter-29.md#section-29-3).** For structures consisting only of total operations, a bijective operation-preserving map does have an operation-preserving inverse: substitute $x=h^{-1}(y)$ and $x'=h^{-1}(y')$ into the preservation equation and apply $h^{-1}$. Relations require their additional backward condition. Thus “has an inverse” must distinguish an inverse function from an inverse respecting the declared structure.

<a name="section-29-4"></a>

## 29.4 Exact for Which Structure?

The logarithm supplies a positive example. From [Chapter 27](chapter-27.md),

$$
\log(xz)=\log x+\log z,
\qquad
\log1=0,
\qquad
\log(1/x)=-\log x.
$$

The bijection $\log:(0,\infty)\to\mathbb{R}$ is an isomorphism between the positive multiplicative group and the real additive group, with multiplication explicitly corresponding to addition. It also preserves and reflects their usual orders. It does not preserve ordinary numerical distance. Logarithmic distance on the positive carrier gives a separate geometric correspondence.

Likewise, Chapter 28’s shear is a real-linear isomorphism, but fails to preserve the standard inner product if both spaces retain it. Transporting the inner product changes the specified comparison and can establish a geometric equivalence.

Sharing a law is weaker than possessing such a correspondence. The identity and bit complementation on $\{0,1\}$ both square to the identity. Their fixed-point counts are two and zero. No bijection conjugates them: an intertwining bijection would send fixed points bijectively to fixed points.

An exact correspondence therefore earns its scope through the operations and relations actually checked. Adding a valuation or an action constraint creates another preservation question.

<a name="section-29-5"></a>

## 29.5 Fibers Identify Which Distinctions Can Survive

**[Result 29.5.1](chapter-29.md#section-29-5).** Suppose $h$ is surjective. Its fiber over $y$ is $h^{-1}[\{y\}]$, the source states sharing that image. Let $g:X\to Z$ be an observable. A target observable $\bar{g}:Y\to Z$ can recover it exactly when

$$
g=\bar g\circ h.
$$

Such a $\bar{g}$ exists precisely when $g$ is constant on every fiber:

$$
h(x)=h(x')\Longrightarrow g(x)=g(x').
$$

Necessity follows because the same target input cannot receive two different outputs. For sufficiency, define $\bar{g}(y)=g(x)$ using any preimage of $y$. Fiber constancy makes the value independent of the choice, and surjectivity supplies a preimage everywhere. It also makes $\bar{g}$ unique.

For predicates, use the observable with values zero and one. Exact classification survives precisely when membership is constant within each fiber. For relations, the corresponding condition concerns products of fibers: all source pairs with the same pair of images must agree on relation membership.

For example, parity $h:Z\to\{0,1\}$ retains whether an integer is even. It cannot retain nonnegativity: 0 and −2 have the same parity and different nonnegativity status. Relabeling the two target states cannot recover that lost distinction.

<a name="section-29-6"></a>

## 29.6 Atomic Agreement and Quantified Claims

Retaining selected predicates need not retain every statement about the carrier. A two-element source and a one-element target can assign the same predicate profile to every element. The constant map then preserves and reflects those predicates, while only the source satisfies “there exist two distinct elements.” Equality exposes information lost by merging.

Even an embedding can lose agreement on quantified statements about the whole target. Let $X=\{a\}$, with $P_X$ empty. Let $Y=\{0,1\}$, with $P_Y=\{1\}$, and set $h(a)=0$. The map is an embedding for the selected predicate and equality, but the target has a $P$-witness outside its image. The existential statement is true in $Y$ and false in $X$.

A full isomorphism gives more. For classical first-order formulas built from the declared structure, truth agrees under corresponding variable assignments. Operation preservation makes terms correspond; relation agreement and injectivity handle atomic claims, including equality. The connectives retain agreement. Quantified witnesses travel through the bijection in both directions.

This argument concerns the specified language and interpretations. It does not automatically include further predicates or processes omitted from them.

<a name="section-29-7"></a>

## 29.7 Semiconjugacy and Exact Coarse Dynamics

Concepts · [Conjugacy](appendix-i.md#term-conjugacy) · [Semiconjugacy](appendix-i.md#term-semiconjugacy)

Now take total updates $F:X\to X$ and $T:Y\to Y$, with $h$ surjective. In this chapter, call $h$ a semiconjugacy when

$$
h\circ F=T\circ h.
$$

Updating a fine state and then observing it agrees with observing first and applying the coarse update. If $h$ is also injective, this becomes conjugacy:

$$
T=h\circ F\circ h^{-1}.
$$

The exact coarse-map result from [Chapter 20](chapter-20.md) is an application of the fiber criterion. Apply it to $g=h\circ F$. A unique $T$ exists exactly when

$$
h(x)=h(x')\Longrightarrow h(F(x))=h(F(x')).
$$

Merged source states must have the same observed successor. This is closure of the chosen observation under the update, not a claim that those source states are identical or that their unobserved changes agree.

Repeated application gives, for every integer $n\geq0$,

$$
h(F^n(x))=T^n(h(x)).
$$

The base case is immediate, and the next case follows by applying $hF=Th$ to $F^n(x)$. Exactness is retained along the entire forward orbit.

<a name="section-29-8"></a>

## 29.8 Trajectory Lifting Is Not Pointwise Relation Reflection

Concepts · [Conjugacy](appendix-i.md#term-conjugacy) · [Semiconjugacy](appendix-i.md#term-semiconjugacy)

Every trajectory of this total deterministic coarse system lifts from every fine initial state with the matching observation: start at such an $x$ and follow $F$. The iterate equation guarantees the required observed sequence. Surjectivity supplies at least one compatible fine start for every coarse start.

This lifting does not make every selected fine transition recoverable from a coarse edge. Let $X=\{a,b\}$, let $F$ exchange $a$ and $b$, and send both states to the single coarse state 0. The coarse identity update is exact. Its constant trajectory lifts to either alternating fine trajectory.

But consider the binary step relations $x\to x'$ iff $x'=F(x)$, and $y\to y'$ iff $y'=T(y)$. The target relates $h(a)=0$ to $h(a)=0$, while the source does not relate $a$ to itself. Thus the same map preserves steps and supports trajectory lifting without reflecting the step relation at every fine pair.

Return claims also need their direction. A fine return $F^k(x)=x$ implies the corresponding coarse return. A coarse return need not imply a fine return. With integer successor $F(n)=n+1$ and parity observation, the exact coarse rule alternates 0 and 1, although $n+k$ never equals $n$ for $k>0$.

Injectivity supplies the converse: $h(F^k(x))=h(x)$ then forces $F^k(x)=x$. Under conjugacy, fixed points and exact periods correspond. Under aggregation, a repeated observation can conceal continuing change.

<a name="section-29-9"></a>

## 29.9 The Separate Failure of Stitched Coarse Paths

When the fiber condition fails, one can still record existential coarse edges:

$$
y\rightsquigarrow y'
\quad\Longleftrightarrow\quad
\exists x\in X:\ h(x)=y\ \text{and}\ h(F(x))=y'.
$$

Every individual edge has a fine witness. Successive edges need not have mutually compatible witnesses.

Use EX05’s four-state example:

| Fine state | $F(\mathrm{state})$ | $h(\mathrm{state})$ | $h(F(\mathrm{state}))$ |
|------------|---------------------|---------------------|------------------------|
| $a$        | $b$                 | 0                   | 1                      |
| $b$        | $b$                 | 1                   | 1                      |
| $c$        | $d$                 | 1                   | 2                      |
| $d$        | $d$                 | 2                   | 2                      |

The coarse relation includes $0\leadsto1$ and $1\leadsto2$. Its path $0\leadsto1\leadsto2$ has no fine lift. The only fine start with label 0 is $a$, and its actual trajectory is $a,b,b,\ldots$, with labels $0,1,1,\ldots$. The second coarse edge uses $c$ as its witness, whereas the first fine step has reached $b$.

Here $h(b)=h(c)=1$ but $h(F(b))=1$ and $h(F(c))=2$. No exact deterministic $T$ can assign a single successor to coarse state 1. The failed lifting belongs to this inexact existential quotient; it does not occur for the total exact semiconjugacy just proved.

<a name="section-29-10"></a>

## 29.10 Feasibility and Availability Also Have Directions

Let $A\subseteq X$ and $B\subseteq Y$ be feasible sets. The condition $h[A]\subseteq B$ preserves feasibility and sends a source witness forward. The condition $B\subseteq h[A]$ says every feasible target state has some feasible source representative. Together they give $B=h[A]$.

That equality still need not reflect feasibility at a particular source state. Take $X=\{0,1\}\times\{0,1\}$, $h(x,p)=x$, $A=\{0,1\}\times\{1\}$, and $B=\{0,1\}$. Every target has a feasible representative. Yet every state with $p=0$ is infeasible while sharing its image with a feasible state. Exact pointwise agreement requires $A=h^{-1}[B]$, which fails here.

Partial updates add the same issue to action availability. For $F:D_F\to X$ and $T:D_T\to Y$, preservation of admitted steps requires $h[D_F]\subseteq D_T$ and the update equation on $D_F$. Reflecting availability requires $D_F=h^{-1}[D_T]$.

For the example above, admit $F(x,1)=(1-x,1)$, and let $T$ flip either coarse bit. Every admitted fine step projects correctly, but a fine state with $p=0$ is blocked while its coarse image has an available update. The observation omitted the condition determining availability.

Likewise, a feasible target representative does not establish a path from the actual source start. Reachability requires the transition correspondence and starting-state conditions in addition to a static existence claim.

<a name="section-29-11"></a>

## 29.11 Using a Correspondence to Transfer a Conclusion

A structural comparison becomes useful when its direction matches the intended inference. Preservation carries a selected source fact forward. Reflection carries a fact about displayed images back to their particular source elements. Lifting supplies a compatible source witness or trajectory under its stated conditions. Isomorphism gives exact interchangeability for the declared structure.

These strengths can coexist within one map. A description may exactly retain selected predicates and dynamics, merge identities, omit feasibility conditions, and change numerical geometry. Each result can be stated without treating the whole correspondence as uniformly exact or uniformly inadequate.

The source and target also retain their interpretations. A mathematical isomorphism establishes structural equivalence in the model. Applying it to a physical, psychological, or strategic subject requires evidence that the selected objects and relations represent that subject adequately. Shared form can guide the investigation; it does not supply an omitted mechanism or observation.
