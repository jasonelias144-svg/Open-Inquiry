[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 135](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=135) · [Previous](chapter-17.md) · [Next](chapter-19.md)

# CHAPTER 18 Domains, Units, and Reference Frames

An operation applies to admitted inputs. A physical quantity has a kind and a unit of expression. A coordinate description has an origin, orientation, and scale. Each condition affects what an expression means and which conclusions its calculation supports.

These conditions become especially important when an opposition is represented by signs, reciprocals, or limiting values. A convenient formula remains useful when its domain and reference travel with it.

<a name="section-18-1"></a>

## 18.1 The Domain Belongs to the Operation

Concepts · [Domain](appendix-i.md#term-domain)

The real reciprocal function has the declaration

$$
f:\mathbb R\setminus\{0\}\to\mathbb R\setminus\{0\},
\qquad f(x)=\frac1x.
$$

Zero has the right broad numerical sort, but it is excluded from this domain. The formula assigns no value to $f(0)$. A different carrier or extended operation needs a new declaration and its own rules.

Algebraic simplification retains these admission conditions. For example,

$$
h(x)=\frac{x^2-1}{x-1}=x+1\qquad(x\ne1).
$$

The simplified expression agrees with the original function on its domain. It does not give the original quotient a value at $1$. Defining an extended function with value $2$ there is another legitimate construction, with a larger domain.

Likewise, $x(1/x)=1$ holds for every admitted nonzero real $x$. The identity carries its condition even when a summary omits the intermediate division.

<a name="section-18-2"></a>

## 18.2 Composition Checks the Intermediate Value

Let $g(x)=\log x$, the natural logarithm, on the positive real numbers. With $f(x)=1/x$ as above, the composition $g\circ f$ means first $f$, then $g$. Its domain is

$$
D_{g\circ f}=\{x\in D_f:f(x)\in D_g\}.
$$

Here it is $(0,\infty)$, and

$$
(g\circ f)(x)=\log(1/x)=-\log x.
$$

The reverse ordering has a different domain and formula:

$$
D_{f\circ g}=(0,\infty)\setminus\{1\},
\qquad
(f\circ g)(x)=\frac1{\log x}.
$$

At $x=1$, the first composition gives zero. The second is undefined because its intermediate logarithm is zero. At a negative input, the reciprocal is defined but its output cannot enter the selected real logarithm.

Correct input typing therefore does not finish the admission test. Each intermediate value must belong to the next operation’s domain.

<a name="section-18-3"></a>

## 18.3 Quantities, Numerical Values, and Dimensions

A physical quantity and its numerical value in a chosen unit are related but different records. Changing the unit changes the number used to express the same quantity.\[5\] For example,

$$
\ell=2\,\mathrm m=200\,\mathrm{cm},
\qquad \tau=3\,\mathrm s.
$$

Their ratio can be expressed as

$$
\frac{\ell}{\tau}
=\frac23\,\mathrm{m/s}
=\frac{200}{3}\,\mathrm{cm/s}.
$$

Its dimension remains length divided by time:

$$
\dim(\ell/\tau)=\mathsf L\mathsf T^{-1}.
$$

Dimensions constrain physical equations. An ordinary sum of a length and a time has no common quantity interpretation in this account. A coefficient with dimension length divided by time can convert a time interval into a comparable length.

Dimensional consistency is a necessary check, with further interpretation still required. Both $\ell=v\tau$ and $\ell=2v\tau$ match dimensions when $v$ has dimension $\mathsf L\mathsf T^{-1}$. This test alone cannot select the equation appropriate to a process.

<a name="section-18-4"></a>

## 18.4 Positive Ratios Before Logarithms

For a positive quantity $Q$, choose a positive reference quantity $Q_0$ of the same kind. Then

$$
x=\frac{Q}{Q_0}>0
$$

is dimensionless, and the real logarithmic coordinate

$$
y=\log(Q/Q_0)
$$

has a specified argument and reference. Reference ratios of this form also appear in definitions of logarithmic quantities.\[6\]

Expressing both $Q$ and the fixed $Q_0$ in another common unit leaves their ratio unchanged. Replacing the reference quantity by a different $Q_1$ changes the coordinate:

$$
\log(Q/Q_1)=\log(Q/Q_0)+\log(Q_0/Q_1).
$$

The change is an additive shift in the logarithmic chart. It is not evidence that $Q$ changed.

For a signed nonzero quantity, taking $\log(|Q|/Q_0)$ records magnitude. Its sign must be retained separately to recover the signed quantity. Taking an absolute value does not preserve all the original information.

<a name="section-18-5"></a>

## 18.5 Reciprocity and a Logarithmic Center

Concepts · [Reciprocal](appendix-i.md#term-reciprocal)

On positive dimensionless inputs, define

$$
R_1(x)=\frac1x.
$$

Applying it twice returns $x$. Its unique positive fixed point is $1$, and in the coordinate $y=\log x$ the map becomes $y\mapsto-y$. Retaining the negative real inputs would add the fixed point $-1$; the real logarithmic chart used here does not cover that part of the domain.

**[Definition 18.5.1](chapter-18.md#section-18-5).** More generally, for positive dimensionless $a,b$, put $K=ab$ and define

$$
R_K(x)=\frac{K}{x}.
$$

**[Result 18.5.2](chapter-18.md#section-18-5).** It exchanges $a$ and $b$, and

$$
R_K(R_K(x))=\frac{K}{K/x}=x.
$$

The admitted positive fixed point solves $x^2=ab$, giving $x=\sqrt{ab}$. Its logarithmic form is

$$
y\mapsto\log(ab)-y=2y_c-y,
\qquad y_c=\frac{\log a+\log b}{2}.
$$

For $a=2,b=8$, the fixed point is $4$, while the arithmetic midpoint is $5$. The logarithmic midpoint is $\log4$. These centers answer different geometric questions; a claim about a middle must retain the chosen geometry.

<a name="section-18-6"></a>

## 18.6 A Physical Reciprocal Map under Two Normalizations

**[Definition 18.6.1](chapter-18.md#section-18-6).** If $\ell$ is a positive length, $1/\ell$ has dimension inverse length. To define an inversion taking lengths to lengths, choose a positive length $\ell_c$ and set

$$
\mathcal R(\ell)=\frac{\ell_c^2}{\ell}.
$$

The physical fixed length is $\ell_c$. In the dimensionless coordinate $x=\ell/\ell_c$, its formula is $x\mapsto1/x$.

Now retain the same physical map and use $z=\ell/\ell_1$, with another positive reference length $\ell_1$. Writing $k=\ell_c/\ell_1$ gives

$$
z\mapsto\frac{k^2}{z},
$$

whose positive fixed coordinate is $k$. Its logarithmic reflection is centered at $\log k$, rather than necessarily at zero.

For $\ell_c=1\,\mathrm m$ and $\ell_1=1\,\mathrm{cm}$, we have $k=100$. The new formula is $z\mapsto10000/z$. A length of $2\,\mathrm m$ maps to $0.5\,\mathrm m$; in centimeter coordinates, $200$ maps to $50$.

The fixed physical length remains one meter, now expressed as one hundred centimeters. Substituting $z\mapsto1/z$ would instead select a different physical map, centered at one centimeter.

Thus a numerical fixed point belongs to the map together with its expression. The dimensionless identity $xx'=1$ here corresponds to the physical product $\ell\ell'=\ell_c^2$, retaining the chosen scale and its dimensions.

<a name="section-18-7"></a>

## 18.7 Origin, Orientation, and Transported Rules

Concepts · [Reference](appendix-i.md#term-reference)

For dimensionless coordinates on a mathematical line, consider

$$
x'=\alpha x+\beta,\qquad \alpha\ne0.
$$

The offset selects an origin; the sign of $\alpha$ selects orientation; its magnitude rescales numerical separations. The same fixed point can acquire a different coordinate sign without moving.

Coordinate differences transform by

$$
\Delta x'=\alpha\Delta x.
$$

For $\alpha>0$, the condition $x\geq c$ becomes $x'\geq\alpha c+\beta$. For $\alpha<0$, the corresponding inequality reverses. The predicate must be transported along with the coordinate.

**[Result 18.7.1](chapter-18.md#section-18-7).** An operation must be transported too. The old reflection $x\mapsto-x$ becomes

$$
x'\mapsto2\beta-x'.
$$

Using $x'\mapsto-x'$ instead reflects about the new coordinate origin. The two coincide only when $\beta=0$.

A coordinate sign consequently carries its reference. Approval needs a criterion, and an attribution of an effect needs its model and comparison. Neither follows from a positive or negative coordinate alone.

<a name="section-18-8"></a>

## 18.8 The Electrostatic Reference Case

Concepts · [Reference](appendix-i.md#term-reference)

Place charge $+q$ at $+a\mathbf e_x$ and charge $-q$ at $-a\mathbf e_x$, with $q,a>0$, in vacuum. Here $q$ is a charge magnitude and $a$ a length; $k_e$ denotes the vacuum Coulomb constant. Hold the sources fixed, exclude their positions from the field-point domain, and choose potential tending to zero at infinity.

Point-charge potential superposition gives\[7\]

$$
\varphi(\mathbf r)=k_e q\left(
\frac1{|\mathbf r-a\mathbf e_x|}
-\frac1{|\mathbf r+a\mathbf e_x|}\right).
$$

The electric field is $\mathbf E=-\nabla\varphi$. Along the physical axis, between the charges,

$$
\varphi(x\mathbf e_x)
=\frac{2k_e qx}{a^2-x^2},\qquad -a<x<a.
$$

Its derivative at zero is $2k_e q/a^2$. The potential vanishes throughout the perpendicular midpoint plane, so its two transverse derivatives vanish there as well. Consequently, at the midpoint,

$$
\varphi(\mathbf0)=0,
\qquad
\mathbf E(\mathbf0)=-\frac{2k_e q}{a^2}\mathbf e_x.
$$

Zero potential at this point coexists with a nonzero field. Changing the potential reference by adding a constant changes neither its gradient nor the field. The chosen zero of potential is a reference condition.

The units also match. Since $k_e$ has units $\mathrm{N\cdot m^2/C^2}$, the potential formula has units $\mathrm{N\cdot m/C}=\mathrm{J/C}=\mathrm V$. The field expression has units $\mathrm{N/C}=\mathrm{V/m}$, consistent with a spatial derivative of potential.

Reverse only the coordinate axis, using $\mathbf e'_x=-\mathbf e_x$. The positive charge now has coordinate $-a$, and the negative charge has coordinate $+a$. Their charge labels remain $+q,-q$. The same midpoint field has a positive component along $\mathbf e'_x$.

The coordinate reversal has changed neither source charge nor geometric field. It has changed their expression. The fixed-source assumption also remains; motion or equilibrium requires its corresponding dynamical account.

<a name="section-18-9"></a>

## 18.9 Limiting Values Retain Their Domain and Scale

Concepts · [Reference](appendix-i.md#term-reference)

Let dimensionless $\varepsilon\downarrow0$ through positive values. For dimensionless $c>0$, compare

$$
\varepsilon\frac c\varepsilon=c,
\qquad
\varepsilon\varepsilon^{-1/2}=\sqrt\varepsilon\to0,
\qquad
\varepsilon\varepsilon^{-2}=\frac1\varepsilon\to+\infty.
$$

In each pair, one factor tends to zero and the other grows without bound. Their products differ because the paired dependence differs. The endpoint descriptions alone do not determine a product.

The constant reciprocal product is established at every positive parameter. It does not assign an ordinary real reciprocal to zero or insert infinity as an element of the declared real carrier.

For physical scalar quantities, normalization also retains scale. If $x=Q/Q_0$, $z=P/P_0$, and $xz=1$, then

$$
QP=Q_0P_0.
$$

The raw product has the dimensions and value supplied by those reference quantities. A normalized unit value alone supplies no universal physical constant.

<a name="section-18-10"></a>

## 18.10 A Reference Record for Calculation

Concepts · [Reference](appendix-i.md#term-reference)

A usable calculation records the input and output carriers, exclusions, intermediate admission conditions, quantity kinds, units, and reference quantities. Its coordinate description also records origin and orientation. A proposed change of expression identifies the mapping and transports the predicates and operations needed for comparison.

For an exercise, compare $g\circ f$ with $f\circ g$ at $x=1$. Explain how the intermediate value determines which composition is admitted.

Next, retain $\ell_c=1\,\mathrm m$ and express its physical inversion using millimeter coordinates. Find the transformed coefficient and fixed coordinate, keeping the physical map unchanged.

Finally, reverse the axis in the two-charge example. Track the charge positions, charge labels, and field component separately. Then distinguish changing the potential’s additive reference from changing the field.

SOURCE NOTES

\[5\] NIST, Guide to the SI, [Chapter 7](chapter-7.md), especially sections 7.1, 7.10, and 7.14: quantity values, numerical values, reference ratios, and dimensions. <https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-7-rules-and-style-conventions-expressing-values>

\[6\] NIST, Guide to the SI, section 8.7: logarithmic quantities defined through ratios to stated reference quantities. <https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-8>

\[7\] OpenStax, University Physics Volume 2, sections 7.3 and 7.4: point-charge potential, superposition, reference potential, and the field-potential relation. The displayed midpoint and coordinate-reversal calculations apply those rules to the declared two-charge configuration. <https://openstax.org/books/university-physics-volume-2/pages/7-3-calculations-of-electric-potential> <https://openstax.org/books/university-physics-volume-2/pages/7-4-determining-field-from-potential>
