[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 369](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=369) · [Previous](chapter-52.md) · [Next](chapter-54.md)

# CHAPTER 53 Oscillation and Limit Cycles

A stable pattern can persist through continuing motion. What recovers after a disturbance may be an amplitude or a closed orbit, while the timing along that orbit remains changed. To understand this form of dynamic balance, recurrence, attraction, and observation must be distinguished.

The central example is EX07’s attracting circle. Its radius approaches a selected value, its phase keeps advancing, and its full state repeats only on the circle itself. These statements concern different features of one evolution.

<a name="section-53-1"></a>

## 53.1 Oscillation and Exact Periodicity

Use oscillation descriptively for a specified alternation or repeated variation. It need not mean exact return of the full state. Damped oscillation can repeatedly cross a reference while its changing amplitude prevents exact recurrence.

For a continuous trajectory, a period $T>0$ satisfies

$$
x(t+T)=x(t)\quad\text{for every admitted }t\ge0.
$$

For a discrete trajectory, a period is a positive integer $m$ satisfying $x_{n+m} = x_{n}$ at every $n\geq0$. The least positive period, when present, is the fundamental period. A discrete fixed point has least period one. A continuous equilibrium satisfies the period equation for every $T>0$ and has no least positive period; reserve periodic orbit here for nonconstant motion.

Chapter 51’s scalar rule $e_{n+1}=(1-k)e_{n}$ illustrates the difference. For $e_{0}\ne0$ and $k>1$, its sign is $(-1)^n \operatorname{sign}(e_{0})$, regardless of whether its magnitude shrinks or grows.

| Gain and initial error | Full error sequence         | Full-state recurrence   |
|------------------------|-----------------------------|-------------------------|
| $k=3/2$, $e_{0}=1$     | 1, $-1/2$, $1/4$, $-1/8$, … | No; magnitude decreases |
| $k=2$, $e_{0}=1$       | 1, $-1$, 1, $-1$, …         | Least period two        |
| $k=3$, $e_{0}=1$       | 1, $-2$, 4, $-8$, …         | No; magnitude increases |

All three have period-two sign reports. Only the middle trajectory has period-two full states. The first remains a damped oscillation under the declared descriptive convention.

<a name="section-53-2"></a>

## 53.2 Periodic Orbits and Limit Cycles

