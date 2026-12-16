[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 1002](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=1002) · [Previous](reference-appendices.md) · [Next](appendix-b.md)

# APPENDIX A The Compact Atlas of Opposites

<a name="section-a-1"></a>

## A.1 Reading an entry

This atlas records several structures that can occur under the language of opposition. It does not assume that they partition every possible case. One case can support several descriptions, and a proposed application can remain unclassified.

Read each entry with its carrier, respect, test, example, and limitation. The respect identifies what is being compared: membership, orientation, argument position, restoration, change in an observable, or a requirement within a task. A formula applies to the objects and interpretation declared beside it.

The definitions and stated formal consequences below concern those declared structures. The finite examples are constructed controls. Applying an entry to physical events, ordinary words, or practical decisions requires further grounds connecting the representation to that subject.

Chapter references lead to fuller arguments. EX labels identify the book’s shared worked cases. Context-dependent reuse of a letter does not identify the objects it names in different entries.

<a name="section-a-2"></a>

## A.2 Denial, complement, and the four classical profiles

For classical predicates on a fixed nonempty carrier $X$, let $A$ and $B$ be their extensions. Define exclusion $E$ and coverage $C$ by

$$
E:\ A\cap B=\varnothing,
\qquad
C:\ A\cup B=X.
$$

The four disjoint membership regions are

$$
A\setminus B,\quad B\setminus A,\quad
A\cap B,\quad X\setminus(A\cup B).
$$

They record $A$-only, $B$-only, both, and neither. Every admitted case occupies exactly one region under a complete classical assignment.

The table uses EX01’s $X=\{a,b,c,d\}$ throughout:

| Profile                           | $E$ | $C$ | Constructed extensions       | Decisive occupied regions   |
|-----------------------------------|-----|-----|------------------------------|-----------------------------|
| Complementary                     | Yes | Yes | $A=\{a,b\}$; $B=\{c,d\}$     | No both or neither case     |
| Contrary                          | Yes | No  | $A=\{a\}$; $B=\{b\}$         | $c$ and $d$ are neither     |
| Subcontrary, or overlapping cover | No  | Yes | $A=\{a,b,c\}$; $B=\{b,c,d\}$ | $b$ and $c$ are both        |
| Overlap and gap                   | No  | No  | $A=\{a,b\}$; $B=\{b,c\}$     | $b$ is both; $d$ is neither |

Exclusion licenses both membership-to-nonmembership implications: $A(x)$ implies not $B(x)$, and $B(x)$ implies not $A(x)$. Coverage licenses both nonmembership-to-membership implications: not $A(x)$ implies $B(x)$, and not $B(x)$ implies $A(x)$.

A both-witness defeats exclusion; a neither-witness defeats coverage. Thus the four profiles have four, two, two, and none of these four universal implications respectively. Their names add no requirement that both categories contain a member. For example, $\varnothing$ and $X$ are complementary within $X$.

**Denial and predicate complement.** Negating the claim $P(x)$ produces a claim. Forming $X\setminus A$ produces a predicate extension. Under classical semantics they correspond pointwise, but neither operation selects a unique opposite object to $x$. The complement of $\{a\}$ is every other admitted object, not one specially paired counterpart.

If only $E_{0}\subseteq X$ is eligible for a feature, take presence as $A\cap E_{0}$ and its complement within $E_{0}$ as $E_{0}\setminus A$. Cases outside that carrier require an explicit interpretation of inapplicability. Unknown membership supplies neither a positive nor a negative assignment.

These four profiles exhaust the two Boolean questions $E$ and $C$. They do not exhaust kinds of opposition. Restricting the carrier can change the profile: EX01 restricted to $\{a,c\}$ makes $\{a\}$ and $\{c\}$ complementary without changing their original markings.

See Chapters 4, 11–14, 19, and 129; EX01.

<a name="section-a-3"></a>

## A.3 Scales, grades, and directional reversal

| Kind                 | Carrier and formal test                                                                  | Example and principal limit                                                        |
|----------------------|------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| Threshold polarity   | An observable $q:X\to\mathbb{R}$ with declared category boundaries                       | The realized intermediate values determine gaps and overlaps                       |
| Graded membership    | A specified function $\mu:X\to[0,1]$, with declared combining operations                 | An interior grade is not automatically a probability or an unknown truth value     |
| Directional reversal | A real vector space with $v\mapsto-v$, or positions reflected about a declared reference | Exact vector reversal preserves magnitude; zero is fixed and has no unit direction |

