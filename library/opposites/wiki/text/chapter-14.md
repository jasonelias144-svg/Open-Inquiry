[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 110](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=110) · [Previous](chapter-13.md) · [Next](chapter-15.md)

# CHAPTER 14 Classifying Classical Predicate Pairs

The four regions describe how two predicates distribute their memberships. Exclusion and coverage ask two global questions about that distribution. Combining their answers gives a compact classification: complementary, contrary, subcontrary, or neither-exclusive-nor-exhaustive.

The classification is complete for those two questions. Its usefulness depends on retaining what the answers mean, which cases they concern, and which further questions remain open.

<a name="section-14-1"></a>

## 14.1 The Two Flags and Their Four Combinations

Concepts · [Alternative](appendix-i.md#term-alternative) · [Coverage](appendix-i.md#term-coverage) · [Exclusion](appendix-i.md#term-exclusion)

Fix a nonempty carrier $X$, a common context, and two classical predicates $P,Q$ with extensions $A,B\subseteq X$. Each predicate has a definite truth answer at every admitted case.

**[Definition 14.1.1](chapter-14.md#section-14-1).** Define the exclusion flag $E$ and coverage flag $C$ by

$$
E=1\iff A\cap B=\varnothing,
\qquad
C=1\iff A\cup B=X.
$$

A zero records the failure of the corresponding condition. Thus $E=0$ requires a both witness, while $C=0$ requires a neither witness.

| $(E,C)$ | Chosen class name                | Descriptive reading              | Both region | Neither region |
|---------|----------------------------------|----------------------------------|-------------|----------------|
| $(1,1)$ | Complementary                    | Exclusive and exhaustive         | Empty       | Empty          |
| $(1,0)$ | Contrary                         | Disjoint alternatives with a gap | Empty       | Nonempty       |
| $(0,1)$ | Subcontrary                      | Overlapping cover                | Nonempty    | Empty          |
| $(0,0)$ | Neither-exclusive-nor-exhaustive | Overlap with a gap               | Nonempty    | Nonempty       |

Here *contrary* and *subcontrary* name the exact conditions in their rows. No additional assumption about scale, intensity, causal interaction, or value enters through those names. The descriptive readings remain available whenever the inherited vocabulary might obscure the test.

An exclusive pair can belong to either of the first two rows. Calling it contrary in this classification also asserts that coverage fails. Similarly, the subcontrary row asserts both coverage and an actual shared instance.

<a name="section-14-2"></a>

## 14.2 Definitions, Realizations, and Completeness

A class definition specifies conditions. A realization supplies a carrier and extensions satisfying them. Many different pairs can realize the complementary definition.

**[Result 14.2.1](chapter-14.md#section-14-2).** Each fixed, fully interpreted pair receives exactly one row of the table.

The proof is short. Under the retained classical interpretation, either $A\cap B=\varnothing$ or its denial holds. Likewise, either $A\cup B=X$ or its denial holds. Taking the two answers together places the pair in one displayed row. Two different rows disagree on at least one answer, so the same fixed pair cannot occupy both.

This argument needs no assumption that the flags vary freely. It establishes exhaustiveness and uniqueness of assignment. Whether every row has a realization within a selected collection of models is a further question.

For example, on a one-case carrier, overlap with a gap is impossible. Its both witness and neither witness must be different cases: one case cannot satisfy both predicates and also fail both in the same interpretation. Every pair on that carrier still receives a row; the fourth class has no realization there.

Additional constraints can exclude further rows. If the admitted pairs are required in advance to satisfy $B=X\setminus A$, only the complementary row remains. The four definitions continue to classify every admitted pair. Empty classes are omitted when a partition is required to have nonempty blocks.

<a name="section-14-3"></a>

## 14.3 Four Realizations on One Carrier

Use the common carrier

$$
X=\{a,b,c,d\}.
$$

The following are four separate assignments of extensions on that same carrier. Each row is its own model.

| Class                            | $A$         | $B$         | Both witnesses | Neither witnesses |
|----------------------------------|-------------|-------------|----------------|-------------------|
| Complementary                    | $\{a,b\}$   | $\{c,d\}$   | None           | None              |
| Contrary                         | $\{a\}$     | $\{b\}$     | None           | $c,d$             |
| Subcontrary                      | $\{a,b,c\}$ | $\{b,c,d\}$ | $b,c$          | None              |
| Neither-exclusive-nor-exhaustive | $\{a,b\}$   | $\{b,c\}$   | $b$            | $d$               |

The first assignment gives every case exactly one membership. In the second, the two predicates never hold together, while $c,d$ fall outside both. The third covers every case and shares $b,c$. The fourth retains both kinds of counterexample: $b$ defeats exclusion and $d$ defeats coverage.

**[Result 14.3.1](chapter-14.md#section-14-3).** All four combinations are therefore realizable on one common carrier, even with distinct, nonempty poles. This is an explicit realization result for the declared collection of pairs. It supplies no probability distribution over that collection.

The fourth assignment is a consistent classical model. Its predicates have separately declared extensions. At $b$, both predicates are true; at $d$, both are false. Neither case assigns a predicate both truth answers.

<a name="section-14-4"></a>

## 14.4 The Inferences Each Class Supports

The flags also determine two groups of universal implications. Exclusion is equivalent to each of

$$
P(x)\Rightarrow\neg Q(x),
\qquad
Q(x)\Rightarrow\neg P(x),
$$

holding for every $x\in X$. Coverage is equivalent to each of

$$
\neg P(x)\Rightarrow Q(x),
\qquad
\neg Q(x)\Rightarrow P(x),
$$

holding throughout $X$. These are implications evaluated in the declared interpretation.

| Class                            | Both exclusion implications | Both coverage implications |
|----------------------------------|-----------------------------|----------------------------|
| Complementary                    | Hold universally            | Hold universally           |
| Contrary                         | Hold universally            | Each has a counterexample  |
| Subcontrary                      | Each has a counterexample   | Hold universally           |
| Neither-exclusive-nor-exhaustive | Each has a counterexample   | Each has a counterexample  |

Failure of a universally quantified implication means that a counterexample exists. It need not fail at every case. A both witness defeats each exclusion implication. A neither witness defeats each coverage implication.

Thus, in the contrary example, knowing that $c$ is not in $A$ does not license placing it in $B$. In the subcontrary example, knowing that $b$ is in $A$ does not license excluding it from $B$.

The last row defeats these four particular universal implications. Other implications can still hold. For instance, on our nonempty four-case carrier, $A=B=\{a\}$ has overlap and a gap, yet $P(x)\Rightarrow Q(x)$ and its converse hold everywhere. A class record does not determine every inference available from the full interpretation.

<a name="section-14-5"></a>

## 14.5 What the Four-Region Map Retains

Recall the labeled regions

$$
R_{10}=A\setminus B,\quad
R_{01}=B\setminus A,\quad
R_{11}=A\cap B,\quad
R_{00}=X\setminus(A\cup B).
$$

The class is determined by the emptiness of $R_{11}$ and $R_{00}$. It leaves the occupancy of $R_{10}$ and $R_{01}$ open.

**[Result 14.5.1](chapter-14.md#section-14-5).** Consequently, a class is coarser than the occupied-region profile. On a sufficiently large carrier, the fifteen nonempty profiles divide among the four classes as follows:

$$
15=3+4+4+4.
$$

For complements, only $10$ and $01$ can occur, and at least one must occur because $X\ne\varnothing$. The three profiles are $\{10\}$, $\{01\}$, and $\{10,01\}$.

For contraries, $00$ must occur and $11$ must be absent. Each of $10,01$ is optional, giving four profiles. For subcontraries, $11$ is required and $00$ absent, again leaving two optional labels. In the last class, $11,00$ are both required and $10,01$ remain optional.

Even the occupied-region profile omits population sizes and case identities. The successive records answer different questions: the full regions say which cases occupy which cells; the profile says which cells are inhabited; the class says whether overlap and a gap occur.

The two-bit notation also needs its input attached. A case label $11$ means that this case satisfies both predicates. A pair-class record $(E,C)=(1,1)$ means that no case has label $11$ or $00$. The same digits encode different tests at different levels.

<a name="section-14-6"></a>

## 14.6 Population, Distinctness, and Complementarity

Concepts · [Complement](appendix-i.md#term-complement) · [Exclusion](appendix-i.md#term-exclusion)

**[Result 14.6.1](chapter-14.md#section-14-6) (G02).** Exclusion and coverage together are equivalent to relative complementation:

$$
A\cap B=\varnothing\ \text{ and }\ A\cup B=X
\quad\Longleftrightarrow\quad
B=X\setminus A.
$$

To see the forward direction, any member of $B$ must be outside $A$ by exclusion. Conversely, any case outside $A$ must belong to $B$ by coverage. The reverse direction follows directly from the definition of relative complement.

This theorem permits $A=X,B=\varnothing$, or the reverse assignment. Both are complementary. A requirement that both poles be populated must be added explicitly:

$$
A\ne\varnothing,
\qquad B\ne\varnothing.
$$

For a complementary pair, these additional conditions make the two poles a partition of $X$ into two nonempty blocks. Without them, the nonempty region partition can have just one block.

Distinctness is another question. On nonempty $X$, complements must be distinct: if $A=B$, exclusion would make both empty, contradicting coverage. The other three classes allow equal extensions:

$$
A=B=\varnothing\quad\text{is contrary};
$$ $$
A=B=X\quad\text{is subcontrary};
$$ $$
A=B=\{a\}\quad\text{has overlap and a gap on our four-case carrier}.
$$

These are valid classifications under the declared definitions. A substantive application can impose distinctness or a particular intended contrast as additional requirements.

The fields are therefore separately stated, although some constrain others. Either overlapping class already guarantees that both poles are populated, because a shared witness belongs to each. A record should retain such implications rather than presume that every field varies freely.

<a name="section-14-7"></a>

## 14.7 How the Class Depends on the Carrier

Return to $A=\{a,b\},B=\{b,c\}$ on $X=\{a,b,c,d\}$. Restrict both extensions to a nonempty subset $V$, keeping every retained membership unchanged.

| Retained carrier $V$ | Both region | Neither region | Restricted class                 |
|----------------------|-------------|----------------|----------------------------------|
| $\{a,c\}$            | Empty       | Empty          | Complementary                    |
| $\{a,c,d\}$          | Empty       | $\{d\}$        | Contrary                         |
| $\{a,b,c\}$          | $\{b\}$     | Empty          | Subcontrary                      |
| $X$                  | $\{b\}$     | $\{d\}$        | Neither-exclusive-nor-exhaustive |

One original assignment supplies all four classes on explicitly different carriers. The whole-carrier result remains correct.

Under restriction, a flag already equal to one remains one. A zero can become one when every corresponding counterexample is removed. The reverse preservation holds for counterexamples under membership-preserving enlargement: an old both witness still defeats exclusion, and an old neither witness still defeats coverage.

Accordingly, a class name belongs with its carrier, predicate interpretations, and references. Reinterpreting a predicate or changing the case assignments is another operation. The record should identify which change produced a new classification.

Complementarity on one declared carrier also does not establish a permanent relation between two ordinary words across all contexts. A wider claim needs the wider range and an argument covering it.

<a name="section-14-8"></a>

## 14.8 Which Operations the Summary Can Predict

Exchanging the predicate positions preserves the class. Intersection and union are unchanged by the exchange, although the first-only and second-only regions trade places.

Complementing one predicate requires finer information. Compare two contrary pairs on the same four-case carrier:

$$
\text{Pair I: }A=B=\varnothing;
\qquad
\text{Pair II: }A=\{a\},\ B=\{b\}.
$$

Replace $B$ by $X\setminus B$ in each pair. Pair I becomes $\varnothing,X$, which is complementary. Pair II becomes $\{a\},\{a,c,d\}$, which overlaps at $a$ and leaves $b$ uncovered. It belongs to the fourth class.

The same operation on the same initial class has produced two different classes. The initial flags alone cannot determine the result.

The full occupied-region profile can. Complementing the second predicate changes a case label $(i,j)$ into $(i,1-j)$. The old first-only region becomes the new both region; the old second-only region becomes the new neither region. Those are precisely the occupancy facts the initial class omitted.

Compression should therefore be judged against the intended next question. The class retains enough information to predict its invariance under exchange. It retains less than is needed to predict every other transformation.

<a name="section-14-9"></a>

## 14.9 Why This Is Not Probabilistic Independence

The label neither-exclusive-nor-exhaustive asserts two existence facts: some case belongs to both extensions, and some case belongs to neither. Statistical independence asks a different question after a probability model has been supplied.

**[Definition 14.9.1](chapter-14.md#section-14-9).** For a finite illustration, assign weights $w(x)\geq0$ to the cases with $\sum_{x\in X}w(x)=1$. Define the probability of a subset by adding its weights. The events $A,B$ are independent exactly when

$$
\Pr(A\cap B)=\Pr(A)\Pr(B).
$$

Retain the same extensions $A=\{a,b\},B=\{b,c\}$. Compare two probability assignments:

| Assignment      | Weights at $(a,b,c,d)$ | $\Pr(A\cap B)$ | $\Pr(A)\Pr(B)$ | Independent? |
|-----------------|------------------------|----------------|----------------|--------------|
| Equal weights   | $(1/4,1/4,1/4,1/4)$    | $1/4$          | $1/4$          | Yes          |
| Unequal weights | $(1/8,3/8,1/8,3/8)$    | $3/8$          | $1/4$          | No           |

Both assignments give $\Pr(A)=\Pr(B)=1/2$. The shared region contains only $b$, whose weight differs. Every case has positive weight in both models. The carrier, extensions, occupied-region profile, and logical class are identical, while independence changes.

These are declared probability models, not empirical claims about frequencies or how the predicates were generated. The construction is enough to show that overlap with a gap does not determine independence.

Probability zero also needs care. If zero-weight cases are allowed, a region can be nonempty while its probability is zero. Its emptiness cannot then be inferred from zero probability alone. Under strictly positive weights on a finite carrier, every nonempty region has positive probability.

Three questions consequently retain separate tests: which flag combinations are realizable in a chosen model collection, which membership regions are populated in a specified pair, and whether two events factor under a specified probability assignment.

<a name="section-14-10"></a>

## 14.10 Using the Class Without Losing the Problem

Incomplete knowledge can leave the class unresolved. If exclusion is proved and coverage remains open, the candidate rows are complementary and contrary. There is no fifth logical row for uncertainty.

Conversely, verified both and neither witnesses already settle the fourth class, even if other memberships remain unknown. A class can be established while its finer region populations remain unsettled. The required evidence depends on the claim being made.

A usable record retains the carrier and context, the predicate interpretations, the two flags, their proofs or witnesses, and any finer information needed for the task. Population, distinctness, probability, goals, constraints, and transition rules enter where their respective questions require them.

In particular, a shared instance does not by itself establish conflict or cooperation. Those claims need the relevant constraints or contribution model. A complementary pair does not by itself establish that either pole is good, that alternating between them is desirable, or that a proposed action is available. Logical classification provides membership structure; practical judgment needs the further commitments and circumstances.

For an exercise, classify all four assignments in [Section 14.3](chapter-14.md#section-14-3) directly from their regions. Then identify which of the four displayed implications fails at each counterexample.

Next, replace $B$ by its complement in each assignment. Use the full region map to predict the new class before recomputing intersection and union.

Finally, compare the two probability assignments. Explain how changing the weights assigned to regions can change independence while preserving every membership answer and the pair’s class.
