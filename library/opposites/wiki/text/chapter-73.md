[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 529](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=529) · [Previous](chapter-72.md) · [Next](part-viii.md)

# CHAPTER 73 Logical Structures and Their Translations

The preceding chapters have developed several formal laboratories for opposition. Their connections become useful when a map identifies what survives translation. A shared word, symbol, or numerical range supplies a question to investigate; the map and its laws supply the answer.

We now compare the structures directly. Some connections preserve an entire declared algebra. Others retain only an ordering, a threshold decision, or one measurement probability. Their differences can be proved with small constructions.

<a name="section-73-1"></a>

## 73.1 Carriers Before Comparisons

Let $X$ be a fixed nonempty finite set and $H$ a nonzero finite-dimensional complex Hilbert space. The three principal structures are:

| Structure                  | Carrier and operations                                                   | Interpretation                                 |
|----------------------------|--------------------------------------------------------------------------|------------------------------------------------|
| Boolean sets               | Subsets of $X$; intersection, union, complement in $X$                   | Sharp membership under specified predicates    |
| Selected fuzzy algebra     | Functions $X\to[0,1]$; pointwise min, max, and $1-u$                     | Graded membership under specified rules        |
| Sharp quantum propositions | Linear subspaces of $H$; intersection, linear-span join, orthocomplement | Questions represented by orthogonal projectors |

Order is inclusion for sets and subspaces, and pointwise numerical order for membership functions. The respective bottom/top pairs are $\varnothing/X$, constant 0/constant 1, and $\{0\}/H$. The zero subspace contains the zero vector; it is not the empty set.

The fuzzy row declares the particular operations used in the comparison.\[28\] Chapter 65’s alternative strong connectives remain different operations. The quantum row declares a projection-lattice model, rather than treating complex amplitudes as its propositions.\[32\]

<a name="section-73-2"></a>

## 73.2 Preservation, Reflection, and Coverage

For an ordered source $S$, ordered target $T$, and map $f:S\to T$, order preservation and order reflection mean respectively

$$
\begin{aligned}
a\leq_S b&\Rightarrow f(a)\leq_T f(b),
&&\text{preservation},\\
f(a)\leq_T f(b)&\Rightarrow a\leq_S b,
&&\text{reflection}.
\end{aligned}
$$

The relation being preserved or reflected must be named. Preservation of a binary operation instead requires $f(a\star_S b)=f(a)\star_T f(b)$. An injective map preserving the declared operations also reflects equality of expressions built from those operations: equal translated results imply equal original results.

Surjectivity asks a different question: does every target object occur as an image? Missing target objects do not, by themselves, show failure of reflection on source objects.

For example, restrict subsets of $\{a,b\}$ to $\{a\}$, using $r(A)=A\cap\{a\}$. This map preserves intersection, union, both bounds, and complement relative to the respective carriers. Yet $r(\{b\})=r(\varnothing)=\varnothing$. It loses the distinction between two source sets and fails to reflect their inclusion: $r(\{b\})\subseteq r(\varnothing)$, although $\{b\}\not\subseteq\varnothing$.

Operation preservation can therefore coexist with information loss. Conversely, an embedding into a larger target can preserve and reflect the specified relations without covering that whole target.

<a name="section-73-3"></a>

## 73.3 Sets and Characteristic Vectors

