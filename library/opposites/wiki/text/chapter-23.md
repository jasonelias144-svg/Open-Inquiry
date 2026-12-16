[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 166](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=166) · [Previous](chapter-22.md) · [Next](chapter-24.md)

# CHAPTER 23 Involutions and Self-Pairing

Some operations restore their input when repeated once. That property can organize a carrier into pairs, but it can also leave individual inputs unchanged. It therefore answers a more precise question than whether every input has a different “opposite.”

The distinction also occurs at different levels. A map can exchange states, while another operation takes maps as its inputs. A state fixed by the first and a map fixed by the second are different kinds of fixed object. Keeping those carriers explicit resolves several apparent paradoxes of self-pairing.

<a name="section-23-1"></a>

## 23.1 The Two-Step Law

Concepts · [Involution](appendix-i.md#term-involution)

**[Definition 23.1.1](chapter-23.md#section-23-1).** Let $X$ be a nonempty carrier and $f:X\to X$ a total map. Define $f$ to be an involution when

$$
f^2=f\circ f=\operatorname{id}_X,
\qquad
f(f(x))=x\quad\text{for every }x\in X.
$$

**[Result 23.1.2](chapter-23.md#section-23-1).** Every involution is bijective, with $f$ itself as its inverse. Both restoration identities from [Chapter 21](chapter-21.md) reduce to this one equation. Conversely, a bijective self-map equal to its own inverse is an involution.

Here the identity counts as an involution. The equation requires return after two applications, without requiring change after the first.

**[Definition 23.1.3](chapter-23.md#section-23-1).** The order is the least positive number of applications whose composite is the identity. An involution different from the identity has order exactly two; the identity has order one. Thus the defining equation means that the order divides two.

**[Definition 23.1.4](chapter-23.md#section-23-1).** A fixed point is an input left unchanged:

$$
\operatorname{Fix}(f)=\{x\in X:f(x)=x\}.
$$

Identity fixes every input. A fixed-point-free involution fixes none. An involution can also lie between these cases, fixing some inputs and exchanging others.

<a name="section-23-2"></a>

## 23.2 Pairs and Singleton Orbits

For an involution $f$, associate to each $x$ the set

$$
B_x=\{x,f(x)\}.
$$

If $f(x)=x$, this is a singleton. Otherwise it has two elements, and $f$ exchanges them: $x$ goes to $f(x)$, which goes back to $x$. This set is the orbit of $x$ under repeated application of $f$.

The sets $B_{x}$ form a partition after duplicate sets are removed. Every input belongs to its own set. If $B_{x}$ and $B_{y}$ share an element $z$, each must equal $\{z,f(z)\}$, so the two sets are equal. Distinct blocks are therefore disjoint.

Conversely, start with a partition of $X$ into singleton and two-element blocks. Fix each singleton element and exchange the two elements in every pair. The resulting total map restores every input after two applications. It is an involution.

**[Result 23.2.1](chapter-23.md#section-23-2).** Involutions therefore correspond exactly to such partitions. Fixed-point-free involutions correspond to partitions entirely into pairs. Calling the law “self-pairing” must preserve the possibility of singleton blocks unless fixed points have been excluded separately.

<a name="section-23-3"></a>

## 23.3 Counting Finite Pairs

**[Result 23.3.1](chapter-23.md#section-23-3).** Suppose $X$ has $N$ elements, with $k$ fixed points and $p$ exchanged pairs. Then

$$
N=k+2p,
\qquad
p=\frac{N-k}{2}.
$$

The number of distinct orbits is

$$
k+p=\frac{N+k}{2}.
$$

In particular, $N$ and $k$ have the same parity. An involution on an odd finite carrier must fix at least one input. A fixed-point-free involution on a finite carrier requires an even number of elements.

**[Result 23.3.2](chapter-23.md#section-23-3).** Even cardinality does not select a unique pairing. On a labeled carrier of size $2m$, the number of pair partitions is

$$
\frac{(2m)!}{2^m m!}.
$$

To obtain the count, arrange all $2m$ labels and group adjacent entries into pairs. Each partition appears $2^m$ times through the choices of order within its pairs and $m!$ times through the ordering of the pairs. Dividing removes those repetitions.

For 64 labeled states, the count is $64!/(2^{32}\cdot 32!)$. A natural transformation can select one particular pairing from this collection. The number of states alone does not select it.

<a name="section-23-4"></a>

## 23.4 Binary Complementation: Thirty-Two Pairs

Use EX03’s carrier $H=\{0,1\}^{6}$, with coordinates listed from bottom to top. Define bit complementation by

$$
C(x_1,\ldots,x_6)=(1-x_1,\ldots,1-x_6).
$$

Each coordinate is complemented twice:

$$
1-(1-x_i)=x_i.
$$

Thus $C^{2}=\mathrm{id}_{H}$. No word is fixed, because $C(x)=x$ would require every coordinate to satisfy $1-x_{i} = x_{i}$, whose real solution 1/2 is outside the admitted binary set.

Consequently, the 64 words form 32 two-element orbits. For example, $(0,0,0,0,0,0)$ pairs with $(1,1,1,1,1,1)$, while $(1,0,1,0,1,0)$ pairs with $(0,1,0,1,0,1)$. Each word has exactly one partner under this specified rule.

Admitting graded coordinates would change the carrier. On $[0,1]^{6}$, the same coordinate formula fixes the all-half vector. That comparison supplies no fixed point in the binary carrier and introduces no unknown membership into the calculation.

**[Result 23.4.1](chapter-23.md#section-23-4) (G04).** The set version has the same classical obstruction. For a nonempty underlying carrier $U$, define $N_{U}(A)=U\setminus A$ on its subsets. Double complement restores $A$. If $A=U\setminus A$, any $u\in U$ would satisfy $u\in A$ exactly when $u\notin A$, which classical membership does not admit.

Hence $(A,A)$ cannot be a classical complementary pair on nonempty $U$. A fixed point of some other involution concerns another rule and does not overturn this result.

<a name="section-23-5"></a>

## 23.5 Line Reversal: Eight Fixed Words

Now define reversal of coordinate order on the same binary carrier:

$$
R(x_1,x_2,x_3,x_4,x_5,x_6)
=
(x_6,x_5,x_4,x_3,x_2,x_1).
$$

Reversing twice restores every coordinate, so $R$ is also an involution. Its fixed points satisfy

$$
x_1=x_6,\qquad x_2=x_5,\qquad x_3=x_4.
$$

The first three bits can be chosen freely, and they determine the rest. There are $2^{3}=8$ fixed points. The remaining 56 words form 28 pairs.

| Operation on $H$   | Fixed points | Exchanged pairs | Total orbits |
|--------------------|--------------|-----------------|--------------|
| Identity           | 64           | 0               | 64           |
| Bit complement $C$ | 0            | 32              | 32           |
| Line reversal $R$  | 8            | 28              | 36           |

The two-step law is common to all three rows. It determines the possible orbit sizes, while the particular map determines which inputs are fixed.

For example, $(1,0,1,1,0,1)$ is fixed by $R$. It is still changed by $C$. A word can be invariant under one operation and exchanged by another; “self-opposite” without the operation specified leaves that distinction unresolved.

<!-- FIGURE_INSERT_BEGIN 2 -->

<a name="figure-2"></a>

### Figure 2. Two-step return does not require exchange

<img src="../images/plate-2.svg" alt="Figure 2. Two-step return does not require exchange. The full reading and scope follow this plate.">

On the same carrier $H=\{0,1\}^{6}$, bit complementation $C$ and coordinate reversal $R$ are both involutions: $$ C(x_1,\ldots,x_6)=(1-x_1,\ldots,1-x_6),\qquad R(x_1,\ldots,x_6)=(x_6,\ldots,x_1),\qquad C^2=R^2=\operatorname{id}_H. $$

**Reading the figure.** The same two-step law permits both two-element orbits and singletons. Here $R$ fixes exactly the eight palindromic words; $C$ fixes none. A word may be fixed under one operation and exchanged under another.

**Scope.** Examples display selected words, not the full orbit partitions. The counts apply to the binary six-coordinate carrier, not graded coordinates.

\[Drawing: see [Figure 2](chapter-23.md#figure-2) in the PDF.\]

<!-- FIGURE_INSERT_END 2 -->

<a name="section-23-6"></a>

## 23.6 Restriction and Reciprocal Fixed States

**[Result 23.6.1](chapter-23.md#section-23-6).** Restricting an involution requires closure. For a nonempty subset $Y\subseteq X$, the retained rule defines an involution $Y\to Y$ exactly when $f[Y]\subseteq Y$.

Under that condition, each retained input keeps its partner and the original two-step equation still holds. Its fixed-point set is $\operatorname{Fix}(f)\cap Y$. Equivalently, a closed subset consists of whole singleton or pair blocks.

Removing just one member of an exchanged pair breaks closure. For $C$, the singleton containing only the all-zero word is not closed: its image is the omitted all-one word. The rule still maps that retained word into $H$, but it is no longer a self-map of the chosen singleton.

EX04 gives another useful restriction. For positive dimensionless $a,b$, $K=ab$ and $x>0$,

$$
R_K(x)=\frac{K}{x},
\qquad
R_K^2=\operatorname{id}_{(0,\infty)}.
$$

Its unique positive fixed point is $\sqrt{ab}$, obtained from $x^{2}=ab$. At $a=2,b=8$, it exchanges 2 and 8 and fixes 4.

Remove 4 from the positive carrier. The remainder is closed, since $16/x=4$ would require $x=4$. The restricted involution is now fixed-point-free. The original positive-domain map continues to fix 4.

The formula and the admitted carrier jointly determine the fixed-point claim. A restriction can remove fixed points while preserving every remaining pair.

<a name="section-23-7"></a>

## 23.7 Changing Every Input Is Weaker Than Pairing

A fixed-point-free map need not be an involution. On $\{0,1,2\}$, define

$$
d(0)=1,\qquad d(1)=0,\qquad d(2)=0.
$$

Every input changes, but 1 and 2 merge. Also $d(d(2))=1\ne2$. The map has neither an inverse nor the required pair decomposition.

Invertibility alone is also weaker. Chapter 22’s six-line rotation $T$ is bijective, but $T^{2}$ sends $(1,0,0,0,0,0)$ to $(0,0,1,0,0,0)$. It is not an involution.

Selected inputs can nevertheless return sooner: the all-zero word is fixed by $T$. Its behavior does not establish $T^{2}=\mathrm{id}_{H}$. The involution claim must hold throughout the declared carrier.

These controls separate three questions: whether each input changes, whether information is retained sufficiently for inversion, and whether repeating the same operation restores every input.

<a name="section-23-8"></a>

## 23.8 Inversion as an Operation on Maps

**[Definition 23.8.1](chapter-23.md#section-23-8).** Fix a nonempty carrier $X$, and let $\operatorname{Bij}(X)$ be the carrier of all bijections $X\to X$. Define

$$
\mathcal I:\operatorname{Bij}(X)\to\operatorname{Bij}(X),
\qquad
\mathcal I(f)=f^{-1}.
$$

Then

$$
\mathcal I(\mathcal I(f))
=
(f^{-1})^{-1}
=
f.
$$

**[Result 23.8.2](chapter-23.md#section-23-8) (G12).** The proof uses the inverse identities. If $f^{-1}$ undoes $f$, those same two equations say that $f$ undoes $f^{-1}$. Uniqueness of the inverse then gives the displayed equality. Therefore $\mathcal I$ is an involution on its map carrier.

This holds even when $f$ is not an involution on $X$. For the six-line rotation, taking the inverse twice returns the original map $T$. Applying $T$ twice to a word need not return that word.

| Operation                  | Input                       | Result after two applications                   |
|----------------------------|-----------------------------|-------------------------------------------------|
| State involution $f$       | $x\in X$                    | $f(f(x))=x$, by the involution hypothesis       |
| Map inversion $\mathcal I$ | $f\in\operatorname{Bij}(X)$ | $(f^{-1})^{-1}=f$, for every admitted bijection |

For a bijection $f:X\to Y$ between different carriers, inversion has output type $\operatorname{Bij}(Y,X)$. Applying inversion again returns type $\operatorname{Bij}(X,Y)$. The double-inversion identity remains valid with those exchanged types; a fixed-point comparison additionally requires matching types or a declared identification.

<a name="section-23-9"></a>

## 23.9 Which Maps Are Fixed by Inversion?

On $\operatorname{Bij}(X)$, a fixed point of $\mathcal I$ satisfies

$$
\mathcal I(f)=f
\quad\Longleftrightarrow\quad
f^{-1}=f
\quad\Longleftrightarrow\quad
f^2=\operatorname{id}_X.
$$

**[Result 23.9.1](chapter-23.md#section-23-9).** The fixed points of map inversion are therefore all involutions on $X$, including nonidentity ones. Identity maps are only one part of this family.

The complement map $C$ makes the levels especially clear. On $H$, $C$ has no fixed point. On $\operatorname{Bij}(H)$, $C$ is a fixed point of $\mathcal I$ because $C^{-1}=C$. Both statements hold: they concern different carriers and different operations.

Likewise, line reversal $R$ is fixed by inversion as a map, while having eight fixed binary words under its own action. A count of fixed points does not count the fixed maps of an operation on maps.

<a name="section-23-10"></a>

## 23.10 What Self-Pairing Establishes

An involution supplies a precise return law and a partition into singletons and pairs. It does not by itself assign value, establish dynamic stability, or select a preferred interpretation of its inputs.

Even the signature of a map supplies only part of the account. Let $X$ and $Y$ be distinct declared sorts with at least two elements in $X$, choose $y_{0}\in Y$, and define $\kappa:X\to Y$ by $\kappa(x)=y_{0}$. This constant rule changes the output sort while retaining no distinctions between inputs. The type alone establishes neither sensitivity to the input nor a new practical capability.

By contrast, the inversion operation above has an explicit rule on bijections and a proved return identity. Its properties follow from that construction. Applications still require their own interpretation and conditions of availability.

A useful self-pairing record therefore states the input carrier, the operation, the universal two-step law, the fixed-point condition, and the resulting blocks. Restrictions retain closure; comparisons between levels retain their input types. These declarations make a statement about an object being “its own opposite” inspectable.
