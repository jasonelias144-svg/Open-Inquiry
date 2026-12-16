[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 1035](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=1035) · [Previous](appendix-d.md) · [Next](appendix-f.md)

# APPENDIX E Hexagram Encodings, Operations, and Invariants

<a name="section-e-1"></a>

## E.1 Encoding and lookup order

Use the carrier $H=\{0,1\}^{6}$. A word $x=(x_{1},\ldots,x_{6})$ runs from the bottom line $x_{1}$ to the top line $x_{6}$. For these calculations, 0 for yin and 1 for yang. A horizontal string keeps that bottom-to-top order: its leftmost digit is the bottom line.

The lower block is $(x_{1},x_{2},x_{3})$; the upper block is $(x_{4},x_{5},x_{6})$. All 64 words are admitted.

The complete table uses lexicographic order on the displayed strings, with 0 preceding 1. Its lookup index is

$$
n(x)=\sum_{i=1}^{6}2^{6-i}x_i,\qquad 0\le n\le63.
$$

This assigns the bottom coordinate the highest index weight solely to make the printed strings sort in the familiar binary order. The index is a lookup label, not a traditional sequence number. It also differs from a convention that assigns the bottom coordinate the lowest binary weight.

Use Chapters 25–26; EX03.

<a name="section-e-2"></a>

## E.2 Operations, inverses, and composition

On the same bottom-to-top carrier, define

$$
\begin{aligned}
C(x)&=(1-x_1,\ldots,1-x_6),\\
R(x)&=(x_6,x_5,x_4,x_3,x_2,x_1),\\
S(x)&=(x_4,x_5,x_6,x_1,x_2,x_3),\\
T(x)&=(x_6,x_1,x_2,x_3,x_4,x_5).
\end{aligned}
$$

$C$ flips each bit. $R$ reverses the line order. $S$ exchanges the three-line blocks without reversing either block internally. $T$ moves each old line one position forward cyclically: old line 1 moves to position 2, and old line 6 moves to position 1.

All four maps are total bijections on $H$. $C,R,S$ are their own inverses; $T^{-1}=T^{5}$. The orders of $C,R,S,T$ are respectively $2,2,2,6$.

Composition is rightmost-first: $CR$ means $C\circ R$. Direct substitution gives

$$
C^2=R^2=S^2=\operatorname{id}_H,\quad
T^6=\operatorname{id}_H,\quad
S=T^3,\quad RTR=T^{-1}.
$$

$C$ commutes with every position permutation, including $R,S,T$. $R$ and $S$ commute. $R$ and $T$ generally do not: at 100000, $RT$ gives 000010 while $TR$ gives 100000.

For $x=101100$, the images are $Cx=010011$, $Rx=001101$, $Sx=100101$, and $Tx=010110$. Its combined images $CRx=110010$ and $CSx=011010$ can be reconstructed by applying $C$ to the appropriate table entry.

<a name="section-e-3"></a>

## E.3 Complete transformation table

Every word in every column below is printed bottom-to-top, left to right, with 0 for yin and 1 for yang. The row number $n$ is the lookup index of §E.1. Leading zeros are part of each six-digit word.

