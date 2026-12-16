[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 302](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=302) · [Previous](chapter-43.md) · [Next](chapter-45.md)

# CHAPTER 44 Aggregation, Fibers, and Lost Differences

An aggregate report can be exact about a selected feature while leaving several underlying states unresolved. The lost distinctions are located among the states receiving the same report. Examining those groups makes the limitation precise.

This chapter develops that examination before returning to dynamics. It asks which properties survive a grouping, how existential and universal readings differ, and what additional observations can restore.

<a name="section-44-1"></a>

## 44.1 The Aggregation Map

Concepts · [Aggregation](appendix-i.md#term-aggregation) · [Image](appendix-i.md#term-image)

Let $X$ be a nonempty fine-state carrier and declare a surjective map

$$
h:X\to Y.
$$

Every coarse label $y\in Y$ then represents at least one fine state. If a report initially has a larger syntax carrier, restrict the present coarse carrier to its realized image before making this nonempty-preimage claim.

Aggregation here means grouping through a report. It can be implemented by a sum, average, coordinate projection, classification, or another specified function. The word does not determine the rule.

If $h$ is also injective, it relabels the represented states without merging them. Actual loss of fine-state discrimination occurs when distinct states share a label.

<a name="section-44-2"></a>

## 44.2 Fibers and the Induced Equivalence

Concepts · [Aggregation](appendix-i.md#term-aggregation) · [Fiber](appendix-i.md#term-fiber)

The fiber over $y$ (Definition 20.5.1) is

$$
h^{-1}(\{y\})=\{x\in X:h(x)=y\}.
$$

This is an inverse image, not an assertion that $h$ has an inverse function. Fibers are nonempty, cover $X$, and are pairwise disjoint: a state belongs to its own label’s fiber, and a function cannot assign it two different labels.

**[Definition 44.2.1](chapter-44.md#section-44-2).** Define $x\sim x'$ when $h(x)=h(x')$. Equality of labels makes this relation reflexive, symmetric, and transitive. Its equivalence classes are exactly the fibers.

**[Result 44.2.2](chapter-44.md#section-44-2).** The quotient $X/\sim$ is the set of those classes. The assignment

$$
\bar h:X/{\sim}\ \to Y,\qquad
\bar h([x])=h(x)
$$

is well defined because all representatives of a class share a label. It is onto by surjectivity of $h$, and one-to-one because equal labels mean the same class. Coarse labels therefore name the classes bijectively.

Equivalence here means indistinguishability under $h$. It does not assert that the fine states are identical in every respect.

<a name="section-44-3"></a>

## 44.3 Hidden Magnitude

For EX05, take $X=\mathbb{R}$ and $h(x)=\operatorname{sign}(x)$. The fine variable is a signed quantity; its magnitude is $|x|$.

| Coarse label | Fiber         | What the label determines      |
|--------------|---------------|--------------------------------|
| −1           | $(-\infty,0)$ | The fine value is negative     |
| 0            | $\{0\}$       | The fine value is exactly zero |
| 1            | $(0,\infty)$  | The fine value is positive     |

Values 1/2 and 2 both receive label 1 while having different magnitudes. The zero fiber is a singleton, so this particular label does permit exact state recovery.

An unresolved magnitude has not ceased to exist in the fine description. It has become unavailable from this report alone. Nor does label 0 mean absence of a fine state: its fiber contains zero.

The fibers specify compatibility, not probability. They supply no equal-likelihood law over their members.

<!-- FIGURE_INSERT_BEGIN 11 -->

<a name="figure-11"></a>

### Figure 11. One report can hide a relevant difference

<img src="../images/plate-11.svg" alt="Figure 11. One report can hide a relevant difference. The full reading and scope follow this plate.">

For Chapter 44’s fine carrier $X=\mathbb R$, report only the sign $h(x)=\operatorname{sign}(x)$. Let the fine target be $G=\{x:|x|\le1\}$. $$ h:\mathbb R\longrightarrow\{-1,0,1\},\qquad -2\sim-\tfrac12\ (\text{same sign}),\qquad -2\notin G,\ -\tfrac12\in G. $$

**Reading the figure.** The shaded band identifies the target at the fine level. The arrows show what the coarse report retains. Different fine values may reach the same label even when one belongs to the target and the other does not.

**Scope.** The arrows depict selected points of infinite fibers; the boxes are realized coarse labels, not unique reconstructions. No probability distribution over compatible fine states is assumed.

\[Drawing: see [Figure 11](chapter-44.md#figure-11) in the PDF.\]

<!-- FIGURE_INSERT_END 11 -->

<a name="section-44-4"></a>

## 44.4 Which Properties Descend?

**[Result 44.4.1](chapter-44.md#section-44-4).** Let $G\subseteq X$ be a fine property or target set. Its membership is recoverable from $h$ exactly when it has one truth value throughout each fiber. Equivalently, there is a coarse subset $D\subseteq Y$ such that

$$
G=h^{-1}(D).
$$

Every inverse image of this form is a union of whole fibers. Conversely, if $G$ is a union of whole fibers, choose $D=h[G]$. Any state whose label lies in $D$ shares a fiber with a $G$-member and therefore belongs to $G$. Surjectivity makes $D$ unique.

For sign, the property $x>0$ descends, as does $x=0$. The target $|x|\leq1$ does not: 1/2 belongs and 2 does not, although their reports agree.

The obstruction concerns the target and grouping together. A description sufficient for identifying the positive side can be insufficient for testing a magnitude tolerance.

<a name="section-44-5"></a>

## 44.5 Some Compatible Cases and All Compatible Cases

**[Definition 44.5.1](chapter-44.md#section-44-5).** When $G$ cuts through a fiber, two useful coarse questions remain. Define

$$
\begin{aligned}
E_h(G)&=\{y:h^{-1}(\{y\})\cap G\ne\varnothing\},\\
A_h(G)&=\{y:h^{-1}(\{y\})\subseteq G\}.
\end{aligned}
$$

The first asks whether some compatible fine case satisfies $G$. The second asks whether all compatible fine cases satisfy $G$. Since the fibers are nonempty, $A_{h}(G)\subseteq E_{h}(G)$, and

$$
h^{-1}(A_h(G))\subseteq G
\subseteq h^{-1}(E_h(G)).
$$

These give, respectively, the largest union of whole fibers contained in $G$ and the smallest union of whole fibers containing $G$. Equality throughout occurs precisely when $G$ itself is such a union.

For $G=\{x:|x|\leq1\}$ under sign, $E_{h}(G)=\{-1,0,1\}$, while $A_{h}(G)=\{0\}$. Each sign has some representative in the tolerance band; only the zero label guarantees membership for every compatible representative.

Complementation exchanges the two readings:

$$
E_h(X\setminus G)=Y\setminus A_h(G),\qquad
A_h(X\setminus G)=Y\setminus E_h(G).
$$

A fiber has a member outside $G$ exactly when it is not wholly contained in $G$. It lies wholly outside $G$ exactly when it has no member in $G$.

Consequently, $E_{h}(G)$ and $E_{h}(X\setminus G)$ can overlap even though $G$ and its fine complement are disjoint. A nonzero sign label in the tolerance example admits both a small and a large magnitude. These are existential claims about different compatible cases, not a contradiction about one fine value.

<a name="section-44-6"></a>

## 44.6 Interpretation and Representative Choice

Assigning a meaning to a coarse label can clarify its role without separating its fine preimages. If $h(x)=h(x')$, every further function $j$ of the report alone satisfies $j(h(x))=j(h(x'))$.

Likewise, selecting one representative per fiber does not identify the actual fine state. Choosing 1 to represent every positive report reconstructs a positive value, but it recovers the original value only when that value was 1.

An interpretation may organize an inquiry, express a recoverable property, or connect the report to a task. Those contributions do not add new evidence discriminating members of a fiber. The full fine record already supports computing any defined function of it.

A probabilistic guess requires a law and an assessment criterion. A plausible representative is not thereby an exact reconstruction.

<a name="section-44-7"></a>

## 44.7 Supplementary Observations Can Restore Discrimination

Add $c:X\to Z$ and retain the combined report $(h(x),c(x))$. Its compatible set at $(y,z)$ is the intersection $h^{-1}(\{y\})\cap c^{-1}(\{z\})$. Exact recovery becomes possible when all realized intersections are singletons.

For real $x$, supplement sign by magnitude $m=|x|$. The realized pairs are

$$
\{(0,0)\}\ \cup\bigl(\{-1,1\}\times(0,\infty)\bigr),
\qquad x=\operatorname{sign}(x)|x|.
$$

The pair recovers every original real value. Pairs such as $(0,2)$ or $(1,0)$ are unrealized under this scheme.

The new observation has restored fine-state discrimination in the combined record. This success does not make the original sign-only report invertible.

Not every extra field helps. If $c=f\circ h$, it is constant on the existing fibers and splits none of them. Statistical correlation alone also falls short of a universal recovery guarantee.

More generally, $h_{1}$ refines $h_{2}$ when $h_{2}=k\circ h_{1}$ on their realized carriers, equivalently when every $h_{1}$-fiber lies inside one $h_{2}$-fiber. Sign and magnitude alone are incomparable: 1 and 2 share a sign but differ in magnitude, while 1 and −1 share magnitude but differ in sign. Their joint report refines both.

<a name="section-44-8"></a>

## 44.8 Hidden Transition States

Now retain EX05’s separate finite model:

| Fine state $x$ | $F(x)$ | $h(x)$ | $h(F(x))$ |
|----------------|--------|--------|-----------|
| $a$            | $b$    | 0      | 1         |
| $b$            | $b$    | 1      | 1         |
| $c$            | $d$    | 1      | 2         |
| $d$            | $d$    | 2      | 2         |

Its fibers are $\{a\}$, $\{b,c\}$, and $\{d\}$. The problematic merge is $b$ with $c$. Their current reports agree, but their next reports differ.

A deterministic next-label rule would have to assign both 1 and 2 to the same input 1. The hidden distinction is therefore relevant to predicting the next report, even though the fine update $F$ itself is deterministic.

**[Definition 44.8.1](chapter-44.md#section-44-8).** One can still define the set-valued report

$$
\Gamma(y)=\{h(F(x)):h(x)=y\},
\qquad
\Gamma(0)=\{1\},\ 
\Gamma(1)=\{1,2\},\ 
\Gamma(2)=\{2\}.
$$

This is a well-defined function into the nonempty subsets of $Y$. It is not a single-successor function $Y\to Y$. It records possible next labels from some compatible fine states and supplies no branching probabilities.

<a name="section-44-9"></a>

## 44.9 Why Valid Steps Need Not Join

The sequence $0\to1\to2$ passes the separate $\Gamma$-step tests. Its first edge has fine witness $a\to b$; its second has witness $c\to d$.

Those witnesses do not join. The only fine start with label 0 is $a$, and its full continuation is $a\to b\to b\to\cdots$. Its reports are $0\to1\to1\to\cdots$. Reaching the middle label through $b$ does not permit switching to $c$ merely because they share a label.

Thus individually valid existential statements about adjacent steps can overstate the possible whole sequences. The lost information concerns which fine state is reached at the shared intermediate report.

Knowing that the present label 1 was immediately preceded by label 0 narrows the current compatible set to $\{b\}$. The current label alone leaves $\{b,c\}$. Retained history can therefore change a prediction, a subject developed further in [Chapter 46](chapter-46.md).

<a name="section-44-10"></a>

## 44.10 Changing the Partition Changes the Question

On the same four fine states, define $k(a)=k(b)=0$ and $k(c)=k(d)=1$. Its two fibers remain internally invariant under $F$, so its next label always equals its present label.

This two-label report has an exact deterministic evolution, while the preceding three-label report does not. Counting labels alone cannot assess predictive adequacy.

The partitions are incomparable. The new report merges $a$ with $b$, which $h$ separates; $h$ merges $b$ with $c$, which $k$ separates. The new report predicts its own different labels and does not replace $h$ for every question.

If the original next-$h$-label question must be retained, one remedy is to split $\{b,c\}$. Whether a proposed refinement is sufficient should be checked against that question and the update rule.

<a name="section-44-11"></a>

## 44.11 What the Loss Claim Establishes

Aggregation identifies which distinctions a report leaves unresolved. It does not by itself establish physical destruction of those distinctions, a probability distribution over them, or intrinsic randomness of their evolution.

For an intended use, record the fibers, the properties constant on them, any mixed fibers relevant to a decision, and any supplementary observations. Keep some-compatible-case claims separate from all-compatible-case claims, and check that witnesses required across a sequence can belong to one fine history.
