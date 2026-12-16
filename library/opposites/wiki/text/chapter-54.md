[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 377](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=377) · [Previous](chapter-53.md) · [Next](chapter-55.md)

# CHAPTER 54 Coupled Rhythms and Phase Locking

An oscillator can recover its amplitude while retaining a timing displacement. Coupling introduces a further possibility: the timing of one oscillator changes the evolution of another, allowing a relative phase to recover even while their common phase continues to advance.

The central questions are which relative phases can persist, which attract nearby differences, and what happens when the mismatch exceeds the coupling’s capacity. Their answers depend on the interaction law and on what is meant by equal frequency.

<a name="section-54-1"></a>

## 54.1 The Declared Phase Model

Use EX08’s two angular variables $\theta_{1},\theta_{2}$, each taken modulo $2\pi$, with fixed natural frequencies $\omega_{1},\omega_{2}>0$. Initially take $K>0$ and prescribe

$$
\dot\theta_1=\omega_1+K\sin(\theta_2-\theta_1),\qquad
\dot\theta_2=\omega_2+K\sin(\theta_1-\theta_2).
$$

The phases are dimensionless angles; $\omega_{i}$ and $K$ have units of inverse time. Use circular distance $d_{c}(\alpha,\beta)=\min_{m\in\mathbb{Z}}|\alpha-\beta+2\pi m|$, and the maximum of the two circular distances for phase pairs. The equations are smooth on the two-dimensional torus and have unique continuing solutions. Continuous real lifts of the angles record accumulated turns.

This is a phase-only model. It has no amplitude variables and therefore proves no amplitude-recovery claim. Sinusoidal phase coupling belongs to the Kuramoto framework; coupling normalizations must be matched before numerical thresholds are compared.\[18\]

For an underlying limit-cycle system, phase reduction requires an argument connecting its retained phase to the original state. Standard weak-perturbation reduction and averaging give approximations under stated assumptions; they do not make every coupled oscillator obey this exact sinusoidal law.\[19\]

<a name="section-54-2"></a>

## 54.2 Relative Phase and Common Advance

