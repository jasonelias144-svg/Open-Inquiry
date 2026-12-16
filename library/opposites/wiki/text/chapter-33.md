[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 233](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=233) · [Previous](chapter-32.md) · [Next](chapter-34.md)

# CHAPTER 33 Influence, Dependence, and Feedback Links

A connection can record an observed association, a mathematical dependence, a change in availability, or a modeled causal response. These claims can overlap, but they require different information. A diagram that uses the same arrow for all of them can hide the difference between recording a pattern and explaining how a change propagates.

Feedback adds another requirement: the account must specify how results enter subsequent change. A closed route through a network identifies a structural possibility. Its behavior depends on the rules acting through that route.

<a name="section-33-1"></a>

## 33.1 Different Claims Behind a Connection

The following distinctions extend the relation families introduced in [Chapter 32](chapter-32.md):

| Claim                   | What is specified                                                          |
|-------------------------|----------------------------------------------------------------------------|
| Statistical association | A population or probability model and dependence in its joint distribution |
| Functional dependence   | Inputs, outputs, domain, and a determining function                        |
| Enablement              | An admitted action changing another action’s availability                  |
| Modeled causal response | A permitted intervention, retained equations, and a comparison of outcomes |

These are different kinds of statement, rather than a single ranking. Functional dependence need not identify a causal mechanism. A representation $Y=f(X)$ determines $Y$ from $X$; if $f$ is constant, it does not establish sensitivity to $X$. A causal model can include varying additional inputs, so its output need not be determined by one proposed cause alone. Enablement concerns availability and can coexist with changes in other observables.

The relation label should identify which claim is being made and the conditions under which it holds.

<a name="section-33-2"></a>

## 33.2 The Same Association with Different Intervention Responses

Consider two deliberately constructed models. In each, $U$ is a bit taking values zero and one with equal probability. Define

$$
\begin{aligned}
\mathcal M_1:&\quad X=U,\quad Y=U,\\
\mathcal M_2:&\quad X=U,\quad Y=X.
\end{aligned}
$$

Both models give probability one half to $(X,Y)=(0,0)$ and one half to $(1,1)$. The variables are statistically dependent: $\Pr(X=0,Y=0)=1/2$, whereas $\Pr(X=0)\Pr(Y=0)=1/4$. Both also satisfy $Y=X$ in their unmodified observations.

Now define an intervention within these toys: replace the equation for $X$ by $X=1$, leaving the other equations and the distribution of $U$ unchanged.

| Model          | Remaining equation for $Y$ | Probability that $Y=1$ after the replacement |
|----------------|----------------------------|----------------------------------------------|
| $\mathcal M_1$ | $Y=U$                      | $1/2$                                        |
| $\mathcal M_2$ | $Y=X$                      | 1                                            |

The same observed relationship is compatible with different responses under the declared intervention convention. Observation of $X=Y$ alone does not select between these models.

For another toy, let $X$ and $U$ be independent fair bits and set $Y=X+U$ using ordinary integer addition. At each $X$, two values of $Y$ are admitted. Yet changing $X$ from zero to one at fixed $U$ increases $Y$ by one. Functional description and causal interpretation must retain which inputs are included and which equations survive an intervention.

These calculations concern the stipulated models. Applying their intervention interpretation to a subject requires grounds for treating the retained equations and held-fixed inputs as appropriate to that subject.

<a name="section-33-3"></a>

## 33.3 Enablement Changes What Can Be Done

Let actions $a$ and $b$ have domains $D_{a},D_{b}$ in a state carrier, with update $F_{a}$ for action $a$.

