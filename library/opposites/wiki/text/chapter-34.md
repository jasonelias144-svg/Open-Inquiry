[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 239](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=239) · [Previous](chapter-33.md) · [Next](chapter-35.md)

# CHAPTER 34 Joint Constraints and Higher-Arity Relations

Accurate pairwise records can still omit a joint constraint. Every pair of values may occur in some allowed arrangement while a particular complete arrangement remains forbidden. The missing information concerns which values can occur together in one configuration.

This chapter makes that loss explicit, gives a test for when pairwise reconstruction is exact, and develops richer representations that retain the joint condition. The limitation belongs to the specified reduction; it is not a prohibition on every use of binary notation or network edges.

<a name="section-34-1"></a>

## 34.1 Arity and Argument Positions

An $m$-ary relation is a subset

$$
R\subseteq A_1\times\cdots\times A_m.
$$

Each argument position has its declared carrier and role. The carriers can coincide while the positions remain distinct. For a ternary relation, $R(a,b,c)$ states that the ordered triple belongs to $R$.

Arity counts argument places. It does not count truth values: membership of a given triple can remain an ordinary classical true-or-false claim. Nor does a three-place notation alone prove that the relation resists every description through pairs. That question needs a reconstruction test.

<a name="section-34-2"></a>

## 34.2 The Even-Parity Relation

Let $B=\{0,1\}$ and use three variable positions. A word such as 011 abbreviates $(0,1,1)$ in the order $x_{1},x_{2},x_{3}$. Define

$$
P=\{000,011,101,110\}
=\{x\in B^3:x_1\oplus x_2\oplus x_3=0\},
$$

where $\oplus$ is addition modulo two. These are exactly the assignments with an even number of ones.

| Word | Admitted by $P$? |
|------|------------------|
| 000  | Yes              |
| 001  | No               |
| 010  | No               |
| 011  | Yes              |
| 100  | No               |
| 101  | Yes              |
| 110  | Yes              |
| 111  | No               |

Any two bit values have exactly one completion in $P$. For example, fixing $x_{1}$ and $x_{2}$ requires $x_{3}=x_{1}\oplus x_{2}$. The corresponding rule holds when either other coordinate is left to be determined.

<a name="section-34-3"></a>

## 34.3 What the Pairwise Projections Record