For inclusive lower and upper categories, write

$$
L_\ell=\{x:q(x)\leq\ell\},\qquad
H_u=\{x:q(x)\geq u\}.
$$

If $\ell<u$, they are disjoint; a gap exists only if some admitted $q$-value lies strictly between the thresholds. If $\ell=u$, they cover $X$ and overlap exactly where $q=\ell$ is realized. If $\ell>u$, they cover $X$ and overlap only if the shared interval $[u,\ell]$ is realized. Threshold order alone does not populate an interval.

On $\{-2,-1,0,1,2\}$, the categories $q\leq-1$ and $q\geq1$ leave 0 in neither. The categories $q\leq0$ and $q\geq0$ place 0 in both. The underlying scale has not changed.

For grades, standard negation $n(t)=1-t$ fixes 1/2. With min/max as conjunction/disjunction, combining that grade with its negation gives 1/2 under both operations, not Boolean values 0 and 1. A crisp threshold produces a different membership question; it does not recover all information in the original grade.

For positions on a real line, reflection about $o$ is $p\mapsto2o-p$ and fixes $o$. The reference belongs to the construction. On a restricted carrier, the reflected target must also be admitted. An orthogonal direction is not generally the reversed direction.

See Chapters 4–6, 18, 21.1, and 64–65.

<a name="section-a-4"></a>

## A.4 Inverses, involutions, and numerical reciprocity

| Kind                       | Carrier and test                                                                         | What the test establishes                                            |
|----------------------------|------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| Two-sided function inverse | $f:X\to Y$ and $g:Y\to X$ with $g\circ f=\mathrm{id}_{X}$ and $f\circ g=\mathrm{id}_{Y}$ | Recovery on both complete declared carriers                          |
| Involution                 | $I:X\to X$ with $I^{2}=\mathrm{id}_{X}$                                                  | Return after two applications; fixed points remain possible          |
| Positive reciprocal        | $\rho(x)=1/x$ on positive dimensionless reals                                            | An involution fixing 1; its logarithmic representation is reflection |

A total function has a two-sided inverse exactly when it is bijective. Recovering one selected input is insufficient. A restricted inverse needs the restricted domain and codomain stated; an expression outside its domain is not a failed recovery experiment.

An arbitrary bijection need not be an involution. Chapter 130’s composition of two self-undoing operations gives a three-cycle when they do not commute. Under that chapter’s assumptions, their composition is involutive exactly when they commute.

EX03 makes fixed-point qualifications concrete. Encode $H=\{0,1\}^{6}$ from bottom line to top line, with 0 for yin and 1 for yang for these calculations. Define

$$
C(x_1,\ldots,x_6)=(1-x_1,\ldots,1-x_6),\qquad
R(x_1,\ldots,x_6)=(x_6,\ldots,x_1).
$$

Both operations are involutions on all 64 words. $C$ has no fixed point and gives 32 two-state orbits. $R$ has eight fixed points and 28 two-state orbits. Reversal therefore does not partition the entire carrier into distinct pairs.

Bit complementation here acts on words, or on their occupied line positions. It is not complementing a subset of the 64-word carrier. The choice of carrier prevents those operations from being conflated.

For EX04,

$$
\rho(x)=1/x,\qquad \log\rho(x)=-\log x,
\qquad x>0.
$$

The pair 4 and 1/4 is symmetric in logarithmic distance from the fixed point 1, while ordinary distances from 1 differ. Zero is excluded. Extending endpoint labels does not supply a rule for multiplying zero by infinity. Dimensioned quantities require an appropriate normalization before this dimensionless model is applied.

See Chapters 21–27, 114, 130, and 132; EX03–EX04.

<a name="section-a-5"></a>

## A.5 Converse, mutuality, duality, and orthogonal complement

