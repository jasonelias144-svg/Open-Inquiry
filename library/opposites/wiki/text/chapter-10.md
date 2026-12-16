[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 82](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=82) · [Previous](part-ii.md) · [Next](chapter-11.md)

# CHAPTER 10 Carriers, Sorts, and Contexts

Before comparing two descriptions, we need to know what they describe. Before applying an operation, we need to know which inputs it accepts. Before interpreting a result, we need the conditions under which it was obtained.

A carrier identifies the represented collection. Sort declarations distinguish the kinds of things used in the description. Context retains the conditions relevant to a particular claim.

<a name="section-10-1"></a>

## 10.1 The Active Carrier

Concepts · [Carrier](appendix-i.md#term-carrier)

**[Definition 10.1.1](chapter-10.md#section-10-1).** A carrier is a declared set of cases. Its members may be counters, people, events, values, configurations, or other specified things.

In the four-counter construction, let

$$
X=\{a,b,c,d\}.
$$

The symbols name four distinct counters. Their distinctness is a stipulation of the construction, not a consequence of having written four different letters.

For an encountered collection, different labels can refer to the same object. Conversely, different objects can have the same measured value. A membership convention should therefore say what counts as one case and how cases are identified.

**[Definition 10.1.2](chapter-10.md#section-10-1).** The active carrier is the collection over which the present claim ranges. It need not include everything represented elsewhere in a larger model.

[Chapter 9](chapter-9.md) used people at one cue, then person-and-cue cases across a passage. Both were legitimate carriers. They supplied different kinds of member and supported different questions.

<a name="section-10-2"></a>

## 10.2 A Membership Rule and an Inventory

Concepts · [Carrier](appendix-i.md#term-carrier)

A carrier can be given by a complete list or by a membership condition.

A complete constructed list declares exactly which cases belong. A condition might instead admit every transfer meeting specified event and time requirements.

The condition and an inventory are different records. An inventory may contain only the cases identified so far. Its completeness must be established before results about every listed case are extended to every case satisfying the wider condition.

Likewise, a carrier declaration does not supply every predicate assignment on it. Knowing that $d\in X$ does not tell us which marks $d$ carries.

Two questions must remain separate: which cases are admitted, and which properties those cases satisfy.

For a classical predicate fully interpreted on $X$, each admitted case either satisfies or fails it. Our information about that membership can nevertheless be incomplete. Unknown membership concerns the record’s knowledge, not an automatic third region beside the predicate and its complement.

<a name="section-10-3"></a>

## 10.3 The Nonempty-Carrier Convention

Concepts · [Carrier](appendix-i.md#term-carrier)

For the classical predicate-pair classification used here, take the active carrier to be nonempty:

$$
X\ne\varnothing.
$$

The convention keeps an admitted case available for questions about membership and witnesses.

It does not require every predicate extension to contain a member. On a nonempty $X$, the pair

$$
A=\varnothing,\qquad B=X
$$

is complementary. No case belongs to both, and every case belongs to one.

Requiring both categories to be populated would add a different condition. It must be stated separately.

If $X=\varnothing$, the only possible extensions are $A=B=\varnothing$. Both exclusion and coverage hold: the intersection is empty and the union equals $X$. There are no cases witnessing either category.

These identities are mathematically valid. The empty carrier lies outside the nonempty-carrier convention of the present classification. Other constructions may use it explicitly.

**[Result 10.3.1](chapter-10.md#section-10-3).** The convention also matters for self-pairing. If $(A,A)$ were complementary, exclusion would require $A=\varnothing$, while coverage would require $A=X$. Together they would force $X=\varnothing$. Thus a predicate cannot be its own classical complement on the admitted nonempty carrier.

<a name="section-10-4"></a>

## 10.4 Sorts Within a Working Description

Concepts · [Sort](appendix-i.md#term-sort)

**[Definition 10.4.1](chapter-10.md#section-10-4).** A sort declares the kind of input or object an expression is intended to use.

In the counter example, counters and numerical values have different roles. A predicate applying to counters also has a different role from an action that changes their marks.

A starting vocabulary can retain the following distinctions:

| Kind or role   | Place in the description                             | Example                                                  |
|----------------|------------------------------------------------------|----------------------------------------------------------|
| Entity         | A member of a declared carrier                       | Counter $d$.                                             |
| Value          | An output used for counting, measuring, or reporting | A mark-feature count of $2$.                             |
| Predicate      | A condition applied to admitted bearers              | Red, applied to counters.                                |
| Assertion      | A claim with its arguments supplied                  | $\operatorname{Red}(d)$ at a specified stage.            |
| State          | A represented configuration                          | Which counters carry the selected red and blue features. |
| Action         | An admitted intervention or update                   | A stipulated update adding the red feature to $d$.       |
| Interpretation | The meanings assigned to the language                | Red refers to the selected front-face mark feature.      |

These are distinctions within an account, not an assertion that everything belongs to one permanent, exclusive ontological category.

A number can be an object of arithmetic inquiry. A predicate can become an object in an inquiry about predicates. Such a move needs a declared carrier and appropriate expressions at the new level.

A sort declaration limits the uses of a particular expression. It does not exhaust everything that can be said about its bearer.

<a name="section-10-5"></a>

## 10.5 Objects, Values, and Extensions

Fix a context in which Red and Blue concern two selected front-face features. Their complete extensions are

$$
A=\{a,b\},\qquad B=\{b,c\}.
$$

Counter $a$ has only the red feature; $b$ has both; $c$ has only blue; $d$ has neither.

Now define a map $m$ that counts how many of these two features are present:

$$
m:X\longrightarrow\{0,1,2\},
$$

with

$$
m(a)=m(c)=1,\qquad m(b)=2,\qquad m(d)=0.
$$

The counters $a$ and $c$ are distinct, although their count values are equal. The shared value does not identify a unique counter or preserve which feature is present.

The extension $A$ is a set of counters. The value $m(a)$ is a number. Red is the predicate whose extension is $A$ in this context.

These descriptions are connected, but they are not interchangeable.

To compare counters by this count, compare their mapped values. The numerical relation $1<2$ does not automatically install an ordering operation on counter objects.

Likewise, numerical negation does not by itself select an opposite counter. A transformation on $X$ would need its own definition.

<a name="section-10-6"></a>

## 10.6 Formation, Truth, and Inference

In a typed language, an expression must supply arguments of the declared kind.

Red accepts a counter. $\operatorname{Red}(b)$ is true in the given interpretation, while $\operatorname{Red}(d)$ is false.

Applying this same counter predicate directly to the numerical count value $1$ supplies an argument of the wrong sort. The declared expression has no evaluation in that use.

A different language could explicitly extend the predicate to other objects, perhaps assigning it false there. That would be an added convention, not a consequence of the original declaration.

Correct formation also does not guarantee a valid inference. From $m(a)=m(c)$, it does not follow that $a=c$. The premise is true; the conclusion is a correctly formed but false counter-identity claim.

Nor do two predicates become contradictory merely because they apply to the same bearer in the same context. $\operatorname{Red}(b)$ and $\operatorname{Blue}(b)$ are both true. $\operatorname{Red}(d)$ and $\operatorname{Blue}(d)$ are both false.

Matching the argument kinds permits the question. The interpretations and logical relationships determine its answer.

This gives us three distinguishable checks: whether an expression is formed as declared, whether its claim holds, and whether a proposed conclusion follows from its premises.

<a name="section-10-7"></a>

## 10.7 Sorts and Operation Domains

A numerical input can have the right sort while still lying outside an operation’s domain.

For example, consider the real reciprocal:

$$
f:D\to\mathbb R,\qquad
D=\mathbb R\setminus\{0\},\qquad
f(x)=1/x.
$$

Zero is a real number. It is nevertheless excluded from $D$, so this map provides no value $f(0)$.

That failure differs from supplying a counter to an operation declared only for numbers. It also differs from a false equality such as $f(1)=2$, whose terms are defined and whose stated values disagree.

The word domain therefore needs its local reference. It can mean the active carrier of a classification, or the admitted input set of an operation. These need not be the same collection.

Applicability can also depend on eligibility within a broader sort.

**[Definition 10.7.1](chapter-10.md#section-10-7).** Suppose a property is defined only for cases in $E\subseteq X$. Its eligible lack is the remainder within $E$, not automatically everything outside its positive extension in the whole of $X$.

For a separate example, let $E=\{a,b\}$ and let the positive extension be $H=\{a\}$. Eligible lack is $E\setminus H=\{b\}$. The larger remainder $X\setminus H$ also includes $c,d$, which are outside the declared eligibility.

A case outside $E$ has not thereby been classified as an eligible failure. Extending the property to all of $X$ requires a rule.

The distinction matters whenever unavailable, uninspected, ineligible, and negative cases would otherwise be collected under the same word.

<a name="section-10-8"></a>

## 10.8 Retain the Relevant Context

Concepts · [Context](appendix-i.md#term-context)

**[Definition 10.8.1](chapter-10.md#section-10-8).** A context holds the conditions needed to interpret the present claim.

For the counter construction, the current declaration can retain:

| Context item          | What it fixes                                                |
|-----------------------|--------------------------------------------------------------|
| Carrier and identity  | Exactly the four distinct counters $a,b,c,d$.                |
| Feature reference     | The selected red and blue features on the front face.        |
| Stage                 | The stage at which the assignments are stipulated.           |
| Interpretation        | The criteria represented by Red and Blue.                    |
| Representation        | Binary feature membership and the derived feature count $m$. |
| Background conditions | Which updates, if any, are admitted and what they change.    |

The list is useful for this example. It is not a proof that these fields are independent or sufficient for every subject.

Changing from front faces to back faces changes the reference of the inquiry. The front-face memberships cannot be copied into the new entries without appropriate data or a rule.

Changing the stage can also change which features are present while retaining their meanings. A stipulated update adding red to $d$ would produce the later extension

$$
A'=A\cup\{d\}.
$$

This is a possible state update if admitted by the model. Merely writing the desired later set does not establish that an actual intervention can realize it.

Changing what counts as red would instead revise the predicate criterion. These operations can produce similar membership tables while changing different parts of the account.

<a name="section-10-9"></a>

## 10.9 Compare Contexts Through Declared Connections

Concepts · [Context](appendix-i.md#term-context)

When a carrier is restricted, retain the connection to the earlier one.

For $V\subseteq X$, unchanged predicate assignments give

$$
A_V=A\cap V,\qquad B_V=B\cap V.
$$

In the four-counter example, take $V=\{a,c\}$. Then $A_V=\{a\}$ and $B_V=\{c\}$. The restricted extensions are complementary, although the original pair has both and neither witnesses.

The restriction removed $b$ and $d$. It did not revise their original assignments or invalidate the original result on $X$.

For a pair already complementary on $X$, consistent restriction preserves relative complementarity:

$$
(X\setminus A)\cap V
=V\setminus(A\cap V).
$$

A retained category may become empty. That does not remove coverage of the retained carrier.

Enlargement requires assignments for the additional cases. A change from counters to their feature counts requires the map $m$, not an intersection with a smaller collection of counters.

A comparison between accounts is therefore strengthened by naming the connection: restriction, extension, changed state, revised criterion, or mapped representation.

Different contexts do not automatically make all claims compatible. Nor does matching contexts automatically make two claims contradictory. After aligning the conditions, the actual relation still needs its test.

<a name="section-10-10"></a>

## 10.10 A Working Declaration

Concepts · [Context](appendix-i.md#term-context)

Before using a proposed opposition, a compact declaration can answer the following questions:

| Question                       | Counter-model answer                                                                             |
|--------------------------------|--------------------------------------------------------------------------------------------------|
| What counts as a case?         | One of four stipulated distinct counters.                                                        |
| What is the active carrier?    | $X=\{a,b,c,d\}$.                                                                                 |
| What kinds of terms are used?  | Counters, numerical counts, predicates, assertions, states, and any separately declared actions. |
| Where do the predicates apply? | To the counter carrier under the selected feature interpretation.                                |
| What context is retained?      | Front face, stated stage, feature criteria, and complete constructed assignments.                |
| What supports the result?      | Stipulated memberships followed by the relevant set or map calculation.                          |
| What remains additional?       | New faces, stages, interventions, criteria, or application claims require their own conditions.  |

This declaration does not settle every later question. It establishes what those questions concern.

As an exercise, use the given counter model to distinguish $\operatorname{Red}(d)$, Red applied directly to the value $1$, and the claim $m(a)=m(c)$. Then examine the proposed inference from the last claim to $a=c$.

Identify a false assertion, a wrong-sort application, a true value comparison, and an invalid inference. Finally, compare these with the undefined reciprocal value at zero.
