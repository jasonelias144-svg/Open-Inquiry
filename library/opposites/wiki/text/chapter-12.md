[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 96](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=96) · [Previous](chapter-11.md) · [Next](chapter-13.md)

# CHAPTER 12 The Four Regions of a Predicate Pair

Two predicates give two membership questions about each admitted case. A case can satisfy the first only, the second only, both, or neither.

This chapter constructs those four regions and proves their coverage and disjointness. It then distinguishes the complete membership arrangement from summaries of it and from incomplete knowledge about where a case belongs.

<a name="section-12-1"></a>

## 12.1 Define the Four Regions

Concepts · [Signature](appendix-i.md#term-signature)

Fix a nonempty carrier $X$. Interpret two classical predicates $P,Q$ by extensions $A,B\subseteq X$, retaining the same case and declared context for their evaluation.

**[Definition 12.1.1](chapter-12.md#section-12-1).** Define:

| Region   | Set                   | Membership condition     |
|----------|-----------------------|--------------------------|
| $R_{10}$ | $A\setminus B$        | $P$ holds and $Q$ fails. |
| $R_{01}$ | $B\setminus A$        | $P$ fails and $Q$ holds. |
| $R_{11}$ | $A\cap B$             | Both hold.               |
| $R_{00}$ | $X\setminus(A\cup B)$ | Both fail.               |

The first digit records membership in $A$; the second records membership in $B$. A digit of $1$ means membership and $0$ means its failure.

Thus $10$ abbreviates the ordered pair $(1,0)$. It is a label for two answers, not a numerical score, probability, or judgment that one case is better than another.

The carrier in $R_{00}$ is essential. Neither means an admitted case outside both extensions. It does not include everything outside the inquiry’s domain.

The construction assumes that both predicates are applicable and classically interpreted on the admitted cases. An undefined or ineligible application requires the separate treatment introduced in [Chapter 10](chapter-10.md).

<!-- FIGURE_INSERT_BEGIN 1 -->

<a name="figure-1"></a>

### Figure 1. Four regions of a predicate pair

<img src="../images/plate-1.svg" alt="Figure 1. Four regions of a predicate pair. The full reading and scope follow this plate.">

For a carrier $X=\{a,b,c,d\}$ and predicates with extensions $A=\{a,b\}$ and $B=\{b,c\}$, every admitted bearer occupies exactly one membership region. $$ R_{10}=A\setminus B,\quad R_{01}=B\setminus A,\quad R_{11}=A\cap B,\quad R_{00}=X\setminus(A\cup B). $$

**Reading the figure.** The four panels record the four possible truth-value pairs for $P$ and $Q$. In this model, $a$, $c$, $b$, and $d$ respectively witness the four membership regions; the regions are disjoint and together cover the carrier.

**Scope.** [Chapter 12.1](chapter-12.md#section-12-1): classical two-predicate membership, complete on the stipulated carrier. No graded or three-valued interpretation is asserted. See also [Chapter 126](chapter-126.md).

\[Drawing: see [Figure 1](chapter-12.md#figure-1) in the PDF.\]

<!-- FIGURE_INSERT_END 1 -->

<a name="section-12-2"></a>

## 12.2 Every Case Belongs Somewhere

Take an arbitrary $x\in X$.

If $x\in A$, there are two possibilities for the second membership. When $x\in B$, it lies in $R_{11}$. When $x\notin B$, it lies in $R_{10}$.

If $x\notin A$, there are again two possibilities. When $x\in B$, it lies in $R_{01}$. When $x\notin B$, it lies in $R_{00}$.

**[Result 12.2.1](chapter-12.md#section-12-2).** The classical membership decisions exhaust the possibilities. Therefore every admitted case lies in at least one region:

$$
X=R_{10}\cup R_{01}\cup R_{11}\cup R_{00}.
$$

The proof uses an arbitrary case, not a list of examples. It applies to any carrier and extensions satisfying the stated assumptions, including an infinite carrier.

The four-counter example will illustrate the result. It is not the sole ground for this general coverage claim.

<a name="section-12-3"></a>

## 12.3 No Case Belongs to Two Regions

Distinct region labels differ in at least one digit.

Suppose a case belonged to two regions with different first digits. One membership would require $x\in A$; the other would require $x\notin A$.

If their first digits agree, their different second digits would instead require both $x\in B$ and $x\notin B$.

Neither combination is permitted under the fixed classical interpretation. Thus distinct regions are pairwise disjoint:

$$
R_{ij}\cap R_{kl}=\varnothing
\quad\text{whenever }(i,j)\ne(k,l).
$$

**[Result 12.3.1](chapter-12.md#section-12-3) (G01).** Together with coverage, this proves that every case belongs to exactly one of the four labeled regions.

We use the convention that a partition has nonempty blocks. Some of these four regions may be empty. The nonempty ones form a partition of $X$.

The complete four-place record retains the empty regions as well, because their emptiness carries information about the predicate pair.

Coverage of $X$ by the four regions should also be distinguished from coverage by $A$ and $B$. The regions always cover $X$; the two original extensions need not.

<a name="section-12-4"></a>

## 12.4 Four Named Witnesses

Return to the complete construction

$$
X=\{a,b,c,d\},\qquad
A=\{a,b\},\qquad B=\{b,c\}.
$$

Its regions are:

| Region   | Members | Named witness           |
|----------|---------|-------------------------|
| $R_{10}$ | $\{a\}$ | $a$ satisfies $P$ only. |
| $R_{01}$ | $\{c\}$ | $c$ satisfies $Q$ only. |
| $R_{11}$ | $\{b\}$ | $b$ satisfies both.     |
| $R_{00}$ | $\{d\}$ | $d$ satisfies neither.  |

All four regions are populated. Their union is $X$, and no counter appears in two rows.

The both witness $b$ and the neither witness $d$ are different cases. Their coexistence in the model gives no case contradictory membership answers.

**[Result 12.4.1](chapter-12.md#section-12-4).** Realizing all four regions requires at least four distinct cases, because each case occupies exactly one region. This construction attains that minimum.

It does not follow that every predicate pair has four witnesses. For example, complementary extensions have empty both and neither regions.

If $A=\varnothing$ and $B=X$, only $R_{01}$ is populated. The resulting partition has one block, while the labeled record still has four places.

<a name="section-12-5"></a>

## 12.5 Recover the Extensions and Count Cases

The region record retains enough information to reconstruct the original extensions:

$$
A=R_{10}\cup R_{11},\qquad
B=R_{01}\cup R_{11}.
$$

It also gives

$$
X\setminus A=R_{01}\cup R_{00},
\qquad
X\setminus B=R_{10}\cup R_{00}.
$$

The unions combine disjoint regions. In the four-counter model, $\{a\}$ together with $\{b\}$ recovers $A$; $\{c\}$ together with $\{b\}$ recovers $B$.

For finite $X$, let $n_{ij}=|R_{ij}|$, the number of cases in that region. Then

$$
|X|=n_{10}+n_{01}+n_{11}+n_{00},
$$

$$
|A|=n_{10}+n_{11},\qquad
|B|=n_{01}+n_{11},
$$

and

$$
|A\cup B|=n_{10}+n_{01}+n_{11}.
$$

**[Result 12.5.1](chapter-12.md#section-12-5).** The shared cases appear in each separate predicate count, but only once in the union count. Consequently, for these finite counts,

$$
|A\cup B|=|A|+|B|-|A\cap B|.
$$

The named witnesses preserve more than these numbers. A count record can say how many cases occupy each region while leaving their identities unknown.

Even counts can exceed what a question needs. Knowing whether a region is populated may suffice for an overlap test, while a question about which counter needs attention requires the actual members or their individual labels.

<a name="section-12-6"></a>

## 12.6 Which Membership Patterns Occur?

Concepts · [Profile](appendix-i.md#term-profile) · [Signature](appendix-i.md#term-signature)

**[Definition 12.6.1](chapter-12.md#section-12-6).** Define the membership indicator $\mathbf1_A(x)$ to be $1$ when $x\in A$, and $0$ otherwise. Define $\mathbf1_B$ in the same way.

Their ordered pair gives a map

$$
\lambda:X\to\{0,1\}^2,\qquad
\lambda(x)=
\bigl(\mathbf1_A(x),\mathbf1_B(x)\bigr).
$$

The cases receiving one label are exactly its corresponding region. The map need not use all four available labels.

**[Definition 12.6.2](chapter-12.md#section-12-6).** Write the realized membership profile as

$$
\Sigma=\{\lambda(x):x\in X\}.
$$

Because $X$ is nonempty, $\Sigma$ is nonempty. It records which regions have members, not how many or which members they have.

It refines the exclusion/coverage profile introduced in [Chapter 8](chapter-8.md): those two flags depend only on whether $R_{11}$ and $R_{00}$ are empty.

**[Result 12.6.3](chapter-12.md#section-12-6) (G05).** Allowing the carrier and predicates to vary without further constraints, there are fifteen possible nonempty profiles: the $2^4$ subsets of four labels, excluding the empty subset.

Every such profile can be realized. Given a nonempty set of labels $\Sigma$, construct a new carrier $X_\Sigma=\Sigma$. Put a label object in $A_\Sigma$ exactly when its first digit is $1$, and in $B_\Sigma$ exactly when its second digit is $1$.

Each object then receives its own label. The realized profile is precisely $\Sigma$.

This is a construction on a new abstract carrier. It does not assert that every real vocabulary or additional constraint permits every profile.

Different count records can also share a profile. On six cases, records $(2,1,1,2)$ and $(3,1,1,1)$, in the order $(10,01,11,00)$, both populate all four regions. Their uncovered populations differ.

The complete assignment, region sets, counts, and realized profile are therefore different levels of retained information.

<a name="section-12-7"></a>

## 12.7 Both and Neither Remain Classical

In $R_{11}$, two predicates hold of one case. This does not make either individual claim both true and false.

In $R_{00}$, two predicates fail. This does not introduce a third truth value.

The four labels record combinations of two classical answers. They are not four truth values assigned to one proposition.

If $Q$ is instead defined as the classical denial of $P$ on $X$, then

$$
B=X\setminus A.
$$

Under that additional condition, $R_{11}$ and $R_{00}$ must both be empty.

A purported both witness would conflict with that complement interpretation. It would call for examining the assignments, definitions, and evidence, rather than silently retaining incompatible classical conditions.

For unrestricted $P,Q$, both and neither may occur without such a conflict. Identical extensions provide another simple example: if $A=B=\{a,b\}$, the exclusive regions are empty, while $a,b$ are both cases and $c,d$ are neither cases.

Neither also has no automatic meaning of midpoint, neutrality, or successful resolution. Those interpretations need further structure beyond failure of the two selected predicates.

<a name="section-12-8"></a>

## 12.8 Unknown Membership Is Not Another Region

Suppose $P(x)$ is established but $Q(x)$ remains unknown.

The compatible labels are $10$ and $11$. Recording $00$ would contradict the known positive $P$-membership.

If $P(x)$ is known false and $Q(x)$ is unknown, the compatible labels are $01$ and $00$.

If neither answer is known, all four labels may remain open to the record.

These sets describe uncertainty about the case. They do not place the case in several actual regions of a completed classical interpretation.

Information supplied consistently can narrow the compatible labels. Correcting an earlier assumption may instead require revising the candidate set.

If the retained conditions leave no compatible label, the combined record needs examination. An empty candidate set does not create a fifth membership region.

**[Result 12.8.1](chapter-12.md#section-12-8) (G16).** Unknown and neither thus require different evidence. Neither requires both negative memberships. Unknown records what has not been settled.

No probability distribution over the compatible labels has been supplied merely by listing them.

<a name="section-12-9"></a>

## 12.9 No Observed Member and No Member

A region can have no observed member while still being populated in the represented carrier.

In the complete four-counter construction, suppose an observer has examined only

$$
O=\{a,c\}.
$$

The observed cases occupy $R_{10}$ and $R_{01}$. No both or neither witness has been observed in $O$.

Nevertheless, the complete model contains $b\in R_{11}$ and $d\in R_{00}$.

For a region $R\subseteq X$,

$$
R\cap O=\varnothing
$$

does not generally imply $R=\varnothing$.

The restricted observation record and the full carrier support different scopes of claim. On $O$, the restricted extensions are complementary; on $X$, the original pair has overlap and a gap.

Conversely, a proof that $R=\varnothing$ is compatible with having no observed members of $R$. Under accurate observations, an empty region cannot supply an observed member.

The distinction concerns what a claim says and what supports it. Known emptiness and absence of member observations are not mutually exclusive statuses.

A complete finite examination or an applicable structural argument can establish emptiness. An incomplete sample without a witness does not by itself settle that larger claim.

<a name="section-12-10"></a>

## 12.10 Track Changes in the Region Record

Exchanging the predicate positions exchanges the labels $10$ and $01$, while retaining $11$ and $00$.

The memberships have not changed. Their order in the description has changed.

Replacing the first predicate by its complement instead changes a label $(i,j)$ to $(1-i,j)$. This is a different transformation of the description.

Restriction has another rule. For $V\subseteq X$, retaining the old memberships gives

$$
R^{V}_{ij}=R_{ij}\cap V.
$$

Each retained case keeps its old label. A region can lose its last witness, but an empty region cannot gain a witness through this restriction.

A change of state is different again. If the red feature is added to $d$ while its blue membership remains false, its label changes from $00$ to $10$.

That statement describes the membership change. It does not provide an available action, a cause, a duration, or an evaluation of the proposed update.

A change in knowledge also differs from a change in state. Learning that an already-red counter has the blue feature can settle its recorded label without adding a feature to the counter.

The region record becomes more useful when each revision states which of these changes occurred.

<a name="section-12-11"></a>

## 12.11 Use the Regions as a Descriptive Basis

A complete working record can retain $X$, the predicate interpretations, the context, and the four region sets.

Where information is incomplete, retain the established memberships and compatible labels instead of inventing a completed assignment.

For each claimed witness, identify the admitted case and the two membership answers that place it. For an emptiness claim, retain the argument or examination supporting it.

The region construction describes an arrangement. It does not by itself supply its cause, a preferred outcome, or a fitting intervention.

As an exercise, calculate the four regions for the given $A=\{a,b\}$, $B=\{b,c\}$, and $X=\{a,b,c,d\}$. Check their union and pairwise disjointness.

Then withhold the blue membership of $b$ from the information available to an observer, while retaining its red membership. State the compatible labels without moving the actual counter into the neither region.

Finally, restrict the carrier to $\{a,c\}$. Identify which populated regions lose all witnesses and which assignments remain unchanged.
