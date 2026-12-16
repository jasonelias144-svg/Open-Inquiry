[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 538](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=538) · [Previous](part-viii.md) · [Next](chapter-75.md)

# CHAPTER 74 Charge, Fields, and Configuration

The first configuration consists of two opposite charges held at distinct positions. Their signed values, locations, surrounding field, and supporting constraints belong to one model. Knowing only that the charges are opposite leaves most of that model unspecified.

We begin with the electrostatic description. It provides a concrete application of the earlier requirement to retain the carrier, observation, transformation, and governing rule.

<a name="section-74-1"></a>

## 74.1 Declare the Physical Model

Use an inertial Cartesian frame in otherwise empty vacuum. Let $\varepsilon_{0}$ denote vacuum permittivity and set $k_{e}=1/(4\pi \varepsilon_{0})$. Source charges are prescribed point charges at rest, with fixed positions. We neglect additional fields and take any supports to have negligible or compensated electrical effects.

For a finite collection of distinct source positions, record the labeled configuration $C=\{(q_{i},\mathbf r_{i})\}$. The observation point $\mathbf r$ is an independent argument. The domain is

$$
\Omega=\mathbb R^3\setminus\{\mathbf r_1,\ldots,\mathbf r_N\}.
$$

Point-source singularities are excluded, rather than assigned a finite field by convention. The model does not resolve the internal structure of its sources. Additional charges, conducting boundaries, or material polarization would require an expanded description.

Comparing two static configurations is also different from describing their time-dependent transition. Motion, radiation, and the mechanical response of released sources require further modeling.

<a name="section-74-2"></a>

## 74.2 A Source, a Location, and a Probe

