[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 566](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=566) · [Previous](chapter-77.md) · [Next](chapter-79.md)

# CHAPTER 78 Hydrogen: Quantum Binding and Internal Structure

Hydrogen brings several relations into one physical system: opposite electric charges, a bound relative state, a composite proton, and coupled spins. Each relation concerns a particular observable or level of description. Their coexistence does not make them interchangeable.

Begin with neutral protium: one electron and one proton, with no neutron in the nucleus. The first task is to explain atomic binding. Explaining the proton’s own internal structure is a further task, with a different interaction and state space.

<a name="section-78-1"></a>

## 78.1 Declare the Atomic Approximation

Let the electron have charge $-e$ and mass $m_{e}$, and the proton charge $+e$ and mass $m_{p}$, with $e,m_{e},m_{p}>0$. The electron is treated as elementary; the proton is initially represented by a point particle carrying its mass and charge. Its composite structure is deliberately omitted from this first atomic model.\[57,59\]

Assume an isolated, nonrelativistic system with instantaneous Coulomb interaction. Initially omit spin-dependent, relativistic, radiative, finite-proton-size, and external-field corrections. The model will supply leading binding energies and spatial states, rather than precision spectroscopy.\[55\]

Here $\kappa=k_{e}e^{2}=e^{2}/(4\pi\varepsilon_{0})>0$ denotes the positive coupling magnitude; the attractive potential is $-\kappa/r$. Thus $\kappa$ has units J·m. Positive inertial masses remain part of the model even when an energy or charge is negative.

<a name="section-78-2"></a>

## 78.2 Separate Translation from Internal Motion

