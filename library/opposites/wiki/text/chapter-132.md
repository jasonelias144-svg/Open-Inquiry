[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 994](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=994) · [Previous](chapter-131.md) · [Next](reference-appendices.md)

# CHAPTER 132 An Open Atlas and the Next Inquiry

An atlas helps a reader locate a kind of relationship, recover the conditions under which it holds, and find a route into further investigation. Its usefulness depends on the distinctions it preserves and the questions it helps answer.

The atlas developed through this book remains open. A new case may require another relation, a different carrier, a richer representation, or a correction to an existing entry. An unanswered question can have a definite place without being assigned a premature answer.

The main chapters close by returning the work to the reader: how can these resources support one bounded inquiry, and what would make its result worth carrying forward?

<a name="section-132-1"></a>

## 132.1 Give Each Atlas Entry Enough Structure to Be Used

An entry should identify the kind of relation, its carrier and respect, the relevant test, an example, and the grounds for its stated status. Where dynamics matter, include the update and the conditions for its conclusion. Retain consequential limits and counterexamples.

This allows a reader to distinguish a complement from a converse, an inverse from an involution, and an equilibrium from an attracting state. Similar words or paired positions on a page do not establish these relationships.

A reader looking up an involution should be able to recover its defining equation and then ask whether it has fixed points. A reader looking up complementary predicates should be able to recover both exclusion and coverage on the declared carrier. The entry supplies a way to check the classification.

Completeness can be local. The four combinations of two Boolean questions exhaust those two questions. They do not exhaust every mathematical, physical, semantic, or practical meaning of opposition.

Keep that difference visible. A useful taxonomy can organize known cases while leaving its own boundaries open to examination.

<a name="section-132-2"></a>

## 132.2 Begin with One Question and a Declared Case

Consider the bounded question: must an involution send every state to a different state?

Take two maps on the same four-element carrier:

$$
X=\{0,1,2,3\},\qquad J(x)=3-x,\qquad K(x)=(-x)\bmod4.
$$

Their complete action is small enough to inspect:

| $x$ | $J(x)$ | $K(x)$ |
|-----|--------|--------|
| 0   | 3      | 0      |
| 1   | 2      | 3      |
| 2   | 1      | 2      |
| 3   | 0      | 1      |

Applying either map twice returns every state. Their fixed points differ:

$$
J^2=K^2=\operatorname{id}_X,\qquad
\operatorname{Fix}(J)=\varnothing,\qquad
\operatorname{Fix}(K)=\{0,2\}.
$$

Both maps are involutions. Only $J$ has no fixed point. The universal claim that every involution moves every state therefore fails; $K(0)=0$ supplies a decisive witness.

This result answers the stated question. It does not tell us which map represents the appropriate opposition in some further subject. That requires grounds for choosing an operation and interpreting its states.

The example also shows why an atlas needs qualifications. “Involution” and “involution without fixed points” identify different conditions. A compact entry should preserve the difference rather than quietly exclude the fixed points from its carrier.

<!-- FIGURE_INSERT_BEGIN 104 -->

<a name="figure-104"></a>

### Figure 104. An involution may exchange states or fix them

<img src="../images/plate-104.svg" alt="Figure 104. An involution may exchange states or fix them. The full reading and scope follow this plate.">

A final worked atlas entry tests a precise question: does returning every state after two applications require every state to move on the first? $$ X=\{0,1,2,3\},\quad J(x)=3-x,\qquad K(x)=(-x)\bmod4. $$

**Reading the figure.** Both maps satisfy the definition of an involution. Only $J$ moves every state. A compact atlas entry must preserve both its defining equation and the extra fixed-point test when that property matters.

**Scope.** Chapter 132.1–132.3. Exhaustive finite calculation on the stipulated four-element carrier. The figure settles a formal universal claim, not the interpretation of a particular real-world opposition.