Concepts · [Field](appendix-i.md#term-field)

A field can be evaluated at $\mathbf r$ without placing a charge there. If a probe of charge $Q$ is placed there, its electric force in the prescribed field is

$$
\mathbf F_Q(\mathbf r)=Q\mathbf E(\mathbf r).
$$

The field depends on the source configuration; the force also depends on $Q$.\[45\] A negative probe reverses the force direction relative to a positive probe at the same point. The field itself has not changed between those calculations.

Source and probe are roles in a chosen calculation, not fundamentally different kinds of electric charge. A physical probe can alter the source arrangement or introduce additional fields. Neglecting that influence is an assumption of this prescribed-source calculation.

Retain SI units throughout:

| Quantity               | Symbol                            | Unit                  |
|------------------------|-----------------------------------|-----------------------|
| Charge                 | $q_{i}$, $Q$                      | Coulomb, C            |
| Position or separation | $\mathbf r_{i}$, $\mathbf r$, $a$ | Meter, m              |
| Electric force         | $\mathbf F$                       | Newton, N             |
| Electric field         | $\mathbf E$                       | N/C, equivalently V/m |
| Electric potential     | $\varphi$                         | Volt, V = J/C         |
| Coulomb constant       | $k_{e}$                           | N·m²/C²               |

Vector positions, vector fields, and scalar potentials have different roles even when a table records only their component values.

<a name="section-74-3"></a>

## 74.3 The Field of a Configuration

Concepts · [Field](appendix-i.md#term-field)

For each source, form the displacement from source to observation point, $\mathbf d_{i}=\mathbf r-\mathbf r_{i}$. Its length is positive on $\Omega$. Coulomb’s law and vector superposition give

$$
\mathbf E_C(\mathbf r)
=k_e\sum_{i=1}^{N}q_i
\frac{\mathbf r-\mathbf r_i}{|\mathbf r-\mathbf r_i|^3}.
$$

Each displacement has units of length, so its ratio to the cubed distance has units 1/m². Multiplication by $k_{e}q_{i}$ gives N/C. The denominator’s third power is therefore consistent with the inverse-square magnitude: the numerator still contains one length.

The signed charge and the spatial vector both matter. The contribution of a positive charge points away from that source; the contribution of a negative charge points toward it. Contributions at the observation point must be added as vectors, rather than by adding their magnitudes.\[45\]

The formula supplies the field after the positions and charges have been specified. A total charge alone cannot determine every displacement vector or contribution.

<a name="section-74-4"></a>

## 74.4 Potential and Its Gradient

Concepts · [Field](appendix-i.md#term-field) · [Potential](appendix-i.md#term-potential)

Choose electric potential zero at spatial infinity. For this free-space collection,

$$
\varphi_C(\mathbf r)
=k_e\sum_{i=1}^{N}\frac{q_i}{|\mathbf r-\mathbf r_i|}.
$$

Potential contributions add as scalars.\[45\] Their units are $k_{e} q_{i}$ divided by length, giving N·m/C = J/C.

The field is obtained by differentiating the potential with respect to the observation coordinates:

$$
\nabla_{\mathbf r}\frac1{|\mathbf r-\mathbf r_i|}
=-\frac{\mathbf r-\mathbf r_i}{|\mathbf r-\mathbf r_i|^3},
\qquad
\mathbf E_C=-\nabla\varphi_C.
$$

The derivative identity follows by differentiating the inverse square root of the squared distance. It reproduces the field formula term by term. The minus sign connects field direction with decreasing potential; it does not say that the potential and field are additive negatives of the same kind of quantity.

The gradient relation assumes the electrostatic setting used here.\[45\] It is not a complete formula for an arbitrary time-dependent electromagnetic field.

<a name="section-74-5"></a>

## 74.5 Specify the Two Sources

Let $q,a>0$ and place $+q$ at $+a \mathbf e_{x}$ and $-q$ at $-a \mathbf e_{x}$, where $\mathbf e_{x}$ is the unit vector along the $x$-axis. Their separation is $2a$. The total source charge is zero, but the two source positions remain distinct.

For $\mathbf r=(x,y,z)$, define

$$
d_+=\sqrt{(x-a)^2+y^2+z^2},
\qquad
d_-=\sqrt{(x+a)^2+y^2+z^2}.
$$

On $\Omega=\mathbb{R}^{3}\setminus\{+a \mathbf e_{x},-a \mathbf e_{x}\}$, the exact point-source potential and field are

$$
\varphi(\mathbf r)=k_eq\left(\frac1{d_+}-\frac1{d_-}\right),
$$

$$
\mathbf E(\mathbf r)=k_eq\left[
\frac{\mathbf r-a\mathbf e_x}{d_+^3}
-\frac{\mathbf r+a\mathbf e_x}{d_-^3}
\right].
$$

The apparent subtraction records the negative second charge; the operation remains addition of the two signed source contributions. These formulas use the actual finite separation. No far-field or point-dipole approximation has been introduced.

<a name="section-74-6"></a>

## 74.6 Evaluate the Configuration at Actual Points

At the origin, both distances equal $a$. The potentials cancel, while both field contributions point toward negative $x$:

$$
\varphi(\mathbf0)=0,
\qquad
\mathbf E(\mathbf0)=-\frac{2k_eq}{a^2}\mathbf e_x.
$$

The scalar potential can vanish while its spatial derivative remains nonzero. In fact, on the entire plane $x=0$,

$$
\varphi(0,y,z)=0,
\qquad
\mathbf E(0,y,z)
=-\frac{2k_eq\,a}{(a^2+y^2+z^2)^{3/2}}\mathbf e_x.
$$

The tangential components cancel; the normal components reinforce. Constancy of potential along that plane does not make its derivative normal to the plane zero.

The following dimensionless values provide further checks. Potential is divided by $k_{e}q/a$ and field by $k_{e}q/a^{2}$.

| $\mathbf r/a$ | $a\varphi/(k_{e}q)$ | $a^{2}\mathbf E/(k_{e}q)$ |
|---------------|---------------------|---------------------------|
| $(0,0,0)$     | 0                   | $(-2,0,0)$                |
| $(0,1,0)$     | 0                   | $(-1/\sqrt2,0,0)$         |
| $(2,0,0)$     | 2/3                 | $(8/9,0,0)$               |
| $(-2,0,0)$    | −2/3                | $(8/9,0,0)$               |

For instance, at $\mathbf r=2a \mathbf e_{x}$ the distances are $a$ and $3a$. The potential is proportional to $1-1/3$, while the $x$-field is proportional to $1-1/9$. Retaining scalar versus vector structure makes their different values reproducible.

<a name="section-74-7"></a>

## 74.7 Mutual Forces and Supporting Constraints

The displayed total field is undefined at the source positions. To calculate the mutual force on one source, use the field of the other source at its location.

At $+a \mathbf e_{x}$, the negative source is $2a$ away and its field points toward negative $x$. Multiplying by $+q$ gives $\mathbf F_{+}=-k_{e}q^{2}\mathbf e_{x}/(4a^{2})$. At $-a \mathbf e_{x}$, the positive source’s field points toward negative $x$, but multiplication by $-q$ reverses the force:

$$
\mathbf F_+=-\frac{k_eq^2}{4a^2}\mathbf e_x,
\qquad
\mathbf F_- =+\frac{k_eq^2}{4a^2}\mathbf e_x.
$$

Each source is attracted toward the other. Their mutual forces sum to zero, yet neither individual force vanishes.

Holding both positions fixed requires supports or another declared constraint. In the ideal static model, the supporting force on each charge balances that charge’s mutual electric force. The electrical effects of those supports were neglected or compensated in 74.1; if significant, they must enter the field calculation too.

This is a constrained static arrangement. Removing its supports supplies a different dynamical problem. A diagram showing the two sources at finite separation does not establish an unforced equilibrium or stability under perturbations.

<a name="section-74-8"></a>

## 74.8 Reference, Energy, and Boundary Conditions

The chosen Coulomb sum tends to zero as $|\mathbf r|$ tends to infinity. It describes the specified sources without added external fields or conducting boundaries. Changing such physical conditions can change the field; adding a constant to $\varphi$ cannot, because its gradient vanishes.

For a probe $Q$ and the same fixed sources, the interaction energy is $U_{Q}=Q\varphi$.\[45\] Between permitted points $A$ and $B$,

$$
\Delta U_Q=Q[\varphi(B)-\varphi(A)],
\qquad
W_{\mathrm{field},A\to B}=-\Delta U_Q.
$$

The work identity follows by integrating $Q \mathbf E=-Q\nabla\varphi$ along a path avoiding the source points. Potential differences and this interaction-energy change are unchanged by a constant potential shift.

This energy concerns the probe’s interaction with the prescribed sources. The point-source potential is not evaluated at its own singular source to assign a finite self-energy. A fuller energy account must state which objects, fields, supports, and transfers it includes.

Thus a potential reference, a spatial boundary condition, and a mechanical constraint have different jobs. Specifying one does not supply the others.

<a name="section-74-9"></a>

## 74.9 Transform the Charged Configuration Explicitly

A rigid repositioning can be described by an orthogonal matrix $R$ and translation $\mathbf b$, with $\mathbf r_{i}'=R \mathbf r_{i}+\mathbf b$. Keep each charge value attached to its source. Since $R$ preserves lengths, the formulas imply

$$
\varphi_{C'}(R\mathbf r+\mathbf b)=\varphi_C(\mathbf r),
\qquad
\mathbf E_{C'}(R\mathbf r+\mathbf b)=R\mathbf E_C(\mathbf r).
$$

This is covariance: source positions and observation points are transformed together, the potential is scalar, and the field is vector. It does not assert that a moved configuration produces the same field vector at every unchanged laboratory point.

A symmetry of one charged arrangement requires the transformed source data to reproduce that arrangement, allowing a permutation of source indices. Reflecting this dipole across $x=0$ moves each labeled charge to the other’s former location, reversing the arrangement. Exchanging the charge signs as well restores the original source data. Those are specified operations, with different consequences from simply writing an opposite sign beside a field value.

Sign exchange here is an operation on model data; a physical realization needs its own account. The geometric transformation likewise does not describe the forces, time, or apparatus needed to move actual sources.

<a name="section-74-10"></a>

## 74.10 What the Physical Configuration Establishes

We now have a complete electrostatic example: source values and positions, an observation domain, field and potential formulas, units, a reference at infinity, and constraints maintaining the sources. Its calculated outputs can be checked at individual points and related under explicit transformations.

Several comparisons remain separately typed: opposite signed charges, opposite spatial displacements, scalar cancellation, vector reinforcement, and mutually opposed forces. Their connections follow from the governing equations and geometry. The words opposite and balanced cannot supply those equations on their own.

\[45\] OpenStax, University Physics Volume 2, selected §§5.3–5.4 and 7.3–7.4: Coulomb’s law, configuration-dependent field, potential superposition and reference, and the electrostatic gradient relation. The two-source calculations and transformation checks are developed here. No complete textbook or experimental audit is claimed. <https://openstax.org/books/university-physics-volume-2/pages/5-3-coulombs-law> <https://openstax.org/books/university-physics-volume-2/pages/5-4-electric-field> <https://openstax.org/books/university-physics-volume-2/pages/7-3-calculations-of-electric-potential> <https://openstax.org/books/university-physics-volume-2/pages/7-4-determining-field-from-potential>
