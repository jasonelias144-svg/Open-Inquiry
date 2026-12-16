[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 322](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=322) · [Previous](chapter-46.md) · [Next](chapter-48.md)

# CHAPTER 47 Messages, Fields, and Physical Readout

A remembered observation requires a present physical record. A transmitted message requires a physical process connecting its source to a receiver. The abstract possibility of assigning different symbols to different states leaves open whether those states can be prepared, transmitted, distinguished, and retained.

This brings representation into contact with interaction. Which differences reach the receiver? Which affect its response? Which survive the conversion of that response into a usable record?

<a name="section-47-1"></a>

## 47.1 Source, Signal, and Receiver

Let $M$ be a set of source alternatives. A transmitter assigns each alternative an admissible signal through an encoding $e:M\to S$. Here $S$ is a chosen family of physical signal histories, rather than an unrestricted collection of mathematical functions.

In an ideal deterministic account, let $C$ carry transmitted signals into received signals, $R$ describe the receiver’s physical response and recorded output, and $D$ decode that output. Exact recovery requires

$$
D(R(C(e(m))))=m\qquad\text{for every }m\in M.
$$

This extends the decoding criterion of [Chapter 41](chapter-41.md) to the whole path. Injectivity of $e$ is necessary, but transmission or readout can still merge its distinct outputs. An abstract inverse of $e$ does not establish that a particular detector implements it.

Shannon’s communication framework separates source, transmitter, channel, receiver, and destination.\[8\] These roles help locate a failure: the source distinction may never be encoded, may disappear in transmission, or may reach a receiver whose response does not distinguish it.

A receiver can be an instrument or another physical subsystem. Calling its response a readout specifies an observable relation; conscious interpretation is an additional question.

<a name="section-47-2"></a>

## 47.2 Field States and Admissible Signals

