[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 179](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=179) · [Previous](chapter-24.md) · [Next](chapter-26.md)

# CHAPTER 25 Permutations, Rotations, and Group Actions

An invertible transformation rearranges a carrier without merging its elements. A family of such transformations adds another question: which states can be reached from one another by the admitted rearrangements?

Group actions organize that question. They distinguish the operations, the objects acted on, the states reachable from a given state, and the operations that leave it unchanged. Six-line rotation supplies a finite example in which all these distinctions can be checked explicitly.

<a name="section-25-1"></a>

## 25.1 What a Permutation Permutes

**[Definition 25.1.1](chapter-25.md#section-25-1).** A permutation of $X$ is a bijection $X\to X$. The carrier matters. A permutation of six line positions and a permutation of the 64 six-bit words act on different kinds of object.

Reordering the six positions induces a permutation of the word carrier $H=\{0,1\}^{6}$. There are 6! position permutations, compared with 64! permutations of $H$ itself. Different position permutations act differently on at least one single-one word. They form a particular family of word permutations.

Bit complementation is a word permutation but is not a rearrangement of positions alone: every position rearrangement fixes the all-zero word, whereas complementation sends it to the all-one word.

A permutation is also not automatically a symmetry of every structure attached to its carrier. Preservation of distances, relations, operations, or valuations requires the additional conditions developed in [Chapter 24](chapter-24.md).

<a name="section-25-2"></a>

## 25.2 Groups of Transformations

**[Definition 25.2.1](chapter-25.md#section-25-2).** A group $G$ has an associative operation, an identity element $e$, and an inverse for every element. Its operation takes any two group elements to another element of $G$. Commutativity is not required.

Permutations of $X$ form a group under composition. The identity is $\mathrm{id}_{X}$, and every permutation has its inverse.

**[Definition 25.2.2](chapter-25.md#section-25-2).** A selected family forms a subgroup when it contains the identity and is closed under composition and inversion.

A simple abstract example is the cyclic group

$$
C_6=\mathbb Z/6\mathbb Z
=
\{[0],[1],[2],[3],[4],[5]\},
$$

with addition modulo six. Its identity is \[0\], and the inverse of $[k]$ is $[-k]$. These are rotation labels, not binary words.

When a group is written multiplicatively, $gh$ will act by first applying $h$, then $g$. This convention agrees with the composition order used throughout Part III.

<a name="section-25-3"></a>

## 25.3 The Laws of an Action

**[Definition 25.3.1](chapter-25.md#section-25-3).** An action of $G$ on $X$ is a map $G\times X\to X$, written $g\cdot x$, satisfying

$$
e\cdot x=x,
\qquad
(gh)\cdot x=g\cdot(h\cdot x).
$$

**[Result 25.3.2](chapter-25.md#section-25-3).** For each $g$, its action on $X$ is a permutation: acting by $g^{-1}$ undoes acting by $g$. Thus an action assigns compatible state transformations to the group elements.

Different elements of an abstract group need not act differently on $X$.

**[Definition 25.3.3](chapter-25.md#section-25-3).** An action is faithful when distinct group elements determine distinct maps on the whole carrier. This means that every nonidentity group element changes at least one state.

Faithfulness does not require every nonidentity element to change every state. A faithful action can still have states fixed by the entire group.

<a name="section-25-4"></a>

## 25.4 Six-Line Rotation as a $C_6$ Action

Use EX03’s bottom-to-top coordinates, with 0 for yin and 1 for yang for these calculations. On $H$, define

$$
T(x_1,x_2,x_3,x_4,x_5,x_6)
=
(x_6,x_1,x_2,x_3,x_4,x_5).
$$

The old first line moves to position 2. Define the action by

$$
[k]\cdot x=T^k(x).
$$

This is well defined modulo six because $T^{6}=\mathrm{id}_{H}$. The iteration law gives

$$
[a+b]\cdot x
=
T^a(T^b(x)),
$$

so the action laws hold.

The rotation $T$ has order exactly six. Six applications restore every coordinate, while the word $(1,0,0,0,0,0)$ visits six distinct positions before returning. No smaller positive power is the identity on all $H$.

The action is faithful for the same reason: its six rotation labels give six different images of that single-one word. Other words can nevertheless return after fewer steps.

<!-- FIGURE_INSERT_BEGIN 3 -->

<a name="figure-3"></a>

### Figure 3. Six-line rotation: one orbit of length six

<img src="../images/plate-3.svg" alt="Figure 3. Six-line rotation: one orbit of length six. The full reading and scope follow this plate.">

Let $H=\{0,1\}^{6}$ and rotate the word one position: $$ T(x_1,x_2,x_3,x_4,x_5,x_6)=(x_6,x_1,x_2,x_3,x_4,x_5),\qquad T^6=\mathrm{id}_H. $$

**Reading the figure.** Follow the arrows from $100000$: the single $1$ moves one position at each step. The sixth rotation returns to the starting word, while the five earlier rotations produce different words.

**Scope.** [Chapter 25.4](chapter-25.md#section-25-4): one six-bit orbit under cyclic position rotation. This does not establish that all words have orbit length six or that six-line transformations are interchangeable.

\[Drawing: see [Figure 3](chapter-25.md#figure-3) in the PDF.\]

<!-- FIGURE_INSERT_END 3 -->

<a name="section-25-5"></a>

## 25.5 Orbits and Stabilizers

Concepts · [Orbit](appendix-i.md#term-orbit)

**[Definition 25.5.1](chapter-25.md#section-25-5).** The orbit of $x$ under $G$ is

$$
\operatorname{Orb}_G(x)
=
\{g\cdot x:g\in G\}.
$$

It contains all states reachable from $x$ by the admitted group operations.

**[Result 25.5.2](chapter-25.md#section-25-5).** Orbits partition $X$. If $y=g\cdot x$, then acting by $g^{-1}$ returns $x$; further group actions from either point reach the same set.

**[Definition 25.5.3](chapter-25.md#section-25-5).** The stabilizer of $x$ is

$$
G_x=\{g\in G:g\cdot x=x\}.
$$

**[Result 25.5.4](chapter-25.md#section-25-5).** It is a subgroup: the identity fixes $x$, products of fixing operations fix $x$, and their inverses fix $x$.

The two kinds of fixed-point notation have different carriers:

$$
x\in\operatorname{Fix}(g)
\quad\Longleftrightarrow\quad
g\in G_x.
$$

$\operatorname{Fix}(g)$ is a subset of states. $G_{x}$ is a subset of operations. The equation relates the same incidence viewed from either side; it does not identify the two subsets.

<a name="section-25-6"></a>

## 25.6 How Orbit Size Depends on the Stabilizer

Concepts · [Orbit](appendix-i.md#term-orbit)

**[Result 25.6.1](chapter-25.md#section-25-6).** For finite $G$,

$$
|\operatorname{Orb}_G(x)|\,|G_x|=|G|.
$$

To prove this, map each $g\in G$ to $g\cdot x$. Fix an orbit state $y=h\cdot x$. The elements sending $x$ to $y$ are exactly those of the form $hk$ with $k\in G_{x}$.

Indeed, $hk$ sends $x$ to $h\cdot x$. Conversely, if $g\cdot x=h\cdot x$, applying $h^{-1}$ shows that $h^{-1}g$ fixes $x$, so $g=h(h^{-1}g)$. Each orbit state therefore has exactly $|G_{x}|$ group elements mapping $x$ to it. Counting all group elements gives the formula.

This argument does not assume that the action is faithful. A larger stabilizer gives a smaller orbit even when the same group acts on every state.

For the $C_6$ action, the possible orbit sizes divide six. The exact period $d$ of a word is the least positive integer satisfying $T^d(x)=x$. The first $d$ iterates are distinct: an earlier repetition, reversed through an inverse rotation, would give a smaller positive return. Its orbit has $d$ elements, and its stabilizer has $6/d$ elements.

To see why $d$ divides six, divide 6 by $d$ with remainder $r<d$. Since both $T^{6}$ and $T^d$ return $x$, $T^r$ also returns $x$. Minimality forces $r=0$.

<a name="section-25-7"></a>

## 25.7 The Same Rotation, Different State Periods

Write binary words in the established bottom-to-top coordinate order.

| Representative | Exact period | Stabilizing rotation labels         | Orbit size |
|----------------|--------------|-------------------------------------|------------|
| 000000         | 1            | \[0\],\[1\],\[2\],\[3\],\[4\],\[5\] | 1          |
| 111111         | 1            | \[0\],\[1\],\[2\],\[3\],\[4\],\[5\] | 1          |
| 101010         | 2            | \[0\],\[2\],\[4\]                   | 2          |
| 100100         | 3            | \[0\],\[3\]                         | 3          |
| 100000         | 6            | \[0\]                               | 6          |

The transformation order remains six in every row. The period records the behavior of the selected word, not a change in the acting map.

For 101010, two rotations restore the word although $T^{2}$ is not identity on $H$. For 100100, three rotations restore it. The six-state single-one orbit witnesses the full order of $T$.

An involution permits only singleton and two-element orbits under its own iteration. This rotation permits longer cycles. Invertibility alone therefore supplies no universal division into opposite pairs.

<a name="section-25-8"></a>

## 25.8 Counting All Fourteen Rotation Orbits

For a divisor $d$ of six, a word fixed by $T^d$ is determined by a block of $d$ bits repeated through the six positions. Hence

$$
|\operatorname{Fix}(T^d)|=2^d
\qquad(d=1,2,3,6).
$$

These counts include words of smaller period. Let $N_{d}$ count words whose exact period is $d$. Removing the smaller periods gives

$$
\begin{aligned}
N_1&=2,\\
N_2&=4-2=2,\\
N_3&=8-2=6,\\
N_6&=64-2-2-6=54.
\end{aligned}
$$

Dividing each count by its orbit length yields:

| Exact period | Words | Orbits |
|--------------|-------|--------|
| 1            | 2     | 2      |
| 2            | 2     | 1      |
| 3            | 6     | 2      |
| 6            | 54    | 9      |
| Total        | 64    | 14     |

**[Result 25.8.1](chapter-25.md#section-25-8) (G13).** The full carrier therefore has two singleton orbits, one orbit of length two, two of length three, and nine of length six.

The count concerns equivalence under cyclic rotation. It does not count complement pairs or the orbits of every other six-line transformation.

<a name="section-25-9"></a>

## 25.9 Counting Fixed Incidences

There is a second way to count the same orbits. For each rotation, count the words it fixes:

| Rotation     | $T^{0}$ | $T^{1}$ | $T^{2}$ | $T^{3}$ | $T^{4}$ | $T^{5}$ |
|--------------|---------|---------|---------|---------|---------|---------|
| Fixed points | 64      | 2       | 4       | 8       | 4       | 2       |

The entries for $T^{4}$ and $T^{5}$ follow because these rotations generate the same fixing conditions as $T^{2}$ and $T$ respectively.

Count pairs $([k],x)$ for which $[k]$ fixes $x$. An orbit of $d$ states has a stabilizer of size $6/d$ at each state. It therefore contributes $d\cdot(6/d)=6$ such pairs.

Consequently,

$$
\#\text{orbits}
=
\frac{64+2+4+8+4+2}{6}
=
14.
$$

**[Result 25.9.1](chapter-25.md#section-25-9).** More generally, for a finite group acting on a finite carrier, this argument gives the average-fixed-point formula:

$$
\#\text{orbits}
=
\frac1{|G|}
\sum_{g\in G}|\operatorname{Fix}(g)|.
$$

The average counts orbits. It is not a claim that every transformation fixes the same number of states.

<a name="section-25-10"></a>

## 25.10 A Singleton Orbit Is Not the Group Identity

Concepts · [Identity](appendix-i.md#term-identity)

The all-zero and all-one words each have a singleton rotation orbit. Every rotation fixes either word, so each has the whole $C_6$ as its stabilizer.

Neither word is the identity rotation. The identity group element is \[0\], represented in this action by $\mathrm{id}_{H}$. The words are inputs in $H$. A fixed point and an operation fixing every input occupy different carriers.

If $H$ is separately equipped with coordinatewise addition modulo two, the all-zero word is the identity for that addition. The all-one word is not an identity for that addition. That identity role follows from the added operation on words; it does not follow from either word’s singleton rotation orbit.

An orbit can likewise be treated as one equivalence class when rotation is being disregarded. That class retains no choice of initial orientation. Recovering the original representative requires additional information or a declared convention.

<a name="section-25-11"></a>

## 25.11 Which Exchanges Count as Equivalence?

Orbit claims depend on the chosen action. A concrete phase example shows why labels matter.

Consider the labeled triples

$$
(0,2\pi/3,4\pi/3),
\qquad
(0,4\pi/3,2\pi/3),
$$

with phases understood modulo $2\pi$. Both are equally spaced. A common phase shift adds the same $\varphi$ to all three positions.

For the first triple to become the second, the first coordinate forces $\varphi=0$ modulo $2\pi$. The second coordinates then still differ. The triples are therefore in different orbits under simultaneous phase shifts.

Exchanging the second and third labels does relate them. That is another operation. If it is admitted among the equivalences, the comparison changes. Equal spacing alone does not authorize that additional identification.

Equivalence among six-line words also depends on the admitted operations. Two words can lie in one complement pair and in different rotation orbits: 000000 and 111111 are an example. A record must state whether equivalence permits rotation, complementation, reversal, or another specified combination.

The definitions here receive DEF; the orbit-size and counting results follow by their displayed arguments under the finite-group conditions stated. Their interpretation as relationships between situations requires a separate account of the encoding and of the transformations being admitted.
