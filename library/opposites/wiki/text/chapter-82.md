[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 599](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=599) · [Previous](chapter-81.md) · [Next](chapter-83.md)

# CHAPTER 82 Vibration, Waves, and Spatial Modes

A pattern can remain recognizable while its material moves. The vortex supplied one form of that relation. A standing vibration supplies another: the spatial arrangement of nodes can persist while displacement reverses and energy changes between kinetic and elastic forms.

Vibration, propagation, and modal structure answer different questions. To connect them, specify the moving quantity, its equation, its domain, and its boundaries. The same sinusoidal notation can describe systems with different physical laws.

<a name="section-82-1"></a>

## 82.1 Separate Oscillation from Propagation

An ideal harmonic coordinate has $q(t)=A \cos(\omega t+\varphi)$, with angular frequency $\omega>0$, phase $\varphi$, period $P=2\pi/\omega$, and frequency $f=\omega/(2\pi)$. Angular frequency is reported in rad/s and $f$ in Hz. Vibration more generally includes damped or mixed oscillatory motion that need not repeat exactly.

For example, an ideal pendulum satisfies $\theta''+(g/\ell)\sin\theta=0$. Replacing $\sin\theta$ by $\theta$ at small angle gives the harmonic approximation $\omega\approx\sqrt{g/\ell}$. The approximation and amplitude regime are part of that formula.

A harmonic traveling disturbance has the form $y(x,t)=A \cos(kx-\omega t)$. Following a constant phase gives $dx/dt=\omega/k$. A fixed point oscillates while the phase pattern advances. The material coordinate does not necessarily travel with the advancing crest.

Here $k$ is wavenumber, with units m⁻¹, and wavelength is $\Lambda=2\pi/k$ for $k>0$. We use $\lambda$ below for mass per length, so wavelength and linear density retain different symbols.

<a name="section-82-2"></a>

## 82.2 Derive One Wave Equation from Its Medium

Take an ideal flexible string of length $L_{s}$, uniform tension $T_{s}>0$, and linear mass density $\lambda>0$. Its transverse displacement is $y(x,t)$, $0\leq x\leq L_{s}$. Neglect bending stiffness, damping, and external transverse loading. Assume small slopes so the tension’s transverse component is approximately $T_{s} y_{x}$.

For a short segment $\Delta x$, the difference of transverse tension forces is approximately $T_{s} y_{xx} \Delta x$. Its mass is $\lambda\Delta x$. Newton’s law therefore gives

$$
\lambda y_{tt}=T_s y_{xx},
\qquad
c_w=\sqrt{\frac{T_s}{\lambda}},
\qquad
y_{tt}=c_w^2y_{xx}.
$$

Tension has units N, linear density kg/m, and $c_{w}$ has units m/s. Both sides of the force equation have units N/m. This equation is a consequence of a selected mechanical model, not a definition of every wave.\[67\]

The approximation allows transverse oscillation about a straight reference string. Large slopes, changing tension, stiffness, or material loss require changes to the model.

<a name="section-82-3"></a>

## 82.3 Boundaries Select the Normal Modes

Fix both ends: $y(0,t)=y(L_{s},t)=0$. Seek a separated solution $y=\Phi(x)q(t)$. Substitution gives

$$
\frac{q''}{c_w^2q}=\frac{\Phi''}{\Phi}=-k^2,
\qquad
\Phi''+k^2\Phi=0,
\qquad
q''+c_w^2k^2q=0.
$$

Separation is applied where the quotients are defined; the resulting differential equations extend across their zeros. The first endpoint removes the cosine part of $\Phi$. A nonzero solution at the second endpoint requires $\sin(kL_{s})=0$. Thus

$$
\Phi_n(x)=\sin\left(\frac{n\pi x}{L_s}\right),
\qquad
k_n=\frac{n\pi}{L_s},
\qquad
\omega_n=\frac{n\pi c_w}{L_s},
\qquad n=1,2,\ldots .
$$

The $k=0$ spatial solution is linear and both fixed endpoints force it to vanish. There is no nonzero zero-frequency displacement mode under these boundary conditions.

