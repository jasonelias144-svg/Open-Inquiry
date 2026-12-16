[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 415](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=415) · [Previous](chapter-58.md) · [Next](chapter-60.md)

# CHAPTER 59 Observation, Timing, and Control

An observation can improve knowledge while the state continues to move. A controller can also receive frequent reports whose contents are already old. The usefulness of information therefore depends on when it describes the state, when it becomes available, and what action can take effect.

This chapter follows EX09 through a specified interval without new observations. It derives the possible states during that interval, calculates a time budget for handing control to the previous chapter’s feedback, and distinguishes that construction from sensing delay, actuation delay, and sampled centering.

<a name="section-59-1"></a>

## 59.1 Observations and the Rule That Uses Them

An exact observation can be represented by a report $y=h(z)$ of a state $z$. A report can be exact about one component while remaining partial about the full state. Measurement error requires an additional error model; a deterministic map alone does not describe every noisy observation.

For EX09, $\xi=x+\dot{x}/\omega_{0}$. Exact position alone does not determine $\xi$ when velocity is unknown: the same $x$ with different velocities gives different $\xi$. An error radius $\varepsilon$ is likewise distinct from a signed error realization.

A control action $p(t)$ is the value applied at a time. A policy is the rule selecting actions from available reports, time, or retained history. Integral memory requires an internal accumulated state; a derivative-based rule requires an available derivative or a specified estimate of it. A controller that updates its model can also use feedback. These descriptions need not be mutually exclusive categories.

Holding one action between reports can be part of an observation-based policy, even though the action does not change during that interval.

<a name="section-59-2"></a>

## 59.2 The Holding Contract

Retain

$$
\dot\xi=\omega_0(\xi-p)+d,\qquad
|p|\le b,\quad |d(t)|\le D,\quad
0\le D<\omega_0b,\qquad R=b-\frac{D}{\omega_0}>0.
$$

Use the disturbance histories and units declared in [Chapter 58](chapter-58.md). At time zero, an available estimate $\hat{\xi}$ has a valid enclosure $|\xi(0)-\hat{\xi}|\leq\varepsilon$. Hold the already applied pressure at $p(t)=\hat{\xi}$ until time $\tau$. This requires $|\hat{\xi}|\leq b$.

The estimate is fixed during the gap. No new report changes the pressure before $\tau$. There is no additional actuator lag or pressure-rate limit in this construction.

At $\tau$, suppose a current exact observation becomes available and the continuous exact-state feedback of [Chapter 58](chapter-58.md) takes effect immediately. Continued exact observation after $\tau$ is part of this particular handover contract. The consequences of receiving only one further measurement will be considered separately.

<a name="section-59-3"></a>

## 59.3 Deriving the Possible Interval

Set $e(t)=\xi(t)-\hat{\xi}$. Since $p=\hat{\xi}$ throughout the gap,

$$
\dot e=\omega_0e+d,\qquad
e(t)=\exp(\omega_0t)\,e(0)+
\int_0^t \exp(\omega_0(t-s))\,d(s)\,ds.
$$

Taking the largest possible magnitude gives

$$
|e(t)|\le w(t),\qquad
w(t)=\varepsilon e^{\omega_0t}
 +\frac{D}{\omega_0}(e^{\omega_0t}-1).
$$

Thus the possible interval at time $t$ is $I_{t}=[\hat{\xi}-w(t),\hat{\xi}+w(t)]$. The function $w$ is its half-width; its full width is $2w$.

For the declared class, this interval is exact at each time. The upper endpoint is attained by $e(0)=\varepsilon$ and the constant disturbance $d=D$; the lower endpoint uses the opposite signs. Every intermediate value is obtained by scaling both choices by a common factor between −1 and 1. If additional information correlates or restricts those choices, this interval may instead be a conservative enclosure.

The center remains $\hat{\xi}$ because the held pressure equals that center. The half-width satisfies $w(0)=\varepsilon$ and $\dot{w}=\omega_{0}w+D\geq0$.

<a name="section-59-4"></a>

## 59.4 Handing over to Exact Feedback

Every candidate state lies in the preserved set $K=[-R,R]$ at $\tau$ exactly when

$$
I_\tau\subseteq K
\quad\Longleftrightarrow\quad
|\hat\xi|+w(\tau)\le R.
$$

Because $w$ is nondecreasing and the center is fixed, this endpoint condition also keeps every candidate in $K$ throughout the preceding gap. At $\tau$, the current exact observation allows the controller to select $p=(b/R)\xi$, with clipping outside $K$ as already specified. [Chapter 58](chapter-58.md) then preserves $K$ for every subsequent admitted disturbance.