**[Definition 33.3.1](chapter-33.md#section-33-3).** Immediate enablement at $x$ means

$$
x\in D_a,
\qquad x\notin D_b,
\qquad F_a(x)\in D_b.
$$

The definition uses no outcome of $b$ at the original blocked state. An unavailable action has no such outcome under this specification.

For a concrete model, let a state be $(p,y)$, where $p\in\{0,1\}$ is permission and $y\in\mathbb{R}$ is a display. Admit $a$ only at $p=0$ and $b$ only at $p=1$, with

$$
F_a(0,y)=(1,y),
\qquad
F_b(1,y)=(1,y+1).
$$

Action $a$ enables $b$ while leaving the display unchanged. It nevertheless changes the full state through $p$. A variant $F_{a,c}(0,y)=(1,y+c)$ also enables $b$ and changes the display whenever $c\ne0$. Enablement does not require the absence of other effects.

An approval condition in the Mira/Sol network can be developed this way by specifying an action that changes the permission state. The condition edge alone did not assert that approval had occurred or that the required action was available.

<a name="section-33-4"></a>

## 33.4 A Sign Depends on the Comparison

For a differentiable update $x'_j=F_{j}(x)$, a local sensitivity to coordinate $x_{i}$ is

$$
\frac{\partial F_j}{\partial x_i},
$$

with the other input coordinates held fixed. Its sign describes this particular local comparison. Admissible perturbations, units, the state or range considered, and the held-fixed inputs belong with the claim.

Take $y'=x-z$. Changing $x$ while holding $z$ fixed gives a positive sensitivity. If the comparison instead allows the specified dependence $z=2x$ to operate, the resulting expression is $y'=-x$ and the sensitivity is negative. The two signs concern different changes.

Local sensitivity also differs from global dependence. The function $x^{2}$ depends on $x$, although its derivative is zero at $x=0$ and changes sign across zero. A zero derivative at one state does not establish that the input is irrelevant throughout the model.

A mathematical sensitivity becomes a modeled causal influence only with an interpretation of the corresponding change as an intervention that the model represents adequately.

<a name="section-33-5"></a>

## 33.5 From a Static Cycle to a Feedback Rule

A feedback model specifies how observations of an evolving state enter later action. With observation $h$, action-selection rule $\pi$, and state/action transition $G$, its update has the form

$$
T(x)=G(x,\pi(h(x)))
$$

where the selected action is admitted. The resulting state is observed again for the next selection. Continuing the process requires availability at every step. A constant selection rule is a degenerate case in which changing the observation does not change the selected action.

A structural cycle alone supplies none of these rules. For Boolean values zero=false and one=true, EX02’s classical logical conditions $A\Rightarrow B$ and $B\Rightarrow A$ have the two assignments $A=B=0$ and $A=B=1$. Adding $A=\neg B$ makes that specification unsatisfiable. This is a question about compatible truth assignments, with no time evolution yet defined.

Likewise, mutual trust edges can form a graph cycle without specifying how either person’s later state responds to the other’s. A dynamic feedback interpretation requires additional update, timing, and availability conditions. The cycle remains a structural fact before those conditions are supplied.

<a name="section-33-6"></a>

## 33.6 Corrective Input and Closed-Loop Response

Return to a scalar error $e$ with an additive input and a specified correction:

$$
e_{t+1}=e_t+u_t,
\qquad
u_t=-ke_t,
\qquad k>0.
$$

The input has the opposite sign to every nonzero current error. Substitution gives $e_{t+1}=(1-k)e_{t}$. The controller coefficient $-k$ is negative for every admitted $k$, while the complete next-state coefficient $1-k$ is positive for $0<k<1$, zero at $k=1$, and negative for $k>1$.

These signs refer to different maps. For nonzero initial error, the earlier scalar analysis proved that $0<k<2$ gives convergence to zero, $k=2$ preserves an alternating magnitude, and $k>2$ gives alternating growth. An input directed against the current error can overshoot by enough to enlarge the next error.

Calling the correction negative therefore does not identify either the sign or the stability of the entire closed-loop update.

<a name="section-33-7"></a>

## 33.7 One Negative Cycle with Three Stability Regimes

A two-variable example keeps the signed graph unchanged while varying its strength. On $\mathbb{R}^{2}$, use the simultaneous discrete update

$$
F_\lambda(x,y)=(y,-\lambda x),
\qquad \lambda>0.
$$

The $y$-to-next-$x$ coefficient is $+1$ and the $x$-to-next-$y$ coefficient is $-\lambda$. Their product is negative throughout the family. Zero is the unique equilibrium, since a fixed point would satisfy $x=y$ and $y=-\lambda x$.

Applying the rule twice gives

$$
F_\lambda^2(x,y)=-\lambda(x,y).
$$

Hence

$$
\begin{aligned}
F_\lambda^{2n}(x,y)&=(-\lambda)^n(x,y),\\
F_\lambda^{2n+1}(x,y)&=(-\lambda)^n(y,-\lambda x).
\end{aligned}
$$

The complete behavior follows:

| Parameter     | Nonzero trajectory                 | Stability of zero      |
|---------------|------------------------------------|------------------------|
| $0<\lambda<1$ | Converges to zero                  | Stable and attracting  |
| $\lambda=1$   | Exact period four                  | Stable, not attracting |
| $\lambda>1$   | Even-step norm grows without bound | Unstable               |

For $\lambda\leq1$, a single step satisfies $y^{2}+\lambda^{2}x^{2}\leq x^{2}+y^{2}$, proving stability in Euclidean distance. For $\lambda<1$, the displayed even and odd iterates both tend to zero. At $\lambda=1$, $F^{2}=-I$ and $F^{4}=I$, so every nonzero real state has least period four. For $\lambda>1$, arbitrarily small nonzero initial states have unbounded even-step norms.

The negative loop sign is unchanged across all three regimes. The gain and the specified evolution determine the differing outcomes.

<a name="section-33-8"></a>

## 33.8 The Time Convention Is Part of the Model

Replacing that discrete update by

$$
\dot x=y,
\qquad
\dot y=-\lambda x,
\qquad \lambda>0
$$

defines a different system. Here the positive quadratic quantity $H=\lambda x^{2}+y^{2}$ satisfies

$$
\frac{dH}{dt}=2\lambda xy+2y(-\lambda x)=0.
$$

Its bounds $\min(\lambda,1)\|(x,y)\|^{2}\leq H\leq\max(\lambda,1)\|(x,y)\|^{2}$ show that conservation controls Euclidean distance. Zero is stable for every positive $\lambda$. Nonzero initial $H$ prevents attraction to zero, by the continuous-invariant argument of [Chapter 30](chapter-30.md).

The cross-link signs match those of the discrete family, while derivative equations and next-state assignments have different meanings. Moving between them requires the corresponding change of model. A signed diagram does not select its own time convention.

<a name="section-33-9"></a>

## 33.9 A Specified Restoring Component in EX07

The nonlinear oscillator supplies a specified state-dependent restoring law. For its positive radius,

$$
\dot r=f(r)=\mu r-gr^3,
\qquad \mu,g>0,
\qquad r_*=\sqrt{\mu/g}.
$$

For $0<r<r_{*}$ the rate is positive, and for $r>r_{*}$ it is negative. At the positive fixed radius, $f'(r_{*})=-2\mu$. The complete radial equation, with its declared signs and coefficients, supplies the restoring behavior proved in [Chapter 24](chapter-24.md).

In the full complex-plane model, phase advances at the positive rate $\omega$. The attracting circle supports continuing motion, and a phase offset persists. The radial feedback result concerns recovery of radius; the selected state, observable, and perturbations determine which stability or restoration claim follows.

This example also prevents a negative contribution from doing all the explanatory work. The cubic term, linear growth, domain, and phase rule belong to the same specified system.

<a name="section-33-10"></a>

## 33.10 What an Influence Account Must Retain

A useful influence record identifies the changing quantity, the compared outcomes, the held-fixed conditions, and the rule that connects them. An enablement record identifies availability before and after an admitted action. A feedback account adds the return of state information into subsequent change, including its time and action conventions.

These requirements let a network support stronger conclusions than its arrows alone supplied. They also keep the conclusions at their proper level: observed dependence, a modeled response, an available sequence, convergence of a component, or stability of a declared target.
