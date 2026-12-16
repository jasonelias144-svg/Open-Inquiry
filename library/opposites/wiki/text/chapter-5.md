[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 46](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=46) · [Previous](chapter-4.md) · [Next](chapter-6.md)

# CHAPTER 5 Directions, Roles, and Opposed Effects

Reversing a direction, exchanging the roles in a description, and counteracting an effect are different operations. Each can bring a pair of terms into an oppositional account, but each changes something different.

A movement can point the other way. A transfer can be described from its recipient’s role. A second action can reduce the numerical change produced by a first. None of those descriptions, by itself, establishes that an event has been undone.

This chapter follows what changes and what is retained. It also asks whether proposed actions can actually be performed together, from the same starting conditions, by the declared participants.

<a name="section-5-1"></a>

## 5.1 Direction and a Selected Observable

Concepts · [Denial](appendix-i.md#term-denial) · [Opposed effects](appendix-i.md#term-opposed-effects)

A direction requires a reference and a quantity through which the change is followed.

On an oriented line, a displacement of two units can be written +2. Reversing that displacement gives −2. This specifies a change of orientation while retaining magnitude.

The denial of the claim that the displacement is +2 has a much wider range. It permits −2, but also +1, 0, and every other admitted displacement. Denial excludes the specified value; directional reversal selects a particular counterpart.

For actions, identify the observable and the starting state. Suppose a register can contain any integer. An action $U$ adds one:

$$
U(x)=x+1.
$$

Its effect on the register value is +1. Another action $V$ replaces the value with 2:

$$
V(x)=2.
$$

From 4, $V$ decreases the value. From 1, it increases it. From 2, it leaves the value unchanged.

Calling $U$ and $V$ opposed therefore needs a starting condition. At $x=4$ their effects have opposite signs; at $x=1$ both increase the value. An action’s name or destination does not settle its direction of effect in every case.

<a name="section-5-2"></a>

## 5.2 Reversal and Return

Concepts · [Reversal](appendix-i.md#term-reversal)

Now use a register whose permitted positions are

$$
X=\{0,1,2,3,4\}.
$$

Define a right step $U$ and a left step $D$:

$$
U(x)=x+1\quad\text{for }x<4,
\qquad
D(x)=x-1\quad\text{for }x>0.
$$

These are partial operations: each has starting positions where it is available and others where it is unavailable.

Starting at 2, either sequence returns the position:

$$
D(U(2))=2,\qquad U(D(2))=2.
$$

At 0, $D$ cannot begin. But $U$ can begin there, and $D$ can undo its result:

$$
D(U(0))=0.
$$

The restoration claims have definite domains. $U$ maps $\{0,1,2,3\}$ bijectively to $\{1,2,3,4\}$, and $D$ maps that latter set back. As maps between those two sets, they are inverses.

Boundaries therefore do not automatically prevent inverse relationships. They determine where the operations and compositions are defined.

Direction remains a weaker description of this example. A right step of two units and a left step of one unit also have opposed directions where available, but they do not restore the starting position when performed once each. Restoration needs the appropriate operations and amounts, on their proper domains.

<a name="section-5-3"></a>

## 5.3 Roles Within One Event

A different operation appears when one event is described through its related roles.

In the earlier activity record, Mira speaks while Sol listens at cue 1. Those assignments alone do not identify a particular message or establish its delivery. Speaking and listening are recorded activities; a completed transfer needs further specification.

To study that transfer separately, stipulate an event $e$: a particular message $m$ is successfully delivered from Mira to Sol at a stated time. Keep the message, event, and time fixed.

Let $S_e(a,b)$ mean that $a$ is the sender to $b$ in this completed delivery. Let $R_e(b,a)$ record the corresponding recipient receiving from that sender. By definition,

$$
S_e(a,b)\quad\Longleftrightarrow\quad R_e(b,a).
$$

For this event, the two descriptions are:

- Mira sends the specified message to Sol.
- Sol receives the specified message from Mira.

They describe the same completed delivery. The argument positions change, along with the relational expression. The message still travels from Mira to Sol.

This correspondence relies on the definitions. If sends instead records an attempted transmission, successful receipt does not follow merely by exchanging the names. A failed attempt and a completed delivery require distinguishable records.

<a name="section-5-4"></a>

## 5.4 Converse, Symmetry, and Role Exchange

Exchanging the argument positions of a binary relation produces its converse. If $S$ contains a pair $(a,b)$, its converse contains $(b,a)$.

Converse can be formed for any binary relation. If the original relation is symmetric, it equals its converse. Symmetry is therefore a possible property of a relation, not a condition preventing the converse operation.

The delivery example makes the distinction concrete. The corresponding receiving-from description is supported by the original sending-to event. A delivery from Sol to Mira would be another event, requiring its own record.

There are consequently several different exchanges:

| Operation             | What changes                             | What is retained or needs checking                      |
|-----------------------|------------------------------------------|---------------------------------------------------------|
| Converse description  | Argument order and relational expression | The same event and participants                         |
| Renaming              | Labels used throughout a record          | The arrangement, under consistent one-to-one relabeling |
| Actual role exchange  | Who performs which function              | Whether the new arrangement is available and fitting    |
| Return or restoration | A later state or event                   | What the action actually restores                       |

A person can occupy different roles in different events. That possibility does not establish equal skills, resources, or authority in every role. An actual reassignment must retain the conditions that determine what each participant can do.

Applying converse twice returns the original relation. It does not send the message twice, reverse its delivery, or restore an earlier state of the participants.

<a name="section-5-5"></a>

## 5.5 Compatibility at a Common Start

Before calling actions compatible or incompatible, state what their joint occurrence requires.

At position 2 in the bounded register, $U$ and $D$ are each available. If a single update is required to have both successor values 3 and 1, that requirement cannot be met: one register has one next value in this model.

Performing the actions sequentially is a different proposal. As already shown, either sequence returns the position to 2.

Different bearers give another construction. Let a joint state contain two independent position registers. Starting at $(2,2)$, increasing the first and decreasing the second produces $(3,1)$. Their opposed directions do not make the joint assignment inconsistent.

Now add a resource constraint to the one-register model. Let $c$ be a nonnegative integer number of remaining credits. Each step costs one credit and requires at least one:

$$
U_c(x,c)=(x+1,c-1),\qquad
D_c(x,c)=(x-1,c-1),
$$

with the previous position bounds also retained.

At $(2,1)$, each step is individually available. Either first step leaves zero credits, so the second cannot be performed. Common-start availability does not establish feasibility of the complete sequence.

The test must therefore retain the bearers, starting state, joint or sequential rule, and relevant resources. Words such as increase and decrease do not supply those conditions.

<a name="section-5-6"></a>

## 5.6 Effects Need a Combination Rule

Opposed effects concern a selected observable. How those effects combine is a further part of the model.

Return to an unbounded integer register. Let one action add two and another subtract one. From 3, either ordering gives 4. The positive and negative contributions partly counteract, leaving a net increase of one.

That result follows from the specified translation rules. Other actions can make order consequential.

Use the earlier actions $U(x)=x+1$ and $V(x)=2$. At a common start of 4, $U$ increases the value by one and $V$ decreases it by two. But the two sequences give different results:

$$
4\xrightarrow{U}5\xrightarrow{V}2,
\qquad
4\xrightarrow{V}2\xrightarrow{U}3.
$$

$V$ decreases by three when it follows $U$, because its starting value is then 5. The decrease of two measured at the original start is not a fixed contribution that can be added to $U$’s effect in either ordering.

Opposed signs therefore do not establish commutation, exact cancellation, or even a particular rule of addition. The transformations must be followed through the states where they actually act.

An interaction law specifies how the arrangement develops: which actions are admitted, how their effects combine, and what the resulting state is. Identifying an opposition can help us choose questions about that law. It does not supply the law by itself.

<a name="section-5-7"></a>

## 5.7 Opposite Forces and Their Bearers

Return to the electrostatic arrangement with $+q$ at $+a$ and $-q$ at $-a$ on a horizontal axis, with $q,a>0$ in vacuum. Their separation is $2a$.

Applying Coulomb’s law gives the attractive force magnitude

$$
F=\frac{k_e q^2}{4a^2}.
$$

The negative charge on the left experiences a rightward force; the positive charge on the right experiences a leftward force. Their internal force vectors sum to zero, but they act on different charges.

That sum does not establish zero force on each charge. Keeping the stipulated source positions fixed requires appropriate external support or another declared constraint. \[2\]

The midpoint field answers another question. There, the field contributions of the two source charges point in the same direction and add:

$$
E_x(0)=-\frac{2k_e q}{a^2}.
$$

The opposite charge signs, the opposed mutual forces, and the aligned midpoint field contributions belong to one configuration. They concern different quantities and bearers. \[2\]

This example makes a general question precise: what is being combined, where does each contribution act, and which resultant is being reported?

<a name="section-5-8"></a>

## 5.8 Restoring a Variable and Restoring a State

The credit model lets us inspect restoration at two resolutions.

Starting at $(2,2)$, the right step followed by the left step is available and gives

$$
(2,2)\longmapsto(3,1)\longmapsto(2,0).
$$

The position is restored. The full state is not: two credits have been consumed.

Let $h(x,c)=x$ record position alone. Then

$$
h(2,2)=h(2,0)=2,
$$

although the two states admit different future actions. From the first, a paid step is available. From the second, neither paid step is available.

Calling the left step an undoing therefore requires a declared respect. It reverses the position change in this sequence. It does not refund the resources.

A fuller restoration would need an admitted process for restoring those resources as well. Recording such a target does not establish that the necessary process exists.

The same question can be asked of a returned object, a reversed movement, or a repaired arrangement: which features return, which effects remain, and what does the resulting state allow next?

<a name="section-5-9"></a>

## 5.9 Effects, Purposes, and Conflict

The direction of an effect does not determine the participant’s purpose.

In the additive register, one participant can add two while another removes one, with both seeking the final value 4 from a start at 3. Their opposed contributions serve the stipulated shared outcome.

Conversely, two participants can seek the same kind of action and still face a conflict. If each requires exclusive use of the only available command channel during the same update, a one-command capacity rule prevents satisfying both requirements together.

A role description leaves these purposes open. A sending-to relation can record a completed delivery without establishing whether its participants wanted it or judged it acceptable. Those questions need additional conditions and evidence.

This also separates incompatible actions from incompatible goals. A target may be jointly satisfiable in principle but unreachable with the current actions and resources. Other target conditions may be inconsistent for the same final state before a path is considered.

Understanding the difference directs the next inquiry. We may need to revise an account, obtain a resource, choose a feasible sequence, examine a target, or acknowledge that the stated requirements have no joint realization.

<a name="section-5-10"></a>

## 5.10 A Record of What Reverses

The chapter’s distinctions can be retained through their different objects:

| Relation or operation | Its object                     | What needs checking                                |
|-----------------------|--------------------------------|----------------------------------------------------|
| Directional reversal  | A displacement or orientation  | Reference, magnitude, and counterpart rule         |
| Relational converse   | Ordered participation          | Argument positions and retained event identity     |
| Actual role exchange  | An arrangement of participants | Skills, resources, authority, and purpose          |
| Counteraction         | Contributions to an observable | Magnitudes and combination law                     |
| Inverse restoration   | Transformations of a state     | Domains, composition, and retained state variables |

Several can occur in one undertaking. A role exchange can change who performs a reversing action. That action can restore a position while consuming resources. The resulting effects can serve a shared goal or frustrate one.

A useful account follows these connections explicitly. It preserves the participants and events, tests actions from the same starting conditions, and states the rule through which the configuration changes.

For a short investigation, choose a proposed reversal. Ask whether it changes a description, a role assignment, a quantity, or the represented state. Specify the starting conditions and one feature that should be restored. Then look for a boundary, resource cost, or retained effect that could limit that claim.

SOURCE NOTE

\[2\] Samuel J. Ling, William Moebs, and Jeff Sanny, University Physics, Volume 2, OpenStax, sections 5.3, “Coulomb’s Law,” and 5.4, “Electric Field.” <https://openstax.org/books/university-physics-volume-2/pages/5-3-coulombs-law> <https://openstax.org/books/university-physics-volume-2/pages/5-4-electric-field> [Section 5.7](chapter-5.md#section-5-7) applies the point-charge force and field laws to the specified fixed-source arrangement, retaining which charge or point each quantity concerns.
