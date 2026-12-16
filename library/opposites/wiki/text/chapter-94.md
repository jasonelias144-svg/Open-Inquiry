[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 697](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=697) · [Previous](chapter-93.md) · [Next](chapter-95.md)

# CHAPTER 94 The I Ching as a Language of Configurations

A configuration can be read at several levels: the marks it contains, their positions and combinations, the transformations relating it to other configurations, and the meanings brought to those relations. The I Ching offers a particularly compact setting for examining these levels together.

The earlier mathematical chapters established operations on six-line patterns. Here the question changes: how can such patterns become a language for describing situations? The answer requires an account of interpretation as well as a count of configurations. It also requires an identified text when a claim concerns the received work.

<a name="section-94-1"></a>

## 94.1 Fix the Alphabet and the Reading Direction

Use EX03’s convention throughout:

$$
\mathcal H=\{0,1\}^{6},\qquad
x=(x_1,x_2,x_3,x_4,x_5,x_6),\qquad
|\mathcal H|=64.
$$

Position 1 is the bottom line; position 6 is the top. For this encoding, 0 denotes a divided yin line and 1 an undivided yang line. A horizontal word such as 101100 lists those positions from bottom to top, left to right. Its lower trigram is 101 and its upper trigram 100.

There are eight possible three-line patterns. Choosing an ordered lower and upper pattern gives $8\times8=64$ hexagrams. Exchanging the blocks changes their positions even when both remain present.

Retain all six digits, including initial zeros. The word 010101 has six positions; treating it as the number 10101 loses the displayed orientation and width unless those conventions are restored separately. A binary integer label also differs from a received hexagram number. Any correspondence between them needs an explicit lookup.

This is a mathematical representation of the line forms. It does not assign moral value, physical force, probability, or a particular recommendation to either digit.

<a name="section-94-2"></a>

## 94.2 Read the Text as an Additional Source of Structure

The Shuo Gua, in Legge’s translation, connects the six-line construction with heaven, earth, and human affairs, and distinguishes the positions occupied by the line forms. Elsewhere it associates trigrams with natural phenomena, bodily parts, and family roles. These are textual associations, not consequences of the multiplication $2^{6}$.\[92\]

A source-based reading must therefore preserve more than the code. The hexagram statement, a particular line statement, a commentary, and a translator’s explanatory note are identifiable contributions. A modern interpreter may use them together, but should retain which passage supplied which association.

History also exceeds a sequence of numbers. An ordering is one feature of an edition or arrangement; questions about textual layers, transmission, interpretation, and translation need their own evidence. Encoding the received figures does not settle those questions.

Calling the system a language is useful here in a declared sense: there are distinguishable signs, rules for combining and transforming them, and practices of interpreting their use. A binary carrier specifies the available configurations. A dictionary or interpretive practice supplies further relations.

<a name="section-94-3"></a>

## 94.3 Positions Are Distinct Places Before They Receive Roles

The same line form can occur in different positions. Knowing $x_{2}=1$ does not tell us $x_{5}$, and it does not make the second and fifth line statements interchangeable. A position is an index; a line form is the value occupying it. Their combination can become an interpreted role.

One application might treat the lower and upper trigrams as two interacting participants. Another might treat six positions as six stages. These readings add different assignments. Nothing in the tuple definition alone identifies a participant, makes a stage temporal, or equates upper with better.

This separates two kinds of change. Moving a value while keeping the positional roles fixed changes the represented configuration. Relabeling the positions and moving their meanings with them can instead describe the same situation in another convention. The record must say which is intended.

A cyclic coordinate shift is consequently not automatically the passage of time. If position 1 means evidence and position 2 means review, moving a 1 between them does not perform a review. A process interpretation needs actual transition rules in addition to the permutation.

<a name="section-94-4"></a>

## 94.4 Declare the Roles for One Application

For illustration, construct a six-question register for reviewing a small research report. These roles are assigned for this example; they are not translations of the traditional line positions.

| Position, bottom to top | Condition recorded by 1                               | Block                   |
|-------------------------|-------------------------------------------------------|-------------------------|
| 1                       | The question is bounded                               | Preparation and support |
| 2                       | Relevant primary material is available                | Preparation and support |
| 3                       | The proposed claim passes the declared evidence check | Preparation and support |
| 4                       | A draft states the claim                              | Expression and review   |
| 5                       | Independent review has passed                         | Expression and review   |
| 6                       | Distribution is authorized                            | Expression and review   |

