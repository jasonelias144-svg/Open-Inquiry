[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 688](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=688) · [Previous](chapter-92.md) · [Next](chapter-94.md)

# CHAPTER 93 Synthesis: Modulation, Filtering, and Feedback

A synthesizer makes relationships audible by giving them operations, signals, and routes. Adding two oscillator outputs, multiplying them, changing an oscillator’s frequency, and feeding an output back into a circuit produce different systems. The differences can be written down before a patch is built.

This supplies a concrete setting for the theory’s discipline: identify what varies, what acts on it, and what relation the operation establishes. A suggestive pair of words becomes more useful when it leads to a specified transformation and a checkable consequence.

<a name="section-93-1"></a>

## 93.1 Signals, Controls, and Units

**[Definition 93.1.1](chapter-93.md#section-93-1).** A signal is a quantity varying over an index such as time. A control is a role that a quantity plays in an operation. An electrical control voltage is therefore also a signal. Likewise, amplitude gain is a parameter even when its variation is driven at an audible rate. The distinction concerns routing and function; it does not divide the world into mutually exclusive parameter objects and signal objects.\[89\]

An LFO usually supplies relatively slow variation, while an audio oscillator supplies variation intended for an audible result. Moving a modulation rate across this practical division changes the resulting behavior without changing multiplication into a different algebraic operation.

For the following models, $x(t)$ and $y(t)$ have units of volts unless stated otherwise. A normalized control $m(t)$ and gains $a,b,g$ are dimensionless. Multiplying two actual voltages requires a scale factor with units $\mathrm{V}^{-1}$ if the output is to remain a voltage. A real module must specify that scaling and its permitted ranges.

| Operation            | Declared relation                        | What it changes                                  |
|----------------------|------------------------------------------|--------------------------------------------------|
| Mixing               | $y=ax_{1}+bx_{2}$                        | The combined output                              |
| Amplitude modulation | $y=a(t)x$                                | The signal’s gain                                |
| Frequency modulation | $\dot{\varphi}=\omega_{c}+k_{f}m$        | The oscillator’s phase evolution                 |
| Filtering            | $y=\mathcal F[x]$                        | Response according to the filter’s law and state |
| Synchronization      | A specified interaction or reset law     | Relative timing or oscillator evolution          |
| Feedback             | A routed output affects an earlier stage | The equations of the closed system               |

These operations can coexist. The table identifies their roles, not exclusive families of devices.

<a name="section-93-2"></a>

## 93.2 Mixing Preserves the Independent Sources in the Model

Let $x_{1}$ and $x_{2}$ be prescribed signals and form $y=ax_{1}+bx_{2}$ with constant gains. This changes their observed combination. It supplies no term in either source’s equation of motion. Two oscillators can consequently produce beats in a mixer while continuing to run independently.

For equal amplitudes and equal gains, the elementary identity is

$$
A\cos(\omega_1t)+A\cos(\omega_2t)
=2A\cos\!\left(\frac{\omega_1-\omega_2}{2}t\right)
\cos\!\left(\frac{\omega_1+\omega_2}{2}t\right).
$$

The changing envelope is compatible with an ideal linear spectrum containing the two original frequency lines. The identity does not add a third Fourier line at their difference frequency. Multiplication, or a subsequent nonlinearity, requires a different analysis.

With equal routing and timing, adding $x$ and $-x$ gives zero at that summing point. This does not establish silence everywhere in a room: acoustic paths, propagation delays, and positions are additional variables. Nor is sign inversion generally time reversal. The functions $-x(t)$ and $x(-t)$ agree only for signals with the appropriate symmetry.

<a name="section-93-3"></a>

## 93.3 Amplitude Modulation and Ring Modulation

Take a sinusoidal carrier with peak voltage $A>0$ and angular frequency $\omega_{c}$. A dimensionless sinusoidal control produces conventional biased amplitude modulation:

$$
\begin{aligned}
y(t)&=A[1+\mu\cos(\omega_mt)]\cos(\omega_ct)\\
&=A\cos(\omega_ct)
+\frac{\mu A}{2}\cos[(\omega_c+\omega_m)t]
+\frac{\mu A}{2}\cos[(\omega_c-\omega_m)t].
\end{aligned}
$$

Assume $0<\omega_{m}<\omega_{c}$. There is a carrier line and two sidebands, each with peak amplitude $\mu A/2$. For $0\leq \mu\leq1$ the multiplying envelope stays nonnegative. If $\mu>1$, the ideal signed multiplier crosses through zero and reverses the carrier’s sign during part of the cycle; a physical gain element may instead impose another law or limit.

An ideal ring-modulation model removes the constant bias and multiplies the carrier by $\cos(\omega_m t)$. The same identity then gives two sidebands of peak amplitude $A/2$, with no original carrier line. Puckette develops this multiplication relation explicitly.\[89\] Real implementations can introduce leakage and distortion; those require their actual circuit or measurements.

The consequential distinction is addition versus multiplication, and biased versus unbiased multiplication. Calling one input a control does not exempt it from being a signal. Changing its rate changes the frequencies of the products.

<a name="section-93-4"></a>

## 93.4 Frequency Modulation Requires Phase Integration

Let an ideal oscillator output $A \cos\varphi(t)$, with its angular frequency controlled linearly by $m(t)$:

$$
\begin{aligned}
\dot\varphi(t)&=\omega_c+k_fm(t),\\
\varphi(t)&=\varphi_0+\omega_ct+k_f\int_0^t m(u)\,du.\\
m(t)=M\cos(\omega_mt)
\quad&\Longrightarrow\quad
\varphi(t)=\varphi_0+\omega_ct+\beta\sin(\omega_mt),
\qquad \beta=\frac{k_fM}{\omega_m}.
\end{aligned}
$$

Here $\varphi$ is an angle, $\omega_{c}$ and $\omega_{m}$ are in rad/s, and $k_{f}$ converts one control unit into rad/s. The modulation index $\beta$ is dimensionless. Ordinary frequency in Hz is angular frequency divided by $2\pi$.

Writing $[\omega_{c} + k_{f}m(t)]t$ as the phase would generally be wrong: differentiating it introduces an extra term $k_{f}t\dot{m}(t)$. Frequency is the phase derivative, so a time-varying frequency must be integrated.

For constant $\beta$, the displayed sinusoidal FM can also be described as a particular phase modulation. With a variable phase-modulation index $\beta(t)$, differentiation adds $\dot{\beta}(t)\sin(\omega_m t)$ to the instantaneous angular frequency. The equivalence therefore depends on the specified functions and conventions.\[89\]

This is an ideal linear frequency-control law. An exponential voltage-to-frequency converter has another law; a physical oscillator also has a permitted control range. Neither implementation is established by writing the phase equation.

<a name="section-93-5"></a>

## 93.5 A Filter Has Phase, Memory, and a Response Law

For a linear time-invariant filter, its transfer function describes the zero-state input-output relation. A sinusoid in the steady response retains its frequency but changes amplitude and phase. Initial state can also produce a transient. A passband is not a promise of unchanged amplitude at every frequency, and a stopband need not provide perfect rejection. An ideal brick-wall selector is an idealization.\[89\]

A continuous-time first-order low-pass example is

$$
\dot y+ay=ax,\qquad a>0,
\qquad H(i\Omega)=\frac{a}{a+i\Omega},
\qquad |H(i\Omega)|=\frac{1}{\sqrt{1+(\Omega/a)^2}}.
$$

The coefficient $a$ has units s⁻¹. The cutoff frequency is $a/(2\pi)$ Hz, where the magnitude is $1/\sqrt{2}$ of its zero-frequency value. The phase is $-\arctan(\Omega/a)$. High frequencies are progressively attenuated, rather than all being removed at a sharp boundary.

If $a$ is replaced by a time-varying control $a(t)$, the differential equation defines a time-varying system. A single stationary transfer function no longer describes the entire operation. Coefficient changes and internal state must be followed; abrupt changes can produce transients. Filtering and modulation can therefore interact within one stage.\[89\]

<a name="section-93-6"></a>

## 93.6 Operation Order Changes a Worked Patch

Let $x(t)$ be a 1 V peak sinusoid at 440 Hz, and let $m(t)=\cos(2\pi\cdot110t)$ be dimensionless. Choose the preceding low-pass filter with cutoff 440 Hz. Compare two routes after their filter transients have decayed:

Route A multiplies first, then filters: $y_{A} = \mathcal F[mx]$. Route B filters the carrier first, then multiplies: $y_{B}=m\mathcal F[x]$. Both produce lines at 330 and 550 Hz, but their peak voltages differ.

| Output frequency | Route A: multiply, then filter             | Route B: filter, then multiply |
|------------------|--------------------------------------------|--------------------------------|
| 330 Hz           | $0.5/\sqrt{1+(330/440)^{2}}=0.400$ V       | $1/(2\sqrt{2})\approx0.354$ V  |
| 550 Hz           | $0.5/\sqrt{1+(550/440)^{2}}\approx0.312$ V | $1/(2\sqrt{2})\approx0.354$ V  |

Route A gives each sideband the filter’s gain at its own frequency. Route B gives the carrier the filter’s 440 Hz gain before multiplication creates either sideband. Their phases differ as well: Route A supplies the corresponding 330 and 550 Hz phase lags; Route B carries the carrier’s $-\pi/4$ lag into both products.

Thus $\mathcal F[mx]\neq m\mathcal F[x]$ for this input and filter. This is a calculated counterexample to a general claim that the order is interchangeable. It does not say that every filter and every multiplier fail to commute: a fixed scalar gain, for example, commutes with this linear filter. No audio rendering or physical patch is needed to establish the stated ideal-model difference.

<!-- FIGURE_INSERT_BEGIN 64 -->

<a name="figure-64"></a>

### Figure 64. Operation order changes the same two frequencies

<img src="../images/plate-64.svg" alt="Figure 64. Operation order changes the same two frequencies. The full reading and scope follow this plate.">

The carrier and modulator are fixed: $x(t)=\cos(2\pi\cdot440t)\,\mathrm V$, $m(t)=\cos(2\pi\cdot110t)$, and the first-order low-pass filter $\mathcal F$ has a $440\,\mathrm{Hz}$ cutoff. Compare multiplying before filtering with filtering before multiplying, after transients decay. $$ y_A=\mathcal F[mx],\qquad y_B=m\mathcal F[x],\qquad |H(f)|=\frac{1}{\sqrt{1+(f/440)^2}}. $$

**Reading the figure.** Route A’s sideband peaks are $0.400$ and approximately $0.312\,\mathrm V$; route B produces approximately $0.354\,\mathrm V$ at both frequencies. The spectrum locations agree, but their amplitudes and phases need not.

**Scope.** [Chapter 93.6](chapter-93.md#section-93-6). Ideal product modulator and continuous-time linear low-pass in sinusoidal steady state. Values are constructed from the stated equations, not an audio measurement. A fixed scalar gain does commute with this linear filter; noncommutation is not universal.

\[Drawing: see [Figure 64](chapter-93.md#figure-64) in the PDF.\]

<!-- FIGURE_INSERT_END 64 -->

<a name="section-93-7"></a>

## 93.7 Connect a Resonant Filter to the Linear Oscillator

Return to EX16’s forced mechanical mode, $m_{0}\ddot{x}+c\dot{x}+kx=F(t)$, using $m_{0}$ for mass to distinguish it from the modulation signal. Its natural angular frequency is $\omega_{0}=\sqrt{k/m_{0}}$, damping ratio $\zeta=c/(2\sqrt{m_{0}k})$, and quality factor $Q=1/(2\zeta)=\sqrt{m_{0}k}/c$. The force-to-displacement response has units m/N.\[72\]

A voltage-to-voltage second-order low-pass model can share that denominator while having a different numerator and units:

$$
\begin{aligned}
\ddot y+2\zeta\omega_0\dot y+\omega_0^2y&=\omega_0^2x,
\qquad \omega_0>0,\ \zeta>0,\\
H_{\mathrm{LP}}(s)&=\frac{\omega_0^2}{s^2+2\zeta\omega_0s+\omega_0^2}.
\end{aligned}
$$

Here $s$ is the Laplace variable, in s⁻¹. Substituting $s=i\Omega$ gives the sinusoidal response. A positive-frequency magnitude peak exists only for $\zeta<1/\sqrt{2}$, equivalently $Q>1/\sqrt{2}$, at $\Omega_{\mathrm{peak}}=\omega_{0}\sqrt{1-2\zeta^{2}}$. This follows by minimizing the same squared denominator as in [Chapter 83](chapter-83.md). Underdamped free motion instead requires $\zeta<1$, or $Q>1/2$. These are different thresholds.

For that underdamped case, the free amplitude envelope decays as $\exp[-\omega_{0}t/(2Q)]$, with time constant $\tau=2Q/\omega_{0}=Q/(\pi f_{0})$. Increasing $Q$ at fixed $\omega_{0}$ makes this decay slower. It does not, by itself, specify every transfer function’s peak height.

| Response with denominator $D(s)=s^{2}+(\omega_{0}/Q)s+\omega_{0}^{2}$ | Numerator         | Selected gain                                           |
|-----------------------------------------------------------------------|-------------------|---------------------------------------------------------|
| Low-pass $H_{\mathrm{LP}}$                                            | $\omega_{0}^{2}$  | Zero-frequency gain 1; magnitude at $\omega_{0}$ is $Q$ |
| Unity-peak band-pass $H_{\mathrm{BP}}$                                | $(\omega_{0}/Q)s$ | Magnitude at $\omega_{0}$ is 1                          |

The band-pass response has its maximum at $\omega_{0}$ for $Q>0$; raising $Q$ narrows its frequency response while preserving the stated unit peak. The W3C cookbook distinguishes this normalization from a band-pass whose peak gain is $Q$.\[90\] The denominator, numerator, input units, and observed output must all survive the comparison.

For example, $f_{0}=440$ Hz and $Q=10$ give an underdamped envelope time constant of about 7.23 ms. Both displayed filters have that pole decay rate, although their center-frequency gains differ. These are model values, not measurements of a synthesizer.

<a name="section-93-8"></a>

## 93.8 Feedback Specifies a Route Back

Feedback occurs when an output is used to influence an earlier stage. The point of return matters. Returning a filtered output to an audio summing input is a different system from returning it to the oscillator’s frequency control.

The following abstract patch multiplies a carrier, filters the product, and adds a delayed, scaled copy of the final output:

<img src="../images/inline-diagram-93-8.svg" alt="Signal routing with feedback. Carrier x(t) and control m(t) enter Multiply, followed by Filter F, Sum, and output y(t). A branch from the output passes through delay T and gain g, then returns to Sum.">

<details>
<summary>
Diagram source
</summary>

``` text
flowchart TD
 C["Carrier x(t)"] --> M["Multiply"]
 U["Control m(t)"] --> M
 M --> F["Filter F"]
 F --> S["Sum"]
 S --> Y["Output y(t)"]
 Y --> D["Delay T and gain g"]
 D --> S
```

</details>

Its relation is $y(t)=\mathcal F[mx](t)+g y(t-T)$, with $T>0$ and an assigned initial history. The diagram records signal dependency; a physical realization also needs power, scaling, bandwidth, and a delay mechanism. Placing the filter inside the returning branch would change the loop and its stability calculation.

A sampled version permits an especially direct analysis. Write the forward branch’s resulting sequence as $v[n]$, choose an integer delay $N\geq1$, and set the earlier output samples to zero:

$$
y[n]=v[n]+g\,y[n-N],\qquad
h[n]=\sum_{j=0}^{\infty}g^j\delta[n-jN].
$$

The discrete impulse $\delta[n]$ is 1 at zero and 0 otherwise. The impulse response therefore contains successive echoes scaled by $1,g,g^{2},\ldots$, as in the recirculating-delay construction.\[89\] At a sample rate of 48,000 samples/s and $N=2{,}400$, the delay is 50 ms. With $g=0.5$, the first three returned echoes have relative amplitudes $0.5,0.25,0.125$; with $g=-0.5$ their signs alternate.

<a name="section-93-9"></a>

## 93.9 Prove the Stability Condition for That Loop

**[Definition 93.9.1](chapter-93.md#section-93-9).** For this zero-state linear delay system, bounded-input, bounded-output stability means that every bounded $v$ produces a bounded $y$. If $|g|<1$, the geometric series yields

$$
\sum_{n=0}^{\infty}|h[n]|=\frac{1}{1-|g|},
\qquad
\|y\|_\infty\leq\frac{\|v\|_\infty}{1-|g|}.
$$

This proves sufficiency directly. If $|g|>1$, even an impulse input produces growing echoes. At $|g|=1$, a bounded impulse response alone does not establish bounded-input, bounded-output stability. For $g=1$, input $v[jN]=1$ makes $y[jN]=j+1$. For $g=-1$, input $v[jN]=(-1)^j$ makes $y[jN]=(j+1)(-1)^j$. Set the other input samples to zero. Both inputs are bounded and both outputs grow.

**[Result 93.9.2](chapter-93.md#section-93-9).** Consequently this loop is bounded-input, bounded-output stable exactly when $|g|<1$. Its poles satisfy $z^N=g$, so for nonzero $g$ their magnitude is $|g|^{1/N}$, consistent with the finite-order causal filter criterion.\[91\] The negative sign alone does not guarantee stability; it changes the echo phases in this example.

The result belongs to the declared topology. A loop containing additional filters, nonlinearities, or time-varying coefficients needs its own analysis. Adding a saturating element may bound an output, but it changes the equations and can introduce other behavior. The linear bound does not prove a particular bounded oscillation, desirable sound, or reliable physical implementation.

<a name="section-93-10"></a>

## 93.10 Synchronization Changes Oscillator Evolution

Mixing does not itself synchronize the prescribed sources. Synchronization needs an interaction law or another timing mechanism. EX08 supplies a deliberately simple mutual phase model:

$$
\begin{aligned}
\dot\theta_1&=\omega_1+K\sin(\theta_2-\theta_1),\\
\dot\theta_2&=\omega_2+K\sin(\theta_1-\theta_2),\\
\Delta&=\theta_1-\theta_2,\qquad \delta=\omega_1-\omega_2,\\
\dot\Delta&=\delta-2K\sin\Delta.
\end{aligned}
$$

For $K>0$ and $|\delta|<2K$, a stable locked phase satisfies $\sin\Delta^{*}=\delta/(2K)$ with $\cos\Delta^{*}>0$. Linearizing gives a perturbation rate $-2K \cos\Delta^{*}$. The other fixed phase is unstable. At $|\delta|=2K$ the linear restoring rate vanishes and the boundary requires separate treatment. The mean phase rate remains $(\omega_{1}+\omega_{2})/2$.

For $K=0.5$ s⁻¹ and $\delta=0.6$ rad/s, the stable phase is about 0.644 rad and the local decay rate is 0.8 s⁻¹. These are consequences of the specified phase equations. Their relation to a physical oscillator requires a justified reduction and suitable coupling.\[18,19\]

A master oscillator that resets a slave’s cycle, a phase-locked loop with a phase detector and loop filter, and this mutual sine-coupling model have different laws. They should not inherit one another’s thresholds merely because all are called synchronization. With equal natural frequencies and $K<0$, this particular mutual model instead stabilizes an antiphase relation; that is a model-specific result, not a law about all negative controls.

<a name="section-93-11"></a>

## 93.11 Signal Transformation Needs an Energy Account

A signal equation describes a relation between variables. A physical implementation must also supply the required energy and obey its component limits. An active voltage-controlled amplifier can draw output power from its supply; a passive filter has a different energy arrangement. A loudspeaker additionally needs an electromechanical conversion and an acoustic environment.

For the mechanical EX16 model, the explicit balance is

$$
E=\frac{m_0\dot x^2}{2}+\frac{kx^2}{2},
\qquad
\dot E=F(t)\dot x-c\dot x^2.
$$

The drive term is power supplied to this mode; the damping term is power lost from it. Equal drive and natural frequencies do not override zero coupling or an unsuitable readout. An electronic analogue needs the corresponding voltage, current, storage, loss, and supply relations before the same physical interpretation can be assigned.

A stable finite-Q linear filter with zero input and zero initial state remains at zero. High $Q$ permits a slowly decaying response to excitation; it does not supply an autonomous sustained oscillation. A self-oscillating implementation needs a mechanism that supplies energy and a law governing amplitude. Merely making a linear mode unstable establishes growth, not a bounded cycle. Distinguish the written model, an implemented simulation, a built circuit, and an actual measurement.

<a name="section-93-12"></a>

## 93.12 What the Operations Contribute to a Theory of Opposites

The patch gives several precise relations without making them instances of one universal opposition. Opposite signs concern a specified algebraic variable. Low-pass and high-pass concern relative frequency weighting. Detuning and locking concern a dynamical regime. Addition and multiplication are different operations; calling them opposites supplies no missing equation.

A useful transfer to inquiry is therefore procedural. State the quantities and their types, declare the operations, draw the routes, and identify the consequence to be tested. The worked routing comparison and delay bound show what this makes possible. Each conclusion retains the assumptions that made its calculation valid.

If a low-pass filter is used in a monitoring system, for example, calling it a selector of relevant information requires an additional task specification. A rapid fluctuation might be noise, or it might be the event being sought. Frequency selection alone cannot decide that semantic question.

Signal cancellation, the absence of a signal source, and divergence in an idealized circuit model require different descriptions.

Synthesis here becomes an exact study of composed operations, including their order, state, and return paths. [Chapter 94](chapter-94.md) turns to the I Ching as a language of configurations, asking what its distinctions and transformations actually specify.

SOURCE NOTES

\[89\] Miller Puckette, The Theory and Technique of Electronic Music, selected online sections: “Audio signals as control,” “Multiplying audio signals,” “Frequency and phase modulation,” “Recirculating delay networks,” “Low-pass and high-pass filters,” and “Time-varying coefficients.” The voltage conventions, worked routing comparison, and exact delay boundary proof above are declared here. No software examples, recordings, or circuit measurements were executed. <https://msp.ucsd.edu/techniques/latest/book-html/node47.html> <https://msp.ucsd.edu/techniques/latest/book-html/node77.html> <https://msp.ucsd.edu/techniques/latest/book-html/node79.html> <https://msp.ucsd.edu/techniques/latest/book-html/node109.html> <https://msp.ucsd.edu/techniques/latest/book-html/node129.html> <https://msp.ucsd.edu/techniques/latest/book-html/node148.html>

\[90\] W3C Audio Working Group, Audio EQ Cookbook, Working Group Note, 8 June 2021, adapted from Robert Bristow-Johnson; selected analog low-pass and band-pass prototypes, especially the different constant-skirt and constant-peak normalizations. This chapter restores dimensional angular frequency in its continuous-time formulas; it does not implement the digital biquad coefficients. <https://www.w3.org/TR/audio-eq-cookbook/>

\[91\] Julius O. Smith III, Introduction to Digital Filters with Audio Applications, “Stability Revisited,” selected causal finite-order pole discussion and unit-circle boundary. The necessary-and-sufficient result for the specified pure-delay recurrence is proved directly above, including bounded-input counterexamples at $g=\pm1$. <https://www.dsprelated.com/freebooks/filters/Stability_Revisited.html>