| $n$ | Word $x$ | $Cx$   | $Rx$   | $Sx$   | $Tx$   |
|-----|----------|--------|--------|--------|--------|
| 0   | 000000   | 111111 | 000000 | 000000 | 000000 |
| 1   | 000001   | 111110 | 100000 | 001000 | 100000 |
| 2   | 000010   | 111101 | 010000 | 010000 | 000001 |
| 3   | 000011   | 111100 | 110000 | 011000 | 100001 |
| 4   | 000100   | 111011 | 001000 | 100000 | 000010 |
| 5   | 000101   | 111010 | 101000 | 101000 | 100010 |
| 6   | 000110   | 111001 | 011000 | 110000 | 000011 |
| 7   | 000111   | 111000 | 111000 | 111000 | 100011 |
| 8   | 001000   | 110111 | 000100 | 000001 | 000100 |
| 9   | 001001   | 110110 | 100100 | 001001 | 100100 |
| 10  | 001010   | 110101 | 010100 | 010001 | 000101 |
| 11  | 001011   | 110100 | 110100 | 011001 | 100101 |
| 12  | 001100   | 110011 | 001100 | 100001 | 000110 |
| 13  | 001101   | 110010 | 101100 | 101001 | 100110 |
| 14  | 001110   | 110001 | 011100 | 110001 | 000111 |
| 15  | 001111   | 110000 | 111100 | 111001 | 100111 |
| 16  | 010000   | 101111 | 000010 | 000010 | 001000 |
| 17  | 010001   | 101110 | 100010 | 001010 | 101000 |
| 18  | 010010   | 101101 | 010010 | 010010 | 001001 |
| 19  | 010011   | 101100 | 110010 | 011010 | 101001 |
| 20  | 010100   | 101011 | 001010 | 100010 | 001010 |
| 21  | 010101   | 101010 | 101010 | 101010 | 101010 |
| 22  | 010110   | 101001 | 011010 | 110010 | 001011 |
| 23  | 010111   | 101000 | 111010 | 111010 | 101011 |
| 24  | 011000   | 100111 | 000110 | 000011 | 001100 |
| 25  | 011001   | 100110 | 100110 | 001011 | 101100 |
| 26  | 011010   | 100101 | 010110 | 010011 | 001101 |
| 27  | 011011   | 100100 | 110110 | 011011 | 101101 |
| 28  | 011100   | 100011 | 001110 | 100011 | 001110 |
| 29  | 011101   | 100010 | 101110 | 101011 | 101110 |
| 30  | 011110   | 100001 | 011110 | 110011 | 001111 |
| 31  | 011111   | 100000 | 111110 | 111011 | 101111 |
| 32  | 100000   | 011111 | 000001 | 000100 | 010000 |
| 33  | 100001   | 011110 | 100001 | 001100 | 110000 |
| 34  | 100010   | 011101 | 010001 | 010100 | 010001 |
| 35  | 100011   | 011100 | 110001 | 011100 | 110001 |
| 36  | 100100   | 011011 | 001001 | 100100 | 010010 |
| 37  | 100101   | 011010 | 101001 | 101100 | 110010 |
| 38  | 100110   | 011001 | 011001 | 110100 | 010011 |
| 39  | 100111   | 011000 | 111001 | 111100 | 110011 |
| 40  | 101000   | 010111 | 000101 | 000101 | 010100 |
| 41  | 101001   | 010110 | 100101 | 001101 | 110100 |
| 42  | 101010   | 010101 | 010101 | 010101 | 010101 |
| 43  | 101011   | 010100 | 110101 | 011101 | 110101 |
| 44  | 101100   | 010011 | 001101 | 100101 | 010110 |
| 45  | 101101   | 010010 | 101101 | 101101 | 110110 |
| 46  | 101110   | 010001 | 011101 | 110101 | 010111 |
| 47  | 101111   | 010000 | 111101 | 111101 | 110111 |
| 48  | 110000   | 001111 | 000011 | 000110 | 011000 |
| 49  | 110001   | 001110 | 100011 | 001110 | 111000 |
| 50  | 110010   | 001101 | 010011 | 010110 | 011001 |
| 51  | 110011   | 001100 | 110011 | 011110 | 111001 |
| 52  | 110100   | 001011 | 001011 | 100110 | 011010 |
| 53  | 110101   | 001010 | 101011 | 101110 | 111010 |
| 54  | 110110   | 001001 | 011011 | 110110 | 011011 |
| 55  | 110111   | 001000 | 111011 | 111110 | 111011 |
| 56  | 111000   | 000111 | 000111 | 000111 | 011100 |
| 57  | 111001   | 000110 | 100111 | 001111 | 111100 |
| 58  | 111010   | 000101 | 010111 | 010111 | 011101 |
| 59  | 111011   | 000100 | 110111 | 011111 | 111101 |
| 60  | 111100   | 000011 | 001111 | 100111 | 011110 |
| 61  | 111101   | 000010 | 101111 | 101111 | 111110 |
| 62  | 111110   | 000001 | 011111 | 110111 | 011111 |
| 63  | 111111   | 000000 | 111111 | 111111 | 111111 |

