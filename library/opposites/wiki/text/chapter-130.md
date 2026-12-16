[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 981](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=981) · [Previous](chapter-129.md) · [Next](chapter-131.md)

# CHAPTER 130 Creative, Critical, and Constructive Collaboration

Shared inquiry needs possibilities worth examining, resistance capable of exposing their limits, and a way of proceeding after an objection succeeds. These functions can occur within one person’s work or pass among several participants.

Their coordination is the concern of this chapter. A proposal should become clear enough to test. A criticism should identify what it challenges and why. A constructive response should preserve what remains sound while producing a justified change or a precise open question.

None of these functions gives its performer permanent authority. Their results remain answerable to the case, argument, source, or application under examination.

<a name="section-130-1"></a>

## 130.1 Distinguish Functions Without Fixing Identities

The three functions can be described through what they contribute:

| Function     | Contribution                                                       | Inspectable result                                                              |
|--------------|--------------------------------------------------------------------|---------------------------------------------------------------------------------|
| Creative     | Offers a possibility, connection, example, or alternative question | A proposal with enough content to develop or test                               |
| Critical     | Examines assumptions, consequences, evidence, and limits           | A proof check, counterexample, source discrepancy, or bounded objection         |
| Constructive | Works with the result of that examination                          | A repaired claim, revised model, retained alternative, or precise next question |

A participant can perform all three. Someone who proposed an account can find its counterexample. Someone who criticized it can propose the repair. Another participant can then test that repair.

Performing a function and exchanging functions are different events. A group may include proposal, criticism, and revision while leaving each permanently assigned to one person. Rotation requires an actual change in who does the work.

Rotation is available where it serves the inquiry. It need not mean equal turns, identical expertise, or exchanging positions on a clock. The relevant question is whether participants can propose, receive correction, test, and help reconstruct, rather than remaining protected within one assigned role.

<a name="section-130-2"></a>

## 130.2 Retain the Shared Seed and Identify Later Additions

Separate drafts become comparable when their common starting conditions are identifiable. Retain the question, definitions, admitted cases, required coverage, known corrections, and source material supplied to each branch.

Then distinguish what each branch adds: another example, an additional source, a changed assumption, a different derivation, or feedback received after drafting began. These additions can improve the work. They also change what the comparison can establish.

Two separately written treatments of the same outline may agree because the outline already supplies their structure. Agreement is useful for coordination, but it does not independently prove the claims they share. A theorem still needs an argument; a source attribution still needs the source.

Likewise, a branch with an additional reference has different inputs from one without it. The difference should remain visible when assessing coverage or accuracy. It would be misleading to describe both as having worked from exactly the same material throughout.

The record need only preserve consequential differences. Its purpose is to make the relationship among inputs, choices, and results retraceable.

<a name="section-130-3"></a>

## 130.3 Give a Proposal a Claim That Can Be Examined

Consider a constructed collaboration with a shared mathematical seed. Two operations act on the same set $X$ and each undoes itself. Apply $f$ first and $g$ second:

$$
f^2=g^2=\operatorname{id}_X,\qquad h=g\circ f.
$$

The task is to determine whether the combined step is reversible and whether it also undoes itself. Composition order is part of the specification.

One draft proposes that the combined step must undo itself because each component does. Another proposes that the combined step is reversible, with recovery performed in the reverse order.

These statements do not yet disagree about the same property. Reversibility requires an inverse. Undoing oneself requires being one’s own inverse. The first draft asserts more.

An exploratory suggestion can remain tentative while its implications are being developed. Once it is offered as a conclusion, however, the collaborators need its exact claim. Here the disputed assertion is $h^{2}=\mathrm{id}$ on every admitted carrier with every such pair $f,g$.

That formulation supplies a target for criticism. It also prevents a later repair from being mistaken for what the original draft already established.

<!-- FIGURE_INSERT_BEGIN 102 -->

<a name="figure-102"></a>

### Figure 102. Two self-undoing operations need not compose to one

<img src="../images/plate-102.svg" alt="Figure 102. Two self-undoing operations need not compose to one. The full reading and scope follow this plate.">

The collaboration example distinguishes *reversible* from *self-inverse*. Both component operations undo themselves; their composition need not. $$ f^2=g^2=\mathrm{id}_X,\qquad h=g\circ f,\qquad h^{-1}=f\circ g. $$

