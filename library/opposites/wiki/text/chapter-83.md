[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 608](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=608) · [Previous](chapter-82.md) · [Next](chapter-84.md)

# CHAPTER 83 Resonance: Coupling, Driving, and Loss

A natural mode specifies a possible motion. Resonance concerns how a system responds when something drives it. The response depends on the coupling, the driving history, the losses, and the quantity being observed. Matching a frequency does not by itself specify an interaction.

The elementary oscillator makes these dependencies calculable. It also separates quantities often compressed into one word: natural frequency, damped oscillation frequency, displacement-response peak, absorbed-power peak, and bandwidth.

<a name="section-83-1"></a>

## 83.1 Identify the Complete Interaction

Concepts · [Resonance](appendix-i.md#term-resonance)

Before assigning a resonance, identify the following elements:

| Element              | Required specification                                                        |
|----------------------|-------------------------------------------------------------------------------|
| Target               | Object, material state, mode, or transition                                   |
| Carrier and coupling | Force, pressure, electric or magnetic field, or another specified interaction |
| Drive                | Actual input amplitude, frequency, phase, duration, and spatial distribution  |
| Loss                 | Dissipation or other processes removing the selected excitation               |
| Readout              | Quantity sensed, sensor coupling, and measurement bandwidth                   |

A mode may exist but receive no projected force from a particular drive. It may also be excited while a sensor placed at its node sees no displacement. Input coupling and output observation are separate conditions.

The string example already supplies one test: a uniform transverse force has zero overlap with every even-numbered fixed-end mode. Tuning that force to the corresponding natural frequency does not change the zero overlap in the ideal linear model.

<a name="section-83-2"></a>

## 83.2 Declare a One-Mode Linear Model

Concepts · [Resonance](appendix-i.md#term-resonance)

Let $x$ be a displacement coordinate with effective mass $m>0$, stiffness $k>0$, and viscous damping coefficient $c>0$. Choose the drive’s phase origin so its effective force amplitude $F_{d}\geq0$ appears as

$$
m\ddot x+c\dot x+kx=F_d\cos(\Omega t),
\qquad
\omega_0=\sqrt{\frac{k}{m}},
\qquad
\gamma=\frac{c}{m}.
$$

Here $m$ has units kg, $k$ has units N/m, $c$ has units kg/s, and $F_{d}$ has units N. Both $\Omega$ and $\omega_{0}$ are angular frequencies; ordinary frequency is angular frequency divided by $2\pi$. The rate $\gamma$ has units s⁻¹.

For a simple linear projection one may write $F_{d}=|g|F_{0}$, where $g$ is a dimensionless coupling factor. A negative $g$ adds a phase reversal; $g=0$ leaves only any free transient. A voltage source requires an actual transducer and its conversion law before it becomes this mechanical force.

The model describes one isolated linear mode over a regime where its coefficients are adequate. Frequency-dependent actuation, nonlinear restoring forces, or interactions with nearby modes can change the observed response.\[72\]

<a name="section-83-3"></a>

## 83.3 Derive the Forced Amplitude and Phase

Concepts · [Resonance](appendix-i.md#term-resonance)

For $F_{d}>0$, use the complex representation $x_{s}(t)=\operatorname{Re}[Xe^{i\Omega t}]$. Substitution turns the differential equation into

$$
(k-m\Omega^2+ic\Omega)X=F_d,
\qquad
\chi(\Omega)=\frac{X}{F_d}
=\frac{1}{k-m\Omega^2+ic\Omega}.
$$

The susceptibility $\chi$ has units m/N. Writing $X=Ae^{-i\varphi}$ gives

$$
x_s(t)=A\cos(\Omega t-\varphi),
\qquad
A=\frac{F_d}{\sqrt{(k-m\Omega^2)^2+c^2\Omega^2}},
\qquad
\varphi=\operatorname{atan2}(c\Omega,k-m\Omega^2).
$$

The two-argument phase keeps the correct quadrant. For positive drive frequency, displacement lags the force: near the low-frequency limit the lag approaches zero, at $\Omega=\omega_{0}$ it is $\pi/2$, and at high frequency it approaches $\pi$.

This is a particular periodic solution. The complete motion also contains a free transient fixed by the initial displacement and velocity. With the stated positive damping it decays; the forced response does not appear instantaneously when the drive is switched on.

<a name="section-83-4"></a>

## 83.4 Locate the Displacement-Response Peak

Concepts · [Resonance](appendix-i.md#term-resonance)

**[Result 83.4.1](chapter-83.md#section-83-4).** Assume $F_{d}>0$ and hold it fixed while sweeping $\Omega\geq0$. Maximizing $A$ is equivalent to minimizing its squared denominator. Differentiation gives

$$
\frac{d}{d\Omega}
\left[(k-m\Omega^2)^2+c^2\Omega^2\right]
=2\Omega\left(2m^2\Omega^2+c^2-2mk\right).
$$

Hence a positive-frequency displacement maximum exists only when $c^{2}<2mk$, and then

$$
\Omega_A^2=\frac{k}{m}-\frac{c^2}{2m^2}
=\omega_0^2-\frac{\gamma^2}{2}.
$$

Otherwise the displacement amplitude is largest at the zero-frequency end of this comparison. A positive-frequency peak must not be supplied by a formula whose squared frequency is negative.

At weak damping, $\Omega_{A}$ is close to $\omega_{0}$. They are nevertheless different quantities. The damped free oscillation frequency derived below is different again.

<a name="section-83-5"></a>

## 83.5 Follow the Energy Into the Response

**[Definition 83.5.1](chapter-83.md#section-83-5).** Define mechanical energy $E=m\dot{x}^{2}/2+kx^{2}/2$. Multiplying the equation of motion by $\dot{x}$ yields

$$
\dot E=F_d\cos(\Omega t)\dot x-c\dot x^2.
$$

The source supplies mechanical power and damping converts it into internal energy or transfers it to the modeled loss environment. In the periodic state, average stored energy is stationary, so average input and loss agree:

$$
\overline P
=\frac{c\Omega^2A^2}{2}
=\frac{F_d^2c\Omega^2}
{2\left[(k-m\Omega^2)^2+c^2\Omega^2\right]}.
$$

For this constant-force-amplitude model, absorbed power is maximal at $\Omega=\omega_{0}$, with $\bar{P}_{\max}=F_{d}^{2}/(2c)$. It does not peak at $\Omega_{A}$. The measured quantity determines which response curve is being maximized.\[72\]

At $\Omega=\omega_{0}$, displacement lags the force by a quarter cycle, so velocity is in phase with the force. This phase relation allows continuing positive mean energy input. A large maintained oscillation does not remove the source or its energy budget.

<a name="section-83-6"></a>

## 83.6 Define the Bandwidth Before Using It

Use the full width at half maximum of the absorbed-power curve, with $F_{d}>0$ constant. The half-maximum condition reduces to

$$
(\omega_0^2-\Omega^2)^2=\gamma^2\Omega^2.
$$

Its two positive solutions are

$$
\Omega_\pm
=\frac{\sqrt{4\omega_0^2+\gamma^2}\pm\gamma}{2},
\qquad
\Delta\Omega_P=\Omega_+-\Omega_-=\gamma.
$$

This power-width identity is exact within the declared model. In Hz the width is $\Delta f_P=\gamma/(2\pi)$. A width defined from displacement amplitude, squared displacement, or another observable need not be identical. Their familiar near-resonance approximations require their own damping regime.

The corresponding quality parameter is

$$
Q=\frac{m\omega_0}{c}
=\frac{\omega_0}{\gamma}
=\frac{\omega_0}{\Delta\Omega_P}.
$$

It is dimensionless. The rate convention is explicit: $\gamma=c/m$, while the amplitude-decay rate is $\gamma/2$. If another author assigns $\gamma$ to the latter, the displayed factors change. Center frequency, width, and $Q$ are related but not interchangeable.

<!-- FIGURE_INSERT_BEGIN 54 -->

<a name="figure-54"></a>

### Figure 54. A narrower resonance retains a longer decay

<img src="../images/plate-54.svg" alt="Figure 54. A narrower resonance retains a longer decay. The full reading and scope follow this plate.">

The width of a driven power response and the time scale of its undriven amplitude envelope measure different features of one linear damped oscillator, connected through its damping rate. $$ m\ddot x+c\dot x+kx=F_d\cos\Omega t,\qquad \gamma=\frac{c}{m},\quad \omega_0=\sqrt{k/m},\quad \Delta\Omega_P=\gamma,\quad \tau_A=\frac{2}{\gamma}. $$

**Reading the figure.** At $\omega_0=1\,\mathrm{rad/s}$ and $\gamma=0.1\,\mathrm{s}^{-1}$, the full width at half maximum of absorbed power is $0.1\,\mathrm{rad/s}$; after the drive stops, the free amplitude envelope drops by $e^{-1}$ in $20\,\mathrm{s}$.

**Scope.** Chapter 83.5–83.8: a one-mode, linear viscously damped oscillator with constant drive amplitude; the example uses $m=1\,\mathrm{kg}$, $k=1\,\mathrm{N/m}$, $c=0.1\,\mathrm{kg/s}$, and underdamped free motion. Displacement-response width is a different observable.

\[Drawing: see [Figure 54](chapter-83.md#figure-54) in the PDF.\]

<!-- FIGURE_INSERT_END 54 -->

<a name="section-83-7"></a>

## 83.7 Relate Width to Ring-Down

After the drive stops, an underdamped oscillator, $\gamma<2\omega_{0}$, has

$$
x(t)=Ce^{-\gamma t/2}\cos(\omega_dt+\theta),
\qquad
\omega_d=\sqrt{\omega_0^2-\frac{\gamma^2}{4}}.
$$

Its amplitude-envelope $e$-folding time is

$$
\tau_A=\frac{2}{\gamma}
=\frac{2Q}{\omega_0},
\qquad
\Delta\Omega_P\tau_A=2.
$$

At fixed $\omega_{0}$, reducing this damping narrows the power response and lengthens the amplitude decay. The squared-amplitude envelope decays as $e^{-\gamma t}$. For weak damping, cycle-averaged mechanical energy follows that decay to leading order; the exact instantaneous law remains $\dot{E}=-c\dot{x}^{2}$.

Critical and overdamped cases have different free-motion forms and no oscillatory ring-down frequency. Even within the underdamped region, $\sqrt{2}\omega_{0}\leq \gamma<2\omega_{0}$ has oscillatory free decay but no positive-frequency displacement peak. “It rings” and “its displacement response has a resonance maximum” are different tests.

If additional environmental or sensor coupling contributes positive damping, $c$ is the total coefficient relevant to the observed response. A sharper isolated mode does not guarantee the same $Q$ after it is attached to a measurement apparatus.

<a name="section-83-8"></a>

## 83.8 Calculate One Response with Its Conventions Visible

Choose assigned values $m=1$ kg, $k=1$ N/m, $c=0.1$ kg/s, and $F_{d}=0.001$ N. These give $\omega_{0}=1$ rad/s, $\gamma=0.1$ s⁻¹, and $Q=10$.

| Quantity                                | Value in the assigned model          |
|-----------------------------------------|--------------------------------------|
| Displacement-response peak $\Omega_{A}$ | $\sqrt{0.995} \approx0.99750$ rad/s  |
| Absorbed-power peak                     | 1 rad/s                              |
| Free oscillation frequency $\omega_{d}$ | $\sqrt{0.9975} \approx0.99875$ rad/s |
| Power full width $\Delta\Omega_P$       | 0.1 rad/s, or about 0.01592 Hz       |
| Amplitude $e$-folding time $\tau_{A}$   | 20 s                                 |

At $\Omega=\omega_{0}$, $A=F_{d}/(c\omega_{0})=0.01$ m and the mean absorbed power is $5\times10^{-6}$ W. The mechanical energy is then constant through the cycle at $5\times10^{-5}$ J, while power is continuously supplied and dissipated. The assigned drive is a model input, not a claim about the range of a particular physical spring.

Changing only $c$ to 1.6 kg/s gives $\gamma=1.6$ s⁻¹ and $\omega_{d}=0.6$ rad/s. Free motion still oscillates, yet $\Omega_{A}^{2}=-0.28$ s⁻², so no positive-frequency displacement maximum exists. The relevant inequalities, not a single resonance label, determine the conclusion.

<a name="section-83-9"></a>

## 83.9 Keep Passive Resonance Separate from Sustained Generation

The formal periodic amplitude at $\Omega=\omega_{0}$ grows as $1/c$ when $c$ is reduced. At exactly $c=0$, however, there is no bounded resonant periodic steady state. For an initially resting ideal oscillator,

$$
x(t)=\frac{F_d}{2m\omega_0}\,t\sin(\omega_0t).
$$

Energy accumulates from the source over time. An unbounded steady-response limit is not an instantaneous infinite displacement or energy creation. Physical range limits or nonlinearities require their actual model.

Feedback also changes the problem. A force $-d\dot{x}$ with $d>0$ increases effective damping to $c+d$; a force $+d\dot{x}$ reduces it to $c-d$. If $d>c$, the linear model is unstable. A bounded self-oscillation requires additional amplitude-limiting dynamics and a source. A stable passive resonator does not generate continuing motion from exactly zero input and zero state.

For comparison with a resonant filter, the normalized force-to-damping-force response has transfer function

$$
H(s)=\frac{cs}{ms^2+cs+k}
=\frac{\gamma s}{s^2+\gamma s+\omega_0^2}.
$$

Here $s$ is the Laplace variable, with units s⁻¹. This is an ideal band-pass form sharing the oscillator’s poles. Its numerator differs from displacement susceptibility, so its response maximum need not be the displacement maximum. The observed variable belongs to the transfer law.

<a name="section-83-10"></a>

## 83.10 Connect Synthesis to Physical Measurement

A synthesizer or signal generator can supply a controlled waveform. An amplifier and suitable transducer must turn it into the target’s actual force or field. A sensor then measures the response. Holding source voltage constant need not hold $F_{d}$ constant across frequency, so the actuator’s response can matter to a measured sweep.

Resonant ultrasound spectroscopy supplies a concrete example: a sample is driven and sensed with piezoelectric transducers, and its mechanical spectrum depends on geometry, density, and elastic properties.\[73\] A measured peak is part of that complete excitation-and-readout arrangement.

Phase-sensitive detection gives another direct connection to synthesis operations. For a calibrated sinusoidal readout $x=A \cos(\Omega t-\varphi)$, multiply by unit references $\cos(\Omega t)$ and $\sin(\Omega t)$, then average away the twice-frequency terms:

$$
I_{\mathrm{det}}=\frac{A}{2}\cos\varphi,
\qquad
Q_{\mathrm{det}}=\frac{A}{2}\sin\varphi,
\qquad
A=2\sqrt{I_{\mathrm{det}}^2+Q_{\mathrm{det}}^2}.
$$

The phase is $\operatorname{atan2}(Q_{\mathrm{det}},I_{\mathrm{det}})$ with this convention. These detector outputs are distinct from the resonator’s quality factor $Q$. Practical gains and RMS conventions require calibration. Multiplication and low-pass filtering implement the mathematical operation; nearby signals and noise are limited by the detector’s finite bandwidth.\[75\]

Detector bandwidth and the sample’s physical linewidth are separate. Changing a readout filter does not by itself change the sample’s damping coefficient. Frequency, phase, amplitude, and temporal settling must be attached to the relevant subsystem.

<a name="section-83-11"></a>

## 83.11 A Material Does Not Have One Universal Tone

A whole string, plate, or crystal has collective modes determined by its dimensions, supports, and material properties. Different objects made from the same element can have different mechanical spectra. Atomic and molecular spectroscopy concerns other states and coupling mechanisms.

For excitation from a lower level $E_{a}$ to a higher level $E_{b}$, frequency satisfies $hf=E_{b} - E_{a}$. Which transitions can be driven also depends on the relevant field, transition strength, and state. The NIST Atomic Spectra Database accordingly provides many energy levels, spectral lines, and available transition probabilities for atoms and ions.\[74\]

An audible pressure wave and an electromagnetic field at the same numerical frequency are different inputs. Excitation requires a physical channel that couples to the selected degree of freedom. Frequency matching alone neither converts sound into an arbitrary atomic transition nor uniquely identifies a chemical element from one response peak.

The transferable idea is selective interaction under a stated mechanism. Assigning an atom the classical spring’s parameters does not by itself specify a quantum transition. Its spectrum, line shape, and loss mechanisms need their corresponding physical model.

<a name="section-83-12"></a>

## 83.12 What the Resonance Account Preserves

The oscillator connects selectivity and persistence through explicit coefficients. It distinguishes maintaining an excitation from supplying its energy, a mode’s existence from access to it, and a physical response from its measured representation.

Reversing a harmonic force and its resulting displacement changes their signs while preserving the corresponding squared amplitudes and mean dissipated power. Changing damping instead changes the dynamics, width, and decay. These are different operations with different invariants.

A useful receiving-domain comparison must identify its source, coupling, stored quantity, loss, and readout. A familiar rhythm or matching frequency does not supply those relations by itself.

Source notes

\[72\] MIT OpenCourseWare, 8.03SC, Textbook [Chapter 2](chapter-2.md), Forced Oscillation and Resonance, selected §§2.1–2.3: free damping, forced response, phase, power absorption, and power half-widths. The displacement-peak condition, exact bandwidth algebra, examples, and declared rate conventions above are derived explicitly. <https://ocw.mit.edu/courses/8-03sc-physics-iii-vibrations-and-waves-fall-2016/782069da3820fc514c10c26ae0c15b01_MIT8_03SCF16_Text_Ch2.pdf>

\[73\] Universidad de los Andes, Quantum Materials Laboratory, Resonant ultrasound spectroscopy: selected research-group account of geometry/material dependence and drive/pickup transducers. No measured spectrum or elastic inverse problem is reproduced. <https://quantummaterials.uniandes.edu.co/research/resonant-ultrasound-spectroscopy-rus>

\[74\] NIST Atomic Spectra Database, selected description of energy levels, spectral lines, and transition probabilities. No new numerical atomic spectrum or single-frequency material identification is claimed. <https://www.nist.gov/pml/atomic-spectra-database>

\[75\] Stanford Research Systems, Lock-In Amplifier Basics (7 April 2020), selected multiplication, phase-sensitive detection, quadrature, and finite-bandwidth discussion. The unit-reference formulas above state their own amplitude and phase conventions. <https://thinksrs.com/downloads/pdfs/applicationnotes/Lock-In%20Basics.pdf>