The table lists states and their images, rather than choosing an opposite partner independently of an operation. Applying the appropriate column rule again restores a word for $C,R,S$; $T$ may require six applications.

<a name="section-e-4"></a>

## E.4 Fixed points and pairs in the commuting family

Let $I=\mathrm{id}_{H}$. The following counts concern the bottom-to-top six-bit carrier just defined. A row counts iteration of that individual map, not the joint action of all the rows.

| Map   | Fixed points | Exchanged pairs | Orbits of that map |
|-------|--------------|-----------------|--------------------|
| $I$   | 64           | 0               | 64                 |
| $C$   | 0            | 32              | 32                 |
| $R$   | 8            | 28              | 36                 |
| $S$   | 8            | 28              | 36                 |
| $CR$  | 8            | 28              | 36                 |
| $CS$  | 8            | 28              | 36                 |
| $RS$  | 16           | 24              | 40                 |
| $CRS$ | 0            | 32              | 32                 |

Each listed map squares to $I$. If $f$ words are fixed, the remaining $64-f$ words form disjoint pairs, so there are $(64-f)/2$ pairs and $(64+f)/2$ orbits.

The fixed counts follow from coordinate constraints. $C$ would require a binary bit to equal its complement. $R$ requires $x_{1}=x_{6}$, $x_{2}=x_{5}$, $x_{3}=x_{4}$; three freely chosen bits give eight words. $S$ requires equal three-line blocks, again giving eight.

For $CR$, reflected partners must complement one another. For $CS$, the upper block must complement the lower block. Each condition leaves three free bits and gives eight fixed points.

$RS$ reverses inside each block:

$$
RS(x)=(x_3,x_2,x_1,x_6,x_5,x_4).
$$

Its fixed conditions $x_{1}=x_{3}$ and $x_{4}=x_{6}$ leave four free bits, giving sixteen words. $CRS$ has no fixed point: the middle bit of each block would have to equal its own complement.

The fixed sets differ. For example, 100001 is fixed by $R$, 100100 by $S$, and 101010 by $CR$. Fixation under a composition does not require fixation under either component separately.

<a name="section-e-5"></a>

## E.5 Rotation periods and fourteen cyclic orbits

$T$ has order six as a transformation. An individual word can return sooner. For $d$ dividing six, fixation under $T^{d}$ means repeating a block of $d$ bits:

$$
|\operatorname{Fix}(T^d)|=2^d,\qquad d=1,2,3,6.
$$

These totals include smaller periods. Subtraction gives the exact-period state counts $N_{1}=2$, $N_{2}=4-2=2$, $N_{3}=8-2=6$, and $N_{6}=64-2-2-6=54$.

| Exact period | Words | Rotation orbits |
|--------------|-------|-----------------|
| 1            | 2     | 2               |
| 2            | 2     | 1               |
| 3            | 6     | 2               |
| 6            | 54    | 9               |
| Total        | 64    | 14              |

Each orbit of period $d$ contains $d$ words, explaining the division in the final column. The all-zero and all-one words are separate singleton rotation orbits. The alternating words form the unique two-word orbit.

More generally, the permutation of positions induced by $T^{k}$ has $\gcd(6,k)$ cycles. A fixed point is constant on each cycle, so the fixed counts for $k=0,\ldots,5$ are $64,2,4,8,4,2$, using $\gcd(6,0)=6$. Their average is $84/6=14$.

This average counts cyclic orbits. It does not convert the longer cycles into opposite pairs.

<a name="section-e-6"></a>

## E.6 A different action with the same orbit count

