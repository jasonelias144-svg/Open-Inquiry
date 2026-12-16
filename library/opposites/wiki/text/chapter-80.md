[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 581](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=581) · [Previous](chapter-79.md) · [Next](chapter-81.md)

# CHAPTER 80 Viscosity, Boundaries, and Dissipation

Water can maintain a steady pattern while continuously carrying matter and converting mechanical energy into heat. The channel developed in the previous chapter makes those processes calculable. It also provides a precise minimum principle: preserve the throughput and boundary conditions, then compare the dissipation of admissible profiles.

The conditions belong to the result. Changing the boundary law, allowing the throughput to disappear, or replacing a fixed pressure gradient with a fixed flux changes the problem being solved.

<a name="section-80-1"></a>

## 80.1 Viscosity Responds to Deformation

Retain constant density $\rho>0$ and dynamic viscosity $\mu>0$. For the incompressible Newtonian model, write

$$
\boldsymbol\sigma=-p\mathbf I+\boldsymbol\tau,
\qquad
\boldsymbol\tau=2\mu\mathsf D,
\qquad
\mathsf D=\frac{\nabla\mathbf u+(\nabla\mathbf u)^T}{2}.
$$

Here $\boldsymbol\sigma$ is total stress, $\boldsymbol\tau$ is viscous stress, and the symmetric tensor $\mathsf D$ is the rate of strain. Stress has units Pa; $\mathsf D$ has units s⁻¹. The constitutive law relates viscous stress to deformation rate.\[48\]

For a direct comparison, rigid rotation about the $z$ axis has $\mathbf u=(-\Omega y,\Omega x,0)$, with constant angular speed $\Omega$. Its velocity gradient is nonzero but antisymmetric, so $\mathsf D=0$. This ideal motion has no bulk viscous dissipation despite spatially varying velocity. How such rotation is established, or maintained against a differently moving boundary, is an additional problem.

Consequently, the general local dissipation cannot be identified with $\mu$ times the squared full velocity gradient. The symmetric part matters. Nor is viscosity a local force proportional to $-\mathbf u$: in the present model its force density is $\mu\nabla^{2}\mathbf u$, which redistributes momentum according to spatial variation.

<a name="section-80-2"></a>

## 80.2 Boundary Conditions Select Different Problems

Let $\mathbf n$ be the outward unit normal of the fluid domain and $\mathbf u_{B}$ the velocity of an impermeable wall. No penetration requires $(\mathbf u-\mathbf u_{B})\cdot \mathbf n=0$. Adding no slip fixes the tangential relative velocity as well, giving $\mathbf u=\mathbf u_{B}$. Zero fluid velocity follows only when that wall is stationary.\[48\]

For comparison, an ideal free-slip condition at a fixed impermeable boundary specifies zero tangential traction. With $\mathbf t$ any unit tangent, its conditions are $\mathbf u\cdot \mathbf n=0$ and $\mathbf t\cdot\boldsymbol\sigma \mathbf n=0$. Normal pressure traction can remain nonzero.

| Boundary choice                      | Prescribed condition                                                                                      | What can remain nonzero                   |
|--------------------------------------|-----------------------------------------------------------------------------------------------------------|-------------------------------------------|
| Stationary impermeable no-slip wall  | $\mathbf u=\mathbf0$                                                                                      | Tangential traction and velocity gradient |
| Moving impermeable no-slip wall      | $\mathbf u=\mathbf u_{B}$                                                                                 | Fluid velocity and boundary power         |
| Fixed impermeable free-slip boundary | $\mathbf u\cdot \mathbf n=0$; $\mathbf t\cdot\boldsymbol\sigma \mathbf n=0$ for every tangent $\mathbf t$ | Tangential velocity and normal traction   |

A free surface is a moving interface. Without phase transfer its defining function $F(x,t)=0$ satisfies $\partial_{t}F+\mathbf u\cdot\nabla F=0$. Normal velocity need not vanish in the laboratory frame. Its dynamic conditions account for the adjacent fluid’s traction and, when relevant, surface tension. A shear-free approximation needs negligible applied tangential traction; “free surface” alone does not prescribe zero total stress.\[65\]

