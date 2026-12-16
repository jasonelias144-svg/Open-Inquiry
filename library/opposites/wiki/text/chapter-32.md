[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 228](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=228) · [Previous](chapter-31.md) · [Next](chapter-33.md)

# CHAPTER 32 Typed Networks and Multiple Relations

The same participants can exchange a message, trust one another in a stated respect, disagree about a proposal, and depend on an approval condition. A network can retain these connections together. Its usefulness depends on preserving their different meanings and the identities needed to interpret them.

This chapter develops three representation levels: ordered pairs with one kind, typed triples, and explicit edge identities. It also examines what a path through the resulting network licenses us to infer.

<a name="section-32-1"></a>

## 32.1 Nodes and Relation Kinds

Let $N$ be a nonempty set of nodes and $K$ a set of relation kinds. A node identifies a participant or object; a kind identifies the relation being recorded. Their interpretations belong with the representation.

Node sorts can constrain admissible connections. For example, a supports relation may have type $\mathrm{Person}\times\mathrm{Proposal}$, while trusts has type $\mathrm{Person}\times\mathrm{Person}$. A lexical-opposition relation can instead connect terms under a stated interpretation. These signatures prevent a relation about words from silently becoming a relation about people.

The supports/opposes contrast between two stance descriptions is therefore distinct from the claims that Mira supports proposal $p$ and Sol opposes $p$. Those claims describe two people’s relations to a common object. They do not supply a lexical-opposition edge between the people themselves.

<a name="section-32-2"></a>

## 32.2 The One-Kind-per-Pair Limitation

