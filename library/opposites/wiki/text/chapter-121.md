[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 914](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=914) · [Previous](part-xii.md) · [Next](chapter-122.md)

# CHAPTER 121 From Vocabulary to a Method of Inquiry

A vocabulary helps us notice differences. A method helps us decide what to do with a particular difference: which question to ask, what to inspect, how to test an account, and what would justify changing it. The connection becomes visible when an investigation can move from a statement about opposites to an answer whose grounds another person can examine.

[Chapter 1](chapter-1.md) offered five questions: relation, context, interaction, evaluation, and support. They remain useful. The intervening chapters have supplied ways to answer them with greater precision. We can now distinguish a carrier from a report, an admitted variation from an available intervention, a preserved quantity from a recoverable state, and a proposed destination from a process that reaches it.

The task of this part is to bring those resources into a repeatable practice. Each inquiry still has to discover what its subject requires.

<a name="section-121-1"></a>

## 121.1 Return to the Opening Map

The opening questions identify responsibilities within an account. Relation asks what connects the selected terms. Context fixes the respect, domain, reference, and conditions. Interaction asks what a specified encounter or operation does. Evaluation asks what matters and to whom. Support asks what grounds each claim.

An investigation connects these responsibilities. If the question concerns cancellation, we must identify what is being combined and by which operation. If it concerns recovery, we must identify what information remains and which answer must be reconstructed. If it concerns a response, we must examine who can act, what the action requires, and what consequences matter.

The question selects relevant structure; the structure can then correct the question. A proposed classification may fail on an admitted case. An intended action may require a resource absent from the initial description. A source may use the central term in a sense the first interpretation missed.

The method must make these returns possible without requiring a complete restart whenever one entry changes.

<a name="section-121-2"></a>

## 121.2 Eight Kinds of Work

The investigation can be organized through eight kinds of work:

| Work           | What it makes explicit                                                                             |
|----------------|----------------------------------------------------------------------------------------------------|
| Question       | The subject, bounded uncertainty, and answer or construction sought                                |
| Inventory      | The relevant participants, properties, states, sources, and conditions, with their different types |
| Classification | The proposed relations and the cases or arguments supporting their assignment                      |
| Configuration  | How those relations coexist, including shared identities, boundaries, and joint constraints        |
| Dynamics       | The relevant order, operations, transition rules, available actions, and resources                 |
| Evaluation     | The criteria, affected participants, tradeoffs, and standard for an adequate answer                |
| Revision       | What a failed test or new finding requires us to change, and which conclusions depend on it        |
| Record         | The grounds, scope, results, unresolved alternatives, and conditions for continuation              |

These entries organize work that may be brief, interleaved, or repeated. Reading accompanies the question and inventory; support belongs to every later claim. Evaluation can shape the initial question. A counterexample can send classification back to the admitted domain. Recording begins with the first consequential choice.

Some inquiries need only a small part of this repertoire. A fixed membership table can settle an exclusion claim without a transition model. A proposed intervention needs its available path and consequences examined. A textual interpretation needs the passage and its context read closely. Completing eight headings does not establish that any of these tasks has been done adequately.

<a name="section-121-3"></a>

## 121.3 Begin with an Identified Case

Return to the constructed speaking/listening episode, EX19, used in [Chapter 31](chapter-31.md). Take its activity record alone first. The participant carrier is always $X=\{\text{Mira},\text{Sol}\}$; the four cues are ordered. All memberships, including absences, are stipulated:

| Cue | Speaking set                 | Listening set                | Exclusion | Coverage of $X$ |
|-----|------------------------------|------------------------------|-----------|-----------------|
| 1   | $\{\text{Mira}\}$            | $\{\text{Sol}\}$             | Yes       | Yes             |
| 2   | $\{\text{Mira},\text{Sol}\}$ | $\{\text{Mira},\text{Sol}\}$ | No        | Yes             |
| 3   | $\{\text{Mira}\}$            | $\{\text{Mira}\}$            | No        | No              |
| 4   | $\varnothing$                | $\varnothing$                | Yes       | No              |

Ask a bounded question: at which cues do the two activity predicates exclude one another, and at which do they cover this carrier?

The inventory distinguishes people, cues, and predicates. The source of the assignments is the construction itself. The classification tests are empty intersection for exclusion and union equal to $X$ for coverage. Applying those tests yields the final two columns.

This completes the requested classification. It supplies no observation about actual human multitasking. It also supplies no transition law explaining why one cue follows another. The order is part of the record; a mechanism producing that order has not been specified.

Reading the case before classifying it prevents several avoidable errors. An empty set here is a given absence, not an inference from an incomplete transcript. A person can belong to both declared predicates at a cue. The carrier remains fixed throughout the comparison. Each of these details bears on the answer.

<a name="section-121-4"></a>

## 121.4 Test the Inference the Question Actually Needs

Now ask another question: did Sol receive a particular message $m$ from Mira in an event $e$ at cue one?