The boundary distinction can be tested without solving a new complex flow. In the channel ansatz $\mathbf u=(U(y),0,0)$, ideal free slip at both fixed plates would require $U'(-h)=U'(h)=0$. Integrating the steady equation $\mu U''=-G_{p}$ across the gap gives $\mu[U'(h)-U'(-h)]=-2hG_p$. For $G_{p}\ne0$ the two free-slip requirements contradict this equation. The previous steady pressure-driven parabola cannot simply be relabeled as a solution with two shear-free walls. A changed forcing, time dependence, or another momentum-transfer mechanism would be needed.

<a name="section-80-3"></a>

## 80.3 From the Velocity Profile to Throughput

Return to stationary no-slip plates $y=\pm h$, $h>0$. The ideal channel is spanwise uniform; multiplying by a finite width $W$ neglects side-wall effects. In a developed length $L$, let $G_{p}=-\partial_{x}p>0$ and $\Delta p=G_{p}L$. Gravity has no streamwise component. The established solution is

$$
U(y)=\frac{G_p}{2\mu}(h^2-y^2),
\qquad U_0=\frac{G_ph^2}{2\mu}.
$$

Integrating it gives the volume flux per unit spanwise width:

$$
J=\int_{-h}^{h}U(y)\,dy
=\frac{G_p}{2\mu}\left[h^2y-\frac{y^3}{3}\right]_{-h}^{h}
=\frac{2G_ph^3}{3\mu}.
$$

Thus $Q=WJ$ is total volume flow rate, and the mean speed is $\bar{U}=J/(2h)=2U_{0}/3$. $J$ has units m²/s and $Q$ has units m³/s. Mass flow rate is $\rho Q$; it is a different quantity.

