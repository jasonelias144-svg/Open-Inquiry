[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 544](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=544) · [Previous](chapter-74.md) · [Next](chapter-76.md)

# CHAPTER 75 Attraction, Repulsion, and Superposition

Opposite charge signs, opposed force vectors, and a vanishing field describe different relations. A configuration can satisfy one of these conditions while failing another. The Coulomb model lets us calculate the distinctions rather than infer them from the word balance.

Retain Chapter 74’s vacuum point-charge model, excluded source points, and potential reference at infinity. Source positions are prescribed for field calculations; a mechanical discussion must additionally state whether supports remain in place.

<a name="section-75-1"></a>

## 75.1 A Signed Product Specifies Attraction or Repulsion

Let $\mathbf d=\mathbf r_{1}-\mathbf r_{2}$ point from source 2 to source 1, with $r=|\mathbf d|>0$ and $\widehat{\mathbf d}=\mathbf d/r$. The force on 1 due to 2 is

$$
\mathbf F_{1\leftarrow2}
=\frac{k_eq_1q_2}{r^2}\widehat{\mathbf d},
\qquad
\mathbf F_{2\leftarrow1}=-\mathbf F_{1\leftarrow2}.
$$

For nonzero charges, $q_{1}q_{2}>0$ gives repulsion: each force points away from the other source. A negative product gives attraction: each force points toward the other source.\[45\]

| $q_{1}$  | $q_{2}$  | Product sign | Force on 1 relative to $\widehat{\mathbf d}$ |
|----------|----------|--------------|----------------------------------------------|
| Positive | Positive | Positive     | Along $\widehat{\mathbf d}$: repulsive       |
| Negative | Negative | Positive     | Along $\widehat{\mathbf d}$: repulsive       |
| Positive | Negative | Negative     | Opposite $\widehat{\mathbf d}$: attractive   |
| Negative | Positive | Negative     | Opposite $\widehat{\mathbf d}$: attractive   |

The radial scalar $F_{\parallel}=\mathbf F_{1\leftarrow2}\cdot\widehat{\mathbf d}=k_{e}q_{1}q_{2}/r^{2}$ has units of force. Its sign describes this relational direction. A Cartesian component instead satisfies $F_{x}=F_{\parallel}(\widehat{\mathbf d})_{x}$; its sign also depends on the geometry and coordinate orientation.

Thus an attractive force can have a positive $x$-component when it points toward a source lying to the right. Reversing the coordinate axis changes that component’s sign without changing attraction into repulsion. If the charge product is zero, the mutual Coulomb force vanishes, supplying a boundary case rather than either nonzero interaction type.

<a name="section-75-2"></a>

## 75.2 Superposition and Interaction Are Connected

For fixed source data, field superposition is addition of vector contributions at the same observation point. It gives

$$
\mathbf F_Q(\mathbf r)
=Q\mathbf E(\mathbf r)
=Q\sum_j\mathbf E_j(\mathbf r)
=\sum_j\mathbf F_{Q\leftarrow j}(\mathbf r).
$$

The mutual force on a source is obtained from the same rule, excluding its own singular contribution:

$$
\mathbf F_i^{\mathrm{electric}}
=q_i\sum_{j\ne i}\mathbf E_j(\mathbf r_i).
$$

Field superposition and mutual force therefore concern different calculation targets but share their governing law. They are not independent physical mechanisms. The field is linear in prescribed source charges; the pair force contains the product of source and receiving charge.\[45\]

Nor can forces acting on different bodies be substituted for field contributions at one point. Adding the two mutual forces gives the force sum for the pair. It does not calculate the force on either individual charge.

<a name="section-75-3"></a>

## 75.3 Four Different Zero Questions

The following conditions have different arguments and meanings:

| Condition                    | Criterion                                                       | What it describes                                |
|------------------------------|-----------------------------------------------------------------|--------------------------------------------------|
| Electrical neutrality        | $\sum_i q_i=0$                                                  | Aggregate source charge                          |
| Zero potential               | $\varphi(\mathbf r)=0$                                          | Scalar value at a point under a chosen reference |
| Zero field                   | $\mathbf E(\mathbf r)=\mathbf0$                                 | Vector cancellation at a point                   |
| Point-particle force balance | $\mathbf F_{i}^{\mathrm{total}}=\mathbf0$ for each relevant $i$ | Balance of all forces on each particle           |

Their units already prevent identifying their zeros as one physical observable: charge is measured in C, potential in V, field in N/C, and force in N.

A potential shift $\varphi\mapsto \varphi+C$ changes where the numerical value zero occurs while retaining $\mathbf E=-\nabla\varphi$. Neutrality does not depend on that shift. Neither does the force on a fixed probe.

