[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 67](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=67) · [Previous](chapter-7.md) · [Next](chapter-9.md)

# CHAPTER 8 An Atlas and Its Uses

An atlas helps a reader find a route through a subject. Its entries identify useful distinctions, the conditions under which they apply, and the questions that remain.

For this inquiry, a useful map must accommodate several kinds of relation without requiring every example to occupy one exclusive category. It must also distinguish an exact result inside a model from a proposed interpretation of something beyond that model.

<a name="section-8-1"></a>

## 8.1 A Map of Questions

A list of paired words provides starting material. An atlas adds enough information to examine what those words mean in a particular use.

The names increase and decrease suggest directions, but they leave the observable and time interval unspecified. Giving and receiving suggest related roles, but they leave the event and participants to be identified. Truthfulness and care suggest concerns that may cooperate, but their names alone do not establish a particular outcome.

An entry therefore begins with a question. Are we asking whether exactly one predicate holds, whether a process undoes another, whether goals can be met together, or how contributions support an activity?

The question determines which distinctions matter. It does not determine the answer by preference. Once the carrier, definitions, and conditions are fixed, a proposed classification must satisfy its test. A useful purpose cannot turn a failed restoration into a successful inverse.

Different maps can serve different purposes while remaining answerable to the same evidence.

<a name="section-8-2"></a>

## 8.2 The First Atlas

Here, a carrier is the collection of things represented: cases, values, ordered pairs, configurations, or some other declared kind. Its members must suit the question.

For predicate rows, let $A,B\subseteq X$ be the extensions of two predicates on a fixed nonempty classical carrier. Other rows require the additional structure stated in them.

