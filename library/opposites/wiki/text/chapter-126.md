[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 953](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=953) · [Previous](chapter-125.md) · [Next](chapter-127.md)

# CHAPTER 126 A Worked Semantic Analysis

A pair of activity words can support several questions. We can ask who satisfies each description, whether their extensions overlap, whether two roles describe one event, or whether two activities can be performed under a stated constraint. Each question needs its own representation and grounds.

EX19 makes these distinctions inspectable. It supplies a constructed passage about Mira and Sol at four cues, accompanied by a complete membership specification. The present inquiry asks how speaking and listening classify at each cue on that fixed carrier, and what the results do and do not establish.

<a name="section-126-1"></a>

## 126.1 Read the Passage with Its Membership Key

The passage assigns speaking to Mira and listening to Sol at the first cue. At the second, both activities are assigned to each participant. The third assigns both to Mira and neither to Sol. At the fourth, neither participant does either activity.

Its accompanying specification fixes every positive and negative assignment:

| Cue | Speaking $S_{t}$             | Listening $L_{t}$            |
|-----|------------------------------|------------------------------|
| 1   | $\{\text{Mira}\}$            | $\{\text{Sol}\}$             |
| 2   | $\{\text{Mira},\text{Sol}\}$ | $\{\text{Mira},\text{Sol}\}$ |
| 3   | $\{\text{Mira}\}$            | $\{\text{Mira}\}$            |
| 4   | $\varnothing$                | $\varnothing$                |

Keep $X=\{\text{Mira},\text{Sol}\}$ throughout the initial analysis. The cues are ordered contexts, not measured durations. The table is part of the construction’s definition.

The case is not an observed conversation. In particular, the cue-two memberships do not report a physiological experiment. They define the assignments whose logical and representational consequences we are examining.

<a name="section-126-2"></a>

## 126.2 Separate the Givens from the Derived Classification

Membership statements belong to the specification. Mira’s absence from listening at cue one and Sol’s absence from speaking there are explicit negative assignments in the table. They are not inferred merely because the passage mentions the other activities.

Exclusion, coverage, and the four-region occupancy are derived from those assignments using stated rules. These conclusions can be checked even though their premises are stipulated.

The distinction matters when reading other material. A complete constructed table and an incomplete transcript can contain similar words while supporting different absence inferences. The source must establish how unmentioned cases are treated.

For this inquiry, keep person, cue, and predicate distinct. Speaking and listening are activity predicates applied to people at cues. A statement about their extensions is not automatically a relationship between the people themselves, a transfer event, or a claim about the quality of their exchange.

<a name="section-126-3"></a>

## 126.3 Compute All Four Occupancy Regions

At each cue $t$, partition the carrier through the two predicates:

$$
\begin{aligned}
R_{10,t}&=S_t\setminus L_t,
& R_{11,t}&=S_t\cap L_t,\\
R_{01,t}&=L_t\setminus S_t,
& R_{00,t}&=X\setminus(S_t\cup L_t).
\end{aligned}
$$

These regions mean speaking only, both, listening only, and neither. They are pairwise disjoint and together cover $X$. That four-region partition exists even when the two activity extensions themselves fail to cover $X$.

Substitution gives:

| Cue | Speaking only     | Both                         | Listening only   | Neither                      |
|-----|-------------------|------------------------------|------------------|------------------------------|
| 1   | $\{\text{Mira}\}$ | $\varnothing$                | $\{\text{Sol}\}$ | $\varnothing$                |
| 2   | $\varnothing$     | $\{\text{Mira},\text{Sol}\}$ | $\varnothing$    | $\varnothing$                |
| 3   | $\varnothing$     | $\{\text{Mira}\}$            | $\varnothing$    | $\{\text{Sol}\}$             |
| 4   | $\varnothing$     | $\varnothing$                | $\varnothing$    | $\{\text{Mira},\text{Sol}\}$ |

Every participant appears in exactly one region at each cue. The row counts are respectively $(1,0,1,0)$, $(0,2,0,0)$, $(0,1,0,1)$, and $(0,0,0,2)$, in the displayed region order.

The region record preserves the witnesses needed for the classification. It shows who occupies an overlap or gap, rather than recording only that one exists.

<!-- FIGURE_INSERT_BEGIN 98 -->

<a name="figure-98"></a>

### Figure 98. Four activity profiles from one pair of predicates

<img src="../images/plate-98.svg" alt="Figure 98. Four activity profiles from one pair of predicates. The full reading and scope follow this plate.">

