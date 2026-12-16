[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 1019](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=1019) · [Previous](appendix-b.md) · [Next](appendix-d.md)

# APPENDIX C Mathematical Prerequisites and Refresher

This refresher explains the tools used in the book through small calculations. [Appendix B](appendix-b.md) supplies the notation; the chapters give the fuller arguments and applications. A reader can enter at the section needed for the present task.

The examples establish results under their declared conditions. They do not constitute a complete course in each subject. In particular, understanding the mathematical ingredients of a physical model does not by itself establish that the model fits its intended subject.

<a name="section-c-1"></a>

## C.1 Sets, relations, and functions

A set supplies admitted elements. For $X=\{a,b,c\}$, $A=\{a,b\}$, and $B=\{b,c\}$, intersection gives $A\cap B=\{b\}$, union gives $A\cup B=X$, and difference gives $A\setminus B=\{a\}$. The complement of $A$ within $X$ is $\{c\}$; it is not $B$.

The power set $\mathcal P(X)$ consists of all subsets of $X$. A classical predicate can be represented by its extension, or by the characteristic function $\chi_{A}$ that is one on $A$ and zero elsewhere. Under a fixed enumeration, subsets become binary membership vectors.

For these vectors, intersection and union become pointwise AND and OR. Symmetric difference $A\triangle B$ consists of elements in exactly one set and becomes XOR. This is EX10’s bridge between subsets and binary operations; it preserves the declared membership interpretation.

A relation $R\subseteq X\times Y$ records ordered pairs. It can relate one input to several outputs. A total function $f:X\to Y$ requires exactly one output for every admitted input.

Injectivity means that equal outputs imply equal inputs. Surjectivity means that every member of the declared output carrier occurs. A bijection has both properties and admits a two-sided inverse.

For example, $f(x)=x^{2}$ from $\mathbb{R}$ to $[0,\infty)$ is surjective but not injective: $f(1)=f(-1)$. Restricted to $[0,\infty)$ as its input carrier, it is bijective and has inverse $g(y)=\sqrt{y}$. The restriction changes the inverse question.

Use Chapters 10–15, 21–22, and 63.

<a name="section-c-2"></a>

## C.2 Conditions, quantifiers, and proof

A universal implication $P(x)\Rightarrow Q(x)$ says that every admitted case satisfying $P$ also satisfies $Q$. Its converse requires a separate argument. On $\mathbb{R}$, $x>1$ implies $x>0$, while $x=1/2$ defeats the converse.

Quantifiers specify the witnesses required. On $X=\{0,1\}$,

$$
\forall x\in X\ \exists y\in X:\ y=x
$$

is true, because the witness can depend on $x$. The statement $\exists y\in X\ \forall x\in X:y=x$ is false: neither candidate equals both elements.

A counterexample must satisfy a proposed claim’s assumptions and violate its conclusion. A complete finite check can prove a finite universal claim. Checking a few selected cases does not establish an unrestricted statement. An algebraic proof instead gives reasons that apply throughout its declared scope.

Use Chapters 13, 16, 20, and 119.

<!-- FIGURE_INSERT_BEGIN 107 -->

<a name="figure-107"></a>

### Figure 107. Witnesses change when quantifier order changes

<img src="../images/plate-107.svg" alt="Figure 107. Witnesses change when quantifier order changes. The full reading and scope follow this plate.">

Both statements use the same carrier and the same equality relation. Changing the order of quantifiers changes whether witnesses may depend on the selected input. $$ X=\{0,1\},\qquad R(x,y)\iff y=x. $$

**Reading the figure.** For the first statement, choose $y=x$ separately for each row. For the second, a *single* column would need to contain a true cell in every row; none does.

**Scope.** Appendix C.2 and B.2. Exhaustive two-element classical carrier. The counterexample concerns quantifier order and does not claim that every differently ordered quantified pair has different truth values.