**[Definition 78.2.1](chapter-78.md#section-78-2).** Define $M=m_{e} + m_{p}$, the center of mass $\mathbf R$, relative position $\mathbf r$, and reduced mass $\mu$ by

$$
\mathbf R=\frac{m_e\mathbf r_e+m_p\mathbf r_p}{M},
\qquad
\mathbf r=\mathbf r_e-\mathbf r_p,
\qquad
\mu=\frac{m_em_p}{m_e+m_p}.
$$

With $r=|\mathbf r|$, the quantum Hamiltonian separates:

$$
H_{\mathrm{total}}
=-\frac{\hbar^2}{2M}\nabla_R^2+H,
\qquad
H=-\frac{\hbar^2}{2\mu}\nabla_{\mathbf r}^2-\frac{\kappa}{r}.
$$

**[Result 78.2.2](chapter-78.md#section-78-2).** The change of variables cancels the mixed kinetic derivatives and uses $1/\mu=1/m_{e}+1/m_{p}$. A bound internal state can therefore accompany a freely translating center of mass. Binding the relative coordinate does not fix the atom’s position in space.

The relative Hamiltonian uses the reduced mass, rather than assuming an infinitely heavy proton.\[55\] If $a_{0}=\hbar^{2}/(m_{e}\kappa)$ is the conventional electron-mass Bohr radius, the finite-mass length will be $a_{H}=\hbar^{2}/(\mu\kappa)=a_{0}(1+m_{e}/m_{p})$. These lengths are close, but not identical.

<a name="section-78-3"></a>

## 78.3 A Quantum State and a Binding Threshold

The spatial pure state is a normalized wavefunction $\psi$ in $L^{2}(\mathbb{R}^{3})$, with $\int|\psi|^{2}d^{3}r=1$. Its units are $\mathrm{m}^{-3/2}$. Use the standard self-adjoint Coulomb Hamiltonian and its finite-energy quadratic-form domain; the singular potential is handled within this operator problem. No finite point-charge self-energy is assigned.

The state evolves according to $i\hbar\partial_t\psi=H\psi$. An energy eigenfunction $\varphi$ with $H\varphi=E\varphi$ gives $\psi(\mathbf r,t)=\exp(-iEt/\hbar)\varphi(\mathbf r)$, so its probability density is time independent. Such a state is stationary in this sense; it does not specify a classical particle trajectory.\[31,55\]

Choose zero internal energy at the threshold of an infinitely separated electron and proton at rest relative to each other. Normalizable eigenstates below this threshold are bound. The Coulomb operator has discrete negative levels and a scattering continuum beginning at zero.

An excited bound eigenstate is also stationary in the isolated model. A superposition of bound eigenstates can instead have a changing density. Bound, stationary, and lowest energy consequently require different tests.

<a name="section-78-4"></a>

## 78.4 Derive a Finite Spatial Scale

Consider normalized exponential states of width $a>0$:

$$
\psi_a(\mathbf r)=\frac{e^{-r/a}}{\sqrt{\pi a^3}}.
$$

Using $\int_{0}^\infty r^{n}e^{-\beta r}\,dr=n!/\beta^{n+1}$ for integers $n\geq0$ and $\beta>0$, direct integration gives normalization, $\langle1/r\rangle=1/a$, and $\int|\nabla\psi_{a}|^{2}\,d^{3}r=1/a^{2}$. Hence

$$
\langle K\rangle_a=\frac{\hbar^2}{2\mu a^2},
\qquad
\langle U\rangle_a=-\frac{\kappa}{a},
\qquad
E(a)=\frac{\hbar^2}{2\mu a^2}-\frac{\kappa}{a}.
$$

The shrinking state has increasing kinetic energy proportional to $a^{-2}$, while the attractive contribution scales as $-a^{-1}$. The localization cost eventually dominates. This is a consequence of the quantum kinetic operator, rather than an added fundamental repulsive interaction.\[56\]

Setting $dE/da=0$ yields

$$
a_H=\frac{\hbar^2}{\mu\kappa},
\qquad
E_1=-\frac{\mu\kappa^2}{2\hbar^2}.
$$

Indeed, with $s=a/a_{H}$,

$$
\frac{E(a)}{|E_1|}+1
=\frac{1}{s^2}-\frac{2}{s}+1
=\frac{(s-1)^2}{s^2}\ge0.
$$

The equality at $a=a_{H}$ proves a minimum within this family. At that width, $\langle K\rangle=|E_{1}|$ and $\langle U\rangle=-2|E_{1}|$, so $2\langle K\rangle+\langle U\rangle=0$. The total energy is negative, not zero. The width derivative also concerns a comparison among states; it is not a vanishing Coulomb force at one separation.

<!-- FIGURE_INSERT_BEGIN 49 -->

<a name="figure-49"></a>

### Figure 49. Attraction and localization together select a finite scale

<img src="../images/plate-49.svg" alt="Figure 49. Attraction and localization together select a finite scale. The full reading and scope follow this plate.">

The Coulomb potential favors smaller width, but the quantum kinetic term grows faster as width shrinks. The combined energy has a finite minimizing width in the normalized exponential trial family. $$ s=\frac{a}{a_H}>0,\quad \frac{\langle K\rangle}{|E_1|}=s^{-2},\qquad \frac{\langle U\rangle}{|E_1|}=-2s^{-1},\qquad \frac{E(a)}{|E_1|}=s^{-2}-2s^{-1}. $$

**Reading the figure.** The negative potential contribution keeps decreasing toward smaller $a$, but the positive kinetic contribution diverges more quickly. The total reaches $E_1$ at $a_H$, then approaches the binding threshold $0$ from below at large width.

**Scope.** Chapter 78.4–78.5: isolated, nonrelativistic electron–proton Coulomb model, reduced mass $\mu$, and $\kappa=k_e e^2$. The plotted minimization is over exponential trial states; this book separately proves a global lower bound for the ideal Coulomb Hamiltonian.

\[Drawing: see [Figure 49](chapter-78.md#figure-49) in the PDF.\]

<!-- FIGURE_INSERT_END 49 -->

<a name="section-78-5"></a>

## 78.5 Prove the Lower Bound Beyond the Trial Family

A minimum among exponential states alone would not exclude a lower energy in another spatial shape. For normalized wavefunctions with the required regularity and decay, expand the following square:

$$
\langle H\rangle_\psi
=E_1+\frac{\hbar^2}{2\mu}
\int_{\mathbb R^3}
\left|\nabla\psi+\frac{\widehat{\mathbf r}}{a_H}\psi\right|^2d^3r.
$$

The cross term uses $\operatorname{div}(\widehat{\mathbf r})=2/r$ for $r>0$. Integration by parts turns it into $-(2/a_{H})\langle1/r\rangle$. The boundary contributions vanish with the appropriate origin limit and decay at infinity; the identity extends to the usual Coulomb form domain. Using $\kappa=\hbar^{2}/(\mu a_H)$, the expanded expression is exactly the kinetic-plus-potential expectation.

**[Result 78.5.1](chapter-78.md#section-78-5).** The square is nonnegative, proving $\langle H\rangle\geq E_{1}$ throughout that domain. Equality requires $\nabla\psi=-\widehat{\mathbf r}\psi/a_{H}$, whose normalized spatial solution is $\psi_{a_H}$ up to an overall phase. This proves the ground-state lower bound across the model’s state space.

The eigenvalue equation can also be checked directly: for $r>0$, $\nabla^{2}e^{-r/a}=(a^{-2}-2/(ar))e^{-r/a}$. At $a=a_{H}$ the remaining $1/r$ coefficient cancels, leaving $H\psi_{a_H}=E_{1}\psi_{a_H}$.

This is an energy minimum over normalized quantum states. Chapter 77’s action stationarity compares trajectories using another functional and another admissible class. The present minimum follows from the displayed lower-bound identity.

<a name="section-78-6"></a>

## 78.6 Size, Stationarity, and Zero Mean Momentum

For the spatial ground state,

$$
|\psi(\mathbf r,t)|^2=\frac{e^{-2r/a_H}}{\pi a_H^3},
\qquad
P(r)=\frac{4r^2}{a_H^3}e^{-2r/a_H},
\qquad
\int_0^\infty P(r)\,dr=1.
$$

The density per volume is largest at $r=0$. The shell density $P(r)$, whose units are m⁻¹, includes the spherical-volume factor and is largest at $r=a_{H}$. Its mean separation is $3a_H/2$. A single point has zero probability under this continuous distribution, and the atom has no hard boundary at $a_{H}$.

The real 1s spatial wavefunction has zero probability current $\mathbf j=(\hbar/\mu)\operatorname{Im}(\psi^{*}\nabla\psi)$ and zero orbital angular momentum. Nevertheless,

$$
\langle\mathbf p\rangle=0,
\qquad
\langle\mathbf p^2\rangle=\frac{\hbar^2}{a_H^2}>0.
$$

Zero current or mean momentum therefore does not imply zero kinetic energy. Spherical symmetry can likewise make the mean force vector vanish while the attractive interaction remains present. These are expectation-value statements, rather than forces canceling on an electron at a chosen point of a classical orbit.

The characteristic length is about $5.3\times10^{-11}\,\mathrm{m}$ and the leading ionization scale about 13.6 eV.\[55,56\] NIST’s hydrogen listing gives 13.5984 eV and a 1s ground configuration.\[58\] The rounded agreement identifies the physical scale; the stated leading Hamiltonian does not reproduce every precision correction.

<a name="section-78-7"></a>

## 78.7 Levels, Transitions, and Spectra

The spin-independent Coulomb bound levels are

$$
E_n=-\frac{\mu\kappa^2}{2\hbar^2n^2},
\qquad n=1,2,\ldots.
$$

The orbital states can be labeled by $n$, $\ell=0,\ldots,n-1$, and $m_{\ell}=-\ell,\ldots,\ell$. Their orbital degeneracy at fixed $n$ is $\sum_{\ell=0}^{n-1}(2\ell+1)=n^2$, before adding spin and the omitted corrections.\[55\]

The $n=2$ to $n=1$ energy gap is $3|E_{1}|/4$, about 10.2 eV. For an allowed one-photon transition, the photon energy equals the gap, $h\nu=\hbar\omega=E_{\mathrm{initial}} - E_{\mathrm{final}}$. Energy levels alone do not determine which lines appear or their intensities and widths: coupling, selection rules, preparation, and available final states also matter.

The isolated Coulomb Hamiltonian has no radiation field into which an excited state can emit. Adding that coupling changes the dynamical account. Stationarity under the isolated Hamiltonian consequently does not establish immunity to decay in the enlarged system.

<a name="section-78-8"></a>

## 78.8 Add the Spins with a Specified Coupling

The electron and proton each have spin 1/2. Within the electronic 1s level, a leading effective hyperfine interaction is

$$
H_{\mathrm{hf}}=\frac{A}{\hbar^2}\mathbf S_e\cdot\mathbf S_p,
\qquad A>0.
$$

Here $A$ has energy units. This is an additional effective interaction, not a derivation of $A$ from proton structure. Put $\mathbf F=\mathbf S_{e} + \mathbf S_{p}$. Since $\mathbf S_{e}^{2}=\mathbf S_{p}^{2}=3\hbar^{2}/4$, the identity $\mathbf S_{e}\cdot \mathbf S_{p}=(\mathbf F^{2}-\mathbf S_{e}^{2}-\mathbf S_{p}^{2})/2$ gives a singlet with total-spin quantum number $F=0$ and shift $-3A/4$, and a three-dimensional triplet sector with $F=1$ and shift $+A/4$.

Their separation is $A$. The transition between these 1s hyperfine levels produces the approximately 21-centimeter hydrogen line.\[56\] It concerns a much smaller splitting within the electronic level, rather than its approximately 13.6 eV ionization energy. The coefficient $A$ and precise transition frequency require further physical input.

<a name="section-78-9"></a>

## 78.9 Opposite Outcomes Do Not Specify the Joint State

Use basis $\lvert\uparrow\rangle,\lvert\downarrow\rangle$ and Pauli matrices

$$
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},
\qquad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

Each spin operator is $\hbar/2$ times its corresponding Pauli operator. In a tensor product $O_{e}\otimes O_{p}$, the first factor acts on the electron spin and the second on the proton spin. Define

$$
|s\rangle=\frac{|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle}{\sqrt2},
\qquad
|t_0\rangle=\frac{|\uparrow\downarrow\rangle+|\downarrow\uparrow\rangle}{\sqrt2},
\qquad
\rho_{\mathrm{mix}}=
\frac{|\uparrow\downarrow\rangle\langle\uparrow\downarrow|
+|\downarrow\uparrow\rangle\langle\downarrow\uparrow|}{2}.
$$

All three preparations have individual spin marginals $I/2$ and opposite $z$ outcomes. Their transverse correlations and interaction energies differ:

| Joint preparation  | $\langle Z\otimes Z\rangle$ | $\langle X\otimes X\rangle$ | $\langle H_{\mathrm{hf}}\rangle$ |
|--------------------|-----------------------------|-----------------------------|----------------------------------|
| Singlet            | −1                          | −1                          | $-3A/4$                          |
| Incoherent mixture | −1                          | 0                           | $-A/4$                           |
| Triplet $t_{0}$    | −1                          | +1                          | $+A/4$                           |

The singlet has total spin zero; the triplet $t_{0}$ has total spin one with zero $z$ projection. The mixture has no single sharp energy for this coupling. The common local marginals and one-axis opposition therefore do not determine the joint preparation or its energy. This is the same structural question raised by EX11’s joint-state comparison.\[34\]

The signs of measured spin components concern a chosen axis. They neither reverse electric charge nor turn either constituent into an antiparticle. Spin direction and magnetic-moment direction also require their own relation; they should not be identified through arrows alone.

<a name="section-78-10"></a>

## 78.10 Descend Into the Proton

The point-proton approximation used above takes $m_{p}$ and charge $+e$ as inputs. A proton is itself composite. Its valence content is uud, accompanied by quark–antiquark sea and gluon contributions. This describes a quantum system, rather than three stationary beads.\[57\]

Quantum chromodynamics governs the strong interaction of quarks and gluons. Color charge has its own structure, with three fundamental color labels; it is not an alternative name for positive and negative electric charge.\[57,59\]

Thus QCD helps explain the proton whose mass and charge enter the atomic calculation. It does not replace the leading electron–proton Coulomb binding with a strong-force atomic bond. Nor does the atomic width calculation derive proton confinement. The relevant Hamiltonian, degrees of freedom, and observables have changed.

Protium has only one nucleon in its nucleus. There is consequently no proton–neutron nuclear binding problem in that nucleus. Other isotopes introduce additional nuclear structure. Finite proton size also supplies corrections beyond the point-proton atomic model; its measured charge radius is a different observable from the atom’s relative-position distribution.

<a name="section-78-11"></a>

## 78.11 Place Weak Transformations at Their Own Level

Weak interactions permit processes such as neutron beta decay, $n\to p+e^{-}+\bar{\nu}_{e}$, changing particle content through an allowed reaction channel.\[57\] They also include neutral-current processes. The names strong and weak therefore identify interactions with different structures and roles, rather than opposite values of one scalar force.

A proposed transformation requires initial and final states, conserved quantities, available energy, and the relevant coupling. The existence of a weak interaction does not by itself establish that a chosen atom can spontaneously decay through a proposed channel. No weak decay rate or threshold is calculated here.

In particular, the atomic ground-state scale was obtained without a weak outward force balancing Coulomb attraction. Its derivation used the electromagnetic potential, quantum kinetic operator, and the stated positive reduced mass.

<a name="section-78-12"></a>

## 78.12 Retain the Type of Each Relation

The electron and proton are both matter particles; the positron is the electron’s antiparticle.\[46\] Exchanging electron and proton changes unequal masses and internal structures as well as charge labels. Reversing one scalar sign does not specify that species transformation.

Several distinctions can now be recorded together:

| Relation                     | Declared test                                      |
|------------------------------|----------------------------------------------------|
| Charge neutrality            | $q_{e} + q_{p}=0$                                  |
| Bound relative eigenstate    | Normalizable state below the separated threshold   |
| Stationary eigenstate        | Evolution by an overall energy phase               |
| Spatial ground state         | Attainment of the Hamiltonian’s lower bound        |
| Singlet versus triplet       | Total-spin sector and specified joint correlations |
| Particle versus antiparticle | Species conjugation with its quantum numbers       |

A separated electron–proton pair is neutral too, so neutrality alone does not establish binding. A negative binding energy refers to an energy zero; it does not imply negative inertial mass or probability. Hypothetical negative inertial mass would require a different declared model and kinetic account. It is not represented by changing the energy reference here.

Hydrogen therefore provides a network of precisely different relations: additive cancellation, spectral binding, variational localization, stationary evolution, and quantum spin correlation. A transfer to another subject must preserve the relevant variables and operations before using any shared vocabulary of opposition or balance.

Source notes

\[55\] B. Zwiebach, MIT 8.06 Quantum Physics III, [Chapter 2](chapter-2.md), Hydrogen Fine Structure (2018), selected §2.1 review: reduced-mass Coulomb Hamiltonian, spatial spectrum, normalized 1s state, and omitted corrections. The width integrals and lower-bound identity are derived explicitly here. <https://ocw.mit.edu/courses/8-06-quantum-physics-iii-spring-2018/439fc15f7ed10dd76c69dc3f7fea600e_MIT8_06S18ch2.pdf>

\[56\] J. Branson, UC San Diego, “Estimate the Hydrogen Ground State Energy” and “Splitting of the Hydrogen Ground State” (2013), selected localization, zero orbital-angular-momentum, spin-coupling, and approximate hyperfine-transition passages. The first page’s heuristic estimate is supplemented by the explicit expectation and lower-bound calculations here; no precision hyperfine constant is computed. <https://quantummechanics.ucsd.edu/ph130a/130_notes/node98.html> <https://quantummechanics.ucsd.edu/ph130a/130_notes/node361.html>

\[57\] US Department of Energy, DOE Explains pages on protons, quantum chromodynamics, and the weak force, selected valence/sea composition, strong-interaction, color, and weak-process explanations. Protium is specified explicitly; simplified absolute stability or all-isotope statements are not adopted. <https://www.energy.gov/science/doe-explainsprotons> <https://www.energy.gov/science/doe-explainsquantum-chromodynamics> <https://www.energy.gov/science/doe-explainsthe-weak-force>

\[58\] NIST, “Holdings for Hydrogen,” selected 1s configuration and 13.5984 eV ionization listing. Used for the rounded physical scale, not a fit of precision constants or a complete spectroscopy dataset. <https://physics.nist.gov/cgi-bin/Ionization/atom.php?element=H>

\[59\] CERN, “The Standard Model,” selected matter-category, color, and force-carrier descriptions. Historical Higgs-status wording and broad simplified summaries elsewhere are outside this use. Existing note 46 supplies the selected positron definition; notes 31 and 34 retain the earlier state and entanglement framework. <https://home.cern/science/physics/standard-model/>
