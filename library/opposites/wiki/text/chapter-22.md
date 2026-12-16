[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 160](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=160) · [Previous](chapter-21.md) · [Next](chapter-23.md)

# CHAPTER 22 Composition, Identity, and Partial Operations

A transformation can supply the next transformation’s input. Once operations are chained, their individual formulas are no longer enough: the order, intermediate states, and conditions of admission determine what the sequence does.

Composition makes those dependencies explicit. Identity specifies what counts as leaving the declared input unchanged. Partial operations record where a rule is available. Together they let us distinguish a valid sequence from an unavailable one, a restored state from an erased distinction, and a repeated description from a repeated underlying state.

<a name="section-22-1"></a>

## 22.1 Composable Maps

Concepts · [Composition](appendix-i.md#term-composition)

**[Definition 22.1.1](chapter-22.md#section-22-1).** Let $X$, $Y$, and $Z$ be nonempty carriers, and let $f:X\to Y$ and $g:Y\to Z$ be total maps. Their composite is

$$
g\circ f:X\to Z,
\qquad
(g\circ f)(x)=g(f(x)).
$$

The rightmost map acts first. Its output is the next map’s input. Matching the intermediate carrier $Y$ guarantees that $g$ receives an admitted input whenever $f$ is applied.

Reversing the written factors requires another type check. The expression $f\circ g$ may fail to be admitted, or it may have different input and output carriers. Comparing the two maps requires matching declarations before their values can be compared.

When one declared output range lies inside another map’s domain, an explicit inclusion or restriction can supply the connection. When outputs require a conversion between representations, that conversion is another map in the sequence. Shared labels do not by themselves establish compatible sorts.

<a name="section-22-2"></a>

## 22.2 Identity on a Declared Carrier

**[Definition 22.2.1](chapter-22.md#section-22-2).** The identity map returns each input unchanged:

$$
\operatorname{id}_X:X\to X,
\qquad
\operatorname{id}_X(x)=x.
$$

**[Result 22.2.2](chapter-22.md#section-22-2).** For $f:X\to Y$, the identity laws are

$$
\operatorname{id}_Y\circ f=f,
\qquad
f\circ\operatorname{id}_X=f.
$$

Both follow by evaluating either side at an arbitrary $x\in X$. The identity belongs on the appropriate carrier: $\mathrm{id}_{Y}$ acts on the output of $f$, while $\mathrm{id}_{X}$ acts on its input.

An identity map is not generally a constant map. The rule $k(x)=0$ on $\mathbb{R}$ leaves 0 fixed but changes every other input. Nor does an unchanged observed score establish an unchanged state. Identity concerns every component included in the declared input.

These equations describe maps. If an action model offers an idle action, whether it realizes the identity on the whole modeled state is a further claim about that action’s update rule.

<a name="section-22-3"></a>

## 22.3 Associativity and the Order of Steps

**[Result 22.3.1](chapter-22.md#section-22-3).** Let $h:Z\to W$ be another total map, with $W$ nonempty. Then

$$
h\circ(g\circ f)=(h\circ g)\circ f.
$$

Both sides send $x$ to $h(g(f(x)))$. This proves associativity for the compatible maps. Parentheses can change while the sequence remains $f$, then $g$, then $h$.

Exchanging steps is a different operation. On $\mathbb{R}$, let $f(x)=2x$ and $g(x)=x+1$. Then

$$
(g\circ f)(x)=2x+1,
\qquad
(f\circ g)(x)=2x+2.
$$

The orders differ at every real input. At $x=3$, doubling then incrementing gives 7; incrementing then doubling gives 8.

**[Definition 22.3.2](chapter-22.md#section-22-3).** For maps $p,q:X\to X$, commutation means $p\circ q=q\circ p$ throughout $X$. It is an additional property. Agreement at one input does not establish it, and associativity supplies no general permission to exchange factors.

<a name="section-22-4"></a>

## 22.4 Undoing a Sequence

If $f:X\to Y$ and $g:Y\to Z$ are bijections, the inverse of their composite is

$$
(g\circ f)^{-1}=f^{-1}\circ g^{-1}.
$$

The last forward step must be undone first. For every $x\in X$ and $z\in Z$,

$$
\begin{aligned}
f^{-1}(g^{-1}(g(f(x))))&=x,\\
g(f(f^{-1}(g^{-1}(z))))&=z.
\end{aligned}
$$

These are the two restoration identities, so Chapter 21’s uniqueness result identifies the proposed map as the inverse.

For doubling followed by incrementing, the forward result is $2x+1$. Its inverse sends $y$ to $(y-1)/2$. Reversing the input through halving first and subtracting one afterward instead gives $y/2-1$. At $y=7$, these return 3 and 5/2 respectively.

The incorrectly ordered expression is a well-defined real map. Its failure concerns restoration, rather than formation or applicability. With different carriers, keeping the wrong inverse order can instead fail the type check.

<a name="section-22-5"></a>

## 22.5 Partial Operations and Composite Domains

**[Definition 22.5.1](chapter-22.md#section-22-5).** A partial-operation record specifies an ambient input carrier $X$, an output carrier $Y$, an admission set $D_{f}\subseteq X$, and a value $f(x)\in Y$ for each $x\in D_{f}$. Write

$$
f:X\rightharpoonup Y,
\qquad
\operatorname{dom}(f)=D_f.
$$

It is a total rule on its admitted inputs. The notation supplies no value at an excluded input and does not change the meaning of a total-map declaration. The admission set may be empty, representing no admitted input.

**[Definition 22.5.2](chapter-22.md#section-22-5).** For another partial operation $g:Y\rightharpoonup Z$, the composite has domain

$$
D_{g\circ f}
=
\{x\in D_f:f(x)\in D_g\}.
$$

Its value there is $g(f(x))$. Both admission checks matter. Being able to start the first operation does not ensure that its result admits the second.

For example, let $p(x)=x-1$ be total on $\mathbb{R}$, and let $q(x)=1/x$ have admission set $\mathbb{R}\setminus\{0\}$. Then

$$
(q\circ p)(x)=\frac1{x-1},
\qquad
D_{q\circ p}=\mathbb R\setminus\{1\},
$$

whereas $p\circ q$ has value $1/x-1$ and domain $\mathbb{R}\setminus\{0\}$. An input can admit one sequence while excluding the other. At $0$, $q\circ p$ is admitted and $p\circ q$ is not; at $1$, the situation reverses.

**[Result 22.5.3](chapter-22.md#section-22-5).** Associativity remains valid for partial maps with compatible ambient carriers. For three operations, both parenthesizations admit exactly those $x$ satisfying

$$
x\in D_f,\qquad
f(x)\in D_g,\qquad
g(f(x))\in D_h.
$$

Where admitted, both return $h(g(f(x)))$. Regrouping preserves these intermediate checks; it does not remove them.

<a name="section-22-6"></a>

## 22.6 Equality Includes the Domain

**[Definition 22.6.1](chapter-22.md#section-22-6).** For partial maps with the same ambient input and output carriers, equality requires the same admission set and the same value at every admitted input. Agreement only where both happen to be defined is weaker.

Take $S=\{0,1,2\}$. Let $U$ add one when the result remains in $S$, and let $L$ subtract one under the same condition. Thus $D_U=\{0,1\}$, $D_L=\{1,2\}$, $U(s)=s+1$, and $L(s)=s-1$.

| Start $s$ | $U(s)$      | $L(s)$      | $(L\circ U)(s)$ | $(U\circ L)(s)$ |
|-----------|-------------|-------------|-----------------|-----------------|
| 0         | 1           | Unavailable | 0               | Unavailable     |
| 1         | 2           | 0           | 1               | 1               |
| 2         | Unavailable | 1           | Unavailable     | 2               |

Regard $\mathrm{id}_{D}$ as identity restricted to $D$ and represented as a partial self-map of $S$. Then

$$
L\circ U=\operatorname{id}_{\{0,1\}},
\qquad
U\circ L=\operatorname{id}_{\{1,2\}}.
$$

Both return the start wherever they are admitted. Their domains differ, so they are unequal partial maps, and neither equals $\mathrm{id}_{S}$.

As a total map from $\{0,1\}$ to $\{1,2\}$, $U$ is bijective and $L$ is its inverse with those carriers. As partial operations on the ambient $S$, their restoration claims must retain the restricted identities just displayed. The chosen declaration determines what the inverse statement says.

<a name="section-22-7"></a>

## 22.7 An Invertible Six-Line Operation

Use EX03’s encoding $H=\{0,1\}^{6}$, with coordinates listed from bottom to top and 0/1 assigned to yin/yang for these calculations. Define rotation by

$$
T(x_1,x_2,x_3,x_4,x_5,x_6)
=
(x_6,x_1,x_2,x_3,x_4,x_5).
$$

The old first line moves to position 2. The inverse is

$$
T^{-1}(x_1,x_2,x_3,x_4,x_5,x_6)
=
(x_2,x_3,x_4,x_5,x_6,x_1).
$$

Substitution gives $T^{-1}\circ T=\mathrm{id}_{H}$ and $T\circ T^{-1} = \mathrm{id}_{H}$. Both operations are total on all 64 words, and no bit is discarded.

For $x=(1,0,0,0,0,0)$, one rotation gives $(0,1,0,0,0,0)$, and the inverse returns $x$. Another forward rotation instead gives $(0,0,1,0,0,0)$. Undoing the operation differs from repeating it once.

Six rotations restore every word, since each original coordinate has returned to its original position. Some words return sooner. Their shorter periods, fixed points, and orbit counts will receive separate treatment. The present calculation establishes the map, its inverse, and the convention determining the direction of rotation.

<a name="section-22-8"></a>

## 22.8 Many-to-One Maps and Lost Distinctions

A total map can be defined everywhere while losing information. In EX05, $h:\mathbb{R}\to\{-1,0,1\}$ given by $h(x)=\operatorname{sign}(x)$ maps 1 and 2 to the same label $+1$.

No function receiving only that label can recover both originals. A left inverse would require its value at +1 to equal both 1 and 2. The obstruction is noninjectivity, not an unavailable application.

Many-to-one maps can also conceal differences between earlier sequences. Let $k:\mathbb{R}\to \mathbb{R}$ be the constant map $k(x)=0$. For the doubling and increment maps,

$$
k\circ g\circ f=k\circ f\circ g,
$$

although $g\circ f\ne f\circ g$. Equality after the final observation does not establish equality before it.

If the final map were injective, its equal outputs would force equal inputs, allowing that cancellation. Without such a condition, canceling a shared final map can discard exactly the distinction under examination.

Likewise, a preliminary map may expose only part of the input carrier. Agreement of two sequences on that image does not establish their agreement elsewhere. Coverage of the whole carrier, or another argument covering the omitted cases, is needed.

A proposed decoder must satisfy its recovery identity. Merely assigning it that name, or knowing that its encoding is injective, does not establish that an arbitrarily chosen decoding rule recovers the input.

<a name="section-22-9"></a>

## 22.9 Iteration and Repeated Admission

For a total map $F:X\to X$, define

$$
F^0=\operatorname{id}_X,
\qquad
F^{n+1}=F\circ F^n
\qquad(n=0,1,2,\ldots).
$$

The matching input and output carrier makes every finite iteration available. The superscript counts applications; $F^{2}(x)$ means $F(F(x))$, not generally the numerical square of $F(x)$.

Associativity gives

$$
F^{m+n}=F^m\circ F^n
\qquad(m,n\ge0).
$$

One can prove this by induction on $m$, beginning with the identity law. Powers of the same total map therefore commute with one another, although arbitrary different maps need not.

For a partial self-map, every intermediate input must remain admitted. In the bounded example, $U^{2}$ is defined only at 0 and returns 2. A third addition is unavailable, so $U^{3}$ has an empty domain. $U^{0}$ remains $\mathrm{id}_{S}$: zero applications require no addition to be performed.

An empty domain supplies no result at any input. It is not a zero-valued map and is not the identity. These distinctions prevent an unavailable continuation from being mistaken for a completed sequence with a special outcome.

<a name="section-22-10"></a>

## 22.10 Iteration Through an Exact Coarse Description

The iteration rule prepares the comparison of fine and coarse dynamics. In a separate EX05 model, take $a>0$ and define total maps

$$
F_a(x)=-ax,\qquad
h(x)=\operatorname{sign}(x),\qquad
Q(s)=-s,
$$

on $\mathbb R$, from $\mathbb R$ to $Y=\{-1,0,1\}$, and on $Y$, respectively. Then $h\circ F_a=Q\circ h$. Projecting after the fine update agrees with updating the retained sign.

Induction yields

$$
h(F_a^n(x))=Q^n(h(x)).
$$

The case $n=0$ follows from the identity maps. For the next step, apply $h\circ F_a=Q\circ h$ to $F_a^n(x)$, then use the preceding identity. Every finite iteration is admitted because these maps are total.

The retained sign returns after two updates, since $Q^{2}=\mathrm{id}_{Y}$. The fine state after two updates is $a^{2}x$. For nonzero $x$ and $a\ne1$, it has not returned.

Thus an exact coarse description can repeat while the fine state changes. The projection preserves the stated update relation without recovering the magnitude it discards. This is compatible with exact coarse dynamics and does not require a spurious coarse path.

<a name="section-22-11"></a>

## 22.11 A Record for Composed Operations

A reusable composition record can preserve the following fields:

| Field            | What to retain                                                          |
|------------------|-------------------------------------------------------------------------|
| Objects          | Input, intermediate, and output carriers                                |
| Rules            | Each operation and its admission set                                    |
| Sequence         | Which operation acts first and which acts next                          |
| Composite domain | Every intermediate admission condition                                  |
| Equality claim   | Matching declarations, equal domains, and equal values                  |
| Restoration      | The identity on the exact carrier restored                              |
| Information      | Distinctions retained, merged, restricted, or supplied separately       |
| Support          | Definition, argument, checked cases, and remaining application question |

The composition and identity definitions receive DEF; their laws, associativity, and the inverse-order formula receive RES under their stated conditions. The displayed domains and finite tables make their boundaries inspectable. Application to an actual process additionally needs the correspondence between modeled operations and available events.