| Kind                  | Carrier and test                                                                 | Example and common confusion                                                             |
|-----------------------|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| Relational converse   | $R\subseteq X\times Y$; $R^{\smile}(y,x)$ holds exactly when $R(x,y)$ holds      | The same pairing is redescribed with exchanged positions; no reversed event follows      |
| Relational mutuality  | On a common carrier, both $R(x,y)$ and $R(y,x)$ hold                             | This is an additional condition on $R$, not a consequence of taking its converse         |
| A specified duality   | A declared correspondence transports one structure or operation into another     | The correspondence and transported laws must be supplied; the label alone proves nothing |
| Orthogonal complement | For subspace $M$, $M^{\perp}$ contains vectors orthogonal to every member of $M$ | It is a subspace construction, not the set complement of $M$                             |

Converse always satisfies $(R^{\smile})^{\smile}=R$, including for empty or symmetric relations. The converse of a bijection’s graph is the graph of its inverse. An arbitrary relation still has a converse when it supplies no two-sided function inverse on the declared carriers.

In a completed transfer, $\operatorname{Sends}(\text{Mira},\text{Sol},m,e)$ and the defined converse description $\operatorname{Receives}(\text{Sol},\text{Mira},m,e)$ concern the same message and event. $\operatorname{Sends}(\text{Sol},\text{Mira},m,e)$ asserts a different transfer. Argument positions are distinct; whether their bearers may coincide depends on the declared relation. Roles do not divide persons into permanent kinds.

One precise duality from [Chapter 65](chapter-65.md) uses standard grade negation $n(t)=1-t$. A conjunction $T$ determines its dual disjunction by

$$
S(u,v)=1-T(1-u,1-v).
$$

For $T=\min$, $S=\max$. This relates binary operations through a specified unary map. It does not say that the two input grades $u$ and $v$ are themselves opposite, or that every Boolean law survives.

For the usual inner product on $\mathbb{R}^{2}$, the $x$-axis has the $y$-axis as its orthogonal complement. Their intersection contains the zero vector, their union omits $(1,1)$, and their vector sum is all of $\mathbb{R}^{2}$. Thus direct-sum decomposition is not the exclusion-and-coverage test for two predicate extensions.

The vectors $(1,0)$ and $(0,1)$ are orthogonal, but neither is the negative of the other. Distinctness, linear independence, orthogonality, and reversal require their respective tests.

See Chapters 11.7–11.8, 15, 21, 65.2–65.3, 66.4, and 126; EX19.

<a name="section-a-6"></a>

## A.6 Opposed effects, conflict, contribution, and repair

| Kind                       | Declared task and test                                                                                    | Constructed example or limit                                                               |
|----------------------------|-----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| Opposed effects            | At a common admitted start, the changes in a real observable have strictly opposite signs                 | Increasing and decreasing that observable need not undo one another                        |
| Incompatible requirements  | For feasible configurations $K$ and goals $G_{1},G_{2}$, $K\cap G_{1}\cap G_{2}=\varnothing$              | Incompatibility depends on the shared constraints, participants, and time                  |
| Functional complementarity | In a fixed background, neither contribution alone meets the chosen goal, while their joint provision does | This local pattern does not establish global necessity of the named contributors           |
| Functional counteraction   | A permitted change addresses a specified departure from a target under retained constraints               | A fitting endpoint does not by itself establish a permitted path or preferred intervention |

For opposed effects, take $q(x)=x$ on $\mathbb{R}$ and admissible updates $p(x)=x+2$ and $m(x)=x-1$. Their changes are +2 and −1. Both composition orders instead give $x+1$, so opposite signs do not establish inverse operations.

For functional complementarity, let two binary contributions have goal $g(a,b)=ab$. Then $g(0,0)=g(1,0)=g(0,1)=0$ and $g(1,1)=1$. This is a stipulated goal model. It makes no empirical claim that any particular virtues, persons, or resources have this dependence in every setting.

For repair, EX06 has target conditions $a\geq1$, $b\geq1$, $a\leq2b$, and $a+b\leq R$, starting at $(3,1)$. At $R=4$, keeping $a=3$ blocks addition to $b$ alone because the needed total is at least 9/2. Reducing $a$ alone gives the fitting endpoint $(2,1)$. Changing both variables is not necessary. Whether that reduction is available or preferable requires the repertoire and evaluative criteria.

