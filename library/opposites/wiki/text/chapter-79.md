[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 575](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=575) · [Previous](chapter-78.md) · [Next](chapter-80.md)

# CHAPTER 79 Water: The Equations of Flow

Water supplies a physical example of movement that changes its distribution while obeying conservation laws and boundary conditions. To learn from that movement, first specify what the model represents and what determines its possible evolution.

Here the description is a continuum velocity and pressure field. It concerns collective liquid motion at selected scales, rather than the quantum state of one atom. The equations become a particular flow problem only after material assumptions, geometry, forcing, and compatible data are supplied.

<a name="section-79-1"></a>

## 79.1 Choose the Continuum Variables

Treat ordinary liquid water as an approximately incompressible Newtonian continuum in a regime where constant density and viscosity are adequate. The chosen spatial and temporal scales must support that approximation. Compressibility, temperature variation, and phase changes would require an enlarged model.

In a spatial domain $\Omega$, let $\mathbf u(x,t)$ be velocity and $p(x,t)$ pressure. Use constant density $\rho>0$, dynamic viscosity $\mu>0$, and kinematic viscosity $\nu=\mu/\rho$. Here $\mu$ denotes viscosity. A body force acts throughout a volume; gravity supplies force density $\mathbf f_{b}=\rho \mathbf g$.

| Quantity        | Meaning                    | SI unit       |
|-----------------|----------------------------|---------------|
| $\mathbf u$     | Velocity                   | m/s           |
| $p$             | Pressure                   | Pa=N/m²       |
| $\rho$          | Mass density               | kg/m³         |
| $\mu$           | Dynamic viscosity          | Pa·s=kg/(m·s) |
| $\nu$           | Kinematic viscosity        | m²/s          |
| $\mathbf g$     | Gravitational acceleration | m/s²          |
| $\mathbf f_{b}$ | Body-force density         | N/m³          |

A field assigns a quantity to each position and time. The velocity field describes the collective motion; it does not list every molecular trajectory. A selected continuum model also needs a constitutive relation specifying the material’s stress response.\[60,61\]

<a name="section-79-2"></a>

## 79.2 Follow a Parcel Through a Field

Let $\mathbf X(t)$ be the trajectory of a material parcel. It satisfies

$$
\dot{\mathbf X}(t)=\mathbf u(\mathbf X(t),t),
\qquad
\frac{Df}{Dt}=\frac{\partial f}{\partial t}+\mathbf u\cdot\nabla f.
$$

The second identity follows by applying the chain rule to any scalar field $f(\mathbf X(t),t)$. Its partial derivative measures change at a fixed location. The additional advective term measures change caused by the parcel passing through spatial variation.\[60\]

Applying the identity component by component to velocity gives material acceleration $D\mathbf u/Dt=\partial_t \mathbf u+(\mathbf u\cdot\nabla)\mathbf u$. Both terms have units m/s². The derivatives coincide when the advective contribution vanishes; they need not coincide in a general flow.

In fluid mechanics, Lagrangian description means following material parcels. That use of Lagrangian does not by itself assert a stationary-action principle. Here it identifies how the motion is observed and labeled.

<a name="section-79-3"></a>

## 79.3 A Steady Field Can Accelerate Its Parcels

Consider, on a bounded region supplied with compatible inflow and outflow, the steady field

$$
\mathbf u=(\alpha x,-\alpha y,0),
\qquad
\nabla\cdot\mathbf u=0,
\qquad
(\mathbf u\cdot\nabla)\mathbf u=(\alpha^2x,\alpha^2y,0),
\qquad \alpha>0.
$$

The constant $\alpha$ has units s⁻¹. Although $\partial_t \mathbf u=\mathbf0$, the material acceleration is generally nonzero. Parcel coordinates satisfy $X(t)=X_{0}e^{\alpha(t-t_{0})}$ and $Y(t)=Y_{0}e^{-\alpha(t-t_{0})}$, so their velocities change as they traverse the fixed pattern.