The two-person carrier stays fixed while speaking $S_t$ and listening $L_t$ vary across four cues. Every person belongs to exactly one of the four regions at each cue. $$ R_{10}=S\setminus L,\quad R_{11}=S\cap L,\quad R_{01}=L\setminus S,\quad R_{00}=X\setminus(S\cup L). $$

**Reading the figure.** The same words `speaking'' and`listening’’ occupy all four combinations of exclusion and coverage on the fixed carrier. Their overlap is not a contradiction because listening has not been defined as not-speaking.

**Scope.** Chapter 126.1–126.6, constructed EX19. Membership is stipulated and complete at each cue. The model does not establish a real conversation, message reception, attention, or universal lexical classification.

\[Drawing: see [Figure 98](chapter-126.md#figure-98) in the PDF.\]

<!-- FIGURE_INSERT_END 98 -->

<a name="section-126-4"></a>

## 126.4 Derive Exclusion and Coverage

The tests can now be written directly in terms of occupancy:

$$
\operatorname{Exclusion}(t)
\Longleftrightarrow R_{11,t}=\varnothing,\qquad
\operatorname{Coverage}(t)
\Longleftrightarrow R_{00,t}=\varnothing.
$$

Together, exclusion and coverage are equivalent to $L_{t}=X\setminus S_{t}$. Applied to the four rows:

| Cue | Exclusion | Coverage | Classification on $X$ at that cue |
|-----|-----------|----------|-----------------------------------|
| 1   | Yes       | Yes      | Complementary extensions          |
| 2   | No        | Yes      | Overlapping cover                 |
| 3   | No        | No       | Overlap and gap                   |
| 4   | Yes       | No       | Disjoint extensions with a gap    |

At cue one, each participant satisfies exactly one predicate. At cue two, both participants satisfy both. At cue three, Mira witnesses overlap and Sol witnesses a gap. At cue four, everyone lies in the neither region.

Overlap here is not a logical contradiction. $L_{t}$ was not defined as the negation of $S_{t}$. Likewise, a neither assignment does not violate excluded middle: the alternatives under inspection are $S_{t}$ and $L_{t}$, whose relation is precisely what is being tested.

The complement of speaking within $X$ remains well defined at every cue. It differs from listening at cues two, three, and four.

<a name="section-126-5"></a>

## 126.5 Test What the First Sentence Alone Would Support

Concepts · [Coverage](appendix-i.md#term-coverage)

Consider only the positive assertions in “Mira speaks and Sol listens,” at cue one, on the same two-person carrier. Add no exclusivity assumption and temporarily set aside the complete table.

Those assertions constrain the extensions by

$$
\{\text{Mira}\}\subseteq S_1\subseteq X,\qquad
\{\text{Sol}\}\subseteq L_1\subseteq X.
$$

There are four possible completions, depending on whether Sol also speaks and whether Mira also listens. Every completion covers $X$: Mira already belongs to $S_{1}$ and Sol to $L_{1}$.

Exclusion is not settled by those two positive assertions. The completion $S_{1}=\{\text{Mira}\}$, $L_{1}=\{\text{Sol}\}$ excludes overlap. The completion $S_{1} = L_{1}=X$ does not. The complete EX19 table selects the first of these possibilities by supplying the additional negative assignments.

An incomplete description can therefore settle one question while leaving another open. We should neither invent missing absences nor discard the conclusions that the positive information already supports.

This comparison also identifies why the formal key matters. The full construction’s classification follows from more than the first sentence considered in isolation.

<a name="section-126-6"></a>

## 126.6 Keep Extensional Results Within Their Semantic Scope

Concepts · [Meaning](appendix-i.md#term-meaning)

The calculations establish relations among declared extensions at specified cues. They do not establish that the ordinary words speaking and listening always belong to one lexical class.

Within this construction, the same predicate names yield all four combinations of exclusion and coverage. A claim that listening is identical to not speaking throughout the passage is defeated by the explicit memberships. At cue two, Mira is both speaking and listening. At cue three, Sol is neither.

These witnesses settle the proposed identity inside the constructed model. They do not establish how every community uses the words, whether an actual person’s attention can sustain particular activities, or which communicative practice is preferable.

A broader usage inquiry would need identified uses, relevant senses, contextual criteria, and evidence appropriate to the claim. A definition could impose a particular relation in a technical setting, but that stipulation would need to remain visible.

The semantic contribution of this case is a disciplined separation: the labels identify predicates; the source assigns their extensions; the stated tests classify those extensions.

<a name="section-126-7"></a>

## 126.7 Compare Role Converse with Predicate Complementation

Concepts · [Converse](appendix-i.md#term-converse) · [Role](appendix-i.md#term-role)

Now add the separate completed-transfer stipulation used in [Chapter 31](chapter-31.md): at cue one, Mira transfers message $m$ to Sol in event $e$. Define two role descriptions of that same completed event by

$$
\operatorname{Receives}(b,a,m,e)
\Longleftrightarrow
\operatorname{Sends}(a,b,m,e).
$$

In this construction, Sends names the completed transfer, rather than merely an attempted dispatch. Receives exchanges the participant argument positions while retaining message and event identity.

Thus $\operatorname{Sends}(\text{Mira},\text{Sol},m,e)$ and $\operatorname{Receives}(\text{Sol},\text{Mira},m,e)$ can both describe one transfer truly. Neither negates the other. This is a converse construction, not a complement relation.

Nor does the receiving description send the message back. A transfer in the reverse direction would require its own event and role assignment. Exchanging the positions in a description does not reverse the physical history.

The activity table alone supplied no particular message or completed transfer. That information entered through an additional stipulation. It also supplies no automatic conclusion about understanding or agreement; those would need their own criteria and grounds.

<a name="section-126-8"></a>

## 126.8 Compare Extensional Overlap with Action Compatibility

The occupancy table specifies activity assignments. A compatibility question introduces a rule about which assignments or actions are permitted under selected conditions.

Suppose a model permits at most one speaker at a cue on a shared channel. Cue two violates that capacity rule because both Mira and Sol are speaking. Cue three satisfies it because Mira alone speaks, even though Mira also belongs to listening.

Now impose a different model rule: no participant may belong to both activity predicates at one cue. Both cues two and three violate this rule. The capacity condition and the per-participant exclusion condition therefore reject different collections of assignments.

Each rule needs a stated purpose, domain, and basis if applied to an actual practice. The formal construction does not establish either as a physiological law. Adding such a rule changes admissibility; it does not change what the original table stipulated.

A permitted activity profile also does not establish a successful exchange. Receipt, timing, content, opportunity, or another selected outcome can require additional information and constraints. Compatibility should name the conditions whose simultaneous satisfaction is being assessed.

<a name="section-126-9"></a>

## 126.9 Change the Carrier Explicitly

Return to cue two, where $S_{2} = L_{2}=X$. The original carrier is covered and the two predicates overlap.

Construct a new comparison by adding Rao and explicitly stipulating that Rao does neither activity at that cue. Keep the earlier assignments for Mira and Sol:

$$
X'=X\cup\{\text{Rao}\},\qquad
S'_2=L'_2=\{\text{Mira},\text{Sol}\}.
$$

The overlap remains $\{\text{Mira},\text{Sol}\}$. The neither region is now $\{\text{Rao}\}$. Exclusion remains false, while coverage changes from true on $X$ to false on $X'$.

This result does not discover an omitted neither witness inside the original carrier. It changes the carrier and adds a membership assignment. Both classifications remain correct within their stated domains.

Rao’s absence from listening must be stipulated too. Saying that Rao does not speak would not establish that Rao does neither activity.

The comparison makes the boundary consequential. A coverage claim should retain who belongs to the collection being covered, together with the assignments needed to test it.

<a name="section-126-10"></a>

## 126.10 Preserve What the Analysis Has Established

The case record now contains the fixed carrier, four cue-indexed assignments, four-region occupancy, exclusion and coverage results, and the witnesses supporting them. It also retains the limits of the first sentence alone, the extra premise introducing a completed transfer, the separate compatibility rules, and the changed-carrier control.

These entries have different statuses. Memberships and added comparison conditions are stipulated. Region occupancies and classifications are deduced. Claims about actual language use, physiology, or communicative success would require further grounds.

The physical case required signed charge values, geometry, and a physical law. This case requires predicates, participants, contexts, and a specification of their interpretation. Both benefit from explicit conditions and checkable inferences; that shared method does not make their mechanisms or evidence interchangeable.\[126\]

[Chapter 127](chapter-127.md), Transferring Patterns between Domains, examines such proposed correspondences directly. It will identify the source structure, receiving question, interpretation map, preserved relations, and tests that distinguish a useful analogy from a demonstrated receiving-domain result.

SOURCE NOTE

\[126\] EX19 is the constructed passage and complete membership specification of [Chapter 31](chapter-31.md), used there and in later representation cases. The region partition and exclusion/coverage table follow directly from those assignments. The first-sentence comparison considers only its two positive assertions and explicitly suspends the additional complete-table premises. The completed-transfer converse reuses Chapter 31’s separate stipulation; the compatibility rules and Rao extension retain their declared scopes. The chapter reports no observed conversation, physiological test, corpus study, or universal lexical classification.
