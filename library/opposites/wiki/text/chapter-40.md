[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 278](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=278) · [Previous](part-v.md) · [Next](chapter-41.md)

# CHAPTER 40 Patterns as Representational Systems

A six-bit word has a structure before its positions have been assigned roles in an application. It can later record six settings, describe selected activities, or label cases in another defined inquiry. The structure supports such uses; the interpretation states which use is intended.

A representational claim therefore needs more than recognition of a recurring shape. It needs a subject, assigned roles, a correspondence, and a question the resulting report is meant to answer.

<a name="section-40-1"></a>

## 40.1 The Pattern Carrier

Concepts · [Representation](appendix-i.md#term-representation)

Use the six-bit carrier

$$
H=\{0,1\}^6.
$$

There are 64 ordered words, since each of six distinguished positions has two possible values. Write $x_{1},\ldots,x_{6}$ in bottom-to-top line order when using EX03’s six-line notation, with the book’s convention 0 for yin and 1 for yang.

At this stage, the calculation records positions and values. It does not assign those positions to particular people, forces, decisions, or times. An application must add those roles.

Nor does every application have to use every word. A subject may realize only part of $H$, depending on its constraints and the selected features.

<a name="section-40-2"></a>

## 40.2 Operations Before Application

The earlier line operations are defined on all $H$. For the word 100111, they give:

| Operation            | Rule on positions or values                 | Result |
|----------------------|---------------------------------------------|--------|
| $C$: complement      | Replace every bit $x_{i}$ by $1-x_{i}$      | 011000 |
| $R$: reversal        | Reverse the six positions                   | 111001 |
| $S$: block exchange  | Exchange the first and last three positions | 111100 |
| $T$: cyclic rotation | Move the last position to the first         | 110011 |

These results follow from the defined code operations and coordinate order. Their existence does not establish corresponding changes in every subject to which the words might be applied.

A transformation map also need not describe physical motion or elapsed time. Iterating it, treating its positions as moments, or implementing it through a device introduces further structure. The distinction is between what the code operation does and what its application is claimed to mean.

<a name="section-40-3"></a>

## 40.3 A Representational Assignment

One useful scheme declares a subject carrier $X$ and an encoding

$$
e:X\to H.
$$

The subject states might be mathematical assignments, stipulated scenarios, or states defined for an empirical inquiry.

**[Definition 40.3.1](chapter-40.md#section-40-3).** The interpretation of a code word can be recorded by its compatible subject states:

$$
\mathcal I(h)=\{s\in X:e(s)=h\}.
$$

This makes the direction of the correspondence explicit. A word can have several compatible states, one, or none within the declared subject carrier. Defining that interpretation does not establish that a compatible state actually occurs.

**[Definition 40.3.2](chapter-40.md#section-40-3).** If the selected question is $q:X\to V$, a proposed answer-reading map $d:H\to V$ is faithful for that question when

$$
d(e(s))=q(s)
\qquad\text{for every admitted }s.
$$

This condition concerns the stated question. It does not require recovery of every property of the subject.

<a name="section-40-4"></a>

## 40.4 Two Uses of One Six-Bit Carrier

For an abstract record of six independent binary settings, take $X=H$ and $e$ to be the identity. Each position names one setting, with 1 meaning enabled and 0 disabled. All 64 words occur in this stipulated model.

The word 100111 then reports settings $1,4,5,6$ enabled and settings $2,3$ disabled. Complementing the word gives the record in which every setting is toggled. Whether an actual apparatus permits such a command remains an action-model question.

For another use, let $X$ consist of all activity assignments for the two named participants in EX19. Each can be speaking or not, and listening or not, giving four Boolean indicators and 16 assignments.

The six positions will now record those four activities and two derived classifications. The switch-setting interpretation and the activity interpretation use different subject carriers and role assignments, even though their report words belong to the same $H$.

<a name="section-40-5"></a>

## 40.5 The Constructed Communication Record

Write $a,b,c,d$ for the activity indicators in this order: Mira speaks, Mira listens, Sol speaks, Sol listens. Define exclusion $E$ and coverage $\mathrm{Cov}$ by (Definitions 13.1.1 and 13.1.2, applied to these indicators; in this chapter $C$ names the complement)

$$
\begin{aligned}
E&=\neg(a\land b)\land\neg(c\land d),\\
\mathrm{Cov}&=(a\lor b)\land(c\lor d).
\end{aligned}
$$

Exclusion means that neither participant is assigned both activities. Coverage means that each is assigned at least one. Encode

$$
e(a,b,c,d)=(a,b,c,d,E,\mathrm{Cov}).
$$

The shared case stipulates the following four cues:

| Cue | Activity assignment                | Six-bit record |
|-----|------------------------------------|----------------|
| 1   | Mira only speaks; Sol only listens | 100111         |
| 2   | Each both speaks and listens       | 111101         |
| 3   | Mira does both; Sol does neither   | 110000         |
| 4   | Both do neither                    | 000010         |

These positive and negative assignments are givens of the constructed passage. No zero is inferred from narrative silence, and the construction supplies no physiological measurement.

The encoding realizes 16 words, rather than all 64, because the final two bits are fixed by the first four. The first four bits recover the complete activity assignment in this toy carrier. They do not record message content, duration, intentions, or every condition of an actual exchange.

<a name="section-40-6"></a>

## 40.6 A Code Transformation Can Break the Interpretation

Apply full six-bit complement $C$ to the cue-one record:

$$
C(100111)=011000.
$$

Its first four bits say that Mira only listens and Sol only speaks. That assignment has exclusion and coverage both true, so its consistent record is 011011, not 011000. The complemented word lies outside $e[X]$.

The code operation is well defined, but it fails to preserve this encoding’s realized range. Thus it cannot correspond to a total subject-state transformation under the unchanged encoding.

**[Definition 40.6.1](chapter-40.md#section-40-6).** More generally, a proposed subject transformation $f:X\to X$ and code transformation $\tau:H\to H$ agree exactly when

$$
e(f(s))=\tau(e(s))
\qquad\text{for every }s\in X.
$$

In particular, $\tau$ must send $e[X]$ into $e[X]$. That necessary condition already fails for full complement in the activity example. The same operation had a valid setting-toggle interpretation in the independent-setting model.

The difference comes from the assigned roles and constraints, not from a change in the underlying six-bit syntax.

<a name="section-40-7"></a>

## 40.7 An Exact Transformation with Recomputed Flags

There is a faithful code operation for inverting all four activity indicators. Let

$$
f(a,b,c,d)=(1-a,1-b,1-c,1-d).
$$

De Morgan’s laws applied to the Boolean definitions show that exclusion after this inversion equals the former coverage, and coverage equals the former exclusion. Hence the matching code rule is

$$
\tau(x_1,\ldots,x_6)
=(1-x_1,1-x_2,1-x_3,1-x_4,x_6,x_5).
$$

It complements the four activity bits and exchanges the two classification bits. For cue one, it gives 011011. This rule satisfies $e\circ f=\tau\circ e$ on all 16 activity assignments.

The semantic distinction has therefore led to a specific constructive correction. A valid application needs the transformation appropriate to its encoding, including the dependencies among its fields.

This correspondence establishes a transformation of the stipulated records. Realizing the changed activities would additionally require an account of actions and conditions in the represented process.

<a name="section-40-8"></a>

## 40.8 A Changed Convention Is Another Comparison

Return to the six-setting model. Under the convention 1=enabled, all-disabled is encoded 000000. If the convention is changed to 1=disabled, the same subject state is encoded 111111.

The word changed while the setting values did not. The dictionary changed with it. Under the original fixed dictionary, by contrast, 000000 and 111111 describe different states.

Both comparisons use complement at the code level. One changes the encoding convention; the other encodes a change of setting values under a retained convention. Their meanings follow from the complete correspondence, not the printed strings alone.

Conventions can be chosen differently without being equally convenient for every task. Once a convention is fixed, fidelity and transformation compatibility remain questions that can be checked.

<a name="section-40-9"></a>

## 40.9 Completeness Is Relative to the Question

The full activity encoding retains its four stipulated indicators. Suppose instead that a report retains only $(E,\mathrm{Cov})$.

Across all 16 activity assignments, that pair cannot identify who speaks. Cue one’s assignment and the assignment in which Mira only listens and Sol only speaks both report $(1,1)$, while their named activity indicators differ.

Yet the same report answers the selected exclusion and coverage questions exactly. Its limitation concerns the further information it omits, rather than failure to answer every question it was designed to retain.

The scope matters. Among only the four displayed cues, the four classification pairs are distinct. That restricted lookup can identify a cue. Extending the subject carrier to all 16 assignments removes that unique identification. The dictionary and its stated range must travel with the result.

Similarly, a single six-bit word has only 64 possible values. Under one fixed encoding, it cannot uniquely distinguish more than 64 subject states. Additional context, variable-length sequences, or a larger code can support a larger task, but those additions change the full representation being assessed.

<a name="section-40-10"></a>

## 40.10 Reusable Structure and Explicit Application

One pattern carrier can support several applications because the assignments of subject, positions, values, and questions can differ. A shared structure can guide comparison between them. The comparison becomes assessable through the encoding and the properties it preserves.

The six-line convention, independent-setting model, and constructed activity record therefore need separate interpretation records. Their common use of $H$ does not make every operation on $H$ meaningful in the same way for every subject.

Nor does a successful formal interpretation establish an empirical application. If a code is used to describe an observed process, the report needs the procedure, reference conditions, and evidence supporting that assignment.
