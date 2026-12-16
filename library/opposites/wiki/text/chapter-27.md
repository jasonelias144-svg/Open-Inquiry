[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 193](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=193) · [Previous](chapter-26.md) · [Next](chapter-28.md)

# CHAPTER 27 Reciprocal Relations and Logarithmic Coordinates

A small positive value and a large positive value can be paired by a reciprocal rule. Their numerical separation may look uneven on an ordinary linear scale. On a logarithmic scale, the same pair can sit at equal distances on opposite sides of a center.

This change of description connects inversion with reflection. It also lets us examine what a reciprocal relation determines: a partner for each value, a fixed point, and a conserved product. Choosing coordinates can simplify these features, while a limiting process introduces further questions about rates, amplitudes, and endpoints.

<a name="section-27-1"></a>

## 27.1 The Positive Domain and the Logarithm

Concepts · [Reciprocal](appendix-i.md#term-reciprocal)

Begin with positive, dimensionless real numbers. Write log for the natural logarithm, and define

$$
L:(0,\infty)\longrightarrow\mathbb R,
\qquad L(x)=\log x,
\qquad L^{-1}(y)=e^y.
$$

The map is a strictly increasing bijection. Every admitted positive value has exactly one real logarithm, and every real logarithmic coordinate represents exactly one positive value.

The multiplication rule $\log(xz)=\log x+\log z$ makes products additive in these coordinates. Multiplication and addition still belong to their respective carriers; $L$ explicitly connects them.

Zero is outside this positive domain. Negative numbers have no real logarithm. These restrictions matter whenever a formula involving log is used. A positive physical quantity can enter through a dimensionless ratio to a specified positive reference quantity, as developed in [Chapter 18](chapter-18.md).

<a name="section-27-2"></a>

## 27.2 Reciprocal Inversion Becomes Reflection

Concepts · [Reciprocal](appendix-i.md#term-reciprocal)

Let $R_{1}(x)=1/x$ on the positive domain. Since $x(1/x)=1$,

$$
0=\log 1=\log x+\log(1/x),
\qquad
\log(1/x)=-\log x.
$$

Thus, in the coordinate $y=L(x)$, the represented transformation is

$$
(L\circ R_{1}\circ L^{-1})(y)
=\log(1/e^y)=-y.
$$

Reciprocal inversion is conjugate to reflection about zero. Applying either representation twice gives the identity. The coordinate change preserves the correspondence between fixed points: $x=1$ becomes $y=0$.

For example, 4 and 1/4 have logarithms $\log 4$ and $-\log 4$. Their equal logarithmic distances from zero correspond to equal multiplicative factors from one. Ordinary distances from one differ: $4-1=3$, while $1-1/4=3/4$.

The real-domain qualification also changes the fixed-point count. On all nonzero real numbers, $1/x$ fixes both 1 and −1. The positive restriction retains only 1. One can separately retain the sign and use $\log|x|$ on each sign component; the single positive logarithmic chart does not cover both components.

<a name="section-27-3"></a>

## 27.3 A General Reciprocal Center

Concepts · [Reciprocal](appendix-i.md#term-reciprocal)

For positive dimensionless $a$ and $b$, put $K=ab$. The reciprocal map of [Definition 18.5.1](chapter-18.md#section-18-5) is

$$
R_K(x)=\frac Kx,
\qquad
R_K(R_K(x))=x.
$$

**[Result 27.3.1](chapter-27.md#section-27-3).** This map exchanges $a$ and $b$. Its positive fixed point satisfies $x^{2}=K$ and is therefore $m=\sqrt{K}=\sqrt{ab}$. If the domain is enlarged to all nonzero reals, $-\sqrt{K}$ is a second fixed point.

In logarithmic coordinates,

$$
(L\circ R_K\circ L^{-1})(y)=\log K-y=2c-y,
\qquad
c=\frac{\log a+\log b}{2}=\log m.
$$

The logarithmic map is reflection about $c$. For $K=16$, it exchanges 2 and 8 and fixes 4. The center is determined once the map is specified. The displayed number representing that center depends on the coordinate.

Only the product $ab$ determines $R_{K}$. Many choices of $a$ and $b$ specify the same transformation: the pairs $(2,8)$, $(1,16)$, and $(4,4)$ all give $K=16$. A selected pair can identify the rule without being the only pair governed by it.

<a name="section-27-4"></a>

## 27.4 Which Distance Defines the Middle?

Two metrics on the positive reals make the geometric distinction precise:

$$
d_{\mathrm{lin}}(x,z)=|x-z|,
\qquad
d_{\log}(x,z)=|\log x-\log z|.
$$

The logarithmic distance is a metric because $L$ is injective and absolute value satisfies the metric laws. In particular, its triangle inequality is the ordinary triangle inequality applied to three logarithms.

**[Result 27.4.1](chapter-27.md#section-27-4).** A metric midpoint $m$ of $a$ and $b$ must satisfy $d(a,m)=d(m,b)=d(a,b)/2$. For $d_{\mathrm{lin}}$, the unique midpoint is $(a+b)/2$. For $d_{\log}$, the unique midpoint is $\sqrt{ab}$, obtained by averaging the endpoint logarithms and applying the exponential.

For endpoints 2 and 8:

| Geometry             | Midpoint | Distance from 2 to midpoint | Distance from midpoint to 8 |
|----------------------|----------|-----------------------------|-----------------------------|
| Ordinary distance    | 5        | 3                           | 3                           |
| Logarithmic distance | 4        | $\log 2$                    | $\log 2$                    |

Reciprocal $R_{16}$ preserves $d_{\log}$ because reflection preserves absolute differences. It does not preserve ordinary distance: the pair $(2,4)$, separated by 2, becomes $(8,4)$, separated by 4.

A coordinate change alone does not move a geometrically defined midpoint. If a metric is transported with the coordinates, the same point remains its midpoint. Taking ordinary absolute differences afresh in each coordinate selects different metrics. Likewise, averaging coordinates before and after a nonlinear change can select different original values. The additional geometric rule determines what “middle” means.

<a name="section-27-5"></a>

## 27.5 Interpolation by Differences and by Ratios

The two midpoint rules extend to two interpolations, for $0\leq t\leq1$:

$$
\begin{aligned}
A_t&=(1-t)a+tb,\\
G_t&=\exp((1-t)\log a+t\log b)=a^{1-t}b^t.
\end{aligned}
$$

Both move from $a$ to $b$ and stay between the endpoints. The first assigns equal increments of $t$ to equal ordinary differences. The second assigns them to equal logarithmic differences, hence equal ratios: $G_{t+h}/G_t=(b/a)^h$ whenever both parameters are admitted.

**[Result 27.5.1](chapter-27.md#section-27-5).** At $t=1/2$, they give the arithmetic and geometric means. Their difference is

$$
\frac{a+b}{2}-\sqrt{ab}
=\frac{(\sqrt a-\sqrt b)^2}{2}\geq0.
$$

Equality holds exactly when $a=b$. The inequality compares numerical values under the stated positive-real assumptions; it supplies no ranking of the two midpoint rules for every purpose.

Writing $x=me^u$, with $m=\sqrt{K}$, gives $R_{K}(x)=me^{-u}$. Reciprocal partners lie equally far from $m$ in the multiplicative coordinate $u=\log(x/m)$. Every nonfixed value has one partner on the other side of $m$. Within any selected feasible subset, that partner and the interpolated values still need to belong to the subset before they can be treated as feasible states.

<a name="section-27-6"></a>

## 27.6 Reference Quantities and Normalization

**[Definition 27.6.1](chapter-27.md#section-27-6).** For a positive physical quantity $Q$ of a specified kind, a same-kind reciprocal map can be defined using a fixed positive quantity $Q_{c}$ of that kind:

$$
\mathcal R(Q)=\frac{Q_c^2}{Q}.
$$

The numerator has the squared unit required to return the same quantity kind. The fixed physical quantity is $Q_{c}$. Numerical inversion of $Q$’s reading without this scale information would not specify that same map.

Choose a positive reference $Q_0$ and write $x=Q/Q_0$ and $\rho=Q_c/Q_0$. The dimensionless coordinate rule becomes $x\mapsto\rho^2/x$, with logarithmic center $\log\rho$. Selecting $Q_0=Q_c$ makes $\rho=1$ and gives $x\mapsto 1/x$.

Changing the reference to $Q'_0=cQ_{0}$, for dimensionless $c>0$, gives $x'=x/c$ and $\rho'=\rho/c$. The transported rule is

$$
x'\longmapsto\frac{\rho^2/c^2}{x'},
\qquad
y'=\log x'=y-\log c.
$$

Its center moves by the same coordinate shift. For $Q_c=1$ meter, the physical map sends 2 meters to 0.5 meter. Readings relative to 1 centimeter give $200\mapsto50$ under $x\mapsto10000/x$, fixing 100. Resetting that rule to $x\mapsto1/x$ would select a different physical center.

Re-expressing the same fixed $Q$ and $Q_{0}$ in another unit leaves their ratio unchanged. Choosing a different reference quantity changes the ratio. Neither operation establishes that the physical center is an arbitrary quantity once the original map is fixed.

Here one has a precise distinction between a structural fixed point and an adopted normalization. The map supplies the fixed point; choosing its value as the reference represents it by one. The symbol one can therefore record both an algebraic role and a coordinate choice, whose connection has been specified.

<a name="section-27-7"></a>

## 27.7 Composing Reciprocal Reflections

The family of reciprocal maps also illustrates the composition principles of the preceding chapters. For positive coefficients $K$ and $J$,

$$
(R_K\circ R_J)(x)=\frac KJx,
\qquad
(L\circ R_K\circ R_J\circ L^{-1})(y)
=y+\log(K/J).
$$

Two reciprocal reflections compose to a positive scaling. In logarithmic coordinates, two reflections compose to a translation. Reversing their order gives the inverse scaling $J/K$.

For $R_{16}$ and $R_{4}$, one order sends $x$ to $4x$; the other sends it to $x/4$. The composite $4x$ is not an involution, although each contributing reciprocal map is.

**[Result 27.7.1](chapter-27.md#section-27-7).** For this positive family the two reciprocal maps commute exactly when $K=J$, when their composite is the identity.

More generally, every positive scaling $x\mapsto sx$ can be written $R_{s}\circ R_{1}$. Logarithms turn it into $y\mapsto y+\log s$. This explicit correspondence connects the multiplicative and additive transformation families without identifying their input values or operations.

<a name="section-27-8"></a>

## 27.8 A Constant Product and Its Remaining Variation

Consider positive ordered pairs $(x,z)$. In logarithmic coordinates $u=\log x$ and $v=\log z$, introduce

$$
s=\frac{u+v}{2},
\qquad
d=\frac{u-v}{2},
\qquad
x=e^{s+d},\quad z=e^{s-d},\quad xz=e^{2s}.
$$

The product determines $s$ and leaves $d$ free. On the product level $xz=K$, $s=\log\sqrt{K}$ is constant. Exchanging the contributors sends $d$ to $-d$ and fixes the equal pair $(\sqrt{K},\sqrt{K})$.

Compensated scaling $(x,z)\mapsto(cx,z/c)$, with $c>0$, leaves $s$ unchanged and sends $d$ to $d+\log c$. It connects any two positive ordered pairs having the same product: to reach $(x',z')$, choose $c=x'/x$ and use $xz=x'z'$. The product levels are exactly the orbits of this scaling action.

This gives a complete invariant for that particular action. It is not a complete description of an individual configuration. The pairs $(2,8)$ and $(1,16)$ share product 16 while retaining different contributors and ratios. If interpreted as rectangle side lengths in one unit, they share area and differ in shape.

Nothing in the product constraint selects the equal pair as the state actually reached. A dynamics or optimization problem could privilege it under additional assumptions. The reciprocal fixed point alone supplies no attraction or stability theorem.

<a name="section-27-9"></a>

## 27.9 Endpoint Approaches Do Not Determine a Product

Now let a dimensionless $\varepsilon$ approach zero through positive values. The following families all have a first factor tending to zero and a second tending to positive infinity:

| First factor  | Second factor          | Product             | Product limit |
|---------------|------------------------|---------------------|---------------|
| $\varepsilon$ | $c/\varepsilon$, $c>0$ | $c$                 | $c$           |
| $\varepsilon$ | $\varepsilon^{-1/2}$   | $\varepsilon^{1/2}$ | 0             |
| $\varepsilon$ | $\varepsilon^{-2}$     | $\varepsilon^{-1}$  | $+\infty$     |

The first row includes every positive constant $c$. Therefore even knowing that a finite positive product exists does not determine its value. Knowledge of the separate endpoint approaches does not establish existence of a product limit at all.

For the constant-product family $(\varepsilon,K/\varepsilon)$, the coordinates of the preceding section have $s=\log\sqrt{K}$ and $d=\log\varepsilon-(\log K)/2$. As $\varepsilon$ decreases, $d$ tends to $-\infty$ while $s$ stays fixed. The factors approach opposite extremes along a specified product level. Their increasingly large difference in logarithmic coordinates coexists with the finite conserved product.

The family supplies the dependence between the factors. Replacing that family by its two endpoint labels discards the dependence that selected $K$.

<a name="section-27-10"></a>

## 27.10 Canceling Rates and Retaining Amplitudes

The asymptotic result of [Chapter 20](chapter-20.md) makes this dependence more general. Suppose $a$ and $b$ are positive near $\varepsilon=0$ and

$$
a(\varepsilon)\sim A\varepsilon^\alpha,
\qquad
b(\varepsilon)\sim B\varepsilon^{-\beta},
\qquad A,B,\alpha,\beta>0.
$$

Here $\sim$ means that the ratio to the stated leading expression tends to one. For a fixed real $r$, taking logarithms gives

$$
\log(a^r b)
=(r\alpha-\beta)\log\varepsilon
+r\log A+\log B+o(1).
$$

Because $\log\varepsilon$ tends to $-\infty$, a finite positive limit occurs exactly when $r=\beta/\alpha$. That limit is $A^{\beta/\alpha}B$. If $r\alpha-\beta>0$ the product tends to zero; if $r\alpha-\beta<0$ it grows without bound.

Cancellation of the divergent logarithmic term retains the amplitude term. Changing $A$ or $B$ can change the limit while leaving the exponents unchanged. Dividing by the retained amplitude can normalize the limit to one; this calculation does not establish parameter-independent universality of the raw value.

The convergence assumptions also do work. Take $a=\varepsilon$ and $b=(2+\sin(\log(1/\varepsilon)))/\varepsilon$. Both endpoint approaches still hold, and the product stays between 1 and 3. It has no limit: along $\varepsilon_n=\exp(-\pi/2-2\pi n)$ its value is 3, while along $\varepsilon'_n=\exp(-3\pi/2-2\pi n)$ its value is 1. The second factor has an oscillating amplitude, so the hypothesis $b\sim B\varepsilon^{-1}$ for a fixed $B$ is absent.

Bounded products, convergent products, exact invariants, normalized limits, and universal values are thus distinct claims with distinct requirements.

<a name="section-27-11"></a>

## 27.11 Extending a Map and Extending an Arithmetic

One can adjoin endpoints to the positive half-line and extend $R_{K}$ by declaring $R_{K}(0)=+\infty$ and $R_{K}(+\infty)=0$. The extended map remains an involution. Its endpoint exchange specifies a pairing rule.

That construction does not specify multiplication at the pair $(0,+\infty)$. In the usual topology of the extended half-line, no continuous extension of ordinary positive multiplication can assign a single value at that pair: the paths $(\varepsilon,c/\varepsilon)$ approach it with every positive product $c$. Their limits would have to agree if such a continuous extension existed.

A literal algebraic proposal can choose other requirements, but must declare its carrier, operations, and laws. In any ring, distributivity gives

$$
0\Omega=(0+0)\Omega=0\Omega+0\Omega,
$$

and additive cancellation yields $0\Omega=0$. An added equation $0\Omega=1$ cannot coexist with those assumptions and distinct zero and one.

This conditional obstruction identifies laws that a proposed alternative would have to reconsider. A separately typed interaction may use different laws. A specified number system with a positive nonzero infinitesimal $\eta$ and reciprocal $H$ can have $\eta H=1$, with $\eta$ distinct from zero. Each construction needs its own definition and consequences.

A finite reciprocal product, an endpoint-swapping involution, and a literal endpoint interaction each offer a precise research direction. An argument establishing one should retain the extra assumptions needed to connect it to another.

<a name="section-27-12"></a>

## 27.12 What the Reciprocal Construction Contributes

Reciprocity gives a reversible pairing once its domain and coefficient are fixed. Logarithmic coordinates display that pairing as reflection. The positive fixed point becomes the unique midpoint in the corresponding logarithmic metric, while normalization can represent it by one.

At the level of pairs, conserved product and changing ratio become independent coordinates. At a limiting boundary, their separation shows how a finite value can persist while its contributors approach opposite extremes. The rate calculation identifies when such persistence occurs and which amplitude survives.

These results provide constructions against which broader proposals about opposites can be compared. They do not supply a physical generation process, a preferred outcome, or a stability condition without a model containing those features.