\[Drawing: see [Figure 107](appendix-c.md#figure-107) in the PDF.\]

<!-- FIGURE_INSERT_END 107 -->

<a name="section-c-3"></a>

## C.3 Orders, lattices, and declared arithmetic

Concepts · [Lattice](appendix-i.md#term-lattice) · [Order](appendix-i.md#term-order)

A partial order is reflexive, antisymmetric, and transitive. Subset inclusion is an example. The subsets $\{a\}$ and $\{b\}$ of $\{a,b\}$ are incomparable, so this order is not total. On the real line, every two values are comparable.

A lattice supplies a greatest lower bound, called meet, and a least upper bound, called join, for every pair. In a power set ordered by inclusion, meet is intersection and join is union. Their extremal properties follow directly: any set containing $A$ and $B$ contains $A\cup B$; any set contained in both is contained in $A\cap B$.

On vector subspaces, join instead uses linear span. The two coordinate axes together span $\mathbb{R}^{2}$, while their ordinary union omits $(1,1)$. Copying the union symbol would lose the subspace requirement.

Arithmetic also belongs to the declaration. In the binary field $\mathbb{F}_{2}$, $1+1=0$ and $1\cdot1=1$. Ordinary integer addition gives $1+1=2$, written 10 in base two. XOR omits the carry that integer addition retains.

An ordered grade interval permits further choices. With standard negation $n(u)=1-u$ and min/max as conjunction/disjunction, $u=0.3$ gives $\min(u,n(u))=0.3$ and $\max(u,n(u))=0.7$. These are the specified graded operations, not Boolean complement identities or probabilities of simultaneous assertions.

Use Chapters 6, 28, 62–65, and 67; EX10–EX11.

<a name="section-c-4"></a>

## C.4 Groups, actions, and orbits

A group has an associative composition, an identity, and an inverse for each element, with composition closed in the group. Transformations form a group only when those conditions hold for the selected collection.

An action of $G$ on $X$ assigns transformations satisfying

$$
e\cdot x=x,\qquad (gh)\cdot x=g\cdot(h\cdot x).
$$

The orbit of $x$ collects its images under the group. Its stabilizer consists of group elements that leave it fixed.

For EX03, use the 64 bottom-to-top binary words. Identity $I$ and bit complementation $C$ form a two-element group: $C^{2}=I$. No word is fixed by $C$ because a bit cannot equal its complement. Each orbit therefore contains two words, giving 32 orbits. The stabilizer of each word contains only $I$.

The group concept is broader than pairing. On $\{0,1,2,3\}$, rotation $r(x)=x+1$ modulo four returns after four applications. It is bijective but not involutive. The operation and the number of repetitions determine the orbit structure.

Use Chapters 23–26; EX03.

<a name="section-c-5"></a>

## C.5 Linear maps, matrices, and the scalar field

A vector space permits vector addition and multiplication by scalars from a specified field. A basis is a linearly independent spanning family: every vector has one expression as a linear combination of its members.

A linear map satisfies $L(\alpha u+\beta v)=\alpha L(u)+\beta L(v)$. Its matrix records its action on a chosen basis. The kernel contains inputs mapped to zero; the image contains outputs actually attained.

Chapter 28’s small example is

$$
M=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad
M\binom{x}{y}=\binom{x+y}{x-y},
\qquad M^2=2I.
$$

Over $\mathbb{R}$, $M^{-1}=M/2$. Given sum $s$ and difference $d$, recover $x=(s+d)/2$ and $y=(s-d)/2$.

Over $\mathbb{F}_{2}$, however, $-1=1$ and $2=0$. Both output coordinates become $x+y$. The distinct inputs $(0,0)$ and $(1,1)$ both map to zero, so the map is not invertible. Division by two cannot repair it in that field.

The same printed array can therefore have different properties under different arithmetic. Inverse matrices undo the whole linear transformation; their entries are not obtained by taking individual reciprocals.

Use Chapters 28 and 62–66.

<a name="section-c-6"></a>

## C.6 Complex numbers, inner products, and projection

Write $z=a+ib$ with $i^{2}=-1$. Its conjugate is $a-ib$, and $z$ times its conjugate is $a^{2}+b^{2}$. For example, $(1+i)(1-i)=2$.

For the real and complex coordinate spaces used here, an inner product supplies lengths and orthogonality. The complex convention is

$$
\langle u,v\rangle=\sum_j\overline{u_j}v_j,
\qquad \|v\|=\sqrt{\langle v,v\rangle}.
$$

Conjugating the first input makes $\langle v,v\rangle$ nonnegative and positive for nonzero $v$. For $v=(1,i)$, it gives 2. The unconjugated expression $1+i^{2}$ gives zero and cannot serve as that norm squared.

Vectors are orthogonal when their inner product is zero. The vectors $(1,0)$ and $(0,1)$ are orthogonal, while neither is the negative of the other.

Projection extracts a component. On $\mathbb{R}^{2}$, $P(x,y)=(x,0)$ projects onto the first coordinate axis, and $(I-P)(x,y)=(0,y)$ extracts the other component. Applying $P$ twice changes nothing: $P^{2}=P$. The squared norm separates as $x^{2}+y^{2}$ because the components are orthogonal.

The orthogonal complement of a subspace collects vectors orthogonal to all its members. This is a linear-space construction, not the ordinary set complement of the subspace.

Use Chapters 28 and 66.

<a name="section-c-7"></a>

## C.7 Derivatives, integrals, and boundary terms

A derivative measures a limiting rate. For $f(t)=t^{2}$ and $h\ne0$,

$$
\frac{f(t+h)-f(t)}h=2t+h\longrightarrow2t
\quad\text{as }h\to0.
$$

Thus $f'(t)=2t$. A finite difference and a derivative are related but distinct quantities.

An integral supplies accumulation under stated regularity. The fundamental theorem of calculus gives

$$
\int_0^1 2t\,dt=[t^2]_0^1=1.
$$

The integral is signed; positive and negative contributions can cancel. An integral of a square is instead nonnegative.

The product rule yields integration by parts. For continuously differentiable $f$ and $g$ on $[a,b]$,

$$
\int_a^b f'g\,dt=[fg]_a^b-\int_a^b fg'\,dt.
$$

The endpoint term belongs to the identity. Removing it requires conditions that make it vanish, not merely a preference for a shorter formula. This is one reason boundary conditions matter in the book’s energy and minimum arguments.

Use Chapters 50–53, 74, 79–82, and 127.

<a name="section-c-8"></a>

## C.8 Partial derivatives and spatial operators

For a function of several variables, a partial derivative changes one coordinate while holding the others fixed. In right-handed Euclidean Cartesian coordinates, the gradient of a scalar $q$ is

$$
\nabla q=(\partial_xq,\partial_yq,\partial_zq).
$$

The divergence of a vector field $\mathbf u=(u_{x},u_{y},u_{z})$ is the scalar

$$
\nabla\cdot\mathbf u
=\partial_xu_x+\partial_yu_y+\partial_zu_z.
$$

Its curl is the vector

$$
\nabla\times\mathbf u=
\begin{pmatrix}
\partial_yu_z-\partial_zu_y\\
\partial_zu_x-\partial_xu_z\\
\partial_xu_y-\partial_yu_x
\end{pmatrix}.
$$

These definitions retain the coordinate and orientation convention. Their physical interpretation requires the field’s declared meaning.

For dimensionless polynomial examples, take $q=x^{2}+y^{2}$, $\mathbf u=(x,-y,0)$, and $\mathbf w=(-y,x,0)$. Direct differentiation gives $\nabla q=(2x,2y,0)$, $\operatorname{div} \mathbf u=0$, and $\operatorname{curl} \mathbf u=\mathbf0$. But $\operatorname{div} \mathbf w=0$ while $\operatorname{curl} \mathbf w=(0,0,2)$. Zero divergence therefore does not establish zero field or zero curl.

The scalar Laplacian is $\nabla^{2}q=\nabla\cdot(\nabla q)$; here it equals 4. On vector fields in these coordinates, the Laplacian acts componentwise.

These operators are prerequisites for reading the fluid equations. They do not themselves select a constitutive law, boundary data, or physical model.

Use Chapters 74.4, 79–81; EX14.

<a name="section-c-9"></a>

## C.9 Following a moving argument: the material derivative

Let a trajectory satisfy $\dot{\mathbf x}(t)=\mathbf u(\mathbf x(t),t)$. Applying the chain rule to a scalar field $f$ gives

$$
\frac{d}{dt}f(\mathbf x(t),t)
=\frac{\partial f}{\partial t}
+\mathbf u\cdot\nabla f.
$$

The right side, evaluated along the trajectory, is the material derivative $Df/Dt$. A partial time derivative watches one location; the material derivative follows the moving argument.

For a dimensionless one-dimensional example, let $f(x,t)=x^{2}+t$ and $x(t)=2+3t$. The composite is $4+13t+9t^{2}$, so its derivative is $13+18t$. The partial time derivative is only 1. The advective contribution supplies the difference: $3\cdot2x=12+18t$ along the trajectory.

For the steady field $\mathbf u=(x,-y,0)$, the partial time derivative of $\mathbf u$ vanishes, while $(\mathbf u\cdot\nabla)\mathbf u=(x,y,0)$. Applying the chain rule to velocity components therefore gives nonzero material acceleration away from the axis $x=y=0$.

Use Chapter 79.2–79.3 and [Chapter 81](chapter-81.md).

<a name="section-c-10"></a>

## C.10 Differential equations, stability, and attraction

A differential equation specifies a rate at each admitted state and time. Claims about an evolution also require the appropriate existence, uniqueness, and continuation conditions. An equation does not automatically supply a global flow on every proposed carrier.

For the explicit model

$$
\dot x=-kx,\quad k>0,\quad x(0)=x_0,
\qquad x(t)=x_0e^{-kt},\quad t\ge0,
$$

differentiation checks the equation, and substitution at zero checks the initial condition. The solution exists for all nonnegative times.

Moreover, $|x(t)|\leq|x_{0}|$ and $x(t)\to0$. Given any tolerance $\varepsilon>0$, an initial magnitude below $\varepsilon$ remains below $\varepsilon$. Every real initial state also converges to zero. These facts prove stability and global attraction of zero for this model.

A fixed point alone would not establish either conclusion. For the discrete map $x_{n+1}=-2x_n$, zero is fixed while nonzero magnitudes double. Alternating signs do not establish return of the full state.

Use Chapters 45 and 50–53; EX05.

<a name="section-c-11"></a>

## C.11 Constrained variation and a proved minimum

An optimization problem needs its objective and admissible class. As a small model, minimize

$$
\mathcal J[f]=\int_0^1(f'(t))^2\,dt
$$

among continuously differentiable real paths with $f(0)=0$ and $f(1)=1$.

The candidate $f_{*}(t)=t$ has cost one. Write any competitor as $f=t+w$. The endpoint conditions give $w(0)=w(1)=0$, so

$$
\begin{aligned}
\mathcal J[t+w]
&=1+2\int_0^1w'\,dt+\int_0^1(w')^2\,dt\\
&=1+\int_0^1(w')^2\,dt\ge1.
\end{aligned}
$$

Equality requires $w'=0$ throughout the interval: its square is continuous, nonnegative, and has zero integral. The endpoint condition then makes $w=0$. Thus $f_{*}=t$ is the unique global minimizer in this class.

The proof retains the task and covers every admissible competitor. Removing the endpoint difference would admit constant paths of zero cost and create a different problem.

EX14’s fixed-flux channel minimum uses a related expansion, with wall conditions and a zero-flux variation eliminating the cross term. Its own admissible class and constraints remain part of that theorem. This does not turn every fluid motion into a universal minimum principle.

Use Chapters 80.8–80.9 and 127; EX14.

<a name="section-c-12"></a>

## C.12 Probability, independence, and information

A probability law on a finite case set assigns nonnegative weights summing to one. The case set alone does not determine those weights. Event probabilities add the weights of their admitted cases.

For events $A$ and $B$ with $\Pr(B)>0$,

$$
\Pr(A\mid B)=\frac{\Pr(A\cap B)}{\Pr(B)}.
$$

For finite variables, independence requires the joint probabilities to factor into the marginals for every value pair. Mutual independence of three variables imposes the corresponding joint factorization, beyond the three pairwise requirements.

Use EX02’s even-parity set $P=\{000,011,101,110\}$ and give each word weight 1/4. Every coordinate is equally likely to be zero or one. Every coordinate pair takes its four values with probability 1/4, so each pair is independent.

The three coordinates are not mutually independent: $\Pr(111)=0$, whereas multiplying the three one-coordinate probabilities gives $1/8$. Knowing the first two coordinates fixes the third. For example, conditioning on the first two both being one makes the third zero with probability one.

Shannon entropy in bits is

$$
H(Z)=-\sum_{z:p(z)>0}p(z)\log_2p(z).
$$

The chosen four-word law has joint entropy two bits. Each coordinate has entropy one bit. Adding those three marginal entropies would give three bits and miss the joint constraint. These independence and entropy results depend on the stated uniform law.

Use Chapters 34 and 43–49; EX02.

<a name="section-c-13"></a>

## C.13 Hilbert spaces, tensor products, and model interpretation

A Hilbert space is an inner-product space complete in its induced norm. A sequence is Cauchy when, for every positive tolerance, all sufficiently late terms lie within that tolerance of one another. Completeness requires its limit to belong to the space. The finite spaces $\mathbb{R}^{n}$ and $\mathbb{C}^{n}$ used here have this property; an arbitrary infinite-dimensional inner-product space need not.

In $\mathbb{C}^{2}$, the vector $\psi=(1,i)/\sqrt{2}$ has norm one. In the stated quantum model it is a normalized representative of a pure-state ray. Multiplying it by one global phase gives another representative of the same ray. The zero vector is not such a representative.

For an orthogonal projector $P_{M}$ and normalized $\psi$, the model assigns outcome probability

$$
p_\psi(M)=\langle\psi,P_M\psi\rangle
=\|P_M\psi\|^2.
$$

Projection onto either coordinate axis for this $\psi$ gives probability 1/2. The probability rule is additional to the vector geometry; it supplies the interpretation used in the quantum chapters.

A tensor product supplies a joint vector space. For two two-dimensional factors, use basis order $|00\rangle$, $|01\rangle$, $|10\rangle$, $|11\rangle$. Product vectors have coordinates $(a_{0}b_{0},a_{0}b_{1},a_{1}b_{0},a_{1}b_{1})$, which satisfy $c_{00}c_{11}=c_{01}c_{10}$.

EX11’s normalized Bell vector is

$$
|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}.
$$

Its two products are 1/2 and zero, so it cannot factor into one vector from each subsystem. This establishes nonfactorization for that pure state relative to the declared partition. Mixed preparations require the separate density-operator treatment in the chapters; their entanglement question is not defined by factoring one vector.

Use Chapters 66–68; EX11.

<a name="section-c-14"></a>

## C.14 Routes back into the book

| Tool                         | Small control in this refresher                         | Main entry points            |
|------------------------------|---------------------------------------------------------|------------------------------|
| Sets, functions, and scope   | Square-map restriction and dependent witnesses          | Chapters 10–16, 21–22, 31–35 |
| Orders, algebra, and actions | Inclusion lattice, binary arithmetic, complement orbits | Chapters 23–28, 62–65        |
| Calculus and evolution       | Derivative, boundary term, exponential recovery         | Chapters 50–61               |
| Spatial calculus             | Gradient, divergence, curl, material derivative         | Chapters 74, 79–81           |
| Constrained variation        | Fixed-endpoint derivative cost                          | Chapters 80 and 127          |
| Probability and information  | Uniform even-parity law                                 | Chapters 34, 43–49           |
| Complex and joint spaces     | Projection and Bell-vector nonfactorization             | Chapters 66–73               |

The examples give footholds for checking the book’s arguments. They do not replace the regularity, domain, boundary, sampling, or interpretation conditions those arguments retain.

Further field constructions, transforms, and physical applications need the additional structure identified in their own entries. The next appendix collects transformations, their domains, their compositions, and their fixed-point tests.\[C1\]

SOURCE NOTE

\[C1\] The refresher develops the stated [Appendix C](appendix-c.md) brief and this book’s tools, with EX02, EX03, EX10, EX11, and EX14 as shared controls. Current selections were checked for field-dependent inversion, parity projections and probability, subspace joins, Hilbert and tensor conventions, spatial-flow quantities, and the constrained channel minimum. Elementary calculus and fixed-endpoint variation examples are constructed here with explicit classes and calculations. Differential equations require solution hypotheses; pure-state nonfactorization and mixed-state entanglement remain distinct. No complete mathematical course, new physical validation, or universal fluid-minimization claim is asserted.