For a nonzero prescribed probe $Q$, zero field at its location is equivalent to zero electric force on that probe. It does not establish zero force on the sources, account for other forces, or specify the probe’s velocity.

<a name="section-75-4"></a>

## 75.4 Compare an Opposite Pair with a Like Pair

Keep sources at $\pm a \mathbf e_{x}$, with $q,a>0$. Compare $(+q,-q)$ with $(+q,+q)$, and evaluate both at their midpoint. Let $F_{0}=k_{e} q^{2}/(4a^{2})$.

| Charges at $(+a,-a)$ | Total charge | $\varphi(0)$ | $\mathbf E(\mathbf0)$         | Mutual force on source at $+a$ |
|----------------------|--------------|--------------|-------------------------------|--------------------------------|
| $(+q,-q)$            | 0            | 0            | $-2k_e q \mathbf e_{x}/a^{2}$ | $-F_{0} \mathbf e_{x}$         |
| $(+q,+q)$            | $2q$         | $2k_e q/a$   | 0                             | $+F_{0} \mathbf e_{x}$         |

For the opposite pair, the two scalar potentials cancel at the midpoint while both fields point toward negative $x$. For the like pair, the fields there oppose and cancel while both potentials are positive.

Both pairs have nonzero mutual forces. Each requires supports to retain the prescribed separation. The force sum over the two sources vanishes in both cases, because their mutual forces are equal and opposite.

For the opposite pair, potential vanishes precisely on the plane $x=0$ under the chosen reference: equality of the two source distances is equivalent to $(x-a)^{2}=(x+a)^{2}$, hence $x=0$. This zero set is a statement about the scalar potential, not the entire field configuration.

<a name="section-75-5"></a>

## 75.5 Local Cancellation and the Wider Field