Equivalently, the operator $-c_{w}^{2}d^{2}/dx^{2}$ has eigenfunctions $\Phi_{n}$ and eigenvalues $\omega_{n}^{2}$ on this fixed-end domain. A mode combines a spatial eigenfunction with its permitted time dependence. Changing an endpoint to a free end changes the spectrum; the interior equation alone does not select it.

<a name="section-82-4"></a>

## 82.4 Initial Data Select the Mixture

The sine modes obey

$$
\int_0^{L_s}\Phi_m\Phi_n\,dx
=\frac{L_s}{2}\delta_{mn}.
$$

For suitable compatible initial displacement $y_{0}(x)$ and velocity $v_{0}(x)$, the free motion can be expanded as

$$
y(x,t)=\sum_{n=1}^{\infty}
\left[a_n\cos(\omega_nt)+b_n\sin(\omega_nt)\right]\Phi_n(x),
$$

$$
a_n=\frac{2}{L_s}\int_0^{L_s}y_0\Phi_n\,dx,
\qquad
b_n=\frac{2}{\omega_nL_s}\int_0^{L_s}v_0\Phi_n\,dx.
$$

The expansion is interpreted with the regularity and convergence appropriate to the initial data. For a smooth classical fixed-end solution, both initial displacement and velocity satisfy the endpoint conditions.

Geometry and material parameters determine the available frequencies; initial conditions determine which free-mode amplitudes occur. An arbitrary initial shape is generally a superposition. Its visible zeros can move even though every individual eigenfunction has a fixed nodal set.

<!-- FIGURE_INSERT_BEGIN 52 -->

<a name="figure-52"></a>

### Figure 52. The same initial shape can have opposed futures

<img src="../images/plate-52.svg" alt="Figure 52. The same initial shape can have opposed futures. The full reading and scope follow this plate.">

The sine modes selected by fixed endpoints admit independent displacement and velocity coefficients. Two motions can share the entire initial string shape while having different future configurations. $$ \Phi_1(x)=\sin\!\left(\frac{\pi x}{L_s}\right),\quad y_\pm(x,t)=\left[\frac12\cos(\omega_1t)\pm\frac14\sin(\omega_1t)\right]\Phi_1(x), \quad T=\frac{2\pi}{\omega_1}. $$

**Reading the figure.** All three panels retain the same spatial and vertical scales. Solid and dashed curves denote two exact solutions of the same ideal wave equation. At one-quarter period the two displacements are opposites, despite their identical initial shape.

**Scope.** A constructed pair of first-mode solutions for the undamped small-slope string with fixed ends, $\omega_1=\pi c_w/L_s$. Coefficients are stipulated and dimensionless after choosing a displacement unit. The model needs both initial displacement and initial velocity to determine the motion.