Here 0 means that the named condition is not met. It is not a general definition of yin as failure or of yang as success. Nor does a line value explain why a condition is unmet. A review awaiting completion and a completed unsuccessful review can both leave the condition “review has passed” false.

The criteria for passing an evidence check or review must be supplied outside the six bits. A flag asserting success is not itself the supporting argument. The names identify questions to be answered; the records supporting their answers remain necessary.

<a name="section-94-5"></a>

## 94.5 Distinguish Legible Patterns from Procedural Fit

Add the following rules to this constructed procedure:

$$
x_3\leq x_1,\qquad x_3\leq x_2,\qquad
x_5\leq x_3,\qquad x_5\leq x_4,\qquad
x_6\leq x_5.
$$

For bits, $x_{i}\le x_{j}$ says that condition $i$ cannot be marked satisfied while condition $j$ is unsatisfied. Thus a passing evidence check requires a bounded question and available material; passing independent review requires that check and a draft; authorization requires passing review.

Let $A\subseteq\mathcal H$ contain the patterns satisfying all five rules. There are 12 such patterns. To count them, separate two cases. If $x_{3}=0$, then $x_{5}=x_{6}=0$, while $x_{1},x_{2},x_{4}$ are free, giving 8 patterns. If $x_{3}=1$, then $x_{1}=x_{2}=1$. With $x_{4}=0$ there is 1 possibility; with $x_{4}=1$ there are 3 possibilities for $(x_{5},x_{6})$: 00, 10, 11. This adds 4.

The other 52 words remain legible. They can record violations of the declared procedure. For example, 000001 says that distribution was authorized while all five other conditions were unmet. Its syntax is clear; its relation to the rules is adverse.

These constraints are stipulations of this example. They do not follow from the six-line alphabet, and they are not laws governing every actual research process.

<!-- FIGURE_INSERT_BEGIN 65 -->

<a name="figure-65"></a>

### Figure 65. A valid word need not be a permitted configuration

<img src="../images/plate-65.svg" alt="Figure 65. A valid word need not be a permitted configuration. The full reading and scope follow this plate.">

The six-line syntax admits all $2^6=64$ words. A constructed report procedure admits only those satisfying five prerequisite implications. Syntax alone does not enforce the procedure. $$ A=\bigl\{x\in\{0,1\}^6:\; x_3\leq x_1,\ x_3\leq x_2,\ x_5\leq x_3,\ x_5\leq x_4,\ x_6\leq x_5\bigr\},\quad |A|=12. $$

**Reading the figure.** Shaded cells satisfy all five declared dependencies; the unshaded ones remain syntactically possible. The marked black cell A has passed its evidence and draft conditions but not review or authorization; complementing all positions leads to C outside the stipulated fitting set.

**Scope.** Chapter 94.4–94.8. The report roles and prerequisites are constructed for illustration; the shaded set is not the traditional meaning of any hexagram. Changing a record’s bits is not the same as performing the corresponding practical actions.

