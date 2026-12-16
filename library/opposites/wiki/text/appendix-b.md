[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 1010](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=1010) · [Previous](appendix-a.md) · [Next](appendix-c.md)

# APPENDIX B Notation, Types, and Formal Conventions

<a name="section-b-1"></a>

## B.1 Begin with the declaration

Concepts · [Domain](appendix-i.md#term-domain) · [Function](appendix-i.md#term-function) · [Partial map](appendix-i.md#term-partial-map) · [Sort](appendix-i.md#term-sort) · [Well-formedness and typing](appendix-i.md#term-well-formedness-and-typing)

Symbols acquire their roles within a declared context. Record what the objects are, which inputs an expression admits, and what its output means. The same letter can name different objects in different chapters.

| Declaration            | Reading                                                 | Required distinction                                              |
|------------------------|---------------------------------------------------------|-------------------------------------------------------------------|
| $x\in X$               | $x$ is an admitted element of carrier $X$               | An element is not automatically a subset or predicate             |
| $A\subseteq X$         | $A$ is a subset of $X$                                  | Its members and its cardinality are different objects             |
| $P(x)$                 | Predicate $P$ applied to an admitted argument           | The expression and its truth under an interpretation are distinct |
| $R\subseteq X\times Y$ | A binary relation with ordered argument sorts           | Reversing positions also changes the declared signature           |
| $f:X\to Y$             | A total function from $X$ to $Y$                        | Each $x\in X$ has one output in $Y$; bijectivity is additional    |
| $f:X\rightharpoonup Y$ | A partial function with a declared admission set in $X$ | An excluded input has no value supplied by that declaration       |

The classical predicate discussions normally use a nonempty active carrier. Subsets, relation extensions, and partial-map admission sets may be empty. A different carrier convention must be stated where used.

Distinguish four diagnoses. A malformed string does not supply an expression of the stated grammar. A wrong-sort application supplies an argument of an undeclared kind. A well-typed assertion can be false. A well-typed operation can be undefined at an excluded input. These are different from an inference whose premises are meaningful but do not imply its conclusion.

For example, with $X=\{a,b\}$ and predicate extension $\{a\}$, $P(b)$ is false. Applying $P$ to a numerical value not admitted in $X$ is a wrong-sort application. The expression $1/0$ lies outside the ordinary real reciprocal’s domain. Equal outputs of a many-to-one map do not establish equal inputs.

See Chapters 10–11, 18–20.

<a name="section-b-2"></a>

## B.2 Sets, predicates, and classical logic

Concepts · [Characteristic function](appendix-i.md#term-characteristic-function) · [Negation](appendix-i.md#term-negation)

| Notation                                               | Meaning                                                | Convention                                                                              |
|--------------------------------------------------------|--------------------------------------------------------|-----------------------------------------------------------------------------------------|
| $\varnothing$; $\mathcal P(X)$                         | Empty set; the set of all subsets of $X$               | $\varnothing$ is one member of $\mathcal P(X)$                                          |
| $A\cup B$; $A\cap B$; $A\setminus B$                   | Union; intersection; relative difference               | Retain the active carrier for complement $X\setminus A$                                 |
| $A\subseteq B$; $A\subsetneq B$                        | Inclusion; proper inclusion                            | Equality is allowed only in the first                                                   |
| $\lvert A\rvert$                                       | Cardinality of $A$                                     | This is a number, not $A$ itself                                                        |
| $(x,y)$; $X\times Y$                                   | Ordered pair; Cartesian product                        | Order and argument sorts matter                                                         |
| $\chi_{A}:X\to\{0,1\}$                                 | Characteristic function of subset $A$                  | Value 1 means membership; value 0 means nonmembership                                   |
| $\neg\varphi$; $\varphi\wedge\psi$; $\varphi\vee\psi$  | Classical negation, conjunction, inclusive disjunction | These act on claims under the stated classical semantics                                |
| $\varphi\Rightarrow\psi$; $\varphi\Leftrightarrow\psi$ | Implication; equivalence                               | Neither symbol alone asserts a causal process                                           |
| $\forall x\in X$; $\exists x\in X$                     | For every admitted $x$; for some admitted $x$          | The carrier and scope of the following formula must remain visible                      |
| $:=$; $=$; $\neq$                                      | Defined as; equals; does not equal                     | A definition introduces a convention; equality asserts sameness of the declared objects |

Where extension brackets are used, write

$$
\llbracket P\rrbracket=\{x\in X:P(x)\}.
$$

Two predicates can have equal extensions in a selected context without having identical meanings or equal extensions in every other context.

Quantifier order is substantive. On $X=\{0,1\}$, every $x$ has a $y$ with $y=x$. There is no single $y$ equal to every $x$. Thus $\forall x\exists y$ and $\exists y\forall x$ cannot be interchanged without an argument. Parentheses should make the reach of negation and quantifiers explicit.

The four-region labels 10, 01, 11, and 00 record two classical memberships. They are not numerical grades, probabilities, or four additional truth values. Unknown membership records unresolved alternatives among these assignments.

See Chapters 11–16, 19, and 63; Appendix A.2.

<a name="section-b-3"></a>

## B.3 Maps, composition, images, and inverses

Concepts · [Composition](appendix-i.md#term-composition) · [Fiber](appendix-i.md#term-fiber) · [Function](appendix-i.md#term-function) · [Identity](appendix-i.md#term-identity) · [Image](appendix-i.md#term-image) · [Inverse](appendix-i.md#term-inverse) · [Partial map](appendix-i.md#term-partial-map) · [Reciprocal](appendix-i.md#term-reciprocal)

| Notation           | Meaning                                                                      | Domain requirement                                                      |
|--------------------|------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| $\mathrm{id}_{X}$  | Identity map on $X$                                                          | Returns each admitted $x$ unchanged                                     |
| $g\circ f$         | First $f$, then $g$                                                          | $f$’s output must admit the next operation                              |
| $f^{n}$            | $n$-fold iteration of a self-map                                             | $f^{0}=\mathrm{id}_{X}$; each step must be admitted for partial maps    |
| $f[A]$             | Direct image $\{f(x):x\in A\}$                                               | $A$ must consist of admitted inputs                                     |
| $f^{-1}[B]$        | Inverse image $\{x\in X:f(x)\in B\}$ for total $f:X\to Y$ and $B\subseteq Y$ | This set construction does not require $f$ to be invertible             |
| $f^{-1}:Y\to X$    | Two-sided inverse function                                                   | Requires bijectivity on the declared carriers                           |
| $1/f(x)$           | Reciprocal of a numerical output                                             | Requires an admitted, nonzero output in the chosen number system        |
| $m:S\times T\to U$ | A binary operation with specified input and output sorts                     | Its type alone supplies no associativity, commutativity, or inverse law |

Function inverse and inverse image are distinguished here by their argument types and, where helpful, brackets. Neither should be inferred from an exponent-shaped symbol. In particular, $f^{-1}$ is not generally the pointwise reciprocal $1/f$.

For partial maps with compatible ambient carriers,

$$
\operatorname{dom}(g\circ f)
=\{x\in\operatorname{dom}(f):f(x)\in\operatorname{dom}(g)\}.
$$

Equality of partial maps requires equal admission sets and equal values there. Agreement only on their common domain is weaker.

For $S=\{0,1,2\}$, let $U$ raise a state by one when the result stays in $S$, and $L$ lower it under the same rule. Then

$$
L\circ U=\operatorname{id}_{\{0,1\}},\qquad
U\circ L=\operatorname{id}_{\{1,2\}}.
$$

These restricted identities are represented as partial self-maps of $S$. Neither equals $\mathrm{id}_{S}$, and their domains differ. With appropriately restricted total-map carriers, $U$ and $L$ instead form an inverse pair.

For total $f:X\to Y$ and $g:Y\to X$, the two-sided claim requires both $g\circ f=\mathrm{id}_{X}$ and $f\circ g=\mathrm{id}_{Y}$. A single successful recovery does not establish either identity universally.

See Chapters 21–23, 29, and 112.

<!-- FIGURE_INSERT_BEGIN 106 -->

<a name="figure-106"></a>

### Figure 106. An inverse image is not an inverse function

<img src="../images/plate-106.svg" alt="Figure 106. An inverse image is not an inverse function. The full reading and scope follow this plate.">

The notation $f^{-1}$ can identify a *set of preimages* without supplying a single-valued inverse map. The source and target types decide the question. $$ f:\mathbb{R}\to[0,\infty),\quad f(x)=x^2, \qquad f^{-1}[\{4\}]=\{-2,2\}. $$

**Reading the figure.** The unrestricted map has two inputs for the output $4$, so it has no inverse *function* on those carriers. Restricting the input carrier changes the invertibility question.

**Scope.** Appendix B.3 and C.1. Real quadratic map; exact domain and codomain are part of each claim. The inverse-image construction is meaningful even where the function is not bijective.

\[Drawing: see [Figure 106](appendix-b.md#figure-106) in the PDF.\]

<!-- FIGURE_INSERT_END 106 -->

<a name="section-b-4"></a>

## B.4 Vectors, operators, and products

| Notation                                                 | Meaning                                                | Qualification                                                                     |
|----------------------------------------------------------|--------------------------------------------------------|-----------------------------------------------------------------------------------|
| $v$; $Av$                                                | Vector; linear operator applied to a vector            | The space, basis, and compatible matrix dimensions must be declared               |
| $A^{T}$; $A^{\dagger}$                                   | Transpose; conjugate transpose                         | They coincide for real matrices, not for every complex matrix                     |
| $\overline z$                                            | Complex conjugate of $z$                               | Conjugation changes $i$ to $-i$                                                   |
| $\langle u,v\rangle$; $\lVert v\rVert$                   | Inner product; its induced norm                        | This book’s complex convention conjugates the first input                         |
| $\operatorname{span}\{v_{1},\ldots,v_{k}\}$; $M^{\perp}$ | Linear span; orthogonal complement of a subspace       | Orthogonal complement is not set complement                                       |
| $V\oplus W$                                              | Direct sum of vector spaces or subspaces               | The direct-sum declaration must supply its structural conditions                  |
| $x\oplus y$ on bits                                      | XOR, or addition in $\mathbb{F}_{2}$                   | Its use is distinct from direct sum; ordinary integer addition also retains carry |
| $V\otimes W$; $A\otimes I$                               | Tensor product; operator acting on the declared factor | Factor order and the identity’s carrier matter                                    |

For complex column vectors, the convention is

$$
\langle u,v\rangle=\sum_j\overline{u_j}v_j,
\qquad \|v\|^2=\langle v,v\rangle.
$$

The first input is conjugate-linear and the second linear. For $v=(1,i)$, the squared norm is 2. Omitting conjugation would give $1+i^{2}=0$, which is not that vector’s squared norm.

Scalar multiplication, matrix multiplication, dot product, tensor product, and composition have different input types. A product sign does not make them interchangeable. Likewise, $\mathbb{F}_{2}$ arithmetic is not ordinary integer arithmetic or complex amplitude arithmetic.

See Chapters 28, 62, and 66–68.

<a name="section-b-5"></a>

## B.5 States, observations, and derivatives

| Notation                                                      | Meaning                                                                             | What must accompany it                                                             |
|---------------------------------------------------------------|-------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| $x_{n}$; $x(t)$                                               | Discrete state sequence; continuous-time trajectory                                 | State carrier, initial data, and time convention                                   |
| $x_{n+1}=F(x_{n},u_{n})$                                      | Discrete controlled update                                                          | The admissible state/action pairs and next-state domain                            |
| $\dot{x}=f(x,u,t)$                                            | Differential state equation                                                         | Regularity, existence conditions, and admissible controls appropriate to the claim |
| $\Phi_{t}$                                                    | Evolution map over duration $t$                                                     | Its declared state and time domains                                                |
| $y=h(x)$                                                      | Observation or report of state $x$                                                  | Its output carrier and information retained or lost                                |
| $\Delta q$                                                    | A specified finite change                                                           | State whether it means next minus current, a perturbation, or another difference   |
| $\partial_{t}f$; $\dot{f}$                                    | Partial time derivative; time derivative along the declared time-dependent argument | These need not describe the same variation                                         |
| $\nabla f$; $\nabla\cdot \mathbf u$; $\nabla\times \mathbf u$ | Gradient; divergence; three-dimensional curl in the stated spatial setting          | Coordinates, differentiability, and the relevant metric/orientation                |

A dot normally denotes differentiation with respect to the declared time, and a double dot the second derivative. Subscripts can indicate time, coordinates, components, or parameters; their role must be read locally.

For a scalar field carried along a trajectory with velocity $\mathbf u$,

$$
\frac{Df}{Dt}=\frac{\partial f}{\partial t}+\mathbf u\cdot\nabla f.
$$

This is the material derivative used in the fluid chapters. A steady field can have a nonzero material derivative because motion samples spatial variation. Applying the identity componentwise gives the corresponding derivative of a vector field.

For total maps $F:X\to X, h:X\to Y$, and $T:Y\to Y$, the equality $h\circ F=T\circ h$ states that the report has the declared exact one-step update. It does not assert that $h$ is injective or that the report reconstructs the fine state.

See Chapters 20, 42–46, 50–53, 79, and 118.

<a name="section-b-6"></a>

## B.6 Grades, probabilities, and amplitudes

| Object                        | Type and constraint                                      | Interpretation retained                                                       |
|-------------------------------|----------------------------------------------------------|-------------------------------------------------------------------------------|
| Membership grade $\mu_{A}(x)$ | A value in $[0,1]$ under a specified membership function | Its degree interpretation and combining operations                            |
| Probability $\Pr(E)$          | A probability measure applied to an event                | The event space, distribution, and conditioning information                   |
| Amplitude $c_{j}$             | A complex coefficient in a specified basis               | Phase and normalization, before conversion to a model’s outcome probabilities |

A membership function need not sum to one over its carrier. Probabilities for a complete finite partition do sum to one. Complex amplitudes need not be nonnegative or real.

For a normalized state $\psi$ in the specified finite quantum model and an orthonormal measurement basis $\{e_{j}\}$,

$$
c_j=\langle e_j,\psi\rangle,\qquad
\sum_j|c_j|^2=1,\qquad p_j=|c_j|^2.
$$

The probability assignment is the model’s measurement rule. It is not an identification of amplitudes with grades or probabilities. Relative phases can matter even when the individual squared magnitudes agree.

The label $\lvert0\rangle$ denotes a nonzero unit basis vector in the qubit convention. The zero vector $0_H$, scalar zero 0, and empty set $\varnothing$ are different objects. A zero vector cannot serve as a normalized pure-state representative. Multiplication of a nonzero representative by a global phase leaves its ray unchanged in this model.

$\Pr(E\mid F)$ requires a declared conditioning event and, in the elementary ratio definition, $\Pr(F)>0$. An unknown probability is not automatically $1/2$. Shannon entropy uses $\log_{2}$ when measured in bits; elsewhere $\log$ is the natural logarithm, as in the logarithmic coordinates of Chapters 18 and 27.

See Chapters 34, 43, and 64–68.

<a name="section-b-7"></a>

## B.7 Physical quantities, units, and references

Distinguish a quantity from its numerical value in a selected unit. The equality $2\,\mathrm{m}=200\,\mathrm{cm}$ describes one length. Its numerical representation changes with the unit.

The following are conventions of the constant-property fluid models, not global meanings for the letters:

| Symbol         | Quantity            | SI unit       |
|----------------|---------------------|---------------|
| $\mathbf u$    | Velocity field      | m/s           |
| $\rho$         | Mass density        | kg/m³         |
| $\mu$          | Dynamic viscosity   | Pa·s=kg/(m·s) |
| $\nu=\mu/\rho$ | Kinematic viscosity | m²/s          |

Physical dimension and vector-space dimension also need their respective interpretations. A velocity has dimension length divided by time. Multiplying it by a time gives a length; adding a length directly to a time has no common quantity interpretation here.

Before a real logarithm of a positive physical quantity $Q$ is used, choose a positive reference $Q_{0}$ of the same kind:

$$
x=Q/Q_0>0,\qquad y=\log(Q/Q_0).
$$

Expressing $Q$ and $Q_{0}$ in another common unit preserves their ratio. Changing the reference quantity changes the logarithmic coordinate. An origin, orientation, basis, or reference scale likewise belongs to its representation; changing one requires the corresponding formulas to be transported consistently.

Dimensional agreement is necessary for an ordinary quantity equation but does not establish that the equation models the process correctly.

See Chapters 18, 27, 74, 79, and 93.

<a name="section-b-8"></a>

## B.8 Local symbol reuse and source conventions

| Symbol         | Examples of local roles                                                                                                                | Reading rule                                                                |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| $X$            | A state carrier; a random variable; a parcel coordinate                                                                                | Read the declared type before applying an operation                         |
| $A$, $B$       | Subsets; matrices; operators                                                                                                           | Set operations and operator products are not interchangeable                |
| $H$            | Hexagram carrier; entropy; a locally declared space or Hamiltonian                                                                     | The surrounding domain and formula determine the object                     |
| $R$            | Relation; line reversal; resource bound; support half-width ($r$ in Chapters 101 and 107); with a subscript, the reciprocal map $R_K$  | A shared letter supplies no shared mathematical role                        |
| $T$            | Update map; time horizon; bit rotation; grade conjunction                                                                              | Restore its signature and parameter convention                              |
| $\mu$          | Membership function; viscosity; a model parameter                                                                                      | A shared numerical symbol does not identify the quantities                  |
| $\rho$         | Mass density; a quantum density operator; reciprocal map in [Appendix A](appendix-a.md)                                                | Retain type, units, and domain                                              |
| $P$            | Predicate; projector                                                                                                                   | A truth-valued expression and a linear operator require different arguments |
| $C$            | Coverage flag; six-bit complement map                                                                                                  | A truth value and an operation on words are different objects               |
| $\mathrm{Cov}$ | Coverage flag in [Section 40.5](chapter-40.md#section-40-5), where $C$ names the complement; covariance in [Chapter 85](chapter-85.md) | A truth value and a statistic of two variables are different objects        |

A source may use another symbol, composition order, or inner-product convention. Record the translation explicitly. Renaming must preserve types, units, parameter constraints, and the original statement’s scope. A changed convention can require changed conjugations or operation order, not merely replacement of a letter.

A paired expression has no automatic universal operator behind it. “Converse,” “inverse,” “complement,” “reversal,” and “counteraction” retain the definitions and input types given in the relevant entry.

<a name="section-b-9"></a>

## B.9 Claim status and readable formal expression

The status key from [Chapter 20](chapter-20.md) is:

| Label | Contribution              | Retained grounds or obligation                            |
|-------|---------------------------|-----------------------------------------------------------|
| DEF   | Definition                | Meaning, declaration, and domain                          |
| ASM   | Assumption                | Premise and the context retaining it                      |
| RES   | Proved conditional result | Statement, hypotheses, and argument                       |
| CHK   | Finite check              | Checked class, coverage, procedure, and arithmetic        |
| APP   | Approximation             | Quantity, regime, and error statement or asymptotic order |
| INT   | Interpretation            | The proposed representation-to-subject correspondence     |
| OBS   | Observation record        | Object, procedure, conditions, and outcome                |
| EMP   | Empirical claim           | Intended subject and supporting evidence                  |
| CONJ  | Open conjecture           | Definite claim still requiring establishment              |
| COM   | Adopted commitment        | The value or practical commitment and its reasons         |

Labels can be combined when each is justified. A complete correct finite examination can establish a finite theorem and receive CHK and RES. A conjecture’s label does not supply evidence, and an explicit interpretation can remain untested.

When expressions are copied or typeset, preserve the distinctions carried by subscripts, superscripts, overbars, daggers, brackets, and units. Check $f^{-1}$ against $f^{n}$, set complement against orthogonal complement, and $\subseteq$ against $\subsetneq$. Keep the carrier and excluded cases close to a compressed formula.

These tables provide a reference for reading the book’s conventions. The relevant local declaration governs an ambiguous symbol. [Appendix C](appendix-c.md) supplies prerequisite explanations and small examples for readers who need more than a notation reminder.\[B1\]

SOURCE NOTE

\[B1\] This reference follows this book’s declarations and conventions, especially Chapters 10–11, 16, 18, 20–22, 27–28, 43, 62–68, and 79, together with [Appendix A](appendix-a.md). Selected current passages were checked for partial domains, complex conjugation, units and logarithmic references, quantum probability notation, and the actual status key. Set-image and inverse-image notation is explicitly distinguished here. No empirical conclusion follows merely from a well-formed expression, a type declaration, or a status label.