The cue-one activity assignments do not settle this question. A listening membership identifies an activity in the construction. A completed transfer additionally identifies a sender, a recipient, a message, and an event.

To see the missing information, extend the activity record with a relation $T$ of completed transfers. Its entries have the ordered types person, person, message, event. Consider two extensions that retain every activity assignment. In one, $T$ is empty. In the other, $T$ contains exactly $(\text{Mira},\text{Sol},m,e)$, with $e$ assigned to cue one. No rule of the activity-only record excludes either extension.

Let $h$ retain only the activity record and let $r$ answer the selected receipt question, using 0 for no completed transfer and 1 for the specified completed transfer. For these two extensions,

$$
h(s_0)=h(s_1),\qquad r(s_0)=0,\qquad r(s_1)=1.
$$

Consequently no decoder using $h$ alone can answer $r$ correctly on both extensions. Equal retained reports would require the decoder to return the same answer. This is the recovery test of Chapters 49 and 116 applied to an ordinary inferential step.

[Chapter 31](chapter-31.md) separately stipulated the completed transfer for its augmented case. That added fact answers the question within that construction. It was an additional premise. The base activity classification remains valid in either extension.

<!-- FIGURE_INSERT_BEGIN 92 -->

<a name="figure-92"></a>

### Figure 92. One activity record, two different receipt answers

<img src="../images/plate-92.svg" alt="Figure 92. One activity record, two different receipt answers. The full reading and scope follow this plate.">

The activity record can classify who speaks and listens, but it does not alone establish a completed transfer. Two extensions retain every activity membership and disagree about receipt. $$ \begin{gathered} h(s_0)=h(s_1)=\text{the EX19 activity record},\\ T(s_0)=\varnothing,\qquad T(s_1)=\{(\mathrm{Mira},\mathrm{Sol},m,e)\},\\ r(s_0)=0,\quad r(s_1)=1. \end{gathered} $$

**Reading the figure.** The shared activity report contains no completed-transfer relation. A decoder $d$ with $d\circ h=r$ would need to give both $0$ and $1$ for the same report; no such decoder exists for these extensions.

**Scope.** Chapter 121.3–121.5, constructed EX19. The extra transfer in $s_1$ is stipulated, not inferred from Sol’s listening membership. Neither extension alone establishes understanding, consent, or an observed real-world event.