Concepts · [Phase](appendix-i.md#term-phase)

Choose real lifts and define $\Delta=\theta_{1} - \theta_{2}$, $\delta=\omega_{1} - \omega_{2}$, $\varphi=(\theta_{1} + \theta_{2})/2$, and $\Omega=(\omega_{1} + \omega_{2})/2$. Subtracting and adding the two equations gives

$$
\dot\Delta=\delta-2K\sin\Delta,\qquad
\dot\varphi=\Omega.
$$

The factor 2 comes from the two equal interactions. It would change if the coefficient in each original equation were normalized differently.

The chosen lifts determine $\varphi$; it need not be treated as a globally single-valued angular coordinate on the original torus. For those lifts, $\theta_{1}=\varphi+\Delta/2$ and $\theta_{2}=\varphi-\Delta/2$ reconstruct the original phases exactly.

The coupling changes relative timing while its equal and opposite terms cancel from the mean rate. The mean’s constant advance does not establish equal individual rates: $\dot{\theta}_{1}=\Omega+\dot{\Delta}/2$ and $\dot{\theta}_{2}=\Omega-\dot{\Delta}/2$.

<a name="section-54-3"></a>

## 54.3 Locking and the Meaning of Frequency

**[Definition 54.3.1](chapter-54.md#section-54-3).** Call a trajectory exactly phase locked when $\Delta$ is constant modulo $2\pi$. A continuous lift then remains at one fixed representative. Call it asymptotically locked when the relative phase approaches such a fixed point.

On any time interval,

$$
\dot\Delta=\dot\theta_1-\dot\theta_2.
$$

Thus a constant ordinary phase difference requires equal instantaneous phase rates, regardless of whether the coupling is symmetric. Conversely, equal instantaneous rates throughout an interval keep that difference constant. Exact locking cannot coexist with different instantaneous phase rates under these definitions.

**[Definition 54.3.2](chapter-54.md#section-54-3).** Long-time mean frequency is another quantity. For a lifted phase, define $\nu_{i}=\lim_{t\to\infty}[\theta_{i}(t)-\theta_{i}(0)]/t$ when the limit exists. Equality of these means only requires sublinear accumulated phase difference; it does not require a fixed offset.

For an explicit comparison outside the prescribed autonomous pair model, take $\theta_{1}(t)=\Omega t+\log(1+t/\tau)$ and $\theta_{2}(t)=\Omega t$, with $\tau>0$. Their instantaneous rate difference $1/(\tau+t)$ tends to zero and both mean frequencies equal $\Omega$, yet their lifted phase difference grows without bound. Even asymptotically equal instantaneous rates alone do not guarantee a convergent phase difference.

Statements about entrainment must therefore specify instantaneous equality, limiting rates, mean frequencies, or bounded phase displacement. The fixed model below supplies stronger conclusions through its particular scalar equation.

<a name="section-54-4"></a>

## 54.4 The Strict Locking Regime

**[Result 54.4.1](chapter-54.md#section-54-4).** A fixed relative phase satisfies $\sin\Delta^{*}=\delta/(2K)$. When $|\delta|<2K$, there are two distinct solutions modulo $2\pi$:

$$
\Delta_s=\arcsin\left(\frac{\delta}{2K}\right),\qquad
\Delta_u=\pi-\Delta_s.
$$

The principal arcsine places $\Delta_{s}$ in $(-\pi/2,\pi/2)$. For $f(\Delta)=\delta-2K \sin\Delta$, the derivative is $f'(\Delta)=-2K \cos\Delta$. It is negative at $\Delta_{s}$ and positive at $\Delta_{u}$. Hence $\Delta_{s}$ is locally asymptotically stable and $\Delta_{u}$ is unstable.

The scalar phase portrait gives more than local linearization. Between adjacent unstable representatives on the real line, the vector field points toward the stable representative between them. Solutions cannot cross either fixed point because uniqueness would be violated. Every initial relative phase except $\Delta_{u}$ therefore converges to $\Delta_{s}$ modulo $2\pi$.

The exceptional unstable phase remains exactly locked when initialized exactly there. Existence of a locked trajectory and stability of that trajectory are separate claims.

The local relaxation rate is

$$
\kappa=2K\cos\Delta_s=\sqrt{4K^2-\delta^2}>0.
$$

A small relative displacement obeys $\dot{\eta}=-\kappa\eta$ to first order. The characteristic local recovery time is $1/\kappa$. As $|\delta|$ approaches $2K$ from below, this time grows without bound. The strict inequality supplies a stable branch, but it does not guarantee rapid recovery near its boundary.

<a name="section-54-5"></a>

## 54.5 A Nonzero Locked Offset

Choose time units so that $\omega_{1}=1.6$, $\omega_{2}=1.0$, and $K=0.5$. Then $\delta=0.6$, $\Omega=1.3$, and $\delta/(2K)=0.6$.

The stable phase is $\Delta_{s}\approx0.6435$ radians, or 36.87 degrees. The other fixed phase is $\Delta_{u}\approx2.4981$ radians. The stable branch has local rate $\kappa=0.8$.

At either exact fixed phase, $K \sin\Delta^{*}=0.3$. Therefore $\dot{\theta}_{1}=1.6-0.3=1.3$ and $\dot{\theta}_{2}=1.0+0.3=1.3$. Their actual rates agree even though their uncoupled natural frequencies differ.

The stable locked offset is nonzero. Equal frequency does not imply coincident phase. In-phase locking $\Delta=0$ is available in this model only when $\delta=0$; its attraction then excludes the exactly antiphase unstable start $\Delta=\pi$.

<!-- FIGURE_INSERT_BEGIN 23 -->

<a name="figure-23"></a>

### Figure 23. Locking is not the same as stability

<img src="../images/plate-23.svg" alt="Figure 23. Locking is not the same as stability. The full reading and scope follow this plate.">

The two-oscillator phase model, with the chapter’s assigned values $\omega_1=1.6$, $\omega_2=1.0$, and $K=0.5$, reduces to $$ \dot\Delta=\delta-2K\sin\Delta=0.6-\sin\Delta,\qquad \Delta=\theta_1-\theta_2. $$

**Reading the figure.** The filled point attracts nearby relative phases. The open point is a fixed phase too, but nearby phases move away. At either exact fixed point both oscillators advance at the same instantaneous rate, even though their uncoupled natural frequencies differ. The common phase continues to advance.

**Scope.** This is the chapter’s sinusoidally coupled, phase-only model, not a universal law of coupled oscillators. Outside the plotted cycle the relative phase is periodic modulo $2\pi$.

\[Drawing: see [Figure 23](chapter-54.md#figure-23) in the PDF.\]

<!-- FIGURE_INSERT_END 23 -->

<a name="section-54-6"></a>

## 54.6 The Equality Boundary

The existence condition for a fixed relative phase includes $|\delta|=2K$. At that boundary the stable and unstable branches merge, and linearization has zero slope. This requires a separate nonlinear analysis.

For $\delta=2K$, the fixed phase is $\Delta_{c}=\pi/2$ modulo $2\pi$. Write $u=\Delta-\pi/2$. Then

$$
\dot u=2K(1-\cos u).
$$

Near zero this is $Ku^{2}$ to leading order. Negative $u$ moves toward zero; positive $u$ moves away from it. The point is locally attracting from one side and repelling from the other, so it is not Lyapunov stable on the phase circle.

The approach is algebraic rather than exponential. Away from the fixed representatives, direct differentiation gives

$$
\frac{d}{dt}\cot\left(\frac u2\right)=-2K.
$$

On the locally attracting side, $u(t)$ is asymptotic to $-1/(Kt)$. No trajectory crosses the fixed phase in finite time.

There is a useful global distinction. A start just above $\Delta_{c}$ eventually approaches the next representative $\Delta_{c}+2\pi$, after a large angular excursion. Thus every initial relative phase converges to $\Delta_{c}$ modulo $2\pi$, but arbitrarily small starts on the departing side can first move far away. Attraction on the circle has not supplied Lyapunov stability.

For $\delta=-2K$, reflection $\Delta\mapsto-\Delta$ gives the corresponding fixed phase $-\pi/2$, with the attracting and departing sides reversed. Neither equality boundary has endlessly recurring slips across its fixed representatives.

<a name="section-54-7"></a>

## 54.7 Continuing Phase Slips

When $|\delta|>2K$, the right-hand side $\delta-2K \sin\Delta$ never vanishes and always has the sign of $\delta$. The lifted relative phase winds indefinitely. No fixed relative phase exists.

For $\delta>2K$, the time for one positive relative revolution is independent of its starting angle:

$$
\tau_{\mathrm{slip}}
=\int_0^{2\pi}\frac{d\alpha}{\delta-2K\sin\alpha}
=\frac{2\pi}{\sqrt{\delta^2-4K^2}}.
$$

To evaluate the integral, shift the angle so the sine becomes a cosine and integrate over $(-\pi,\pi)$. The substitution $u=\tan(\beta/2)$ gives 2 times the integral over $\mathbb{R}$ of $1/[(\delta-2K)+(\delta+2K)u^{2}]$, yielding the displayed result. Reflection gives the same positive duration for negative $\delta$.

The mean lifted relative rate and individual mean frequencies are therefore

$$
\nu_\Delta=\operatorname{sign}(\delta)\sqrt{\delta^2-4K^2},\qquad
\nu_1=\Omega+\frac{\nu_\Delta}{2},\quad
\nu_2=\Omega-\frac{\nu_\Delta}{2}.
$$

Their average remains $\Omega$ while their difference is nonzero. The coupling reduces the magnitude of their mean frequency difference relative to $|\delta|$, but does not eliminate it.

As $|\delta|$ decreases toward $2K$ from above, the slip duration diverges. A finite observation near this boundary can contain a long period of slow relative change and miss the next slip. The exact formula is a model result; a short apparently stationary record does not establish infinite-time locking.

One relative revolution repeats $\Delta$ modulo $2\pi$. It need not repeat the full pair of phases, because their common phase also advances during that interval.

<a name="section-54-8"></a>

## 54.8 The Regimes and the Uncoupled Limit

For $K>0$, the distinction between existence, attraction, and recurring slip is:

| Mismatch                | Fixed relative phases modulo $2\pi$ | Relative behavior                                |
|-------------------------|-------------------------------------|--------------------------------------------------|
| $\lvert\delta\rvert<2K$ | Two                                 | One attracts; the other is unstable              |
| $\lvert\delta\rvert=2K$ | One degenerate phase                | One-sided local attraction; no repeated crossing |
| $\lvert\delta\rvert>2K$ | None                                | Indefinitely recurring phase slips               |

At $K=0$, $\dot{\Delta}=\delta$. If $\delta\ne0$, the relative phase rotates uniformly with slip duration $2\pi/|\delta|$. If $\delta=0$, every relative phase is fixed. Small changes to that phase persist, so each is stable but none attracts a neighborhood.

Equal natural frequencies without coupling can preserve an initial timing relation. They do not provide recovery of that relation after a perturbation. Coupling-induced attraction is an additional property.

<a name="section-54-9"></a>

## 54.9 Relative Stability and a Free Common Phase

At a fixed difference $\Delta_{*}$, the full pair continues as

$$
\theta_1(t)=\varphi_0+\Omega t+\Delta_*/2,\qquad
\theta_2(t)=\varphi_0+\Omega t-\Delta_*/2.
$$

Because $\Omega>0$, this is a periodic orbit on the phase torus, with fundamental period $2\pi/\Omega$. It is a fixed point only after passing to relative phase or a suitable rotating description.

In the declared maximum metric, distance to the locked orbit is half the circular distance from $\Delta$ to $\Delta_{*}$. Splitting the needed phase correction equally between the two angles attains this distance; the triangle inequality gives the matching lower bound.

On the stable branch, nearby differences recover. A simultaneous shift of both phases changes $\varphi_{0}$ and persists, because $\dot{\varphi}=\Omega$ has no restoring term. Relative phase stability therefore coexists with a neutral common phase.

The orbit is asymptotically stable in the transverse phase direction within this phase-only state carrier. It does not establish stability against changes in omitted amplitudes or other physical variables. This extends Chapter 53’s distinction: coupling can restore relative timing while leaving the common clock unselected.

<a name="section-54-10"></a>

## 54.10 Asymmetric and One-Way Coupling

Now change the model to nonnegative strengths $K_{1},K_{2}$ with $S=K_{1} + K_{2}>0$:

$$
\dot\theta_1=\omega_1-K_1\sin\Delta,\qquad
\dot\theta_2=\omega_2+K_2\sin\Delta.
$$

Subtraction gives $\dot{\Delta}=\delta-S \sin\Delta$. Strict stable locking requires $|\delta|<S$, with stable principal solution $\arcsin(\delta/S)$. At a locked phase, both rates equal

$$
\Omega_{\mathrm{lock}}
=\frac{K_2\omega_1+K_1\omega_2}{K_1+K_2}.
$$

This follows by substituting $\sin\Delta^{*}=\delta/S$ into either original equation. It is generally not the arithmetic mean. The arithmetic mean phase itself now has derivative $\Omega+(K_{2} - K_{1})\sin \Delta/2$.

If $K_{1}=0$ and $K_{2}>0$, oscillator 1 is unaffected by oscillator 2. When the strict locking condition holds, oscillator 2 approaches the rate $\omega_{1}$ and a stable offset from oscillator 1. This one-way arrangement can phase lock; it does not require a drifting phase difference after exact rate equality has been reached.

Asymmetry changes the locking threshold and the common rate. It does not change the derivative identity connecting ordinary phase difference to instantaneous rate difference.

<a name="section-54-11"></a>

## 54.11 What the Sinusoidal Law Assumes

Even symmetric coupling need not cancel from the mean when its functional shape changes. Replace $K\sin\alpha$ by a smooth $2\pi$-periodic function $H(\alpha)$, using $H(\theta_{2}-\theta_{1})$ in the first equation and $H(\theta_{1}-\theta_{2})$ in the second.

Define $H_{o}(\alpha)=[H(\alpha)-H(-\alpha)]/2$ and $H_{e}(\alpha)=[H(\alpha)+H(-\alpha)]/2$. Direct subtraction and addition give

$$
\dot\Delta=\delta-2H_o(\Delta),\qquad
\dot\varphi=\Omega+H_e(\Delta).
$$

The odd part governs relative phase; the even part changes common advance. EX08’s pure sine has zero even part, which explains its constant arithmetic-mean rate. More general coupling functions can have additional fixed phases and different stability patterns.\[19\]

For example, $H(\alpha)=a \sin(2\alpha)$, $a>0$, with $\delta=0$ gives $\dot{\Delta}=-2a \sin(2\Delta)$. Its derivative is $-4a \cos(2\Delta)$: both 0 and $\pi$ are stable, while $\pi/2$ and $3\pi/2$ are unstable.

Thus the two-branch classification and exact slip formula belong to the displayed sinusoidal model. They are not consequences of coupling alone.

<a name="section-54-12"></a>

## 54.12 Antiphase and Other Locking Ratios

Allow $K<0$ in the original symmetric sine model and take equal natural frequencies. Then $\dot{\Delta}=2|K| \sin\Delta$. The in-phase point 0 is unstable and the antiphase point $\pi$ is asymptotically stable, since $f'(\pi)=-2|K|<0$.

Antiphase is a stable timing opposition: both phases advance at the same rate with a half-cycle offset. It is not a difference of their frequencies. The words attractive and repulsive describe the selected phase interaction, without supplying a general preference for one timing arrangement.

Other frequency ratios require another phase relation. A constant combination $m\theta_1 - n\theta_2$, for positive integers $m,n$, requires $m\dot\theta_1=n\dot\theta_2$. For example, $\theta_{1}-2\theta_2$ can stay constant when oscillator 1 advances twice as fast as oscillator 2. This is not a constant ordinary difference $\theta_{1} - \theta_{2}$. No such higher-ratio locking mechanism has been derived from EX08’s 1:1 interaction law.

<a name="section-54-13"></a>

## 54.13 The Scope of Coordinated Timing

The symmetric sine model selects a stable relative phase when the mismatch lies strictly within the coupling range. It also retains an unstable locked phase, a degenerate boundary with algebraic approach and large excursions, and a slipping regime with a calculable mean rate.

Increasing $K$ widens this mathematical locking range. If the phase law was obtained as a weak-coupling approximation to a larger system, that result alone does not justify extrapolating it to arbitrarily strong physical coupling. Its adequacy must be assessed under the changed conditions.

The model coordinates a difference in natural rates. Unequal natural rates can be offset by opposing coupling contributions, giving a stable nonzero phase relation while common motion continues. Equal rates, equal phases, stable relative timing, and restoration of a full physical state remain distinct claims.

SOURCE NOTES

\[18\] Nikhil Chopra and Mark W. Spong, “On Synchronization of Kuramoto Oscillators,” selected model equation (1) and phase-difference setup. Their population convention uses $K_{\mathrm{paper}}/N$ in each interaction. For $N=2$, the present per-interaction coefficient is $K=K_{\mathrm{paper}}/2$. The two-oscillator boundary, slip, and asymmetric formulas here are derived directly from the stated laws. <https://www.terpconnect.umd.edu/~nchopra/Publications_files/cdc05_Chopra.pdf>

\[19\] Hiroya Nakao, “Phase reduction approach to synchronization of nonlinear oscillators,” Contemporary Physics 57, 188–214 (2016), author preprint arXiv:1704.03293. Selected phase-definition/reduction discussion and [Section 5.2](chapter-5.md#section-5-2) distinguish weakly coupled underlying systems, averaged phase equations, and general phase-interaction functions. The exact calculations in this chapter concern its explicitly prescribed models. <https://arxiv.org/pdf/1704.03293>
