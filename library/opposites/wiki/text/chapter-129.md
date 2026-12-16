[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 974](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=974) · [Previous](chapter-128.md) · [Next](chapter-130.md)

# CHAPTER 129 Teaching, Learning, and Judgment

A reader may recognize a distinction when it is explained and still be unable to use it in an unfamiliar case. A reader may also produce a correct analysis without being able to help another person understand it. Recognition, independent performance, and teaching make different demands.

The present theory therefore needs more than an inventory of concepts. It needs ways of practicing their use, exposing mistakes, and judging when a distinction helps. Those ways must themselves be open to evaluation.

This chapter proposes a sequence of exercises using EX01, EX05, and EX02. Their worked answers establish the results of the constructed cases. Whether the sequence develops a learner’s lasting capacity is a further question.

<a name="section-129-1"></a>

## 129.1 Separate an Answer from the Capacity Attributed to It

A correct answer is evidence of a performance under particular conditions. Its meaning depends on the question, available examples, hints, notes, tools, and opportunities for revision.

Someone who selects a label from a displayed definition has completed a different task from someone who constructs a counterexample without that support. Both performances can matter. They support different conclusions about what the person can do.

Likewise, success immediately after a demonstration does not by itself establish durable learning or use across domains. Those claims require further performances suited to their scope. An assisted analysis can demonstrate what the assisted process achieves while leaving the participant’s independent capacity unresolved.

The teaching proposal should therefore specify the capacity being sought. Is the learner expected to recognize an overlap, find its witness, construct a different example, repair an inference, or decide whether the framework is useful? “Understands opposites” is too broad to serve as the sole criterion.

<a name="section-129-2"></a>

## 129.2 Move from Recognition to Production and Judgment

One proposed practice sequence distinguishes five activities:

| Activity    | Learner’s task                                | Inspectable result                                              |
|-------------|-----------------------------------------------|-----------------------------------------------------------------|
| Recognition | Locate a specified relation in a given case   | A classification with its witness or calculation                |
| Production  | Construct a case satisfying stated conditions | An example whose conditions can be checked                      |
| Testing     | Challenge a proposed conclusion               | An admitted counterexample or a justified test                  |
| Revision    | Correct an analysis after a failure           | A changed claim with dependent results reconsidered             |
| Judgment    | Select the question and sufficient tools      | Reasons for using, modifying, or setting aside a representation |

This is an organizing proposal, not a fixed ladder through which every learner must pass in order. A constructed case may reveal a missing definition. A failed test may require renewed recognition. An experienced learner may begin by questioning the task itself.

The worked answers below can be read as demonstrations. To use the same material as an exercise, the learner would make an attempt before consulting the answer, recording the grounds for it. Reading a supplied solution and producing a solution are distinct activities; neither should be silently reported as the other.

<a name="section-129-3"></a>

## 129.3 Change the Carrier and Recompute the Relation

Return to EX01’s marked cards:

$$
\begin{aligned}
X&=\{a,b,c,d\},\qquad A=\{a,b\},\qquad B=\{b,c\},\\
A_Y&=A\cap Y,\qquad B_Y=B\cap Y,\qquad Y\subseteq X.
\end{aligned}
$$

On $X$, card $b$ belongs to both categories and card $d$ belongs to neither. The categories neither exclude one another nor cover the carrier.

The exercise is to retain the marking assignments, restrict the admitted cards, and classify the resulting pair. Exclusion (Definition 13.1.1) means that the restricted sets have no common member. Coverage (Definition 13.1.2) means that their union equals the new carrier.

| Carrier $Y$   | $A\cap Y$ | $B\cap Y$     | Exclude one another? | Cover $Y$? |
|---------------|-----------|---------------|----------------------|------------|
| $\{a,b,c,d\}$ | $\{a,b\}$ | $\{b,c\}$     | No                   | No         |
| $\{a,c\}$     | $\{a\}$   | $\{c\}$       | Yes                  | Yes        |
| $\{a,b,c\}$   | $\{a,b\}$ | $\{b,c\}$     | No                   | Yes        |
| $\{a,d\}$     | $\{a\}$   | $\varnothing$ | Yes                  | No         |

All four profiles arise from restrictions of the same original pair. No card has changed its markings.

For $Y=\{a,c\}$, the blue-marked cards are exactly the complement of the red-marked cards within $Y$. That conclusion does not make $B$ the complement of $A$ within $X$. The carrier is part of the claim.

For $Y=\{a,d\}$, exclusion holds even though one restricted category is empty. Coverage fails because $d$ remains outside both. A learner who assumes that every contrasting pair must have a representative on each side needs to identify that extra requirement explicitly.

