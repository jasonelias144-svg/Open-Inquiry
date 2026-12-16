[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 476](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=476) · [Previous](chapter-66.md) · [Next](chapter-68.md)

# CHAPTER 67 Quantum Logic and Measurement

<a name="section-67-1"></a>

## 67.1 Sharp Questions and State-Dependent Certainty

Use the finite-dimensional projection-lattice model of sharp quantum questions. A proposition $E$ is a linear subspace of $H$; every such subspace is closed in finite dimension. Its orthogonal projector $P_{E}$ represents the corresponding binary test. This subspace framework belongs to the approach developed by Birkhoff and von Neumann.\[32\]

For a density state $\rho$, the probability of yes is $p_{\rho}(E)=\operatorname{tr}(\rho P_E)$. Certainty means $p=1$ and impossibility means $p=0$. For a pure state $\psi$, these conditions are respectively $\psi\in E$ and $\psi\in E^{\perp}$. If $\psi$ lies in neither subspace, its probability is strictly between 0 and 1.

An intermediate probability does not make the tested boundary vague. Nor does the model automatically assign a simultaneous predetermined Boolean value to every sharp question.

Availability of a test is another matter. The formal model supplies a projector; an actual procedure requires the appropriate operations and apparatus. Even an available test does not turn one yes result into proof that the prior preparation was already contained in $E$. Measuring the computational-zero projector on $\lvert+\rangle$ gives yes with probability 1/2.

<a name="section-67-2"></a>

## 67.2 Meet, Join, and Orthocomplement

