[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 355](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=355) · [Previous](chapter-50.md) · [Next](chapter-52.md)

# CHAPTER 51 Accumulation, Delay, and Feedback

An input can be small at every step while its accumulated contribution becomes large. A correction can oppose the current error while carrying the system farther from its target. A delayed correction can continue after the observed error has reached zero.

These possibilities require different explanations. Accumulation specifies what is retained, feedback specifies how an outcome influences later action, and delay specifies which earlier information enters the present update. Their combination must be written before its behavior can be assessed.

<a name="section-51-1"></a>

## 51.1 What an Accumulator Retains

**[Definition 51.1.1](chapter-51.md#section-51-1).** For a specified initial value $z_{0}$, define a signed accumulator by

$$
z_{n+1}=z_n+e_n,\qquad
z_n=z_0+\sum_{j=0}^{n-1}e_j.
$$

The empty sum at $n=0$ is zero. A constant contribution $e_{n}=c$ gives $z_{n} = z_{0}+nc$. A bounded contribution can therefore have an unbounded signed sum.

Cancellation gives another outcome. If $e_{n}=(-1)^{n}c$, the signed sum alternates between $z_{0}$ and $z_{0}+c$. Summing $|e_{n}|$ instead gives an increase of $n|c|$. The accumulated quantity must identify whether signs, magnitudes, or another measure are retained.

The displayed sum counts contributions per update. If $e_{n}$ is a rate held constant for a physical duration $\Delta$, its contribution is $\Delta e_n$. For a continuous rate $e(t)$, the accumulator $\dot{z}=e(t)$ instead gives $z(t)=z(0)+\int_0^t e(s)\,ds$, with the corresponding units of input times time.

Accumulation alone does not say whether $z$ influences later action. It can be a passive record or a coordinate in a feedback controller. The additive plant below also accumulates its applied inputs; feedback enters through their selection.

<a name="section-51-2"></a>

## 51.2 Deriving the Immediate Feedback Rule

Declare a real state $x_{n}$, a fixed real reference $r$, and the additive transition $x_{n+1} = x_{n} + u_{n}$. Every real input is available. Observe the current error exactly, set $e_{n} = x_{n}-r$, and choose $u_{n}=-ke_{n}$ with fixed gain $k\in \mathbb{R}$.

Here $u_{n}$ is a state increment, so $k$ is dimensionless. There is no additional delay, input bound, measurement error, or disturbance in this construction. Substitution gives

$$
e_{n+1}=x_n-ke_n-r=(1-k)e_n.
$$

With $\lambda=1-k$, induction gives $e_{n} = \lambda^{n} e_{0}$ for $n\geq1$. The initial $e_{0}$ is separately specified. At $k=1$, every initial error becomes zero after the first update and remains there.

The reference is a fixed point for every gain. That fact alone says nothing about whether other initial states approach it.

<a name="section-51-3"></a>

## 51.3 The Gain Regimes

For $e_{0}\ne0$, the multiplier supplies the complete classification:

| Gain $k$ | Multiplier $\lambda$ | Error behavior                      |
|----------|----------------------|-------------------------------------|
| $k<0$    | $\lambda>1$          | Same-sign unbounded growth          |
| $k=0$    | $\lambda=1$          | Unchanged nonzero error             |
| $0<k<1$  | $0<\lambda<1$        | Same-sign decay to zero             |
| $k=1$    | $\lambda=0$          | Zero after one update               |
| $1<k<2$  | $-1<\lambda<0$       | Alternating decay to zero           |
| $k=2$    | $\lambda=-1$         | Alternation with constant magnitude |
| $k>2$    | $\lambda<-1$         | Alternating unbounded growth        |

The proof separates sign from magnitude. The magnitude is $|\lambda|^n|e_0|$: it decays when $|\lambda|<1$, persists when $|\lambda|=1$, and grows when $|\lambda|>1$. A negative multiplier reverses the sign at each nonzero step.

If $e_{0}=0$, the error remains zero at every gain. Growth and alternation claims must retain their nonzero-start condition.

**[Result 51.3.1](chapter-51.md#section-51-3) (G18).** Consequently every initial error converges to zero exactly for $0<k<2$. Every initial error remains bounded for the larger interval $0\leq k\leq2$. Decay and bounded persistence are different properties.

<a name="section-51-4"></a>

## 51.4 Opposing an Error and Reducing It

For $k>0$ and nonzero $e_{n}$, the input $u_{n}$ has the opposite sign to the current error. Yet strict magnitude reduction requires $|1-k|<1$, equivalently $0<k<2$.

At $k=3$, a start $e_{0}=1$ gives $1,-2,4,-8$,…. Every selected input opposes the error present when it is chosen, but each update lands farther from the reference.

The squared-error measure $V_{n} = e_{n}^{2}$ makes the comparison exact:

$$
V_{n+1}-V_n=
\bigl((1-k)^2-1\bigr)e_n^2
=k(k-2)e_n^2.
$$

For nonzero error this difference is negative inside $0<k<2$, zero at $k=0$ or $k=2$, and positive outside $[0,2]$. The same unchanged value of $V$ can describe either a stationary error or an alternating one.

Correction is relative to the reference. With $r=10$ and $k=1/2$, $x=8$ moves upward to 9, while $x=12$ moves downward to 11. Both reduce the distance to the reference.

<a name="section-51-5"></a>

## 51.5 Entering a Tolerance Band

When $0<|\lambda|<1$ and $e_{0}\ne0$, every finite error remains nonzero. Approach to the exact reference does not establish arrival there in a finite number of updates.

For tolerance $\varepsilon>0$, the first entry into $|e|\leq\varepsilon$ is

$$
N=\min\{n\in\mathbb N_0:|\lambda|^n|e_0|\le\varepsilon\}.
$$

The geometric decay guarantees that this set is nonempty, and subsequent magnitudes remain within the band. With $e_{0}=8$, $k=1/2$, and $\varepsilon=1/2$, the first entry is $N=4$.

The gain-one rule reaches the exact reference in one step. The other decaying regimes approach it while entering every positive tolerance band. Those are different answers to different target requirements.

<a name="section-51-6"></a>

## 51.6 Sign Recurrence and Full-State Recurrence

For $k>1$ and nonzero initial error, $\operatorname{sign}(e_{n})$ alternates with period two. The full error returns after two steps only when $(1-k)^{2}e_n=e_{n}$, which in this regime requires $k=2$.

For $1<k<2$, the sign repeats while magnitude shrinks. For $k>2$, the same sign pattern accompanies growing magnitude. In either case, a sign report hides the difference from constant-amplitude alternation.

This chapter uses damped alternation as an oscillatory behavior without requiring an exactly periodic full trajectory. A claim of periodicity remains stronger and names the state whose return is asserted. EX05’s exact sign dynamics preserves sign prediction without preserving magnitude.

<a name="section-51-7"></a>

## 51.7 Held Action and One-Step Delay

Holding the initial action fixed gives $u_{n}=-ke_{0}$ and hence $e_{n}=(1-nk)e_{0}$. It does not adjust to later observations.

For a one-step-old observation, instead choose $u_{n}=-ke_{n-1}$. The recurrence is

$$
e_{n+1}=e_n-ke_{n-1}.
$$

Initialize both $e_{-1}$ and $e_{0}$. The rule starts at $n=0$; those two values are supplied history, not a past inferred from the recurrence. The step convention must also specify any conversion to physical delay.

At gain $k=1$, choose $e_{-1} = e_{0}=1$ for the delayed model and $e_{0}=1$ for the other two:

| Step $n$ | Current-error feedback | Held initial action | One-step delayed feedback |
|----------|------------------------|---------------------|---------------------------|
| 0        | 1                      | 1                   | 1                         |
| 1        | 0                      | 0                   | 0                         |
| 2        | 0                      | −1                  | −1                        |
| 3        | 0                      | −2                  | −1                        |
| 4        | 0                      | −3                  | 0                         |
| 5        | 0                      | −4                  | 1                         |
| 6        | 0                      | −5                  | 1                         |

All three reach zero at the first update. Only the current-error rule stops correcting there. The held action continues unchanged; the delayed rule continues using earlier errors and produces a different sequence.

<!-- FIGURE_INSERT_BEGIN 20 -->

<a name="figure-20"></a>

### Figure 20. Reaching zero does not determine what happens next

<img src="../images/plate-20.svg" alt="Figure 20. Reaching zero does not determine what happens next. The full reading and scope follow this plate.">

Current-error correction and one-step-delayed correction can reach the same target at the same step, yet continue differently because the delayed controller retains an earlier error. $$ \underbrace{e_{n+1}=(1-k)e_n}_{\text{current report}},\qquad \underbrace{e_{n+1}=e_n-ke_{n-1}}_{\text{one-step delay}},\qquad k=1. $$

**Reading the figure.** Both systems start at $e_0=1$. The delayed system also starts with $e_{-1}=1$. For $k=1$, the immediate rule stays at zero; the delayed sequence is $1,0,-1,-1,0,1,1$, returning as an ordered pair after six steps.

**Scope.** Exact discrete updates from Chapter 51.7–51.9; gain $k=1$, no disturbances, and the supplied previous-error initialization. The figure does not claim that any real delayed controller necessarily oscillates this way.

\[Drawing: see [Figure 20](chapter-51.md#figure-20) in the PDF.\]

<!-- FIGURE_INSERT_END 20 -->

<a name="section-51-8"></a>

## 51.8 The Delayed State and Its Decay Range

The delayed rule closes on the pair $s_{n}=(e_{n},e_{n-1})$ with update $D_{k}(a,b)=(a-kb,a)$. The current error alone generally does not determine its successor.

Write the pair update using $A_{k}$. Its characteristic roots follow from the determinant:

$$
A_k=\begin{pmatrix}1&-k\\1&0\end{pmatrix},\qquad
\det(\zeta I_2-A_k)=\zeta^2-\zeta+k,\qquad
\zeta_\pm=\frac{1\pm\sqrt{1-4k}}{2}.
$$

For either root $\zeta$, the vector $(\zeta,1)$ is an eigenvector. Distinct roots give independent eigenvectors, so every initialized pair is a linear combination of the two modes. At $k=1/4$, the repeated-root solution has the form $(A+Bn)2^{-n}$. These forms determine whether every initialized pair decays.

**[Result 51.8.1](chapter-51.md#section-51-8).** For $0<k<1/4$, both roots lie between zero and one. At $k=1/4$, the extra factor $n$ still permits decay. For $1/4<k<1$, the roots are conjugate and have modulus $\sqrt{k}<1$. Thus every initialized pair tends to $(0,0)$ exactly when $0<k<1$.

At $k=0$, a root at one permits persistent residual error. At $k=1$, the roots have unit modulus and the return described below occurs. For $k<0$, one real root exceeds one; for $k>1$, the conjugate roots have modulus greater than one. Outside the open decay interval, some initialized histories therefore fail to decay, with growing modes outside $[0,1]$.

This is a narrower all-history decay range than $0<k<2$ for immediate feedback. At $k=3/2$, immediate feedback decays, while the delayed model has growing modes.

Even inside the delayed decay range, current-error magnitude need not decrease at every step. At $k=1/8$, history $e_{-1}=24,e_{0}=1$ gives $e_{1}=-2$. Eventual decay and a one-step improvement are separate properties. Real roots alone do not guarantee a monotone recorded error.

<a name="section-51-9"></a>

## 51.9 A Period-Six Delayed Return

At gain one, direct composition gives

$$
D_1^3(a,b)=(-a,-b),\qquad D_1^6(a,b)=(a,b).
$$

The pair in the comparison table returns after six updates. At step 5 its current error already equals the initial error, but its previous-error coordinate differs. That earlier scalar equality does not close the full cycle.

The quadratic quantity

$$
Q(a,b)=a^2-ab+b^2
=(a-b/2)^2+3b^2/4
$$

satisfies $Q(D_{1}(a,b))=Q(a,b)$. It is positive away from the origin, so a nonzero initialized pair cannot decay to $(0,0)$ under this rule.

A current error of zero is compatible with stored correction still being active: $D_{1}(0,1)=(-1,0)$. Reaching the observed target is not the same as reaching a stationary delayed state.

<a name="section-51-10"></a>

## 51.10 Passive Signed and Absolute Accumulation

Attach the passive signed accumulator from [Section 51.1](chapter-51.md#section-51-1) to the gain-one delayed example, with $z_{0}=0$. Its values through step 6 are $0,1,1,0,-1,-1,0$. The six error contributions sum to zero, so this record returns with the error pair.

More generally, sum $e_{j+1} - e_{j}=-ke_{j-1}$ from $j=0$ through $n$. The left side telescopes to $e_{n+1} - e_{0}$; the right side includes $e_{-1}$ and the first $n$ accumulator contributions. For $k\ne0$, this gives

$$
z_n-z_0=\frac{e_0-e_{n+1}}{k}-e_{-1}.
$$

The identity ties this passive signed sum to the delayed error and initialized history. In this particular recurrence, bounded error therefore gives bounded signed accumulation for a fixed nonzero gain. That conclusion does not hold for an arbitrary bounded input to a summation.

An absolute accumulator $w_{n+1} = w_{n}+|e_{n}|$, initialized at $w_{0}=0$, records something else. In the period-six example, each complete cycle contributes four, so $w_{6m}=4m$.

The error pair and signed accumulator are periodic, while accumulated absolute error grows. If $w$ is included in the full modeled state, that expanded state does not share the pair’s period-six return. Every recurrence claim must name the retained coordinates.

<a name="section-51-11"></a>

## 51.11 When the Accumulator Enters the Loop

Now change the delayed action rule to $u_{n}=-ke_{n-1} - hz_{n}$, with fixed coefficient $h$. Using the stored values at step $n$ gives the simultaneous update

$$
(a,b,z)\longmapsto(a-kb-hz,\ a,\ z+a).
$$

At $h=0$, $z$ remains passive. At $h\ne0$, it changes the selected action and can change the error trajectory. The earlier two-coordinate decay range no longer establishes the behavior of this new system.

For $k=h=1$ and initial state $(1,1,0)$, the first transitions are $(1,1,0)\to(0,1,1)\to(-2,0,1)$. The first step agrees with the passive case because $z_{0}=0$; the second differs because $z_{1}$ now contributes.

If the current action instead reads the newly computed $z_{n+1} = z_{n} + e_{n}$, its first coordinate becomes $a-kb-h(z+a)$. The same initial data then gives first error $-1$ rather than zero. Update order is part of the rule, not an editorial choice in how to write the same calculation.

<a name="section-51-12"></a>

## 51.12 What the Examples Establish

The scalar gain classification assumes a fixed reference, exact current observation, unrestricted additive input, and the specified update timing. Moving the reference to $r_{n}$ changes even the immediate rule to $e_{n+1}=(1-k)e_{n} + r_{n} - r_{n+1}$. Saturation, uncertainty, disturbances, and additional delays require corresponding changes to the model.

Accumulation and feedback can coexist in one system, but an accumulated record affects future motion only through an identified coupling. Gain sets a correction’s strength in the declared rule; delay changes which recorded value it uses. Neither parameter alone characterizes every possible loop.

The results distinguish opposing action from error reduction, crossing from periodic return, bounded persistence from decay, and signed cancellation from accumulated magnitude.
