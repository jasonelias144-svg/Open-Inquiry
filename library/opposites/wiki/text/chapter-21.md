[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 154](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=154) · [Previous](part-iii.md) · [Next](chapter-22.md)

# CHAPTER 21 Reversal, Converse, and Inverse

A reversed arrow can mean several things. It may represent a displacement pointing the other way, a relation described from its second role, or a map that recovers a previous state. The drawings can resemble one another while the operations act on different objects.

The distinction becomes precise when the input and the restoration claim are stated. What is being reversed? Which domain admits the operation? Does the result redescribe an existing event, select another target, or undo a transformation? These questions organize the three constructions developed here.

<a name="section-21-1"></a>

## 21.1 Directional Reversal

Concepts · [Reversal](appendix-i.md#term-reversal)

**[Definition 21.1.1](chapter-21.md#section-21-1).** Let $V$ be a real vector space. Define directional reversal by the additive inverse:

$$
r:V\to V,\qquad r(v)=-v.
$$

Then $r(r(v))=v$ for every $v$. In a Euclidean space it also preserves length. For a nonzero vector, the unit direction $v/\|v\|$ becomes its negative.

The qualification “nonzero” matters. Zero is fixed by $r$, but zero has no unit direction under this definition. Moreover, $r(v)=v$ implies $2v=0$, so zero is the only fixed vector in a real vector space.

Exact vector reversal preserves magnitude. The reversal of $(1,0)$ is $(-1,0)$, whereas $(-2,0)$ has the reversed direction with a different magnitude. The vector $(0,1)$ supplies another direction without supplying the reverse of $(1,0)$. Failure to point one way leaves more possibilities than pointing exactly the other way.

A position requires a reference. If $o$ is fixed and $p-o$ is the displacement to $p$, the target with reversed displacement is

$$
p'=o-(p-o)=2o-p.
$$

For $o=3$ and $p=5$ on a real line, the reversed target is 1. The reference 3 stays fixed. If the admitted positions form a restricted set, that set must contain the target before this construction specifies an admitted position.

A passive change of coordinates can also negate components while continuing to describe the same target. [Chapter 18](chapter-18.md) distinguished that operation from changing the represented position. Likewise, reversing a vector and reversing the handedness of a coordinate basis require different definitions. The map and the object it acts on must remain explicit.

<a name="section-21-2"></a>

## 21.2 Relational Converse

Concepts · [Converse](appendix-i.md#term-converse)

Let $R\subseteq X\times Y$ be a binary relation. Its converse, as in [Definition 15.4.1](chapter-15.md#section-15-4), is

$$
R^{\smile}
=
\{(y,x)\in Y\times X:(x,y)\in R\}.
$$

Converse exchanges argument positions and their declared sorts. An authorship relation from people to documents becomes an authored-by relation from documents to people. The document is still a document; its position in the relation has changed.

For every admitted pair,

$$
(x,y)\in(R^{\smile})^{\smile}
\ \Longleftrightarrow\
(y,x)\in R^{\smile}
\ \Longleftrightarrow\
(x,y)\in R.
$$

Thus $(R^{\smile})^{\smile}=R$. This law requires no assumption that $R$ is nonempty, functional, or asymmetric.

In particular, converse exists for symmetric relations. When $X=Y$ and $R$ is symmetric, $R^{\smile}=R$. For example, $\{(\text{Mira},\text{Sol}),(\text{Sol},\text{Mira})\}$ equals its own converse. Symmetry makes the result unchanged; it does not make the operation unavailable.

Converse also differs from complement. Complement on $X\times Y$ selects the admitted pairs absent from $R$. Converse selects reversed pairs supported by $R$, with output carrier $Y\times X$. The two operations need their own relation symbols and carrier declarations.

<a name="section-21-3"></a>

## 21.3 The Same Event and an Actual Exchange

Return to the completed-transfer case of [Chapter 15](chapter-15.md) and EX19. Its event $e_1$ records Mira transferring message $m$ to Sol. The receiving description is defined by

$$
\operatorname{Receives}(v,u,q,e)
\quad\Longleftrightarrow\quad
\operatorname{Transfer}(u,v,q,e).
$$

Therefore $\operatorname{Receives}(\text{Sol},\text{Mira},m,e_1)$ is true. It describes the same completed transfer as $\operatorname{Transfer}(\text{Mira},\text{Sol},m,e_1)$. The message and event identifier remain fixed.

$\operatorname{Transfer}(\text{Sol},\text{Mira},m,e_1)$, by contrast, is false in that table. It exchanges the participants inside the original transfer relation. The actual reverse-direction transfer at $e_3$ involves message $n$ and another event. It supplies no reason to alter $e_1$.

Taking converse twice restores the description’s argument order. No message has to travel again. An actual return transfer would require an additional event, appropriate participants, and conditions permitting it. Even a return of the same item would leave further questions about what else had changed.

The unary speaking and listening predicates in EX19 do not supply this transfer relation on their own. Their stipulated memberships identify activities at cues. A converse claim needs the ordered relation whose positions are exchanged, together with any message, event, or context fields that the claim retains.

<a name="section-21-4"></a>

## 21.4 Inverse Functions and Two Restoration Identities

**[Definition 21.4.1](chapter-21.md#section-21-4).** Let $X$ and $Y$ be nonempty sets and $f:X\to Y$ a total function. A total function $g:Y\to X$ is a two-sided inverse of $f$ when

$$
g\circ f=\operatorname{id}_X,
\qquad
f\circ g=\operatorname{id}_Y.
$$

Here $g\circ f$ means first $f$, then $g$. The identity map $\mathrm{id}_{X}$ returns each $x$ unchanged; $\mathrm{id}_{Y}$ does the same on $Y$. Pointwise, the requirements are $g(f(x))=x$ for every $x\in X$ and $f(g(y))=y$ for every $y\in Y$.

These are claims about entire declared carriers. Restoring one selected input establishes neither universal identity. An application outside a map’s domain must first be diagnosed as inadmissible.

**[Result 21.4.2](chapter-21.md#section-21-4).** A total function has a two-sided inverse exactly when it is bijective, and that inverse is unique.

For injectivity, suppose $f(x_{1})=f(x_{2})$. Applying $g$ and using the first identity gives $x_{1}=x_{2}$. For surjectivity, take any $y\in Y$. The second identity writes $y=f(g(y))$, so $y$ lies in the image of $f$.

Conversely, if $f$ is bijective, each $y$ has exactly one predecessor $x$ with $f(x)=y$. Define $g(y)$ to be that predecessor. Existence makes $g$ total, uniqueness makes it single-valued, and the definition gives both restoration identities.

To prove uniqueness, suppose $g$ and $h$ are inverses. For every $y$,

$$
g(y)=g(f(h(y)))=h(y).
$$

Thus $g=h$, and we write $g=f^{-1}$.

**[Result 21.4.3](chapter-21.md#section-21-4).** The graph of any function has a relational converse. That converse is the graph of a total function $Y\to X$ precisely when $f$ is bijective: surjectivity supplies a predecessor for each $y$, and injectivity makes it unique. Converse is therefore available in cases where an inverse function is not.

<a name="section-21-5"></a>

## 21.5 Left and Right Inverses

**[Definition 21.5.1](chapter-21.md#section-21-5).** The two identities can be required separately.

| Relative to $f:X\to Y$       | Required equation          | Necessary property of $f$ |
|------------------------------|----------------------------|---------------------------|
| Left inverse $l:Y\to X$      | $l\circ f=\mathrm{id}_{X}$ | Injective                 |
| Right inverse $s:Y\to X$     | $f\circ s=\mathrm{id}_{Y}$ | Surjective                |
| Two-sided inverse $g:Y\to X$ | Both equations             | Bijective                 |

The injectivity proof above uses only the left identity; the surjectivity proof uses only the right identity. The words left and right refer to positions in the composition formulas, not to spatial directions.

Let $\mathbb{N}_{0}=\{0,1,2,\ldots\}$ and define

$$
j(n)=n+1,
\qquad
l(n)=\max(n-1,0).
$$

Then $l(j(n))=n$ for every $n$, so $l$ is a left inverse of $j$. But $j(l(0))=1$, so the other identity fails. No right inverse of $j$ exists on these carriers, because $j$ never reaches 0.

Regard the same successor rule instead as $j:\mathbb{N}_{0}\to\{1,2,3,\ldots\}$. It is now bijective, with inverse $k(m)=m-1$. The revised codomain is part of the revised result.

**[Result 21.5.2](chapter-21.md#section-21-5).** If a left inverse $l$ and a right inverse $s$ exist for the same $f$ and carriers, they coincide:

$$
l(y)=l(f(s(y)))=s(y).
$$

Their common map satisfies both identities. One-sided inverses can have freedom that disappears once both conditions hold.

<a name="section-21-6"></a>

## 21.6 Reciprocals as a Particular Inverse Case

The superscript −1 in $f^{-1}$ denotes the inverse function. It does not generally mean taking a numerical reciprocal of the output.

For $f:\mathbb{R}\to \mathbb{R}$ defined by $f(x)=2x$, the inverse is $f^{-1}(y)=y/2$. The expression $1/f(y)=1/(2y)$ gives a different rule and is undefined at 0, where $f^{-1}$ is defined.

EX04 supplies a case in which a numerical reciprocal is itself a map with an inverse. On positive dimensionless numbers, define $R_{1}(x)=1/x$. Then $R_{1}(R_{1}(x))=x$, so $R_{1}^{-1}=R_{1}$. This map happens to undo itself; invertibility in general does not require that equality.

More generally, for positive dimensionless $a$ and $b$, with $K=ab$ as in [Definition 18.5.1](chapter-18.md#section-18-5),

$$
R_K(x)=\frac{K}{x},
\qquad
R_K(R_K(x))=x
\qquad(x>0).
$$

It exchanges $a$ and $b$ and fixes $\sqrt{ab}$. Its fixed point is not an identity map: most admitted inputs move, although applying the map twice restores every input.

Writing $y=\log x$ gives

$$
\log(R_K(x))
=
\log a+\log b-y
=
2c-y,
\qquad
c=\frac{\log a+\log b}{2}.
$$

The reciprocal map becomes reflection about $c$ in logarithmic coordinates. For $a=2$ and $b=8$, the positive fixed point is 4 and the logarithmic center is $\log 4$. The arithmetic midpoint 5 belongs to a different construction.

The positive domain matters. On nonzero real numbers, $R_K$ also fixes $-\sqrt{ab}$, while the real logarithmic description above applies only to positive inputs. A domain change changes which claims remain available.

<a name="section-21-7"></a>

## 21.7 Information Required for Recovery

An inverse must distinguish all the original inputs it promises to recover. Consider the projection

$$
\pi:\{0,1\}^2\to\{0,1\},
\qquad
\pi(a,b)=a.
$$

Both $(0,0)$ and $(0,1)$ produce 0. A function receiving only 0 cannot return each of those distinct originals under the same rule. Hence $\pi$ has no left inverse and no two-sided inverse on these carriers.

There are right inverses:

$$
s_0(a)=(a,0),
\qquad
s_1(a)=(a,1),
\qquad
\pi\circ s_0=\pi\circ s_1=\operatorname{id}_{\{0,1\}}.
$$

Each selects a possible predecessor. Neither recovers every actual predecessor. For instance, $s_{0}(\pi(0,1))=(0,0)$, which changes the erased coordinate. The two right inverses also demonstrate that a right inverse need not be unique.

Restrict the original carrier to $W_{0}=\{(0,0),(1,0)\}$. The restricted projection $\pi_{0}:W_{0}\to\{0,1\}$ is bijective, and $s_{0}$, with codomain $W_{0}$, is its inverse. The missing coordinate is now fixed by the domain restriction.

Alternatively, retain the original second coordinate in an auxiliary record and supply it to recovery. That procedure receives more information than the projection output alone. A known restriction and a retained record can each enable recovery, but the result must identify which input it uses.

There is another conventional use of inverse notation. For any total $f:X\to Y$ and $B\subseteq Y$, the preimage

$$
f^{-1}[B]=\{x\in X:f(x)\in B\}
$$

exists without requiring an inverse function. Here $\pi^{-1}[\{0\}]=\{(0,0),(0,1)\}$ is a set of possible predecessors. Returning that set does not identify the original member. Point recovery, preimage sets, and a selected representative answer different questions.

<a name="section-21-8"></a>

## 21.8 A Mathematical Inverse and an Available Action

A mathematical inverse specifies a map. An action model must separately determine whether that map can be performed.

For positions $z\in \mathbb{Z}$, $f(z)=z+1$ is bijective and $g(z)=z-1$ is its inverse. Suppose the only permitted operations are $f$ and the identity. Then $g$ exists mathematically but is not a permitted operation. Every finite sequence sends $z$ to $z+k$ for some nonnegative integer $k$, so none moves a position downward.

A larger state description can also change the restoration question. In a separate toy model, let a state be $(z,n)$, where $n\in \mathbb{N}_{0}$ counts performed moves. A forward move and a retreat give

$$
(z,n)\longmapsto(z+1,n+1)\longmapsto(z,n+2).
$$

The position returns; the full state does not. The retreat is the inverse of the position change, but it is not the inverse of the full recorded transition.

This construction stipulates a move counter. It establishes no universal claim that elapsed time, energy, or every other physical effect behaves in the same way. Each added coordinate needs its own update rule. Restoration concerns exactly the state components covered by the inverse identities.

Likewise, receiving a transferred message redescribes participation, returning an item adds an event, and restoring a full earlier state requires a state model. Their relationships can be examined through explicit rules without collapsing them into one operation.

<a name="section-21-9"></a>

## 21.9 A Comparison Record

The distinctions can be retained in a short reference table.

| Task                     | Declared object                        | Rule or requirement                             | Restoration claim                                         |
|--------------------------|----------------------------------------|-------------------------------------------------|-----------------------------------------------------------|
| Reverse a vector         | $v\in V$, with $V$ a real vector space | $r(v)=-v$                                       | $r(r(v))=v$                                               |
| Take relational converse | $R\subseteq X\times Y$                 | Exchange argument positions and sorts           | $(R^{\smile})^{\smile}=R$                                 |
| Invert a map             | Total $f:X\to Y$                       | Construct $g:Y\to X$ satisfying both identities | $g\circ f=\mathrm{id}_{X}$ and $f\circ g=\mathrm{id}_{Y}$ |

The definition of converse receives DEF, and its double-application law receives RES by the membership argument in §21.2. [Result 21.4.2](chapter-21.md#section-21-4) receives RES under its stated total-map and carrier conditions. The projection supplies a finite counterexample to unrestricted recovery, with its complete cases available for CHK. An interpretation as an action still needs the action rules described in §21.8.

The levels also matter. Applying $g$ to an output state is an operation on that state. Assigning $f^{-1}$ to $f$ is an operation on maps. Taking converse acts on a relation. Similar restoration formulas do not erase those differences in inputs.

A useful record therefore names the object, its domain and codomain, the operation, the retained parameters, and what is restored. For an application, it also identifies the information available and the actions admitted.
