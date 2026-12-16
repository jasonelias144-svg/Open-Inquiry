[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 1028](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=1028) · [Previous](appendix-c.md) · [Next](appendix-e.md)

# APPENDIX D Transformations, Symmetries, and Fixed Points

<a name="section-d-1"></a>

## D.1 Read the operation with its carrier

Concepts · [Fixed point](appendix-i.md#term-fixed-point) · [Involution](appendix-i.md#term-involution)

A transformation record should identify the input and output carriers, admitted domain, formula, composition convention, inverse conditions, and fixed-object test. It should also state what structure is preserved and what interpretation is being proposed.

The object transformed can be a state, subset, relation, vector, or another transformation. A two-step restoration law at one level does not identify the fixed objects at another.

For a total self-map $I:X\to X$, write

$$
\operatorname{Fix}(I)=\{x\in X:I(x)=x\}.
$$

An involution satisfies $I^{2}=\mathrm{id}_{X}$. Every state then lies in either a singleton fixed orbit or an exchanged pair. If $X$ is finite with $N$ states and $f$ fixed points, there are $(N-f)/2$ exchanged pairs and $(N+f)/2$ orbits. This count assumes the involution law; an arbitrary bijection can have longer cycles.

Use Chapters 21–26 and [Appendix B](appendix-b.md).

<a name="section-d-2"></a>

## D.2 A table of typed operations

Concepts · [Fixed point](appendix-i.md#term-fixed-point) · [Orthocomplement](appendix-i.md#term-orthocomplement)

| Operation                  | Declared carrier                                                        | Formula or test                         | Fixed objects                                       |
|----------------------------|-------------------------------------------------------------------------|-----------------------------------------|-----------------------------------------------------|
| Set complement $N_{X}$     | $\mathcal P(X)$                                                         | $N_{X}(A)=X\setminus A$                 | None when $X$ is nonempty                           |
| Binary negation            | $\{0,1\}$                                                               | $n(b)=1-b$                              | None                                                |
| Standard grade negation    | $[0,1]$                                                                 | $n(u)=1-u$                              | $u=1/2$                                             |
| Reflection about $o$       | $\mathbb{R}^{n}$                                                        | $J_{o}(x)=2o-x$                         | The point $o$                                       |
| Positive reciprocal family | Positive dimensionless reals                                            | $R_K(x)=K/x$, $K>0$                     | $x=\sqrt{K}$                                        |
| Relational converse        | Relations $X\to Y$, with output relations $Y\to X$                      | $R^{\smile}(y,x)\Leftrightarrow R(x,y)$ | Symmetric relations in the self-relation case $X=Y$ |
| Map inversion Inv          | $\operatorname{Bij}(X)$, the bijections $X\to X$                        | $\operatorname{Inv}(f)=f^{-1}$          | Every involution on $X$                             |
| Orthogonal complement      | Subspaces of a nonzero finite-dimensional real or complex Hilbert space | $M\mapsto M^{\perp}$                    | None                                                |

The first five and last two rows are self-maps of their stated carriers. Converse exchanges its input and output relation sorts; taking it twice restores the original sort. When those sorts differ, do not silently treat it as an endomorphism on one unchanged relation carrier.

For nonempty $X$, $A=X\setminus A$ would force each admitted element to belong exactly when it does not belong. Hence no fixed subset exists. If $X=\varnothing$, its sole subset $\varnothing$ is fixed instead; the domain qualification changes the answer.

For orthogonal complement, the carrier consists of subspaces, not individual vectors. Double orthocomplement returns the subspace under the stated finite-dimensional conditions. In an infinite-dimensional Hilbert formulation, use closed subspaces for that restoration claim. The zero subspace is $\{0_H\}$, not $\varnothing$.

Use Chapters 11, 21, 23, 27, and 65–67.

<a name="section-d-3"></a>

## D.3 Inverting a map is an operation on maps

Concepts · [Fixed point](appendix-i.md#term-fixed-point) · [Inverse](appendix-i.md#term-inverse)

On $\operatorname{Bij}(X)$, map inversion satisfies

$$
\operatorname{Inv}(\operatorname{Inv}(f))
=(f^{-1})^{-1}=f.
$$

This holds for every admitted bijection. It does not assert that $f$ itself returns each state after two applications.

Its fixed points satisfy

$$
\operatorname{Inv}(f)=f
\iff f^{-1}=f
\iff f^2=\operatorname{id}_X.
$$

Thus the fixed maps are all involutions, including nonidentity ones. Identity maps alone would be an incomplete list.

EX03’s bit complement $C$ fixes no binary word, yet $\operatorname{Inv}(C)=C$. Line reversal $R$ fixes eight words and is also fixed by map inversion. The first count concerns words; the second statement concerns a transformation as an input to Inv.

For $f:X\to Y$ between different carriers, inversion instead has output type $\operatorname{Bij}(Y,X)$. The double-inversion identity still holds with the exchanged types. A fixed-point comparison requires matching carriers or an explicitly declared identification.

Use Chapter 23.8–23.9.

<!-- FIGURE_INSERT_BEGIN 108 -->

<a name="figure-108"></a>

### Figure 108. Inverting a map is not iterating its action

<img src="../images/plate-108.svg" alt="Figure 108. Inverting a map is not iterating its action. The full reading and scope follow this plate.">

An inversion operator acts on *bijections*. It returns a transformation’s inverse, not the effect of applying that same transformation twice to a state. $$ X=\{0,1,2\},\quad f(x)=x+1\pmod3,\quad f^{-1}(x)=x-1\pmod3. $$

**Reading the figure.** Inversion on $\operatorname{Bij}(X)$ is an involution. The map $f$ on $X$ is *not* an involution. The input carriers differ: bijections in one claim, states in the other.

**Scope.** Appendix D.3; finite, complete three-state example. On $\operatorname{Bij}(X)$, the fixed points of $\mathrm{Inv}$ are exactly the involutive maps, including nonidentity ones.

\[Drawing: see [Figure 108](appendix-d.md#figure-108) in the PDF.\]

<!-- FIGURE_INSERT_END 108 -->

<a name="section-d-4"></a>

## D.4 Composition and restoration

Concepts · [Composition](appendix-i.md#term-composition) · [Inverse](appendix-i.md#term-inverse)

Composition is rightmost-first: $g\circ f$ applies $f$ before $g$. If $f:X\to Y$ and $g:Y\to Z$ are bijections, then

$$
(g\circ f)^{-1}=f^{-1}\circ g^{-1}.
$$

For example, composing the proposed inverse after the original gives $f^{-1}\circ g^{-1}\circ g\circ f=\mathrm{id}_{X}$. The other composition gives $\mathrm{id}_{Z}$. Both identities retain their respective carriers.

For two involutions $f,g:X\to X$, this becomes $(g\circ f)^{-1}=f\circ g$. Consequently,

$$
(g\circ f)^2=\operatorname{id}_X
\iff g\circ f=f\circ g.
$$

Commutation is necessary and sufficient here. The assumptions include total self-maps on the same carrier and the individual involution laws.

The three-state control of [Chapter 130](chapter-130.md) interchanges $0\leftrightarrow1$ under $f$ and $1\leftrightarrow2$ under $g$. Their composition sends $0\to2\to1\to0$. Each component undoes itself; the composition is reversible but does not undo itself in two steps.

Use Chapters 21–22, 26, and 130.

<a name="section-d-5"></a>

## D.5 Partial domains and restricted identities

Concepts · [Composition](appendix-i.md#term-composition) · [Partial map](appendix-i.md#term-partial-map) · [Restriction](appendix-i.md#term-restriction)

For partial maps $f:X\rightharpoonup Y$ and $g:Y\rightharpoonup Z$,

$$
\operatorname{dom}(g\circ f)
=\{x\in\operatorname{dom}(f):f(x)\in\operatorname{dom}(g)\}.
$$

Admitting the first operation does not establish admission to the second. Associativity retains every intermediate admission check; regrouping does not erase one.

On $S=\{0,1,2\}$, let $U$ raise by one and $L$ lower by one whenever the result remains in $S$:

| Start | $(L\circ U)(s)$ | $(U\circ L)(s)$ |
|-------|-----------------|-----------------|
| 0     | 0               | Undefined       |
| 1     | 1               | 1               |
| 2     | Undefined       | 2               |

The composites are identity restricted to $\{0,1\}$ and $\{1,2\}$, respectively. They agree where both are defined but are unequal partial maps. Neither is identity on all of $S$.

A fixed-point claim for a partial operation requires both admission and $f(x)=x$. Failure to supply a next value is not a fixed point. Likewise, restricting a total involution to $Y\subseteq X$ requires $I(Y)\subseteq Y$ if it is to remain a total self-map of $Y$.

Use Chapters 18, 22.5–22.6, and 112.

<a name="section-d-6"></a>

## D.6 Symmetry, invariant sets, and invariant values

Concepts · [Symmetry](appendix-i.md#term-symmetry)

A symmetry is a bijection preserving the declared structure. For a selected binary relation $R$ on $X$, the test is $R(x,y)\Leftrightarrow R(\sigma(x),\sigma(y))$. For a metric $d$, it is $d(\sigma(x),\sigma(y))=d(x,y)$. Additional labels, operations, or constraints create additional tests.

| Claim                | Test                                     | What it does not establish                     |
|----------------------|------------------------------------------|------------------------------------------------|
| Fixed point          | $\sigma(x)=x$                            | That $\sigma$ fixes every other state          |
| Invariant set        | $\sigma[A]=A$                            | That every member of $A$ is individually fixed |
| Invariant observable | $q(\sigma(x))=q(x)$ for all admitted $x$ | That $q$ determines the state                  |

For $\sigma(x)=-x$ on $\mathbb{R}$, the set $A=\{-1,1\}$ is invariant, while its two members exchange. The observable $q(x)=x^{2}$ is invariant too. Zero is the only fixed point on $\mathbb{R}$, and it is absent from $A$. Restricted to $A$, this transformation has no fixed point.

Similarly, a half-turn of the unit circle preserves its distances and its point set while moving every circle point. The geometric center lies outside that carrier. Adding a requirement that one marked point remain fixed changes the symmetry question.

For a discrete update $F$, an equilibrium satisfies $F(x)=x$. For continuous evolution, it must remain fixed at every admitted time; a return after one interval need not be an equilibrium. Stability and attraction additionally need dynamics, distance, and perturbation conditions. Symmetry alone supplies neither.

Use Chapters 24, 30, and 52.

<a name="section-d-7"></a>

## D.7 Six-line operations and their fixed points

For EX03, $H=\{0,1\}^{6}$ uses bottom-to-top coordinate order $x_{1},\ldots,x_{6}$, with 0 for yin and 1 for yang for the book’s calculations. The operations are

$$
\begin{aligned}
C(x)&=(1-x_1,\ldots,1-x_6),\\
R(x)&=(x_6,x_5,x_4,x_3,x_2,x_1),\\
S(x)&=(x_4,x_5,x_6,x_1,x_2,x_3),\\
T(x)&=(x_6,x_1,x_2,x_3,x_4,x_5).
\end{aligned}
$$

$T$ moves the old first line to position two. The orientation convention belongs beside the formulas.

| Map | Order on $H$ | Fixed points | Orbit structure under that map                                  |
|-----|--------------|--------------|-----------------------------------------------------------------|
| $C$ | 2            | 0            | 32 exchanged pairs                                              |
| $R$ | 2            | 8            | 8 singletons and 28 pairs                                       |
| $S$ | 2            | 8            | 8 singletons and 28 pairs                                       |
| $T$ | 6            | 2            | 2 singletons, 1 orbit of length 2, 2 of length 3, 9 of length 6 |

For $R$, the first three bits determine the last three by reversal. For $S$, one block determines the other equal block. Each therefore has $2^{3}$ fixed points. $C$ would require a bit to equal its complement, which is impossible.

$C$ commutes with each position permutation. $R$ and $S$ commute, $S=T^{3}$, and $RTR=T^{-1}$. $R$ and $T$ generally do not commute. These are specific composition laws, not consequences of calling the maps transformations.

[Appendix E](appendix-e.md) supplies the complete state reference. No traditional name, reading, or historical ordering follows from these formal counts.

Use Chapters 23, 25–26; EX03.

<a name="section-d-8"></a>

## D.8 Reciprocal reflection and a coordinate change

For positive dimensionless $x$ and $K>0$, define $R_K(x)=K/x$. Then $R_K^{2}=\mathrm{id}$ and its positive fixed point is $\sqrt{K}$.

With the bijection $L(x)=\log x$,

$$
(L\circ R_K\circ L^{-1})(y)=\log K-y.
$$

This is reflection about $(\log K)/2$. For $K=16$, the map exchanges 2 and 8 and fixes 4. Its fixed point is their geometric mean, while their arithmetic midpoint is 5. The chosen coordinates and distance determine the meaning of a center.

Composition retains order:

$$
(R_K\circ R_J)(x)=\frac KJx,
\qquad
(R_J\circ R_K)(x)=\frac JKx.
$$

For $K=16$ and $J=4$, the two results are $4x$ and $x/4$. The components are involutions; those scaling maps are not. In this positive family the components commute exactly when $K=J$.

Zero lies outside the stated domain. An enlarged endpoint carrier requires its own definitions; endpoint names alone supply no multiplication law. A physical quantity enters the positive dimensionless model through an appropriate reference ratio.

Use Chapters 18, 27, and 114; EX04.

<a name="section-d-9"></a>

## D.9 Preservation, reflection, and exact reports

For declared relations $R_{X}$ on $X$ and $R_{Y}$ on $Y$, a map $h:X\to Y$ preserves or reflects them according to

$$
\begin{aligned}
R_X(x,x')&\Rightarrow R_Y(h(x),h(x'))
&&\text{preservation},\\
R_Y(h(x),h(x'))&\Rightarrow R_X(x,x')
&&\text{reflection}.
\end{aligned}
$$

A relation isomorphism requires a bijection and both directions. If operations are included, their preservation equations must also hold. An inverse function alone does not establish that its inverse respects the structure.

Chapter 29’s control uses $\{0,1\}$ on both sides. The source order contains only equality; the target is the chain $0\leq1$. The identity bijection preserves every source comparison. It does not reflect $0\leq1$. The underlying sets and inverse function do not repair that structural difference.

For structures consisting only of total operations, a bijective operation-preserving map does give an operation-preserving inverse. Relations retain their separate backward condition.

Exact reports require another typed equation. For a total fine update $F:X\to X$ and a surjective $h:X\to Y$, seek a total coarse update $T:Y\to Y$. A unique $T$ exists precisely when

$$
h(x)=h(x')\Rightarrow h(F(x))=h(F(x')).
$$

It then satisfies $h\circ F=T\circ h$, and induction gives

$$
h(F^n(x))=T^n(h(x)),\qquad n\ge0.
$$

Every coarse trajectory lifts from every compatible fine initial state. This does not make the fine lift unique, make $h$ injective, or establish pointwise reflection of a selected fine relation.

In EX05, $F_{a}(e)=-ae$ with $a>0$ and $h(e)=\operatorname{sign}(e)$ give the exact report $T(s)=-s$. Fine starts 1 and 2 have the same label. Fine magnitude can decay or grow while the nonzero sign labels alternate. A repeated report therefore need not be a repeated fine state.

If $h$ is also injective, it is bijective and the update correspondence becomes conjugacy $T=h\circ F\circ h^{-1}$. Fixed points and exact periods then correspond. A failure built by stitching incompatible coarse witnesses belongs to a different, inexact construction, not to this total exact semiconjugacy.

Use Chapters 20, 29–30, 45, and 118; EX05.

<a name="section-d-10"></a>

## D.10 What a compressed transformation entry must retain

Keep the object transformed, its admitted carrier, the formula, and the statement being tested together. Distinguish restoration from preservation, a fixed point from an invariant description, and an inverse function from an available action.

For finite counts, retain whether the calculation concerns states, maps, or orbits of a specified operation. For a correspondence, retain both the direction proved and the structures included. A short formula should still identify what would defeat its application.

These entries collect conditional mathematical results and constructed controls. They do not establish empirical symmetry, practical reversibility, or stability in an application by supplying a suitable-looking map.\[D1\]

SOURCE NOTE

\[D1\] The reference condenses this book’s transformation arguments, especially Chapters 18, 21–30, 45, 118, and 130, with EX03–EX05. Selected current passages were checked for inversion on map carriers, fixed objects, symmetry, six-line composition, reciprocal scaling, preservation/reflection, and exact trajectory lifting. Domains, exchanged relation sorts, and the conditions for double orthocomplement remain explicit. No new empirical symmetry, universal recovery, or stability result is inferred.
