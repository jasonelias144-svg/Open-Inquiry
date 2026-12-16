[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 459](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=459) · [Previous](chapter-64.md) · [Next](chapter-66.md)

# CHAPTER 65 Fuzzy Relations and Graded Opposition

<a name="section-65-1"></a>

## 65.1 Relating Cases, Grades, and Predicates

A fuzzy predicate assigns a grade to one case. A binary fuzzy relation $R:X\times Y\to[0,1]$ assigns a grade to an ordered pair of cases. Its arguments are elements of $X$ and $Y$; they need not themselves be sets. A relation comparing fuzzy predicates instead needs a declared carrier of predicates, such as the membership functions on a fixed $X$.

The value $R(x,y)$ has the interpretation supplied by the model: similarity, compatibility, or a directed comparison, for example. A threshold creates a separate crisp relation $\{(x,y):R(x,y)\geq \alpha\}$. An exact assertion about the value, a graded interpretation of a relational formula, and evidence that the model fits its subject remain distinguishable.

The common numerical range does not choose the relation or its composition. We begin with explicit grade operations, then use them to connect relations through intermediate cases.

<a name="section-65-2"></a>

## 65.2 Three Choices of Conjunction and Disjunction

**[Definition 65.2.1](chapter-65.md#section-65-2).** Retain standard negation $n(u)=1-u$. The initial conjunction and disjunction are min and max. For $u=0.3$, combining $u$ with $n(u)=0.7$ gives 0.3 under min and 0.7 under max.

Two alternatives make the choice visible. In the table, the last columns evaluate the functions at $u=0.7,v=0.3$.

| Pair                    | $T(u,v)$        | $S(u,v)$      | $T(0.7,0.3)$ | $S(0.7,0.3)$ |
|-------------------------|-----------------|---------------|--------------|--------------|
| Min/max                 | $\min(u,v)$     | $\max(u,v)$   | 0.3          | 0.7          |
| Product/dual sum        | $uv$            | $u+v-uv$      | 0.21         | 0.79         |
| Łukasiewicz strong pair | $\max(0,u+v-1)$ | $\min(1,u+v)$ | 0            | 1            |

Each displayed $T$ is a $t$-norm: it is associative, commutative, nondecreasing in either input, and has 1 as identity. Its zero boundary follows because $0\leq T(0,u)\leq T(0,1)=0$. Each displayed $S$ is its dual under the selected $n$:

$$
S(u,v)=1-T(1-u,1-v).
$$

All three pairs reproduce Boolean conjunction and disjunction on endpoint inputs. Agreement at those four input pairs leaves their interior behavior undetermined.

These are specified grade operations, not complete deductive calculi. In mathematical fuzzy logic, lattice min/max can coexist with a different strong conjunction and its associated implication. The operations must be identified separately.\[29\]

<a name="section-65-3"></a>

## 65.3 Which Laws Survive?

Min/max retains idempotence, absorption, both distributive laws, and De Morgan duality with standard negation. Its complement conjunction is positive and its complement disjunction below 1 at every interior grade.

The Łukasiewicz strong pair instead satisfies

$$
T_L(u,1-u)=0,\qquad S_L(u,1-u)=1
$$

for every $u\in[0,1]$. The negation has not changed; the combining operations have. Their idempotence fails: at $u=0.5$, $T_{L}(u,u)=0$ and $S_{L}(u,u)=1$. Product gives 0.25 and 0.75 at the same repeated input.

A short obstruction explains the tradeoff. Standard negation fixes $m=0.5$. If $T$ is idempotent, then $T(m,n(m))=T(m,m)=m$, which cannot also equal 0. An idempotent $S$ likewise cannot give 1 there. A genuine interior fixed grade, idempotence, and both Boolean complement identities cannot all be retained for these same operations.

De Morgan duality is retained for each pair in the table because $S$ was defined as the dual of $T$. This does not make every other Boolean identity valid.

<!-- FIGURE_INSERT_BEGIN 33 -->

<a name="figure-33"></a>

### Figure 33. The negation stays fixed while the conjunction changes

<img src="../images/plate-33.svg" alt="Figure 33. The negation stays fixed while the conjunction changes. The full reading and scope follow this plate.">

All three operation pairs agree on Boolean endpoints and use the same negation $n(u)=1-u$. Their treatment of the pair $(u,n(u))$ differs at interior grades. $$ T_{\min}(u,v)=\min(u,v),\quad T_{\Pi}(u,v)=uv,\quad T_L(u,v)=\max(0,u+v-1). $$

**Reading the figure.** The solid triangular curve uses minimum, the dashed parabola uses product, and the dotted baseline uses Łukasiewicz strong conjunction. Each is evaluated at $v=1-u$; the coordinate and negation stay fixed.

**Scope.** Chapter 65.2–65.3: explicitly selected t-norms with standard negation, with dual disjunction defined by $S(u,v)=1-T(1-u,1-v)$. The plotted quantities are mathematical grades, not empirical probabilities of independent events.

\[Drawing: see [Figure 33](chapter-65.md#figure-33) in the PDF.\]

<!-- FIGURE_INSERT_END 33 -->

<a name="section-65-4"></a>

## 65.4 Other Negations Require Their Own Specification

Even involutive negation need not fix the numerical midpoint. Consider two explicitly defined families on $[0,1]$:

$$
n_\lambda(u)=\frac{1-u}{1+\lambda u},
\quad\lambda>-1;
\qquad
m_w(u)=(1-u^w)^{1/w},
\quad w>0.
$$

The parameter bounds matter. For the rational family the denominator stays positive; both families exchange endpoints, reverse order, and return the input when applied twice. The rational identity follows by substitution. For the power family, taking the $w$-th power turns the operation into ordinary subtraction from 1.

For $\lambda=3$, the fixed grade is 1/3; for $w=2$, it is 1/√2. At $\lambda=0$ or $w=1$, standard negation is recovered. Thus the location of a fixed grade depends on the declared operation.

More generally, an increasing bijection $h:[0,1]\to[0,1]$ gives the involution

$$
n_h(u)=h^{-1}(1-h(u)).
$$

Applying it twice restores $u$ because the two subtractions cancel in $h$-coordinates. It fixes $h^{-1}(1/2)$. Any accompanying dual disjunction must use the chosen negation; tables derived with $1-u$ cannot simply be relabeled as results for every $n_{h}$.

<a name="section-65-5"></a>

## 65.5 An Implication Tied to Conjunction

**[Definition 65.5.1](chapter-65.md#section-65-5).** For each of the three continuous $t$-norms above, define its residual implication by

$$
I_T(u,v)=\max\{c\in[0,1]:T(u,c)\le v\}.
$$

It answers a precise order question: how large can $c$ be while the conjunction stays at most $v$? The associated condition is

$$
T(u,c)\le v
\quad\Longleftrightarrow\quad
c\le I_T(u,v).
$$

Solving those inequalities gives:

| Conjunction | $I_{T}(u,v)$ when $u\leq v$ | $I_{T}(u,v)$ when $u>v$ | Value at $u=0.7$, $v=0.3$ |
|-------------|-----------------------------|-------------------------|---------------------------|
| Min         | 1                           | $v$                     | 0.3                       |
| Product     | 1                           | $v/u$                   | 3/7                       |
| Łukasiewicz | 1                           | $1-u+v$                 | 0.6                       |

For min, when $u>v$ the second input must be at most $v$. For product, divide $uc\leq v$ by positive $u$; the branch $u>v$ guarantees $u>0$. For Łukasiewicz, the condition reduces to $c\leq1-u+v$, capped at 1.

Residual negation is $I_{T}(u,0)$. For min and product it is 1 at $u=0$ and 0 at every $u>0$. For Łukasiewicz it is $1-u$. Hence a standard involutive negation and a residual negation must not be silently identified across all three families.

These implications also differ from the independently defined material-style function $\max(1-u,v)$. For example, that function gives 0.5 when $u=v=0.5$, whereas every residual in the table gives 1.

<a name="section-65-6"></a>

## 65.6 Exclusion, Coverage, and Complement Agreement

**[Definition 65.6.1](chapter-65.md#section-65-6).** Let $X$ now be finite and nonempty, and write $a_{x} = \mu_{A}(x)$, $b_{x} = \mu_{B}(x)$. For a chosen pair $T,S$, define two global scores:

$$
E_T(A,B)=1-\max_{x\in X}T(a_x,b_x),
\qquad
C_S(A,B)=\min_{x\in X}S(a_x,b_x).
$$

The first penalizes the strongest overlap; the second records the weakest coverage. For crisp inputs with min/max, $E=1$ exactly when $A$ and $B$ are disjoint, and $C=1$ exactly when they cover $X$.

At a single case with grades 0.7 and 0.3, min/max gives $E=C=0.7$. The Łukasiewicz strong pair gives $E=C=1$. These numbers depend on the selected operations and aggregation rule.

**[Definition 65.6.2](chapter-65.md#section-65-6).** Exact agreement with a chosen negation is another question. Define

$$
M_n(A,B)=1-\max_{x\in X}
\lvert b_x-n(a_x)\rvert.
$$

Then $M_{n}=1$ exactly when $B$ has membership $n\circ\mu_{A}$ at every case. With standard negation and constant grades $a_{x} = b_{x}=0.5$, $M_{n}=1$ but min/max gives $E=C=0.5$. Complement agreement therefore differs from these exclusion and coverage scores.

Even four-region weights require a new check. The product weights $uv,u(1-v),(1-u)v,(1-u)(1-v)$ sum to 1, since they expand $(u+1-u)(v+1-v)$. Replacing those products by min gives total 1.6 at $u=0.7,v=0.3$; using $T_{L}$ gives total 0.4. A unit-sum decomposition is a property of a specified construction, not an automatic consequence of admitting graded predicates.

<a name="section-65-7"></a>

## 65.7 Composition Through a Complete Intermediate Field

**[Definition 65.7.1](chapter-65.md#section-65-7).** Take finite nonempty carriers $X,Y,Z$, with $R:X\times Y\to[0,1]$ and $Q:Y\times Z\to[0,1]$. Define composition in the order “$R$ followed by $Q$”:

$$
(Q\circ_T R)(x,z)
=\max_{y\in Y}T(R(x,y),Q(y,z)).
$$

The maximum compares every admitted intermediate $y$. A single path value is not the complete composition unless there is only one intermediate or the other candidates have been accounted for.

For ordered two-element carriers, let rows and columns follow their declared subscripts:

$$
R=
\begin{pmatrix}
0.8&0.3\\
0.4&0.9
\end{pmatrix},
\qquad
Q=
\begin{pmatrix}
0.7&0.2\\
0.6&0.5
\end{pmatrix}.
$$

$R$ has rows $x_{1},x_{2}$ and columns $y_{1},y_{2}$; $Q$ has rows $y_{1},y_{2}$ and columns $z_{1},z_{2}$. Max–min composition gives:

| Output pair     | Candidate through $y_{1}$ | Candidate through $y_{2}$ | Maximum |
|-----------------|---------------------------|---------------------------|---------|
| $(x_{1},z_{1})$ | $\min(0.8,0.7)=0.7$       | $\min(0.3,0.6)=0.3$       | 0.7     |
| $(x_{1},z_{2})$ | $\min(0.8,0.2)=0.2$       | $\min(0.3,0.5)=0.3$       | 0.3     |
| $(x_{2},z_{1})$ | $\min(0.4,0.7)=0.4$       | $\min(0.9,0.6)=0.6$       | 0.6     |
| $(x_{2},z_{2})$ | $\min(0.4,0.2)=0.2$       | $\min(0.9,0.5)=0.5$       | 0.5     |

Changing only $T$ gives the alternative output matrices

$$
Q\circ_{\Pi}R=
\begin{pmatrix}
0.56&0.16\\
0.54&0.45
\end{pmatrix},
\qquad
Q\circ_LR=
\begin{pmatrix}
0.5&0\\
0.5&0.4
\end{pmatrix}.
$$

These finite compositions are associative: a nondecreasing $T$ passes through a finite maximum, and associativity of $T$ makes both bracketings maximize the same path values over the two intermediate fields. At Boolean grades they reduce to ordinary existential relation composition.

<!-- FIGURE_INSERT_BEGIN 34 -->

<a name="figure-34"></a>

### Figure 34. The same relations yield different compositions

<img src="../images/plate-34.svg" alt="Figure 34. The same relations yield different compositions. The full reading and scope follow this plate.">

Keep both input relations fixed. Only the conjunction used along a two-step path changes; each output compares every intermediate candidate and retains their maximum. $$ R=\begin{pmatrix}0.8&0.3\\0.4&0.9\end{pmatrix},\quad Q=\begin{pmatrix}0.7&0.2\\0.6&0.5\end{pmatrix},\qquad (Q\circ_T R)(x,z)=\max_{y\in\{y_1,y_2\}}T\!\bigl(R(x,y),Q(y,z)\bigr). $$

**Reading the figure.** The two highlighted paths above show how one output entry is computed. The three matrices below evaluate all four input/output pairs. No input edge weight changes between columns.

**Scope.** [Chapter 65.7](chapter-65.md#section-65-7): two finite ordered intermediate cases, maximum aggregation, and respectively minimum, product, or Łukasiewicz strong conjunction. These are declared fuzzy relation-composition rules; their grades do not automatically measure observed causal effects or independent-event probabilities.

\[Drawing: see [Figure 34](chapter-65.md#figure-34) in the PDF.\]

<!-- FIGURE_INSERT_END 34 -->

<a name="section-65-8"></a>

## 65.8 Similarity, Contrast, and Directed Change

Similarity-based approaches to fuzzy semantics can start from graded resemblance between pairs.\[30\] For a self-contained tonal construction on $[0,1]$, define

$$
D(a,b)=\lvert a-b\rvert,\qquad
H(a,b)=1-\lvert a-b\rvert,
$$ $$
U(a,b)=\max(b-a,0),\qquad
V(a,b)=\max(a-b,0).
$$

$D$ is tonal contrast and $H$ its complementary similarity score. $U$ measures lightening along an ordered pair; $V$ measures darkening. They obey

$$
V(a,b)=U(b,a),\qquad
U(a,b)+V(a,b)=D(a,b).
$$

Thus $U$ and $V$ are converses, not generally numerical complements. At $a=0.2$, $b=0.8$, $U=0.6$, $V=0$, while $1-U=0.4$. By contrast, $H+D=1$ by definition. Negating the signed difference $b-a$ is a third operation, distinct from complementing a score or reversing a relation.

These relations describe only the selected tonal coordinate. Equal tones do not make two pixels identical objects, and a dark tone may lighten while remaining relatively dark.

<a name="section-65-9"></a>

## 65.9 Transitivity Depends on the Combining Rule

**[Definition 65.9.1](chapter-65.md#section-65-9).** For a relation $R$ on one carrier, define $T$-transitivity by

$$
T(R(a,b),R(b,c))\le R(a,c)
$$

for every admitted triple. Reflexivity means $R(a,a)=1$; symmetry means $R(a,b)=R(b,a)$. These definitions give the words their exact content for the selected $T$.

Our $H$ is reflexive and symmetric. For $a=0.2,b=0.5,c=0.8$, its successive similarities are $0.7,0.7$, while the endpoint similarity is 0.4. Min gives 0.7 and product 0.49, both too large for the transitivity inequality.

The Łukasiewicz rule gives the correct bound:

$$
H(a,c)\ge
\max(0,H(a,b)+H(b,c)-1).
$$

**[Result 65.9.2](chapter-65.md#section-65-9).** Indeed, the triangle inequality gives $|a-c|\leq|a-b|+|b-c|$. Subtraction from 1 gives the sum-minus-one bound, and $H\geq0$ supplies the maximum with 0. Equality holds when $b$ lies between $a$ and $c$. This proves $T_{L}$-transitivity over the whole interval.

A crisp cut need not be transitive: at threshold 0.7, the two successive pairs pass and the endpoint pair fails. A compositional guarantee must retain the operation that actually governs it.

<a name="section-65-10"></a>

## 65.10 The Same Grades Can Form Different Patterns

Consider four ordered positions with adjacent pairs $(1,2),(2,3),(3,4)$:

Pattern A: $(0.2,0.2,0.8,0.8)$.

Pattern B: $(0.2,0.8,0.2,0.8)$.

They have the same mean 0.5 and the same multiset of tones. Every summed pointwise statistic $\sum f(g_{i})$, using the same $f$, therefore agrees. This includes sums of any fixed unary membership function.

Their total adjacent contrasts differ:

$$
\sum_{i=1}^{3}\lvert g_{i+1}-g_i\rvert
=
\begin{cases}
0.6,&\text{Pattern A},\\
1.8,&\text{Pattern B}.
\end{cases}
$$

The totals lie in $[0,3]$; dividing by three gives mean contrasts 0.2 and 0.6. The selected relation detects arrangement information absent from the pointwise inventory.

Global endpoint exchange $g_{i}\mapsto1-g_{i}$ preserves these contrasts while exchanging lightening and darkening on each ordered edge. A uniform offset that keeps every tone in range preserves pairwise differences while changing endpoint affinities. A permutation preserves the inventory but can alter adjacency. What remains invariant depends on both the transformation and the feature being examined.

<a name="section-65-11"></a>

## 65.11 An Exact Limit on Reduction

No deterministic map $e:[0,1]\to\{0,1\}$ can preserve standard negation everywhere in the form $e(1-u)=1-e(u)$. Substituting $u=0.5$ would require a Boolean value to equal its own negation.

A three-level reduction repairs that particular obstruction:

$$
e_3(u)=
\begin{cases}
0,&u<0.5,\\
0.5,&u=0.5,\\
1,&u>0.5.
\end{cases}
$$

It preserves standard negation and, being monotone between chains, also preserves min and max. Its middle value records equality to the central grade; it does not automatically mean ignorance.

This reduction does not preserve every operation. With $u=v=0.6$, $e_{3}(uv)=e_{3}(0.36)=0$, whereas $e_{3}(u)e_{3}(v)=1$. A useful reduction must specify the operations and distinctions it retains.

<a name="section-65-12"></a>

## 65.12 The Next Formal Comparison

Graded membership, relations between cases, global scores between predicates, and rules for composition have different inputs and outputs. An opposition model becomes precise by naming them and establishing the laws that connect them.

Complex Hilbert-space geometry uses vectors, inner products, and projections with a different interpretation. A shared numerical range for some resulting probabilities does not identify that structure with the fuzzy membership systems developed here.

\[29\] Petr Hájek, “What is mathematical fuzzy logic,” Fuzzy Sets and Systems 157 (2006), 597–603, <doi:10.1016/j.fss.2005.10.004>. Selected opening discussion and section 2.1 on truth functions, t-norms, residuals, and lattice versus strong connectives. The displayed residual calculations are obtained by solving the stated inequalities.

\[30\] Enrique H. Ruspini, “Possibility as Similarity: the Semantics of Fuzzy Logic,” UAI 1990, 281–289; arXiv:1304.1115. Abstract consulted for the relational viewpoint; no full-paper audit is claimed. The tonal formulas, examples, and triangle-inequality argument are specified here. <https://arxiv.org/abs/1304.1115>