\[Drawing: see [Figure 65](chapter-94.md#figure-65) in the PDF.\]

<!-- FIGURE_INSERT_END 65 -->

<a name="section-94-6"></a>

## 94.6 Read a Configuration and a Limited Sequence

The word 111100 records a bounded question, available material, a passing evidence check, and a draft, while passing independent review and authorization remain absent. It belongs to $A$. In this register, its lower trigram 111 and upper trigram 100 summarize the assigned blocks.

If review subsequently passes and distribution is then authorized, the record can change through

$$
111100\ \longrightarrow\ 111110\ \longrightarrow\ 111111.
$$

Each arrow changes one named condition. The first changes position 5; the second changes position 6. All three records satisfy the rules. Within this particular procedure, $x_{6}=1$ forces every other condition to be 1, so 111111 is its only fitting pattern with authorization present.

The written arrows describe the updates; they do not cause the review or authorization. Actual use requires evidence that the corresponding events occurred. The schema also permits other starting patterns and sequences. Its positions need not become a universal six-stage chronology.

The same pattern can recur in many reports. A mathematical note and a textual study might both have code 111100 while differing in every substantive claim and source. Reuse comes from asking the same six questions of different cases. It does not make the six bits an exact description of either report.

<a name="section-94-7"></a>

## 94.7 Apply the Transformation Table Without Changing Its Meaning

Retain EX03’s operations:

$$
\begin{aligned}
C(x)&=(1-x_1,1-x_2,1-x_3,1-x_4,1-x_5,1-x_6),\\
R(x)&=(x_6,x_5,x_4,x_3,x_2,x_1),\\
S(x)&=(x_4,x_5,x_6,x_1,x_2,x_3),\\
T(x)&=(x_6,x_1,x_2,x_3,x_4,x_5).
\end{aligned}
$$

$C$ complements the line values; $R$ reverses the stack; $S$ exchanges the two trigrams while preserving each block’s internal order; $T$ moves the old first line to position 2, cyclically returning the old sixth to position 1. Applying them to the report record gives:

| Operation on 111100 | Result, bottom to top | Satisfies the example’s rules? |
|---------------------|-----------------------|--------------------------------|
| $C$                 | 000011                | No                             |
| $R$                 | 001111                | No                             |
| $S$                 | 100111                | No                             |
| $T$                 | 011110                | No                             |

For example, $C$ produces a record with passing review and authorization but no passing evidence check or draft. The result is still a member of $\mathcal H$. It is outside $A$.

Thus a bijection of the syntax carrier need not preserve the application’s fitting set. If $f$ is proposed as an application symmetry, preserving fit would require at least $f(A)=A$. Preserving a particular answer or relation requires its own additional condition.

A transformation table therefore supplies exact counterpart patterns. It does not supply a warrant to perform a counterpart action, a guarantee that the result is permitted, or an interpretation of that action as beneficial.

<a name="section-94-8"></a>

## 94.8 Keep Pairing and Invariance Relative to the Operation

Complementation changes every binary word and satisfies $C^{2}=\mathrm{id}$, so it partitions the 64 words into 32 pairs. This is the complement-pair construction used here. Its definition does not depend on adjacency in a received sequence.

Reversal and trigram exchange each fix 8 words and exchange the other 56 in 28 pairs. Rotation has 14 orbits with lengths 1, 2, 3, or 6. These are the results established in Chapters 25–26; their distinct orbit structures remain attached to their distinct operations.

A fixed point expresses an equality such as $R(x)=x$. It does not automatically express a balanced situation or a stable equilibrium. The word 111111 is fixed by reversal and trigram exchange while containing only one line type. Its satisfaction of the constructed report procedure likewise comes from that procedure’s predicates and rules.

Even an invariant numerical report can omit decisive positional information. The report $w(x)=\sum_i x_i$ counts yang lines, and $R,S,T$ preserve it. Yet 111100 and its reversed word 001111 both have count 4 while only the former satisfies this example’s rules. Count preservation does not preserve the roles that the count discarded.

<a name="section-94-9"></a>

## 94.9 Check a Small Correspondence with the Received Text

A selected textual witness makes the distinction between pattern and interpretation concrete. Legge’s line statements for received hexagram 63 identify the first, third, and fifth lines as undivided and the others as divided. For 64 the arrangement is reversed. His translated Image places water above fire in 63 and fire above water in 64.\[93,94\]

| Received number and name | Word, bottom to top | Lower trigram | Upper trigram |
|--------------------------|---------------------|---------------|---------------|
| 63, Ji Ji 既濟           | 101010              | 101, fire     | 010, water    |
| 64, Wei Ji 未濟          | 010101              | 010, water    | 101, fire     |

Here $C$, $R$, $S$, and $T$ all send 101010 to 010101. They nevertheless remain different maps: on 100000 their respective outputs are 011111, 000001, 000100, and 010000. A shared result for one input cannot identify which operation was applied.

The selected 63 statement combines favorable initial circumstances with the possibility of later disorder. The selected 64 statement concerns a crossing that approaches completion yet encounters difficulty. Its Image calls for discrimination among things and their positions, while 63’s calls for anticipating trouble.\[93,94\] These passages contain temporal qualifications and practical judgments beyond a count of line values.

The correspondence records two figures and selected passages. It does not establish one interpretation for all complementary pairs. The line-form descriptions also do not supply a separate record of which lines are changing in a particular consultation.

<a name="section-94-10"></a>

## 94.10 A Reusable Schema Retains Its Parameters

A schema consists of more than a pattern. In the constructed application, it includes the six predicates, their subjects, the evidence criteria, the rules connecting them, and the question being asked. Holding these assignments fixed allows the same pattern to classify many cases.

For cases with all recorded conditions determined, let $e_{Q}:X\to\mathcal H$ encode situations for a declared question and convention $Q$. A desired answer $q$ can be recovered from the code alone only if it is constant on each fiber of $e_{Q}$:

$$
e_Q(s)=e_Q(s')\quad\Longrightarrow\quad q(s)=q(s').
$$

[Chapter 48](chapter-48.md) established this recovery condition. If $q$ asks whether authorization is present in this register, the last bit suffices. If $q$ asks what the report argues, the code does not suffice. If another convention uses position 6 for an entirely different condition, the convention must also be known.

A finite pattern can consequently instantiate a reusable schema across indefinitely many cases. The repetition lies in their shared structure under the chosen questions. Additional source passages, names, narratives, and contextual facts can enrich an interpretation, but their contribution belongs to the complete interpretive record.

<a name="section-94-11"></a>

## 94.11 Preserve Uncertainty and Test the Mapping

An unknown condition must not silently become 0. If the record is $(1,1,1,1,?,0)$, the compatible completed words are 111100 and 111110. Both satisfy the example’s rules. Until the review status is established, choosing one would add information that the record does not contain.

The question mark is an uncertainty marker for the analyst’s record, not a newly discovered traditional line form. Likewise, a selected binary predicate need not adequately represent every contrast. If both and neither are possible for the intended categories, the encoding must retain those possibilities rather than erase them by declaration.

A useful application can be assessed by concrete questions. Do different readers applying the same criteria assign the same bits? Are the source records sufficient to check those assignments? Can two cases with the same code require different answers to the stated task? Does a proposed transformation preserve the relevant conditions?

The constructed report procedure answers some of these questions exactly because its rules are given. Whether a hexagram-based practice improves actual judgment is a further question about its use, comparison, and results. A formal operation or compelling interpretation alone does not settle it.

<a name="section-94-12"></a>

## 94.12 Configuration as a Meeting Place of Form and Interpretation

The six-line system makes several levels available in one compact setting. Line forms supply distinguishable values. Positions and trigram combinations supply organization. Transformations supply exact relations between patterns. Texts and declared applications supply interpretive grounds. A particular use connects those grounds to a question.

The levels can support one another without becoming interchangeable. A textual reading can motivate a structural question; a calculation can reveal an invariant worth investigating; an application can expose a distinction that the chosen encoding omitted. Each return can refine the representation or the question.

The analysis distinguishes configuration, counterpart, invariant, and interpretation. The language permits several precise comparisons while requiring an account of what each comparison preserves. [Chapter 95](chapter-95.md) develops that inquiry through hexagram change and plural interpretation, retaining the same formal conventions while comparing different readings.

SOURCE NOTES

\[92\] The I Ching, Shuo Gua, James Legge translation, selected Chapter II paragraph 4 and Chapters VII–XI on trigram associations, as reproduced in the online Appendix 5. The translated classic and Legge’s separate explanatory footnotes are treated as distinct textual contributions. No attribution of the modern bit operations or constructed report procedure to ancient authors is made. <https://ratmachines.com/philosophy/i-ching/appendix-5>

\[93\] The I Ching, received hexagram 63, Ji Ji 既濟, James Legge translation, selected six line-form descriptions, hexagram statement, and Image. The bottom-to-top binary word is transcribed from the explicit divided/undivided descriptions. Only this selected correspondence and interpretive scope are used. <https://ratmachines.com/philosophy/i-ching/hexagram-63>

\[94\] The I Ching, received hexagram 64, Wei Ji 未濟, James Legge translation, selected six line-form descriptions, hexagram statement, and Image. The binary transcription is checked independently of the page’s decorative rendering. This is a selected textual reading, not a full historical or consultation-method study. <https://ratmachines.com/philosophy/i-ching/hexagram-64>