Concepts · [Complement](appendix-i.md#term-complement) · [Lattice](appendix-i.md#term-lattice) · [Orthocomplement](appendix-i.md#term-orthocomplement)

**[Definition 67.2.1](chapter-67.md#section-67-2).** Order propositions by subspace inclusion. Define

$$
E\wedge F=E\cap F,\qquad
E\vee F=\operatorname{span}(E\cup F),\qquad
\neg E=E^\perp.
$$

The meet is the greatest subspace contained in both; the join is the least subspace containing both. Join uses linear span rather than ordinary set union. In infinite-dimensional formulations closed span is required; the present calculations stay finite-dimensional.

The bottom element is $0_L=\{0_H\}$, and the top is $H$. The bottom is not the empty set: every linear subspace contains the zero vector. It contains no pure-state ray.

Orthocomplement differs from $H\setminus E$. Most vectors outside a line need not be perpendicular to it. It also differs from $-E$, since every linear subspace satisfies $-E=E$.

Several familiar laws survive:

$$
\begin{aligned}
(E^\perp)^\perp&=E,\\
E\wedge E^\perp&=0_L,\qquad E\vee E^\perp=H,\\
(E\vee F)^\perp&=E^\perp\wedge F^\perp,\\
(E\wedge F)^\perp&=E^\perp\vee F^\perp.
\end{aligned}
$$

Orthocomplement reverses inclusion. Meet and join remain commutative, associative, idempotent, and absorbing. The question is which further identities hold throughout this lattice.

<!-- FIGURE_INSERT_BEGIN 37 -->

<a name="figure-37"></a>

### Figure 37. The join is a span, not a set union

<img src="../images/plate-37.svg" alt="Figure 37. The join is a span, not a set union. The full reading and scope follow this plate.">

Sharp quantum propositions are subspaces of $H=\mathbb C^2$, ordered by inclusion. Here the middle nodes denote four distinct one-dimensional subspaces: $$ A=\operatorname{span}|0\rangle,\quad D=\operatorname{span}|1\rangle,\quad B=\operatorname{span}|+\rangle,\quad C=\operatorname{span}|-\rangle. $$

**Reading the figure.** Every distinct middle ray meets another middle ray in the zero subspace; every two distinct rays span $H$. Hence $B\vee C=H$ even though neither $B$ nor $C$ contains $A$. The upper and lower nodes are not Boolean truth values, and the zero subspace is not the empty set.

**Scope.** A selected finite sublattice of the full qubit-subspace lattice, not the whole lattice. For subspaces, meet is intersection, join is linear span, and orthocomplement is defined by the inner product. This example establishes failure of distributivity, not failure of all lattice laws.

\[Drawing: see [Figure 37](chapter-67.md#figure-37) in the PDF.\]

<!-- FIGURE_INSERT_END 37 -->

<a name="section-67-3"></a>

## 67.3 Complements and Their Uniqueness Conditions

Concepts · [Complement](appendix-i.md#term-complement) · [Orthocomplement](appendix-i.md#term-orthocomplement)

For nonzero $H$, no sharp subspace satisfies $E=E^{\perp}$. Such equality would give $E=E\wedge E^{\perp}=0_L$, while $E\vee E^{\perp}=H$ would then force $H=0_L$.

A scalar probability of 1/2 therefore does not describe a self-negating sharp proposition. The probability and the proposition occupy different carriers.

The inner product selects one orthocomplement, but the meet-zero/join-top conditions alone need not select it. In $\mathbb{C}^{2}$, let $E=\operatorname{span}|0\rangle$ and $F=\operatorname{span}|+\rangle$. Their meet is $0_L$ and their join is $H$, yet $F$ is not $E^{\perp}=\operatorname{span}|1\rangle$.

Such an $F$ is a lattice complement of $E$ without being its orthocomplement. Thus the classical set argument that exclusion and coverage uniquely determine complement cannot be transferred merely by replacing intersection and union symbols with quantum meet and join. The underlying operations have changed.

<a name="section-67-4"></a>

## 67.4 The Exact Failure of Distributivity

**[Result 67.4.1](chapter-67.md#section-67-4).** Use the shared qubit construction:

$$
A=\operatorname{span}|0\rangle,\qquad
B=\operatorname{span}|+\rangle,\qquad
C=\operatorname{span}|-\rangle.
$$

Since $|+\rangle$ and $|-\rangle$ form a basis, $B\vee C=H$. Consequently,

$$
A\wedge(B\vee C)=A.
$$

But the distinct lines $A,B$ have only the zero vector in common, as do $A,C$. Therefore

$$
(A\wedge B)\vee(A\wedge C)=0_L.
$$

$A\ne0_L$, so distributivity fails. The join $B\vee C$ includes every linear combination of the two lines, including $\lvert0\rangle$. Their set union does not.

Adding $D=\operatorname{span}|1\rangle$ gives a six-element sublattice. The edges in this diagram show inclusion covers within that selected sublattice:

<img src="../images/inline-diagram-67-4.svg" alt="Inclusion covers in the selected sublattice. H is above four incomparable atoms A, D, B, and C; each atom is above the zero subspace. Lines show inclusion covers, without directional arrows.">

<details>
<summary>
Diagram source
</summary>

``` text
flowchart TB
    H["H"] --- A["A"]
    H --- D["D"]
    H --- B["B"]
    H --- C["C"]
    A --- O["{0}"]
    D --- O
    B --- O
    C --- O
```

</details>

The orthocomplement pairs are $A,D$ and $B,C$. The full qubit lattice contains infinitely many other rays; the diagram is a sufficient finite witness, not its complete inventory.

The complement identities still hold. This example establishes failure of one distributive law under the stated operations; it does not assert that a proposition and its orthocomplement are jointly certain.

<a name="section-67-5"></a>

## 67.5 Orthomodularity Retains a Conditional Decomposition

**[Result 67.5.1](chapter-67.md#section-67-5).** A retained law uses an inclusion premise:

$$
E\subseteq F
\quad\Longrightarrow\quad
F=E\vee(E^\perp\wedge F).
$$

To prove it, take $f\in F$ and split $f=P_{E}f+(I-P_{E})f$. The first term lies in $E$ and hence $F$. The second lies in $E^{\perp}$ and remains in $F$ because both $f$ and $P_{E}f$ belong to $F$. Thus every $f$ belongs to the displayed orthogonal sum. Conversely, both summand spaces are contained in $F$.

This is the orthomodular law. Its premise does work: it licenses decomposition of a containing subspace around a contained one. It does not restore unrestricted distributivity.

<a name="section-67-6"></a>

## 67.6 Compatible Contexts Contain Boolean Structure

Choose a complete orthogonal resolution $I=\sum_j P_j$, with $P_jP_k=0$ for $j\ne k$. Its coarse questions have projectors $\sum_{j\in S}P_j$, where $S$ is a subset of outcome labels. Their meet, join, and complement correspond to intersection, union, and complement of those labels.

Within this context, the sharp events form a Boolean algebra. The outcome labels can also be assigned eigenvalues $\lambda_j$ of an observable $\sum_j\lambda_jP_j$. Those labels are distinct from the individual projector’s yes/no eigenvalues.

**[Definition 67.6.1](chapter-67.md#section-67-6).** For two sharp propositions, compatibility means

$$
P_EP_F=P_FP_E.
$$

In finite dimension, commuting projectors admit a common orthonormal eigenbasis. Their operations then satisfy

$$
P_{E\wedge F}=P_EP_F,\qquad
P_{E\vee F}=P_E+P_F-P_EP_F.
$$

Orthogonality implies compatibility, but compatibility need not imply orthogonality. Inclusion also supplies compatible pairs. The whole subspace lattice contains different contexts whose projectors need not commute.

<a name="section-67-7"></a>

## 67.7 Operator Products Are Not Lattice Meets

For the qubit propositions $A=\operatorname{span}|0\rangle$ and $B=\operatorname{span}|+\rangle$,

$$
P_A=\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
P_B=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$

Their products differ:

$$
P_AP_B=\frac12\begin{pmatrix}1&1\\0&0\end{pmatrix},
\qquad
P_BP_A=\frac12\begin{pmatrix}1&0\\1&0\end{pmatrix}.
$$

Neither is the zero projector representing $A\wedge B$. The lattice meet remains commutative even though these operator products do not commute. Confusing the two compositions assigns a failure to the wrong operation.

Test implementation is also separate from a basis label. With the Hadamard matrix from the preceding chapter,

$$
H_d^\dagger P_AH_d=P_B.
$$

If those operations are available, applying $H_{d}$ and then testing computational zero implements the original plus question. Calling that question testable only by one named apparatus would therefore be too restrictive.

<a name="section-67-8"></a>

## 67.8 Probabilities Do Not Supply a Universal Scalar Conjunction

Within a compatible context, ordinary event-probability rules apply. In particular,

$$
p(E\vee F)=p(E)+p(F)-p(E\wedge F)
$$

for compatible $E,F$. Orthogonal events have additive probabilities because their meet is bottom.

Across arbitrary propositions, the numerical probabilities alone do not determine the probability of the lattice meet. In state $|0\rangle$, $p(B)=p(C)=1/2$. The pair $B,B$ has those two input probabilities and meet probability $1/2$; the pair $B,C$ has the same two input probabilities and meet probability 0.

No single function $T(p(E),p(F))$ can return both required values for the same numerical inputs. Classical probabilities likewise require dependence information beyond individual marginals. The specifically displayed quantum difference is the event structure and its incompatible contexts, rather than this scalar insufficiency alone.

<a name="section-67-9"></a>

## 67.9 A Specified Sequence of Measurements

Adopt ideal selective Lüders projection for this construction. After yes for $P$, provided $\operatorname{tr}(\rho P)>0$, the state is

$$
\rho_P=\frac{P\rho P}{\operatorname{tr}(\rho P)}.
$$

This instrument specification supplies a state change as well as an outcome probability. A general test’s effect does not uniquely specify its post-measurement state.\[33\]

For two such selected tests, yes for $P$ followed by yes for $Q$ has joint probability

$$
\Pr(P_y,Q_y)
=\operatorname{tr}(QP\rho PQ)
=\operatorname{tr}(\rho PQP).
$$

Use $\rho=P_{A}$, $P=P_{A}$, $Q=P_{B}$. The complete outcome distributions are:

| Order        | Yes, yes | Yes, no | No, yes | No, no |
|--------------|----------|---------|---------|--------|
| $P$ then $Q$ | 1/2      | 1/2     | 0       | 0      |
| $Q$ then $P$ | 1/4      | 1/4     | 1/4     | 1/4    |

The first ordering’s yes-yes branch ends in $\lvert+\rangle$; the reverse ordering’s yes-yes branch ends in $\lvert0\rangle$. Meanwhile $A\wedge B$ remains the zero subspace in both orders.

Sequential acceptance is therefore not generally the probability of the lattice meet. For commuting $P,Q$, their product is the meet projector and these ideal sequential joint probabilities agree with its Born probability. The instrument and ordering remain part of the operational statement.

<!-- FIGURE_INSERT_BEGIN 38 -->

<a name="figure-38"></a>

### Figure 38. Changing measurement order changes the branches

<img src="../images/plate-38.svg" alt="Figure 38. Changing measurement order changes the branches. The full reading and scope follow this plate.">

Use the same initial qubit preparation and the same two sharp questions in both experiments. Merely reversing the order of ideal selected projections changes the joint frequencies. $$ \rho=|0\rangle\!\langle0|,\quad P=|0\rangle\!\langle0|,\quad Q=|+\rangle\!\langle+|,\qquad PQ\ne QP,\quad \operatorname{ran}(P)\cap\operatorname{ran}(Q)=\{0_H\}. $$

**Reading the figure.** The four labels in each panel refer to that panel’s *first* and *second* tests. Reversing the order changes both the joint distribution and the selected yes–yes final state: $|+\rangle$ after $P,Q$ versus $|0\rangle$ after $Q,P$.

**Scope.** [Chapter 67.9](chapter-67.md#section-67-9): ideal selective L"uders projection with a fresh identically prepared qubit per trial. These results are not predicted by the lattice meet alone, and different measurement instruments require separate analysis.

\[Drawing: see [Figure 38](chapter-67.md#figure-38) in the PDF.\]

<!-- FIGURE_INSERT_END 38 -->

<a name="section-67-10"></a>

## 67.10 Forgetting an Outcome Changes the Retained State

If the specified binary projective test is performed and its outcome is discarded, the resulting density operator is

$$
\mathcal D_P(\rho)=P\rho P+(I-P)\rho(I-P).
$$

For computational-zero $P$, this map sends both the plus and minus pure states to $I/2$. They had different relative-phase information, which the retained state no longer distinguishes.

The map is many-to-one and cannot be inverted on the entire input state space. This is a property of that specified outcome-forgotten operation, not of the word observation by itself.

Keeping the outcome instead permits a conditional description of the selected branch. The lattice join $E\vee E^{\perp}=H$, the probability sum $p(E)+p(E^{\perp})=1$, and the channel that discards an outcome are three distinct statements.

<a name="section-67-11"></a>

## 67.11 A Broader Carrier Admits a Different Fixed Point

A more general binary effect $K$ is Hermitian with $0\leq K\leq I$. Its outcome probability is $\operatorname{tr}(\rho K)$, and its paired effect is $I-K$. Here operator inequalities mean nonnegative quadratic forms.

Unlike a sharp projector, an effect can satisfy $K=I-K$: the solution is $K=I/2$. It gives probability 1/2 in every normalized density state. For nonzero $H$ it is not a projection, since $K^{2}=I/4$ differs from $K$.

Thus the absence of a fixed sharp orthocomplement coexists with a fixed unsharp effect and a fixed scalar under $p\mapsto1-p$. In a two-dimensional space, $I/2$ can also represent a mixed preparation, with a different typed role. Extending the carrier requires specifying the new operations rather than assigning it the sharp lattice automatically.

<a name="section-67-12"></a>

## 67.12 Incompatibility, Vagueness, and the Next Joint Question

The propositions in the counterexample have exact subspaces and exact projectors. Their incompatibility is noncommutation, not an uncertain category boundary. Intermediate Born probabilities can occur for sharp questions in fully specified pure states.

A fuzzy predicate assigns membership grades under declared operations. A sharp quantum question uses subspace geometry and a state-dependent probability rule. Sharing the interval $[0,1]$ does not identify their meanings or algebra.

The six-element witness establishes the stated lattice failure; it does not by itself establish a hidden-variable or general contextuality theorem. Further claims require their own assumptions.

\[32\] Garrett Birkhoff and John von Neumann, “The Logic of Quantum Mechanics,” Annals of Mathematics 37(4) (1936), 823–843. Selected opening, subspace-calculus, and distributivity passages consulted. The finite constructions and orthomodular proof are stated explicitly here; no complete historical or infinite-dimensional audit is claimed. <https://sites.unimi.it/carati/didattica/fondamenti/BirkhoffVanNeumann.pdf>

\[33\] John Preskill, Lecture Notes for Ph219/CS219, [Chapter 3](chapter-3.md), “Foundations II: Measurement and Evolution,” updated October 2018. Selected §3.1 orthogonal/generalized measurement, conditional versus outcome-forgotten states, and the distinction between effects and post-measurement transformations. <https://www.preskill.caltech.edu/ph219/chap3_15.pdf>