\[Drawing: see [Figure 92](chapter-121.md#figure-92) in the PDF.\]

<!-- FIGURE_INSERT_END 92 -->

<a name="section-121-5"></a>

## 121.5 Let the Changed Question Revise the Inventory

The failed receipt inference identifies a specific return. Retain the people and activity assignments; add the message and event identities and the relation needed for the new answer. If the subject is an actual episode, investigate what could establish receipt and preserve the limits of that evidence. The analyst cannot turn the missing premise into an observed fact by adding a column to a model.

Further questions can require further distinctions. A completed transfer does not by definition establish understanding, agreement, or willing participation. Each proposed conclusion needs a criterion and grounds appropriate to it. The inventory should expand where the requested inference requires expansion.

This is a practical use of typing. People occupy roles in a transfer; messages are what is transferred; events identify occurrences; activity predicates classify participants at cues. Keeping these roles distinct allows us to diagnose the omission. Calling all of them contributions would conceal the particular connection that is missing.

Revision can therefore be local. The activity table need not be discarded because it cannot answer a different question. Its sufficiency has a scope, and the new task exposes that scope.

<a name="section-121-6"></a>

## 121.6 Examine Dynamics and Evaluation When the Task Calls for Them

Suppose the inquiry now proposes a communication protocol. It must move beyond classifying the given cues. Available actions, channel conditions, timing, and requirements for completion become relevant.

For example, a newly imposed rule permitting at most one speaker per cue makes cue two inadmissible under that rule. The existing table contains two speakers there. Reordering the four cue profiles cannot remove this violation: the two-speaker profile remains. A proposed repair must change a profile, change how the activity is represented in time, or justify another channel rule.

Whether any such repair is available requires a model of permitted changes. Writing down a compliant profile does not show that the participants can reach it under their actual constraints. Chapter 117’s distinction between a desired state and a resource-supported path now becomes part of the inquiry.

Evaluation also needs its own question. Limiting simultaneous speakers does not establish successful receipt, fair opportunity to contribute, or acceptable delay. A protocol comparison must identify which of these matters, how it will be assessed, and whose experience supplies relevant evidence. If criteria conflict, the record should retain the loss or tradeoff involved in the choice.

No such protocol is needed to answer the original exclusion-and-coverage question. The later task is what makes these additional investigations necessary.

<a name="section-121-7"></a>

## 121.7 Let Another Subject Select Another Route

EX13, the charge configuration introduced in [Chapter 1](chapter-1.md) and developed in [Chapter 31](chapter-31.md), selects a different route through the method. Its question can be sharply bounded: does zero total source charge imply a zero electric field at the midpoint?

The identified model places $+q$ at $+a \mathbf e_{x}$ and $-q$ at $-a \mathbf e_{x}$, with $q,a>0$, in vacuum. The sources are held fixed, no additional electric sources are included, and the observation point is the origin. Using the point-charge field law and superposition gives the established comparison:\[1,7\]

$$
Q_{\mathrm{total}}=0,\qquad
\mathbf E(0)=-\frac{2k_eq}{a^2}\mathbf e_x\ne\mathbf0.
$$

The result answers the selected implication question within that model. The inventory distinguishes source charges, their values and positions, and the observation point. The configuration retains directions and distances. The operation combines vector field contributions. A scalar charge total loses information needed for this field question.

The support constraints also remain visible. Releasing the sources would change the task into a dynamical one. Choosing a practical support arrangement would introduce further physical and evaluative questions. Neither extension is required for the present static counterexample.

The charge model and the activity record both show why a selected description must support the requested answer. Their grounds differ. One applies an identified physical model; the other reasons from stipulated memberships and relations. Their shared methodological lesson does not establish a shared physical mechanism.

<a name="section-121-8"></a>

## 121.8 Keep Grounds Attached to Claims

A usable inquiry retains the status of its consequential claims. The same sentence form can conceal very different grounds:

| Claim status              | What the record should retain                                                                    |
|---------------------------|--------------------------------------------------------------------------------------------------|
| Definition or stipulation | The declared meaning, domain, and construction                                                   |
| Deduction                 | The premises, rule or proof, and resulting scope                                                 |
| Observation               | What was observed, how, when, and with which limitations                                         |
| Interpretation or analogy | The identified subject, relevant passages or features, proposed correspondence, and alternatives |
| Proposal or open question | The intended result, missing grounds, and what would test or complete it                         |

A single result may need several entries. The charge calculation is a deduction using model assumptions and a physical law. Applying it to an apparatus requires grounds for treating that apparatus as an adequate instance of the model. The activity classification is a deduction from stipulated assignments. Applying it to a recorded conversation would require evidence supporting those assignments.

This practice helps locate disagreement. Someone can accept a deduction while questioning its premises, accept a report while disputing an interpretation, or accept a feasible action while rejecting its purpose. The next task depends on where the disagreement lies.

Source references should identify the material actually used. A remembered theme can suggest where to look; a claim about a particular passage requires that passage to be examined. A search result can locate a source without supplying everything needed to interpret it.

<a name="section-121-9"></a>

## 121.9 Revise, Record, and Recognize Completion

A failed test should name what failed. In the activity case, the receipt question exceeded the information retained. Under the added channel rule, one profile violated a constraint. These failures call for different changes.

Record the changed question, premise, domain, representation, or rule, and identify the conclusions that depend on it. A changed carrier can alter coverage. A new transfer entry can answer receipt while leaving activity membership unchanged. A revised channel rule can alter admissibility without changing what the original table reported.

The record also needs a stopping condition tied to the task. The exclusion-and-coverage inquiry is complete once the four stipulated cases have been correctly classified and their scope retained. A real receipt inquiry may end with an answer supported by evidence, or with an explicit unresolved alternative when the available record cannot discriminate it. That unresolved outcome can complete the present investigation without settling the underlying event.

Reopening should have a reason: a new question, new evidence, a failed prediction, changed conditions, or an identified gap in the earlier argument. Retaining this possibility does not require every settled calculation to remain under continuous review.

A useful continuation record lets another reader recover the question, the relevant source, the model or interpretation, the decisive test, the supported answer, and the uncertainty that remains. Its adequacy is tested by whether the work can actually be resumed and checked.

<a name="section-121-10"></a>

## 121.10 Judgment Governs the Method’s Use

The eight kinds of work supply a repertoire. Judgment selects which work is necessary, how much detail it needs, and when an earlier choice should change. It remains accountable through reasons, evidence, consequences, and the participation of people whose circumstances the inquiry concerns.

A short answer may embody careful judgment without displaying every tool. An elaborate analysis may still leave the decisive source unread or the decisive action unavailable. The appropriate amount of method follows from the difficulty encountered and the standard the answer must meet.

The aim is a growing capacity to recognize what the next encounter requires. Familiar distinctions can recede into the background when they have done their work. They remain available when ambiguity, failure, or a new question calls for closer examination.\[121\]

[Chapter 122](chapter-122.md), Choosing the Question and Reading the Subject, begins with the first consequential choices: what is being investigated, which sources and circumstances define it, and what kind of answer would make progress possible.

SOURCE NOTE

\[121\] The method returns to Chapter 1’s five questions and to the explicitly constructed EX19 and ideal-model EX13 cases in [Chapter 31](chapter-31.md). The equal-report argument applies the recovery criterion of Chapters 49 and 116; the path requirement recalls [Chapter 117](chapter-117.md). The two transfer extensions concern the activity-only record, preserving the distinction from Chapter 31’s additional completed-transfer stipulation. The eight kinds of work are an organizing proposal for inquiry. This chapter reports no new empirical study and derives no account of an actual conversation from its constructed example.