Concepts · [Relation](appendix-i.md#term-relation)

Suppose a representation uses

$$
D\subseteq N\times N,
\qquad
\tau:D\longrightarrow K,
$$

where $K$ contains the primitive kinds sends-to and trusts. If $(\text{Mira},\text{Sol})$ belongs to $D$, the function $\tau$ assigns that pair one kind. It cannot assign both distinct primitive kinds as separate values at that input.

The intended case contains both a sends-to connection and a trusts connection from Mira to Sol. Selecting one omits the other. The problem lies in the declared edge identity and codomain, rather than in functions as such.

In particular, a structured value can retain several kinds. A set-valued assignment $\kappa:N\times N\to\mathcal P(K)$ can assign $\{\text{sends-to},\text{trusts}\}$ to the pair. A combined code also works if an explicit decoding recovers every intended kind. An opaque label supplies no such recovery condition by itself.

<a name="section-32-3"></a>

## 32.3 Typed Triples and an Equivalent Set-Valued Record

Concepts · [Relation](appendix-i.md#term-relation)

Use a typed relation

$$
\mathcal R\subseteq N\times K\times N.
$$

The entries $(\text{Mira},\text{sends-to},\text{Sol})$ and $(\text{Mira},\text{trusts},\text{Sol})$ are different triples and may both belong to $\mathcal R$. Several kinds now coexist between the same ordered participants.

**[Result 32.3.1](chapter-32.md#section-32-3).** This representation and the set-valued record are exactly interconvertible:

$$
\kappa(u,v)=\{k\in K:(u,k,v)\in\mathcal R\},
\qquad
\mathcal R=\{(u,k,v):k\in\kappa(u,v)\}.
$$

Each construction recovers the original when applied after the other. The empty set records no listed kind at that pair. The equivalence concerns which kinds hold between which nodes; neither representation yet distinguishes repeated occurrences sharing the same triple.

For each $k$, one can also recover its binary relation $R_{k}=\{(u,v):(u,k,v)\in\mathcal R\}$. A typed network therefore retains a family of relations on one node carrier. Different members can obey different laws: one may be symmetric, another directed, one transitive, another not.

<a name="section-32-4"></a>

## 32.4 When the Edge Needs Its Own Identity

Concepts · [Relation](appendix-i.md#term-relation)

Two messages can pass from Mira to Sol at different cues. Both have the triple $(\text{Mira},\text{sends-to},\text{Sol})$. A set of triples contains that triple once and forgets how many distinct events supplied it.

To retain such distinctions, use a set $E$ of edge identifiers with functions

$$
\operatorname{source}:E\to N,
\qquad
\operatorname{target}:E\to N,
\qquad
\operatorname{kind}:E\to K.
$$

Several edges can have the same source, target, and kind. Additional attributes can record context, time, message, event identity, weight, or provenance. Some attributes may be partial: a standing constraint need not have a message value. An unassigned attribute is different from a numerical zero.

Edge identity and event identity also need their own correspondence. Two records can report one event, while two events can share participants and kind. Counting records as events requires a rule connecting those identities.

<a name="section-32-5"></a>

## 32.5 A Constructed Network

Take person nodes Mira and Sol and a proposal node $p$. Stipulate these six records:

| Edge | Source | Kind               | Target | Distinguishing information                   |
|------|--------|--------------------|--------|----------------------------------------------|
| e1   | Mira   | sends-to           | Sol    | Message m1, event v1, cue 1                  |
| e2   | Mira   | sends-to           | Sol    | Message m2, event v2, cue 2                  |
| e3   | Mira   | trusts             | Sol    | Confidential-document handling context       |
| e4   | Sol    | approval-condition | Mira   | Mira’s budget action requires Sol’s approval |
| e5   | Mira   | supports           | $p$    | Stance toward proposal $p$                   |
| e6   | Sol    | opposes            | $p$    | Stance toward proposal $p$                   |

These are givens of a toy model. The trust label records the stipulated relation in its specified context. The approval edge records an availability condition, not an approval event already performed.

At the typed-triple level, the network is:

<img src="../images/inline-diagram-32-5.svg" alt="Typed relation network. Mira sends to and trusts Sol; Sol has an approval-condition relation to Mira. Mira supports proposal p and Sol opposes it. Five typed connections summarize six event records.">

<details>
<summary>
Diagram source
</summary>

``` text
flowchart TD
    M["Mira"]
    S["Sol"]
    P["Proposal p"]
    M -->|"sends-to"| S
    M -->|"trusts"| S
    S -->|"approval-condition"| M
    M -->|"supports"| P
    S -->|"opposes"| P
```

</details>

The diagram has five distinct typed connections. The two message records project to one sends-to arrow. Forgetting kind as well leaves four ordered node pairs. Thus six edge records, five typed triples, and four ordered pairs describe different retained information from the same stipulated case.

The diagram is useful for seeing relation kinds and directions. The table determines that diagram, while the diagram does not determine whether its sends-to arrow summarizes one event or several.

<a name="section-32-6"></a>

## 32.6 Direction, Weight, Context, and Record Status

Direction belongs to the stated relation. A message from Mira to Sol and one from Sol to Mira are different directed records. A symmetric relation can be represented by both orientations under an explicit symmetry convention. Drawing one orientation does not establish symmetry.

Weights require interpretations and, where applicable, units. A message size, a modeled influence coefficient, and a graded assessment need not share a scale. An arrow’s positive weight does not automatically mean beneficial effect, and a negative coefficient does not automatically mean ethical harm. The rule attaching a weight to an edge determines what the number contributes.

Context and time can determine whether a relation holds. The e3 record concerns confidential-document handling; it does not state trust in every activity. The two message events remain distinct through their cue and event attributes.

A complete stipulated model can define exactly which edges hold. A record assembled from observations may instead leave some connections unchecked. Its convention must distinguish a false relation, an unknown relation, and a relation absent from the record. Provenance and claim status can preserve that distinction without turning it into another relation kind.

<a name="section-32-7"></a>

## 32.7 Four Relation Families

The following families answer different questions:

| Family             | What the record concerns                       | Additional content needed                                 |
|--------------------|------------------------------------------------|-----------------------------------------------------------|
| Lexical opposition | Terms contrasted in a stated respect           | Meaning, comparison context, and opposition criterion     |
| Influence          | A modeled effect on another state or variable  | Perturbation or update rule and held-fixed conditions     |
| Exchange           | Contributors occupying transfer roles          | Event, transferred object, direction, and relevant timing |
| Constraint         | Conditions limiting admitted actions or states | Availability rule, scope, and relevant resources          |

A network can contain several families between the same participants. Their coexistence does not identify their meanings. A constraint edge need not assert that an action occurred; an exchange record need not establish a particular influence on a later decision.

Conversely, a detailed event may support several records when the relevant rules are supplied. The representation should retain the separate claims and their grounds.

<a name="section-32-8"></a>

## 32.8 Paths and Licensed Composition

For relation kinds $k$ and $l$, a two-edge path has the relational composition

$$
(u,w)\in R_l\circ R_k
\quad\Longleftrightarrow\quad
\exists v:\ (u,v)\in R_k\ \text{and}\ (v,w)\in R_l.
$$

The rightmost relation is traversed first. This equation establishes a path with matching intermediate node. To infer a primitive relation of kind $m$, an additional rule is needed, such as $R_{l}\circ R_{k}\subseteq R_{m}$.

For example, the stipulated relation $\{(A,B),(B,C)\}$ contains a two-step path from $A$ to $C$ and no direct $A$-to-$C$ relation. Transitivity would add that conclusion, but must be imposed or established. It is not a property supplied by the drawing.

Attributes can add further compatibility requirements. A temporally ordered process may require the first event to precede the second. An executable sequence must meet its actual intermediate-state and resource conditions. Chapter 29’s stitched-path example shows why separately witnessed edges can fail that test.

Similarly, the paths and cycles visible in a typed network do not by themselves specify a dynamical law. They identify structural routes to examine. Propagation, timing, feedback, and stability require the meanings and update rules that govern those routes.

<a name="section-32-9"></a>

## 32.9 Testing What the Representation Retains

The representation can now be tested directly. Can the record retain both sends-to and trusts for Mira and Sol? Typed triples or a decoded set-valued assignment can. Can it retain the two distinct message events as such? Their event or edge identities must also survive. Can it distinguish a stance toward $p$ from a relation between people? Its node sorts and signatures must support that distinction.

These are tests against specified information requirements. A simpler view may suffice for one query and fail another. Forgetting event identity is acceptable for asking which participant pairs have at least one transfer, but loses information needed to count or order transfers.

The network becomes an instrument of analysis when its labels, identities, attributes, and inference rules remain connected. It can then show several relations together while leaving their different claims intact.
