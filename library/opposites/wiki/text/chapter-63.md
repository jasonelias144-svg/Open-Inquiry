[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 444](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=444) · [Previous](chapter-62.md) · [Next](chapter-64.md)

# CHAPTER 63 Boolean Logic: Negation and Composition

<a name="section-63-1"></a>

## 63.1 From a Digit to a Truth Value

Concepts · [Characteristic function](appendix-i.md#term-characteristic-function)

A binary word becomes a logical representation through an interpretation. Here the carrier of truth values is $\mathbb B=\{0,1\}$, with 0 interpreted as false and 1 as true. A valuation $\nu$ assigns these values to propositional letters and evaluates compound formulas by specified operations. The same printed digits can represent quantities elsewhere; their logical use depends on this assignment of roles.

Classical two-valued semantics says that each evaluated formula receives one of these two values under a fixed interpretation. It does not say that an investigator already knows which value it receives. Missing information about a proposition does not by itself assign the proposition the value 0, or introduce a third truth value.

A truth condition specifies when a formula holds. Its truth value records the result at a particular interpretation. For a predicate $P$ with extension $A\subseteq X$, the condition for $P(x)$ is $x\in A$. Evaluating that condition at a chosen $x$ gives 0 or 1. Distinct predicates may agree at that entity while differing elsewhere. Agreement of current values therefore does not establish agreement of truth conditions.

<a name="section-63-2"></a>

## 63.2 Negation and the Binary Operations

NOT is the function $n:\mathbb B\to\mathbb B$ that exchanges the two values.

| $p$ | $n(p)=\neg p$ |
|-----|---------------|
| 0   | 1             |
| 1   | 0             |

AND, OR, and XOR take two inputs from $\mathbb B$ and return one output in $\mathbb B$. AND requires both inputs; inclusive OR requires at least one; XOR requires exactly one. The material conditional is included for comparison.

| $p$ | $q$ | $p\wedge q$ | $p\vee q$ | $p\oplus q$ | $p\to q$ |
|-----|-----|-------------|-----------|-------------|----------|
| 0   | 0   | 0           | 0         | 0           | 1        |
| 0   | 1   | 0           | 1         | 1           | 1        |
| 1   | 0   | 0           | 1         | 1           | 0        |
| 1   | 1   | 1           | 1         | 0           | 1        |

In particular, OR allows the both case. XOR excludes it. Their relationship and the conditional’s definition can be written entirely with NOT, AND, and OR:

$$
p\oplus q=(p\land\neg q)\lor(\neg p\land q),
\qquad
p\to q=\neg p\lor q.
$$

These expressions denote functions of truth values. When their inputs are formulas, the valuation first supplies the constituent values and then applies the functions. Formula construction and value computation remain distinguishable steps.

<!-- FIGURE_INSERT_BEGIN 30 -->

<a name="figure-30"></a>

### Figure 30. Inclusive OR and exclusive OR

<img src="../images/plate-30.svg" alt="Figure 30. Inclusive OR and exclusive OR. The full reading and scope follow this plate.">

Keep the same sets $A$ and $B$. Only the operation changes. Inclusive OR includes the shared region; XOR removes it. $$ p\lor q=1\iff p=1\ \text{or}\ q=1\quad(\text{including both}),\qquad p\oplus q=(p\land\neg q)\lor(\neg p\land q). $$

**Reading the figure.** The diagrams hold the regions fixed while changing only which regions are admitted. Their different treatment of the overlap corresponds exactly to the last row of the truth table. A common two-input alphabet does not determine a common operation.

**Scope.** These are classical Boolean operations on the declared binary carrier, and the sets are their characteristic-function representation. Shading means membership in the output set, not probability or degree of belief.

\[Drawing: see [Figure 30](chapter-63.md#figure-30) in the PDF.\]

<!-- FIGURE_INSERT_END 30 -->

<a name="section-63-3"></a>

## 63.3 Laws and Their Declared Scope

Negation on $\mathbb B$ is an involution with no fixed point. Its complement laws and De Morgan laws are:

$$
\begin{aligned}
\neg\neg p&=p, &p\land\neg p&=0, &p\lor\neg p&=1,\\
\neg(p\land q)&=\neg p\lor\neg q,
&&\neg(p\lor q)=\neg p\land\neg q.
\end{aligned}
$$

**[Result 63.3.1](chapter-63.md#section-63-3).** Each equality holds for every assignment of the displayed inputs in $\mathbb B$. For example, a conjunction fails precisely when at least one input is 0; that is precisely when the disjunction of their negations is 1. This establishes the first De Morgan law through the truth conditions.

AND and OR are commutative and associative. They obey $p\wedge1=p$, $p\vee0=p$, $p\wedge0=0$, $p\vee1=1$, and idempotence $p\wedge p=p\vee p=p$. Both distributive laws hold:

$$
\begin{aligned}
p\land(q\lor r)&=(p\land q)\lor(p\land r),\\
p\lor(q\land r)&=(p\lor q)\land(p\lor r).
\end{aligned}
$$

Absorption gives $p\wedge(p\vee q)=p$ and $p\vee(p\wedge q)=p$. XOR instead satisfies $p\oplus p=0$ and $p\oplus0=p$. Thus repeated identical input has different effects under AND and XOR, despite their common input alphabet.

These are laws of the specified operations. Introducing intermediate numerical values requires defining operations on the enlarged carrier and checking the laws there. An extended range alone supplies no such guarantee.

<a name="section-63-4"></a>

## 63.4 Material Implication and Consequence

The table makes $p\to q$ true whenever $p$ is false. Consequently, a true material conditional alone establishes neither its antecedent nor its consequent. It also supplies no causal mechanism, practical instruction, or evidence about a particular subject.

Logical consequence asks about a collection of interpretations. Fix a nonempty class $K$ of valuations for the same propositional language. Then $\Gamma\models_K\varphi$ means that every valuation in $K$ making all premises in $\Gamma$ true also makes $\varphi$ true. In particular:

$$
\{p\}\models_K q
\quad\Longleftrightarrow\quad
\nu(p\to q)=1\text{ for every }\nu\in K.
$$

One true conditional is a value at one valuation. The displayed consequence requires its truth throughout the declared class. With all Boolean valuations admitted, $p$ does not entail an unrelated $q$: the assignment $p=1,q=0$ is a counterexample. The premises $p$ and $p\to q$ do entail $q$, since their simultaneous truth excludes every row with $q=0$. This is modus ponens.

If no valuation in $K$ satisfies all the premises, the consequence condition holds vacuously for every conclusion. That result identifies an empty set of satisfying cases; it does not provide evidence for arbitrary claims in an application.

<a name="section-63-5"></a>

## 63.5 Predicates as Characteristic Functions

Fix a nonempty entity carrier $X$. A subset $A\subseteq X$ determines its characteristic function $\chi_A:X\to\mathbb B$: it returns 1 exactly on members of $A$. For every $x\in X$:

$$
\begin{aligned}
\chi_{X\setminus A}(x)&=\neg\chi_A(x),\\
\chi_{A\cap B}(x)&=\chi_A(x)\land\chi_B(x),\\
\chi_{A\cup B}(x)&=\chi_A(x)\lor\chi_B(x),\\
\chi_{A\mathbin{\triangle}B}(x)&=\chi_A(x)\oplus\chi_B(x).
\end{aligned}
$$

**[Result 63.5.1](chapter-63.md#section-63-5).** Here $A\triangle B=(A\setminus B)\cup(B\setminus A)$ is symmetric difference. Each identity follows by evaluating the corresponding membership condition at the same entity. Intersection, for example, requires that both memberships hold there. Combining one entity’s membership in $A$ with another entity’s membership in $B$ does not establish shared membership.

**[Result 63.5.2](chapter-63.md#section-63-5).** Conversely, every function $f:X\to\mathbb B$ is the characteristic function of the unique subset $\{x\in X:f(x)=1\}$. Thus the power set $\mathcal P(X)$ and the collection $\mathbb B^X$ of such functions correspond bijectively, preserving the displayed operations. These claims also apply to infinite $X$; finite vectors require an additional finite ordering convention.

<a name="section-63-6"></a>

## 63.6 A Finite Representation with All Coordinates Retained

For $X=\{a,b,c,d\}$, choose the coordinate order $(a,b,c,d)$. Write $\Phi(A)=(\chi_{A}(a),\chi_{A}(b),\chi_{A}(c),\chi_{A}(d))$. With $A=\{a,b\}$ and $B=\{b,c\}$, the operations give:

| Object         | Extension in $X$ | Vector |
|----------------|------------------|--------|
| $A$            | $\{a,b\}$        | 1100   |
| $B$            | $\{b,c\}$        | 0110   |
| $X\setminus A$ | $\{c,d\}$        | 0011   |
| $A\cap B$      | $\{b\}$          | 0100   |
| $A\cup B$      | $\{a,b,c\}$      | 1110   |
| $A\triangle B$ | $\{a,c\}$        | 1010   |

The vector operations are componentwise. Coordinate order carries the identity of each entity; changing it requires permuting every vector consistently. No positional integer weights enter these set calculations. Reading the same strings as numerals introduces another interpretation and another arithmetic, as the preceding chapter demonstrated.

At $b$, both predicate values are 1. At $a$, their values differ. The predicates therefore agree in one evaluation while having distinct extensions. At $d$, both values are 0. These both and neither cases concern a pair of predicates, each evaluated classically; they introduce no extra individual truth value.

<a name="section-63-7"></a>

## 63.7 Complement Requires Exclusion and Coverage

The classical set complement is the function $N_{X}:\mathcal P(X)\to\mathcal P(X)$, defined by $N_{X}(A)=X\setminus A$. Its carrier is the collection of subsets of one fixed $X$. For $A,B\subseteq X$:

$$
B=N_X(A)
\quad\Longleftrightarrow\quad
A\cap B=\varnothing\ \text{ and }\ A\cup B=X.
$$

The forward direction follows from membership and its denial. Conversely, exclusion places every member of $B$ outside $A$, and coverage places every entity outside $A$ inside $B$. The two conditions determine the complement uniquely.

Writing $E$ for exclusion and $C$ for coverage yields all four arrangements on the same $X=\{a,b,c,d\}$:

| $A$         | $B$         | $E$ | $C$ | Relation in this fragment        |
|-------------|-------------|-----|-----|----------------------------------|
| $\{a,b\}$   | $\{c,d\}$   | 1   | 1   | Complementary                    |
| $\{a\}$     | $\{b\}$     | 1   | 0   | Contrary                         |
| $\{a,b,c\}$ | $\{b,c,d\}$ | 0   | 1   | Subcontrary                      |
| $\{a,b\}$   | $\{b,c\}$   | 0   | 0   | Neither exclusive nor exhaustive |

The contrary pair leaves $c,d$ outside both; the subcontrary pair shares $b,c$. The final pair shares $b$ and leaves $d$ outside both. Its classification makes no assertion of probabilistic independence. All four arrangements use the same two-valued membership logic.

The complement laws become $N_{X}(N_{X}(A))=A$, $A\cap N_{X}(A)=\varnothing$, and $A\cup N_{X}(A)=X$; De Morgan’s laws exchange set union and intersection. Also $N_{X}(\varnothing)=X$ and $N_{X}(X)=\varnothing$, so a complementary pair can have an empty pole.

On nonempty $X$, $N_{X}$ has no fixed point: an entity’s membership bit cannot equal its own negation. On the separate empty carrier, the sole subset $\varnothing$ is its own complement, although the other displayed set identities still hold.

Reference changes require corresponding operations. Restricting to $U\subseteq X$ preserves complement by the precise identity:

$$
(X\setminus A)\cap U=U\setminus(A\cap U).
$$

Both sides contain exactly the retained entities outside $A$. Complementing first relative to $X$ and then relative to some larger $Y$ can add entities from $Y\setminus X$, so that mixed operation need not restore $A$.

<a name="section-63-8"></a>

## 63.8 A Circuit Assembled from Four Gates

Consider three external input bits $s,p,q$. The selector $s$ determines which of $p,q$ reaches the sole external output $y$. Define the internal wires $n,u,v$ in dependency order:

$$
n=\neg s,\qquad
u=n\land p,\qquad
v=s\land q,\qquad
y=u\lor v.
$$

With one-input NOT and two-input AND/OR as primitive gates, this circuit uses one NOT, two ANDs, and one OR: four gates in total. Its complete evaluation is:

| $s$ | $p$ | $q$ | $n$ | $u$ | $v$ | $y$ |
|-----|-----|-----|-----|-----|-----|-----|
| 0   | 0   | 0   | 1   | 0   | 0   | 0   |
| 0   | 0   | 1   | 1   | 0   | 0   | 0   |
| 0   | 1   | 0   | 1   | 1   | 0   | 1   |
| 0   | 1   | 1   | 1   | 1   | 0   | 1   |
| 1   | 0   | 0   | 0   | 0   | 0   | 0   |
| 1   | 0   | 1   | 0   | 0   | 1   | 1   |
| 1   | 1   | 0   | 0   | 0   | 0   | 0   |
| 1   | 1   | 1   | 0   | 0   | 1   | 1   |

For $s=0$, $n=1$, $u=p$, and $v=0$, so $y=p$. For $s=1$, $n=0$, $u=0$, and $v=q$, so $y=q$. These two cases prove the selector rule for every input triple. The circuit is commonly called a two-to-one multiplexer; the name counts its two data inputs, while $s$ supplies a separate control input.

This is a combinational definition: outputs depend on the present inputs through an acyclic collection of gates. It contains no stored state or clock rule. Its gate count also states no physical delay or energy requirement.

<a name="section-63-9"></a>

## 63.9 What Composition Preserves

The same circuit can operate pointwise on three predicates with extensions $S,A,B\subseteq X$. Substituting their membership bits for $s,p,q$ gives an output predicate with extension:

$$
Y=((X\setminus S)\cap A)\cup(S\cap B).
$$

Outside $S$ it uses $A$-membership; inside $S$ it uses $B$-membership. This is the set operation represented by the composed circuit. Because each gate respects the characteristic-function correspondence, repeatedly substituting gate outputs preserves that correspondence for the whole finite circuit. For an arbitrary finite acyclic circuit, process its gates in dependency order; the same argument applies at each step.

Preserving a logical function differs from preserving all input information. The selector maps eight input triples to two possible output values, with four triples producing each value. Its single output cannot reconstruct the triple. An involutive NOT gate within a circuit does not make the entire circuit reversible.

The primitive operations also suffice to construct any Boolean function of finitely many input bits, allowing constants 0 and 1. For each input row where the desired output is 1, form a conjunction containing each input positively when that row has 1 and negated when it has 0. That conjunction recognizes exactly its own row. OR together these conjunctions; the result recognizes exactly the desired true rows. If there are none, use constant 0.

For zero inputs the function is a constant. This establishes expressibility, with at most $2^m$ such row terms for $m$ inputs. It does not establish that the resulting circuit is economical. Logical equivalence, circuit size, and physical implementation remain separate questions.

<a name="section-63-10"></a>

## 63.10 The Next Change of Carrier

Boolean negation exchanges two values; predicate complement exchanges two extensions relative to a declared field. Characteristic functions connect these operations exactly, and gate composition carries the connection through larger expressions. Independent predicates still support both and neither cases without abandoning classical evaluation.

Moving from $\{0,1\}$ to $[0,1]$ calls for a membership interpretation and explicit operations on that interval. The Boolean results provide a precise comparison: each proposed extension can be checked for the particular identities it retains.