An opposition of effects, a conflict of requirements, and useful joint contribution can coexist in one undertaking. None is a universal inference from the others. Separate participants’ opposed actions can be jointly feasible; effects on one variable can leave other consequences unresolved.

See Chapters 5, 7, 100–104, and 131; EX06.

<!-- FIGURE_INSERT_BEGIN 105 -->

<a name="figure-105"></a>

### Figure 105. Opposed changes are not necessarily inverse actions

<img src="../images/plate-105.svg" alt="Figure 105. Opposed changes are not necessarily inverse actions. The full reading and scope follow this plate.">

Two updates change the same scalar observable in opposite directions. Yet their magnitudes differ, so performing both does not restore the original state. $$ q(x)=x,\quad p(x)=x+2,\quad m(x)=x-1,\qquad q(p(x))-q(x)=2,\quad q(m(x))-q(x)=-1. $$

**Reading the figure.** Opposite signs in a selected effect establish a comparison of effects, not a two-sided inverse. Equal-and-opposite increments would have been a different hypothesis.

**Scope.** Appendix A.6, the constructed $+2$ and $-1$ control. Domain $\mathbb{R}$, total translations, common observable $q(x)=x$. No conclusion follows about practical or ethical counteraction outside this model.

\[Drawing: see [Figure 105](appendix-a.md#figure-105) in the PDF.\]

<!-- FIGURE_INSERT_END 105 -->

<a name="section-a-7"></a>

## A.7 Context, configuration, and dynamics

The same named predicates can have different profiles at different cues. EX19 fixes $X=\{\text{Mira},\text{Sol}\}$ and stipulates every membership:

| Cue | Speaking $S$                 | Listening $L$                | Profile           |
|-----|------------------------------|------------------------------|-------------------|
| 1   | $\{\text{Mira}\}$            | $\{\text{Sol}\}$             | Complementary     |
| 2   | $\{\text{Mira},\text{Sol}\}$ | $\{\text{Mira},\text{Sol}\}$ | Overlapping cover |
| 3   | $\{\text{Mira}\}$            | $\{\text{Mira}\}$            | Overlap and gap   |
| 4   | $\varnothing$                | $\varnothing$                | Contrary          |

At cue three Mira is both and Sol is neither. These are constructed assignments, not physiological findings about simultaneous activities. Unknown or unreported memberships cannot be substituted for the stipulated negatives. Nor do the unary activities alone identify a transfer relation.

Dynamics add another question. In EX05,

$$
e_{n+1}=-ae_n,\qquad a>0,
\qquad |e_{n+1}|=a|e_n|.
$$

For a nonzero start, the sign alternates while magnitude decays, persists, or grows according as $a<1$, $a=1$, or $a>1$. The zero state is fixed. Alternating labels do not establish recurrence of the whole state or attraction to the center.

An atlas entry about a dynamic case should retain the state, observable, update, initial conditions, and status of its conclusion. A fixed point, an invariant set, a stability claim, and an attraction claim make different assertions. Their tests belong to the stated dynamics.

See Chapters 31, 38, 45, 50–53, 118, 126, and 128–129; EX05 and EX19.

<a name="section-a-8"></a>

## A.8 Status, limits, and unresolved entries

The formal tests above support conditional classifications. They do not prove that ordinary word pairs intrinsically belong to one class, that the listed families exhaust opposition, or that a fitting mathematical representation establishes a practical benefit.

An unresolved entry can retain the proposed kind, the known carrier and context, the missing information, and the next discriminating test. “Undetermined” is preferable to assigning a complement, inverse, or conflict without its conditions.

Keep observations separate from the interpretation of what was observed. Keep a source-supported reading separate from a new proposed application. Keep the witness when a result is compressed: $(2,1)$, a fixed point, a both-case, or a neither-case can prevent an entire family of mistaken inferences.

Use the atlas to select the next relevant question and the fuller chapter that can support it. The classification remains answerable to the case.\[A1\]

SOURCE NOTE

\[A1\] Entries condense the cited completed chapters and the shared EX01, EX03, EX04, EX05, EX06, and EX19 conditions. The coordinate-axis, opposite-increment, grade, and binary-goal controls are explicit mathematical checks or restatements of the declared models. No exhaustive taxonomy, traditional interpretation, empirical activity claim, or educational or practical effectiveness result is inferred from these constructions.
