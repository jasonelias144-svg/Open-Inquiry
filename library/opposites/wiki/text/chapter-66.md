[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 468](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=468) · [Previous](chapter-65.md) · [Next](chapter-67.md)

# CHAPTER 66 Hilbert Spaces: Orthogonality and Superposition

<a name="section-66-1"></a>

## 66.1 A Complete Inner-Product Space

**[Definition 66.1.1](chapter-66.md#section-66-1).** We now change the mathematical carrier. A complex Hilbert space is a complex vector space with an inner product, complete in the norm that the inner product determines. Completeness means that every norm-Cauchy sequence converges within the space. In this chapter use $H=\mathbb{C}^{n}$ for a fixed positive integer $n$; finite-dimensional inner-product spaces already have this completeness property.

Vectors are columns. Adopt the convention that the inner product is conjugate-linear in its first input and linear in its second:

$$
\langle u,v\rangle=\sum_{j=0}^{n-1}\overline{u_j}v_j,
\qquad
\|v\|^2=\langle v,v\rangle.
$$

Thus $\langle v,u\rangle$ is the complex conjugate of $\langle u,v\rangle$, and $\langle v,v\rangle$ is nonnegative, vanishing only at the zero vector. For scalars $a,b$, the second input obeys $\langle u,av+bw\rangle=a\langle u,v\rangle+b\langle u,w\rangle$.

Complex conjugation is essential. For $v=(1,i)/\sqrt{2}$, the norm squared is 1. Omitting conjugation would give $(1+i^{2})/2=0$ for that nonzero vector. A plain bilinear dot product therefore cannot replace this inner product.

The geometry is a mathematical structure. Interpreting it as a model of quantum preparations and measurements requires additional rules.

<a name="section-66-2"></a>

## 66.2 Coordinates, Basis Vectors, and Bra-Ket Notation

An orthonormal basis $e_{0},\ldots,e_{n-1}$ satisfies $\langle e_{j},e_{k}\rangle=\delta_{jk}$. Every vector has the unique expansion

$$
v=\sum_j c_je_j,\qquad
c_j=\langle e_j,v\rangle,\qquad
\|v\|^2=\sum_j|c_j|^2.
$$

The coefficients are coordinates relative to that basis. They do not determine a basis-independent object until the basis is identified.

Dirac notation writes a vector as $\lvert v\rangle$ and its conjugate transpose as $\langle v\rvert$. Then $\langle u\vert v\rangle$ is the inner product, while $\lvert u\rangle\langle v\rvert$ is the linear operator sending $w$ to $u\langle v,w\rangle$. The dagger symbol denotes conjugate transpose.

For a qubit, choose

$$
|0\rangle=\begin{pmatrix}1\\0\end{pmatrix},
\qquad
|1\rangle=\begin{pmatrix}0\\1\end{pmatrix}.
$$

The label $\lvert0\rangle$ denotes a nonzero basis vector of norm 1. It is not the zero vector, written here as $0_H$. The latter cannot be normalized.

<a name="section-66-3"></a>

## 66.3 A Pure State Is a Ray

**[Definition 66.3.1](chapter-66.md#section-66-3).** In the finite quantum model used here, a pure state is represented by a nonzero vector up to multiplication by a nonzero complex scalar. This equivalence determines a ray, identifiable with the vector’s one-dimensional span. A normalized representative $\psi$ has $\langle\psi,\psi\rangle=1$; other normalized representatives of that same ray are $e^{i\gamma}\psi$.\[31\]

In particular, $\psi$ and $-\psi$ represent the same pure state. Vector additive inversion does not produce an orthogonal state. The span contains the zero vector as a mathematical element, but that zero vector is not a pure-state representative.

Two different changes must be separated. Multiplying every coefficient by one common phase leaves the ray unchanged. Changing a relative phase between components can change the ray. Changing the basis alters coordinate descriptions without, by itself, changing the represented vector.

The quantum interpretation of a ray also differs from interpreting its span as a yes-or-no proposition. The same one-dimensional geometry can enter these two roles, with different questions attached.

<a name="section-66-4"></a>

## 66.4 Orthogonality and Exhaustive Alternatives

Vectors $u,v$ are orthogonal when $\langle u,v\rangle=0$. For a subspace $M$, its orthogonal complement is

$$
M^\perp=\{v:\langle m,v\rangle=0
\text{ for every }m\in M\}.
$$

In finite dimension, $H=M\oplus M^{\perp}$ and $\dim(M^{\perp})=n-\dim(M)$. Orthogonality supplies a particular complement through the inner product.

Distinctness is weaker. The vectors $\lvert0\rangle$ and $\lvert+\rangle=(\lvert0\rangle+\lvert1\rangle)/\sqrt{2}$ are linearly independent, but their inner product is 1/√2. Their lines intersect only at $0_H$ without being orthogonal.

Exhaustion is another condition. In $\mathbb{C}^{3}$, the orthogonal lines spanned by $e_{0}$ and $e_{1}$ leave the $e_{2}$ direction outside their span. The orthogonal complement of the first line is the whole plane spanned by $e_{1},e_{2}$. Only in $\mathbb{C}^{2}$ does a line’s orthogonal complement again supply a single line.

For nonzero $u,v$, the normalized overlap $s=|\langle u,v\rangle|/(\|u\|\,\|v\|)$ lies in $[0,1]$ by the bound below. Calling a pair approximately orthogonal can mean $s<\varepsilon$ for a declared $0<\varepsilon\leq1$. This condition is unchanged by nonzero rescaling. A small unnormalized inner product alone can instead result from shrinking the vectors.

Consequently, a vector’s negative, an orthogonal vector, and a complete orthogonal complement are different constructions.

<a name="section-66-5"></a>

## 66.5 Projection and the Born Rule

**[Definition 66.5.1](chapter-66.md#section-66-5).** Choose an orthonormal basis $u_{1},\ldots,u_{r}$ of $M$. Its orthogonal projector is

$$
P_M=\sum_{a=1}^{r}|u_a\rangle\langle u_a|,
\qquad
P_Mv=\sum_{a=1}^{r}u_a\langle u_a,v\rangle.
$$

**[Result 66.5.2](chapter-66.md#section-66-5).** It satisfies $P_{M}^{2}=P_{M}$ and $P_{M}^{\dagger}=P_{M}$. Every $v$ decomposes into orthogonal terms $P_{M}v$ and $(I-P_{M})v$, so their squared norms sum to $\|v\|^{2}$. Projection onto the span of a nonzero $u$ consequently gives the Cauchy–Schwarz bound:

$$
|\langle u,v\rangle|^2\le\|u\|^2\|v\|^2.
$$

The zero-input cases satisfy the same inequality directly.

For a normalized pure state $\psi$, the projective measurement rule assigns

$$
p_\psi(M)=\langle\psi|P_M|\psi\rangle
=\|P_M\psi\|^2.
$$

This is an interpretation rule of the quantum model, not a consequence of vector geometry alone. The orthogonal decomposition shows that it lies in $[0,1]$, with complementary probability $1-p$ for $M^{\perp}$. The zero subspace has probability 0; $H$ has probability 1. A complete family of mutually orthogonal outcome subspaces has probabilities summing to 1.

For the specified ideal selective projection rule, an observed $M$ outcome with $p>0$ leaves the normalized vector $P_{M}\psi/\sqrt{p}$. If $p=0$, that conditional formula is undefined; the rule assigns no such outcome for this preparation.

For a one-dimensional $M$ spanned by a unit $\varphi$, the probability reduces to $|\langle\varphi,\psi\rangle|^{2}$. The restriction matters. In $\mathbb{C}^{3}$, take $M=\operatorname{span}(e_{0},e_{1})$ and $\psi=(e_{0}+e_{1})/\sqrt{2}$. Then $p(M)=1$, while the overlap with the single unit vector $e_{0}$ gives only $1/2$.

<a name="section-66-6"></a>

## 66.6 Superposition Includes Normalization

Concepts · [Superposition](appendix-i.md#term-superposition)

A linear combination $w=au+bv$ is a vector. It represents a pure state only when $w\ne0_H$, after normalization if needed. Its squared norm is

$$
\|au+bv\|^2
=|a|^2\|u\|^2+|b|^2\|v\|^2
+2\operatorname{Re}\!\left(\overline a b\langle u,v\rangle\right).
$$

For orthonormal $u,v$, the cross term vanishes and unit normalization requires $|a|^{2}+|b|^{2}=1$. For nonorthogonal inputs, the same coefficient condition need not normalize their combination. Some combinations even cancel to zero.

In an orthonormal measurement basis, coefficients are probability amplitudes: their squared magnitudes give the corresponding outcome probabilities. The amplitudes themselves can be negative or complex. Their addition must occur before taking squared magnitudes when coherent contributions reach the same outcome.

A superposition is also basis-relative as a description. The state $\lvert+\rangle$ is a superposition of $\lvert0\rangle$ and $\lvert1\rangle$, while being a single basis state in a basis containing $\lvert+\rangle$.

<a name="section-66-7"></a>

## 66.7 A Phase-Sensitive Qubit

The pair

$$
|+\rangle=\frac{|0\rangle+|1\rangle}{\sqrt2},
\qquad
|-\rangle=\frac{|0\rangle-|1\rangle}{\sqrt2}
$$

is orthonormal. Both states give probabilities $1/2,1/2$ in the computational basis, but the test for $\operatorname{span}\lvert+\rangle$ distinguishes them: its probabilities are 1 and 0.

The continuous family

$$
|\psi_\varphi\rangle
=\frac{|0\rangle+e^{i\varphi}|1\rangle}{\sqrt2}
$$

keeps those computational probabilities fixed. In the plus/minus basis,

$$
p_\varphi(+)=\frac{|1+e^{i\varphi}|^2}{4}
=\frac{1+\cos\varphi}{2},
\qquad
p_\varphi(-)=\frac{1-\cos\varphi}{2}.
$$

The cross term carries the phase dependence. At $\varphi=0$ the plus outcome is certain; at $\varphi=\pi$ it is impossible; at $\varphi=\pi/2$ both outcomes have probability 1/2.

These are probabilities for sharp tests under a fully specified pure state. An intermediate probability here does not express partial membership in a vague category.

<a name="section-66-8"></a>

## 66.8 Changing Coordinates and Transforming States

The same vector $\lvert0\rangle$ has coordinates $(1,0)$ in the computational basis and $(1/\sqrt2,1/\sqrt2)$ in the ordered plus/minus basis. This is a change of representation.

A unitary $U$ satisfies $U^{\dagger}U=I$ and preserves inner products. Applying $U$ to a vector generally changes its ray. If both a state and a test are transformed consistently, their Born probability is unchanged.

The Hadamard matrix provides a concrete example:

$$
H_d=\frac1{\sqrt2}
\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad H_d^\dagger H_d=H_d^2=I.
$$

As an active operation, it sends $\lvert0\rangle$ to $\lvert+\rangle$, $\lvert1\rangle$ to $\lvert-\rangle$, and conversely. Its appearance in coordinate conversion does not identify a passive basis description with an actively changed preparation.

This also exposes information loss. Encoding a state only by its two computational probabilities identifies $\lvert+\rangle$ and $\lvert-\rangle$. After $H_{d}$, their computational probabilities become $(1,0)$ and $(0,1)$. No deterministic update of the original retained probability pair can predict both successors. Phase information was unnecessary for the first test but necessary for that subsequent transformation and test.

<!-- FIGURE_INSERT_BEGIN 35 -->

<a name="figure-35"></a>

### Figure 35. The same coordinates can describe a different change

<img src="../images/plate-35.svg" alt="Figure 35. The same coordinates can describe a different change. The full reading and scope follow this plate.">

A coordinate conversion describes one unchanged state in a new basis. An active unitary can produce the same numerical column in the old basis, but now describes a different state. $$ |0\rangle=\begin{pmatrix}1\\0\end{pmatrix}_{Z} =\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}_{X}, \qquad H_d|0\rangle=|+\rangle=\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}_{Z}, \quad H_d=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}. $$

**Reading the figure.** The left route changes labels used to describe $|0\rangle$, leaving its computational-zero test certain. The right route keeps the computational test fixed but actively applies $H_d$, reducing that test probability to $1/2$.

**Scope.** [Chapter 66.8](chapter-66.md#section-66-8): $Z$ denotes the computational basis and $X$ the ordered $|+\rangle,|-\rangle$ basis. The passive coordinate conversion and active unitary use the same matrix for this chosen convention, but their physical meanings differ.

\[Drawing: see [Figure 35](chapter-66.md#figure-35) in the PDF.\]

<!-- FIGURE_INSERT_END 35 -->

<a name="section-66-9"></a>

## 66.9 Superposition and Statistical Mixture

Concepts · [Mixture](appendix-i.md#term-mixture) · [Superposition](appendix-i.md#term-superposition)

A finite-dimensional density operator $\rho$ satisfies $\rho=\rho^{\dagger}$, $\langle v|\rho|v\rangle\geq0$ for every $v$, and $\operatorname{tr}\rho=1$. A normalized pure state gives $\rho=|\psi\rangle\langle\psi|$. A probabilistic ensemble gives

$$
\rho=\sum_k p_k|\psi_k\rangle\langle\psi_k|,
\qquad p_k\ge0,\quad\sum_kp_k=1.
$$

The vectors $\psi_{k}$ are normalized. Outcome probabilities are $\operatorname{tr}(\rho P)$. The mixture combines operators with probabilities, rather than adding their amplitude vectors.

For the plus state and an equal mixture of the two computational basis states,

$$
\rho_+=\frac12
\begin{pmatrix}1&1\\1&1\end{pmatrix},
\qquad
\rho_{\mathrm{mix}}=\frac12
\begin{pmatrix}1&0\\0&1\end{pmatrix}.
$$

Both give equal computational probabilities. Their plus-test probabilities differ:

| Preparation                 | $p(0)$ | $p(1)$ | $p(+)$ | $\operatorname{tr}(\rho^{2})$ |
|-----------------------------|--------|--------|--------|-------------------------------|
| Plus pure state             | 1/2    | 1/2    | 1      | 1                             |
| Minus pure state            | 1/2    | 1/2    | 0      | 1                             |
| Equal computational mixture | 1/2    | 1/2    | 1/2    | 1/2                           |

The off-diagonal terms in this basis retain the distinction relevant to the plus/minus test. Coherence described this way depends on the basis; purity does not. A density operator is pure exactly when it has rank one, equivalently $\rho^{2}=\rho$.

An ensemble description is not unique: equally mixing $\lvert+\rangle$ and $\lvert-\rangle$ also gives $I/2$. Nor must every mixed subsystem state describe ignorance about one pre-existing local pure state. The joint-state chapter will show how a mixed local description arises within a specified pure joint preparation.

<!-- FIGURE_INSERT_BEGIN 36 -->

<a name="figure-36"></a>

### Figure 36. Identical outcome counts can conceal different states

<img src="../images/plate-36.svg" alt="Figure 36. Identical outcome counts can conceal different states. The full reading and scope follow this plate.">

The computational test yields the same balanced probabilities for three preparations. A complementary test and a basis-independent purity calculation expose the distinctions that the first test omits. $$ \rho_{+}=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\quad \rho_{-}=\tfrac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\quad \rho_{\mathrm{mix}}=\tfrac12\begin{pmatrix}1&0\\0&1\end{pmatrix}. $$

**Reading the figure.** All three rows have $p_Z(0)=1/2$. In the $X$ basis, the plus-outcome probabilities are $1$, $0$, and $1/2$; the purities are $1$, $1$, and $1/2$. The same visible balance therefore supports different underlying descriptions.

**Scope.** [Chapter 66.9](chapter-66.md#section-66-9): ideal single-qubit states and projective measurements. A mixture combines density operators probabilistically; it is not an amplitude superposition. $\operatorname{tr}(\rho^2)$ is a mathematical purity diagnostic, not an additional single-shot measurement probability.

\[Drawing: see [Figure 36](chapter-66.md#figure-36) in the PDF.\]

<!-- FIGURE_INSERT_END 36 -->

<a name="section-66-10"></a>

## 66.10 Tensor Products Introduce a Joint Carrier

For $H_{A} = \mathbb{C}^m$ and $H_{B} = \mathbb{C}^n$, the composite model uses $H_{A}\otimes H_{B}$, of dimension $mn$. Its basis vectors are $|i\rangle_A\otimes|j\rangle_B$. On product vectors the inner product obeys

$$
\langle a\otimes b,c\otimes d\rangle
=\langle a,c\rangle\langle b,d\rangle,
$$

and extends conjugate-linearly and linearly to all vectors. In particular, $\|a\otimes b\|=\|a\|\|b\|$.

For two qubits choose the order $|00\rangle,|01\rangle,|10\rangle,|11\rangle$, where $|ij\rangle$ abbreviates $|i\rangle_A\otimes|j\rangle_B$. A product with local amplitudes $a_{0},a_{1}$ and $b_{0},b_{1}$ has joint coordinates

$$
(a_0b_0,\ a_0b_1,\ a_1b_0,\ a_1b_1).
$$

A general joint vector has four amplitudes without a required factorization. Superposition alone does not settle this question: $\lvert+\rangle\otimes\lvert0\rangle=(\lvert00\rangle+\lvert10\rangle)/\sqrt{2}$ is still a product.

By contrast,

$$
|\Phi^+\rangle
=\frac{|00\rangle+|11\rangle}{\sqrt2}
$$

cannot be a product. Product coordinates must satisfy $c_{00}c_{11}=c_{01}c_{10}$. Here the two sides are 1/2 and 0. This is the first concrete indication of structure belonging to the joint preparation relative to a specified subsystem partition.

<a name="section-66-11"></a>

## 66.11 Local Operators Retain Their Declared Action

**[Definition 66.11.1](chapter-66.md#section-66-11).** For operators $A$ on $H_{A}$ and $B$ on $H_{B}$, define

$$
(A\otimes B)(u\otimes v)=Au\otimes Bv
$$

and extend linearly. Acting only on the first factor uses $A\otimes I$; acting only on the second uses $I\otimes B$.

The two qubit operators needed for the coming shared case are

$$
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
X=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

They are Hermitian. $Z$ has computational eigenvectors with eigenvalues +1,−1; $X$ has plus/minus eigenvectors with those eigenvalues. For the Bell vector above, both $Z\otimes Z$ and $X\otimes X$ return the vector unchanged.

Those eigenvalue statements concern joint observables. They do not make a general superposition a product or replace the density-operator comparison with a classical mixture. The later joint-state chapter will calculate what local descriptions and complementary joint tests reveal.

<a name="section-66-12"></a>

## 66.12 Geometry Prepares the Logical Question

We now have vectors, their coordinates, rays representing pure states, density operators, subspaces, projectors, tensor factors, and outcome probabilities. Some can share a matrix representation while occupying different roles.

[Chapter 67](chapter-67.md) examines sharp propositions as subspaces. Their intersection, linear span, and orthogonal complement supply operations that must be checked on those objects. Neither the probability interval $[0,1]$ nor the use of binary outcomes determines that logic by itself.

\[31\] John Preskill, Lecture Notes for Ph219/CS219, [Chapter 2](chapter-2.md), “Foundations I: States and Ensembles,” updated July 2015. Selected §2.1 state/ray, measurement, and composite-system axioms, and §2.3 density-operator and coherent-versus-ensemble discussion. The coordinate examples and displayed calculations are developed explicitly here. <https://www.preskill.caltech.edu/ph219/chap2_15.pdf>
