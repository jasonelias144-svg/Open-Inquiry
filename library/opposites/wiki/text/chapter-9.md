[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 74](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=74) · [Previous](chapter-8.md) · [Next](part-ii.md)

# CHAPTER 9 From a Question to a First Relational Map

Consider this constructed scene:

“At cue one, Mira speaks and Sol listens.”

The chapter develops a small relational map from this description. The scene is a declared example, not a report of an observed conversation. Its stated assignments make the steps and their limits explicit.

<a name="section-9-1"></a>

## 9.1 Begin with a Bounded Question

We could ask whether the participants understand one another, whether their activity is cooperative, or whether speaking and listening should be called opposites. Those questions require different evidence.

Begin with something narrower:

At cue one, do the speaking and listening predicates divide the declared participants exclusively and exhaustively?

This asks whether every participant satisfies exactly one predicate. It does not yet ask what the participants communicate or whether the arrangement is desirable.

The bounded question gives us a specific test without pretending that the test answers everything interesting about the scene.

<a name="section-9-2"></a>

## 9.2 Declare the Participants and Assignments

Let the participant carrier be

$$
X=\{\text{Mira},\text{Sol}\}.
$$

For each cue $c$, let $S_c$ collect the participants assigned the speaking activity, and let $L_c$ collect those assigned the listening activity at that cue.

For cue one, stipulate the complete assignment:

| Participant | Speaking at cue one | Listening at cue one |
|-------------|---------------------|----------------------|
| Mira        | Yes                 | No                   |
| Sol         | No                  | Yes                  |

Thus

$$
S_1=\{\text{Mira}\},\qquad
L_1=\{\text{Sol}\}.
$$

The negative entries are part of the construction. They are not inferred from the opening sentence’s failure to mention other activities.

No general rule defines listening as not speaking. The two predicates receive their assignments separately, and we then examine their relation.

The context includes the two named participants and this cue. It does not silently include every person nearby or every stage of an extended conversation.

The assignments also supply no measurements of attention, comprehension, agreement, or physiological capability. Those would require additional descriptions and evidence.

<a name="section-9-3"></a>

## 9.3 Test the Local Relation

First test exclusion. No participant belongs to both sets:

$$
S_1\cap L_1=\varnothing.
$$

Then test coverage. Together the sets include every member of the declared carrier:

$$
S_1\cup L_1=X.
$$

Therefore

$$
L_1=X\setminus S_1.
$$

The two extensions are complementary on $X$ at cue one. Each participant belongs to exactly one of them.

This is an exact result under the stated assignments. Its certainty does not enlarge its scope. It does not prove that the words speaking and listening always name complementary activities.

The qualifying phrase matters: these extensions, on this carrier, at this cue.

A lexical or empirical claim would ask whether some wider interpretation supports a similar relation. The present construction does not settle that further question.

<a name="section-9-4"></a>

## 9.4 Distinguish Givens from Inferences

Suppose we had only the opening sentence, together with the declared carrier.

“Mira speaks” gives positive membership in $S_1$. “Sol listens” gives positive membership in $L_1$. Those two statements already establish coverage on the two-person carrier: each person satisfies at least one predicate.

They leave exclusion unsettled. The sentence does not say whether Mira also listens or whether Sol also speaks.

As a partial membership description, it admits different completions. Assigning both unreported memberships false gives the complementary pair above. Assigning Mira’s listening membership true creates an overlap while retaining coverage.

We should therefore preserve a mixed result: coverage follows from the positive information; exclusion requires further information.

The complete toy supplies that information through its two stipulated negative entries. The complement classification is then derived from all four assignments.

This distinction avoids two errors. Missing information need not make every conclusion unknown, and a justified partial conclusion does not license filling every remaining entry by assumption.

<a name="section-9-5"></a>

## 9.5 Change the Cue While Retaining the Carrier

Now extend the constructed passage with a second complete assignment:

At cue two, each participant both speaks and listens.

The participant carrier remains $X$, but

$$
S_2=L_2=X.
$$

Coverage still holds. Exclusion fails: both Mira and Sol belong to the intersection. The local profile is now an overlapping cover, or subcontrary pattern.

There is no contradiction between this result and the cue-one classification. The two results concern different cue-indexed extensions.

The longer construction also includes two further cues. At cue three, Mira has both activities while Sol has neither. At cue four, both participants have neither. These are complete assignments, including their negative memberships.

They supply further local profiles. Cue three has overlap and a gap. Cue four has exclusion without coverage.

The passage thus varies the context while keeping the participant carrier fixed. It does not establish a physiological finding about simultaneous activities, and the sequence of assignments alone supplies no mechanism explaining the changes.

<a name="section-9-6"></a>

## 9.6 Decide What a History Contains

What should a classification of the whole passage classify?

One answer is to retain each person together with the cue. The carrier then has eight person-and-cue cases:

$$
Y=X\times\{1,2,3,4\}.
$$

Let $\widehat S$ and $\widehat L$ record speaking and listening on these cases. Their four membership regions are:

| Membership status | Person-and-cue cases                             |
|-------------------|--------------------------------------------------|
| Speaking only     | $(\text{Mira},1)$                                |
| Listening only    | $(\text{Sol},1)$                                 |
| Both              | $(\text{Mira},2),(\text{Sol},2),(\text{Mira},3)$ |
| Neither           | $(\text{Sol},3),(\text{Mira},4),(\text{Sol},4)$  |