**[Definition 34.3.1](chapter-34.md#section-34-3).** For a ternary $R$, define

$$
\begin{aligned}
R_{12}&=\{(a,b):\exists c\ R(a,b,c)\},\\
R_{13}&=\{(a,c):\exists b\ R(a,b,c)\},\\
R_{23}&=\{(b,c):\exists a\ R(a,b,c)\}.
\end{aligned}
$$

Each projection records pairs having some allowed completion. For parity, every pair value occurs, so

$$
P_{12}=P_{13}=P_{23}=B^2.
$$

Consider the forbidden assignment 001. Each of its pairs passes the corresponding projected test:

| Positions | Pair from 001 | An allowed witness in $P$ |
|-----------|---------------|---------------------------|
| 1,2       | $(0,0)$       | 000                       |
| 1,3       | $(0,1)$       | 011                       |
| 2,3       | $(0,1)$       | 101                       |

The witnesses differ. No single allowed triple realizes all three specified values together.

This does not mean that coordinate pairs cannot distinguish the words 000 and 001. Their first-and-third coordinate values differ, as do their second-and-third values. If all actual coordinate pairs of one identified state are retained, its coordinates can be reconstructed. The loss here concerns projected relation tables, which omit which combinations of pairs belong to one allowed triple.

<a name="section-34-4"></a>

## 34.4 Reconstruction from All Pairwise Tests

**[Definition 34.4.1](chapter-34.md#section-34-4).** Define the relation reconstructed from the three projections by

$$
J(R)=\{(a,b,c):(a,b)\in R_{12},\ (a,c)\in R_{13},\ (b,c)\in R_{23}\}.
$$

Always $R\subseteq J(R)$: every allowed triple witnesses each of its own projected pairs. Reconstruction can admit additional triples because its three tests can rely on different original witnesses.

**[Result 34.4.2](chapter-34.md#section-34-4).** Moreover, $J(R)$ has exactly the same three pairwise projections as $R$. Inclusion $R\subseteq J(R)$ gives one direction. In the other direction, every tuple admitted by $J(R)$ has each projected pair in the corresponding original table by definition.

**[Result 34.4.3](chapter-34.md#section-34-4).** It follows that $J(R)$ is the largest relation with those projections. Any other relation sharing them must pass the same three pair tests. Applying $J$ again adds nothing, since the projections have not changed.

For parity, $J(P)=B^{3}$. The reconstruction admits all four forbidden odd-parity assignments. The full cube and $P$ therefore give identical projection data and different joint relations. No procedure receiving only those data can always recover the original relation: the same input would require different answers.

<a name="section-34-5"></a>

## 34.5 When a Binary Conjunction Is Exact

**[Result 34.5.1](chapter-34.md#section-34-5).** The reconstruction gives an exact criterion. A ternary relation can be represented as

$$
R(a,b,c)\quad\Longleftrightarrow\quad
Q_{12}(a,b)\land Q_{13}(a,c)\land Q_{23}(b,c)
$$

using fixed binary conditions on the original variables precisely when $R=J(R)$.

For necessity, every pair projected from $R$ must satisfy its corresponding $Q$-condition. Hence every member of $J(R)$ satisfies all three $Q$-conditions and belongs to $R$. Together with $R\subseteq J(R)$, this gives equality. For sufficiency, use $R$’s own projections as the three binary conditions.

Parity fails this test. Since every pair occurs in $P$, each $Q$-condition in a proposed representation must allow every pair value. Their conjunction would then allow all of $B^{3}$.

Other relations pass. Requiring $x_{1}=x_{2}$ and $x_{2}=x_{3}$ gives the all-equal relation $Q=\{000,111\}$, which is recovered exactly from its pairwise equality tables. This is different from parity: 111 belongs to $Q$ and not $P$, while 011 belongs to $P$ and not $Q$. Neither condition implies the other. Conjoining pairwise equalities is therefore not a stronger or weaker version of the even-parity rule; it is an incomparable condition on the same carrier.

<a name="section-34-6"></a>

## 34.6 A Joint Opposition Lost under Projection

Let $F=B^{3}$ and let $O=F\setminus P$ be the odd-parity relation. The two sets are disjoint and exhaust the full assignment carrier. Yet $O$ also has every pairwise projection equal to $B^{2}$.

Thus $P$, $O$, and $F$ share the same three projected tables. Complementary joint alternatives have become indistinguishable under that description. For example,

$$
(F\setminus P)_{12}=B^2,
\qquad
B^2\setminus P_{12}=\varnothing.
$$

Complementing before projection and complementing afterward do not agree. The source complement concerns complete assignments; the target complement concerns coordinate pairs.

This is the fiber obstruction of [Chapter 29](chapter-29.md) at the level of relation descriptions. Projection merges distinct relations whose answer to a joint-membership question can differ. The discarded distinction cannot be restored by relabeling the projected data alone.

<a name="section-34-7"></a>

## 34.7 Pairwise Independence and Joint Dependence

Concepts · [Entropy](appendix-i.md#term-entropy)

The relation $P$ alone assigns no probabilities. Now choose the uniform distribution on its four assignments. Every bit is fair, and every pair value has probability one quarter because it has exactly one allowed completion. Every pair of bits is statistically independent.

The three bits are not mutually independent:

$$
\Pr(000)=\frac14
\neq\frac12\frac12\frac12=\frac18.
$$

Knowing two bits fixes the third. Conditioning on $x_{3}=0$ requires $x_{1}=x_{2}$; conditioning on $x_{3}=1$ requires $x_{1}\ne x_{2}$. Unconditional pairwise independence coexists with this conditional determination.

**[Definition 34.7.1](chapter-34.md#section-34-7).** For a finite random variable $Z$, define entropy in bits by

$$
H(Z)=-\sum_{z:\,p(z)>0}p(z)\log_2 p(z),
\qquad p(z)=\Pr(Z=z).
$$

Under the selected uniform law,

$$
H(X_i)=1,
\qquad H(X_i,X_j)=2\quad(i\ne j),
\qquad H(X_1,X_2,X_3)=2.
$$

Uniform sampling from $F$ has the same pairwise probability tables and joint entropy three bits. Even complete pairwise distributions therefore need not determine the joint distribution.

The sampling assumption matters. If 000 has probability one half and each other member of $P$ has probability one sixth, then $\Pr(X_{1}=1,X_{2}=1)=1/6$ while $\Pr(X_{1}=1)\Pr(X_{2}=1)=1/9$. Pairwise independence fails although the feasible relation is unchanged. Conditional determination also supplies no intervention interpretation without the additional modeling conditions of [Chapter 33](chapter-33.md).

<a name="section-34-8"></a>

## 34.8 A Hyperedge Needs Its Joint Rule

A constraint hyperedge can associate one rule with the scope $\{x_{1},x_{2},x_{3}\}$. To retain $P$, attach the parity predicate or its allowed-tuple table to that scope. Incidence with three variables alone does not identify the admissible assignments: the full-cube rule and the parity rule have the same scope.

A constraint node can record the same content. It is an object representing the constraint, with links identifying its argument positions and an attached rule specifying which assignments pass. Such a node is not thereby an additional physical participant.

The correspondence is faithful when scope, roles, and the joint rule are retained. Parity happens to be symmetric under permutations of its positions; arbitrary relations need not be. General representations must preserve the argument roles rather than relying on that special symmetry.

<a name="section-34-9"></a>

## 34.9 Binary Links with a Shared Auxiliary Record

One can also encode $P$ through binary links in an enlarged description. Introduce the nonempty record carrier $W=P$. A record $w\in W$ contains one complete allowed triple, with coordinates $w_{1},w_{2},w_{3}$. Define

$$
L_i\subseteq B\times W,
\qquad
L_i(v,w)\Longleftrightarrow v=w_i,
\qquad i=1,2,3.
$$

Then

$$
\begin{aligned}
&P(x_1,x_2,x_3)\\
&\quad\Longleftrightarrow
\exists w\in W\,
\bigl[L_1(x_1,w)\land L_2(x_2,w)\land L_3(x_3,w)\bigr].
\end{aligned}
$$

An allowed triple supplies its own record as witness. Conversely, one record linked to all three values has exactly those coordinates and belongs to $P$. The encoding is exact. The link index retains the coordinate role, including when several coordinates share a value.

The shared witness is essential. If each link can choose a separate record, the values $0,0,1$ pass: some record has first coordinate zero, some has second coordinate zero, and some has third coordinate one. No one allowed record has all three values.

The joint information has been retained in $W$ and its coordinate links. It has not been reconstructed from the original pairwise projections. Binary links after adding a carrier of complete allowed records are different from binary constraints among the three original bits.

<a name="section-34-10"></a>

## 34.10 Binary Operations and Grouped Inputs

The equation $x_{3}=x_{1}\oplus x_{2}$ already defines $P$ through a binary operation. Its operation takes two inputs, while the equation relates three original variable positions. This is entirely compatible with failure of the pairwise-projection reconstruction.

Likewise, introducing a parity bit $w$ with $w=x_{1}\oplus x_{2}\oplus x_{3}$ and requiring $w=0$ preserves the condition only because the defining equation remains. Fixing an otherwise unrelated $w$ to zero would not constrain the original bits.

Grouping $(x_{1},x_{2},x_{3})$ as one input object also permits a binary relation between that object and another value. The grouped object’s carrier already retains all three coordinates. Such encodings can be useful and exact; their extra structure must remain part of the comparison.

The proved limitation concerns conjunctions of fixed pair conditions on the original variables. It does not prohibit every formula built from binary operators, Boolean combinations, or auxiliary objects.

<a name="section-34-11"></a>

## 34.11 Joint Resources and the Next Compatibility Question

A resource constraint gives another example. Let three binary requests share a budget of two units:

$$
R_{\mathrm{budget}}
=\{x\in B^3:x_1+x_2+x_3\leq2\}.
$$

Here addition counts ordinary integer units. Every pair of requests is admitted with the remaining request set to zero, so all pairwise projections are $B^{2}$. Yet 111 is forbidden. Pairwise feasibility does not establish feasibility of the simultaneous three-request configuration.

The representation questions are now precise. Which original variables and joint assignments are being described? Which projections, rules, or auxiliary carriers are retained? Does reconstruction recover the original condition, or add arrangements that it excluded?

Joint feasibility asks whether the retained pairwise requirements can all be satisfied at once. When their preferred settings conflict, optimization introduces a separate objective. This differs from discarding a known joint constraint in representation; each question requires its complete configuration and relevant conditions.