Concepts · [Admissible](appendix-i.md#term-admissible)

A classical electromagnetic field is represented by vector fields $\mathbf E(\mathbf r,t)$ and $\mathbf B(\mathbf r,t)$. A field configuration at one time differs from its history over an interval. Its admissibility depends on the field equations and the specified sources, medium, initial data, and boundaries.

For a monochromatic plane wave traveling in the positive $z$ direction in vacuum, choose a transverse unit vector $\mathbf e_{j}$. An illustrative family is

$$
\mathbf E_j(z,t)=A_j\mathbf e_j\cos(\kappa z-\omega t+\varphi_j),\qquad
\mathbf B_j=\frac{1}{c_0}\mathbf e_z\times\mathbf E_j,\qquad
\kappa=\frac{\omega}{c_0}.
$$

Here $c_{0}$ is the vacuum wave speed, $A_{j}\geq0$ is an electric-field amplitude, and $\omega>0$ is angular frequency. The magnetic field accompanies the electric field with the stated direction and magnitude relation.\[10\]

This ideal wave is not a complete finite-duration transmission protocol. Switching symbols, launching a beam, and handling boundaries require a corresponding physical model. The expression identifies possible carrier distinctions without pretending that arbitrary instantaneous changes are already implemented.

A field’s continuously valued coordinates also do not make every coordinate an independently preparable or readable message component.

<a name="section-47-3"></a>

## 47.3 Three Specified Encodings

Use two messages, 0 and 1, with all unmentioned carrier parameters fixed. Each row defines a different code.

| Encoding            | Message 0                       | Message 1                       | Required distinction                    |
|---------------------|---------------------------------|---------------------------------|-----------------------------------------|
| Amplitude           | $A_{0}=A$                       | $A_{1}=2A$                      | Two positive amplitudes, $A>0$          |
| Phase               | $\varphi_{0}=0$                 | $\varphi_{1}=\pi$               | Opposite phases relative to a reference |
| Linear polarization | $\mathbf e_{0} = \mathbf e_{x}$ | $\mathbf e_{1} = \mathbf e_{y}$ | Two perpendicular transverse axes       |

These parameters identify how the code differs. They do not yet specify a detector, observation interval, calibration, or decision rule.

For example, opposite-phase waves have opposite electric fields at the same place and time, except where both vanish. A suitable phase-sensitive measurement over an interval can distinguish them. A measurement that retains only a different observable may discard that distinction completely.

The labels 0 and 1 can be exchanged without changing the physical waves. A relation of opposition between signals becomes a binary message code through the declared assignment and readout.

<a name="section-47-4"></a>

## 47.4 Distinct Waves, Identical Intensity Readings

Consider an ideal detector that retains only the time average of the squared electric field over an integer number of carrier periods. For a fixed amplitude $A$,

$$
\left\langle |\mathbf E|^2\right\rangle=\frac{A^2}{2}.
$$

The phase code’s two messages therefore give the same result. The encoder is injective on the chosen wave histories, but this readout is constant on its two outputs. No decoder operating only on that reading can recover the message.

Now place an ideal linear polarizer before an intensity detector. For linearly polarized input making angle $\theta$ with its transmission axis, Malus’s law gives $I_{\mathrm{out}}=I_{\mathrm{in}}\cos^{2}\theta$.\[11\] A polarizer aligned with $\mathbf e_{x}$ separates the table’s $\mathbf e_{x}$ and $\mathbf e_{y}$ messages into transmitted and blocked outputs under these ideal conditions. At 45 degrees to both axes, it transmits half the incident intensity for either message and loses their distinction.

The same input alternatives can consequently be distinguishable by one receiver and indistinguishable by another. Neither equal output nor zero output alone identifies the incoming field without the encoding and receiver assumptions.

<a name="section-47-5"></a>

## 47.5 A Reference That Makes Phase Readable

An explicit ideal phase readout shows what the intensity-only example omitted. At the receiver, choose the time origin so the measured scalar component is $v(t)=A \cos(\omega t+\varphi)$. Assume known gain and an aligned reference clock. For $T$ equal to an integer number of periods, define

$$
Y_c=\frac{2}{T}\int_0^T v(t)\cos(\omega t)\,dt=A\cos\varphi,\qquad
Y_s=-\frac{2}{T}\int_0^T v(t)\sin(\omega t)\,dt=A\sin\varphi.
$$

The phase code gives $(Y_{c},Y_{s})=(A,0)$ or $(-A,0)$. Their separation follows from integration over the declared interval. For general phase, the pair retains both quadratures; a lone cosine reading merges phases $\varphi$ and $-\varphi$.

If the reference has an unknown offset, the inferred phase contains that offset. In particular, an unknown $\pi$ offset interchanges the binary labels. Calibration, synchronization, or a transmitted reference must resolve the ambiguity for this decoding rule.

The reference contributes a physical and informational resource. The earlier reading has not recovered a distinction by reinterpretation alone; the measurement arrangement has changed.

<!-- FIGURE_INSERT_BEGIN 14 -->

<a name="figure-14"></a>

### Figure 14. A reference turns phase into a readable distinction

<img src="../images/plate-14.svg" alt="Figure 14. A reference turns phase into a readable distinction. The full reading and scope follow this plate.">

Two opposite carrier phases are distinct as waves but identical to an intensity-only receiver. An aligned phase reference changes which distinction reaches the record. $$ v_{\varphi}(t)=A\cos(\omega t+\varphi),\qquad \langle v_{\varphi}^{\,2}\rangle=\frac{A^2}{2},\qquad (Y_c,Y_s)=(A\cos\varphi,A\sin\varphi). $$

**Reading the figure.** Opposite phases produce the same mean squared field, but opposite in-phase quadratures. A shared time origin and calibrated reference determine which sign is assigned to each message.

**Scope.** Exactly $\varphi\in\{0,\pi\}$, $A>0$, known carrier frequency and gain, and averaging over an integer number of periods. The reference must be phase aligned; an unknown offset can interchange the labels. This is not a claim of phase recovery by intensity alone.

\[Drawing: see [Figure 14](chapter-47.md#figure-14) in the PDF.\]

<!-- FIGURE_INSERT_END 14 -->

<a name="section-47-6"></a>

## 47.6 Noise and an Exact Separation Condition

Suppose the calibrated phase receiver reduces its two alternatives to a scalar reading

$$
y=sA+n,\qquad s\in\{-1,+1\},\quad A>0,\quad |n|\le\varepsilon.
$$

The possible output intervals are $[-A-\varepsilon,-A+\varepsilon]$ and $[A-\varepsilon,A+\varepsilon]$. They are disjoint exactly when $A>\varepsilon$. In that case the sign of $y$ recovers $s$ for every admitted disturbance.

If $A=\varepsilon$, both messages can produce $y=0$. If $A<\varepsilon$, their intervals overlap more widely. At a shared output, a decoder supplied only $y$ cannot be correct for both possible sources. This proves a limit under the stated disturbance model; it does not merely report that decoding becomes inconvenient.

The error budget must include the effects being bounded. If independent contributions satisfy $|n_{1}|\leq\varepsilon_{1}$ and $|n_{2}|\leq\varepsilon_{2}$, the triangle inequality gives $|n_{1} + n_{2}|\leq\varepsilon_{1} + \varepsilon_{2}$. A rounded scalar measurement with bin width $\Delta$ contributes at most $\Delta/2$ when rounding behaves as specified and does not saturate. A sufficient condition is then $A>\varepsilon_{1} + \varepsilon_{2}+\Delta/2$.

A systematic unknown gain, clock offset, or clipping rule may require a different model. It cannot be silently absorbed into a numerical bound that has never been established.

<a name="section-47-7"></a>

## 47.7 Reliability Without a Hard Noise Bound

A hard bound is one modeling choice. Declare instead independent additive Gaussian noise $N$ with mean zero and variance $\sigma^{2}>0$. Its distribution has unbounded support. With equally likely signs and threshold zero, the error probability is

$$
P_{\mathrm{err}}=\Phi\!\left(-\frac{A}{\sigma}\right),
$$

where $\Phi$ is the standard normal cumulative distribution function. For source $+A$, error occurs when $N<-A$; symmetry gives the same probability for source $-A$.

The two conditional reading densities are positive throughout the real line. No decision rule on a single such reading can make the error probability zero for both equally likely messages. Nevertheless, threshold error becomes small as $A/\sigma$ increases. Useful communication therefore does not require a finite absolute bound on every noise realization.

This is a stipulated scalar channel, not a universal model of thermal or quantum noise. A claim about a particular apparatus needs its actual noise statistics, correlations, drift, and operating conditions. Repeated readings need a joint noise model before repetition can be credited with a particular improvement.

<a name="section-47-8"></a>

## 47.8 Selective Coupling: The Forced Resonator

EX16 supplies a simple receiver model. Introduce a real dimensionless coupling $g$ and write

$$
m\ddot x+c\dot x+kx=gF_0\cos(\Omega t),\qquad
m,k,c,F_0>0.
$$

After transients decay, the displacement amplitude is

$$
X(\Omega)=\frac{|g|F_0}{\sqrt{(k-m\Omega^2)^2+c^2\Omega^2}}.
$$

The driven oscillator and its steady response provide the elementary physical model.\[12\] To obtain the displacement peak, minimize the squared denominator as a function of $u=\Omega^{2}\geq0$. Its quadratic form is $k^{2}+(c^{2}-2mk)u+m^{2}u^{2}$. An interior maximum of displacement therefore occurs at

$$
\Omega_{\mathrm{peak}}^2=\frac{k}{m}-\frac{c^2}{2m^2}>0,
$$

provided $g\ne0$. If the right side is nonpositive, the maximum is at zero frequency; there is no nonzero displacement peak. The undamped natural frequency $\omega_{0}=\sqrt{k/m}$ is not generally that peak frequency.

Coupling remains essential. If $g=0$, the incoming drive does not excite this coordinate. If the recorded output is $y=\lambda x$ and $\lambda=0$, the chosen readout is blind to its motion. Matching a frequency alone repairs neither failure.

In a spatial model, excitation additionally depends on how the applied force overlaps the selected mode. A symmetry can make that overlap vanish even at a matching frequency.

For underdamped free motion, the envelope decays as $\exp[-ct/(2m)]$. With $Q=\sqrt{mk}/c$, its decay time is $2m/c=2Q/\omega_{0}$. Lower damping can sharpen frequency selection while lengthening this decay time. A receiver’s response history and the observation interval therefore enter its usefulness.

<!-- FIGURE_INSERT_BEGIN 15 -->

<a name="figure-15"></a>

### Figure 15. Resonance is a response, not a guaranteed reception

<img src="../images/plate-15.svg" alt="Figure 15. Resonance is a response, not a guaranteed reception. The full reading and scope follow this plate.">

A driven coordinate can have a frequency-selective steady response. The peak depends on damping; even a matching drive cannot excite a coordinate when its coupling is zero. $$ m\ddot x+c\dot x+kx=gF_0\cos(\Omega t),\qquad X(\Omega)=\frac{|g|F_0}{\sqrt{(k-m\Omega^2)^2+c^2\Omega^2}}. $$

**Reading the figure.** The solid and dashed curves use the same axes and forcing scale, changing only damping. Their peak locations lie below $\omega_0$; greater damping broadens the response and can eliminate a nonzero displacement peak entirely.

**Scope.** Linear steady-state forced oscillator from [Chapter 47.8](chapter-47.md#section-47-8), with $m=k=F_0=g=1$ and two stipulated positive damping coefficients. The curves exclude transients and do not demonstrate that a detector can decode a message. Coupling and readout must both be specified.

\[Drawing: see [Figure 15](chapter-47.md#figure-15) in the PDF.\]

<!-- FIGURE_INSERT_END 15 -->

<a name="section-47-9"></a>

## 47.9 Carrier, Interaction, and Detected Consequence

A mechanical vibration and an atomic transition require their respective interaction models. Frequency names a rate; it does not specify the force, field, allowed transition, or detector.

NIST’s account of a cesium beam clock identifies a concrete path: microwave interaction changes atomic-state populations, a detector counts atoms in the selected state, and those counts guide frequency adjustment.\[13\] The readout is part of the physical arrangement, rather than a consequence inferred from a numerical frequency match alone.

Transferring the resonance pattern to another domain requires corresponding source alternatives, coupling, response, and observable consequences. A macroscopic sound frequency does not, by its numerical value alone, establish an atomic excitation or a biological message.

<a name="section-47-10"></a>

## 47.10 Information Measures Need a Declared Experiment

For a finite source variable $M$ and recorded variable $Y$ under a specified joint probability law, Chapter 43’s entropy and mutual information apply. $H(M)$ measures source uncertainty; $I(M;Y)$ measures the statistical dependence between source and record. A detector may have a wide output range while carrying no information about the selected source.

In the noiseless binary examples, a fair source followed by exact distinguishing readout gives $I(M;Y)=1$ bit. A constant intensity readout of the two phase messages gives $I(M;Y)=0$. Both claims depend on the selected source and observable.

The number of available symbols, the entropy of a source distribution, and a reliable transmission rate are different quantities. A capacity claim additionally specifies a channel, allowed signaling resources, time scale, coding criterion, and error requirement. Merely writing down a continuum of field amplitudes establishes none of those operational quantities.

Meaning adds the interpretation of the recovered alternatives. The same successfully decoded bit can mean “open,” “closed,” or a musical instruction under different conventions. Its physical recovery does not select that convention.

<a name="section-47-11"></a>

## 47.11 Holography: A Concrete Reference Process

Optical holography gives a physical example of making phase differences affect recorded intensity. In a scalar coherent-wave description, let $U$ be an object-wave complex amplitude and $V$ a reference-wave complex amplitude at the recording plane. Their superposition gives

$$
|U+V|^2=|U|^2+|V|^2+2\operatorname{Re}(U\overline V).
$$

The cross term depends on relative phase. Recording the interference pattern and using a suitable reconstruction arrangement connects that phase dependence to an optical readout.\[14\] The reference, recording medium, geometry, and reconstruction procedure perform identifiable work.

This equation alone does not prove unique recovery of an arbitrary complex $U$ from one intensity number. With $V=1$, $U=i$ and $U=-i$ both give intensity 2. Additional spatial structure, measurements, or constraints can be decisive; they must be specified.

A proposal that biological memory is holographic remains a conjecture about a different system. It needs corresponding physical variables, a writing process, persistence, a retrieval mechanism, and evidence. The optical example supplies a mechanism to compare with; it does not establish that the biological system implements it.

<!-- FIGURE_INSERT_BEGIN 16 -->

<a name="figure-16"></a>

### Figure 16. Interference reveals phase only to the extent measured

<img src="../images/plate-16.svg" alt="Figure 16. Interference reveals phase only to the extent measured. The full reading and scope follow this plate.">

A coherent reference makes relative phase affect an intensity. But one interference intensity need not identify an unknown phase uniquely; changing the reference can add a needed distinction. $$ I_V(U)=|U+V|^2=|U|^2+|V|^2+2\operatorname{Re}(U\overline V). $$

**Reading the figure.** The reference changes the cross term, not the underlying candidate phasors. In the left complex plane both have equal modulus; on the right the two receiver configurations retain different distinctions.

**Scope.** The $U=\pm i$, $V=1$ ambiguity appears in [Chapter 47.11](chapter-47.md#section-47-11). The second choice $V=i$ is an explicit constructed extension for this restricted two-candidate problem, not a claim that two arbitrary intensity readings reconstruct every complex field. Phase stability and coherent superposition are assumed.

\[Drawing: see [Figure 16](chapter-47.md#figure-16) in the PDF.\]

<!-- FIGURE_INSERT_END 16 -->

<a name="section-47-12"></a>

## 47.12 Neural Fields and the Scope of an Inference

Electrical field effects in neural tissue can be studied experimentally. Anastassiou and colleagues stimulated and recorded rat cortical pyramidal neurons in slices, reporting field-induced membrane-potential changes and entrainment of action potentials under the studied conditions.\[15\] This is evidence about a specified interaction in a specified preparation.

Distinguish three further questions. Does a measured field permit an external observer to infer some neural activity? Does the field causally influence another neural process? Does the proposed field organization explain a particular memory or conscious experience?

A successful answer to one does not establish all three. External decoding does not identify the organism’s own readout. A causal influence need not be a stored message. A field correlated with an experience does not by that fact establish an identity between field and experience.

Broader field-based accounts of memory or consciousness, including neural-field and holographic proposals, remain conjectural here. Their assessment requires discriminating predictions and evidence beyond the existence of fields, correlations, or some demonstrated field coupling.

<a name="section-47-13"></a>

## 47.13 What Reaches the Task

The physical path can now be tested against the task. State the source alternatives, admissible signals, interaction, receiver response, retained record, timing, and uncertainty model. Then ask which source distinctions the resulting record preserves.

An opposition can survive in the carrier and disappear in the observation: opposite phases become equal intensity readings. A reference can make that opposition accessible. Resonance can select a response only through an operative coupling and readout. In each case, the relation becomes useful through a specified arrangement.

SOURCE NOTES

\[10\] OpenStax, University Physics Volume 2, §16.2, “Plane Electromagnetic Waves.” Plane-wave relations and production/detection discussion. <https://openstax.org/books/university-physics-volume-2/pages/16-2-plane-electromagnetic-waves>

\[11\] OpenStax, University Physics Volume 3, §1.7, “Polarization.” Selected Malus-law discussion. The binary receiver comparisons above are explicit applications of that ideal law. <https://openstax.org/books/university-physics-volume-3/pages/1-7-polarization>

\[12\] OpenStax, University Physics Volume 1, §15.6, “Forced Oscillations.” Driven equation and steady-amplitude formula. The displacement-peak condition is derived above from the formula; the natural frequency and displacement-peak frequency are distinguished. <https://openstax.org/books/university-physics-volume-1/pages/15-6-forced-oscillations>

\[13\] NIST, “Beams of Atoms: The First Atomic Clocks.” Selected microwave-interaction and atomic-population-readout account. <https://www.nist.gov/atomic-clocks/how-atomic-clocks-work/beams-atoms-first-atomic-clocks>

\[14\] Joel E. Tohline, Louisiana State University, PHYS4412, “Computer-Generated Holography,” §I.C, “Relevance to Holograms.” Selected coherent-superposition, intensity, and reconstruction account. The single-reading nonuniqueness example is an explicit calculation here. <https://www.phys.lsu.edu/faculty/tohline/phys4412/howto/hologram.html>

\[15\] C. A. Anastassiou, R. Perin, H. Markram, and C. Koch, “Ephaptic coupling of cortical neurons,” Nature Neuroscience 14, 217–223 (2011), <doi:10.1038/nn.2727>. Experimental scope and findings are taken from the authors’ abstract preserved in CaltechAUTHORS; no complete-paper audit is claimed. <https://authors.library.caltech.edu/records/9zps0-nn320>