\[Drawing: see [Figure 52](chapter-82.md#figure-52) in the PDF.\]

<!-- FIGURE_INSERT_END 52 -->

<a name="section-82-5"></a>

## 82.5 A Standing Wave Contains Opposite Propagation Directions

For one mode,

$$
y=A\sin(k_nx)\cos(\omega_nt)
=\frac{A}{2}\left[
\sin(k_nx-\omega_nt)+\sin(k_nx+\omega_nt)
\right].
$$

Equal traveling components move in opposite directions. Their sum satisfies the fixed-end conditions, although the separate components generally do not. Superposition relates the standing and traveling descriptions within the same linear wave equation.

The pure mode’s nodes are $x=jL_{s}/n$, $j=0,\ldots,n$. Its antinodes occur at $x=(2j+1)L_{s}/(2n)$, $j=0,\ldots,n-1$. Neighboring lobes have opposite displacement signs at a given nonzero phase and oscillate half a cycle apart.

Standing geometry does not mean stationary material. A point away from a node moves transversely. Nor does the opposition of propagation directions mean cancellation everywhere: the components reinforce or cancel according to position and time.

<!-- FIGURE_INSERT_BEGIN 53 -->

<a name="figure-53"></a>

### Figure 53. A vanishing displacement is not a node

<img src="../images/plate-53.svg" alt="Figure 53. A vanishing displacement is not a node. The full reading and scope follow this plate.">

A fixed-end string’s second spatial mode is $$ \frac{y(x,t)}{A}=\sin\!\left(\frac{2\pi x}{L_s}\right)\cos(\omega_2t), \qquad P_2=\frac{2\pi}{\omega_2}. $$

**Reading the figure.** The same standing mode reverses its displacement profile after half a period. At a quarter period the entire string crosses the equilibrium line, but only the three marked positions remain at zero displacement for the complete motion. The zero-displacement instant instead has maximal total kinetic energy in the ideal mode. $$ A\sin(k_2x)\cos(\omega_2t) =\frac A2\bigl[\sin(k_2x-\omega_2t)+\sin(k_2x+\omega_2t)\bigr]. $$

**Scope.** The identity decomposes the mode into counterpropagating components of a linear ideal string; those individual components do not separately obey both fixed-end conditions.

\[Drawing: see [Figure 53](chapter-82.md#figure-53) in the PDF.\]

<!-- FIGURE_INSERT_END 53 -->

<a name="section-82-6"></a>

## 82.6 Track Energy When Displacement Vanishes

**[Definition 82.6.1](chapter-82.md#section-82-6).** For the undamped string, define

$$
E=\frac12\int_0^{L_s}
\left[\lambda y_t^2+T_s y_x^2\right]\,dx.
$$

Multiplying the wave equation by $y_{t}$ and integrating by parts gives $\frac{dE}{dt}=T_s\,[\,y_t\,y_x\,]_0^{L_s}$. Fixed ends have $y_{t}=0$, so $E$ is conserved. The local energy flux is $-T_{s} y_{t} y_{x}$; its cycle average vanishes for a pure standing mode.

For $y=A\Phi_n \cos(\omega_{n}t)$, kinetic and elastic energies are

$$
K=\frac{\lambda L_sA^2\omega_n^2}{4}\sin^2(\omega_nt),
\qquad
V=\frac{\lambda L_sA^2\omega_n^2}{4}\cos^2(\omega_nt).
$$

When the whole string passes through $y=0$, its kinetic energy is maximal. That instant does not turn every location into a node. Nodes are locations whose displacement stays zero throughout the pure-mode motion.

At a node, $y_{x}$ can also remain nonzero, so zero displacement does not imply zero local elastic-energy density. A zero must be attached to its particular observable.

<a name="section-82-7"></a>

## 82.7 Calculate a Fixed-End Example

Choose assigned parameters $L_{s}=1$ m, $T_{s}=100$ N, and $\lambda=0.01$ kg/m. Then $c_{w}=100$ m/s, $\omega_{1}=100\pi$ rad/s, and $f_{1}=50$ Hz.

| Mode $n$ | Angular frequency | Frequency | Interior nodes        |
|----------|-------------------|-----------|-----------------------|
| 1        | $100\pi$ rad/s    | 50 Hz     | None                  |
| 2        | $200\pi$ rad/s    | 100 Hz    | $x=L_{s}/2$           |
| 3        | $300\pi$ rad/s    | 150 Hz    | $x=L_{s}/3$, $2L_s/3$ |

**[Result 82.7.1](chapter-82.md#section-82-7).** The ideal string has $f_{n}=nf_{1}$: an integer harmonic series. This property follows from the nondispersive string equation and its fixed endpoints; it is not a universal property of all vibrating objects.

If the fundamental amplitude is $A=1$ mm, its largest slope is $\pi A/L_{s}\approx0.00314$, consistent with the small-slope assumption. Its total energy is $2.5\times10^{-5}\pi^{2}$ J, approximately 0.247 mJ. These are assigned-model calculations, not measurements of a particular instrument.

<a name="section-82-8"></a>

## 82.8 Distinguish Phase Velocity from Group Velocity

A smooth real dispersion branch $\omega(k)$ relates frequency and wavenumber. A monochromatic phase moves at $v_{p}=\omega/k$. To identify an envelope speed, add two nearby equal-amplitude waves:

$$
A\cos(k_1x-\omega_1t)+A\cos(k_2x-\omega_2t)
=2A\cos\left(\frac{\Delta k\,x-\Delta\omega\,t}{2}\right)
\cos(k_0x-\omega_0t),
$$

where $k_{0}=(k_{1}+k_{2})/2$, $\omega_{0}=(\omega_{1}+\omega_{2})/2$, $\Delta k=k_{2}-k_{1}$, and $\Delta\omega=\omega_{2}-\omega_{1}$. The envelope phase advances at $\Delta\omega/\Delta k$. For a narrow band,

$$
v_g=\left.\frac{d\omega}{dk}\right|_{k_0}.
$$

This interpretation assumes a suitable narrow-band packet and dispersion regime. Group velocity is not automatically the speed of every signal feature or every energy transfer.\[68\]

For the ideal string’s right-moving branch $\omega=c_{w}k$, both velocities equal $c_{w}$. For a bending-wave branch $\omega=\beta k^{2}$ with $\beta>0$ and $k>0$, phase velocity is $\beta k$ and group velocity is $2\beta k$. Different spatial frequencies then propagate differently. The plate model below supplies a physical setting for that branch.

<a name="section-82-9"></a>

## 82.9 Keep the Governing Operators Distinct

Several systems admit waves, but their dependent quantities and constitutive laws differ:

| System and regime                                                                  | Representative equation                                            | Physical quantity                                                               |
|------------------------------------------------------------------------------------|--------------------------------------------------------------------|---------------------------------------------------------------------------------|
| Uniform tension-dominated membrane, small motion                                   | $\Sigma w_{tt} = T_{m}\nabla^{2}w$                                 | Transverse displacement $w$; areal mass $\Sigma$ and tension per length $T_{m}$ |
| Homogeneous isotropic thin bending plate, small deflection                         | $\rho_p h_p w_{tt}+B\nabla^4w=q$                                   | Transverse displacement; bending rigidity $B$ and load per area $q$             |
| Small adiabatic sound perturbations about a uniform resting fluid, neglecting loss | $p^{\prime}_{tt}=c_s^2\nabla^2p^{\prime}$                          | Pressure perturbation, with $c_{s}^{2}=(\partial p/\partial \rho)_s$            |
| Source-free electromagnetic field in vacuum                                        | $E_{tt}=c_{0}^{2}\nabla^{2}E$, together with Maxwell’s constraints | Vector electric field coupled to magnetic field                                 |

Here $\nabla^{4}$ means applying the Laplacian twice. For the plate, $h_{p}$ is full thickness, $\rho_{p}$ volume density, and $B=E_{Y}h_{p}^{3}/[12(1-\nu_{P}^{2})]$, with Young’s modulus $E_{Y}$ and Poisson ratio $\nu_{P}$. $B$ has units N·m. This fourth-order bending operator requires appropriate edge conditions, beyond a scalar displacement prescription alone.\[69\] The sound and electromagnetic equations retain their own assumptions and fields.\[65,71\]

For an unbounded unforced plate, substituting a plane wave gives $\omega^2=\frac{B}{\rho_p h_p}k^4$, so $\beta=\sqrt{B/(\rho_p h_p)}$. This is the dispersive bending branch used above.

For a simply supported square of side $L_{p}$, one exact family is

$$
\Phi_{mn}=\sin\left(\frac{m\pi x}{L_p}\right)
\sin\left(\frac{n\pi y}{L_p}\right),
\qquad
\omega_{mn}=\frac{\pi^2\beta}{L_p^2}(m^2+n^2).
$$

The displacement and normal bending moment vanish at its straight edges. Applying the biharmonic operator verifies the frequency formula. These conditions differ from a centrally mounted plate with free edges. A membrane on the same square would instead have frequency proportional to $\sqrt{m^{2}+n^{2}}$, showing why similar-looking spatial shapes need not have the same spectrum.

<a name="section-82-10"></a>

## 82.10 Read a Chladni Pattern as an Observation

In the ordinary Chladni demonstration, grains migrate away from strongly vibrating regions and gather near nodal lines. The drive, mounting, plate properties, and particle behavior participate in the observation.\[70\] The sand is an indirect readout of plate motion, not generally a projection of the entire three-dimensional sound-pressure field around it.

**[Definition 82.10.1](chapter-82.md#section-82-10).** For a pure mode $w=A\Phi(x,y)\cos(\omega t)$, define its persistent nodal set $N(\Phi)=\{(x,y):\Phi=0\}$. Then

$$
N(\Phi)=N(-\Phi)=N(a\Phi),\qquad a\ne0.
$$

The readout loses sign and amplitude. Opposite displacement profiles occur half a period apart, while the nodal geometry persists. Equal nodal sets do not by themselves establish equal fields or equal frequencies.

For the square example $\Phi_{22}$, reflection across $x=L_{p}/2$ sends $\Phi$ to $-\Phi$. A point fixed by that reflection must satisfy $\Phi=-\Phi$, hence $\Phi=0$. Antisymmetry forces a nodal axis. Even reflection symmetry alone does not.

**[Result 82.10.2](chapter-82.md#section-82-10).** A symmetry that preserves the complete domain, material law, and boundary conditions maps each modal eigenspace into itself. With degeneracy, it can mix different shapes at the same frequency. The signed mode, its nodal readout, and the governing problem need not have identical symmetries. A grain pattern is therefore not a complete mode measurement, and a general forced pattern need not be one pure mode.

<a name="section-82-11"></a>

## 82.11 An Available Mode Still Needs Excitation

If an applied transverse force per length is $f(x,t)$, projection onto the dimensionless string shape $\Phi_{n}$ gives

$$
F_n(t)=\int_0^{L_s}f(x,t)\Phi_n(x)\,dx,
\qquad
m_n=\int_0^{L_s}\lambda\Phi_n^2\,dx
=\frac{\lambda L_s}{2}.
$$

The corresponding undamped modal equation is $m_n q_n''+m_n\omega_n^2q_n=F_n(t)$. Force overlap selects which modes the drive can address. A spatially uniform load has zero overlap with every even-numbered fixed-end mode, because its positive and negative lobes cancel in the integral.

Frequency matching alone cannot remove that cancellation in this ideal linear model. Damping, drive duration, and the measured response add further conditions.

<a name="section-82-12"></a>

## 82.12 What Remains Fixed While Motion Changes

The chapter has supplied several exact distinctions: displacement sign and energy; propagation direction and oscillation phase; persistent nodes and instantaneous zeros; spatial eigenfunctions and their excitation amplitudes; symmetry of a law and symmetry of an observed pattern.

Each distinction has its own operation. Multiplying a mode by −1 preserves its nodal set and quadratic energy. Superposing opposite traveling waves can produce a standing wave. Changing boundaries changes the permitted spectrum. Changing the observation can conceal changes in the field.

The useful transferable pattern is a relation among dynamics, constraints, and readout. A persistent visible geometry can coexist with continuing motion, but its invariance does not identify every hidden state or mechanism.

Source notes

\[67\] MIT OpenCourseWare, 8.03SC, Lecture 9 typed notes (Fall 2016), selected continuum wave equation, separation, boundary selection, and orthogonality. Its worked boundary example is fixed/free; the two-fixed-end derivation here declares different endpoints. <https://ocw.mit.edu/courses/8-03sc-physics-iii-vibrations-and-waves-fall-2016/e4278fad9bdd90bc05f163fd7f670f65_MIT8_03SCF16_Lec9.pdf>

\[68\] MIT OpenCourseWare, 8.03SC, Lecture 13 typed notes (Fall 2016), selected dispersion, neighboring-wave envelope, and phase/group definitions. The trigonometric identity and examples above are written and checked explicitly. <https://ocw.mit.edu/courses/8-03sc-physics-iii-vibrations-and-waves-fall-2016/432d23acf0bce355921a8b9a4eefb0b6_MIT8_03SCF16_Lec13.pdf>

\[69\] S. J. D. D’Alessio, Forced free vibrations of a square plate (2021), selected mathematical formulation, thin-plate assumptions, and free-edge conditions. The simply supported sine family here is a different declared boundary problem; no replication of the article’s experiment or numerical scheme is claimed. <https://link.springer.com/article/10.1007/s42452-020-04062-6>

\[70\] Harvard Natural Sciences Lecture Demonstrations, Chladni Plates, selected demonstration description and operation. Used for ordinary nodal accumulation, not a complete grain-transport model or a new experiment. <https://sciencedemonstrations.fas.harvard.edu/presentations/chladni-plates>

\[71\] The Feynman Lectures on Physics, Volume II, §20-1, selected Maxwell equations and free-space field propagation. Existing note 65 is also revisited for Tong’s waves notes, selected §4.4.4 on linear adiabatic sound about a resting uniform fluid. Neither is an identification of mechanical displacement with electromagnetic field. <https://www.feynmanlectures.caltech.edu/II_20.html>