This is also a local solution of the constant-property momentum equation with no body force: its velocity Laplacian is zero, and pressure $p=p_{0}-\rho\alpha^{2}(x^{2}+y^{2})/2$ supplies the required acceleration. The boundary data must maintain this straining flow. It is not a solution for a sealed box with stationary no-slip walls.

Thus steady describes the field’s time dependence at fixed locations. Rest and zero material acceleration are separate conditions.

<a name="section-79-4"></a>

## 79.4 Mass Conservation Gives Continuity

For a general density field, local mass conservation is

$$
\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\mathbf u)=0,
\qquad\text{equivalently}\qquad
\frac{D\rho}{Dt}+\rho\nabla\cdot\mathbf u=0.
$$

The integral version states that the mass in a fixed region changes by the negative of the outward mass flux through its boundary. It describes transport rather than requiring the inventory in every spatial region to remain constant.\[60\]

For the present uniform constant-density model, the equation reduces to $\operatorname{div} \mathbf u=0$. More generally, preserving each parcel’s density gives the same divergence constraint through the material form. Uniform spatial density is an additional simplification.

Divergence-free motion can still contain shear, rotation, transport, and spatially varying pressure. It imposes local volume preservation, rather than zero velocity or a frozen arrangement.

<a name="section-79-5"></a>

## 79.5 Momentum Balance Needs a Stress Law

For an isotropic incompressible Newtonian fluid, use the stress tensor

$$
\boldsymbol\sigma=-p\mathbf I+2\mu\mathsf D,
\qquad
\mathsf D=\frac12\left(\nabla\mathbf u+(\nabla\mathbf u)^T\right).
$$

The symmetric rate-of-strain tensor $\mathsf D$ has units s⁻¹. Multiplication by $\mu$ produces a stress. Pressure supplies the isotropic part, while the viscous part depends on velocity gradients.\[48,61\]

Momentum balance is $\rho D\mathbf u/Dt=\operatorname{div} \boldsymbol\sigma+\mathbf f_{b}$. For constant $\mu$ and $\operatorname{div} \mathbf u=0$, differentiating the stress gives $\operatorname{div} \boldsymbol\sigma=-\nabla p+\mu\Delta \mathbf u$. With gravity as the only body force, the equations become

$$
\rho\left[\frac{\partial\mathbf u}{\partial t}
+(\mathbf u\cdot\nabla)\mathbf u\right]
=-\nabla p+\mu\nabla^2\mathbf u+\rho\mathbf g,
\qquad
\nabla\cdot\mathbf u=0.
$$

These are the constant-property incompressible Navier–Stokes equations.\[48,61\] Each term in the momentum equation has units N/m³. Dividing by $\rho$ gives acceleration terms, with $\nu$ multiplying the velocity Laplacian.

Conservation supplies the balance structure; the Newtonian stress law supplies a material assumption. Variable viscosity or a different stress response would alter the displayed reduction. The equations therefore carry more information than conservation alone.

<a name="section-79-6"></a>

## 79.6 Pressure Participates in the Constraint

Constant density does not require constant pressure. In this incompressible model, pressure helps maintain a divergence-free velocity field.

For a smooth solution with constant $\rho$, $\mu$, and spatially uniform $\mathbf g$, take the divergence of the momentum equation. The time derivative and viscous divergence terms vanish by incompressibility, leaving

$$
\nabla^2p
=-\rho\sum_{i,j}
\frac{\partial u_j}{\partial x_i}
\frac{\partial u_i}{\partial x_j}.
$$

This Poisson equation is a consequence of momentum balance and continuity, with boundary conditions still required.\[62\] It is not an independent license to choose pressure arbitrarily while retaining a prescribed velocity evolution.

Only the spatial pressure gradient enters the bulk momentum equation. Adding a spatially uniform $C(t)$ leaves that equation unchanged. Prescribed pressure data can fix this freedom, and a pressure shift must preserve the selected boundary problem before being called a symmetry of that problem.

<a name="section-79-7"></a>

## 79.7 Supply Compatible Initial and Boundary Data

A time-dependent problem needs an initial velocity $\mathbf u(x,t_{0})=\mathbf u_{0}(x)$. It must satisfy $\operatorname{div} \mathbf u_{0}=0$ and the relevant boundary compatibility. Those requirements restrict which initial and boundary prescriptions can be used together.

