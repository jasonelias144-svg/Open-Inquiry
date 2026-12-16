[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 173](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=173) · [Previous](chapter-23.md) · [Next](chapter-25.md)

# CHAPTER 24 Symmetry and Fixed Points

A configuration can remain unchanged under a transformation even though its parts exchange positions. A state can be fixed by a geometric operation while moving under a dynamical rule. A geometric center can also be unstable.

These possibilities require different questions. Which transformation acts? What structure must it preserve? What counts as the state? Which evolution governs it, and which perturbations are being compared? Symmetry and fixed-point claims become useful when these conditions remain attached.

<a name="section-24-1"></a>

## 24.1 Symmetry of a Declared Structure

Concepts · [Invariant](appendix-i.md#term-invariant) · [Symmetry](appendix-i.md#term-symmetry)

**[Definition 24.1.1](chapter-24.md#section-24-1).** Let $X$ be a nonempty space with specified structure. A symmetry is a bijection $\sigma:X\to X$ preserving the features included in that structure.

For a binary relation $B$, preservation requires

$$
B(x,y)\quad\Longleftrightarrow\quad B(\sigma(x),\sigma(y)).
$$

For a metric $d$, it requires $d(\sigma(x),\sigma(y))=d(x,y)$. A fixed label, an operation, or a valuation imposes its own additional preservation condition. What counts as symmetry therefore depends on what has been included.

**[Definition 24.1.2](chapter-24.md#section-24-1).** A specified nonempty family $G$ of such transformations acts on states by sending $x$ to $\sigma(x)$ for $\sigma\in G$. An individual state is fixed by $\sigma$ when $\sigma(x)=x$. It is fixed by the whole family when every transformation in the family fixes it:

$$
\operatorname{Fix}(G)
=
\bigcap_{\sigma\in G}\operatorname{Fix}(\sigma).
$$

The family and its action must be stated. [Chapter 25](chapter-25.md) develops the additional laws governing group actions and their orbits.

A pole exchange may preserve an unordered pair of designations while exchanging the designations individually. If the model instead requires each name to remain fixed, that is a different symmetry test.

<a name="section-24-2"></a>

## 24.2 A Fixed State and an Invariant Set

Concepts · [Invariant](appendix-i.md#term-invariant) · [Symmetry](appendix-i.md#term-symmetry)

**[Definition 24.2.1](chapter-24.md#section-24-2).** For a subset $A\subseteq X$, setwise invariance means

$$
\sigma[A]=A.
$$

It does not require $\sigma(a)=a$ for every $a\in A$. That stronger condition is pointwise fixation.

The distinction concerns the object being treated as an input. Under the induced action on subsets, $A$ is a fixed object when its image equals $A$. Under the action on individual points, some or all members of $A$ may move.

Likewise, an identity map fixes every state, while a nonidentity transformation may fix selected states. One fixed point does not make the acting map an identity. A preserved observable also need not identify a fixed point when several states share its value.

<a name="section-24-3"></a>

## 24.3 Geometric Symmetry and a Center Outside the Object

Concepts · [Invariant](appendix-i.md#term-invariant) · [Symmetry](appendix-i.md#term-symmetry)

Consider the unit circle

$$
A=\{(u,v)\in\mathbb R^2:u^2+v^2=1\}
$$

and the half-turn $\sigma(u,v)=(-u,-v)$. This transformation preserves Euclidean distance and carries $A$ onto itself. Every point of the circle moves to its diametrically opposed point.

The only fixed point of $\sigma$ in the ambient plane is the origin, which does not belong to $A$. The circle has a geometric center even though that center is not one of its points.

The center, the invariant object, the fixed point of the ambient transformation, and the identity operation are therefore distinct objects or roles. Their relationship is established here by the chosen Euclidean construction.

Adding structure can change the symmetry claim. If a marked point at $(1,0)$ must remain fixed, the half-turn no longer preserves that marked configuration. The unmarked circle remains invariant. Symmetry of a simpler representation need not extend to a richer one.

<a name="section-24-4"></a>

## 24.4 Palindromic Patterns and Preserved Measures

On EX03’s $H=\{0,1\}^{6}$, line reversal $R$ fixes the palindromic word $(1,0,1,1,0,1)$. It changes the word $(1,0,0,0,0,0)$. Thus a fixed pattern does not make $R$ the identity on $H$.

Give $H$ the Hamming distance

$$
d_H(x,y)=\sum_{i=1}^{6}|x_i-y_i|.
$$

Reversal preserves this distance because it permutes the summands. Bit complementation $C$ also preserves it, since

$$
|(1-x_i)-(1-y_i)|=|x_i-y_i|.
$$

Both are symmetries of this metric structure. Only one of them has fixed binary words.

Now add the score $v(x)=\sum_i x_i$. Reversal preserves $v$, while complementation sends it to $6-v(x)$. The all-zero and all-one words have equal structural standing under the distance-preserving exchange but different scores under this criterion.

Equal valuation follows when valuation invariance is included or proved. It does not follow merely from symmetry of an unvalued structure.

<a name="section-24-5"></a>

## 24.5 A Reciprocal Fixed Value and Its Geometry

For positive dimensionless $a,b$, the map $R_K(x)=K/x$ with $K=ab$ fixes $q=\sqrt{ab}$. In logarithmic coordinates its rule is

$$
\log R_K(x)-c
=
-(\log x-c),
\qquad
c=\frac{\log a+\log b}{2}.
$$

Thus $c$ is the center of reflection in the logarithmic coordinate. For $a=2,b=8$, the fixed point is 4, while the arithmetic midpoint of 2 and 8 is 5.

The map preserves the logarithmic distance $d_{\log}(x,y)=|\log x-\log y|$, because reflection negates the difference. It generally fails to preserve ordinary distance on the positive real line.

For example, $16/x$ sends 2 and 4 to 8 and 4. Their ordinary distance changes from 2 to 4. The fixed point remains 4, but the geometric symmetry claim requires its chosen metric.

A fixed point is not by itself a claim about physical balance or a preferred normalization. Its role follows from the transformation and the geometry being used.

<a name="section-24-6"></a>

## 24.6 Equilibrium Requires an Evolution

**[Definition 24.6.1](chapter-24.md#section-24-6).** An equilibrium is fixed by the system’s specified evolution. For a discrete update $F:X\to X$, its condition is $F(p)=p$. For a continuous flow $\Phi_{t}$, it is

$$
\Phi_t(p)=p\qquad\text{for every }t\ge0.
$$

For a flow generated by an autonomous differential equation $\dot{x}=V(x)$, the corresponding equilibrium condition is $V(p)=0$. The zero vector field value differs from an identity state map: it specifies zero rate of change.

**[Definition 24.6.2](chapter-24.md#section-24-6).** A symmetry of the dynamics must respect evolution, rather than only a static picture. For a transformation $\sigma$, the flow condition is

$$
\sigma\circ\Phi_t=\Phi_t\circ\sigma
\qquad(t\ge0).
$$

Transforming an initial state and then evolving must agree with evolving and then transforming.

A state fixed by $\sigma$ need not be an equilibrium, because $\sigma$ may differ from every evolution map. A point returning after one chosen time interval need not be fixed for every time either. Periodic return and continuous-time equilibrium remain separate conditions.

<a name="section-24-7"></a>

## 24.7 Stability Needs a Distance and Perturbations

Concepts · [Attraction](appendix-i.md#term-attraction) · [Stability](appendix-i.md#term-stability)

**[Definition 24.7.1](chapter-24.md#section-24-7).** Fix a metric $d$ and a forward evolution. An equilibrium $p$ is Lyapunov stable when every requested tolerance $\varepsilon>0$ admits an initial tolerance $\delta>0$ such that

$$
d(x,p)<\delta
\quad\Longrightarrow\quad
d(\Phi_t(x),p)<\varepsilon
\quad\text{for every }t\ge0.
$$

The same $\delta$ must control every admitted initial state within it and every subsequent time. Stability is stronger than saying that trajectories are bounded.

**[Definition 24.7.2](chapter-24.md#section-24-7).** Attraction adds convergence: some neighborhood of $p$ consists of initial states whose trajectories approach $p$. Asymptotic stability requires both stability and local attraction.

Three explicit complex-plane flows illustrate the distinction. Each commutes with rotations and has the origin as an equilibrium.

| Evolution                     | Solution from $z_{0}$ | Behavior of the origin |
|-------------------------------|-----------------------|------------------------|
| $\dot z=-z$                   | $e^{-t}z_0$           | Stable and attracting  |
| $\dot{z}=z$                   | $e^{t}z_{0}$          | Unstable               |
| $\dot z=i\omega z,\ \omega>0$ | $e^{i\omega t}z_0$    | Stable, not attracting |

The first shrinks every distance to zero. The second amplifies every nonzero initial distance until it exceeds a fixed tolerance. The third preserves distance to the origin, so sufficiently small perturbations remain small without decaying.

The same geometric center and rotational symmetry coexist with all three behaviors. The evolution determines which stability claim holds.

<a name="section-24-8"></a>

## 24.8 A Rotation-Symmetric Oscillator

Consider EX07 as a dimensionless mathematical model:

$$
\dot z=[\mu-g|z|^2+i\omega]z,
\qquad
\mu,g,\omega>0.
$$

For $r=|z|>0$, write $z=r e^{i\theta}$. Substitution and separation of real and imaginary parts give

$$
\dot r=\mu r-gr^3,
\qquad
\dot\theta=\omega.
$$

At $z=0$, use the original equation; a polar phase is not defined there.

The vector field respects rotations $z\mapsto e^{i\varphi}z$: rotation preserves $|z|$, so applying the field after rotation gives the rotated field. Solutions are therefore carried into solutions by the same fixed rotation.

Reflection illustrates an additional boundary. The circle’s geometry is preserved by $z\mapsto\bar{z}$, but reflection changes the sign of the rotational term when the vector field is conjugated. At fixed $\omega>0$, this reflection is not a symmetry of the forward dynamics.

A geometric symmetry of an orbit’s shape therefore need not preserve its direction of traversal.

<a name="section-24-9"></a>

## 24.9 An Unstable Center and a Stable Moving Orbit

The origin is an equilibrium. The positive stationary radius is

$$
r_*=\sqrt{\mu/g}.
$$

For $0<r<r_*$, the radial derivative is positive; for $r>r_*$, it is negative. The approach can be made explicit. Setting $u=r^2$ gives $\dot u=2\mu u-2gu^2$, whose solution for $r_0>0$ is

$$
r(t)^2
=
\frac{\mu/g}
{1+\left(\frac{\mu}{g r_0^2}-1\right)e^{-2\mu t}}.
$$

Substitution verifies the initial value and the differential equation. The denominator stays positive for $t\geq0$, and the expression tends to $\mu/g$. Radii approach $r_{*}$ monotonically from either side.

Consequently, the origin is unstable: however small a positive starting radius is chosen, it eventually exceeds $r_{*}/2$. Its trajectory can remain bounded while still failing the stability condition at the origin.

Now consider the circle $\Gamma=\{z:|z|=r_{*}\}$. On it,

$$
z(t)=r_*e^{i(\theta_0+\omega t)},
\qquad
P=\frac{2\pi}{\omega}.
$$

Every point moves, and the trajectory has period $P$. None of its points is a continuous-time equilibrium, since $\dot z=i\omega z\ne0$ there.

The distance from $z$ to $\Gamma$ is $||z|-r_{*}|$. This distance never increases along a positive-radius trajectory and tends to zero. For any $\varepsilon>0$, choose $\delta=\min(\varepsilon,r_{*}/2)$; this keeps nearby initial radii positive and every later distance below $\varepsilon$. Thus $\Gamma$ is stable and attracting as a set. This is an orbital statement about nearness to the whole periodic orbit.

The geometric center 0, the equilibrium 0, the positive stationary radius $r_{*}$, and the invariant circle $\Gamma$ have different roles. Their relationships are consequences of this particular model.

<a name="section-24-10"></a>

## 24.10 The Phase That a Radius Description Loses

The radius-only description is exactly closed: its derivative depends on $r$ alone. In that reduced state carrier, $r_{*}$ is an equilibrium. In the full complex plane, the corresponding states continue moving around $\Gamma$.

A phase perturbation $\Delta$ persists because both phases advance at rate $\omega$. For two states on $\Gamma$ with that phase difference, their equal-time distance is

$$
2r_*|\sin(\Delta/2)|.
$$

Except for equivalent phases, this does not tend to zero. Radius recovery therefore does not recover a former phase offset.

The stability claim must identify its comparison: distance to the orbit as a set, distance between trajectories at the same time, or error relative to a chosen phase reference. These are different questions. The radius projection answers the first while discarding the phase information required for the others.

<a name="section-24-11"></a>

## 24.11 A Record of the Different Claims

| Claim              | Required specification                                     | Example                                         |
|--------------------|------------------------------------------------------------|-------------------------------------------------|
| Fixed point        | A transformation and its input carrier                     | A palindromic word fixed by $R$                 |
| Identity operation | A map fixing every admitted input                          | $\mathrm{id}_{H}$                               |
| Invariant set      | The set and the action on its members                      | A circle preserved by a half-turn               |
| Geometric center   | The geometry defining the center                           | The origin of the Euclidean circle              |
| Equilibrium        | The actual update or flow                                  | $z=0$ in EX07                                   |
| Stability          | Evolution, distance, allowed perturbations, and time range | Stability of $\Gamma$ by distance to the circle |
| Attraction         | The target and initial conditions converging toward it     | Every positive radius approaches $r_{*}$        |

The preservation and stability results here are conditional mathematical claims supported by their stated equations. An application must additionally establish which represented states, transformations, measurements, and dynamics fit its subject.