| Relation or pattern            | Carrier                                   | Guiding question                                                  | Characteristic test                                                                                                       |
|--------------------------------|-------------------------------------------|-------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| Classical complement           | Cases $X$                                 | Must exactly one predicate hold?                                  | $B=X\setminus A$.                                                                                                         |
| Classical contrariety          | Cases $X$                                 | Are the predicates exclusive, with a neither case?                | $A\cap B=\varnothing$, $A\cup B\ne X$.                                                                                    |
| Classical subcontrariety       | Cases $X$                                 | Do the predicates cover $X$, with a both case?                    | $A\cup B=X$, $A\cap B\ne\varnothing$.                                                                                     |
| Ordered poles or regions       | Ordered values, or cases measured on them | Where do the selected regions lie?                                | Specify the order, cuts, boundaries, and attained values.                                                                 |
| Presence and eligible lack     | Cases eligible for a feature              | What counts as lacking this feature?                              | Take the feature’s complement within the eligible carrier.                                                                |
| Involutive reversal            | States or values $X$                      | Does applying one map twice restore every input?                  | $J(J(x))=x$ for all $x\in X$.                                                                                             |
| Converse relation              | Ordered pairs of declared sorts           | Is the same relation described with argument positions exchanged? | $R^\smile(y,x)$ exactly when $R(x,y)$.                                                                                    |
| Inverse operations             | Input and output sets $D,E$               | Do the operations undo each other on their stated domains?        | For $F:D\to E$, $G:E\to D$, require $GF=\mathrm{id}_D$, $FG=\mathrm{id}_E$.                                               |
| Opposed scalar changes         | Changes in a chosen observable            | Are the nonzero changes oppositely signed?                        | Use one orientation and compare the signed changes.                                                                       |
| Conflict of joint requirements | Permitted configurations $K$              | Can separately satisfiable requirements be met together?          | Their nonempty satisfaction sets have empty intersection.                                                                 |
| Functional complementarity     | Realized contributions within an activity | How do contributions fit a specified outcome?                     | State the goal and background; the strong local pattern is the four-case test in [Section 7.3](chapter-7.md#section-7-3). |

In the inverse row, $GF$ means apply $F$ first and then $G$; $\mathrm{id}$ leaves its input unchanged. The complement row gives the contradictory-pair pattern under the fixed classical interpretation.

This is an initial map. Its rows are not mutually exclusive, and they do not claim to exhaust everything that may deserve study as an opposition.

The presence/lack row, for example, can instantiate the complement row once its eligible carrier and feature are defined. An ordered pair of regions can also have a contrary membership pattern. The different headings retain different information about those cases.

Nor is every relation in the table an instruction to act. Classifying two predicates as complements does not establish which should be preferred. Finding an inverse operation does not establish that exercising it is worthwhile or available.

<a name="section-8-3"></a>

## 8.3 Four Complete Profiles Within One Fragment

The classical predicate fragment admits an exact coarse classification.

Let $E=1$ when $A\cap B=\varnothing$, and $E=0$ otherwise. Let $C=1$ when $A\cup B=X$, and $C=0$ otherwise. These tests record exclusion and coverage.

On $X=\{a,b,c,d\}$, all four combinations have explicit witnesses:

| Profile            | $(E,C)$ | Extensions                   | Both or neither witnesses    |
|--------------------|---------|------------------------------|------------------------------|
| Complementary      | $(1,1)$ | $A=\{a,b\}$, $B=\{c,d\}$     | No both; no neither.         |
| Contrary           | $(1,0)$ | $A=\{a\}$, $B=\{b\}$         | No both; $c,d$ are neither.  |
| Subcontrary        | $(0,1)$ | $A=\{a,b,c\}$, $B=\{b,c,d\}$ | $b,c$ are both; no neither.  |
| Overlap with a gap | $(0,0)$ | $A=\{a,b\}$, $B=\{b,c\}$     | $b$ is both; $d$ is neither. |

Each test has two possible results. Their two results therefore give exactly four combinations, and the table realizes each combination on this carrier. That proves completeness for this coarse question.

Additional assumptions can prevent some profiles from occurring. If the predicates are defined as exact complements, their profile is already fixed. A smaller carrier may also prevent some combinations of occupied regions.

The four profiles describe a predicate pair. They should be distinguished from the four membership statuses of an individual case: first only, second only, both, and neither.

A profile records whether the both and neither regions are occupied. It does not retain the identities or numbers of all their members. Two pairs can share a profile while differing in many other respects.

The final row also illustrates why classification and significance are separate questions. Its membership pattern is completely determined. Whether the pair forms an illuminating opposition for some further inquiry remains to be assessed. The row does not establish probabilistic independence.

<a name="section-8-4"></a>

## 8.4 Several Classifications of One Case

Take the ordered carrier

$$
T=\{-2,-1,0,1,2\},
$$

with lower region $A=\{-2,-1\}$, upper region $B=\{1,2\}$, and reversal $J(x)=-x$.

The regions are contrary: they do not overlap, and $0$ belongs to neither. They are also ordered lower and upper regions. The transformation $J$ exchanges them and satisfies $J(J(x))=x$.

These are several warranted descriptions of one fixed construction. We have not changed the example to obtain each classification.

The zero is especially informative. It is self-paired under $J$, while belonging to neither selected region. Self-pairing under a map and membership in two predicates ask different questions. There is no inconsistency between those answers.

Now take $U(n)=n+1$ and $D(n)=n-1$ on the integers. Their signed changes are opposed, and the maps are mutual inverses. Neither map is itself an involution: applying $U$ twice gives $n+2$, while applying $D$ twice gives $n-2$.

A property must therefore remain attached to its proper bearer. The pair supports an inverse relationship; neither individual operation satisfies the two-step self-return test.

Multiple classification is useful because it retains such connections. It becomes misleading when properties of one part of the record are silently transferred to another.

<a name="section-8-5"></a>

## 8.5 What Changes When the Context Changes

Return to the overlap-with-gap example:

$$
X=\{a,b,c,d\},\qquad A=\{a,b\},\qquad B=\{b,c\}.
$$

Restrict the carrier to $V=\{a,c\}$. The retained extensions are $A_V=\{a\}$ and $B_V=\{c\}$. They now form a complementary pair on $V$.

The overlap witness $b$ and the neither witness $d$ have both been removed. The changed classification has an explicit reason: it concerns a restricted carrier.

The earlier result remains correct on $X$. The new result belongs to the restricted entry. Keeping both records preserves what changed.

This does not mean that restricting a carrier always changes a profile. An actual complement pair remains relatively complementary under restriction, as [Chapter 3](chapter-3.md) showed, even when one retained category becomes empty.

Other changes require equally clear records. Moving a threshold changes a predicate rule. Obtaining a missing measurement changes what is known about a case. Altering a resource budget changes the admitted configurations. These are distinguishable operations.

In particular, unknown membership cannot supply a neither witness. A neither witness requires grounds for both predicate failures. An atlas that confuses those statuses would make its classification depend on missing information rather than the declared relation.

<a name="section-8-6"></a>

## 8.6 What an Entry Should Retain

An entry needs enough information to reconstruct its claim. For a compact working record, retain:

| Field                          | Information to preserve                                                         |
|--------------------------------|---------------------------------------------------------------------------------|
| Question and provenance        | What is being investigated, and where the example or proposal came from.        |
| Carrier and context            | The admitted things, relevant times, conditions, and reference frame.           |
| Interpretation and definitions | What the terms, predicates, relations, and operations mean here.                |
| Proposed descriptors           | The candidate classifications and which part of the case each describes.        |
| Test and result                | The argument, calculation, observation, or counterexample supporting the claim. |
| Function and evaluation        | What the distinction enables, which goal matters, and the criteria used.        |
| Limits and next question       | What remains unknown, excluded, untested, or dependent on further conditions.   |

These fields distinguish kinds of information. Their separation does not prove that they can vary independently. Definitions can constrain which descriptors are possible, and a chosen goal can constrain which contributions count as completing the task.

Provenance also deserves a precise role. A source may call a pair inverse without specifying an inverse operation. Recording that wording preserves the source assignment. It does not establish the restoration identities.

Conversely, a new explicit construction may satisfy those identities even when the source did not supply them. That construction should receive its own definition and result. It should not be inserted retrospectively into the source’s argument.

An atlas can thus preserve an inquiry’s history while allowing its current claims to become more precise.

<a name="section-8-7"></a>

## 8.7 An Unresolved Candidate

Suppose an entry initially contains only the pair open/closed and asks whether exactly one description must hold.

The words alone leave the carrier, boundary, and meaning of open unsettled. An unresolved entry can record those missing conditions without assigning a final category.

To examine possible meanings, construct hypothetical states with an aperture coordinate $q\in[0,1]$.

Under one proposal, define open by $q>0$ and closed by $q=0$. These predicates are complementary on the stated carrier.

Under another proposal, define open as fully open, $q=1$, and closed as $q=0$. They are contrary on the same carrier: $q=1/2$ is a neither witness.

Both model results are exact. Choosing between the interpretations for an actual system requires the relevant usage and subject facts. The constructions alone do not settle that application.

The unresolved status can therefore be specific: candidate interpretations have been tested, while their adequacy for the intended case remains open.

Other statuses should remain distinct. A failed inverse test refutes that inverse claim under its fixed definitions. An undefined operation requires a domain repair before the proposed calculation. An unknown observation calls for information. These situations require different next steps.

<a name="section-8-8"></a>

## 8.8 From a Classification to a Transformation

An atlas can help generate further inquiry.

Given a predicate on $X$, form its relative complement. Given ordered values, vary the thresholds and inspect the resulting regions. Given a relation, exchange its argument positions to obtain its converse. Given a bijection, examine its inverse on the proper input and output sets.

These constructions preserve their particular rules. They do not establish one common operation for every kind of opposition.

A generated pair also needs examination. A relation can equal its converse. An involution can have fixed cases. A threshold region can be empty. The generation rule does not guarantee two populated, distinct poles.

Classification can then lead to a question about change. Does an available action exchange the regions, preserve them, remove a gap, or alter the carrier? Does a sequence restore the original configuration, or only a selected feature?

For example, the update $x\mapsto-2x$ gives the trajectory

$$
1,\ -2,\ 4,\ -8,\ \ldots.
$$

The sign alternates, but the magnitude grows. Two updates restore the original sign, not the original value. A record retaining only sign would conceal that difference.

A static label cannot replace the account of the actual updates and retained information.

<a name="section-8-9"></a>

## 8.9 Routes Through the Book

Different questions lead to different parts of the inquiry.

Chapters 10–20 develop the descriptive language: carriers, predicates, relations, scope, units, and claim status. Chapters 12–14 provide the fuller treatment of predicate regions and their classification.

Chapters 21–30 examine transformations, including inverse and converse operations, involutions, symmetry, and invariants.

Chapters 31–39 move from pairs to configurations and joint constraints. Chapters 40–49 examine representations and the distinctions they preserve or lose.

Chapters 50–61 address trajectories, stability, feedback, reachability, and the resources required for response. These questions become necessary when a proposed balance must be realized or maintained through time.

Chapters 100–110 examine purpose, choice, power, care, conflict, and repair. They provide a route from a description of what works to an appraisal of what is worth doing.

Part XII returns to the method as a whole. [Appendix A](appendix-a.md) gathers the expanded atlas, with conditions, examples, tests, and characteristic confusions.

These routes can be used selectively. A reader investigating one claim may follow its question to the relevant test, then return to the larger case.

<a name="section-8-10"></a>

## 8.10 Using an Open Atlas

To use the atlas, begin with a bounded question and enough context to interpret it. Find the relevant row, state its conditions, and seek the evidence its test requires.

Retain multiple descriptors when each is warranted. Keep unresolved fields visible. When a test fails, preserve the conditions and the decisive counterexample so that the same claim can be corrected precisely.

The atlas can grow through new examples, new distinctions, and revised interpretations. Its openness concerns the extent of the inquiry. It leaves exact bounded results intact unless their assumptions or arguments are shown to fail.

As an exercise, use $T=\{-2,-1,0,1,2\}$. Begin with lower values $x<0$ and upper values $x>0$, together with $J(x)=-x$. Then assign zero to the lower region only.

Record which membership profile changes, whether $J$ remains an involution, and whether it still exchanges the two selected regions. Changing one boundary rule need not change every other property of the construction.