The eight distinct maps

$$
K=\{I,C,R,S,CR,CS,RS,CRS\}
$$

form the group generated by the three commuting involutions $C,R,S$. Their fixed counts are the entries of §E.4.

For a finite group acting on a finite carrier, count incidences $(g,x)$ with $g(x)=x$. An orbit of size $d$ has a stabilizer of size $|K|/d$ at each of its $d$ states. It contributes $|K|$ incidences. Therefore the average number of fixed points is the number of orbits:

$$
\#(H/K)=\frac{64+0+8+8+8+8+16+0}{8}=14.
$$

These fourteen classes are different from the fourteen rotation classes. $K$ joins 000000 to 111111 through $C$; rotation keeps them in separate singleton classes. Equality of orbit counts does not establish equality of partitions.

<!-- FIGURE_INSERT_BEGIN 109 -->

<a name="figure-109"></a>

### Figure 109. Equal orbit counts need not give equal partitions

<img src="../images/plate-109.svg" alt="Figure 109. Equal orbit counts need not give equal partitions. The full reading and scope follow this plate.">

Two distinct transformation families act on the same 64 six-bit words. Each produces fourteen orbits, but they do not divide the carrier into the same classes. $$ H=\{0,1\}^6,\quad T(x_1,\ldots,x_6)=(x_6,x_1,\ldots,x_5),\quad K=\langle C,R,S\rangle. $$

**Reading the figure.** The matching totals count *classes*, not identical classes. Rotation fixes both uniform words; bit complementation, present in $K$, exchanges them. Orbit length is information that the count alone omits.

**Scope.** Appendix E.5–E.6; exact finite binary actions, with words printed bottom-to-top and composition rightmost-first. No traditional hexagram reading or empirical meaning follows from these orbit counts.