At an impermeable moving wall with velocity $\mathbf U_{w}$, no penetration requires $(\mathbf u-\mathbf U_{w})\cdot \mathbf n=0$. The no-slip condition additionally matches tangential velocity, giving $\mathbf u=\mathbf U_{w}$. For a stationary wall this becomes $\mathbf u=\mathbf0$. No slip is supplied as a boundary condition; it is not inferred from the bulk equation alone.\[48\]

**[Result 79.7.1](chapter-79.md#section-79-7).** For a fixed domain with velocity prescribed over its whole boundary, the divergence theorem requires

$$
\int_{\partial\Omega}\mathbf u_B\cdot\mathbf n\,dA=0.
$$

The total inlet and outlet volume fluxes must balance. Appropriate pressure or traction conditions can instead be supplied on selected open boundaries. Arbitrary full velocity and pressure values cannot generally be prescribed independently everywhere.

A free surface introduces an unknown boundary whose movement and stress conditions must also be modeled. The fixed-wall channel below avoids that additional problem. It also distinguishes a developed segment from the entrance region that establishes it.

<a name="section-79-8"></a>

## 79.8 Declare the Plane-Channel Geometry

Take two stationary parallel plates at $y=-h$ and $y=h$, with $h>0$. The streamwise direction is $x$; the ideal model is uniform and unbounded in the spanwise $z$ direction. A sufficiently wide finite channel can approximate it away from side-wall effects.

Study a fully developed segment of length $L$. Impose a constant streamwise pressure gradient $\partial_x p=-G_{p}$, with $G_{p}>0$. Let gravity point along $-y$ with magnitude $g$, so it has no streamwise component. A compatible pressure and velocity ansatz is

$$
p=p_* -G_px-\rho gy,
\qquad
\mathbf u=(U(y),0,0),
\qquad
U(-h)=U(h)=0.
$$

The transverse pressure gradient balances gravity. At a common height, the pressure drop over $L$ is $\Delta p=G_{p}L$. The inlet and outlet data are those matching this developed solution; the model does not simultaneously solve flow from a reservoir through an entrance.

<a name="section-79-9"></a>

## 79.9 Integrate the Reduced Equation

The ansatz automatically satisfies $\operatorname{div} \mathbf u=\partial_{x}U(y)=0$. It is steady, and its advective acceleration also vanishes: $(\mathbf u\cdot\nabla)\mathbf u=U(y)\partial_x \mathbf u=\mathbf0$. This cancellation follows from the chosen geometry, without discarding the nonlinear term as a general approximation.

The streamwise momentum equation reduces to

$$
0=G_p+\mu U''(y).
$$

**[Result 79.9.1](chapter-79.md#section-79-9).** Integrating twice gives $U(y)=-G_{p} y^{2}/(2\mu)+C_{1}y+C_{2}$. The two equal wall values require $C_{1}=0$ and $C_{2}=G_{p} h^{2}/(2\mu)$. Therefore

$$
U(y)=\frac{G_p}{2\mu}(h^2-y^2),
\qquad
U_0=U(0)=\frac{G_ph^2}{2\mu}.
$$

This is plane Poiseuille flow.\[48\] The pressure-force density $+G_{p}$ and viscous-force density $\mu U''=-G_{p}$ act on the same fluid material and cancel its streamwise acceleration. The interior nevertheless continues moving.

A parcel in this solution stays at its initial transverse coordinate and travels at its corresponding constant speed. Different layers have different speeds; they need not all move as one rigid block.

<a name="section-79-10"></a>

## 79.10 Read the Profile with Units

Let $\xi=y/h$. The dimensionless profile is $U/U_{0}=1-\xi^{2}$. For an illustrative assigned parameter set, choose $h=10^{-3}$ m, $G_{p}=1$ Pa/m, $\mu=10^{-3}$ Pa·s, and $\rho=10^{3}$ kg/m³. Then $\nu=10^{-6}$ m²/s and $U_{0}=5\times10^{-4}$ m/s = 0.5 mm/s.

| Transverse position $\xi$ | $U/U_{0}$ | Speed in this example |
|---------------------------|-----------|-----------------------|
| 0                         | 1         | 0.5 mm/s              |
| ±1/2                      | 3/4       | 0.375 mm/s            |
| ±1                        | 0         | 0                     |

These are calculated consequences of assigned model parameters, not reported laboratory measurements or a temperature-specific property table. Dimensional consistency is explicit: (Pa/m)m²/(Pa·s)=m/s.

Within the same ansatz, $h$, $\mu$, and $G_{p}$ determine the center speed. Density does not appear in the steady profile because material acceleration vanishes. Density remains part of the time-dependent dynamics and the comparison with perturbations.

<a name="section-79-11"></a>

## 79.11 Separate an Exact Solution from Its Regime of Use

Estimating convective inertia as $\rho U_*^{2}/\ell_*$ and viscous force density as $\mu U_{*}/\ell_{*}^{2}$ gives the dimensionless ratio

$$
\mathrm{Re}=\frac{\rho U_*\ell_*}{\mu}
=\frac{U_*\ell_*}{\nu}.
$$

The length and speed conventions must be stated. For the example, choosing $\ell_*=h$ and $U_{*}=U_{0}$ gives $\mathrm{Re}=0.5$. Choosing a full gap or mean speed would give another numerical convention for the same physical flow. For the exact developed profile, the advective term is zero regardless of this scale estimate.

The unsteady-to-viscous comparison additionally involves $\ell_*^{2}/(\nu T_*)$, where $T_{*}$ is the imposed time scale. A small convective Reynolds number alone does not justify dropping a rapid time dependence. The channel’s viscous time scale $h^{2}/\nu$ is 1 s for the assigned parameters; this is a scale estimate, not a derived exact relaxation time.

If initially resting water is driven, a time-dependent channel model retains $\rho\partial_{t}U=G_{p}+\mu U''$. The steady parabola is not imposed instantaneously by writing its final formula. Initial data and the driving history determine the transient.

The developed parabola is an exact solution of the declared ansatz. Its existence does not prove stability under every disturbance or guarantee that arbitrary high-speed experiments retain that profile. Entrance effects, finite width, free surfaces, and changing material conditions can require other models.

<a name="section-79-12"></a>

## 79.12 From an Equation to a Physical Account

The worked problem combines conservation, a stress law, material parameters, an ansatz, forcing, and boundary data. Each has a distinct role. The resulting profile can be checked against the equations and then against observations in the regime for which the assumptions are adequate.

The calculation distinguishes fixed spatial pattern and moving material; balanced local force densities and nonzero velocity; interior motion and constrained boundary values. The planar straining example also shows that steadiness can coexist with material acceleration. The conclusion changes when the derivative or configuration changes.

Source notes

\[60\] David Tong, Fluid Mechanics, introduction and inviscid-flow notes, selected §§1.1–1.1.3: continuum fields, parcel trajectories, material derivative, and local/integral mass conservation. Existing note 48 supplies the viscous-flow source; its governing equation, no-slip, and plane-Poiseuille passages are revisited, along with selected Reynolds-number discussion. <https://davidtong.org/pdfs/teaching/fluid-mechanics/fluids1.pdf>

\[61\] MIT OpenCourseWare, 8.01 Classical Mechanics, Navier–Stokes notes, selected §§29.2 and 29.10 in the supplied PDF: acceleration, incompressible Newtonian stresses, and the momentum equation. The local straining solution and channel calculations above are explicit constructions. <https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter30.pdf>

\[62\] MIT OpenCourseWare, 2.29 Numerical Fluid Mechanics, Spring 2015, Lecture 18, selected pressure-calculation discussion on slides 4–5. The pressure Poisson relation is derived directly from the displayed smooth equations; no numerical pressure-correction scheme or fluid simulation is performed here. <https://ocw.mit.edu/courses/2-29-numerical-fluid-mechanics-spring-2015/16669ec637efae8468b8a85049bfbaf8_MIT2_29S15_Lecture18.pdf>
