[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 930](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=930) · [Previous](chapter-122.md) · [Next](chapter-124.md)

# CHAPTER 123 Constructing and Testing the Relational Map

A relational map records the distinctions an inquiry needs to keep together. It identifies participants, assigns meanings to connections, retains relevant conditions, and states what may be inferred from the resulting arrangement. Its construction gives the question a form that can be inspected and tested.

The map can be a table, a family of relations, a diagram with an explicit key, or several coordinated views. What matters is whether another reader can recover the intended claims and assess their grounds. Adding every participant’s name does not establish that the required relations have been represented. Drawing a connection does not establish that it holds.

[Chapter 122](chapter-122.md) ended with a bounded question about the constructed activity record: is each participant the sole speaker at least once? We can now build a map for that question, test its classifications, and compare it with representations that preserve less information.

<a name="section-123-1"></a>

## 123.1 Specify What the Map Must Retain

Begin with the question and the source that supports its entries. Identify the carriers, the different kinds of object, the relations and their argument positions, and the context in which each relation is assessed.

A person, a cue, a message, and an event have different roles. A relation connecting a person to a cue can record an activity assignment. A transfer relation additionally needs the participants’ roles and the transferred object. A classification of two predicates concerns their extensions on a declared carrier.

State the convention governing absent entries. In a complete stipulated relation, every unlisted tuple can be declared outside the relation. In an incomplete observational record, an unlisted tuple may remain unknown. The convention belongs to the map’s interpretation.

Select enough structure for the question. Additional details earn their place when they support an inference, expose a relevant constraint, preserve a source distinction, or enable a later check.

<a name="section-123-2"></a>

## 123.2 Construct the Typed Activity Map

Use EX19’s fixed participant carrier $P=\{\text{Mira},\text{Sol}\}$ and cue carrier $C=\{1,2,3,4\}$. The complete speaking and listening assignments become two relations on $P\times C$:

$$
\begin{aligned}
\mathrm{Sp}&=\{(\text{Mira},1),(\text{Mira},2),
(\text{Mira},3),(\text{Sol},2)\},\\
\mathrm{Li}&=\{(\text{Sol},1),(\text{Mira},2),
(\text{Sol},2),(\text{Mira},3)\}.
\end{aligned}
$$

Each tuple places a person first and a cue second. Thus $\mathrm{Sp}(\text{Mira},1)$ means that Mira is assigned speaking at cue one. The relation has no claim about causing that cue or speaking continuously until the next one.

Keep the relation key with the map:

| Relation          | Type                                | Meaning and scope                                         |
|-------------------|-------------------------------------|-----------------------------------------------------------|
| $\mathrm{Sp}$     | $\mathrm{Person}\times\mathrm{Cue}$ | Complete stipulated speaking membership at the four cues  |
| $\mathrm{Li}$     | $\mathrm{Person}\times\mathrm{Cue}$ | Complete stipulated listening membership at the four cues |
| $\mathrm{Before}$ | $\mathrm{Cue}\times\mathrm{Cue}$    | Cue $i$ precedes cue $j$ exactly when $i<j$               |

The first two relations come from the constructed case. The relation $\mathrm{Before}$ records its declared order. It supplies no elapsed duration and no causal law. Unlisted tuples in $\mathrm{Sp}$ and $\mathrm{Li}$ are false within this complete construction; they are not merely unchecked entries.

This relational form and the original cue table preserve the same activity assignments. To recover a cue’s speaking set, collect the people $p$ with $\mathrm{Sp}(p,c)$. To recover a person’s speaking cues, collect the cues $c$ with $\mathrm{Sp}(p,c)$. The representation supports both readings while retaining their shared identities.

<a name="section-123-3"></a>

## 123.3 Derive the Answer Through an Explicit Rule

Define a sole-speaker entry by requiring that the speaking set at that cue contain exactly the selected person:

$$
\mathrm{Sole}
=\{(p,c)\in\mathrm{Sp}:
\{q\in P:(q,c)\in\mathrm{Sp}\}=\{p\}\}
=\{(\text{Mira},1),(\text{Mira},3)\}.
$$

The relation $\mathrm{Sole}$ is derived from $\mathrm{Sp}$. It is not an additional observation. At cue two both people speak; at cue four neither does. Sol has no sole-speaker entry.

The question asks whether every participant has at least one such entry. The answer is no, with Sol as the decisive participant. A reader can check the result by following all four cues.

This derivation shows what the map accomplishes. It retains the identities and simultaneous memberships needed to distinguish speaking somewhere from speaking alone somewhere. A diagram that marks both people as speakers at some unspecified time would omit the relevant distinction.

The result remains a classification of the stipulated record. Whether either participant had a fair opportunity to speak requires the additional criteria and information distinguished in [Chapter 122](chapter-122.md).

<!-- FIGURE_INSERT_BEGIN 94 -->

<a name="figure-94"></a>

### Figure 94. A typed map can derive a sole-speaker answer

