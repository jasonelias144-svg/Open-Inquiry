[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 705](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=705) · [Previous](chapter-94.md) · [Next](chapter-96.md)

# CHAPTER 95 Hexagram Change and Plural Interpretation

A configuration can change while its interpretation stays fixed. An interpretation can change while the configuration stays fixed. A record can also change because a different time window, participant, or predicate has been selected. These are distinct operations, even when their results happen to share a familiar figure.

The task is to retain what each operation actually does. This allows plural readings to become a disciplined comparison of questions, relations, and evidence rather than a collection of interchangeable impressions.

<a name="section-95-1"></a>

## 95.1 A Local Line Change Updates the Whole Pattern

**[Definition 95.1.1](chapter-95.md#section-95-1).** Retain the bottom-to-top encoding $x=(x_{1},\ldots,x_{6})\in\mathcal{H}=\{0,1\}^{6}$, with 0 for yin and 1 for yang. Let $m\in\mathcal H$ select the positions to change: $m_{i}=1$ means flip position $i$, and $m_{i}=0$ means retain it. Define

$$
F_m(x)=x\oplus m,
\qquad
(F_m(x))_i=x_i+m_i\pmod2.
$$

For the mask $e_{1}=100000$, changing the first line of 111111 gives 011111. The local description identifies the changed coordinate; the whole-pattern description identifies the resulting word. They describe the same update at different levels. A single-line change is therefore one kind of hexagram transformation.

For fixed $m$, applying $F_{m}$ twice returns the starting word. Two masks compose by XOR: $F_{n}(F_{m}(x))=F_{m\oplus n}(x)$. Distinct selected positions can be flipped in either order with the same final word. That algebraic fact does not make the intermediate configurations equal or their interpretations interchangeable.

Changing one line twice leaves zero net mask. A record of the initial and final words alone consequently does not recover how many changes occurred or in what order.

<a name="section-95-2"></a>

## 95.2 Current Line Form and Change Status Are Separate Data

A current yin/yang pattern does not identify which lines are marked to change. Retain the current word $x$ together with the mask $m$. Under the selected convention, the resulting word is $y=x\oplus m$.

The numerical labels for old and young forms appear in Legge’s explanatory note to the Shuo Gua.\[92\] The following change rule is explicitly described in I Ching with Clarity’s beginner instructions: 6 and 9 change; 7 and 8 remain as they are.\[95\]

| Recorded line | Current bit | Change flag | Resulting bit |
|---------------|-------------|-------------|---------------|
| 6, old yin    | 0           | 1           | 1             |
| 7, young yang | 1           | 0           | 1             |
| 8, young yin  | 0           | 0           | 0             |
| 9, old yang   | 1           | 1           | 0             |

Old and young do not name four changing forms. They distinguish the four combinations of present form and selected change status in this procedure. The young forms are retained in the stated update. These labels also provide no measured duration in seconds.

If every current word and every mask is admitted, the record space $\mathcal H\times\mathcal H$ has $64^{2}=4{,}096$ members. Equivalently, each of six positions has four possible records. This is a count for the declared representation, not a probability distribution over consultations.

The complete ordered pair $(x,y)$ also determines the mask, $m=x\oplus y$. Either record determines the stated endpoint transformation. Neither supplies a unique practical meaning for the result.

<a name="section-95-3"></a>

## 95.3 Distinguish Polarity Exchange from Position Changes

A selected-line flip keeps the other coordinates unchanged. Full complementation $C$ flips all six. Reversal $R$ changes the order of the six positions. Trigram exchange $S$ moves the upper and lower three-line blocks while retaining their internal order. EX03’s rotation $T$ shifts the positions cyclically.

For the bottom-to-top word 101100:

| Operation   | Result | What was specified                           |
|-------------|--------|----------------------------------------------|
| $F_{e_{1}}$ | 001100 | Flip position 1                              |
| $C$         | 010011 | Flip all positions                           |
| $R$         | 001101 | Reverse line order                           |
| $S$         | 100101 | Exchange trigram blocks                      |
| $T$         | 010110 | Move old position 1 to position 2 cyclically |

Some special inputs give the same output under several operations, as [Chapter 94](chapter-94.md) showed for 101010. The maps remain distinct because their action elsewhere differs.

A consultation using selected moving lines needs the selected-line record. Its outcome is not automatically the complement, reversal, or trigram exchange of the initial figure. The transformation must be calculated from its actual rule.

<a name="section-95-4"></a>

## 95.4 Several Textual Readings Can Address One Figure

Return to received hexagram 63, Ji Ji, encoded 101010. The selected Legge witness supports several different inquiries into this same figure.\[93\]

| Reading          | Question                                               | Selected textual basis                                                              |
|------------------|--------------------------------------------------------|-------------------------------------------------------------------------------------|
| Trigram relation | Which images occupy which places?                      | Fire below water in the Image                                                       |
| Line position    | What does a particular line statement emphasize?       | Line 5 compares sacrifices and sincerity; the top line presents immersion and peril |
| Process          | What temporal qualification accompanies the statement? | Favorable beginning can be followed by disorder                                     |

These readings direct attention to different textual features. None requires changing the binary word. A line-specific claim should identify its line; a process reading should identify the passage supplying its temporal relation. The first position does not acquire a universal historical meaning merely because an analyst calls it a beginning.

An inner/outer reading likewise needs a declared relation between the two blocks and what they represent. If lower is assigned to an internal condition and upper to an external condition, the analyst must identify whose interior and exterior are meant and why the assignment is appropriate. That convention cannot be inferred from the six digits alone.

A received passage, a translator’s explanation, and a new practical application can participate in one inquiry while retaining their separate grounds.

<a name="section-95-5"></a>

## 95.5 Fix One Constructed Case for a Stronger Comparison

EX19 supplies a completely stipulated activity record. The participants are always Mira and Sol. Write $Sp_{t}$ for its speaking set and $Li_{t}$ for its listening set; this notation avoids confusing the speaking predicate with the trigram-exchange map $S$.

| Cue | Speaking set $Sp_{t}$        | Listening set $Li_{t}$       |
|-----|------------------------------|------------------------------|
| 1   | $\{\text{Mira}\}$            | $\{\text{Sol}\}$             |
| 2   | $\{\text{Mira},\text{Sol}\}$ | $\{\text{Mira},\text{Sol}\}$ |
| 3   | $\{\text{Mira}\}$            | $\{\text{Mira}\}$            |
| 4   | $\varnothing$                | $\varnothing$                |

These are the shared case’s givens. They are not observations of an actual conversation or evidence about physiological multitasking.

Select the first three cues for a six-position speaking record. The lower block records Mira across cues 1–3; the upper block records Sol across the same cues:

$$
x=
\bigl(
\mathbf1_{Sp_1}(\text{Mira}),
\mathbf1_{Sp_2}(\text{Mira}),
\mathbf1_{Sp_3}(\text{Mira}),
\mathbf1_{Sp_1}(\text{Sol}),
\mathbf1_{Sp_2}(\text{Sol}),
\mathbf1_{Sp_3}(\text{Sol})
\bigr)
=111010.
$$

The fourth cue remains part of EX19 but lies outside this initial window. The two trigrams now have explicitly assigned participant roles. They are not silently made inner and outer, earlier and later, or better and worse.

<!-- FIGURE_INSERT_BEGIN 66 -->

<a name="figure-66"></a>

### Figure 66. Two summaries together can still conceal an assignment

<img src="../images/plate-66.svg" alt="Figure 66. Two summaries together can still conceal an assignment. The full reading and scope follow this plate.">

The same six-bit report can be grouped by participant or by cue. Knowing both marginal counts does not always identify the underlying matrix of who spoke when. $$ B(x)=(x_1+x_2+x_3,\;x_4+x_5+x_6),\qquad K(x)=(x_1+x_4,\;x_2+x_5,\;x_3+x_6). $$

**Reading the figure.** Mira speaks at cue 1 in A but cue 2 in B; Sol occupies the other cue. Each participant speaks exactly once and exactly one participant speaks at each of the first two cues. The summaries therefore match even though $100010\ne010100$.

**Scope.** Chapter 95.5–95.8. This is a constructed speaking-predicate record, not an observed conversation or a judgment about communication quality. In another stipulated case, the two summaries do recover the full word; the failure demonstrated here is not a universal failure of every report.

\[Drawing: see [Figure 66](chapter-95.md#figure-66) in the PDF.\]

<!-- FIGURE_INSERT_END 66 -->

<a name="section-95-6"></a>

## 95.6 Read the Same Configuration by Participant and by Cue

A participant reading follows the two three-position blocks. Mira’s 111 records speaking at all three selected cues. Sol’s 010 records speaking only at the middle cue. A compressed report retains each participant’s number of speaking cues:

$$
B(x)=(x_1+x_2+x_3,\ x_4+x_5+x_6)=(3,1).
$$

A cue-based reading instead compares positions belonging to the same cue: 1 with 4, 2 with 5, and 3 with 6. The joint speaking states are $(1,0),(1,1),(1,0)$. A compressed report retains how many participants speak at each cue:

$$
K(x)=(x_1+x_4,\ x_2+x_5,\ x_3+x_6)=(1,2,1).
$$

Both readings concern 111010 with the same actors, predicate, and cue assignments. Their different grouping answers different questions. $B$ answers how many selected cues involve each participant speaking; $K$ answers how many participants speak at each selected cue.

The full block strings retain more detail than $B$. The full labeled cue pairs retain more detail than $K$. Compression is a further operation, not an unavoidable property of either viewpoint.

<a name="section-95-7"></a>

## 95.7 Test Adequacy with Counterexamples

Compare the original word with two constructed alternatives. The roles of the six positions remain fixed in every row.

| Word   | Participant totals $B$ | Cue totals $K$ |
|--------|------------------------|----------------|
| 111010 | $(3,1)$                | $(1,2,1)$      |
| 111100 | $(3,1)$                | $(2,1,1)$      |
| 010111 | $(1,3)$                | $(1,2,1)$      |

The first two rows have the same $B$ but disagree about when two participants speak together. Participant totals alone cannot recover that cue assignment. The first and third have the same $K$ but disagree about which participant speaks at all three cues. Cue totals alone cannot recover that role assignment.

These are specific failures of sufficiency. They do not make either summary useless. Each exactly answers its declared counting question. Its inadequacy appears when it is asked to answer a different question requiring distinctions it discarded.

Neither summary establishes whether the participants agree, understand one another, or complete a communication task. Those questions require information about content and interaction that this activity record does not provide.

<a name="section-95-8"></a>

## 95.8 Combining Readings Can Recover More Without Recovering Everything

For this particular $x$, $B=(3,1)$ and $K=(1,2,1)$ together recover the complete word. Mira’s total 3 forces her block to be 111. Subtracting those three entries from the cue totals determines Sol’s block 010.

That recovery is conditional on the particular summaries. It does not hold for every word. The distinct configurations 100010 and 010100 both have $B=(1,1)$ and $K=(1,1,0)$. One assigns the first speaking cue to Mira and the second to Sol; the other exchanges those assignments. Even the combined totals leave that distinction unresolved.

Plural readings can therefore supply complementary constraints. Their combination should be checked against the target question rather than assumed complete because several perspectives agree.

In general, a target answer $q$ can be recovered from a report $h$ only if

$$
h(u)=h(v)\quad\Longrightarrow\quad q(u)=q(v)
$$

for the admitted configurations $u,v$. A combined report $h=(B,K)$ can have smaller fibers than either component. It still needs the same test. The examples show both successful recovery at one selected record and failure of universal recovery.

<a name="section-95-9"></a>

## 95.9 Track What an Interpretation or Transformation Preserves

Changing from the participant reading to the cue reading leaves the underlying $x$ unchanged. The selected coordinates, their values, and their assigned referents remain fixed; the questions and grouping change.

Applying $S$ to $x$ with participant roles held fixed instead produces 010111. It exchanges who has the 111 and 010 speaking histories. $K$ stays $(1,2,1)$, while $B$ changes from $(3,1)$ to $(1,3)$. If participant labels are exchanged along with the blocks, the same transformation can instead serve as a relabeling of the description. The treatment of labels determines which claim is being made.

Complementation has another meaning under these predicates. $C(x)=000101$ records the negation of speaking at each selected participant-cue slot. It does not record listening. The actual listening word for the same slots is 011110. At cue 2 both people speak and listen; at cue 3 Sol does neither. Those facts defeat the identification of listening with not speaking in this fixed case.

A useful opposition or invariance claim must therefore retain its predicate, carrier, operation, and question. Preserving a count or a geometric relation does not establish preservation of every interpretation.

<a name="section-95-10"></a>

## 95.10 Temporal Change Needs a Record of Time

Because EX19 specifies cue 4, the next three-cue window can be calculated. Cues 2–4 give Mira 110 and Sol 100, so the new word is 110100. This change discards cue 1 and introduces cue 4; it is not EX03’s cyclic rotation of the old six positions.

The first-window word alone cannot determine that update across all possible continuations. Construct a different history with the same first three cues but with both participants speaking at cue 4. Its first-window word is still 111010, while its next-window word is 111101. The original and alternative histories therefore require different outputs from the same initial six-bit report.

A law updating that report needs either additional information about the incoming cue or constraints excluding one continuation. The actual EX19 continuation is known because it was stipulated separately.

This distinction also matters when a resulting consultation figure is interpreted temporally. The selected change rule determines another pattern. Calling that pattern a future situation adds an interpretive assertion; predicting an actual event adds a further claim requiring its own grounds. An algebraic arrow by itself supplies neither a duration nor a causal mechanism.

<a name="section-95-11"></a>

## 95.11 Compare Readings under a Declared Question

Different readings can be compatible because they answer different questions. The participant and cue totals illustrate this directly. They can also compete: two readings may make incompatible claims about the same participant, cue, action, or textual passage. Naming both as perspectives does not resolve that disagreement.

For a textual inquiry, assessment includes fidelity to the identified passage, line position, translation, and commentary being used. For a constructed representation, it includes correct encoding, preservation of required distinctions, and explicit counterexamples. For a practical application, it also includes whether the proposed interpretation helps answer its stated question under actual conditions.

A stage-based reading needs a justified correspondence between positions and stages. An inner/outer reading needs a specified boundary and bearer. A trigram reading needs an account of the two blocks and their relation. Their names alone do not certify adequacy.

Revising a reading is productive when it repairs a failed correspondence or recovers a needed distinction. Changing the question can also be legitimate, provided the change is acknowledged rather than used to conceal a failure to answer the original one.

<a name="section-95-12"></a>

## 95.12 Plurality as an Organized Inquiry

The same configuration can support several exact readings, and several configurations can receive the same compressed report. Keeping those two directions distinct makes interpretation easier to evaluate. A reading selects relations from a record; a transformation changes the record according to a law; an application connects either to a situation and question.

The six-line language provides a compact place to practice these distinctions. Selected line changes, whole-pattern operations, participant blocks, cue relations, and textual perspectives can each be retained without being made substitutes for one another.

This comparison concerns how counterpart relations depend on the chosen operation and how apparently conflicting perspectives can preserve different features. Compatibility is established through their actual claims and conditions. Disagreement remains available for examination where those claims collide.

[Chapter 96](chapter-96.md) turns to mutual arising in the Tao Te Ching, retaining this distinction between a source’s formulations and the formal relations used to investigate them.

SOURCE NOTE

\[95\] I Ching with Clarity, “Trace the changes,” selected beginner instructions on 6/9 changing, 7/8 remaining, and the construction of a relating hexagram. The companion “Change” page supplies the named old/young distinction; the numerical labels are also explicit in Legge’s explanatory note 1 to the Shuo Gua, cited in 92. These sources identify the described procedure, not a universal chronology or evidence of prediction. <https://www.onlineclarity.co.uk/learn/beginners/trace-the-changes/> <https://www.onlineclarity.co.uk/learn/beginners/change/>