This combines two arguments: a finite hold that retains $K$ and an immediately available feedback that preserves it afterward. The inequality alone does not specify the second part.

A single exact measurement at $\tau$ only identifies the current state. If it initializes another hold, the uncertainty starts growing again under that new policy. Indefinite continuous-feedback guarantees cannot be inferred from one exact readout.

Since $I_{\tau}$ is exact under the declared information, failure of the inequality means some admitted initial-state/disturbance choice misses $K$ at handover. It does not mean every realized trajectory misses $K$, or that every alternative policy during the gap would fail.

<a name="section-59-5"></a>

## 59.5 Nominal Feasibility and Robust Response Margin

The weaker condition $|\hat{\xi}|+w(\tau)\leq b$ places every candidate inside the nominal capture interval. It says where nominal capture could begin if future disturbances cease, under Chapter 56’s ideal model.

The robust handover condition instead uses $R=b-D/\omega_{0}$. It retains room for the full continuing disturbance class. A candidate can lie inside $[-b,b]$ while lying outside $K$.

Pressure admission is a third condition: $|\hat{\xi}|\leq b$ permits the held action itself. It does not guarantee that the resulting state remains inside either interval.

These questions therefore retain separate objects: an available action, a state from which nominal capture is possible, and a state from which the specified robust feedback can preserve its set.

<a name="section-59-6"></a>

## 59.6 Calculating the Time Budget

For either chosen half-width $A=R$ or $A=b$, put $H_{A}=A-|\hat{\xi}|$ and $a=D/\omega_{0}$. The condition becomes $w(\tau)\leq H_{A}$.

If $\varepsilon+a>0$ and $H_{A}\geq \varepsilon$, rearrangement gives

$$
0\le\tau\le\tau_A,\qquad
\tau_A=\frac{1}{\omega_0}
\log\!\left(\frac{H_A+a}{\varepsilon+a}\right).
$$

The logarithm has a dimensionless positive argument. If $H_{A}<\varepsilon$, no nonnegative gap satisfies this condition, including the initial time. Equality $H_{A}=\varepsilon$ gives only $\tau=0$ when $\varepsilon+a>0$. A positive time budget requires a positive initial margin.

If $\varepsilon=D=0$, then $w(t)=0$ for all $t$. The hold has no finite time limit from this interval test, provided $|\hat{\xi}|\leq A$. It leaves $\xi$ exactly at $\hat{\xi}$ in the declared nominal scalar model.

With $D=0$ and $\varepsilon>0$, the bound reduces to $\log(H_{A}/\varepsilon)/\omega_{0}$. With $\varepsilon=0$ and $D>0$, it becomes $\log(1+\omega_{0}H_A/D)/\omega_{0}$. These branches explain why uncertainty in the initial state and disturbance accumulated afterward cannot always be substituted for one another.

At $\tau_{A}$, boundary membership is allowed. A requirement for strict interior reserve needs a strict inequality or a smaller chosen half-width. The budget is a property of the specified hold and handover, not a universal reaction time.

<a name="section-59-7"></a>

## 59.7 One Model, Two Different Deadlines

Use the preceding chapter’s parameters: $b=0.10$ m, $\omega_{0}=\sqrt{9.81}$ s⁻¹, $D=0.10$ m/s, $\hat{\xi}=0.040$ m, and $\varepsilon=0.010$ m. Then $R\approx0.06807246$ m.

The robust handover budget is $\tau_{R}\approx0.11442883$ s. The nominal-interval budget is $\tau_{b}\approx0.25064964$ s. The latter is more than twice as long because it does not retain the continuing-disturbance allowance.

| Gap time   | Half-width $w$ (m) | Largest candidate magnitude (m) | All candidates in $K$ | All candidates in nominal interval |
|------------|--------------------|---------------------------------|-----------------------|------------------------------------|
| 0 s        | 0.01000            | 0.05000                         | Yes                   | Yes                                |
| 0.100 s    | 0.02542            | 0.06542                         | Yes                   | Yes                                |
| $\tau_{R}$ | 0.02807            | 0.06807                         | Boundary              | Yes                                |
| 0.200 s    | 0.04651            | 0.08651                         | No                    | Yes                                |
| $\tau_{b}$ | 0.06000            | 0.10000                         | No                    | Boundary                           |

The boundary rows refer to the exact expressions for $\tau_{R}$ and $\tau_{b}$; displayed lengths and decimal times are rounded. At 0.200 s, the nominal test still passes while the robust handover guarantee has already failed.

