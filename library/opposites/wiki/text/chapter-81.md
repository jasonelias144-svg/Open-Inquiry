[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 590](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=590) · [Previous](chapter-80.md) · [Next](chapter-82.md)

# CHAPTER 81 Vortices: Circulation, Transport, and Persistence

A vortex gives a persistent pattern a particularly vivid form. Material can circulate through a steady arrangement, pressure can vary across it, and viscosity can change its core. Those statements concern different observables. A larger core need not mean greater peak vorticity, and a maintained shape need not mean an isolated system supplying its own energy.

The earlier visual motif becomes more useful when its velocity, circulation, pressure, and sustaining conditions are specified. Three models will separate these questions: a finite-core inviscid vortex, a freely diffusing Gaussian, and a Gaussian maintained by imposed strain.

<a name="section-81-1"></a>

## 81.1 Define the Local and Integral Quantities

**[Definition 81.1.1](chapter-81.md#section-81-1).** For a sufficiently smooth velocity field $\mathbf u$, define vorticity and circulation by

$$
\boldsymbol\omega=\nabla\times\mathbf u,
\qquad
\Gamma_C=\oint_C\mathbf u\cdot d\boldsymbol\ell.
$$

Vorticity has units s⁻¹. Circulation has units m²/s and belongs to a specified oriented closed curve $C$. Reversing the curve’s orientation reverses the reported circulation without changing the fluid state.

Where an oriented spanning surface $S$ lies within the regular fluid domain, Stokes’s theorem gives $\Gamma_{C}=\int_{S}\boldsymbol\omega\cdot\mathbf n\,dA$. The surface, regularity, and domain conditions matter. An exterior annulus can have zero local vorticity and nonzero circulation around its excluded core; that loop does not bound a spanning surface entirely within the annulus.

The word vortex commonly identifies concentrated rotational structure. A quantitative account still needs the selected region, observable, and criterion. Local curl, circulation around a contour, and the visual impression of swirling are different descriptions.\[60\]

<a name="section-81-2"></a>

## 81.2 Distinguish the Curves in the Picture

| Curve             | Defining rule                                  | Time interpretation             |
|-------------------|------------------------------------------------|---------------------------------|
| Streamline        | Tangent to $\mathbf u$ at a fixed time         | Snapshot of the velocity field  |
| Parcel trajectory | $d\mathbf X/dt=\mathbf u(\mathbf X(t),t)$      | History of one material parcel  |
| Vortex line       | Tangent to $\boldsymbol\omega$ at a fixed time | Snapshot of the vorticity field |

In a steady flow, parcel trajectories follow streamlines. In an unsteady flow they generally differ. At a zero of the relevant vector field, a nonzero tangent direction is not supplied by that field.

Streamlines and vortex lines need not be perpendicular. As a direct kinematic example, let $\mathbf u=V(\sin kz,\cos kz,0)$, with constants $V$ and $k>0$. Then $\operatorname{div} \mathbf u=0$ and $\boldsymbol\omega=k\mathbf u$, so their tangent directions coincide wherever $V\ne0$. This example establishes the geometric possibility; no steady unforced viscous solution is asserted for that time-independent field.

For the purely circular finite-core model below, streamlines are circles, while nonzero vortex lines inside its core run parallel to the axis. Outside that core the vorticity vanishes, so the exterior circular streamlines are not themselves vortex lines. A picture of one family of curves does not establish the topology of another.

<a name="section-81-3"></a>

## 81.3 Circular Motion Has Inward Material Acceleration

Use cylindrical coordinates $(r,\theta,z)$, constant density $\rho>0$, and a steady axisymmetric velocity $\mathbf u=v_{\theta}(r)\mathbf e_{\theta}$. There is no radial or axial velocity. A parcel keeps its radius but continually changes its velocity direction. Since $d\mathbf e_{\theta}/dt=-(v_{\theta}/r)\mathbf e_{r}$,

$$
\frac{D\mathbf u}{Dt}=-\frac{v_\theta^2}{r}\mathbf e_r,
\qquad
\frac{dp}{dr}=\rho\frac{v_\theta^2}{r}.
$$

For the pressure relation, take an inviscid model without a radial body force. Pressure increases outward, so its force supplies the inward acceleration. An axial gravitational contribution could be balanced separately by a hydrostatic pressure term.

The inertial-frame equation describes an accelerating parcel. A rotating description may introduce an outward centrifugal inertial term; it does not add another fundamental force to the inertial-frame account. Nor does absence of radial velocity imply absence of radial acceleration.

This model transports material around the axis without drawing it radially inward. A spiral inflow requires a radial velocity component and a corresponding continuity and momentum account.

<a name="section-81-4"></a>

## 81.4 Give the Vortex a Finite Core

Choose core radius $R_{c}>0$ and signed edge speed $U\ne0$. With $s=r/R_{c}$, define the Rankine idealization by

$$
v_\theta(r)=
\begin{cases}
Us,&0\leq s\leq1,\\
U/s,&s\geq1.
\end{cases}
$$

The core rotates rigidly with angular speed $U/R_{c}$. The exterior speed decays as $1/r$. Velocity is continuous at the edge, although its radial derivative changes there.

For an axisymmetric circular velocity, $\omega_{z}=(1/r)d(rv_{\theta})/dr$. Therefore $\omega_{z}=2U/R_{c}$ inside the core and zero outside. On a circular contour,

$$
\Gamma(r)=2\pi r v_\theta(r)=
\begin{cases}
2\pi U r^2/R_c,&r\leq R_c,\\
2\pi U R_c,&r\geq R_c.
\end{cases}
$$

The outer circulation $\Gamma_\infty=2\pi UR_c$ agrees with the integrated core vorticity. The derivative jump gives a vorticity step; the continuous tangential velocity does not introduce a velocity-jump vortex sheet at the edge.

In the exterior, $rv_{\theta} = UR_{c}$ is constant. At the axis, the finite-core model instead gives $rv_{\theta}\to0$ and $v_{\theta}\to0$. Extending the exterior $1/r$ formula to $r=0$ would replace this model with a singular one.

<a name="section-81-5"></a>

## 81.5 Derive the Pressure and Its Invariant

Integrate the radial momentum equation from the far field, where $p\to p_{\infty}$. In the exterior, $dp/dr=\rho U^{2}R_c^{2}/r^{3}$, giving $p-p_{\infty}=-\rho U^{2}R_c^{2}/(2r^{2})$. Inside, $dp/dr=\rho U^{2}r/R_{c}^{2}$. Matching pressure at $R_{c}$ yields

$$
\frac{p-p_\infty}{\rho U^2}=
\begin{cases}
s^2/2-1,&0\leq s\leq1,\\
-1/(2s^2),&s\geq1.
\end{cases}
$$

Both pressure and its first radial derivative match at the edge. The center lies below the far-field pressure by $\rho U^{2}$; half that drop remains at the core boundary. This derivation does not assume one Bernoulli constant across a rotational core.

As an assigned example, let $R_{c}=0.1$ m, $U=0.1$ m/s, and $\rho=1000$ kg/m³. The core angular speed is 1 s⁻¹, core vorticity is 2 s⁻¹, and outer circulation is $0.02\pi\,\mathrm{m^{2}/s}$. The center pressure drop is 10 Pa and the edge drop is 5 Pa.

Reverse $U$ while retaining its magnitude and the same pressure boundary condition. Velocity, vorticity, and circulation reverse sign; pressure and radial acceleration remain unchanged. An orientation reversal acts differently on signed and squared observables. Reversing the reporting contour alone is another operation and leaves all physical fields unchanged.

<!-- FIGURE_INSERT_BEGIN 51 -->

<a name="figure-51"></a>

### Figure 51. Reversal changes signs, not every observable

<img src="../images/plate-51.svg" alt="Figure 51. Reversal changes signs, not every observable. The full reading and scope follow this plate.">

For the finite-core Rankine vortex, write $s=r/R_c\geq 0$ and $V=|U|>0$. Reverse the signed edge speed from $U=+V$ to $U=-V$ while retaining the same pressure boundary condition. $$ \frac{v_\theta}{V}=\pm\begin{cases}s,&s\leq1\\s^{-1},&s\geq1,\end{cases} \qquad \frac{p-p_\infty}{\rho V^2}=\begin{cases}s^2/2-1,&s\leq1\\-1/(2s^2),&s\geq1.\end{cases} $$

**Reading the figure.** The vertical dotted lines mark the core boundary $s=1$. Solid and dashed velocity curves are opposite in sign; both rotation senses have the *same* pressure curve. Neither the direction of rotation nor the sign of circulation can be inferred from this pressure profile alone.

**Scope.** The sharp-core Rankine profile is an inviscid idealization. It is not an unforced, smooth stationary viscous solution across the core edge.

\[Drawing: see [Figure 51](chapter-81.md#figure-51) in the PDF.\]

<!-- FIGURE_INSERT_END 51 -->

<a name="section-81-6"></a>

## 81.6 Separate the Inviscid Profile from a Viscous Steady State

Rankine flow here is an inviscid idealization. Its sharp vorticity edge is not a smooth, unforced, stationary solution of the positive-viscosity model across the core boundary. Viscous evolution would smooth that transition unless additional conditions maintain it.

The distinction between rotation and deformation can nevertheless be checked on this velocity profile. For any purely circular axisymmetric flow, the strain-based dissipation diagnostic at a chosen $\mu>0$ is

$$
\varphi=\mu\left(\frac{dv_\theta}{dr}-\frac{v_\theta}{r}\right)^2.
$$

Inside the rigidly rotating Rankine core this is zero despite nonzero vorticity. Outside, it equals $4\mu U^2 R_c^2/r^4$ despite zero vorticity. Exterior shear is distributed throughout that region, not confined to a layer at the core edge. This diagnostic does not make the sharp profile a maintained viscous solution; the inviscid model itself has $\mu=0$.

Finite central velocity also does not imply finite total energy. With an outer cutoff $R_{o}\ge R_{c}$, kinetic energy per axial length is

$$
\frac{K(R_o)}{\ell_z}
=\pi\rho U^2R_c^2
\left[\frac14+\log\left(\frac{R_o}{R_c}\right)\right].
$$

The exterior contribution grows logarithmically as $R_{o}\to\infty$. The infinite straight vortex is also unbounded axially. A localized particle model would require additional equations and localization conditions; this example does not provide them.

<a name="section-81-7"></a>

## 81.7 Derive the Scoped Vorticity Equation

Return to smooth incompressible Newtonian flow with constant $\rho>0$ and $\nu=\mu/\rho>0$, under conservative body forces. Taking the curl of momentum balance eliminates the pressure gradient and conservative force. Using $\operatorname{div} \mathbf u=\operatorname{div} \boldsymbol\omega=0$ gives

$$
\partial_t\boldsymbol\omega
=\nabla\times(\mathbf u\times\boldsymbol\omega)
+\nu\nabla^2\boldsymbol\omega,
\qquad
\frac{D\boldsymbol\omega}{Dt}
=(\boldsymbol\omega\cdot\nabla)\mathbf u
+\nu\nabla^2\boldsymbol\omega.
$$

The material derivative contains advection. The velocity-gradient term stretches and turns vorticity, while the Laplacian diffuses it. Density variation, compressibility, nonconservative forcing, or variable constitutive properties can add terms.\[66\]

For a planar velocity $(u_{x}(x,y,t),u_{y}(x,y,t),0)$, vorticity is axial and the stretching term vanishes because $\partial_z \mathbf u=\mathbf0$. In three dimensions, stretching can amplify vorticity. Diffusion can lower a peak while increasing values farther away; it is not a pointwise instruction that every value decrease.

For a smooth material loop $C(t)$, the same assumptions yield

$$
\frac{d\Gamma_{C(t)}}{dt}
=\nu\oint_{C(t)}\nabla^2\mathbf u\cdot d\boldsymbol\ell.
$$

For the inviscid equations, with $\nu=0$, this gives conservation of circulation along such material loops. With viscosity, circulation need not be conserved on each loop. Particular integral quantities can still remain constant under additional domain and decay conditions; the Gaussian example makes that distinction explicit.

<a name="section-81-8"></a>

## 81.8 A Gaussian Can Broaden While Its Peak Falls

Consider an unbounded, straight, axisymmetric vortex with no radial or axial velocity. Choose an initial core scale $a_{0}>0$ and define $a(t)^{2}=a_{0}^{2}+4\nu t$ for $t\geq0$. A regular Gaussian solution is

$$
\omega_z(r,t)=\frac{\Gamma_\infty}{\pi a(t)^2}
e^{-r^2/a(t)^2},
\qquad
v_\theta(r,t)=\frac{\Gamma_\infty}{2\pi r}
\left(1-e^{-r^2/a(t)^2}\right).
$$

The value at $r=0$ is defined by the regular limit: $v_{\theta}$ tends to $\Gamma_\infty r/(2\pi a^{2})$. This is the Lamb–Oseen Gaussian family with a positive initial width; the usual point-vortex form uses $a_{0}=0$ and $t>0$.

There is no axial stretching. Axisymmetry makes azimuthal advection of $\omega_{z}$ vanish, so its evolution reduces to

$$
\partial_t\omega_z
=\nu\left(\partial_r^2\omega_z
+\frac1r\partial_r\omega_z\right).
$$

Direct substitution verifies the solution because $d(a^{2})/dt=4\nu$. The integral $2\pi\int_{0}^{\infty}r\omega_{z}\,dr$ remains $\Gamma_\infty$, while circulation inside a fixed radius is $\Gamma_\infty(1-e^{-r^{2}/a^{2}})$ and generally changes.

The core scale grows and the peak magnitude $|\Gamma_\infty|/(\pi a^{2})$ falls. These are different senses of growth. This infinite model retains a $1/r$ velocity tail, so conserved total circulation must not be confused with finite total kinetic energy. A statement about energy decay in a finite apparatus also needs its boundary power and fluxes.

<a name="section-81-9"></a>

## 81.9 Maintain a Gaussian with Imposed Strain

Now prescribe a constant axial strain rate $\alpha>0$ and add swirl to the incompressible strain field

$$
u_r=-\frac{\alpha r}{2},
\qquad
u_z=\alpha z,
\qquad
a^2=\frac{4\nu}{\alpha}.
$$

Its radial contraction and axial extension give $\operatorname{div} \mathbf u=-\alpha/2-\alpha/2+\alpha=0$. The Burgers vortex has

$$
\omega_z(r)=\frac{\Gamma_\infty}{\pi a^2}e^{-r^2/a^2},
\qquad
v_\theta(r)=\frac{\Gamma_\infty}{2\pi r}
\left(1-e^{-r^2/a^2}\right).
$$

Unlike the freely diffusing Gaussian, this vorticity profile is steady. Its width is fixed by viscosity and the imposed strain. The selected strain and swirl are part of the model.\[48\]

The full steady vorticity balance is

$$
-\frac{\alpha r}{2}\omega_z'
=\alpha\omega_z
+\nu\left(\omega_z''+\frac{\omega_z'}{r}\right).
$$

For the Gaussian, $\omega_{z}'=-2r\omega_z/a^{2}$ and its radial Laplacian is $(4r^{2}/a^{4}-4/a^{2})\omega_{z}$. Using $a^{2}=4\nu/\alpha$ makes both sides equal $\alpha r^{2}\omega_z/a^{2}$. At the axis, stretching and diffusion cancel. Away from it, inward advection also participates. Calling the entire balance two opposed forces would omit both a process and its mathematical type.

The complete velocity field also changes the pressure requirement. With no body force, its radial and axial momentum balances require

$$
\partial_rp=\rho\left(\frac{v_\theta^2}{r}-\frac{\alpha^2r}{4}\right),
\qquad
\partial_zp=-\rho\alpha^2z.
$$

The purely circular Rankine pressure formula cannot be transferred unchanged to a flow with these additional accelerations.

<a name="section-81-10"></a>

## 81.10 State the Sustaining Environment

At fixed $\Gamma_\infty$ and $\nu$, doubling the maintained strain $\alpha$ changes $a$ to $a/\sqrt{2}$ and doubles the peak vorticity magnitude. This compares two maintained steady states; it is not the time history of a vortex spontaneously intensifying.

A material axial segment in the prescribed strain has length proportional to $e^{\alpha t}$, while transverse material distances contract as $e^{-\alpha t/2}$. Their volume product remains constant. The steady Gaussian width remains fixed because vorticity diffusion counteracts concentration; its width is not the trajectory of a fixed set of material parcels.

The imposed strain is unbounded in space. Its strain tensor alone is diagonal with entries $(-\alpha/2,-\alpha/2,\alpha)$, giving dissipation density $3\mu\alpha^{2}$. The swirl adds a nonnegative shear contribution. Integrating the background contribution over all space already gives infinite power. This ideal solution therefore describes neither an isolated finite-energy object nor a finite device with no sustaining environment.

In a bounded realization, surrounding flow and boundary work must maintain the conditions. The mechanical budget from [Chapter 80](chapter-80.md) retains that supply. One cannot discard the strain field’s boundary terms and call a swirl-only expression the total dissipation of the complete flow.

If the radial and axial strain are removed and the same smooth Gaussian is used as the initial circular vortex, its core can instead broaden according to $a(t)^{2}=a(0)^{2}+4\nu t$. The maintained and freely diffusing cases are different initial-boundary-value problems.

<a name="section-81-11"></a>

## 81.11 Name the Observable Before Describing Persistence

| Question               | Rankine idealization   | Freely diffusing Gaussian                       | Maintained Burgers vortex                                       |
|------------------------|------------------------|-------------------------------------------------|-----------------------------------------------------------------|
| Selected regime        | Inviscid circular flow | Viscous circular flow without axial strain      | Viscous flow with imposed axial strain                          |
| Core description       | Fixed radius $R_{c}$   | $a^{2}=a_{0}^{2}+4\nu t$                        | $a^{2}=4\nu/\alpha$                                             |
| Central vorticity      | $2U/R_{c}$             | $\Gamma_\infty/(\pi a^{2})$, changing with time | $\Gamma_\infty \alpha/(4\pi \nu)$, fixed under fixed parameters |
| Outer circulation      | $2\pi UR_c$            | $\Gamma_\infty$                                 | $\Gamma_\infty$                                                 |
| Radial material motion | Zero                   | Zero                                            | Inward, $-\alpha r/2$                                           |

Circulation, peak vorticity, core width, axial material length, and energy are distinct observables. Conserving one does not conserve them all. A field can remain steady while material moves through it and energy passes through its sustaining environment.

Vorticity-line topology is another question. It must be defined on the appropriate curves and tested under the allowed dynamics. A circulation integral alone does not specify a knot, prove stability, or identify a particle. The same caution applies to a Gaussian shape: its width and strain rate do not by themselves supply a resonance frequency.

<a name="section-81-12"></a>

## 81.12 What Persists Across the Comparisons

The worked examples preserve several precise relations: orientation can reverse while a pressure profile remains unchanged; local irrotationality can coexist with nonzero circulation around an excluded core; material can move while an Eulerian pattern remains steady; a core can broaden while its peak weakens.

The Burgers model adds a maintained balance involving advection, stretching, and diffusion. Its persistence belongs to the complete flow and its sustaining conditions. A useful abstraction must retain those dependencies rather than remove them when the pattern is transferred.

These results sharpen the earlier vortex motif without settling broader proposals about particles, fields, or an underlying medium. Such proposals remain separate model-building questions, requiring their own variables, equations, localization, stability, and empirical correspondence.

Source notes

\[66\] MIT, 13.021 Marine Hydrodynamics, Lecture 9, Vorticity Equation (2003), selected governing-equation derivation, conservative-force assumption, stretching/turning, diffusion, and planar/three-dimensional distinction. The radial pressure, finite-core, Gaussian residual, and strain-energy calculations above are explicit constructions. <https://web.mit.edu/fluids-modules/www/potential_flows/LecturesHTML/lec09/lecture9.html>

Existing note 60 is revisited for David Tong’s Fluid Mechanics, selected §2.2 on vorticity, circulation, and vortex lines. Existing note 48 is revisited for selected §3.2.4 on viscous vorticity and the Burgers profile. The chapter retains the stated domain and sustaining conditions; no whole-course reading or general stability theorem is claimed.
