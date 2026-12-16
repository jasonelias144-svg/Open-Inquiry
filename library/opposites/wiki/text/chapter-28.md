[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 200](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=200) · [Previous](chapter-27.md) · [Next](chapter-29.md)

# CHAPTER 28 Linear Transformations, Orthogonality, and Inversion

Negating a vector, finding a perpendicular direction, and undoing a transformation answer different questions. Their formulas depend on the space in which they are formed. The same six-bit patterns studied earlier can also support vector operations, but those operations differ from ordinary real arithmetic.

Linear algebra makes these choices explicit. It supplies a language for independent variation, information loss, reversible maps, and geometric preservation. We begin with the scalars and operations that give each construction its meaning.

<a name="section-28-1"></a>

## 28.1 Vectors, Scalars, and Bases

A vector space $V$ over a field $F$ has vector addition and multiplication by scalars from $F$. Addition has a zero vector and additive inverses, is associative and commutative, and interacts with scalar multiplication through the distributive laws. Scalar multiplication also satisfies $(ab)v=a(bv)$ and $1v=v$.

The scalars matter. The examples use the real field $\mathbb{R}$, the complex field $\mathbb{C}$, and the binary field $\mathbb{F}_{2}=\{0,1\}$. In $\mathbb{F}_{2}$, addition and multiplication are modulo two, so $1+1=0$.

Vectors need not be spatial arrows. They can be coordinate lists, functions, or other objects supplied with these operations. A set of binary words becomes a vector space only after its addition and scalar multiplication have been specified.

