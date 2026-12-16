[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 289](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=289) · [Previous](chapter-41.md) · [Next](chapter-43.md)

# CHAPTER 42 Observables and the Choice of Description

One process can approach a stable amplitude, continue moving around a circle, alternate between positive and negative positions, and produce a constant sequence of sampled reports. These descriptions can all be correct. They concern different functions of the state or different observation times.

The question is which description supports the intended inference. A useful account identifies what is observed, when it is observed, and which distinctions the answer requires.

<a name="section-42-1"></a>

## 42.1 The Observable, Its Value, and the Record

Concepts · [Observable](appendix-i.md#term-observable)

In the present classical models, an observable is a specified function

$$
o:X\to V
$$

from a represented state carrier to a value carrier. The output may be a number, vector, tuple, category, or another structured object. An ideal observation of state $x$ is its value $o(x)$.

The function and its value have different roles. The position rule is one function; position 3 is one possible result. A record should also retain the observed object, time, units or category convention, and relevant reporting conditions.

A measured report need not equal the ideal value exactly. Accuracy and calibration belong to the account connecting the recording procedure with $o(x)$. The mathematical function alone supplies no evidence that this connection held in a particular case.

Observables need not discard distinctions. The identity observation on $X$ retains its full represented state. Completeness is assessed against the declared carrier and question.

<a name="section-42-2"></a>

## 42.2 What a Snapshot Retains

Take $X=\mathbb{R}^{2}$ with states $(x,v)$, where $x$ is position relative to a fixed origin and $v$ is velocity. Position, velocity, position sign, and position magnitude are respectively

$$
o_x(x,v)=x,\quad o_v(x,v)=v,\quad
o_s(x,v)=\operatorname{sign}(x),\quad o_m(x,v)=|x|.
$$

At one instant, position alone does not determine velocity on this carrier: $(0,1)$ and $(0,-1)$ have the same position and different rates. Velocity alone does not determine position: $(0,1)$ and $(2,1)$ share a velocity.

Sign identifies the positive side, negative side, or origin while merging different distances on each side. Magnitude identifies distance while merging positions $x$ and $-x$. Neither report determines the unobserved velocity here.

The joint report $(x,v)$ recovers the full declared state. Restricted carriers can also make one component sufficient. A claim that an observable cannot answer something must therefore retain the subject scope.

A zero velocity is an instantaneous statement. It can occur at a turning point of a continuing motion. Calling it rest throughout an interval requires a temporal claim.

<a name="section-42-3"></a>

## 42.3 A Reading and a Trajectory

For a continuous-time trajectory $\gamma(t)$, the observed trajectory is $t\mapsto o(\gamma(t))$. For sampled times $t_{n}$, the record instead contains the pairs $(t_{n},o(\gamma(t_{n})))$. The times belong to the information available.

When position is differentiable and an exact position history is known near $t$,

$$
v(t)=\lim_{\Delta t\to0}
\frac{x(t+\Delta t)-x(t)}{\Delta t}.
$$

This reconstruction uses a history and a differentiability assumption. It does not follow from one position reading.

Two readings at distinct times supply a finite difference, the average position-change rate between those times. They do not generally determine the instantaneous derivative. Additional model assumptions may permit that recovery, but their contribution must be stated.

Snapshot sufficiency and history sufficiency are consequently different questions. An observable that merges present states may still distinguish them through their subsequent records.

<a name="section-42-4"></a>

## 42.4 Sign and Magnitude of the Same Discrete Process

Return to EX05. Fix $a>0$ and use

$$
x_{n+1}=-ax_n,\qquad
x_n=(-a)^n x_0.
$$

For $x_{0}\ne0$, the sign alternates forever. Magnitude follows a different rule:

$$
\operatorname{sign}(x_{n+1})=-\operatorname{sign}(x_n),
\qquad |x_{n+1}|=a|x_n|.
$$

If $0<a<1$, magnitude tends to zero. If $a=1$, it remains constant. If $a>1$, it grows without bound. The sign pattern is identical in all three regimes when the initial signs agree.

Thus the sign record cannot distinguish contraction from expansion in this family. The magnitude record cannot tell whether the initial state was positive or negative.

For $0<a<1$, the full scalar state converges to zero while its nonzero sign reports continue alternating. Sign is discontinuous at zero, so that behavior does not contradict convergence of $x_{n}$.

The sign sequence has period two for every nonzero start. The full scalar trajectory has period two only when $a=1$. A recurring report does not establish recurrence of the represented state.

<a name="section-42-5"></a>

## 42.5 Radius and Phase

EX07 supplies a continuous process with another separation. On the complex plane, stipulate

$$
\dot z=[\mu-g|z|^2+i\omega]z,
\qquad \mu,g,\omega>0.
$$

For $z\ne0$, write $r=|z|$ and let phase be the unit complex value $\eta=z/|z|$. Substitution gives

$$
\dot r=\mu r-gr^3,\qquad
\dot\eta=i\omega\eta,\qquad
r_*=\sqrt{\mu/g}.
$$

Below $r_{*}$ the positive radius increases; above it the radius decreases. The smooth radial equation keeps a trajectory between its initial radius and $r_{*}$. Its monotone limit must be a positive zero of $\mu r-gr^{3}$, hence $r_{*}$. On the circle $r=r_{*}$, radius is constant while phase continues rotating. The circle supports motion; its points are not fixed points.

Phase retains the position around the circle. It is undefined at $z=0$, where there is no direction from the origin. Assigning phase zero there would add a convention, not recover an existing angular direction.

If a real angle is used, specify its branch or work modulo $2\pi$. The expression $\arctan(\operatorname{Im}(z)/\operatorname{Re}(z))$ loses quadrant information: $z$ and $-z$ have the same ratio when it is defined. A two-argument angle convention distinguishes the quadrants. A jump across a chosen angle branch does not imply a jump of $z$.

The pair $(r,\eta)$ reconstructs every nonzero $z$ by $z=r\eta$. On the known circle $r=r_{*}$, phase alone identifies the full state. Radius alone does not. Neither universal incompleteness nor universal sufficiency follows from the word observable.

<a name="section-42-6"></a>

## 42.6 Several Patterns on One Orbit

Restrict the oscillator to its circle and set $\theta(t)=\omega t+\theta_{0}$. Define position $x(t)=\operatorname{Re}(z(t))$ and velocity $v(t)=dx/dt$. The following reports concern this same orbit:

| Observable         | Value along the orbit             | Retained description                                   |
|--------------------|-----------------------------------|--------------------------------------------------------|
| Position $x$       | $r_{*} \cos\theta$                | Location on the selected real axis                     |
| Velocity $v$       | $-\omega r_* \sin\theta$          | Instantaneous change of that position                  |
| Position sign      | $\operatorname{sign}(\cos\theta)$ | Side of the real-axis origin, including zero crossings |
| Position magnitude | $r_{*} \lvert\cos\theta\rvert$    | Distance along that axis                               |
| Radius             | $r_{*}$                           | Constant distance in the complex plane                 |
| Phase $\eta$       | $\exp(i\theta)$                   | Continuing position around the circle                  |

Full-state motion, position, and phase have period $2\pi/\omega$. Position magnitude has period $\pi/\omega$. Radius is constant. Its constancy conceals continuing motion; the shorter magnitude period merges the two opposite positions visited half a turn apart.

Position magnitude and oscillator amplitude must therefore be distinguished. The former varies from zero to $r_{*}$ on this orbit; the latter is its constant radius.

Likewise, an unwrapped real angle increases continuously as $\theta_{0}+\omega t$, while its unit-circle phase repeats. The accumulating turn count belongs to the unwrapped description.

<a name="section-42-7"></a>

## 42.7 When a Report Predicts Its Own Evolution

Concepts · [Observable](appendix-i.md#term-observable)

An observable does not automatically supply a closed update for its values. For a discrete state update $F$, exact closure requires a map $G$ on $o[X]$ satisfying

$$
o\circ F=G\circ o.
$$

**[Result 42.7.1](chapter-42.md#section-42-7).** Such a $G$ exists exactly when $o(F(x))$ agrees for every pair of states with the same current report. This is the fiber condition developed earlier.

For continuous-time evolution $\Phi_{t}$ with $t\geq0$, the corresponding demand is a compatible evolution $\Psi_{t}$ with $o(\Phi_{t}(x))=\Psi_{t}(o(x))$. Parameters and any inputs needed for prediction must be retained.

Both radius and phase are closed for EX07 on the nonzero carrier. Position alone is not. On the circle, $z=ir_{*}$ and $z=-ir_{*}$ both have real position zero, but their position derivatives are $-\omega r_*$ and $+\omega r_*$. Their next positions therefore cannot be predicted from the shared current position alone.

A joint record can repair that loss. On this circle, $x$ and $v$ determine $z=x-iv/\omega$. Predictive adequacy concerns the selected law and scope, alongside the observable’s present-state discrimination.

<a name="section-42-8"></a>

## 42.8 Sampling and Apparent Rest

Observation times can suppress change even when the observable retains the full state. Sample the circular orbit at $t_{n}=n\Delta t$. If $\Delta t=2\pi/\omega$, then

$$
z(t_n)=z(0)\qquad\text{for every }n.
$$

The sampled full-state sequence is constant, although the state moves throughout every interval. More precise readings at those same times do not reveal the intervening turns.

If the frequency is unknown, frequencies $\omega$ and $\omega+2\pi m/\Delta t$ give identical samples on this circle for integer $m$, provided both frequencies satisfy the model’s positive-frequency condition. This ambiguity is relative to the sampling schedule and candidate family.

A known law can predict the motion between readings. A constant sampled record alone does not establish that law or continuous rest. Observable selection, sampling interval, and model knowledge contribute different information.

<!-- FIGURE_INSERT_BEGIN 10 -->

<a name="figure-10"></a>

### Figure 10. Regular samples can conceal different motion

<img src="../images/plate-10.svg" alt="Figure 10. Regular samples can conceal different motion. The full reading and scope follow this plate.">

Keep the sample interval $\Delta$ and all sample values fixed while changing the continuous angular frequency. Even perfect samples of the full state may miss complete revolutions between observations. $$ z_{\omega}(t)=e^{i\omega t},\qquad \omega_1=\frac{2\pi}{\Delta},\quad \omega_2=\frac{4\pi}{\Delta},\qquad z_{\omega_1}(n\Delta)=z_{\omega_2}(n\Delta)=1. $$

**Reading the figure.** The continuous traces complete different numbers of cycles between the same observation times. Here every observed state equals $1$; a constant sampled record therefore cannot establish continuous rest or distinguish the two positive frequencies.

**Scope.** Exact uniform sampling at $t_n=n\Delta$ of the stipulated unit-circle model, with phase zero at $t=0$. The curves display real parts; the equality of full complex sampled states follows separately from the equation. Other sampling schedules or prior frequency bounds can remove this particular ambiguity.

\[Drawing: see [Figure 10](chapter-42.md#figure-10) in the PDF.\]

<!-- FIGURE_INSERT_END 10 -->

<a name="section-42-9"></a>

## 42.9 An Observable Chosen for an Action Question

EX09 shows why the practical question can require a combination of coordinates. Retain its ideal fixed-height support model, with $G,h,b>0$, $\omega_{0}=\sqrt{G/h}$, state $(x,v)$, and support input $p$ satisfying $|p|\leq b$:

$$
\dot x=v,\qquad
\dot v=\omega_0^2(x-p),\qquad
\xi=x+\frac{v}{\omega_0}.
$$

Differentiation gives $\dot\xi=\omega_0(\xi-p)$. The observable $\xi$ combines position and velocity for this model’s nominal capture-interval test $|\xi|\leq b$.

The states $(0,0)$ and $(0,2\omega_0 b)$ have identical position but $\xi$-values 0 and $2b$. The first passes that test; the second fails. A centered-position reading cannot answer the question across this state carrier.

Observing $\xi$ answers interval membership exactly without identifying $x$ and $v$ separately. Its sufficiency is relative to that criterion. Other questions, such as the present position, still require information $\xi$ alone can lose.

The calculation concerns the stipulated model and nominal test. Disturbances, uncertainty in the reported $\xi$, and observation gaps require the additional conditions recorded in EX09; a coordinate choice does not itself implement a controller.

<a name="section-42-10"></a>

## 42.10 Changing the Observable Can Change Opposition

Observable choice also changes a comparison of effects. On $X=\mathbb{R}$, let $A(x)=x+1$ and $B(x)=x-1$, with both actions available everywhere.

From $x=0$, the observable $q(x)=x$ records effects +1 and −1. Under $q_{2}(x)=x^{2}$, both resulting values are 1 and both effects are +1. The actions remain inverse transformations, while their separate effects from the same start cease to have opposite signs.

This is a changed question about unchanged transitions. It does not show that the actions lost their inverse relationship.

A common affine re-expression $q'=\alpha q+\beta$ with $\alpha\ne0$ behaves differently: each effect is multiplied by $\alpha$, so the product of two effects is multiplied by $\alpha^{2}>0$. Their opposition is preserved. Choosing another feature and changing its numerical expression need not have the same consequences.

<a name="section-42-11"></a>

## 42.11 Choosing the Description

A suitable observable depends on the intended question, available readout, admitted states, dynamics, and observation schedule. Test whether the desired answer is constant on its fibers, whether prediction needs more state or history, and whether sampling hides the changes being investigated.

For a formal readout $o(x)$, choosing $o$ changes the report while retaining the stipulated state law. A measurement process that changes the state requires an interaction rule as well. The value function alone does not specify that process.

The examples establish several useful choices without requiring one universal description. Position answers a location question; position sign and magnitude separate side from distance; phase and radius separate continuing motion from amplitude; $\xi$ combines coordinates for a particular action criterion.