The exercise tests whether the learner recomputes the relation from admitted cases. Remembering the original classification is insufficient.

<!-- FIGURE_INSERT_BEGIN 101 -->

<a name="figure-101"></a>

### Figure 101. The same markings, four different classifications

<img src="../images/plate-101.svg" alt="Figure 101. The same markings, four different classifications. The full reading and scope follow this plate.">

One change of carrier changes which witnesses count. The card markings remain fixed; exclusion and coverage must be recomputed on the selected admitted set. $$ X=\{a,b,c,d\},\quad A=\{a,b\},\quad B=\{b,c\},\qquad A_Y=A\cap Y,\quad B_Y=B\cap Y. $$

**Reading the figure.** The witness $b$ proves overlap on $X$ but is unavailable on $\{a,c\}$. The result on the restricted carrier must be derived anew. A correct answer on one task does not itself demonstrate this transfer of judgment.

**Scope.** [Chapter 129.3](chapter-129.md#section-129-3) and 129.6. This is the constructed EX01 card example, not an empirical assessment of learning or instruction. All predicates are complete Boolean assignments on the declared carriers.

\[Drawing: see [Figure 101](chapter-129.md#figure-101) in the PDF.\]

<!-- FIGURE_INSERT_END 101 -->

<a name="section-129-4"></a>

## 129.4 Ask What the Visible Alternation Leaves Hidden

EX05 supplies a different exercise. Let the real error obey

$$
e_{n+1}=-ae_n,\qquad a>0,\qquad e_0=1.
$$

Suppose the available report records only which side of zero the error occupies. Does repeated switching show that the error is recovering toward zero?

Two candidate gains give a worked answer:

| Gain $a$ | First three error states | Sign report | Magnitude behavior      |
|----------|--------------------------|-------------|-------------------------|
| 1/2      | 1, −1/2, 1/4             | +, −, +     | Decreases toward zero   |
| 2        | 1, −2, 4                 | +, −, +     | Increases without bound |

The same sign report accompanies different outcomes. Under the stated law, magnitude is multiplied by $a$ at each step. For any nonzero start, that multiplier determines decay, constant magnitude, or growth according to whether $a$ is below, equal to, or above one.

A learner’s task is to identify the missing information and propose an observation that answers the question. With the exact start and these two candidates, one exact first-step magnitude distinguishes them. That result does not identify every possible update law from a single observation.

If the question asks only whether the sign switches, the sign report is sufficient. If it asks about recovery, magnitude matters. Judgment includes selecting information by the conclusion it must support.

<a name="section-129-5"></a>

## 129.5 Construct a Joint Failure from Compatible Pairs

For EX02, take the admitted triples

$$
P=\{000,011,101,110\}\subseteq\{0,1\}^3.
$$

Each triple has an even number of ones. Every pairwise projection nevertheless permits all four binary pairs.

The exercise asks for a forbidden triple whose three pairs are each permitted. A worked answer is 111.

Its first and second coordinates give 11, witnessed by the admitted triple 110. Its first and third coordinates give 11, witnessed by 101. Its second and third coordinates give 11, witnessed by 011. Each pair passes its own test. The triple 111 is absent from $P$.

The witnesses are different triples. Pairwise availability supplies no single admitted triple satisfying all three assignments together.

The repair is to retain the joint constraint, here expressed by even parity, or an encoding that preserves the same information. The example does not show that binary notation or networks are inherently inadequate. It shows that these three pairwise projections, used alone, omit a consequential constraint.

A learner who produces another forbidden triple should also provide its pairwise witnesses. The task is to construct and check the failure, rather than repeat “the whole is more than its parts.”

<a name="section-129-6"></a>

## 129.6 Give Feedback at the Point Where the Reasoning Changes

Consider a learner who correctly finds overlap $b$ and gap $d$ on $X$, then carries the overlap witness $b$ into the restricted carrier $Y=\{a,c\}$.

Useful feedback can preserve the first result: $b$ really does witness overlap on $X$. It can then identify the changed condition: $b$ is not admitted in $Y$. The learner must compute $A\cap Y$ and $B\cap Y$ before judging their relation there.

One bounded prompt would be: “Which cards remain, and which of those carry both marks?” A further prompt could ask whether any remaining card carries neither. The resulting sets, $\{a\}$ and $\{c\}$, are disjoint and cover $Y$, so the classification must change on both counts.

The correction concerns the scope of a witness and the conclusions depending on it. It gives no grounds for a broad judgment about the learner’s intelligence or character.

Feedback should also permit correction of the exercise. If an answer key declares that restriction can never change the profile, the table refutes the key. The teacher’s role does not exempt the teacher’s claim from the same checks.

How much help to give remains a decision. A question, a partial calculation, a complete demonstration, or a fresh attempt can serve different immediate purposes. Record that support when interpreting the subsequent performance.

<a name="section-129-7"></a>

## 129.7 Practice Choosing How Much Analysis Is Needed

An exercise set should include decisions about whether to use a tool and when to stop.

To refute the claim that two categories exclude one another, one admitted overlap witness is enough. To establish their exact four-region profile, more information is required. To decide whether a sign sequence proves recovery, one pair of compatible cases with different magnitude outcomes defeats the inference.

Some tasks should leave information unresolved. Suppose a record states only that a card lacks a red mark. It does not follow that the card is blue-marked: $c$ and $d$ in EX01 provide different possibilities. “Undetermined from this record” is then a justified answer.

Other tasks may offer no useful opposition to analyze. A learner should be allowed to explain that the stated question is answered by an ordinary count, a direct observation, or another account. Compulsory use of every concept would obscure the judgment the exercises seek to examine.

Changing participant names while preserving every assignment can test whether labels distract from the structure. It does not by itself establish transfer to a different constraint or domain. Claims about transfer need tasks that actually vary the relevant demand.

<a name="section-129-8"></a>

## 129.8 Distinguish Command of a Method from Teaching It

A person may solve these exercises and still need to discover where another person’s reasoning has stalled. Teaching introduces questions about the learner’s present interpretation, the challenge being offered, and the effect of the support supplied.

The proposed teacher’s task is to make reasoning available for inspection while leaving room for the learner’s own attempt. That can involve demonstrating a calculation, asking for a witness, inviting a counterexample, changing the example, or acknowledging that an instruction was ambiguous.

Teaching can also require listening to a distinction the learner has noticed. A new case may expose a limitation in the explanation or a condition missing from the rubric. The exchange should leave a route for that correction.

Neither participant needs to imitate the other’s surface style. Different explanations can be assessed through the claims they make and the grounds they preserve.

Nor must every encounter become instruction. Conversation, play, silence, and an ordinary shared activity can have purposes independent of improvement. A method remains a resource that participants can choose to use.

<a name="section-129-9"></a>

## 129.9 Evaluate the Educational Proposal

The worked mathematics does not establish the educational effectiveness of the sequence. That proposal would need evaluation against a specified outcome.

For a claim about constructing counterexamples, retain the learner’s initial performance and compare later attempts on tasks with comparable demands. For a claim about transfer, include unfamiliar cases that change the relevant conditions. For a claim about durability, examine later use after an appropriate interval. Record the hints, examples, notes, tools, and feedback available at each attempt.

Assessment can examine correctness, the quality of the witness, awareness of assumptions, repair of dependent conclusions, and reasons for selecting a representation. A concise answer can satisfy these criteria; length and terminology are not substitutes for them.

Any claim that this particular teaching sequence caused an improvement needs grounds for that attribution. Greater familiarity with the test, unequal task difficulty, or additional assistance can affect the comparison. An evaluation should state how it addresses the alternatives relevant to its conclusion.

Different results should remain distinguishable. A learner may classify accurately while still struggling to produce examples. Another may expose a flaw in the exercise. Either result can guide revision of the proposal without requiring a single verdict about the person’s overall understanding.

<a name="section-129-10"></a>

## 129.10 Retain the Practice and Let Judgment Develop

A useful practice record can preserve the task, initial attempt, available support, decisive error or success, feedback, revision, and the next unresolved question. Where later independent use is examined, retain that result separately from the assisted attempt.

This record need not become a rigid script for every lesson. Its purpose is to make claims about progress answerable to something more precise than an impression of fluency.

The proposed aim is a capacity to notice what matters, construct a relevant case, test an inference, correct its consequences, and select the next useful move. Explicit principles remain available for explanation and checking. Their successful use includes knowing when no further formal machinery is needed.\[129\]

[Chapter 130](chapter-130.md), Creative, Critical, and Constructive Collaboration, extends these practices to shared inquiry: generating possibilities, testing them, and turning criticism into a reasoned next step.

SOURCE NOTE

\[129\] The changed-carrier exercise uses EX01’s constructed card assignments from [Chapter 1](chapter-1.md). The hidden-magnitude exercise returns to EX05 and the sign/magnitude distinction developed in Chapters 38 and 128. The joint-constraint exercise uses EX02’s even-parity relation. The practice sequence, feedback examples, and assessment proposals are developed here for evaluation. No learner trial, durable learning, or educational effectiveness is established by the worked answers.
