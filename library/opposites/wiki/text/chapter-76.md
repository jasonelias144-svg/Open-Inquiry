[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 550](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=550) · [Previous](chapter-75.md) · [Next](chapter-77.md)

# CHAPTER 76 Newtonian Motion, Momentum, and Conservation

A vanishing force sum makes a precise statement about momentum change. It leaves further questions open: whether the system is moving, whether its parts move relative to one another, whether it rotates, and whether energy is being transferred. Newtonian mechanics supplies separate equations for these questions.

The starting point is a declared system, an inertial frame, a force model, and initial data. Opposed influences become physically informative when we identify their recipients, locations, durations, and contributions to a particular balance.

<a name="section-76-1"></a>

## 76.1 A Material System and Its Equations

Concepts · [Force](appendix-i.md#term-force)

Choose a fixed set of $N$ material particles with constant positive masses $m_{i}$. No particles enter or leave this set. In an inertial Cartesian frame, let $\mathbf r_{i}$ be position, $\mathbf v_{i}$ velocity, and $\mathbf p_{i}=m_{i}\mathbf v_{i}$ mechanical momentum. Write $\mathbf F_{i\leftarrow j}$ for the force on $i$ from $j$, and $\mathbf F_{i}^{\mathrm{ext}}$ for the sum of forces on $i$ from outside the set. Then

$$
\dot{\mathbf r}_i=\mathbf v_i,
\qquad
\dot{\mathbf p}_i=m_i\dot{\mathbf v}_i
=\mathbf F_i^{\mathrm{ext}}
+\sum_{j\ne i}\mathbf F_{i\leftarrow j}.
$$

The velocity and momentum formulas define quantities; Newton’s equation supplies the dynamical law.\[47\] Positions and velocities at an initial time are additional data. The force law alone does not select one trajectory from all its possible initial states.

For one free particle with zero force, the equation gives $\mathbf v(t)=\mathbf v_{0}$ and $\mathbf r(t)=\mathbf r_{0}+\mathbf v_{0}t$. Its velocity can be nonzero. Force determines the change of momentum; continuing uniform motion requires no continuing resultant force.

The system choice determines which interactions count as external. A support acts externally on the supported body when the support is excluded. Including the support makes their mutual interaction internal, while interactions with whatever anchors the support still need accounting. Changing the description’s vocabulary does not itself change the included material.

<a name="section-76-2"></a>

## 76.2 Internal Exchange and Total Momentum

Concepts · [Force](appendix-i.md#term-force)

**[Definition 76.2.1](chapter-76.md#section-76-2).** Define total mechanical momentum $\mathbf P=\sum_i \mathbf p_i$. Summing the particle equations and grouping each internal pair gives

$$
\dot{\mathbf P}
=\sum_i\mathbf F_i^{\mathrm{ext}}
+\sum_{i<j}
\left(\mathbf F_{i\leftarrow j}+\mathbf F_{j\leftarrow i}\right).
$$

**[Result 76.2.2](chapter-76.md#section-76-2).** Now assume the instantaneous Newtonian pair rule $\mathbf F_{i\leftarrow j}=-\mathbf F_{j\leftarrow i}$. Each parenthesis vanishes, leaving $d\mathbf P/dt=\mathbf F_{\mathrm{net}}^{\mathrm{ext}}$. Consequently, a vanishing external resultant throughout an interval makes $\mathbf P$ constant throughout that interval.\[47\]

The forces within a pair act on different particles. They remain in the separate particle equations and can change both momenta. Their cancellation occurs in the derivative of the combined momentum. External forces can also sum to zero; external does not mean necessarily unbalanced.

The pair rule is an explicit model assumption. In the instantaneous Coulomb–Newton approximation used below, it holds. Electromagnetic radiation carries momentum, so an account that includes radiation cannot infer conservation of particle momentum alone by omitting the field’s contribution.\[49\]

<a name="section-76-3"></a>

## 76.3 What the Conserved Total Leaves Free

For $M=\sum_i m_i$ and center of mass $\mathbf R=(\sum_i m_i \mathbf r_i)/M$, differentiation gives

$$
\mathbf P=M\dot{\mathbf R},
\qquad
M\ddot{\mathbf R}=\mathbf F_{\mathrm{net}}^{\mathrm{ext}}.
$$

Thus zero external resultant preserves center-of-mass velocity. It does not freeze the configuration.

For example, two equal masses $m$ with velocities $+v\mathbf e_{x}$ and $-v\mathbf e_{x}$ have $\mathbf P=\mathbf0$ while their total kinetic energy is $mv^{2}>0$ for $v\ne0$. Their center of mass is at rest even though both constituents move. An internal interaction can change their equal and opposite momenta while retaining the zero total.

This also explains why total momentum alone cannot reconstruct the individual motions. The summation discards information about their distribution. Conservation constrains subsequent states without specifying every degree of freedom.

<a name="section-76-4"></a>

## 76.4 Impulse Retains Direction and Duration

Integrating the total momentum equation gives the external impulse:

$$
\mathbf I_{\mathrm{ext}}
=\int_{t_0}^{t_1}\mathbf F_{\mathrm{net}}^{\mathrm{ext}}(t)\,dt
=\mathbf P(t_1)-\mathbf P(t_0).
$$

Impulse has units N·s=kg·m/s.\[47\] A force magnitude without its direction and time history does not determine this vector integral. Zero impulse over an entire interval also allows nonzero intermediate momentum changes that later reverse.

Take a 2 kg particle initially moving at 3 m/s along $+x$. Apply a constant resultant 6 N along $+x$ for 0.5 s. Its acceleration is 3 m/s²; the impulse is 3 N·s. Momentum increases from 6 to 9 kg·m/s, and velocity increases to 4.5 m/s.

During the interval its displacement is $3(0.5)+(1/2)3(0.5)^{2}=1.875$ m along $+x$. The work is $6(1.875)=11.25$ J. Independently, its kinetic energy increases from 9 J to 20.25 J, also a change of 11.25 J. Impulse and work give consistent accounts through different integrals: force over time and force along displacement.

<a name="section-76-5"></a>

## 76.5 Torque Needs Position as Well as Force

**[Definition 76.5.1](chapter-76.md#section-76-5).** About a fixed inertial origin $O$, define angular momentum and torque by

$$
\mathbf L_O=\sum_i\mathbf r_i\times\mathbf p_i,
\qquad
\boldsymbol\tau_O=\sum_i\mathbf r_i\times\mathbf F_i.
$$

Here $\mathbf r_{i}$ is measured from $O$ and $\mathbf F_{i}$ is the total force on particle $i$. Differentiation gives $d\mathbf L_{O}/dt=\boldsymbol\tau_{O}$, because each term $\mathbf v_{i}\times m_{i} \mathbf v_{i}$ vanishes.\[47\]

Equal and opposite internal forces need a further geometric condition to cancel their moments. A pair contributes

$$
\mathbf r_i\times\mathbf F_{i\leftarrow j}
+\mathbf r_j\times\mathbf F_{j\leftarrow i}
=(\mathbf r_i-\mathbf r_j)\times\mathbf F_{i\leftarrow j}.
$$

**[Result 76.5.2](chapter-76.md#section-76-5).** For central forces, whose line is along $\mathbf r_{i} - \mathbf r_{j}$, this is zero. Under this central-pair model, $d\mathbf L_O/dt=\boldsymbol\tau_O^{\mathrm{ext}}$. A vanishing external torque then preserves angular momentum about $O$. Equal and opposite vectors alone establish linear-momentum cancellation; centrality additionally establishes the pair’s moment cancellation in this particle model.

<a name="section-76-6"></a>

## 76.6 A Force Couple: Cancellation and a Retained Moment

Choose one rigid body as the system and exclude the actuators applying two external forces. At a specified instant, measured relative to its center of mass $C$, set

$$
\mathbf r_+=a\mathbf e_y,\quad
\mathbf F_+=F\mathbf e_x,
\qquad
\mathbf r_-=-a\mathbf e_y,\quad
\mathbf F_-=-F\mathbf e_x,
\qquad a,F>0.
$$

Assume these are the only external loads. With $\mathbf e_{y}\times \mathbf e_{x}=-\mathbf e_{z}$, their contributions are:

| Applied loads         | Resultant force   | Torque about $C$    |
|-----------------------|-------------------|---------------------|
| $\mathbf F_{+}$ alone | $F\mathbf e_{x}$  | $-aF\mathbf e_{z}$  |
| $\mathbf F_{-}$ alone | $-F\mathbf e_{x}$ | $-aF\mathbf e_{z}$  |
| Both together         | 0                 | $-2aF\mathbf e_{z}$ |

This is a force couple. Its resultant vanishes while its moment does not. The center of mass continues with constant velocity, while the body’s angular momentum changes. The specified positions and force directions describe the stated instant; their subsequent values depend on the body’s motion and actuator arrangement.

The two applied forces are not an internal central action–reaction pair. Each actuator receives its own reaction, outside the chosen body. Including the actuators would require their momentum and torque accounts too.

**[Result 76.6.1](chapter-76.md#section-76-6).** For a shift of origin by $\mathbf b$, the moment changes according to $\boldsymbol\tau_{\mathrm{new}} = \boldsymbol\tau_{\mathrm{old}}-\mathbf b\times \mathbf F_{\mathrm{net}}$. Therefore the couple’s moment is origin independent. Opposite forces applied at the same point give zero moment; more generally, opposite forces with a common line of action do so. Their perpendicular separation supplies the retained couple.

The generative capability can now be stated exactly: with this two-force repertoire and no additional actuator, produce zero resultant force together with nonzero moment. Neither force alone meets that joint target; their configured combination does. Each force alone already produces a moment. The added capability lies in satisfying both conditions together, through ordinary mechanics.

<!-- FIGURE_INSERT_BEGIN 47 -->

<a name="figure-47"></a>

### Figure 47. Opposed forces can preserve a net moment

<img src="../images/plate-47.svg" alt="Figure 47. Opposed forces can preserve a net moment. The full reading and scope follow this plate.">

Two external forces act on one rigid body at distinct locations relative to its center $C$: $$ \mathbf r_+=a\mathbf e_y,\quad \mathbf F_+=F\mathbf e_x,\qquad \mathbf r_-=-a\mathbf e_y,\quad \mathbf F_-=-F\mathbf e_x,\qquad a,F>0. $$

**Reading the figure.** The two force vectors cancel as a resultant, but their moments add. Zero net force preserves center-of-mass momentum; it does not force angular momentum about $C$ to remain unchanged. The separation of the two lines of action is essential.

**Scope.** Instantaneous planar force couple in [Chapter 76](chapter-76.md), with the applied forces treated as external to the chosen body. The diagram does not specify the subsequent motion, actuator geometry, or constraints.

\[Drawing: see [Figure 47](chapter-76.md#figure-47) in the PDF.\]

<!-- FIGURE_INSERT_END 47 -->

<a name="section-76-7"></a>

## 76.7 Kinetic, Potential, and Transferred Energy

For the particles, $K=\sum_i m_i|\mathbf v_i|^2/2$. Taking the scalar product of each equation of motion with its velocity gives

$$
\dot K=\sum_i\mathbf F_i\cdot\mathbf v_i.
$$

Even if two internal forces sum to zero, their powers generally do not: $\mathbf F_{1\leftarrow2}\cdot \mathbf v_{1}+\mathbf F_{2\leftarrow1}\cdot \mathbf v_{2}=\mathbf F_{1\leftarrow2}\cdot(\mathbf v_{1}-\mathbf v_{2})$. The separate application-point velocities matter.

Suppose selected forces are conservative and represented by a time-independent potential $U(\mathbf r_{1},\ldots,\mathbf r_{N})$, with $\mathbf F_{i}^{\mathrm{cons}}=-\nabla_{i}U$. Put all remaining forces in $\mathbf F_{i}^{\mathrm{other}}$. Then the chain rule gives

$$
\frac{d}{dt}(K+U)
=\sum_i\mathbf F_i^{\mathrm{other}}\cdot\mathbf v_i.
$$

Mechanical energy $K+U$ is constant when this remaining power vanishes.\[47\] A conservative external interaction may be included in $U$; its work must then not be counted again on the right. An explicitly time-dependent potential adds $\partial U/\partial t$ to this balance.

The dimensions keep the accounts distinct:

| Quantity                               | SI unit   |
|----------------------------------------|-----------|
| Linear momentum                        | kg·m/s    |
| Force                                  | N=kg·m/s² |
| Impulse                                | N·s       |
| Angular momentum                       | kg·m²/s   |
| Torque                                 | N·m       |
| Work, kinetic energy, potential energy | J=N·m     |
| Power                                  | W=J/s     |

Torque and energy have matching physical dimensions but different mathematical roles: torque is a moment vector, while work is a scalar accumulated through displacement. Dissipation can reduce mechanical energy while increasing thermal energy. A complete energy account includes those changes and transfers across the system boundary.

<a name="section-76-8"></a>

## 76.8 A Couple Can Transfer Energy

For rigid-body motion, the velocity at a load point is $\mathbf v_{\pm} = \mathbf V_{C}+\boldsymbol\omega\times \mathbf r_{\pm}$. Substitution into the two force powers gives

$$
\mathcal P
=\mathbf F_+\cdot\mathbf v_+
+\mathbf F_-\cdot\mathbf v_-
=\mathbf F_{\mathrm{net}}\cdot\mathbf V_C
+\boldsymbol\tau_C\cdot\boldsymbol\omega
=-2aF\omega_z.
$$

The translational term vanishes, but rotational power need not. For $\omega_{z}<0$ the couple supplies positive power; for $\omega_{z}>0$ it removes mechanical energy. At an instant of complete rest, the power is zero even though the torque and angular-momentum derivative are nonzero. Subsequent rotation can permit positive work.

Thus the zero force resultant leaves both a moment and an energy-transfer channel available. The power identity follows directly from the velocities and lever arms; summing the force vectors alone omits these data.

<a name="section-76-9"></a>

## 76.9 The Charge Pair’s Energy Account

Release the two charges from their supports and use an explicitly limited Coulomb–Newton model: positive constant inertial masses, instantaneous central forces, no external forces, and no radiation or retardation. For separation $r=|\mathbf r_{1}-\mathbf r_{2}|>0$, put $\kappa=k_{e} q_{1}q_{2}$. Their interaction potential is $U=\kappa/r$, with zero reference at infinite separation.\[45\]

Since $\dot{r} = \widehat{\mathbf d}\cdot(\mathbf v_{1}-\mathbf v_{2})$, their combined force power is

$$
\dot K=\frac{\kappa}{r^2}\dot r,
\qquad
\dot U=-\frac{\kappa}{r^2}\dot r,
\qquad
\frac{d}{dt}(K+U)=0.
$$

Total momentum is conserved, yet kinetic energy can change as the interaction potential changes. For opposite charges, $\kappa<0$. Contraction then increases $K$ and makes $U$ more negative; outward motion does the reverse. For like charges, $\kappa>0$, expansion converts decreasing positive $U$ into increasing $K$. The initial velocities still determine whether separation initially increases or decreases.

Negative potential energy is meaningful relative to the chosen reference; it does not assign a negative inertial mass. Adding a constant to $U$ changes neither force nor its energy differences. The formulas exclude the collision point $r=0$ and assign no finite point-charge self-energy.

If supports hold both charges at rest instead, their forces remain part of the particle equations. Ideal fixed application points have zero mechanical power despite nonzero support forces. Moving or releasing the supports changes the mechanical problem and may change its energy transfers.

<a name="section-76-10"></a>

## 76.10 Steady Flow with Continuing Expenditure

A spatial region through which matter passes is a different system choice from the fixed particle set. Its momentum balance includes momentum carried through its boundary. A time-independent inventory can coexist with continuing transport.

Take the channel case: an incompressible Newtonian liquid with constant density and dynamic viscosity $\mu>0$ between stationary plates $y=\pm h$. Use a steady, fully developed velocity $\mathbf u=(U(y),0,0)$, no streamwise gravity, and pressure gradient $\partial p/\partial x=-G_{p}$ with $G_{p}>0$. The streamwise momentum equation and no-slip conditions give

$$
0=G_p+\mu U''(y),
\qquad
U(\pm h)=0,
\qquad
U(y)=\frac{G_p}{2\mu}(h^2-y^2).
$$

The pressure and viscous force densities balance while the interior moves.\[48\] Both the time derivative and advective acceleration vanish for this particular profile. Steadiness alone would not make material acceleration vanish in an arbitrary flow.

For developed length $L$ and unit spanwise width, let $J=\int_{-h}^{h}U\,dy=2G_{p}h^{3}/(3\mu)$, the volume flux per width, with units m²/s. Multiplying the reduced momentum equation by $U$ and integrating gives, using $U=0$ at the walls,

$$
G_pJ
=-\mu\int_{-h}^{h}UU''\,dy
=\mu\int_{-h}^{h}(U')^2\,dy
=\frac{2G_p^2h^3}{3\mu}>0.
$$

For an ideal spanwise-uniform segment of width $W$, $Q=WJ$ and $\Delta p=G_{p}L$. The supplied pressure power is $\Delta p\,Q=LW\mu\int(U')^{2}\,dy$, in watts. A wide finite channel approximates this result when side-wall effects are negligible. The positive dissipation transfers mechanical energy into thermal energy.\[48\]

The inlet and outlet velocity profiles are identical, so their momentum and kinetic-energy fluxes cancel in the net balance. Pressure forces balance wall forces, but pressure work remains positive; the stationary walls supply zero boundary power. Constant kinetic-energy inventory therefore does not mean zero expenditure.

These statements concern the declared developed solution in a suitable laminar regime. They do not establish stability under every disturbance or a universal minimum for all fluid motions.

<a name="section-76-11"></a>

## 76.11 Conservation as a Relation Across Time

Force addition constructs a resultant at an instant. A conservation claim connects the value of a specified quantity across time through a dynamical balance. The addition can enter the proof of conservation, but the two claims answer different questions.

The worked cases locate several independent conditions. Zero total momentum permits internal motion. Zero resultant force preserves center-of-mass velocity. Zero resultant force with nonzero torque permits changing angular momentum. Zero remaining mechanical power preserves $K+U$, while steady flow can retain its kinetic-energy inventory through continuing power input and dissipation.

Complete static equilibrium of a rigid body additionally requires rest and the appropriate force and torque balances.\[21\] Stability asks whether nearby allowed states remain near under specified dynamics. Neither rest at one instant nor vanishing force and torque sums supplies that perturbation analysis.

The equations describe different properties of the retained whole. Internal exchanges can preserve a total while altering its distribution; a force sum can vanish while its spatial moment persists; a maintained flow can balance momentum while spending mechanical energy. Each conclusion depends on its own operation, boundary, and balance law.

Source notes

\[47\] OpenStax, University Physics Volume 1, selected §§5.3, 8.3, 9.1–9.3, 10.6, and 11.2: Newton’s law, momentum, impulse, internal/external force accounting, mechanical energy, torque, and angular momentum. The numerical example, explicit internal-pair calculations, force-couple capability, and power identities are developed here. <https://openstax.org/books/university-physics-volume-1/pages/5-3-newtons-second-law> <https://openstax.org/books/university-physics-volume-1/pages/8-3-conservation-of-energy> <https://openstax.org/books/university-physics-volume-1/pages/9-1-linear-momentum> <https://openstax.org/books/university-physics-volume-1/pages/9-2-impulse-and-collisions> <https://openstax.org/books/university-physics-volume-1/pages/9-3-conservation-of-linear-momentum> <https://openstax.org/books/university-physics-volume-1/pages/10-6-torque> <https://openstax.org/books/university-physics-volume-1/pages/11-2-angular-momentum>

\[48\] David Tong, Fluid Mechanics, viscous-flow notes, selected governing equation, §3.1.2 energy balance, and §§3.2.1 and 3.2.3 no-slip and plane Poiseuille flow. The fixed-profile power identity is derived explicitly above. <https://davidtong.org/pdfs/teaching/fluid-mechanics/fluids2.pdf>

\[49\] OpenStax, University Physics Volume 2, §16.4, “Momentum and Radiation Pressure,” selected explanation that electromagnetic waves carry momentum. Used to delimit the particle-only Coulomb–Newton account, without a full radiative momentum derivation. <https://openstax.org/books/university-physics-volume-2/pages/16-4-momentum-and-radiation-pressure>