<img src="../images/plate-94.svg" alt="Figure 94. A typed map can derive a sole-speaker answer. The full reading and scope follow this plate.">

A person-by-cue relation preserves identities and simultaneous membership. The *sole-speaker* relation is calculated from the stipulated speaking table, not added as an observation. $$ \begin{gathered} P=\{\text{Mira},\text{Sol}\},\qquad C=\{1,2,3,4\},\\ \mathrm{Sole}(p,c)\iff \mathrm{Sp}(p,c)\ \wedge\ \bigl(\forall q\in P:\ \mathrm{Sp}(q,c)\Rightarrow q=p\bigr). \end{gathered} $$

**Reading the figure.** The speaking relation distinguishes one speaker from two speakers at cue two and from no speakers at cue four. The derived relation singles out Mira at cues one and three, but never Sol.

**Scope.** Chapter 123.1–123.4, complete stipulated EX19 record. Filled dots are memberships; hollow dots are declared nonmemberships. Counts do not measure duration, opportunity, willingness, or the fairness of the exchange.

\[Drawing: see [Figure 94](chapter-123.md#figure-94) in the PDF.\]

<!-- FIGURE_INSERT_END 94 -->

<a name="section-123-4"></a>

## 123.4 Test Candidate Opposition Claims with Witnesses

The same map can test a proposed classification of speaking and listening. For each cue $c$, take the speaking and listening extensions on $P$. Exclusion asks whether their intersection is empty; coverage asks whether their union is $P$.

| Candidate claim                                                   | Test in the map                                              | Result           |
|-------------------------------------------------------------------|--------------------------------------------------------------|------------------|
| Speaking and listening exclude one another at every cue           | Mira belongs to both at cue 2                                | False            |
| Speaking and listening cover the participant carrier at every cue | Sol belongs to neither at cue 3                              | False            |
| They are complements at cue 1 on $P$                              | Speaking is $\{\text{Mira}\}$; listening is $\{\text{Sol}\}$ | True at that cue |

These witnesses locate the scope of each conclusion. The cue-one result does not establish a relation holding at every cue. The counterexamples defeat the proposed universal claims without changing any stipulated assignments.

They also defeat the identification of listening with not speaking throughout this record. At cue two, a speaking participant can also belong to listening; at cue three, a non-speaking participant can fail to belong to listening.

The claims concern activity predicates and their declared extensions. They do not assign an intrinsic opposition to Mira and Sol as people. A map should retain which objects the classification actually compares.

<a name="section-123-5"></a>

## 123.5 Preserve Multiple Relations and Repeated Occurrences

EX02 supplies another construction test. Its two-person network contains both $(\text{Mira},\text{sends-to},\text{Sol})$ and $(\text{Mira},\text{trusts},\text{Sol})$. The two primitive kinds coexist on the same ordered participant pair.

A representation assigning exactly one primitive kind to each ordered pair cannot retain both as separate values. Typed triples can. So can a set-valued assignment that records $\{\text{sends-to},\text{trusts}\}$ at that pair, provided its interpretation recovers both kinds. These alternatives are equivalent for that information requirement, as [Chapter 32](chapter-32.md) showed.

An inquiry about separate message events needs more. Two transfers can share source, recipient, and kind. A set containing one sends-to triple does not count those occurrences. Retain event identifiers and the attributes needed for the question, such as message identity or cue.

Trust and transfer also need their own grounds. A transfer entry does not establish trust, and a trust entry does not establish that a message was sent. Bringing the records into one map preserves their coexistence while leaving the claims distinct.

The EX02 network is a separate stipulated example. Its trust relation is not silently added to EX19 because the participant names match.

<a name="section-123-6"></a>

## 123.6 Retain Genuinely Joint Constraints

Some constraints concern combinations that their pairwise projections cannot recover. Return to EX02’s separate three-bit construction, developed in [Chapter 34](chapter-34.md). Let $B=\{0,1\}$ and admit exactly

$$
R=\{000,011,101,110\}
=\{x\in B^3:x_1\oplus x_2\oplus x_3=0\}.
$$

Every assignment has even parity. Each pairwise projection of $R$ is all of $B^{2}$: any selected values at two positions have one completion satisfying the parity rule.

Yet 001 is forbidden. Its first-two-coordinate pair occurs in 000, its first-and-third pair in 011, and its second-and-third pair in 101. Each pair has an allowed witness, but the witnesses do not supply one allowed triple with all three values together.

A map retaining only those three projected relation tables therefore admits all eight bit triples when it checks their pairwise compatibility. It loses the constraint selecting the four even-parity assignments.

Retain the joint rule, its allowed-tuple table, or an equivalent representation from which that rule can be recovered. An auxiliary node can participate in such an encoding when its permitted values and incident relations are explicitly defined. The mere addition of a central node and three lines supplies no parity condition.

This is a test of a particular reduction. It does not show that every binary representation must fail. The question is what the chosen encoding retains and what its reconstruction procedure establishes.

<a name="section-123-7"></a>

## 123.7 Compare an Alternative Against the Same Question

For the sole-speaker inquiry, compare the full activity map with a report retaining only each participant’s number of speaking cues. The original report is $(3,1)$, in Mira–Sol order.

Construct a comparison record on the same people and four cues. Keep the original listening assignments unchanged. Its speaking sets are $\{\text{Mira}\}$, $\{\text{Mira}\}$, $\{\text{Mira}\}$, and $\{\text{Sol}\}$. Admit both records for this comparison, with no single-speaker constraint imposed on the original.

| Record                        | Speaking-cue counts, Mira–Sol | Sole-speaker counts, Mira–Sol |
|-------------------------------|-------------------------------|-------------------------------|
| Original EX19 activity record | $(3,1)$                       | $(2,0)$                       |
| Constructed comparison record | $(3,1)$                       | $(3,1)$                       |

The count report is identical, while the answer to “Is each participant sole speaker somewhere?” changes from no to yes. No rule receiving only those two counts can answer that question correctly on both admitted records.

The report remains adequate for its declared counting task and for checking whether both counts are positive. It is inadequate for the selected sole-speaker task on this comparison domain. Chapter 95’s distinction between participant totals and cue assignments now becomes a direct test of a proposed map.

Completeness must name its scope. A record may list every participant and every requested total while omitting simultaneous membership. Adequacy asks whether its retained distinctions and justified inference rules support the intended answer. A richly populated map can still contain an unsupported edge or lose the decisive relation.

<a name="section-123-8"></a>

## 123.8 Keep the Physical Map Answerable to Its Model

EX13 requires another set of types and attributes. Its map distinguishes two source charges, their signed values and positions, the observation point, and the externally maintained support conditions. The physical laws specify how those entries determine the selected field.

A map retaining only the opposite signs and zero charge total cannot recover the midpoint field magnitude across the configurations considered in [Chapter 31](chapter-31.md). Moving the sources from $\pm a e_{x}$ to $\pm2a e_{x}$ leaves the charge total unchanged and reduces that magnitude to one quarter. The positions supply information the aggregate omitted.\[1,7\]

The observation point is not a third source charge. A line connecting a source to that point can record a field contribution when the law, direction, and units are specified. A line connecting the two sources can instead concern their interaction or separation. The key must say which claim each connection represents.

A shared diagram shape between this configuration and a communicative episode would establish neither a common mechanism nor a quantitative correspondence. A proposed transfer needs the mappings and preservation conditions developed earlier in the book.

For the present static question, the physical model already supplies the needed rules. A released-source trajectory or a practical support design would require further modeling and evidence.

<a name="section-123-9"></a>

## 123.9 Make Assumptions and Unresolved Entries Reconstructable

A usable map retains a compact account of its carriers, relation signatures, context, source locations, absent-entry convention, inference rules, and target question. Mark which entries are given, derived, observed, interpreted, or proposed. Keep unknown values visible where the source leaves them unresolved.

Test the representation at several levels. Check that argument types and identities match. Check that the stated rule gives the displayed result. Check that the source actually supports the assigned relation. Where a subject application is claimed, examine the grounds connecting the model to that subject.

These checks establish different things. A consistent map can describe a construction that has no established application. A correct calculation can depend on an assumption the source does not supply. An observation can be accurately entered while its proposed interpretation remains disputed.

Preserve a decisive witness, a relevant alternative, and any change made after a failed test. Another reader should be able to recover why the map has its present form and which uncertainty remains.

The record need not preserve every possible detail. It needs the distinctions and grounds required to reconstruct and challenge the consequential claims.

<a name="section-123-10"></a>

## 123.10 Carry a Tested Map Into the Study of Change

The completed activity map answers the sole-speaker question. Its predicate tests reject two universal classifications. The count comparison reveals a specific loss of information. The multirelation and parity cases show why relation kinds, event identities, and joint constraints may need explicit retention.

These results give the next investigation a firmer starting point. They do not add a transition law to the cue order, make a path executable, or establish that a proposed response is available. Those claims need their own rules and conditions.\[123\]

[Chapter 124](chapter-124.md), Following Change and Comparing Responses, follows the relevant configurations through change and intervention. It will connect the map to trajectories, available actions, information, maintenance, and cost, returning to the representation when an omitted distinction defeats the task.

SOURCE NOTE

\[123\] The typed-network alternatives and event-identity distinction return to [Chapter 32](chapter-32.md) and EX02. The parity relation and pairwise-projection loss return to [Chapter 34](chapter-34.md). The EX19 activity map uses the complete assignments in Chapters 31 and 95; its derived sole-speaker relation continues Chapter 122’s brief. The four-cue comparison record is a new stipulated control, not an additional reported episode. The EX13 spatial comparison reuses Chapter 31’s ideal model and physical-law sources. This chapter introduces no new empirical findings or unproved cross-domain mechanism.