**[Result 75.5.1](chapter-75.md#section-75-5).** The opposite pair has no finite field-zero point outside its sources. Define the Coulomb vector kernel $K(\mathbf v)=\mathbf v/|\mathbf v|^{3}$ for $\mathbf v\ne\mathbf0$. It is injective: equality $K(\mathbf u)=K(\mathbf v)$ first gives $|\mathbf u|=|\mathbf v|$ from the norms, then $\mathbf u=\mathbf v$ by multiplying by the common cubed length.

For the opposite pair, zero field would require

$$
K(\mathbf r-a\mathbf e_x)
=K(\mathbf r+a\mathbf e_x).
$$

Injectivity would give $\mathbf r-a \mathbf e_{x}=\mathbf r+a \mathbf e_{x}$, contradicting $a>0$. The field can approach zero at large distances without vanishing at a finite observation point.

The like pair does have zero field at its midpoint. Since $K(-\mathbf v)=-K(\mathbf v)$, the same injectivity argument shows that its field can vanish only when $\mathbf r-a \mathbf e_{x}=-(\mathbf r+a \mathbf e_{x})$, hence $\mathbf r=\mathbf0$. This cancellation is local. On the perpendicular $y$-axis its field is

$$
\mathbf E_{++}(0,y,0)
=\frac{2k_eq\,y}{(a^2+y^2)^{3/2}}\mathbf e_y.
$$

For a positive probe displaced slightly in positive $y$, the force points farther in positive $y$. With positive inertial mass, no other probe forces, and the prescribed sources retained, the acceleration remains outward on this invariant axis. Released from rest, the probe leaves any fixed small neighborhood of the midpoint. The midpoint is therefore not a stable three-dimensional trap in this model.

A zero value and stability answer different questions. Stability requires studying allowed perturbations and the resulting motion; one exact cancellation at one point cannot supply it.

<a name="section-75-6"></a>

## 75.6 Force Balance Belongs to a Specified System

For each held point charge, the static condition includes its supporting force:

$$
\mathbf F_i^{\mathrm{total}}
=\mathbf F_i^{\mathrm{electric}}
+\mathbf F_i^{\mathrm{support}}=\mathbf0.
$$

The mutual electric force alone is nonzero for either two-source arrangement above. Removing supports therefore removes the stated balance. An isolated pair of nonzero Coulomb charges has no finite static equilibrium in this point-particle model.

Static equilibrium also requires rest in the selected inertial frame; an instantaneous force cancellation does not itself specify rest.\[21\] If an extended body and rotation are included, torque conditions must be considered as well. Those additional degrees of freedom are not represented by two fixed source coordinates.

The boundary matters: support forces are external to the two-charge subsystem but can be internal to a larger apparatus. A calculation for one boundary cannot silently serve as the complete force account for another.

Even where a static solution exists under constraints, its response to permitted disturbances needs a separate stability analysis. The support’s stiffness, damping, geometry, and possible electrical influence are additional model data.

<a name="section-75-7"></a>

## 75.7 Reversals Preserve Different Things

Reverse both charge signs while keeping source positions fixed. The field and potential sums change sign, but the mutual force product does not:

$$
(q_1,q_2)\mapsto(-q_1,-q_2):
\quad
\varphi'=-\varphi,
\quad\mathbf E'=-\mathbf E,
\quad\mathbf F'_{1\leftarrow2}=\mathbf F_{1\leftarrow2}.
$$

A fixed external probe $Q$ would experience the reversed force $Q \mathbf E'$. If its sign were reversed too, its force would instead be retained. State which charges the operation changes.

Reversing only one source charge changes $q_{1}q_{2}$ to $-q_{1}q_{2}$. It exchanges the attractive and repulsive members of this family at the same geometry. It does not preserve the mutual force of one fixed charge assignment.

Spatial reflection is another operation. For the opposite pair, let $S=\operatorname{diag}(-1,1,1)$. Its fixed-configuration fields obey

$$
\varphi(S\mathbf r)=-\varphi(\mathbf r),
\qquad
\mathbf E(S\mathbf r)=-S\mathbf E(\mathbf r).
$$

The potential is odd under this reflection. The $x$-component of $\mathbf E$ is even, while the $y$- and $z$-components are odd. Calling the field antisymmetric without its vector transformation would obscure these component relations.

Reflecting source positions alone reverses the charged arrangement; adding charge-sign reversal restores the pair data up to indexing. Renaming the source indices cannot change which sign occupies a location. These are formal transformations with specified effects, not automatic physical operations on real particles.

<a name="section-75-8"></a>

## 75.8 Opposite Electric Charge Does Not Identify an Antiparticle

An electron and a proton have equal-magnitude opposite electric charges, but the proton is not the electron’s antiparticle. The positron is. The electron and positron have the same rest mass and opposite electric charges.\[46\]

Charge data alone do not uniquely identify a species: the proton and positron both carry $+e$. The scalar operation $q\mapsto-q$ therefore does not specify a full particle–antiparticle transformation. Replacing an electron by a proton and replacing it by a positron are different changes of species. The Coulomb force between ideal point charges can depend on their charge product while leaving those species distinctions outside its description.

Electrical neutrality is likewise an additive statement about charge, not disappearance of the physical constituents. Annihilation requires a reaction description with specified outgoing particles and conservation laws. The equation $q_{1}+q_{2}=0$ supplies none of that process by itself.

The classical supported dipole is consequently a controlled field example. Atomic binding and particle reactions require their own physical models; a fixed finite separation in a drawing does not establish either one.

<a name="section-75-9"></a>

## 75.9 Force Direction Does Not Supply Current Motion

Attraction concerns the direction of mutual force relative to separation. Contraction concerns the current rate of change of that separation. If velocities are included, differentiation gives

$$
\dot r=\widehat{\mathbf d}\cdot
(\mathbf v_1-\mathbf v_2).
$$

In an instantaneous Coulomb–Newton approximation, the charges and positions at an instant determine mutual force, while the initial velocities remain additional data. An attractive pair can already be separating; a repulsive pair can already be approaching. Choosing the sign of the initial relative velocity does not change the signed charge product.

This approximation neglects retardation and radiation. It allows the four interaction/motion sign combinations without asserting that every electromagnetic situation has that description. Their subsequent trajectories require the mechanical equations and initial conditions developed next.

<a name="section-75-10"></a>

## 75.10 What Superposition Makes Available

Superposition supplies a calculation of the resulting field from the declared sources. Force follows after specifying the receiving charge and evaluation point. Neutrality, potential reference, field cancellation, per-body balance, and stability then require their own tests.

The examples show why an opposition inquiry must retain both objects and operations. Opposite charges can reinforce a field contribution; like charges can cancel a field locally; opposed mutual forces can leave both bodies individually unbalanced. These are compatible results of one specified model.

\[46\] CERN, “Antimatter,” selected electron/positron definition; and the 3 November 2016 ASACUSA account, selected particle/antiparticle mass-and-charge explanation. Used for species distinctions, not current experimental performance, production rates, cosmological claims, or a complete reaction theory. <https://home.cern/science/physics/antimatter/> <https://home.cern/cern-experiment-improves-precision-of-antiproton-mass-measurement-with-new-innovative-cooling-technique/>

Source note continuation: \[45\], selected Coulomb force and field-superposition passages in OpenStax Volume 2 §§5.3–5.4; \[21\], selected rest, force, and torque conditions in OpenStax Volume 1 §12.1. The cancellation, kernel-injectivity, perturbation, and symmetry calculations are developed explicitly here.