**Reading the figure.** The left-hand three-cycle refutes unconditional self-inversion. The right-hand bit-flip control verifies a nontrivial commuting case. The general equivalence follows from the inverse formula, not from the two pictures alone.

**Scope.** Chapter 130.3–130.5. Finite, constructed operations on explicitly declared carriers. The example models collaboration’s proposal, counterexample, and repair; it does not demonstrate empirical productivity of collaboration.

\[Drawing: see [Figure 102](chapter-130.md#figure-102) in the PDF.\]

<!-- FIGURE_INSERT_END 102 -->

<a name="section-130-4"></a>

## 130.4 Let a Counterexample Settle the Stated Failure

A critic takes $X=\{0,1,2\}$. Let $f$ interchange 0 and 1 while fixing 2. Let $g$ interchange 1 and 2 while fixing 0. Each operation undoes itself.

Their composition has the following values:

| $x$ | $f(x)$ | $g(x)$ | $h(x)=(g\circ f)(x)$ | $h^{2}(x)$ |
|-----|--------|--------|----------------------|------------|
| 0   | 1      | 0      | 2                    | 1          |
| 1   | 0      | 2      | 0                    | 2          |
| 2   | 2      | 1      | 1                    | 0          |

In particular, $h^{2}(0)=1$, not 0. The universal self-undoing claim fails on an admitted case.

The combined step instead follows a three-state cycle: 0 goes to 2, then to 1, then back to 0. It remains reversible. The counterexample therefore defeats the stronger claim while leaving the weaker reversibility proposal available for proof.

This criticism identifies the assumptions it satisfies, the conclusion it violates, and the calculation that establishes the violation. Its force does not depend on how many collaborators endorse it or who first noticed it.

Nor must the critic already possess the complete replacement theorem. A valid objection can establish a failure before anyone knows the best repair.

<a name="section-130-5"></a>

## 130.5 Turn the Failure Into a Proved Condition

Another participant asks what additional condition makes the combined step undo itself. The candidate repair is commutation: $f$ and $g$ must give the same result in either order.

Because both operations are their own inverses,

$$
(g\circ f)^{-1}=f^{-1}\circ g^{-1}=f\circ g.
$$

The composition is therefore always reversible. Moreover,

$$
h^2=\operatorname{id}_X
\iff h=h^{-1}
\iff g\circ f=f\circ g.
$$

Under the shared assumptions, commutation is both necessary and sufficient for the combined step to undo itself.

The result is more precise than adding a convenient sufficient condition. It identifies exactly which pairs have the desired property. The three-state counterexample fails the condition, as its two composition orders give different maps.

A further control realizes the condition nontrivially. On the four binary pairs, let $f$ flip the first coordinate and $g$ flip the second. The operations commute. Their composition flips both coordinates, and applying it twice returns every pair to itself.

The constructive result retains the original interest in composing self-undoing operations while changing the claim. The unconditional assertion has been rejected. The weaker reversibility claim and the conditional self-undoing theorem have separate grounds.

<a name="section-130-6"></a>

## 130.6 Compare Work Through the Kind of Claim It Makes

The mathematical example provides unusually exact tests. Other contributions need grounds suited to their claims:

| Claim being compared | Relevant grounds                                                                   | What the comparison can settle                                 |
|----------------------|------------------------------------------------------------------------------------|----------------------------------------------------------------|
| Formal conclusion    | Proof, exhaustive finite check, or admitted counterexample                         | Whether the conclusion follows under the stated assumptions    |
| Source attribution   | The actual passage, its context, and the proposed interpretation                   | Whether the source supports the attribution at issue           |
| Application claim    | A justified connection to the subject and observations appropriate to the task     | Whether the proposed account fits the investigated application |
| Expository choice    | Reader task, preserved content, and an explicit criterion of clarity or usefulness | Which presentation better serves that criterion                |

A polished explanation cannot repair a false theorem. A correct theorem does not establish that its variables adequately represent an actual situation. A source’s use of similar vocabulary does not prove structural equivalence.

Where a comparison concerns style, state the reader and purpose. One presentation may make a proof easier to inspect; another may supply the broader context a reader needs. These can be retained as different resources when neither replaces the other.

The comparison should produce reasons attached to particular features. Ranking entire drafts as better or worse can conceal which argument, example, qualification, or explanation deserves incorporation.

<a name="section-130-7"></a>

## 130.7 Rotate Functions While Preserving the Work

After the counterexample, the original proposer can check the inverse calculation. The critic can suggest a commuting example. The participant who proposed commutation can search for a failure in the claimed equivalence. These exchanges change who performs each function.

The handoff should retain the question, current assumptions, decisive witness, proposed revision, and unresolved obligation. Otherwise participants may appear to continue the same inquiry while checking different claims.

In the worked case, the witness $h^{2}(0)=1$ must remain available when the original proposal is discussed. The repaired theorem must retain the same-carrier and self-inverse assumptions. The bit-flip control must be identified as an example satisfying the condition, not as the proof that the condition works for every pair.

Changing functions does not require pretending to possess expertise one lacks. A participant can ask for a derivation, inspect a finite table, or mark a source question for someone able to investigate it. The limits of the check should remain explicit.

What matters is that authorship does not confer immunity and criticism does not become a permanent position outside the work of making proposals answerable.

<a name="section-130-8"></a>

## 130.8 Keep Disagreement Available Without Forcing a Synthesis

Some differences can be resolved by a decisive test. Others reveal different tasks, incomplete evidence, incompatible assumptions, or preferences that require an agreed criterion.

Separate these cases before combining drafts. An unconditional false statement and its proved conditional repair should not be blended into ambiguous wording that appears to accommodate both. The rejected statement can remain in the record as the proposal that motivated the correction.

Conversely, two useful representations may remain available for different questions. A comparison need not eliminate one to produce a single winner.

Consensus records an agreement among participants. The grounds for that agreement remain a further matter. A shared mistake can persist across several drafts, especially when they inherit the same premise or source. Repetition does not supply the missing argument.

Where the evidence does not settle a difference, name what remains unresolved and what would bear on it. Preserving a bounded disagreement can give the next inquiry a clearer starting point than an unsupported synthesis.

<a name="section-130-9"></a>

## 130.9 Require a Constructive Consequence from Consequential Feedback

A round of comparison should leave the work somewhere definite. That consequence may be revised wording, an added assumption, a repaired model, a retained alternative, a rejected claim, or a precise question awaiting investigation.

In the worked case, the consequence is explicit: replace the unconditional self-undoing assertion with the reversibility result and the commutation criterion, retaining the counterexample that distinguishes them.

For a disputed attribution, the next action might be to read the identified passage in context. For an application, it might be to obtain an observation that discriminates the proposed accounts. If no decisive test is presently available, record that limitation rather than inventing a resolution.

This obligation belongs to the continuing inquiry. It does not make a valid criticism conditional on the critic supplying a solution. Removing an unsupported conclusion is already a substantive correction. A precise unresolved question can be the appropriate constructive result.

The amount of follow-up should fit the consequence. A typographical improvement and a counterexample to a central claim create different obligations. Identify dependent uses when the latter changes what other parts of the work can safely conclude.

<a name="section-130-10"></a>

## 130.10 Leave a Result Another Participant Can Use

A compact collaboration record can retain the shared seed, branch-specific additions, proposal, decisive assessment, accepted change, remaining disagreement, and next obligation. It should identify which results were proved, which were checked only on examples, and which remain proposals.

The record supports continuation when someone can recover why the current claim differs from the earlier one and what still requires attention. It need not preserve every conversational turn to perform that function.

The proposed method coordinates invention with resistance and repair. Its usefulness in a particular collaboration remains open to evaluation; the constructed mathematics establishes its own claims, not a general productivity advantage for the protocol.\[130\]

[Chapter 131](chapter-131.md), Correction, Retention, and the Next Version, examines the further requirement: a correction must survive restatement, incorporation, and later reuse if the next version is actually to benefit from it.

SOURCE NOTE

\[130\] The shared-seed and branch-comparison protocol distinguishes common input, separate composition, and constructive comparison. The two-involution example, three-state counterexample, inverse calculation, commutation criterion, and binary-pair control are constructed here as an explicit mathematical demonstration. The chapter does not report a new external collaboration, establish empirical benefits of role rotation, or treat agreement among drafts as independent validation.
