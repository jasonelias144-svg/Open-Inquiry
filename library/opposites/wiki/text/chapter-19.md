[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 141](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=141) · [Previous](chapter-18.md) · [Next](chapter-20.md)

# CHAPTER 19 Unknown, Inapplicable, and Ill-Formed

A missing answer can have several sources. The relevant facts may be unknown, an operation may exclude the proposed input, or an expression may fail the declared rules of the language. A well-defined claim can also receive a definite negative answer.

These situations call for different records and different next steps. Distinguishing them lets an inquiry remain unresolved without changing the truth conditions it has already adopted.

<a name="section-19-1"></a>

## 19.1 Four Questions in the Record

**[Definition 19.1.1](chapter-19.md#section-19-1).** Formation asks whether an expression follows the declared grammar, arity, and sort rules. Applicability asks whether the relevant admission conditions hold. Truth asks whether an admitted claim holds under its interpretation. Evidence asks what the inquirer has established.

| Record       | Question it answers                                       | Example                                 |
|--------------|-----------------------------------------------------------|-----------------------------------------|
| Unknown      | Does the current information settle the answer?           | An unrecorded membership at $d$         |
| False        | Does the interpreted, applicable claim fail?              | $P(d)$, when $d\notin A$                |
| Inapplicable | Does the proposed input fail an admission condition?      | A real reciprocal requested at zero     |
| Ill-formed   | Does the expression fail this language’s formation rules? | A counter predicate applied to a person |

Treat these as fields with their own questions. In particular, truth in a complete model and an observer’s knowledge of that truth can differ.

<a name="section-19-2"></a>

## 19.2 A False Claim Can Be Unknown to an Observer

Concepts · [Absence](appendix-i.md#term-absence)

Retain the complete reference model

$$
X=\{a,b,c,d\},\qquad A=\{a,b\},\qquad B=\{b,c\},
$$

with predicates $P,Q$ interpreted by $A,B$. Every membership is classically true or false. The claim $P(d)$ is false because $d\notin A$. The case $d$ is an admitted counter, and $P$ applies to every member of $X$; its negative answer is a valid evaluation.

Now attribute a smaller record to an observer. Suppose it supplies complete membership answers only for $a,c$. It does not include the full extensions we stipulated for the reference model. The observer’s information leaves $P(d)$ unresolved, even though we can evaluate it in that complete model.

Learning the missing answer can change the observer’s record without changing $d$’s membership. The unknown annotation describes the state of the inquiry. It assigns neither an extra truth value nor a membership degree of one half.

<a name="section-19-3"></a>

## 19.3 Unobserved Membership and an Empty Region

Concepts · [Absence](appendix-i.md#term-absence)

Let $O=\{a,c\}$ be the observed cases. In the reference model, the both region is $R_{11}=\{b\}$, so

$$
R_{11}\cap O=\varnothing,
\qquad R_{11}\ne\varnothing.
$$

No observed member belongs to both predicates, although a shared member exists. The observation record alone cannot establish exclusion on $X$.

If a separate argument proves that a region is empty, it necessarily has no observed member either. Known emptiness and absence from the observation record can therefore coexist. They answer different questions about the population and the evidence.

Likewise, not knowing whether a case satisfies $P$ or $Q$ does not place it in the neither region. That region requires both negative memberships. A question mark in the record supplies neither of them.

<a name="section-19-4"></a>

## 19.4 An Undefined Operation Needs an Applicability Record

Concepts · [Absence](appendix-i.md#term-absence) · [Well-formedness and typing](appendix-i.md#term-well-formedness-and-typing)

For operation records, use the partial numerical notation

$$
\rho:\mathbb R\rightharpoonup\mathbb R,
\qquad \rho(x)=1/x\quad\text{for }x\ne0.
$$

The partial arrow records that some numerical inputs have no assigned output. The admitted domain is $D=\mathbb R\setminus\{0\}$. Within the ordinary total-map fragment, the same rule is represented as a map $D\to\mathbb R$.

At an admitted input, $\rho(2)=1/2$ is true and $\rho(2)=3$ is false. A request for $\rho(0)$ instead fails the domain condition. This operation supplies no number to compare with a proposed result.

We can still make a classical assertion about that failure. Define the total admission predicate

$$
\operatorname{Admit}_\rho(x)\iff x\ne0.
$$

Then $\operatorname{Admit}_\rho(0)$ is false. This does not assign a value to $\rho(0)$.

The partial notation is an operation record, not a new truth-value semantics. Evaluating formulas containing an unvalued application would require an explicit policy. The classical claims here use admitted terms. For example, $x\rho(x)=1$ is asserted for $x\in D$.

If an input’s value is unknown, its admission may itself be unresolved. That differs from the known exclusion of zero. A language encoding $D$ as a strict input type may report the exclusion as a type failure; the declaration determines the diagnostic label.

<a name="section-19-5"></a>

## 19.5 Ill-Formedness Is Relative to a Declared Language

Concepts · [Absence](appendix-i.md#term-absence) · [Well-formedness and typing](appendix-i.md#term-well-formedness-and-typing)

Declare $P$ as a unary predicate on the counter carrier $X$, and Mira as an entity of a separate person sort. Then $P(d)$ is well-formed and false in the reference model. The expression $P(\text{Mira})$ fails the declared argument-sort requirement. The expression $P(a,b)$ supplies the wrong number of arguments.

These failures concern construction before truth evaluation. Another language could introduce a predicate on people or a relation with two arguments. That requires declarations and meanings; it does not repair the original expression silently.

The distinction also applies to connective structure. A connective expecting two formulas needs both operands. Recognizable symbols and a plausible intended meaning do not by themselves form the required expression.

Correcting formation, establishing applicability, and finding a negative truth answer are consequently different achievements.

<a name="section-19-6"></a>

## 19.6 Uncertainty as a Family of Complete Candidates

Concepts · [Uncertainty](appendix-i.md#term-uncertainty)

For a well-formed, applicable sentence $\varphi$, retain a nonempty family $K$ of complete classical interpretations compatible with the current record. Keep the language and reference conditions fixed.

**[Definition 19.6.1](chapter-19.md#section-19-6).** Call the sentence settled true relative to $K$ if every candidate makes it true, and settled false if every candidate makes it false. It is unresolved when some candidate makes it true and another makes it false.

Each candidate still gives an ordinary classical answer. The unresolved status records variation across candidates. It is a status of the available account, rather than an additional truth value inside each interpretation.

The family can encode missing memberships, uncertainty about an intended interpretation, or both, provided its entries specify those alternatives. Agreement throughout $K$ remains conditional on how $K$ was selected and on the reliability assumptions attached to the record.

<a name="section-19-7"></a>

## 19.7 An Unresolved Classification

Concepts · [Uncertainty](appendix-i.md#term-uncertainty)

Return to the observer who knows only the answers at $a,c$:

$$
a:10,\qquad c:01.
$$

Each label gives the ordered answers for $P,Q$. Leave both answers at $b,d$ open. For these two predicates on $X$, there are sixteen complete assignments consistent with this partial record. The following four completions already show that every coarse class remains possible:

| Answers at $b$ | Answers at $d$ | $(E,C)$ | Class              |
|----------------|----------------|---------|--------------------|
| $10$           | $01$           | $(1,1)$ | Complementary      |
| $00$           | $00$           | $(1,0)$ | Contrary           |
| $11$           | $11$           | $(0,1)$ | Subcontrary        |
| $11$           | $00$           | $(0,0)$ | Overlap with a gap |

These are alternative completions of the observer’s record. The final row agrees with the complete reference model.

Learning that $b$ satisfies both predicates establishes $E=0$, while coverage remains open. Learning that $d$ satisfies neither then establishes $C=0$. The observation has disclosed the reference model’s existing witnesses.

An unresolved classification is therefore a legitimate research state with explicit candidate rows. It introduces no fifth coarse class or fifth membership region. A classification can also be settled before every individual membership is known, whenever sufficient witnesses or general rules settle its defining tests.

<a name="section-19-8"></a>

## 19.8 Compatible Alternatives and Conflicting Premises

Concepts · [Uncertainty](appendix-i.md#term-uncertainty)

If further information narrows $K$ to a nonempty $K'\subseteq K$, a sentence already settled true or false remains so within the narrower family. An unresolved sentence may become settled. Changing the meanings, withdrawing earlier evidence, or admitting additional candidates can reopen a settled question. Record that revision explicitly.

An empty candidate family has a different significance. If the retained premises require $P(b)$ and $\neg P(b)$ both to be true under one classical interpretation and reference, no candidate satisfies them.

Recording the existence of two disagreeing reports can be coherent. Treating both contents as true under that same scope creates the compatibility failure. The inquiry must examine references, evidence, or assumptions to locate its source. Universal tests over an empty family are vacuous. They provide no successful candidate and no evidential confirmation of an intended claim.

A different logic may be developed with its own valuation and inference rules. An unresolved entry in the present record does not perform that change by itself.

<a name="section-19-9"></a>

## 19.9 Retaining the Open Question Precisely

Concepts · [Uncertainty](appendix-i.md#term-uncertainty)

A usable entry retains the expression, its declared sorts and arity, its admission conditions, and its interpretation. It records truth where the claim is admitted, the evidence available to the inquirer, and the question still requiring resolution.

The next step follows the diagnosis. Missing membership may call for a new observation. Ambiguous usage may call for an explicit interpretation or evidence about an existing convention. Failed admission may call for another operation or input. Failed formation calls for a corrected expression. Incompatible premises call for investigation of the combined account.

For an exercise, classify $P(d)$ from the complete reference model and from the observer’s partial record. Explain how false and unknown can both be appropriate entries.

Next, compare $\rho(2)=3$, a request for $\rho(0)$, and $P(\text{Mira})$. Identify the failed test in each case.

Finally, use the completion table to state exactly what learning the both witness settles and what remains open until a neither witness or coverage argument is supplied.