\[Drawing: see [Figure 104](chapter-132.md#figure-104) in the PDF.\]

<!-- FIGURE_INSERT_END 104 -->

<a name="section-132-3"></a>

## 132.3 Leave a Bounded Result and a Precise Next Question

The reader can retain a short record: the question concerned involution and fixed points; the carrier was $X$; the two maps were specified; all four states were checked; $K$ supplied the counterexample; the remaining interpretive question is what would warrant selecting either map for another task.

No complete survey of opposites was needed to reach that result. The inquiry used enough structure to state and settle one claim.

A different question could now be chosen. What happens when these maps are composed? Which observations distinguish their actions? What does a proposed application need to preserve? Each question creates another bounded task with its own obligations.

The next step need not be expansion. A result may first need a clearer explanation, an independent proof check, a source comparison, or a test of whether its proposed interpretation fits the subject.

Stopping is also available when the current purpose has been met. Record the result and the remaining question so that continuation is possible without making continuation compulsory.

<a name="section-132-4"></a>

## 132.4 Keep the Active Questions Differentiated

The book leaves several kinds of inquiry available:

| Area          | Active question                                                                                   | Grounds needed for progress                                                        |
|---------------|---------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| Mathematical  | What does a representation preserve, lose, or fail to reflect?                                    | Declared structures, a proof, or an admitted counterexample                        |
| Physical      | Which observation discriminates the proposed models, and where does an idealization cease to fit? | Model assumptions, justified measurements, and comparison with the subject         |
| Semantic      | Which memberships and relations are supported at the stated cue and context?                      | Source passages, explicit assignments, and justified interpretation                |
| Practical     | Which fitting outcomes are available through the permitted actions?                               | A target, repertoire, information, path conditions, and evaluative criteria        |
| Collaborative | What changed after criticism, and what survives later use?                                        | Identifiable inputs, the objection, the incorporated change, and subsequent checks |

These questions can inform one another without sharing a single test. A formal counterexample can defeat an inference used in an application. It cannot supply observations that were never made. A source passage can motivate a distinction without proving a dynamic law.

The recurring task is to identify what would count as progress on the present question. More examples, more precise definitions, and more elaborate calculations do different work. Their value depends on what remains unresolved.

<a name="section-132-5"></a>

## 132.5 Supply the Missing Structure Before Extending the Mathematics

Some deferred routes require additional mathematical choices. The six binary coordinates used for hexagram encodings do not acquire a field multiplication merely because there are 64 words.

A return to $\operatorname{GF}(64)$ would need the multiplication and an identification with the chosen binary coordinates. A proposed Galois investigation would then need to specify the field structure, maps, and invariant information being studied. These are substantive additions to the representation.

A further Fourier construction likewise needs a defined carrier, function or amplitude space, transform convention, normalization, and inverse. [Chapter 28](chapter-28.md) distinguishes the six-dimensional binary indexing space from the 64-dimensional complex space of functions on its 64 elements. That distinction must survive any later correspondence.

Where a Fourier construction has already been defined and checked in a particular model, its result keeps those conventions. It does not automatically extend to every other signal, carrier, or physical interpretation.

Wavelets, further topology, and deeper information or game-theoretic studies can remain on the menu. Each should begin with a question, the needed definitions, and a criterion for assessing its result. A heading in a research program is a route to work, not the work’s completion.

<a name="section-132-6"></a>

## 132.6 Give Deferred Physical and Interpretive Studies Their Own Questions

A return to molecular hydrogen, $\mathrm{H}_2$, would begin by specifying the constituents and degrees of freedom represented, the chosen quantum model, the binding or state question being asked, and the grounds for checking the result. Naming attraction and repulsion does not supply that investigation.

Broader crystallographic and optical cases similarly need a specified structure or experimental arrangement, the operation under consideration, and the observable consequence that matters. A shared symmetry word alone does not establish a shared mechanism.

Expanded hexagram interpretations would require an identified textual or interpretive source and a checked connection to the chosen encoding. A binary transformation table does not establish what a traditional passage means. A traditional association does not prove a theorem about the binary operation.

These routes remain available because they can be made more definite. Their present status should identify the prerequisite or evidence still missing. An open entry becomes useful when it says what investigation would be needed to change that status.

<a name="section-132-7"></a>

## 132.7 Define Completion at the Scale Actually Achieved

The main sequence of 132 chapters closes here. The reference appendices have a further task: making the atlas, notation, prerequisites, transformations, cases, results, records, glossary, and reading routes easy to recover and use.

Completion of the edition requires those entries to match the arguments and conditions they summarize. Cross-references must lead to the intended result. A compressed theorem must retain its assumptions. An open problem must remain distinguishable from an established conclusion.

This is a bounded editorial and intellectual undertaking. It does not require the subject of opposites to be exhausted. It does require clarity about what has been developed, what remains conjectural, and which obligations are still pending.

The same applies to the proposals for teaching and collaboration. Their explicit procedures make evaluation possible. They do not substitute for evidence about their effectiveness with actual participants and tasks.

A usable edition can preserve its own routes of correction. The next version should be able to identify why a claim changed and what the change allows a reader to understand or check differently.

<a name="section-132-8"></a>

## 132.8 Let the Next Inquiry Earn Its Direction

The reader need not begin at the most abstract level or follow every deferred branch. Begin where there is a case worth understanding and a question whose answer would matter.

Declare what is being considered. Identify the relation being proposed and the conditions that make its test meaningful. Find a witness, derive a consequence, consult the source, or make the observation the claim requires. Let a failed test change the account.

Retain what the result establishes and what it leaves open. If a pattern is transferred, state the correspondence and test it in the receiving case. If a correction succeeds, carry its reason into the next use.

The atlas remains open wherever another case requires a distinction, a better argument, or a corrected result. Its continuation depends on inquiries that make those needs concrete.\[132\]

SOURCE NOTE

\[132\] The chapter returns to the atlas, open-question, and reference-appendix requirements developed in this book. The J and K maps are a new constructed finite control distinguishing involution from absence of fixed points. The field and transform prerequisites return to §28.12; the $\mathrm{H}_2$ and other deferred routes retain their status as proposed investigations. No exhaustive taxonomy, new molecular result, general transfer guarantee, or empirical educational or collaborative benefit is established by this closing synthesis.