**[Result 73.3.1](chapter-73.md#section-73-3).** Define $\Phi(A)(x)=1$ when $x\in A$ and 0 otherwise. The characteristic-function correspondence gives

$$
\begin{aligned}
\Phi(A\cap B)&=\min(\Phi(A),\Phi(B)),\\
\Phi(A\cup B)&=\max(\Phi(A),\Phi(B)),\\
\Phi(X\setminus A)&=1-\Phi(A).
\end{aligned}
$$

These equations hold coordinate by coordinate. Every binary-valued function determines exactly one subset, recovered from its coordinates equal to 1. Thus $\Phi$ is an isomorphism between the set algebra and the binary cube equipped with these operations. It preserves and reflects inclusion and equality.

Symmetric difference corresponds to coordinatewise XOR. Ordinary vector addition is another operation: adding two 1 coordinates gives 2, outside the binary cube. Placing characteristic vectors in an ambient vector space does not make all that space’s operations part of the Boolean correspondence.

This translation changes representation while retaining the stated set structure exactly.

<a name="section-73-4"></a>

## 73.4 Crisp Endpoints and Fuzzy Cuts

Including the binary cube in $[0,1]^X$ gives an embedding of the Boolean algebra into the selected fuzzy algebra. The formulas in 73.3 remain valid on the image. The embedding is injective and reflects order; its image omits all functions with an interior grade.

The enlarged algebra has additional behavior. For $u=0.3$, its selected conjunction with $n(u)=0.7$ is 0.3, and its selected disjunction is 0.7. Those results do not arise at Boolean endpoints. Min/max still obey distributivity, while the Boolean complement identities fail at interior grades.

**[Definition 73.4.1](chapter-73.md#section-73-4).** A threshold produces a different map. For $0<\alpha\leq1$, define $C_{\alpha}(\mu)=\{x:\mu(x)\geq \alpha\}$. Then

$$
\begin{aligned}
C_\alpha(\min(\mu,\nu))
&=C_\alpha(\mu)\cap C_\alpha(\nu),\\
C_\alpha(\max(\mu,\nu))
&=C_\alpha(\mu)\cup C_\alpha(\nu).
\end{aligned}
$$

**[Result 73.4.2](chapter-73.md#section-73-4).** A minimum meets the threshold exactly when both inputs do; a maximum meets it exactly when at least one does. This proves preservation of binary meet and join, as well as both bounds.

Complement need not survive. On a one-point carrier, take $\mu=1/2$ and $\alpha=1/2$. Both $C_{\alpha}(\mu)$ and $C_{\alpha}(1-\mu)$ contain the point, whereas the ordinary complement of $C_{\alpha}(\mu)$ is empty. More generally, no map from the full grade interval into a nontrivial Boolean algebra can preserve standard negation: the fixed grade 1/2 would have to map to a Boolean element equal to its own complement, which does not exist.

A single cut also loses grade information: 0.6 and 0.9 have the same 0.5-cut. The complete family of positive cuts retains the grade:

$$
\mu(x)=\sup\bigl(\{0\}\cup
\{\alpha\in(0,1]:x\in C_\alpha(\mu)\}\bigr).
$$

For $\mu(x)>0$, the admitted levels are exactly $(0,\mu(x)]$; for grade 0, only the adjoined 0 remains. Recoverability depends on retaining the whole family, not on treating one threshold decision as equivalent to its source.

<a name="section-73-5"></a>

## 73.5 A Boolean Context Inside Hilbert Space

**[Result 73.5.1](chapter-73.md#section-73-5).** Now take $H=\mathbb{C}^X$ with orthonormal basis $\{e_{x}:x\in X\}$. Map a subset $A$ to its coordinate subspace

$$
J(A)=\operatorname{span}\{e_x:x\in A\}.
$$

Unique basis coefficients give the exact correspondences

$$
\begin{aligned}
J(A\cap B)&=J(A)\wedge J(B),\\
J(A\cup B)&=J(A)\vee J(B),\\
J(X\setminus A)&=J(A)^\perp,\\
A\subseteq B&\Longleftrightarrow J(A)\subseteq J(B).
\end{aligned}
$$

The empty set maps to $\{0\}$, and $X$ maps to $H$. For the meet identity, a vector supported only on $A$ and only on $B$ is supported on their intersection. For the join identity, the combined allowed coordinates are those in $A\cup B$. Orthogonality identifies exactly the omitted coordinates for the complement identity.

The corresponding projector is the diagonal sum $P_A=\sum_{x\in A}|e_x\rangle\langle e_x|$. These projectors commute. Their family is a Boolean context within the larger sharp-proposition lattice.

When $|X|\geq2$, that family omits lines such as $\operatorname{span}(e_{a} + e_{b})$ for distinct $a,b$. This lack of surjectivity does not undo preservation or reflection on the coordinate subspaces. It identifies the scope of the embedding. Choosing a different orthonormal basis supplies another context; identifying its physical question requires the corresponding observable and test.

<!-- FIGURE_INSERT_BEGIN 46 -->

<a name="figure-46"></a>

### Figure 46. An exact Boolean context is not the whole quantum lattice

<img src="../images/plate-46.svg" alt="Figure 46. An exact Boolean context is not the whole quantum lattice. The full reading and scope follow this plate.">

The mapping from subsets to coordinate subspaces preserves meet, join, and complement. But the surrounding Hilbert-space lattice contains additional lines, not represented by that selected context. $$ X=\{a,b\},\quad H=\mathbb C^2,\quad J(A)=\operatorname{span}\{e_x:x\in A\}, \qquad J(X\setminus A)=J(A)^\perp. $$

**Reading the figure.** The arrows map $\varnothing,\{a\},\{b\},X$ to $\{0_H\},\langle e_a\rangle,\langle e_b\rangle,H$. The slanted line is a valid quantum proposition but has no preimage under $J$.

**Scope.** Chapter 73.5–73.6: the basis is fixed and orthonormal. This finite Boolean context is exact, although distributivity fails for the full lattice of subspaces. The sketch of the extra line is geometric, not a complete drawing of all complex one-dimensional subspaces.

\[Drawing: see [Figure 46](chapter-73.md#figure-46) in the PDF.\]

<!-- FIGURE_INSERT_END 46 -->

<a name="section-73-6"></a>

## 73.6 Why the Whole Quantum Lattice Does Not Become Boolean

The shared qubit witness makes the obstruction explicit. In $H=\mathbb{C}^{2}$, set $A=\operatorname{span}|0\rangle$, $B=\operatorname{span}|+\rangle$, and $C=\operatorname{span}|-\rangle$, where $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt{2}$. Then

$$
A\wedge(B\vee C)=A,
\qquad
(A\wedge B)\vee(A\wedge C)=\{0\}.
$$

The first result follows because $B\vee C=H$; the second because the three lines are distinct. Thus distributivity fails, although orthocomplement still satisfies $E\wedge E^{\perp}=\{0\}$ and $E\vee E^{\perp}=H$.

**[Result 73.6.1](chapter-73.md#section-73-6).** There can be no injective map of this whole lattice into a Boolean algebra preserving both meet and join. If there were, applying the map to the displayed expressions would give equal results by Boolean distributivity. Injectivity would then force $A=\{0\}$, contradicting the construction.

This obstruction concerns the specified operations and faithfulness requirement. It leaves intact the Boolean contexts of 73.5 and encodings preserving less structure. It also explains why agreement on complement identities cannot establish equivalence of the full algebras.

<a name="section-73-7"></a>

## 73.7 Probabilities Are Another Map

A normalized density state $\rho$ assigns a sharp question $E$ the Born probability

$$
p_\rho(E)=\operatorname{tr}(\rho P_E).
$$

This assignment requires the preparation as well as the question.\[33\] It obeys $p_{\rho}(E^{\perp})=1-p_{\rho}(E)$ and preserves order: for $E\subseteq F$, the difference $P_{F} - P_{E}$ is the projector onto the remaining orthogonal part, so its expectation is nonnegative.

It need not reflect distinctions between propositions. In the qubit state $\rho=I/2$, every one-dimensional subspace has probability 1/2. Distinct questions therefore receive identical numbers.

For the orthogonal lines $B,C$ above, the same state gives

$$
p_\rho(B)=p_\rho(C)=\frac12,
\qquad
p_\rho(B\wedge C)=0,
\qquad
p_\rho(B\vee C)=1.
$$

Min of the two probabilities is 1/2 rather than 0; max is 1/2 rather than 1. The probability map therefore does not preserve the fuzzy min/max operations as lattice meet/join, despite preserving the numerical complement rule.

Even classical event probabilities require dependence information beyond two individual marginals. Scalar insufficiency alone is not specifically quantum. Here the quantum proposition carrier and its incompatible contexts supply the additional structural issue.

<a name="section-73-8"></a>

## 73.8 A Grade Can Be Encoded Without Identifying the Algebras

**[Definition 73.8.1](chapter-73.md#section-73-8).** A legitimate bridge can be constructed deliberately. For $u\in[0,1]$, define

$$
|\psi_u\rangle=\sqrt u\,|0\rangle+\sqrt{1-u}\,|1\rangle.
$$

The state is normalized, and computational-zero measurement has probability $u$. A supplied membership grade can therefore be encoded as one chosen measurement probability. The amplitudes are the square roots, and their interpretation comes from the specified preparation/readout convention.

This construction does not preserve fuzzy negation as sharp orthocomplement. If $R(u)=\operatorname{span}|\psi_{u}\rangle$, then $R(1/2)=R(1-1/2)=\operatorname{span}|+\rangle$, whereas $R(1/2)^{\perp}=\operatorname{span}|-\rangle$.

Define the bit-flip unitary $X_{b}$ by $X_{b}|0\rangle=|1\rangle$ and $X_{b}|1\rangle=|0\rangle$. It satisfies $X_{b}|\psi_{u}\rangle=|\psi_{1-u}\rangle$. It implements the encoded numerical exchange; it does not turn every ray into its orthocomplement. The operation being represented matters as much as the numbers.

Other relative phases can produce the same computational-basis probabilities. Recovering one probability is therefore weaker than recovering an arbitrary preparation. Any implementation also requires the preparation, precision, and readout account developed in [Chapter 72](chapter-72.md).

<a name="section-73-9"></a>

## 73.9 Quantification Extends a Different Dimension

Classical first-order logic introduces variables, predicates, and quantifiers under a domain interpretation. It need not replace Boolean truth values with a new grade carrier. For a fixed interpretation, a formula’s satisfying assignments form a set; Boolean connectives act on such sets, while quantifiers introduce additional operations.

A finite construction shows what existential elimination retains. Let $D=\{0,1\}$ and let a binary predicate have satisfying pairs $R\subseteq D^{2}$. Eliminating the first variable gives

$$
\exists_xR=\{y\in D:\text{some }x\in D
\text{ satisfies }(x,y)\in R\}.
$$

This direct-image map preserves unions. It need not preserve intersections: $R=\{(0,0)\}$ and $S=\{(1,0)\}$ both give the output set $\{0\}$, while $R\cap S$ is empty. Separate witnesses cannot automatically be replaced by one common witness.

**[Definition 73.9.1](chapter-73.md#section-73-9).** Universal elimination can be defined by complementing, existentially eliminating, and complementing again, with the source and target carriers retained:

$$
\forall_xR=D\setminus\exists_x(D^2\setminus R).
$$

These are semantic operations for the fixed domain, not a complete account of first-order syntax or proof theory. The comparison adds quantification to the algebraic picture without presenting it as a fourth numerical scale. Likewise, direct image of a set and orthogonal projection of a vector require different definitions despite sharing the word projection.

<a name="section-73-10"></a>

## 73.10 What Each Laboratory Contributes

The comparisons now have explicit mathematical content: a characteristic-vector isomorphism, endpoint and coordinate-subspace embeddings, a lossy cut, a state-dependent probability assignment, a chosen state encoding, and variable-eliminating set maps. Each has a stated domain, codomain, and preservation claim.

| Laboratory | Opposition question it makes precise                                              | Additional specification required                  |
|------------|-----------------------------------------------------------------------------------|----------------------------------------------------|
| Boolean    | Which extensions exclude and cover under complement?                              | Carrier and predicate meanings                     |
| Fuzzy      | How do graded predicates and their negations combine?                             | Membership calibration, operations, and thresholds |
| Quantum    | Which sharp questions are compatible, and how do preparations determine outcomes? | Subspaces, state, and measurement procedure        |

A useful comparison contract names the objects, the map, the operations and relations preserved or reflected, the distinctions lost, and the target objects outside the image. If the intended translation also concerns computation, its resource conditions belong in the contract.

These mathematical laboratories support a general inquiry into opposition through their similarities, differences, and exact connections. Their conclusions remain conditional on the chosen structures. Applying them to another subject requires a receiving-domain interpretation and a test that the proposed correspondence fits that subject.

Part VIII turns to force, flow, and resonance, beginning with charge and field configurations. The formal questions developed here will travel with us: what is opposed, what transforms, what remains invariant, and which relations actually govern the configuration? Physical answers will also require units, sources, interactions, boundaries, and evidence.

Source note continuation: \[28\] Zadeh’s membership, complement, min/max, and distributive-lattice definitions, selected §§II–III, also consulted in a transcription of the original paper. \[32\] Birkhoff–von Neumann, selected opening and §10 on subspace logic and distributivity. \[33\] Preskill [Chapter 3](chapter-3.md), updated October 2018, selected §3.1 on projector/effect probabilities. The maps, finite examples, and preservation or obstruction arguments are developed explicitly here; no complete reading of these works is claimed.