On this carrier, the pair has overlap and a gap. The passage’s first cue cannot supply the profile for all eight cases.

A different question retains people alone and asks whether each has spoken at least once or listened at least once during the passage.

Under those definitions, both participants belong to both categories:

$$
S_{\mathrm{any}}=L_{\mathrm{any}}=X.
$$

This pair is an overlapping cover. The aggregation has discarded the cue at which each activity occurs. It cannot show that both activities occur at every cue; cue four explicitly shows otherwise.

The two history descriptions are different representations of the same constructed assignments. Their different classifications are explained by their carriers and predicate rules.

“The whole passage” is therefore not a sufficient specification of the question.

<a name="section-9-7"></a>

## 9.7 Add Directed Relations Only When Supplied

The cue-one table assigns activities to people. It does not state who addresses whom, which message is involved, or whether any message is received.

A one-person predicate and a directed relation answer different questions. Knowing that Mira speaks and Sol listens does not, by itself, identify the object of Sol’s listening.

To study a particular completed transfer, we could add an event $e$, a message $m$, a sender Mira, and a recipient Sol. Fix the event’s time and define sending and receiving as two role descriptions of that same completed transfer.

Describing Mira as sending $m$ to Sol and Sol as receiving $m$ from Mira then exchanges the participant positions while retaining the event and message.

That is a converse relationship in the added event model. It is additional structure, not a result extracted from the original two unary predicates.

An attempted transmission would need its own description. An attempt alone does not supply the completed event that this added model stipulates.

Likewise, receipt and understanding are different questions. The event definition does not establish a further comprehension claim unless such a condition is included and supported.

<a name="section-9-8"></a>

## 9.8 Ask What the Arrangement Contributes

We can now introduce a functional question, provided its goal is explicit.

Suppose a chosen allocation rule requires one participant to have the speaking assignment and the other to have the listening assignment, with no additional activity assignments at that cue.

Cue one meets this rule. Cue two does not. The difference follows from the selected allocation criterion, not from a general judgment that one pattern is always better communication.

Even complementarity of the two extensions does not settle this allocation goal. Consider a separate proposed assignment:

$$
S=\varnothing,\qquad L=X.
$$

These sets are complements on $X$, but there is no speaking assignment. The structural test passes while the chosen functional requirement fails.

For a task that requires an actual instruction to be understood, the allocation test would also be incomplete. Message content, delivery, comprehension, and other relevant conditions would need their own account.

The relation between activities and a shared undertaking is therefore a further layer of the map.

A useful next proposal might reverse the cue-one assignments at another cue, giving Sol the speaking assignment and Mira the listening assignment. That would address a different requirement if sharing those positions were adopted as a goal.

Its appropriateness and availability would still depend on the task, participants, and permitted changes. A role pattern alone supplies neither a permanent identity nor a universal rule for distributing roles.

<a name="section-9-9"></a>

## 9.9 Extend or Correct the Map Precisely

Several next steps are possible, and their differences should remain visible.

We could obtain missing information about an incompletely described cue. We could examine another cue, change the predicate definitions, add a message relation, or propose an intervention. Each changes a different part of the inquiry.

We could also enlarge the carrier. Suppose Rao is added at cue two, with both of Rao’s activity memberships explicitly stipulated false.

The enlarged carrier is

$$
X'=\{\text{Mira},\text{Sol},\text{Rao}\}.
$$

Keep the original assignments for Mira and Sol. They remain both cases, while Rao is a neither case. On $X'$, the pair now has overlap and a gap.

This does not reveal a previously overlooked member of $X$. It defines a larger carrier. The original coverage claim remains correct on the original two-person carrier.

Calling Rao silent would not supply both negative assignments. Not speaking leaves listening unsettled.

A record can also require correction. If an analyst had inserted an unsupported negative entry, removing it would correct the description rather than demonstrate a change in the participant’s activity.

What changes in a record and what changes in the represented situation are distinguishable questions. They can occur together: recording a new context may require a revised entry. The account should name both changes when both occur.

<a name="section-9-10"></a>

## 9.10 Retain a First Working Map

The opening inquiry can now be retained in a compact form:

| Field               | Cue-one entry                                                                                                        |
|---------------------|----------------------------------------------------------------------------------------------------------------------|
| Question            | Do speaking and listening divide the declared participants exclusively and exhaustively?                             |
| Carrier and context | Mira and Sol at cue one.                                                                                             |
| Predicates          | Speaking assignment $S_1$; listening assignment $L_1$.                                                               |
| Givens              | $S_1=\{\text{Mira}\}$, $L_1=\{\text{Sol}\}$, with complete memberships stipulated.                                   |
| Test and result     | Empty intersection and full union; complementary extensions on $X$.                                                  |
| Status              | Constructed assignments; derived local classification.                                                               |
| Open extensions     | Directed communication, understanding, goals, later cues, and available interventions require further specification. |

This map retains the result together with what makes it true. It also keeps further questions available without pretending they have already been answered.

The same procedure can begin with an observation rather than a stipulation. In that case, the record must retain how the memberships were established, which cases were examined, and where information remains incomplete.

As an exercise, begin again with only the two positive claims at cue one. Identify which of exclusion and coverage can already be settled on $X$. Then add the complete negative assignments and state the stronger result they permit.

Finally, compare the person-and-cue history with the at-least-once history. Identify the information retained by one representation and discarded by the other.

Part I has introduced relations through examples and an initial map. Part II develops a more precise descriptive language for carrying those distinctions into further inquiries.