**[Definition 28.1.1](chapter-28.md#section-28-1).** The span of vectors $v_{1},\ldots,v_{k}$ consists of their linear combinations. They are linearly independent when

$$
\alpha_1v_1+\cdots+\alpha_kv_k=0
\quad\Longrightarrow\quad
\alpha_1=\cdots=\alpha_k=0.
$$

**[Definition 28.1.2](chapter-28.md#section-28-1).** A basis is an independent spanning family. Every vector then has a unique coordinate expansion in that basis. The number of basis vectors is the dimension. Dependence and dimension are always relative to the chosen scalar field.

<a name="section-28-2"></a>

## 28.2 Linear and Affine Maps

**[Definition 28.2.1](chapter-28.md#section-28-2).** For vector spaces $V$ and $W$ over the same field $F$, a map $A:V\to W$ is linear when

$$
A(\alpha u+\beta v)=\alpha A(u)+\beta A(v)
$$

for all admitted vectors and scalars.

**[Result 28.2.2](chapter-28.md#section-28-2).** It follows that $A(0)=0$ and $A(-v)=-A(v)$. A linear map is determined by its values on a basis because it respects every coordinate expansion.

After choosing bases for finite-dimensional $V$ and $W$, represent vectors as columns. If dim $V=n$ and dim $W=m$, the map has an $m$-by-$n$ matrix $M$, with output coordinates $Mx$. The matrix depends on both bases; the represented map includes their correspondence.

An affine map has the form $x\mapsto Mx+b$. A nonzero translation $b$ makes it non-linear because zero is sent to $b$. The logarithmic expression $y\mapsto\log K-y$ from [Chapter 27](chapter-27.md) is affine over $\mathbb{R}$, and is linear precisely when $K=1$.

The earlier positive reciprocal map lives on a different carrier: the positive reals are not a real vector space under ordinary addition and scalar multiplication. Its logarithmic conjugate acquires a linear or affine description through the explicit coordinate change.

<a name="section-28-3"></a>

## 28.3 Kernels, Images, and Invertibility

**[Definition 28.3.1](chapter-28.md#section-28-3).** For a linear map $A:V\to W$, define

$$
\ker A=\{v\in V:A(v)=0\},
\qquad
\operatorname{im}A=\{A(v):v\in V\}.
$$

Both are subspaces of their respective carriers. The kernel describes changes that the map erases. Indeed,

$$
A(u)=A(v)
\quad\Longleftrightarrow\quad
u-v\in\ker A.
$$

**[Result 28.3.2](chapter-28.md#section-28-3).** Consequently, $A$ is injective exactly when its kernel is $\{0\}$. It is surjective exactly when its image is $W$. It has a two-sided inverse exactly when both conditions hold, as in [Chapter 21](chapter-21.md).

**[Result 28.3.3](chapter-28.md#section-28-3).** The inverse of a bijective linear map is linear. To see this, write $w_{1}=A(v_{1})$ and $w_{2}=A(v_{2})$. Linearity gives $A(\alpha v_{1}+\beta v_{2})=\alpha w_{1}+\beta w_{2}$; applying the inverse proves the required linearity equation.

**[Result 28.3.4](chapter-28.md#section-28-3).** For finite-dimensional $V$, the rank-nullity identity is

$$
\dim V=\dim\ker A+\dim\operatorname{im}A.
$$

One proof extends a basis of the kernel to a basis of $V$. The images of the added vectors span the image and are independent: any relation among those images would put a combination of the added vectors in the kernel, contradicting independence of the full basis.

**[Result 28.3.5](chapter-28.md#section-28-3).** Thus, for finite-dimensional $V$ and $W$ of equal dimension, injectivity and surjectivity are equivalent. A nonzero kernel signals lost distinctions. The finite, equal-dimension assumptions belong with this shortcut.

<a name="section-28-4"></a>

## 28.4 A Matrix Whose Inverse Depends on the Field

Over $\mathbb{R}$, consider

$$
M=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad
M\binom{x}{y}=\binom{x+y}{x-y},
\qquad
M^2=2I.
$$

Its inverse is $M/2$. From sum and difference, the inputs are recovered by $x=(s+d)/2$ and $y=(s-d)/2$. Matrix inversion here undoes the whole map; it does not take reciprocals of individual entries.

Now interpret the entries and operations in $\mathbb F_2$. Since $-1=1$ and $2=0$, the matrix becomes

$$
M_2=\begin{pmatrix}1&1\\1&1\end{pmatrix},
\qquad
M_2\binom{x}{y}=\binom{x+y}{x+y}.
$$

It has kernel $\{(0,0),(1,1)\}$ and image $\{(0,0),(1,1)\}$. The distinct inputs $(0,0)$ and $(1,1)$ both produce $(0,0)$; $(1,0)$ and $(0,1)$ both produce $(1,1)$. It is not invertible.

The real recovery formula cannot be transported by copying its symbols: division by two is unavailable in $\mathbb F_2$. A formula includes its arithmetic.

Field dependence also appears without changing a displayed vector. In $\mathbb{C}$ viewed as a vector space over $\mathbb{R}$, the vectors 1 and $i$ are independent. Viewed over $\mathbb{C}$, they are dependent because $i=i\cdot1$. The real dimension is two; the complex dimension is one.

<!-- FIGURE_INSERT_BEGIN 4 -->

<a name="figure-4"></a>

### Figure 4. The same matrix can lose its inverse

<img src="../images/plate-4.svg" alt="Figure 4. The same matrix can lose its inverse. The full reading and scope follow this plate.">

The expression of a transformation is not complete until its scalar arithmetic is declared. Consider the same written matrix in two fields: $$ M=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad M\binom{x}{y}=\binom{x+y}{x-y}. $$

**Reading the figure.** Over the reals, the image of each basis vector is distinct and the map is invertible. Over the binary field, the two inputs have the same image. Restoring an input from the output is no longer possible for all inputs.

**Scope.** These are two distinct linear maps defined by the stated scalar fields. The diagrams sample basis inputs; invertibility and singularity follow from the displayed determinants, not from the sample alone.

\[Drawing: see [Figure 4](chapter-28.md#figure-4) in the PDF.\]

<!-- FIGURE_INSERT_END 4 -->

<a name="section-28-5"></a>

## 28.5 Real and Complex Inner Products

Concepts · [Orthogonal](appendix-i.md#term-orthogonal)

**[Definition 28.5.1](chapter-28.md#section-28-5).** A vector space alone does not define lengths or perpendicularity. For those questions, add an inner product. The standard products on real and complex coordinate spaces are

$$
\begin{aligned}
\langle u,v\rangle_{\mathbb R^n}&=\sum_j u_jv_j,\\
\langle u,v\rangle_{\mathbb C^n}&=\sum_j\overline{u_j}v_j.
\end{aligned}
$$

We use the convention that the complex product is linear in its second argument and conjugate-linear in its first. It is conjugate-symmetric, and $\langle v,v\rangle$ is real and positive for every nonzero $v$. The induced norm is $\|v\|=\sqrt{\langle v,v\rangle}$.

**[Definition 28.5.2](chapter-28.md#section-28-5).** Two vectors are orthogonal when $\langle u,v\rangle=0$. The zero vector is orthogonal to every vector, so an assertion about independent directions must separately require nonzero vectors.

For an approximate comparison of nonzero directions, a useful scale-independent quantity is $|\langle u,v\rangle|/(\|u\|\,\|v\|)$. A tolerance on the raw inner product alone changes when a vector is rescaled. The normalization and tolerance therefore belong with any approximate-orthogonality claim.

<a name="section-28-6"></a>

## 28.6 Opposed, Orthogonal, and Independent

Concepts · [Independence](appendix-i.md#term-independence) · [Orthogonal](appendix-i.md#term-orthogonal)

In $\mathbb{R}^{2}$ with the standard inner product, take $e_{1}=(1,0)$ and $e_{2}=(0,1)$.

| Pair                      | Relationship                                 |
|---------------------------|----------------------------------------------|
| $e_{1}$ and $-e_{1}$      | Exact additive opposites; linearly dependent |
| $e_{1}$ and $e_{2}$       | Orthogonal and linearly independent          |
| $e_{1}$ and $e_{1}+e_{2}$ | Linearly independent; not orthogonal         |

For any nonzero real or complex vector $u$,

$$
\langle u,-u\rangle=-\|u\|^2\neq0.
$$

Exact additive opposition therefore does not give orthogonality in these spaces.

**[Result 28.6.1](chapter-28.md#section-28-6).** Nonzero orthogonal vectors are independent: taking inner products with $u$ and $v$ in a relation $\alpha u+\beta v=0$ forces $\alpha=\beta=0$. Independence alone does not force a zero inner product, as the third table row shows.

These distinctions support different questions about a configuration. Opposed directions occupy the same real line with reversed orientation. Independent directions permit separate linear variation. Orthogonality adds a geometric condition that removes the corresponding cross term from the squared norm of a sum.

<!-- FIGURE_INSERT_BEGIN 5 -->

<a name="figure-5"></a>

### Figure 5. Opposition, orthogonality, independence

<img src="../images/plate-5.svg" alt="Figure 5. Opposition, orthogonality, independence. The full reading and scope follow this plate.">

A shared coordinate plane can show three relations without changing the reference vectors. Write $e_1=(1,0)$ and $e_2=(0,1)$ in $\mathbb R^2$ with the standard inner product.

**Reading the figure.** In the first panel, two arrows occupy the same line with opposite orientations, so they are dependent. The second panel shows independent perpendicular directions. The third retains independence without perpendicularity: a diagonal can be independent of a horizontal vector even when their inner product is nonzero.

**Scope.** The claims use nonzero vectors in Euclidean $\mathbb R^2$ with its stated inner product. Changing the scalar field or geometry can change the classification. A vector opposite is not the same as a quantum-state orthocomplement.

\[Drawing: see [Figure 5](chapter-28.md#figure-5) in the PDF.\]

<!-- FIGURE_INSERT_END 5 -->

<a name="section-28-7"></a>

## 28.7 A Complex Two-Dimensional Example

For the space $\mathbb{C}^{2}$ used in EX11, define

$$
e_0=\binom{1}{0},
\qquad e_1=\binom{0}{1},
\qquad
e_+=\frac{e_0+e_1}{\sqrt2},
\qquad
e_-=\frac{e_0-e_1}{\sqrt2}.
$$

Each displayed vector has norm one. The pairs $e_{0},e_{1}$ and $e_{+},e_{-}$ are orthonormal bases: each pair has zero inner product. But $\langle e_{0},e_{+}\rangle=1/\sqrt{2}$, so choosing vectors from different bases need not retain orthogonality.

The normalized matrix $H=M/\sqrt{2}$ changes between these two bases and satisfies $H^{2}=I$ and $H^{\dagger}H=I$, where $\dagger$ denotes conjugate transpose. This is a real matrix acting linearly on a complex space. Its coefficients and normalization remain ordinary real or complex numbers.

Complex conjugation is essential to the product. For $w=(1,i)$, the expression $1^{2}+i^{2}$ vanishes, but the Hermitian squared norm is $|1|^{2}+|i|^{2}=2$. Omitting conjugation would falsely assign zero squared length to a nonzero vector.

The scalar field also changes a direction comparison. In $\mathbb{C}$ viewed over $\mathbb{R}$ with product $\operatorname{Re}(\bar{u}v)$, $1$ and $i$ are orthogonal. As vectors over $\mathbb{C}$ they are dependent and have complex inner product $i$, which is nonzero.

These are mathematical constructions. If a later state representation uses complex rays, every nonzero scalar multiple of a vector belongs to the same ray. In that representation, $\psi$ and $-\psi$ name the same ray. The interpretation of an additive opposite must retain the representation rule.

<a name="section-28-8"></a>

## 28.8 Geometry-Preserving Maps and Their Inverses

**[Definition 28.8.1](chapter-28.md#section-28-8).** A real square matrix $Q$ is orthogonal when $Q^{T}Q=I$. A complex square matrix $U$ is unitary when $U^{\dagger}U=I$. Their inverses are $Q^{T}$ and $U^{\dagger}$, respectively, and

$$
\langle Uu,Uv\rangle
=u^\dagger U^\dagger Uv
=\langle u,v\rangle.
$$

The real statement follows by replacing conjugate transpose with transpose. Such maps preserve norms, distances, and orthogonality. The phrase “orthogonal map” describes preservation of the inner product; it does not mean that each input is sent to a perpendicular output. The identity map is an immediate example.

Nor must a geometry-preserving map undo itself. The real quarter-turn $Q(x,y)=(-y,x)$ has $Q^{2}=-I$ and $Q^{4}=I$. Its inverse is the opposite quarter-turn, distinct from $Q$.

An invertible map need not preserve the product. The shear $S(x,y)=(x+y,y)$ has inverse $S^{-1}(s,t)=(s-t,t)$, yet sends the orthogonal pair $e_{1},e_{2}$ to $(1,0),(1,1)$, whose inner product is one.

Conjugation $z\mapsto \bar{z}$ provides another typing control. It is a real-linear involution on $\mathbb{C}$, but is not complex-linear: conjugating $iz$ gives $-i \bar{z}$. Invertibility and involution do not determine linearity over every scalar field.

<a name="section-28-9"></a>

## 28.9 Projection, Orthogonal Complement, and Reflection

Concepts · [Projection](appendix-i.md#term-projection) · [Reflection](appendix-i.md#term-reflection)

In the finite-dimensional real or complex inner-product spaces considered here, a subspace $E$ has orthogonal complement

$$
E^\perp=\{w:\langle e,w\rangle=0\text{ for every }e\in E\}.
$$

**[Definition 28.9.1](chapter-28.md#section-28-9).** Choose an orthonormal basis $e_{1},\ldots,e_{k}$ of $E$. The orthogonal projection is $P_Ev=\sum_j e_j\langle e_j,v\rangle$. Its residual $v-P_{E}v$ is orthogonal to every basis vector of $E$.

**[Result 28.9.2](chapter-28.md#section-28-9).** Thus every vector decomposes uniquely into a component in $E$ and a component in $E^{\perp}$.

Both subspaces contain zero, and $E\cap E^{\perp}=\{0\}$. Orthogonal complement is different from set complement: $V\setminus E$ excludes every member of $E$, including zero, and is generally not a subspace. The vector-space decomposition uses sums of components, not a partition of vectors into two disjoint sets.

For example, $P(x,y)=(x,0)$ on $\mathbb{R}^{2}$ has kernel the vertical axis and image the horizontal axis. It satisfies $P^{2}=P$. Repetition preserves the projected result but cannot recover an erased $y$-coordinate.

From an orthogonal projection, construct

$$
F=2P_E-I,
\qquad
F^2=4P_E^2-4P_E+I=I.
$$

The map $F$ fixes $E$ and negates $E^{\perp}$. It preserves the inner product because it changes the sign of one of two orthogonal components. For the horizontal-axis example, $F(x,y)=(x,-y)$.

Projection and reflection therefore use the same component structure while having different information properties. Projection discards one component. Reflection retains both, changing one sign. Its fixed subspace is $E$; fixed vectors alone do not establish equilibrium or stability under an additional dynamics.

<a name="section-28-10"></a>

## 28.10 Six-Bit Words as a Binary Vector Space

Return to the bottom-to-top words of [Chapter 26](chapter-26.md). Supply $H=\{0,1\}^{6}$ with coordinatewise addition modulo two, written $\oplus$, and binary scalar multiplication. This gives $V_{2}=\mathbb{F}_{2}^{6}$, a six-dimensional vector space with 64 vectors.

Its zero vector is 000000. That word is the identity element for vector addition; the identity transformation is the separate map sending every word to itself.

Every vector satisfies $x\oplus x=0$, so $-x=x$. Additive negation is the identity map on $V_2$. The real-space argument that $-x=x$ forces $x=0$ used division by two; that step fails in $\mathbb F_2$. Bit complementation is instead

$$
C(x)=x\oplus j,
\qquad j=(1,1,1,1,1,1).
$$

This is an affine translation and is not linear, since $C(0)=j\ne0$. It is an involution because $j\oplus j=0$. It has no fixed vector: $x\oplus j=x$ would imply $j=0$. The 32 complementary pairs are recovered from the earlier finite model through this additional algebraic structure.

The line-position permutations $R,S,T$ are linear: rearranging coordinates commutes with XOR and binary scalar multiplication. They are invertible, with $R^{-1}=R$, $S^{-1}=S$, and $T^{-1}=T^{5}$. Their finite-word operations agree with [Chapter 26](chapter-26.md); the present result identifies what they preserve in the newly declared vector space.

The same bit lists can be embedded in $\mathbb{R}^{6}$, but the 64-word subset is not closed under ordinary real addition. The binary vector space and the real coordinate space must keep their different operations.

<a name="section-28-11"></a>

## 28.11 A Binary Bilinear Form Is Not a Positive Inner Product

On $V_2$ define the $\mathbb F_2$-valued form

$$
B(x,y)=\sum_{j=1}^6x_jy_j\pmod2.
$$

This form is bilinear and nondegenerate: if a coordinate of $x$ is one, pairing $x$ with the corresponding single-one vector gives one. Nevertheless, a nonzero vector can pair to zero with itself. For $x=110000$, $B(x,x)=1+1=0$ in $\mathbb{F}_{2}$.

Thus this form does not have the positive-definite property used for real and complex norms. Its self-orthogonality condition records even parity of the occupied positions. It does not give a nonzero vector zero Euclidean length.

The permutation maps preserve $B$ because they rearrange its summands. They also preserve Hamming distance, which counts differing coordinates as an ordinary nonnegative integer. That distance is different from the mod-two value $B(x,y)$.

Bit complementation preserves Hamming distance but does not preserve $B$ on all pairs: $B(0,e_{1})=0$, whereas $B(C0,Ce_{1})=1$, since $Ce_{1}$ has five ones. The structure preserved by an operation must therefore be named.

<a name="section-28-12"></a>

## 28.12 Further Fields and Transforms Require Further Structure

Having 64 vectors does not make $V_2$ a field with 64 elements. Coordinatewise bit multiplication, for example, gives zero when two distinct single-one vectors are multiplied, although both inputs are nonzero. Those zero divisors prevent it from being a field.

A construction of $\operatorname{GF}(64)$ needs an additional multiplication. A polynomial route uses $\mathbb{F}_{2}[t]$ modulo an irreducible polynomial of degree six. A chosen basis can then identify its additive vector space with $\mathbb{F}_{2}^{6}$. The multiplication and the identification are additional data; they do not follow from cardinality or line order. Galois operations belong to that further field construction.

A Fourier construction likewise needs its carrier. Complex amplitudes indexed by the 64 words form $\mathbb{C}^{64}$, whose vectors are functions $f:V_{2}\to\mathbb{C}$. This is a 64-dimensional complex vector space, different from the six-dimensional binary space indexing its components. A transform of those amplitudes is a map on that function space. Its definition, normalization, and inverse must be supplied before drawing conclusions from it.

These are identified extensions. Their extra operations need their own development. For later real or complex analysis, a Hilbert space also requires completeness in the norm induced by its inner product: every Cauchy sequence must converge within the space.

**[Definition 28.12.1](chapter-28.md#section-28-12).** A sequence is Cauchy when, for every positive tolerance, all sufficiently late terms lie within that tolerance of one another. Finite coordinate spaces have completeness through completeness of $\mathbb{R}$ or $\mathbb{C}$; an arbitrary infinite-dimensional inner-product space need not.

<a name="section-28-13"></a>

## 28.13 Coordinates and the Structure They Represent

An invertible coordinate change can preserve a geometric account even when its matrix is not orthogonal, provided the inner product is transported with it. If old coordinates satisfy $v=Sx$ in a real space with the standard product, then

$$
\langle Sx,Sy\rangle=x^\mathsf TGy,
\qquad G=S^\mathsf TS.
$$

For the shear above, $G$ has rows $(1,1)$ and $(1,2)$. Its squared norm is $(x_{1}+x_{2})^{2}+x_{2}^{2}$, positive for every nonzero $x$. The coordinate axes have product one under $G$. Assigning them the ordinary coordinate dot product instead would select a different geometry.

Thus an active shear of vectors with the original product retained can change orthogonality, while a passive change of coordinates with the product transported preserves the represented geometric relation. The same matrix can occur in these different accounts; the surrounding correspondence determines which claim is made.

Linear structure specifies how variations combine. Kernels identify erased distinctions. Inverses restore them when the map is bijective. Inner products add a geometry, and orthogonal or unitary maps preserve it. The binary examples show why none of these structures can be inferred merely from a pattern’s appearance or the number of its possible states.