For the upper extreme, $\xi(t)=\hat{\xi}+w(t)$ is an actual admitted trajectory, not just a numerical error bar. Other histories can give smaller deviations. None of these illustrative times is a measured human or robot response threshold.

<!-- FIGURE_INSERT_BEGIN 27 -->

<a name="figure-27"></a>

### Figure 27. One uncertainty growth, two different deadlines

<img src="../images/plate-27.svg" alt="Figure 27. One uncertainty growth, two different deadlines. The full reading and scope follow this plate.">

While a held control is unchanged, the possible-state interval expands. The same expanding interval reaches the robust handover boundary before it reaches the nominal boundary. $$ w(t)=\varepsilon e^{\omega_0t}+\frac{D}{\omega_0}(e^{\omega_0t}-1),\qquad \underbrace{|\hat\xi|+w(t)\le R}_{\text{robust handover}} \quad\text{or}\quad \underbrace{|\hat\xi|+w(t)\le b}_{\text{nominal membership}}. $$

**Reading the figure.** The solid curve is the exact worst-case half-width for the stipulated hold. The lower dotted threshold is $R-|\hat\xi|$ and the upper dashed threshold is $b-|\hat\xi|$. Their intersections determine two different time budgets.

**Scope.** Chapter 59.2–59.8: $p=\hat\xi=0.040\,$m held constant, $\varepsilon=0.010\,$m, $D=0.100\,$m/s, $b=0.100\,$m, $\omega_0=\sqrt{9.81}\,$s$^{-1}$. The robust handover assumes a suitable subsequent exact-state controller; the deadlines are not universal human reaction times or generic sampling limits.