\[Drawing: see [Figure 109](appendix-e.md#figure-109) in the PDF.\]

<!-- FIGURE_INSERT_END 109 -->

<a name="section-e-7"></a>

## E.7 The full combined action has eight classes

Let $G$ be generated by $C,R,T$. Since $S=T^{3}$, block exchange is included. The composition laws reduce every element to

$$
C^aT^kR^b,\qquad a,b\in\{0,1\},\quad 0\le k<6.
$$

These 24 maps are distinct. The twelve position maps differ on the six positions; complementation distinguishes the other twelve by their images of 000000.

For a position permutation $p$ with $c(p)$ cycles, a fixed point of its induced map $P$ is constant on each cycle. A fixed point of $CP$ must alternate along each cycle. Hence

$$
|\operatorname{Fix}(P)|=2^{c(p)},\qquad
|\operatorname{Fix}(CP)|=
\begin{cases}
2^{c(p)},&\text{all position cycles have even length},\\
0,&\text{otherwise}.
\end{cases}
$$

The resulting fixed-point counts use the same bottom-to-top convention, with rightmost-first composition:

| $k$          | $T^{k}$ | $T^{k}R$ | $CT^{k}$ | $CT^{k}R$ |
|--------------|---------|----------|----------|-----------|
| 0            | 64      | 8        | 0        | 8         |
| 1            | 2       | 16       | 2        | 0         |
| 2            | 4       | 8        | 0        | 8         |
| 3            | 8       | 16       | 8        | 0         |
| 4            | 4       | 8        | 0        | 8         |
| 5            | 2       | 16       | 2        | 0         |
| Column total | 84      | 72       | 12       | 24        |

There are 192 fixed incidences and 24 group elements, giving $192/24=8$ combined orbits.

The following are the lexicographically least representatives. Each displayed word again runs bottom-to-top, with 0 for yin and 1 for yang.

| Representative | Orbit size | Numbers of ones occurring |
|----------------|------------|---------------------------|
| 000000         | 2          | 0,6                       |
| 000001         | 12         | 1,5                       |
| 000011         | 12         | 2,4                       |
| 000101         | 12         | 2,4                       |
| 000111         | 6          | 3                         |
| 001001         | 6          | 2,4                       |
| 001011         | 12         | 3                         |
| 010101         | 2          | 3                         |

Applying the 24 normal forms to each representative reconstructs its class. The eight classes are disjoint and their sizes sum to 64. Orbit sizes $2,6,12$ correspond to stabilizer sizes $12,4,2$.

Use Chapter 26.7–26.9 for the joint-action derivations.

<a name="section-e-8"></a>

## E.8 Invariants and binary algebra

The Hamming weight $w(x)=\sum_{i}x_{i}$ counts ones using ordinary integer addition. Position rearrangements preserve it; $C$ sends it to $6-w(x)$. Thus the unordered pair $\{w(x),6-w(x)\}$, or equivalently $\min(w(x),6-w(x))$, is invariant under $G$.

That value is not a complete orbit classifier. The words 000011 and 000101 have the same weight pair $\{2,4\}$ but occupy different $G$-orbits: their two ones have different cyclic separation.

Hamming distance is

$$
d_H(x,y)=\sum_{i=1}^{6}|x_i-y_i|.
$$

Position permutations rearrange these summands. Complementing both words preserves each summand. Every element of $G$ therefore preserves this distance, although it can move both states.

If $H$ is instead read as the vector space $\mathbb{F}_{2}^{6}$, addition is coordinatewise XOR. $R,S,T$ are linear permutation maps. $C$ is the affine translation $x\mapsto x+u$ with $u=(1,1,1,1,1,1)$. It is not linear because $C(0)=u\ne0$. Integer weight and XOR addition belong to different calculations.

The all-zero word is the additive identity in this vector-space structure. $I$ is the identity transformation acting on words. Being fixed by every rotation does not turn a word into that transformation. In particular, 000000 and 111111 are rotation-fixed states but exchange under $C$.

<a name="section-e-9"></a>

## E.9 Pairings, relabelings, and additional data

$C$ and $CRS$ each give 32 pairs, yet give different partners. At 101100, $C$ gives 010011 while $CRS$ gives 010110. A pair count does not select a pairing.

On a labeled 64-state carrier, all partitions into 32 unordered pairs are counted by

$$
\frac{64!}{2^{32}\,32!}.
$$

Start with an ordering of the 64 states, group neighboring entries into pairs, then divide by the two internal orders of each pair and by the order of the 32 pairs. Each such matching defines a fixed-point-free involution, and conversely. The selected line operations supply particular structured matchings within this much larger collection.

An ordering is further data. Given a checked bijection $L$ from some label set onto $H$, a word operation $P$ is represented on those labels by $L^{-1}\circ P\circ L$. This translation preserves the transformation structure; it does not show that $P$ generated the ordering.

No source-specific naming or sequence crosswalk is used in the complete table. Names and sequence numbers can be attached after the corresponding bijection and line convention have been checked.

<a name="section-e-10"></a>

## E.10 Using the reference

Read a row with its bottom-to-top convention. Select the operation before identifying a partner. For repeated operations, keep composition order and the acting family explicit.

For a fixed-point claim, solve $P(x)=x$. For a pair partition, establish both involution and absence of fixed points. For an orbit statement, identify whether it concerns one map, $K$, or $G$. For an invariant, state its equation and whether it distinguishes complete orbits.

The table and counts are exact consequences of the declared binary model. They supply a reproducible structural reference; an interpretation of a figure or its use in a situation requires additional evidence and context.\[E1\]

SOURCE NOTE

\[E1\] The reference develops EX03 and Chapters 25–26, with Appendix D’s operation conventions retained. The complete 64-row table is generated directly from the stated formulas. Individual fixed sets, rotation periods, the eight-map and twenty-four-map actions, and their orbit representatives are checked exhaustively. Hamming-distance and binary linear/affine claims retain their declared carriers. No traditional crosswalk, divinatory result, empirical effectiveness, or interpretation is inferred from these finite calculations.
