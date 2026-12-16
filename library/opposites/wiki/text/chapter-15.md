[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 117](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=117) · [Previous](chapter-14.md) · [Next](chapter-16.md)

# CHAPTER 15 Relations with Several Arguments

A predicate classifies an admitted case. A relation can retain several participants, the positions they occupy, and the circumstances joining them. Those positions matter whenever the question concerns who sends what to whom, which elements can occur together, or how a whole constrains its parts.

The language must preserve enough of that arrangement to support the intended inference. Arity, argument order, and shared event identity provide its first instruments.

<a name="section-15-1"></a>

## 15.1 Signatures and Ordered Tuples

Concepts · [Relation](appendix-i.md#term-relation)

**[Definition 15.1.1](chapter-15.md#section-15-1).** An $n$-argument relation, for an integer $n\geq1$, has $n$ argument positions. Its signature declares the sort expected at each position. For carriers $X_1,\ldots,X_n$, its extension has the form

$$
R\subseteq X_1\times\cdots\times X_n.
$$

The product contains the admitted ordered tuples. The assertion $R(x_1,\ldots,x_n)$ is true exactly when that tuple belongs to the extension. A unary predicate is the one-position case. A binary relation has two positions; a ternary relation has three.

Arity counts positions, rather than distinct objects. If two positions admit people, the same person can be supplied to both unless an additional condition excludes that possibility. A relation also need not be a function: one first argument can participate in several admitted tuples.

Signature and interpretation do different work. Supplying too few arguments, or an argument of the wrong declared sort, fails formation in this language. Supplying the right arguments can produce either a true or a false assertion. The signature alone supplies no symmetry, uniqueness, causal law, or permission to act.

<a name="section-15-2"></a>

## 15.2 A Completed-Transfer Model

Consider a separate constructed model of completed message transfers. Declare three sorts:

$$
N=\{\text{Mira},\text{Sol}\},\qquad
M=\{m,n\},\qquad
\mathcal E=\{e_1,e_2,e_3\}.
$$

Here $N$ contains people, $M$ contains message contents, and $\mathcal E$ contains transfer-event identifiers. Define

$$
T\subseteq N\times N\times M\times\mathcal E
$$

as the extension of Transfer(sender, recipient, message, event). Its complete extension consists of these three rows:

| Event | Sender | Recipient | Message |
|-------|--------|-----------|---------|
| $e_1$ | Mira   | Sol       | $m$     |
| $e_2$ | Mira   | Sol       | $m$     |
| $e_3$ | Sol    | Mira      | $n$     |

The table displays event first for reading convenience; the declared formula order remains sender, recipient, message, event. Thus

$$
\operatorname{Transfer}(\text{Mira},\text{Sol},m,e_1)
$$

is true. Replacing $m$ with $n$ while retaining $e_1$ gives a well-formed false assertion. Putting a message into the sender position violates the declared signature.

Each event identifier here names one completed transfer with one sender, recipient, and message. That is a condition of this model. A model admitting several recipients or messages within one event must specify the richer arrangement.

The repeated sender, recipient, and message in $e_1,e_2$ do not identify the events. A timestamp need not identify them either. A time map $\tau:\mathcal E\to\mathcal T$ can assign equal recorded times to different events unless injectivity is required. Event identity and time are separate fields.

The activity passage about speaking and listening supplied unary memberships at four cues. This completed-transfer table supplies additional relational structure. Those activity memberships alone would not establish its rows.

<a name="section-15-3"></a>

## 15.3 A Converse Description and a Changed Transfer

For these completed events, define the receiving description by

$$
\operatorname{Receives}(v,u,r,e)
\iff
\operatorname{Transfer}(u,v,r,e).
$$

Receives places the recipient first and the sender second. Message and event remain fixed. Therefore

$$
\operatorname{Receives}(\text{Sol},\text{Mira},m,e_1)
$$

is true. It describes the same transfer as the earlier true assertion.

By contrast,

$$
\operatorname{Transfer}(\text{Sol},\text{Mira},m,e_1)
$$

is false in the declared model. The people occupy reversed positions within the unchanged relation. The signature permits this assertion because both positions take people; its truth requires a different membership.

An actual transfer in that direction occurs at $e_3$, with message $n$. Its occurrence is separately stipulated. Taking a converse of the first row neither produces it nor establishes a return action as available.

The receiving equivalence depends on the completed-event interpretation. An account of attempted sends, loss, or delayed delivery would need suitable attempt and receipt relations and rules connecting them. The ordinary word “send” alone does not supply this model’s completion condition.

<a name="section-15-4"></a>

## 15.4 Fixed Parameters and the General Converse

Concepts · [Converse](appendix-i.md#term-converse)

Fix a message $r\in M$ and event $e\in\mathcal E$. The corresponding binary slice is

$$
R_{r,e}=\{(u,v)\in N\times N:
\operatorname{Transfer}(u,v,r,e)\}.
$$

For $r=m,e=e_1$, it contains only $(\text{Mira},\text{Sol})$. The indices preserve which message and event the slice concerns. Keeping the whole indexed family retains the original transfer memberships.

**[Definition 15.4.1](chapter-15.md#section-15-4).** For any binary relation $R\subseteq X\times Y$, define its converse by

$$
R^\smile=\{(y,x)\in Y\times X:(x,y)\in R\}.
$$

The argument sorts change places with the positions.

**[Result 15.4.2](chapter-15.md#section-15-4).** Applying the definition twice gives

$$
(x,y)\in(R^\smile)^\smile
\iff(y,x)\in R^\smile
\iff(x,y)\in R,
$$

so $(R^\smile)^\smile=R$.

Every binary relation has a converse, including empty and symmetric relations.

**[Definition 15.4.3](chapter-15.md#section-15-4).** For a relation on one common carrier, symmetry is the additional condition $R=R^\smile$.

For several arguments, an exchange must specify which positions move. Our receiving description exchanges the first two positions and retains the last two. Other permutations define other reordered descriptions; there is no need to treat all of them as one unspecified reversal.

<a name="section-15-5"></a>

## 15.5 What Projection Forgets

Concepts · [Projection](appendix-i.md#term-projection)

Suppose the question asks only which person transferred some message to which person in the recorded collection. Define

$$
G=\{(u,v)\in N\times N:
\exists r\in M\,\exists e\in\mathcal E\,
\operatorname{Transfer}(u,v,r,e)\}.
$$

This projection has extension

$$
G=\{(\text{Mira},\text{Sol}),(\text{Sol},\text{Mira})\}.
$$

The two transfers $e_1,e_2$ contribute the same ordered pair. A set records that pair once. From $G$ alone we cannot recover their multiplicity, messages, or event identities.

The projected relation is symmetric. The slice $R_{m,e_1}$ is not. Mutual transfer somewhere in the collection does not establish reversed participation within each event, a matched reply, or a causal connection between the events.

The role predicates obtained by asking who appears as a sender or recipient both have extension $N$. Mira sends in two events and receives in another; Sol occupies the corresponding other roles. These aggregate role memberships overlap. They do not divide people into permanently exclusive kinds.

Fixing parameters and projecting them away therefore answer different questions. The indexed slice retains the specified values. The projection asserts that suitable values exist and forgets which ones supplied the witness.

<a name="section-15-6"></a>

## 15.6 Several Relation Kinds Between the Same Participants

The same participants can also have several kinds of relation. Extend the toy by stipulating that Mira trusts Sol under a declared context, while the transfer record already supplies a sends-to relation. Let

$$
K=\{\text{sends-to},\text{trusts}\}.
$$

A typed relation $H\subseteq N\times K\times N$ can contain both

$$
(\text{Mira},\text{sends-to},\text{Sol}),
\qquad
(\text{Mira},\text{trusts},\text{Sol}).
$$

**[Result 15.6.1](chapter-15.md#section-15-6) (G06).** A function assigning one kind in $K$ to each retained ordered person-pair cannot preserve both as separate kinds. Its one output would have to select one. A family of binary relations, the displayed typed triples, or a function assigning a set of kinds can preserve the multiplicity.

Repeated instances of the same kind need further information. Both $e_1,e_2$ project to the same sends-to triple. Event identifiers, context coordinates, or explicit edge identifiers preserve distinctions that the triple alone omits.

The kind label states which relation is being recorded. Its interpretation states what membership means. Trust in this toy is separately stipulated; it is not inferred from sending a message.

<a name="section-15-7"></a>

## 15.7 A Directly Joint Constraint

Several arguments also permit a condition that belongs to their combination. Let $B=\{0,1\}$ and define the ternary relation

$$
J=\{000,011,101,110\}\subseteq B^3.
$$

The notation $011$ abbreviates the ordered triple $(0,1,1)$. The permitted tuples have an even number of ones:

| First coordinate | Second coordinate | Third coordinate |
|------------------|-------------------|------------------|
| 0                | 0                 | 0                |
| 0                | 1                 | 1                |
| 1                | 0                 | 1                |
| 1                | 1                 | 0                |

Equivalently, the third coordinate is the sum of the first two modulo two. Giving the first two values determines the third within this relation.

For each pair of coordinate positions, retain the pairs occurring in at least one allowed triple. All three pairwise projections are the full square:

$$
\pi_{12}(J)=\pi_{13}(J)=\pi_{23}(J)=B^2.
$$

For example, the first two columns display $00,01,10,11$. The other two column-pairs display the same four possibilities. Every two-coordinate choice can be completed, although some specified three-coordinate choices are forbidden. In particular, $001\notin J$.

<a name="section-15-8"></a>

## 15.8 Separate Witnesses and One Joint Witness

The forbidden candidate $001$ passes every projected pair test:

- Its first two values, $00$, occur in $000$.
- Its first and third values, $01$, occur in $011$.
- Its second and third values, $01$, occur in $101$.

Different allowed triples supply these witnesses. No single allowed triple supplies the candidate’s three values together.

Define a proposed reconstruction $\widehat J\subseteq B^3$ by requiring all three projected memberships together:

$$
\begin{aligned}
(x_1,x_2)&\in\pi_{12}(J),\\
(x_1,x_3)&\in\pi_{13}(J),\\
(x_2,x_3)&\in\pi_{23}(J).
\end{aligned}
$$

Every pair test is unrestricted, so $\widehat J=B^3$, containing all eight triples. The reconstruction has admitted four extra tuples.

Moreover, $J$ and $B^3$ have identical pairwise projections. Any rule receiving only those projections receives the same input for both relations. It cannot uniquely recover both different originals.

**[Result 15.8.1](chapter-15.md#section-15-8) (G07).** This proves a precise limit: pairwise projections on the original coordinates do not determine every joint relation. Some relations do equal the conjunction of their projected pair conditions. Such a decomposition requires a proof or test for the relation concerned.

<a name="section-15-9"></a>

## 15.9 Preserving Joint Structure with Shared Identifiers

A joint relation can still be encoded using binary relations when additional objects retain the tuples. For this construction, introduce one identifier $\eta_g$ for each $g\in J$, and let

$$
D_J=\{\eta_g:g\in J\}.
$$

For each position $i\in\{1,2,3\}$, define a binary relation between an identifier and a bit:

$$
V_i(\eta_g,z)\iff z=g_i.
$$

Each identifier has exactly one value in each role. Then

$$
(x_1,x_2,x_3)\in J
\iff
\exists\eta\in D_J\,
\bigl(V_1(\eta,x_1)\land V_2(\eta,x_2)\land V_3(\eta,x_3)\bigr).
$$

For the forward direction, the identifier of the admitted tuple supplies the witness. For the reverse direction, one identifier supplies all three values; by construction, those values are the coordinates of its tuple in $J$.

The shared identifier preserves the combination. It carries information absent from the three pairwise projections on $B$. Allowing a different identifier for each role would lose that protection.

This is also the reason for retaining event identity in a transfer record. The sender, recipient, and message must belong to the same relevant event. The encoding’s success depends on its declared role and identity conditions; an arbitrary collection of edges need not satisfy them.

<a name="section-15-10"></a>

## 15.10 A Relation Record for Continued Inquiry

A usable relation record specifies its argument sorts and order, what each position means, its extension or membership rule, and the context or event parameters the question requires. It also states which additional constraints hold: distinct participants, unique role values, temporal conditions, or a particular joint admissibility rule.

Its scope matters. A tuple can represent a stipulated example, an observed event, or an admitted possibility. The membership rule and evidence determine which claim is supported. Available actions and changes between configurations require their corresponding transition or permission rules.

As an exercise, take the transfer at $e_1$. Write its receiving description, then reverse the two people inside the original Transfer assertion. Explain why the first is true and the second false in the declared model.

Next, remove event identity from the transfer table. Identify exactly which rows collapse and what would be needed to recover the lost multiplicity.

Finally, test $001$ against the three pairwise projections of $J$. Identify each separate witness, then explain why no single tuple identifier supports all three values.
