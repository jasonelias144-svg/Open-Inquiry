[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 89](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=89) · [Previous](chapter-10.md) · [Next](chapter-12.md)

# CHAPTER 11 Properties, Predicates, and Relations

A counter can carry a red mark. A predicate can describe that feature. A claim can attribute it to one counter, and a set can collect all the counters satisfying the description.

These connections let us move between ordinary language and a precise representation. They also require care: the bearer, the condition, the claim, and the represented collection have different places in the account.

<a name="section-11-1"></a>

## 11.1 Bearer, Property, Predicate, and Assertion

Concepts · [Assertion](appendix-i.md#term-assertion) · [Bearer](appendix-i.md#term-bearer) · [Predicate](appendix-i.md#term-predicate) · [Property](appendix-i.md#term-property)

Return to the four-counter carrier

$$
X=\{a,b,c,d\}.
$$

Fix the front-face reference and stage used in [Chapter 10](chapter-10.md). Let $P$ express the selected red-feature condition and $Q$ the selected blue-feature condition.

**[Definition 11.1.1](chapter-11.md#section-11-1).** A bearer is something to which a condition is attributed. Here the bearers are counters.

**[Definition 11.1.2](chapter-11.md#section-11-1).** A property is the feature being attributed under the interpretation. A predicate is the expression through which that condition is applied to admitted arguments.

Writing $P(x)$ leaves a place for a counter. The variable $x$ identifies that open place. Supplying $b$ gives $P(b)$, a complete claim under the fixed context.

**[Definition 11.1.3](chapter-11.md#section-11-1).** An assertion puts a claim forward. Considering or displaying $P(d)$ as an example need not assert that it is true.

The distinctions can be retained together:

| Item                | Example                  | Role                                      |
|---------------------|--------------------------|-------------------------------------------|
| Bearer              | $b$                      | The counter being described.              |
| Attributed property | The selected red feature | What the description concerns.            |
| Predicate           | $P(x)$                   | The condition with an argument place.     |
| Claim               | $P(b)$                   | The condition attributed to this bearer.  |
| Extension           | $A=\{a,b\}$              | All admitted bearers satisfying $P$ here. |

This working vocabulary does not require a complete metaphysics of properties. It supplies distinctions needed to examine what our descriptions assert.

<a name="section-11-2"></a>

## 11.2 Predicates and Their Extensions

Concepts · [Extension](appendix-i.md#term-extension) · [Predicate](appendix-i.md#term-predicate)

**[Definition 11.2.1](chapter-11.md#section-11-2).** The extension of a unary predicate is the set of admitted objects satisfying it. Unary means that the predicate has one argument place.

In the fixed context, write

$$
A=\{x\in X:P(x)\},\qquad
B=\{x\in X:Q(x)\}.
$$

The colon means “such that.” Thus $A$ contains precisely those counters for which $P(x)$ holds.

The complete assignments are:

| Counter | $P$: red feature | $Q$: blue feature |
|---------|------------------|-------------------|
| $a$     | True             | False             |
| $b$     | True             | True              |
| $c$     | False            | True              |
| $d$     | False            | False             |

Consequently,

$$
A=\{a,b\},\qquad B=\{b,c\}.
$$

The membership connection is exact:

$$
x\in A\quad\Longleftrightarrow\quad P(x)
$$

for each admitted $x$, under the declared interpretation.

We can therefore study this predicate’s current membership organization through its extension. The set representation does not by itself retain the wording, the method of checking the feature, or how its presence changes through time.

A predicate can also have an intended condition while some memberships remain unknown to an observer. Knowing its meaning does not automatically supply a complete inventory of its true instances.

<a name="section-11-3"></a>

## 11.3 A Denial and a Predicate Complement

Concepts · [Absence](appendix-i.md#term-absence) · [Denial](appendix-i.md#term-denial) · [Negation](appendix-i.md#term-negation)

Consider the claim $P(b)$. Its denial is $\neg P(b)$, read “not $P(b)$.” Under the given assignment, the original claim is true and its denial is false.

We can also construct a whole predicate whose extension is

$$
X\setminus A=\{c,d\}.
$$

For every admitted counter, membership in that extension agrees with failure of $P$:

$$
x\in X\setminus A
\quad\Longleftrightarrow\quad
\neg P(x).
$$

Negating a complete claim produces another claim. Forming a predicate complement supplies a condition that can be applied to each counter. The constructions are connected without being the same operation on the same kind of input.

Blue is not this complement of Red in the construction. Its extension $B=\{b,c\}$ differs from $\{c,d\}$. Counter $b$ is blue and red; counter $d$ is not red and not blue.

Nor does negation act directly on a counter as though the counter were a claim. The set $X\setminus\{a\}$ collects counters other than $a$; it does not select one unique opposite counter.

Any such pairing would require a further defined relation or map.

<a name="section-11-4"></a>

## 11.4 Agreement of Extension and Agreement of Meaning

Concepts · [Extension](appendix-i.md#term-extension) · [Meaning](appendix-i.md#term-meaning)

Different conditions can have the same extension in a particular context.

Define $\operatorname{Selected}(x)$ to hold exactly when $x=a$ or $x=b$. Its extension is $\{a,b\}$, matching $P$’s current extension.

The predicates are coextensive here: they give the same membership answers on this carrier at this stage.

Their stated conditions remain different. Selected uses the identities of the counters. $P$ uses the red feature.

Suppose a declared later update adds the red feature to $d$, leaving the counter identities unchanged. The later extension of $P$ becomes $\{a,b,d\}$, while Selected still applies exactly to $\{a,b\}$.

The initial agreement therefore does not establish agreement at every stage.

A claim of agreement throughout some wider family of cases or contexts needs definitions and an argument covering that family. A shared current extension cannot supply it alone.

Likewise, a change in extension need not change a predicate’s meaning. The same red-feature condition can apply to different counters after their features change.

<a name="section-11-5"></a>

## 11.5 Relations Have Argument Places

**[Definition 11.5.1](chapter-11.md#section-11-5).** A predicate can have more than one argument place. A binary predicate expresses a relation between two arguments.

For a separate constructed assignment model, let

$$
\mathrm{People}=\{\text{Mira},\text{Sol}\},
\qquad
\mathrm{Messages}=\{m,n\}.
$$

Define $\operatorname{Assigned}(p,r)$ to mean that person $p$ is assigned message $r$. The first argument place expects a person; the second expects a message.

Represent its complete extension by

$$
R=\{(\text{Mira},m),(\text{Sol},n)\}.
$$

This is a subset of the collection of ordered pairs

$$
\mathrm{People}\times\mathrm{Messages}.
$$

$\operatorname{Assigned}(\text{Mira},m)$ is true. $\operatorname{Assigned}(\text{Mira},n)$ is false. Both claims supply arguments of the declared sorts.

$\operatorname{Assigned}(m,\text{Mira})$ instead reverses those sorts and fails the present declaration.

**[Definition 11.5.2](chapter-11.md#section-11-5).** The number of argument places is called the relation’s arity. The order and expected kinds of those arguments belong with its interpretation.

Calling a relation binary does not make it a function assigning one unique message to every person. A binary relation can allow several messages, one, or none. Those additional constraints need their own rules.

<a name="section-11-6"></a>

## 11.6 Derived Properties Can Lose the Pairing

From Assigned, define a unary predicate $\operatorname{HasAssignment}(p)$: there is at least one message assigned to $p$.

Both Mira and Sol satisfy it in the stated model. We can similarly collect the messages assigned to at least one person; both $m$ and $n$ qualify.

Now compare two complete relations:

| Relation | Mira’s assigned message | Sol’s assigned message |
|----------|-------------------------|------------------------|
| $R$      | $m$                     | $n$                    |
| $R'$     | $n$                     | $m$                    |

Both have the same people with assignments and the same messages used in assignments. Their pairings differ.

The separate unary categories therefore do not determine the original relation. They retain participation while losing who is paired with which message.

This is a precise limitation of those particular derived descriptions. It does not prohibit other representations.

We can represent a binary relation as a unary predicate on ordered pairs. In that representation, the pairs themselves are cases, so their joint structure remains.

Changing the carrier to pairs differs from discarding the pairing and retaining only separate participant lists.

<a name="section-11-7"></a>

## 11.7 Converse Changes the Relation’s Signature

Concepts · [Converse](appendix-i.md#term-converse)

Define $\operatorname{AssignedTo}(r,p)$ to hold exactly when $\operatorname{Assigned}(p,r)$ holds.

The new predicate expects a message first and a person second. Its extension is

$$
R^\smile=
\{(m,\text{Mira}),(n,\text{Sol})\}.
$$

$\operatorname{AssignedTo}(m,\text{Mira})$ is therefore true.

This is the converse description of the given assignment. It retains the same pairings with their positions exchanged.

It is not obtained by placing reversed arguments into the unchanged Assigned declaration. The relation name, argument signature, and interpretation change together.

Nor is the converse a new assignment process. Nothing in this redescription transfers a message, reverses a delivery, or changes who is assigned what.

A description of a relation and an intervention on its instances remain different parts of the account.

<a name="section-11-8"></a>

## 11.8 Roles Are Relative to a Relation and Event

Concepts · [Converse](appendix-i.md#term-converse) · [Role](appendix-i.md#term-role)

Return to the speaking/listening case at cue one:

$$
S_1=\{\text{Mira}\},\qquad
L_1=\{\text{Sol}\}.
$$

These are unary activity extensions. They do not identify a particular message transfer merely by dividing the participants.

For a separate completed-event extension, declare a relation $\operatorname{Transfer}(u,v,r,e)$, with places for sender, recipient, message, and event. Stipulate its complete extension here to contain only

$$
(\text{Mira},\text{Sol},m,e).
$$

The event reference retains the selected occurrence and its time. The message reference retains which message is involved.

Sender and Recipient can now be derived as event-relative person predicates. In this model, their extensions are respectively $\{\text{Mira}\}$ and $\{\text{Sol}\}$.

Those sets happen to match the cue-one activity extensions. The added event relation supplies a different interpretation and additional information.

Exchanging the two people in the original Transfer claim keeps their sorts correct but asserts a different transfer. $\operatorname{Transfer}(\text{Sol},\text{Mira},m,e)$ is false under the stipulated complete relation.

By contrast, defining a receiving description with the sender and recipient places exchanged can describe the same completed event truly. A converse description does not assert a reversed event.

The event-relative unary roles also do not divide people into permanent kinds. Another event can give them different positions while their identities remain unchanged.

[Chapter 15](chapter-15.md) will develop relations with several arguments further. The present example shows why their argument structure must survive when roles are derived from them.

<a name="section-11-9"></a>

## 11.9 Claims About Extensions Form Another Level

The extensions themselves can become objects of comparison.

For a fixed $X$, consider the collection of all its subsets, written $\mathcal P(X)$. Its members include $A$, $B$, the empty set, and $X$ itself.

A claim $\operatorname{Disjoint}(A,B)$ now takes two subsets as arguments. Its condition is

$$
A\cap B=\varnothing.
$$

The claim is false in the counter model, because $b$ belongs to both extensions.

The failure is not a wrong-sort application. Both arguments are subsets of the right carrier. They fail the stated test.

Supplying a counter in place of one subset would instead violate this declaration. The language must retain which level the claim concerns.

Similarly, negating $\operatorname{Disjoint}(A,B)$ produces a claim about their relationship. Complementing $A$ produces another subset of $X$. These operations return different kinds of result.

The higher-level description does not add a red mark, alter a counter, or change the original assignments. It states something about their represented organization.

<a name="section-11-10"></a>

## 11.10 Carry the Interpretation with the Result

A useful predicate or relation record can retain:

| Item              | Information                                                                                 |
|-------------------|---------------------------------------------------------------------------------------------|
| Expression        | The predicate or relation name and its argument places.                                     |
| Bearers           | The declared sorts and carriers for those arguments.                                        |
| Condition         | What makes an instance hold in the chosen context.                                          |
| Extension         | The cases or tuples satisfying that condition.                                              |
| Claim             | The particular application or relationship being asserted.                                  |
| Support and scope | Whether the assignments are stipulated, observed, or derived, and where the result applies. |

An extensional result can be exact without settling every question about language or the intended subject.

The counter assignments show which modeled bearers satisfy the selected conditions. They do not prove that ordinary color words always have these extensions or this relationship.

The activity and message examples likewise do not establish comprehension, cooperation, or a universal lexical classification. Such claims need their own interpretation and support.

As an exercise, compare $P$, $P(b)$, $A$, and $\operatorname{Disjoint}(A,B)$. Identify the bearer sort, argument places, and kind of result at each step.

Then compare $R$ with $R'$. State what their derived unary categories preserve and what they lose. Explain why the converse of $R$ preserves the pairing rather than replacing it with the different assignment in $R'$.
