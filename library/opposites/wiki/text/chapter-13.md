[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 104](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=104) · [Previous](chapter-12.md) · [Next](chapter-14.md)

# CHAPTER 13 Exclusion, Coverage, and Their Witnesses

The four-region construction identifies where each case belongs. Exclusion and coverage ask whether two particular regions have any members.

A both witness defeats exclusion. A neither witness defeats coverage. Establishing either universal condition requires grounds that reach every case admitted by the claim.

<a name="section-13-1"></a>

## 13.1 Two Universal Conditions

Concepts · [Coverage](appendix-i.md#term-coverage) · [Exclusion](appendix-i.md#term-exclusion)

Fix a nonempty carrier $X$, with two applicable classical predicates $P,Q$ interpreted by $A,B\subseteq X$. Retain their context throughout each test.

**[Definition 13.1.1](chapter-13.md#section-13-1).** Exclusion means

$$
A\cap B=\varnothing.
$$

Equivalently, no admitted case satisfies both predicates:

$$
\forall x\in X,\quad
\neg\bigl(P(x)\land Q(x)\bigr).
$$

**[Definition 13.1.2](chapter-13.md#section-13-1).** Coverage means

$$
A\cup B=X.
$$

Equivalently, every admitted case satisfies at least one predicate:

$$
\forall x\in X,\quad P(x)\lor Q(x).
$$

Here $\forall$ means “for every,” $\neg$ means “not,” and $\land$ means “and.” The disjunction $\lor$ is inclusive: it permits both predicates to hold.

Exclusion and coverage therefore answer different questions. Exclusion permits neither cases. Coverage permits both cases. Exactly one predicate per case requires both conditions together.

<a name="section-13-2"></a>

## 13.2 One Counterexample Can Settle a Failure

Return to

$$
X=\{a,b,c,d\},\qquad
A=\{a,b\},\qquad B=\{b,c\}.
$$

Counter $b$ belongs to both extensions. It establishes

$$
\exists x\in X,\quad P(x)\land Q(x),
$$

where $\exists$ means “there exists at least one.”

This witness refutes the universal exclusion claim. Additional cases that satisfy only one predicate cannot remove that counterexample.

Counter $d$ belongs to neither. It establishes

$$
\exists x\in X,\quad
\neg P(x)\land\neg Q(x),
$$

refuting coverage.

The witness requirements are specific. The case must belong to the declared carrier, and its two memberships must be established under the retained interpretation and reference conditions.

For this same-stage, same-face question, reports concerning different stages, faces, or participants do not by themselves supply one shared witness. Aligning those references is necessary for the intended joint test.

A deliberately defined cross-stage or cross-face relation is another legitimate question. Its references need to be specified rather than silently substituted for this test.

Matching references is not sufficient to prove exclusion. Once the references are aligned, every admitted case still needs to be covered by the exclusion argument or examination.

Likewise, an unknown membership cannot supply one of the two negative answers required for a neither witness.

<a name="section-13-3"></a>

## 13.3 Separate Instances Are Not a Shared Instance

A statement that both predicates have instances can allow different witnesses:

$$
(\exists x\in X:P(x))
\land
(\exists y\in X:Q(y)).
$$

Overlap instead requires one case satisfying both:

$$
\exists z\in X:
\bigl(P(z)\land Q(z)\bigr).
$$

The first condition does not imply the second.

For a concrete control, restrict the four-counter example to $V=\{a,c\}$, retaining the old memberships. Counter $a$ supplies a $P$-instance and $c$ supplies a $Q$-instance. No retained counter supplies both.

Two kinds can thus have instances in one collection while their extensions remain disjoint there.

The word coexistence needs this distinction. Coexistence of different instances is not the same claim as joint membership in one instance.

Compatibility of actions asks a further question about available operations, timing, and resources. A shared-membership test does not provide those conditions.

<a name="section-13-4"></a>

## 13.4 Establishing a Universal Result

One checked counterexample defeats a universal condition. Establishing that condition positively requires a different kind of support.

Two common routes are:

| Route                         | Required ground                                                                           |
|-------------------------------|-------------------------------------------------------------------------------------------|
| Exhaustive finite examination | The carrier is complete, and every admitted case receives the relevant checks.            |
| General argument              | A rule or derivation applies to an arbitrary admitted case and establishes the condition. |

For the four-counter model, checking only $a$ and $c$ would reveal no overlap and no gap among those examined cases. It would miss the counterexamples $b$ and $d$ on the full carrier.

A list of successful checks is therefore insufficient unless its scope reaches the whole declared question.

A structural argument can reach beyond a finite list. Suppose $B$ is defined as $X\setminus A$. For any $x\in X$, membership in $B$ means failure of membership in $A$. Every case belongs to exactly one, proving exclusion and coverage together.

The conclusion is conditional on that interpretation. Defining $Q$ as the denial of $P$ does not establish that an independently interpreted word or observed feature already has that meaning.

If earlier assignments conflict with the definition, they cannot all be retained unchanged. The interpretation or evidence record needs examination.

An empirical examination also needs grounds for the membership checks themselves. A disputed measurement supports a conditional conclusion until its relevant uncertainty is resolved.

<a name="section-13-5"></a>

## 13.5 Which Inferences Do the Tests Permit?

Exclusion supports the inference

$$
P(x)\ \Longrightarrow\ \neg Q(x)
$$

for each admitted $x$. Coverage supports

$$
\neg P(x)\ \Longrightarrow\ Q(x).
$$

The antecedents differ. Having the first condition does not supply the second.

For example, on $X=\{a,b,c,d\}$, take $A=\{a\}$ and $B=\{b\}$. The pair is exclusive. Counter $c$ fails $P$, but it also fails $Q$. Rejecting the first predicate does not establish the second.

Conversely, take $A=B=X$. Coverage holds, but knowing $P(x)$ gives no denial of $Q(x)$. Every case satisfies both.

These controls prevent two familiar shortcuts: treating any exclusive pair as the only alternatives, and treating any covering pair as mutually exclusive.

Neither condition alone establishes two populated poles. Empty extensions share no member, and $A=\varnothing,B=X$ still covers the carrier.

Any requirement that both alternatives actually occur must retain its own witnesses.

<a name="section-13-6"></a>

## 13.6 Present Exclusion and Allowed Overlap

A result in one configuration need not hold throughout a family of admitted configurations.

For a separate constructed control, keep the same four-counter carrier and consider these two interpretations:

| Interpretation | $P$-extension | $Q$-extension | Overlap      |
|----------------|---------------|---------------|--------------|
| $M_0$          | $\{a\}$       | $\{c\}$       | None.        |
| $M_1$          | $\{a\}$       | $\{a,c\}$     | Witness $a$. |

If $M_0$ is designated as the present configuration, exclusion holds there.

If both interpretations are admitted possibilities, joint membership is permitted by that family. $M_1$ supplies the countermodel to exclusion throughout it.

These statements do not conflict. They have different ranges: one concerns a designated interpretation; the other concerns a family.

A class-wide exclusion claim must rule out overlap in every admitted member. One admitted model with a shared witness refutes it.

The family itself also needs a declared meaning. It might represent allowed state variations, alternative interpretations, or hypotheses under examination.

Changing threshold meanings is not automatically the same as changing a physical state under fixed meanings.

Finally, constructing an allowed overlapping model does not establish that an encountered subject realizes it. Permission within a model family, occurrence in a designated member, and observed occurrence remain distinct claims.

<a name="section-13-7"></a>

## 13.7 Adding a Person Changes the Coverage Question

At cue two of the constructed speaking/listening passage, let

$$
X=\{\text{Mira},\text{Sol}\},
\qquad S_2=L_2=X.
$$

The two predicates overlap and cover this carrier.

Now add Rao, stipulating both of Rao’s activity memberships false. The enlarged carrier is

$$
Y=X\cup\{\text{Rao}\}.
$$

Retain every old assignment, so the extended activity sets remain

$$
S'_2=L'_2=\{\text{Mira},\text{Sol}\}.
$$

Rao is a neither witness on $Y$. Coverage fails for the enlarged question, while the original coverage claim on $X$ remains true.

The original both witnesses also remain. Adding Rao does not remove their joint memberships.

Saying Rao is silent would not establish this result. Under the selected activity meanings, not speaking leaves listening unsettled.

If Rao were instead assigned listening and not speaking, the enlarged pair would still cover $Y$. The additional memberships determine the new test result.

A case outside the original carrier is therefore not a counterexample to its bounded coverage claim. It can reveal that the carrier was too narrow for an intended wider inquiry. That application issue should be recorded with the enlarged formal question.

<a name="section-13-8"></a>

## 13.8 Follow Witnesses Through Carrier Changes

For a nonempty restriction $V\subseteq X$, retain $A_V=A\cap V$ and $B_V=B\cap V$.

[Chapter 12](chapter-12.md) established the region rule

$$
R^V_{ij}=R_{ij}\cap V.
$$

**[Result 13.8.1](chapter-13.md#section-13-8).** If the original both region is empty, every restricted both region is empty. Exclusion survives.

If the original neither region is empty, every restricted neither region is empty. Coverage survives.

Existing counterexamples can nevertheless disappear when their cases are omitted. In the main four-counter example, restriction to $\{a,c\}$ removes both $b$ and $d$, producing exclusion and coverage on the restricted carrier.

Those results leave the original counterexamples intact on $X$.

**[Result 13.8.2](chapter-13.md#section-13-8).** Enlargement behaves differently. If old memberships are preserved, an existing both or neither witness remains a witness in the larger carrier. New cases can introduce further failures, but cannot erase old ones.

| Membership-preserving change | What is guaranteed to survive?                |
|------------------------------|-----------------------------------------------|
| Restrict the carrier         | Established exclusion and coverage.           |
| Enlarge the carrier          | Established both and neither counterexamples. |

These guarantees depend on preserving memberships of retained cases. Changing a predicate’s criterion or an old case’s assignment is another operation.

<a name="section-13-9"></a>

## 13.9 Relative Complement Survives Restriction

The complement case deserves an explicit general identity.

**[Result 13.9.1](chapter-13.md#section-13-9).** Suppose $B_0=X\setminus A_0$. For $V\subseteq X$, restrict both extensions consistently:

$$
A_V=A_0\cap V,\qquad
B_V=B_0\cap V.
$$

Then

$$
B_V
=(X\setminus A_0)\cap V
=V\setminus(A_0\cap V)
=V\setminus A_V.
$$

To see why, take a case in $V$. It belongs to $B_V$ exactly when it fails membership in $A_0$. Within $V$, that is exactly failure of membership in $A_V$.

Thus every retained case still belongs to exactly one extension.

For a concrete control, take

$$
A_0=\{a,b\},\qquad
B_0=\{c,d\},\qquad
X=\{a,b,c,d\}.
$$

Restrict to $V=\{a,b\}$. The result is

$$
A_V=V,\qquad B_V=\varnothing.
$$

The second pole has lost all its witnesses. Exclusion and coverage both remain true on $V$.

The result separates complementarity from the additional condition that both poles be populated. Removing a pole’s instances does not by itself remove coverage of the retained carrier.

For the present taxonomy, keep $V$ nonempty. The displayed set identity also holds for an empty restriction, but that case lies outside the adopted nonempty-carrier convention.

<a name="section-13-10"></a>

## 13.10 Retain the Grounds with the Claim

A usable exclusion or coverage record should retain the carrier, predicate meanings, context, claimed condition, and supporting grounds.

For a counterexample, identify the admitted case and both membership answers. For a universal result, retain the complete examination or argument that reaches every case.

Also state whether the result concerns one model, a family of possibilities, an observed sample, or an intended external field.

These distinctions allow a claim to be corrected without erasing what was valid under its earlier conditions.

As an exercise, begin with the main four-counter example. Identify the witness defeating exclusion and the witness defeating coverage. Explain why checking only $a,c$ misses both failures.

Then use the cue-two activity model. Compare adding Rao with both memberships false against adding Rao as a listener. State which coverage claim changes and which remains correct.

Finally, restrict the complementary control to $\{a,b\}$. Check exclusion, coverage, and the population of each pole separately.