\[Drawing: see [Figure 27](chapter-59.md#figure-27) in the PDF.\]

<!-- FIGURE_INSERT_END 27 -->

<a name="section-59-8"></a>

## 59.8 Report Age and Sampling Period

An observation has an acquisition time, when it describes the state, and an availability time, when the controller receives it. Its age at a later action time is the difference from its acquisition time.

For periodic acquisition, the sampling period $T_{s}$ and frequency $f$ satisfy $f=1/T_{s}$. They do not determine delivery or actuation latency.

**[Result 59.8.1](chapter-59.md#section-59-8).** Suppose acquisitions occur every $T_{s}$ and each corresponding update takes effect after a fixed total latency $L$, with no losses or reordering. Once the sequence is established, the age of the most recently applied sample ranges from $L$ to just below $L+T_{s}$. Thus a high frequency can coexist with old applied information.

An average frequency alone does not bound the longest gap: reports can arrive in bursts separated by long pauses. A guaranteed gap budget needs an upper bound on the relevant age or update interval, including any admitted jitter and missed reports.

The time $\tau$ in the holding calculation is the actual duration of that specified hold. Replacing it by $1/f$ is justified only by an acquisition-and-update arrangement that makes those quantities coincide.

<a name="section-59-9"></a>

## 59.9 Distinguishing the Delays

In a serial arrangement, let $t_{s}$ be acquisition, $t_{r}$ receipt, $t_{c}$ command selection, and $t_{a}$ application, with $t_{s}\le t_{r}\le t_{c}\le t_{a}$. Delivery/sensing latency is $t_{r} - t_{s}$, decision time is $t_{c} - t_{r}$, and actuation latency is $t_{a} - t_{c}$. Their sum is $t_{a} - t_{s}$ because these timestamps describe successive stages. Overlapping processes need their actual timing rather than an assumed sum.

Sensing latency means the available measurement describes an earlier state. Decision time means the previous input continues while a new action is computed. Actuation latency means a selected command has yet to affect the system. Each calculation must retain the input actually applied during the interval.

For example, a pure input-delay model can be written

$$
\dot\xi(t)=\omega_0\bigl(\xi(t)-v(t-\tau_a)\bigr)+d(t),
$$

where $v$ is the commanded pressure and $\tau_{a}\geq0$ is the delay. Initial command history on $[-\tau_{a},0]$ is needed. This equation does not imply $p=\hat{\xi}$ during the delay.

Sampled-data barrier research explicitly treats held inputs, state uncertainty, and known input delays, including the input history needed to predict the state where a command will apply.\[24\] The particular scalar envelope here follows from its own holding assumptions.

<a name="section-59-10"></a>

## 59.10 Predicting a Stale Observation

Suppose the pressure history actually applied after the initial observation is known. The center propagated from $\hat{\xi}$ is

$$
c(t)=e^{\omega_0t}\hat\xi-
\omega_0\int_0^t e^{\omega_0(t-s)}p(s)\,ds.
$$

The same initial-error and disturbance bounds give $\xi(t)\in[c(t)-w(t),c(t)+w(t)]$. Known input changes the center; it does not remove the uncertainty produced by the initial enclosure and unknown $d$. The endpoint membership test becomes $|c(t)|+w(t)\leq R$, and preservation over an interval requires the test at every time in it.

For constant $p=p_{0}$, $c(t)=p_{0}+(\hat{\xi}-p_{0})e^{\omega_{0}t}$. Only $p_{0}=\hat{\xi}$ recovers the fixed center used earlier.

With $D=\varepsilon=0$ and an old pressure $p_{0}=0$, a nonzero initial $\hat{\xi}$ evolves as $\hat{\xi}e^{\omega_{0}t}$. Holding $p=\hat{\xi}$ instead leaves $\xi$ fixed. Even without disturbance or measurement error, different inputs during a latency produce different futures.

An uncertain applied input needs an additional uncertainty term. A predictor also requires a justified model and input record; calling an old report “current” does not perform that propagation.

<a name="section-59-11"></a>

## 59.11 Sampled Centering Is Another Policy

Consider a separate nominal model with $D=0$, exact observations at $nT$, $T>0$, and pressure held at $p=k\xi_n$ between samples, where $\xi_{n}=\xi(nT)$ and $k>1$. Before any saturation, direct solution gives

$$
\xi_{n+1}=a_T\xi_n,\qquad
a_T=k+(1-k)e^{\omega_0T}
=1-(k-1)(e^{\omega_0T}-1).
$$

Asymptotic convergence of these sample states requires $|a_{T}|<1$, or

$$
0<T<\frac{1}{\omega_0}
\log\!\left(\frac{k+1}{k-1}\right).
$$

At the upper equality, $a_{T}=-1$ and nonzero sample states alternate without decay. A faster continuous-time centering law therefore does not automatically retain its convergence when sampled.

Input admission and the motion between samples still need checking. Here the intermediate multiplier $k+(1-k)e^{\omega_{0}s}$, $0\leq s\leq T$, decreases from 1 to $a_{T}$. Under the strict condition its magnitude is at most 1. Starting with $|\xi_{0}|\leq b/k$ consequently keeps every sample and every intermediate state within that interval, while every held pressure satisfies $|p|\leq b$. The unsaturated calculation is therefore valid for the entire trajectory and yields convergence.

This proves a nominal result for this sampled law and initial region. It does not supply the earlier robust certificate under noisy observations or continuing disturbances. At $k=1$, the multiplier is 1: holding the exact sampled $\xi$ does not center it.

<a name="section-59-12"></a>

## 59.12 Waiting to Learn and Acting on What Is Known

Waiting can be useful when a forthcoming observation will reduce uncertainty or distinguish states requiring different actions. During the wait, however, the state follows the action already in force.

Under the specified hold, an exact observation arriving before $\tau_{R}$ can support the stated handover. An observation arriving later might still reveal a favorable realized state, but the advance guarantee across all admitted possibilities has been lost.

After a new observation, the controller can propagate a revised enclosure using the actual input history. If several trustworthy observations constrain the same current state, their consistent enclosures can be intersected. An empty intersection diagnoses incompatible bounds, records, or model assumptions; it is not proof that the physical state is absent.

Choosing whether to wait, measure, or act optimally requires an objective, a horizon, available actions, and a model of what the observation can reveal. The envelope alone gives a conditional limit on one policy, without assigning a universal value to information.

<a name="section-59-13"></a>

## 59.13 Information with an Available Response

Knowledge and action concern a changing field of possibilities. A sharper report can distinguish alternatives, while time spent obtaining it can alter which responses remain available.

The calculation retains the report’s content and age, the applied input, the uncertainty class, the intermediate trajectory, and the next controller’s requirements. A claim about a safe endpoint becomes a continuing guarantee only when the handover and subsequent policy are supplied.

SOURCE NOTE

\[24\] Andrew Singletary, Yuxiao Chen, and Aaron D. Ames, “Control Barrier Functions for Sampled-Data Systems with Input Delays,” arXiv:2005.06418, 2020. <https://arxiv.org/abs/2005.06418>. Framework reference for zero-order-held control, state uncertainty, intersample requirements, and known input-delay prediction using input history. The scalar envelope, gap budgets, and sampled-centering calculation in this chapter are derived explicitly above.