**[Definition 80.3.1](chapter-80.md#section-80-3).** Writing $Q=C\Delta p$ defines the hydraulic conductance of this ideal segment:

$$
C=\frac{2Wh^3}{3\mu L},
\qquad
R=\frac{1}{C}=\frac{3\mu L}{2Wh^3},
\qquad
\Delta p=RQ.
$$

$C$ has units m³/(Pa·s), and $R$ has units Pa·s/m³. The analogy with a linear electrical resistor is an exact correspondence between these input-output formulas. It does not identify pressure with voltage as a physical quantity or include the energy cost of constructing the channel.

<a name="section-80-4"></a>

## 80.4 Shear Stress and Wall Force Have Different Signs to Track

Differentiating the profile gives $U'=-G_{p}y/\mu$. The shear component is therefore $\tau_{xy}=\mu U'=-G_{p}y$. It vanishes at the center and has opposite signs at the two walls.

The traction acting on the fluid is $\boldsymbol\sigma \mathbf n$. At the upper wall $\mathbf n=+\mathbf e_{y}$, so its streamwise component is $\tau_{xy}(h)=-G_{p}h$. At the lower wall $\mathbf n=-\mathbf e_{y}$, it is $-\tau_{xy}(-h)=-G_{p}h$. Both wall forces oppose the positive flow, although the corresponding shear components have opposite signs.

Each plate contributes force $-G_p h L W$ in the streamwise direction. Together they balance the inlet-to-outlet pressure force $\Delta p(2hW)=2G_p h L W$. Forces exerted by the fluid on the plates have the opposite signs by action and reaction.

Locally, the viscous force density is $\partial_y\tau_{xy}=-G_{p}$. This balances the pressure-force density $+G_{p}$ throughout the channel. Zero net force density accompanies nonzero layer velocity.

Reflection $y\mapsto-y$ leaves $U$ unchanged, reverses $U'$ and $\tau_{xy}$, and leaves $\partial_y\tau_{xy}$ unchanged. The same spatial operation has different parity on the velocity, stress, and force density. At the center velocity is maximal and shear is zero; at either wall velocity is zero and shear magnitude is maximal.

<a name="section-80-5"></a>

## 80.5 The Local and Integrated Dissipation

Concepts · [Dissipation](appendix-i.md#term-dissipation)

**[Definition 80.5.1](chapter-80.md#section-80-5).** For the declared constitutive law, define the mechanical-energy dissipation density by

$$
\varphi=\boldsymbol\tau:\nabla\mathbf u
=2\mu\mathsf D:\mathsf D\geq0,
\qquad
\mathsf D:\mathsf D=\sum_{i,j}D_{ij}^{\,2}.
$$

**[Result 80.5.2](chapter-80.md#section-80-5).** This has units W/m³. Positivity follows from $\mu>0$ and the sum of squares. Zero dissipation requires zero strain, which permits rigid rotation as well as translation.\[63\]

For this channel the only nonzero strain components are $D_{xy} = D_{yx}=U'/2$. Substitution yields $\varphi=\mu(U')^{2}=G_{p}^{2}y^{2}/\mu$. Dissipation density is zero at the center and largest beside the walls, where the fluid velocity itself is zero. A speed alone does not determine the local energy conversion.

Define dissipation per unit streamwise length and spanwise width:

$$
\mathcal D[U]=\int_{-h}^{h}\varphi\,dy
=\mu\int_{-h}^{h}(U')^2\,dy
=\frac{2G_p^2h^3}{3\mu}
=G_pJ.
$$

The units of $\mathcal D[U]$ are W/m². It is power divided by both a streamwise length and a spanwise width. Multiplying by $LW$ restores total dissipated power. For a nonzero drive this channel has positive integrated dissipation, even though $\varphi$ vanishes on its center plane.

<!-- FIGURE_INSERT_BEGIN 50 -->

<a name="figure-50"></a>

### Figure 50. One reflection, three different responses

<img src="../images/plate-50.svg" alt="Figure 50. One reflection, three different responses. The full reading and scope follow this plate.">

In fully developed pressure-driven flow between stationary plates, let $\xi=y/h\in[-1,1]$. Normalize velocity, shear stress, and local dissipation by their positive reference magnitudes: $$ \frac{U}{U_0}=1-\xi^2,\qquad \frac{\tau_{xy}}{G_ph}=-\xi,\qquad \frac{\varphi}{G_p^2h^2/\mu}=\xi^2. $$

**Reading the figure.** At the center, speed is maximal, but shear and local dissipation vanish. At either wall, fluid speed vanishes, yet the magnitudes of shear and dissipation are maximal. The shear *component* changes sign across the midplane; the tractions exerted by both stationary walls on the fluid oppose the streamwise flow.

**Scope.** Exact profiles under the chapter’s incompressible Newtonian, constant-viscosity, no-slip, fully developed plane-channel assumptions. The plots do not describe an entrance region or moving walls.

\[Drawing: see [Figure 50](chapter-80.md#figure-50) in the PDF.\]

<!-- FIGURE_INSERT_END 50 -->

<a name="section-80-6"></a>

## 80.6 Account for the Supplied Energy

Concepts · [Dissipation](appendix-i.md#term-dissipation)

The mechanical budget follows directly from momentum balance. Set $k=\rho|\mathbf u|^{2}/2$, the kinetic energy per volume, and $K=\int_{V}k\,dV$ in a fixed control volume. Taking the scalar product of momentum balance with $\mathbf u$ and integrating by parts gives

$$
\frac{dK}{dt}
=-\int_{\partial V}k\,\mathbf u\cdot\mathbf n\,dA
+\int_{\partial V}\mathbf u\cdot(\boldsymbol\sigma\mathbf n)\,dA
+\int_V\mathbf u\cdot\mathbf f_b\,dV
-\int_V\varphi\,dV.
$$

The terms describe kinetic energy carried out, stress power supplied at the boundary, body-force power, and conversion from mechanical to internal energy. The identity uses constant density, incompressibility, and the stress law. In particular, $\mathbf u\cdot(\nabla\cdot\boldsymbol\sigma)=\nabla\cdot(\boldsymbol\sigma \mathbf u)-\boldsymbol\sigma:\nabla \mathbf u$; pressure contributes no local strain work because $\nabla\cdot \mathbf u=0$.\[48\]

For the developed channel, $K$ is constant. The inlet and outlet have matching profiles, so their kinetic-energy fluxes cancel. Transverse gravity does no work on the streamwise motion. Stationary no-slip walls have $\mathbf u=\mathbf0$, hence zero wall power despite nonzero traction. At the end sections viscous traction does no work on this velocity; the remaining stress power is the pressure contribution $\Delta pQ$.

Consequently,

$$
P_{\mathrm{diss}}=LW\mathcal D[U]
=LWG_pJ
=\Delta p\,Q
=RQ^2.
$$

Opposed forces can maintain motion while the pressure source continuously supplies power. The walls exchange momentum without doing mechanical work at their stationary contact points; viscous deformation converts mechanical energy throughout the fluid.

Total energy is conserved when internal energy and thermal transport are included. A constant-viscosity calculation treats thermal feedback as negligible or controlled; it does not prove that temperature stays constant in an insulated apparatus indefinitely. The equality above is a steady mechanical budget, not a complete heat-transfer model.

<a name="section-80-7"></a>

## 80.7 A Numerical Continuation of the Same Example

Retain the assigned values $h=10^{-3}$ m, $\mu=10^{-3}$ Pa·s, $G_{p}=1$ Pa/m, and $\rho=1000$ kg/m³. Choose a developed length $L=1$ m and a representative spanwise width $W=0.1$ m, continuing to neglect side-wall effects.

The derived values are $J=(2/3)\times10^{-6}$ m²/s, $Q=(2/3)\times10^{-7}$ m³/s, and $\bar{U}=(1/3)\times10^{-3}$ m/s. The wall-shear magnitude is $G_{p}h=10^{-3}$ Pa. Each plate exerts streamwise force $-10^{-4}$ N; the pressure difference $\Delta p=1$ Pa supplies $+2\times10^{-4}$ N across the section.

The dissipation is $\mathcal D[U]=(2/3)\times10^{-6}$ W/m², giving total power $P_{\mathrm{diss}}=(2/3)\times10^{-7}$ W, exactly equal to $\Delta pQ$. These are consequences of assigned model inputs. A finite device with entrance and side-wall effects would require its corresponding corrections.

<a name="section-80-8"></a>

## 80.8 Prove a Minimum While Preserving the Task

Now hold $h$, $\mu$, and a prescribed nonzero $J$ fixed. Allow real profiles $w(y)$ that are absolutely continuous, have square-integrable derivatives, vanish at $\pm h$, and satisfy $\int w\,dy=J$. Smooth profiles are included. Local backflow is permitted in this comparison class; excluding it would impose an additional constraint.

These profiles are kinematically admissible comparisons. They need not each satisfy the same pressure-driven momentum equation. Select $G_{p}=3\mu J/(2h^{3})$, so the parabola $U$ carries the prescribed flux. Write $w=U+\eta$. Then

$$
\eta(-h)=\eta(h)=0,
\qquad
\int_{-h}^{h}\eta\,dy=0.
$$

Expanding the cost gives

$$
\mathcal D[U+\eta]-\mathcal D[U]
=2\mu\int_{-h}^{h}U'\eta'\,dy
+\mu\int_{-h}^{h}(\eta')^2\,dy.
$$

Integration by parts removes the cross term:

$$
\int_{-h}^{h}U'\eta'\,dy
=[U'\eta]_{-h}^{h}-\int_{-h}^{h}U''\eta\,dy
=\frac{G_p}{\mu}\int_{-h}^{h}\eta\,dy=0.
$$

The endpoint conditions eliminate the boundary term. The fixed-flux condition eliminates the remaining integral. Therefore

$$
\boxed{\mathcal D[w]-\mathcal D[U]
=\mu\int_{-h}^{h}(\eta')^2\,dy\geq0.}
$$

Equality requires $\eta'=0$ almost everywhere. Absolute continuity makes $\eta$ constant, and its zero endpoint values force that constant to vanish. The parabola is the unique minimizer in this class.

**[Result 80.8.1](chapter-80.md#section-80-8).** The minimum value is $\mathcal D_{\min}=3\mu J^{2}/(2h^{3})$. The result is global within the declared one-dimensional class: the exact identity covers every admissible variation, not merely small perturbations. Finite examples can illustrate the result, but the integration-by-parts argument proves it.

Remove the throughput requirement and $w=0$ minimizes dissipation among wall-zero profiles. That candidate stops the transport. Preserving the task is what gives the nonzero optimum its meaning.

<a name="section-80-9"></a>

## 80.9 The Exact Orthogonality Behind the Minimum

On wall-zero profiles define the gradient inner product

$$
\langle f,g\rangle_{\mathcal D}
=\mu\int_{-h}^{h}f'g'\,dy.
$$

It is positive definite: zero squared norm requires a constant function, and the endpoint conditions make that constant zero. The fixed-flux candidates form an affine set; their zero-flux variations form a linear subspace. The proof establishes $\langle U,\eta\rangle_{\mathcal D}=0$ for every such variation. Its cost identity is precisely the Pythagorean identity in this inner product.

This is a mathematical connection between fluid mechanics and orthogonal projection. The cost selects the inner product. There is no need to declare pressure and viscosity perpendicular vectors, or every opposition an orthogonality.

For an explicit family, let $\xi=y/h$ and normalize speed by $U_{0}$. Set

$$
W_c(\xi)=(1-\xi^2)\left[1+c\left(\xi^2-\frac15\right)\right],
\qquad -1\leq\xi\leq1.
$$

The wall values remain zero and $\int W_{c}\,d\xi=4/3$ for every real $c$. Polynomial integration gives

$$
\frac{\mathcal D[U_0W_c(y/h)]}{\mathcal D[U]}
=1+\frac{48}{175}c^2.
$$

| $c$  | Relative dissipation    | Flux relative to the parabola |
|------|-------------------------|-------------------------------|
| $-1$ | $223/175 \approx1.2743$ | 1                             |
| 0    | 1                       | 1                             |
| $+1$ | $223/175 \approx1.2743$ | 1                             |

The opposite profile changes have equal additional cost. These are admissible comparison fields, not three solutions of the same forced equation. The family illustrates how a sign-changing variation can have a sign-independent quadratic cost.

<a name="section-80-10"></a>

## 80.10 Fixed Drive Selects a Different Variational Statement

Hold $G_{p}$ fixed and allow flux to vary. The appropriate functional for wall-zero comparisons is

$$
\mathcal F[w]=\frac{\mu}{2}\int_{-h}^{h}(w')^2\,dy
-G_p\int_{-h}^{h}w\,dy.
$$

It includes the imposed driving term and has units W/m². For any endpoint-zero $\eta$, integration by parts now gives $\mu\int U'\eta'\,dy=G_{p}\int\eta\,dy$. Hence

$$
\mathcal F[U+\eta]-\mathcal F[U]
=\frac{\mu}{2}\int_{-h}^{h}(\eta')^2\,dy\geq0.
$$

**[Result 80.10.1](chapter-80.md#section-80-10).** Here flux preservation is unnecessary because the driving term cancels the linear variation. $U$ uniquely minimizes $\mathcal F$. Dissipation alone over that free-flux class would again choose $w=0$; that comparison profile fails the nonzero forced momentum equation. A trial field’s admissibility for a variational problem does not make it an actual steady solution.

The physical comparisons also depend on the controlled quantity:

| Change, with other stated parameters fixed | Holding $G_{p}$ fixed              | Holding $J$ fixed                      |
|--------------------------------------------|------------------------------------|----------------------------------------|
| Double $h$, keep $\mu$ fixed               | $J$ and $\mathcal D$ multiply by 8 | $G_{p}$ and $\mathcal D$ divide by 8   |
| Double $\mu$, keep $h$ fixed               | $J$ and $\mathcal D$ divide by 2   | $G_{p}$ and $\mathcal D$ multiply by 2 |

In this table $\mathcal D$ is power per streamwise length and width. The same statements apply to total power if $L$ and $W$ remain fixed. Lower dissipation at fixed drive can accompany less transport; lower dissipation at fixed throughput describes a reduced cost for maintaining the same delivery.

A wider theorem states that homogeneous steady Stokes flow minimizes bulk viscous dissipation among incompressible fields with the same prescribed boundary velocities. Those hypotheses are specific.\[63\] Pressure or mixed velocity-and-traction boundary data require the appropriate variational formulation.\[64\] Neither statement makes arbitrary Navier–Stokes histories universal minimizers. The channel proof above stands on its own declared geometry and comparison class.

<a name="section-80-11"></a>

## 80.11 Reverse the Flow Without Reversing the Heat

Concepts · [Dissipation](appendix-i.md#term-dissipation)

Allow signed $G_{p}$. In the unchanged geometry, the transformation $G_{p}\mapsto-G_{p}$ gives $U\mapsto-U, J\mapsto-J$, and $\tau_{xy}\mapsto-\tau_{xy}$. The pressure drop and volume flow both reverse sign. Their product remains nonnegative:

$$
(-\Delta p)(-Q)=\Delta p\,Q,
\qquad
\varphi[-\mathbf u]=\varphi[\mathbf u],
\qquad
\mathcal D[-U]=\mathcal D[U].
$$

Thus reversal is odd on transport and shear, but even on dissipation. Reversing the pressure source supplies further power in the reversed direction; it does not retrieve the heat produced earlier.

This compares two steady solutions. An actual switch from one to the other involves a transient and an associated energy budget. It is also different from reversing time in the full dynamics, including microscopic motion and the environment. A macroscopic sign reversal cannot by itself reverse the dissipative history.

<a name="section-80-12"></a>

## 80.12 What the Water Example Permits Us to Carry Forward

The relation between adaptation and economy is now explicit. The fluid satisfies a constitutive law, continuity, forcing, and boundaries. Within the stated class, its parabola transports the required volume at the smallest viscous cost. That economy depends on preserving the throughput and wall conditions.

Several distinctions remain available for other inquiries: a stationary boundary can transmit momentum without supplying work; a fixed spatial pattern can sustain continuing transport; zero speed can coexist with large shear; a signed change can leave a quadratic cost unchanged. The minimum adds an exact structure: an affine task constraint, a positive quadratic cost, and orthogonality to every admissible variation.

Transfer requires identifying the receiving system’s variables, constraints, and justified cost. A strategic choice does not inherit this minimum because it resembles flowing water. Changing geometry, controlling a pump, constructing walls, or maintaining temperature introduces expenditures absent from the present objective.

The distinction between deformation and rigid rotation remains relevant to vortex motion: visual rotation alone does not determine a viscous cost.

Source notes

\[63\] Paul Dellar, Advanced Fluid Dynamics: Complex Fluids, lecture notes dated 17 January 2023, §§I–II.B and the adjacent rigid-motion observation in II.C: Stokes assumptions, strain-based dissipation, and the homogeneous prescribed-boundary-velocity minimum theorem. The fixed-flux channel proof and polynomial comparison above are explicit constructions. Dellar lecture notes: <https://people.maths.ox.ac.uk/dellar/MMP_NonNewt_HT23.pdf>

\[64\] Tachin Ruangkriengsin and Marcus Roper, Approximating pressure-driven Stokes flow using the principle of minimal excess dissipation (2022), author abstract: distinction between prescribed-velocity and mixed boundary-condition formulations. The full paper is not claimed read. <https://arxiv.org/abs/2204.07240>

\[65\] David Tong, Fluid Mechanics, waves notes, selected §4.1.1: a moving interface, its kinematic condition, and pressure/stress boundary conditions in the stated inviscid setup, with surface tension identified as an additional effect. Existing note 48 supplies the incompressible Newtonian stress, no-slip, and selected mechanical-energy discussion. <https://davidtong.org/pdfs/teaching/fluid-mechanics/fluids3.pdf>