**[Definition 53.2.1](chapter-53.md#section-53-2).** In the planar smooth autonomous systems considered here, call a nonconstant periodic orbit a limit cycle when it is isolated among periodic orbits: some neighborhood of its closed curve contains no other periodic orbit. Isolation does not, by definition, require attraction.

**[Definition 53.2.2](chapter-53.md#section-53-2).** Apply Chapter 52’s separate tests. Orbital Lyapunov stability means that sufficiently small initial distances from the orbit remain small. Local orbital attraction means that distances tend to zero from a neighborhood. Both together give asymptotic orbital stability. Distance is to the whole orbit, rather than to one prescribed timed position on it.\[17\]

An isolated cycle can repel or attract from only one side. For explicit local constructions on an annulus around radius $a>0$, set $u=r-a$ and $\dot{\theta}=\omega>0$. The law $\dot{u}=u$ repels on both sides. The law $\dot{u}=u^{2}$ approaches $u=0$ from $u<0$ and departs from $u>0$. In both cases the circle is isolated and periodic; neither is attracting from a full neighborhood. These are local examples, without any claim about continuation after a trajectory leaves the annulus.

By contrast, $\dot{z}=i\omega z$ has a periodic circle at every positive radius. None is isolated. A changed radius persists, so no individual circle attracts a neighborhood. Periodic motion alone supplies neither isolation nor amplitude selection.

<a name="section-53-3"></a>

## 53.3 EX07 in the Full State Carrier

Concepts · [Amplitude](appendix-i.md#term-amplitude) · [Phase](appendix-i.md#term-phase)

Take $z=x+iy\in\mathbb{C}$ with Euclidean distance and fixed $\mu,g,\omega>0$:

$$
\dot z=[\mu-g|z|^2+i\omega]z.
$$

In Cartesian coordinates, $\dot{x}=(\mu-g(x^{2}+y^{2}))x-\omega y$ and $\dot{y}=\omega x+(\mu-g(x^{2}+y^{2}))y$. This polynomial vector field is smooth, including at the origin.

For $z\ne0$, write $z=r \exp(i\theta)$. Substituting $\dot z=(\dot r+i r\dot\theta)e^{i\theta}$ and equating real and imaginary parts gives

$$
\dot r=r(\mu-gr^2),\qquad \dot\theta=\omega.
$$

The phase is an angle modulo $2\pi$; a continuous real-valued lift can be used along each nonzero trajectory. It is undefined at $z=0$. The origin must therefore be handled in Cartesian or complex coordinates: it is an equilibrium, and the only full-state equilibrium because $\omega>0$.

If $r$ has units of amplitude, $\mu$ and $\omega$ have units of inverse time, while $g$ has units of inverse time divided by amplitude squared. No physical energy interpretation is supplied by these units alone.

<a name="section-53-4"></a>

## 53.4 The Selected Amplitude

Concepts · [Amplitude](appendix-i.md#term-amplitude)

The positive radial equilibrium satisfies $\mu-gr^{2}=0$, hence $r_{*}=\sqrt{\mu/g}$. For $0<r<r_{*}$, the radius increases; for $r>r_{*}$, it decreases. This identifies the candidate attracting circle, but the global convergence statement can also be solved exactly.

Let $q=r^{2}$ and $q_{*}=\mu/g$. Then $\dot{q}=2\mu q-2gq^{2}$. For $q>0$, $v=1/q$ obeys $\dot{v}=-2\mu v+2g$. Solving this linear equation yields

$$
q(t)=\frac{q_*}{1+(q_*/q_0-1)e^{-2\mu t}},
\qquad q_0>0,\quad t\ge0.
$$

The denominator is positive. Every positive radius remains between $r_{0}$ and $r_{*}$, exists for all forward times, and tends to $r_{*}$. An off-circle trajectory never reaches $r_{*}$ in finite time: its nonzero initial difference in reciprocal squared radius is multiplied by $e^{-2\mu t}$, which never vanishes.

At $r_{*}$, the two nonzero radial terms $\mu r_*$ and $gr_*^3$ cancel, while the angular motion continues. The equality concerns terms in this declared equation. Identifying them with physical energy supply and loss would require an additional model.

The origin stays separate. It remains zero forever, while arbitrarily small positive radii eventually exceed $r_{*}/2$. It is unstable despite boundedness of every trajectory.

<a name="section-53-5"></a>

## 53.5 The Periodic Attracting Circle

Concepts · [Amplitude](appendix-i.md#term-amplitude) · [Basin](appendix-i.md#term-basin)

On $\Gamma=\{z:|z|=r_{*}\}$, the exact trajectory is

$$
z(t)=r_*e^{i(\omega t+\theta_0)},\qquad
T=\frac{2\pi}{\omega}.
$$

This $T$ is the fundamental period: a nonzero complex state returns exactly when $\omega T$ is an integer multiple of $2\pi$, and one revolution gives the least positive choice.

Every off-circle positive radius is strictly monotone. It cannot return to an earlier radius, so its full trajectory cannot be periodic. Thus $\Gamma$ is the only nonconstant periodic orbit and is isolated.

Its distance formula is $d(z,\Gamma)=||z|-r_{*}|$. Radial motion never increases this distance and makes it tend to zero from every $z_{0}\ne0$. Choosing an initial distance less than $\min(\varepsilon,r_{*}/2)$ establishes orbital stability and excludes the origin. Together with convergence, this proves asymptotic orbital stability with basin $\mathbb{C}\setminus\{0\}$.

Trajectories in this basin generally approach periodic motion without becoming periodic themselves. Nor do they converge to one point on $\Gamma$: their phases continue to pass through every angular position.

<a name="section-53-6"></a>

## 53.6 An Exact Return Map

Concepts · [Amplitude](appendix-i.md#term-amplitude)

A return map records successive crossings of a section through the orbit, converting a continuing periodic motion into a fixed-point problem on that section.\[17\]

Choose the positive real ray $S=\{z=r:r>0\}$. Its angular speed is nonzero, so trajectories cross it transversely rather than flow along it. Starting on $S$, the next crossing occurs after exactly $T$. The origin is excluded because it neither crosses the section nor has a phase.

Substituting $t=T$ into the radial solution gives the first-return map

$$
P(r)=\frac{r_*}{\sqrt{1+(r_*^2/r^2-1)e^{-2\mu T}}},
\qquad r>0.
$$

Its fixed point is $r_{*}$. Set $a=e^{-2\mu T}$, so $0<a<1$. In reciprocal squared radius the map has the exact form

$$
\frac{1}{P(r)^2}-\frac{1}{r_*^2}
=a\left(\frac{1}{r^2}-\frac{1}{r_*^2}\right).
$$

After $n$ returns, this difference is $a^n$ times its initial value. This is an exact contraction in the displayed coordinate, rather than a claim of uniform Euclidean contraction for all $r>0$.

Differentiating $P$ at the fixed point gives $P'(r_{*})=a$. This transverse multiplier measures first-order radial recovery per revolution. It lies strictly inside the unit interval. The map’s fixed point represents an entire periodic orbit; it is not a full-state equilibrium of the original continuous system.

<a name="section-53-7"></a>

## 53.7 Recovery of Radius and Retention of Phase

Concepts · [Amplitude](appendix-i.md#term-amplitude) · [Phase](appendix-i.md#term-phase) · [Recovery](appendix-i.md#term-recovery)

For any $z_{0}\ne0$ with initial phase $\theta_{0}$, compare its trajectory with the circle trajectory having that same phase. Their distance is exactly $|r(t)-r_{*}|$, which tends to zero. Every such trajectory therefore approaches a particular timed circle trajectory once the phase is selected from its own initial state.

That does not restore the timing of a different reference. Against $z_{\mathrm{ref}}(t)=r_{*}\exp(i\omega t)$, an initial phase offset $\eta$ gives

$$
\lim_{t\to\infty}|z(t)-z_{\mathrm{ref}}(t)|
=2r_*|\sin(\eta/2)|.
$$

The limit is positive unless $\eta$ is zero modulo $2\pi$. One can align the asymptotic trajectory by a constant time shift $\eta/\omega$; convergence after that choice differs from recovery of an already prescribed timing.

A purely radial perturbation leaves $\theta$ unchanged in this model. A general small Cartesian perturbation can change both radius and angle. The radius recovers while the angular offset persists. A reset exactly to the origin leaves the basin and stops the motion entirely.

Linearization along the circle makes the two responses explicit. With radial deviation $\rho$ and angular deviation $\eta$, the first-order equations are $\dot{\rho}=-2\mu\rho$ and $\dot{\eta}=0$. For the linearized fixed-time evolution over one period, their factors are $e^{-2\mu T}$ and 1. The return map removes the phase direction by taking a section. The unit phase factor expresses persistent time translation; it does not contradict transverse attraction.

<!-- FIGURE_INSERT_BEGIN 22 -->

<a name="figure-22"></a>

### Figure 22. Amplitude recovery with phase retention

<img src="../images/plate-22.svg" alt="Figure 22. Amplitude recovery with phase retention. The full reading and scope follow this plate.">

The attracting periodic orbit may recover radius while leaving phase offsets intact. Compare solutions of $\dot r=r(\mu-g r^2)$ and $\dot\theta=\omega$ for $\mu,g,\omega>0$. $$ r_*=\sqrt{\mu/g},\qquad r(t)\to r_*\ (r(0)>0),\qquad \theta(t)=\theta_0+\omega t. $$

**Reading the figure.** Both paths approach the same dashed circle, one from outside and one from inside. Their radial difference decays, while their initial phase offset can persist because both phases advance at the same rate.

**Scope.** [Chapter 53.7](chapter-53.md#section-53-7): the paths illustrate the radial/phase equations; they are geometrically schematic spirals, not numerical trajectories of a particular calibrated system. The origin remains a separate equilibrium.

\[Drawing: see [Figure 22](chapter-53.md#figure-22) in the PDF.\]

<!-- FIGURE_INSERT_END 22 -->

<a name="section-53-8"></a>

## 53.8 When Amplitude Changes Also Shift Timing

EX07’s constant angular speed is a substantive assumption. A modified mathematical model keeps exactly the same radius dynamics while changing the phase equation:

$$
\dot z=\left[\mu-g|z|^2
+i\bigl(\omega+c(|z|^2-r_*^2)\bigr)\right]z,
\qquad c\in\mathbb R.
$$

The attracting circle and its angular speed $\omega$ remain unchanged. Away from it, however, $\dot{\theta}=\omega+c(r^{2}-r_{*}^{2})$. The coefficient $c$ has the same units as $g$.

Since $d(\log r)/dt=\mu-gr^{2}=-g(r^{2}-r_{*}^{2})$, the adjusted phase satisfies

$$
\frac{d}{dt}\left[\theta+\frac{c}{g}\log\left(\frac r{r_*}\right)\right]=\omega.
$$

As $r(t)\to r_{*}$, the logarithmic term tends to zero. Consequently

$$
\theta(t)-\omega t\longrightarrow
\theta_0+\frac{c}{g}\log\left(\frac{r_0}{r_*}\right)
$$

for a chosen real phase lift. Even a purely radial initial perturbation can now leave a lasting phase shift. The circle still attracts, and its amplitude still recovers.

Thus amplitude recovery does not generally imply unchanged timing, even when the perturbation initially changes only amplitude. The zero coupling $c=0$ recovers EX07’s simpler result. These are consequences of the displayed laws, not empirical claims about every oscillator.

<a name="section-53-9"></a>

## 53.9 Damped and Neutral Comparisons

Changing coefficients changes the model. In the same algebraic family, retain $\omega>0$ but allow the following explicitly different regimes:

| Radial parameters | Radius from $r_{0}>0$                                | Nonzero periodic circle              |
|-------------------|------------------------------------------------------|--------------------------------------|
| $\mu>0$, $g>0$    | Approaches $\sqrt{\mu/g}$                            | One, isolated and attracting         |
| $\mu=0$, $g>0$    | $r_0/\sqrt{1+2gr_0^2t}$, tending to zero             | None                                 |
| $\mu<0$, $g>0$    | Decreases to zero, with $r(t)\leq r_{0} \exp(\mu t)$ | None                                 |
| $\mu=0$, $g=0$    | Remains $r_{0}$                                      | Every positive radius; none isolated |

In particular, setting $\mu=0$ alone does not produce the undamped family while $g>0$ remains. Cubic decay is still present. The constant-radius rotation requires removing both radial terms.

The second row follows by integrating $\dot{r}=-gr^{3}$. The third follows from $\dot{r}\leq \mu r$ and positivity. Both continue rotating with angular rate $\omega$ as their radii decay. A signed Cartesian coordinate crosses zero repeatedly, yet the shrinking full state never repeats.

For comparison, the purely linear damped model $\dot{z}=(-\alpha+i\omega)z$, $\alpha>0$, has $r(t)=r_{0} \exp(-\alpha t)$. Damped oscillation approaches an equilibrium; the attracting limit cycle instead approaches a positive-amplitude continuing motion. Neither should be inferred merely from a finite record of alternating signs.

<a name="section-53-10"></a>

## 53.10 Which Observable Repeats?

On $\Gamma$, the radius report is constant, the complex state has period $T$, and the report $z^{2}$ has fundamental period $T/2$. Squaring identifies opposite states $z$ and $-z$, so a half-revolution becomes an exact return of that report. The shorter reported period does not shorten the full orbit.

The radius is an exactly closed reduced state: its future follows $\dot{r}=r(\mu-gr^{2})$, including the fixed origin. Its attracting radial equilibrium represents moving fine states on $\Gamma$. Closure does not mean that phase has been retained.

The single coordinate $x=\operatorname{Re}(z)$ need not be closed. On $\Gamma$, phases $\theta$ and $-\theta$ give the same $x=r_{*}\cos\theta$ but opposite velocities $\dot{x}=-\omega r_{*}\sin\theta$ when $\sin\theta\ne0$. The same reported position can therefore have different immediate futures. A radius reduction and a position-only report discard different information.

Even averaging changes the question. The time average of $z$ over one circle period is zero, while the trajectory never passes through the origin. A zero mean is neither a zero instantaneous state nor a state-space equilibrium.

<a name="section-53-11"></a>

## 53.11 What Sampling Can Hide

Sample a trajectory on $\Gamma$ at equal intervals $\Delta>0$. Its samples are

$$
z_n=r_*e^{i(\theta_0+n\omega\Delta)}.
$$

If $\Delta=T$, every sample is identical despite continuing motion between samples. If $\Delta=T/2$, the samples have least period two.

More generally, when $\omega\Delta/(2\pi)=p/q$ in lowest terms with $q>0$, the sampled full states have least period $q$. If that ratio is irrational, no positive integer number of samples completes an exact revolution count, so the sampled sequence has no exact period even though the continuous trajectory is periodic.

These statements assume exact parameters and exact sampling of the stated model. Finite noisy measurements alone do not establish irrationality or an infinite-time recurrence theorem. Sampling an off-circle trajectory also retains its changing radius: equal phase at each sample does not make those full samples equal.

<a name="section-53-12"></a>

## 53.12 More Than One Periodic Component

**[Result 53.12.1](chapter-53.md#section-53-12).** A second distinction appears when the full state contains two angular variables. Consider the uncoupled torus model

$$
\dot\theta_1=\omega_1,\qquad
\dot\theta_2=\omega_2,\qquad \omega_1,\omega_2>0,
$$

with each angle taken modulo $2\pi$. Each component repeats with its own period. A full-state period $T$ would require $\omega_{1}T=2\pi m$ and $\omega_{2}T=2\pi n$ for positive integers $m,n$. Therefore it requires $\omega_{1}/\omega_{2}=m/n$.

An irrational frequency ratio prevents any full-state period. This two-frequency motion is quasiperiodic, rather than a periodic orbit with an unusual period. Conversely, a rational ratio supplies a common period. Periodic components do not by themselves establish a periodic joint state.

No coupling or locking mechanism has been included here. [Chapter 54](chapter-54.md) adds a specified coupling law.

<a name="section-53-13"></a>

## 53.13 Dynamic Balance as a Specified Recovery

EX07 selects a radius through opposing radial terms while preserving angular advance. Its stable object is a closed orbit, its basin excludes the origin, and its recovery concerns distance transverse to the orbit. Phase displacement survives; with amplitude–phase coupling, a transient radial change can create further timing displacement.

The distinctions can now be stated precisely. Oscillation identifies a recurring variation under a declared description. Periodicity requires exact full-state repetition. A limit cycle adds isolation. Stability controls deviations; attraction makes the relevant distance tend to zero. Each observable and sampling rule can preserve or conceal different parts of this structure.

The example establishes one explicit form of continuing balance. Opposed terms can select a persistent pattern without stopping motion or undoing every effect of a disturbance. Extending that conclusion to another system requires its state variables, evolution, observable, and perturbations to be specified.

SOURCE NOTE

\[17\] Russ Tedrake, Underactuated Robotics, “Simple Models of Walking and Running,” sections “Limit Cycles” and “Poincaré Maps,” and “Algorithms for Limit Cycles,” selected “Lyapunov analysis” and transverse-coordinate discussion. These provide the orbital-distance and return-map framework. The EX07 formulas and amplitude–phase extension above are derived directly from their displayed equations. <https://underactuated.mit.edu/simple_legs.html> <https://underactuated.mit.edu/limit_cycles.html>
