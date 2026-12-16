[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 315](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=315) · [Previous](chapter-45.md) · [Next](chapter-47.md)

# CHAPTER 46 History, Memory, and Sufficient State

Two cases can share a present observation while requiring different predictions or actions. A record of how they arrived there may distinguish them. It may also leave their relevant differences unresolved.

Memory becomes useful through the task and the model connecting records to current possibilities. Retaining more history does not, by itself, establish that the required state can be recovered.

<a name="section-46-1"></a>

## 46.1 Record, State, and Inference

Concepts · [State](appendix-i.md#term-state)

Distinguish three objects. The fine state is the state represented by the model. A stored history is a record of observations, times, and any known actions or inputs. An inferred state is a conclusion drawn from that record under stated assumptions.

An observation history need not contain the fine states themselves. In a discrete autonomous model with update $F$ and report $h$, write

$$
r_n=(y_0,\ldots,y_n),\qquad y_j=h(x_j).
$$

The record stores reported values. Inferring a fine trajectory additionally uses the update law, admitted initial states, timing, and reporting assumptions.

The inference may yield one state, several compatible states, or no compatible state. A detailed stored record is not automatically a unique state estimate.

<a name="section-46-2"></a>

## 46.2 Sufficiency Is Relative to a Question

Concepts · [Information](appendix-i.md#term-information) · [Observable](appendix-i.md#term-observable) · [State](appendix-i.md#term-state) · [Sufficiency](appendix-i.md#term-sufficiency)

**[Definition 46.2.1](chapter-46.md#section-46-2).** For a current-state question $q:X\to V$, a nonempty compatible set $I$ supports an exact answer when $q$ has the same value throughout $I$. Unique fine-state recovery is stronger: it requires $I$ to be a singleton.

The desired answer might be a present classification, a next report, or a future value $q(F^k(x))$ at a specified horizon. Each asks for constancy of the relevant function on the retained possibilities.

Present observations and histories are sources of information to test against that criterion. They are not mutually exclusive kinds of sufficiency. If a present report already answers the question, retaining it together with an accurate, compatible history does not remove the answer.

A sufficient current state can also contain memory fields. The choice is therefore not always between present state and past information; relevant past information can be represented in the present state.

<a name="section-46-3"></a>

## 46.3 A History That Distinguishes Hidden States

Retain EX05’s four-state system: $F(a)=b$, $F(b)=b$, $F(c)=d$, $F(d)=d$, with $h(a)=0$, $h(b)=h(c)=1$, $h(d)=2$.

Let $K_{0}$ be the admitted initial-state set. For an exact record, the current compatible sets satisfy

$$
I_0=K_0\cap h^{-1}(\{y_0\}),\qquad
I_{j+1}=F[I_j]\cap h^{-1}(\{y_{j+1}\}).
$$

With $K_{0}=X$, different records give:

| Recorded labels | Current compatible states | Possible next labels |
|-----------------|---------------------------|----------------------|
| 1               | $\{b,c\}$                 | $\{1,2\}$            |
| 0,1             | $\{b\}$                   | $\{1\}$              |
| 1,1             | $\{b\}$                   | $\{1\}$              |
| 1,2             | $\{d\}$                   | $\{2\}$              |
| 0,1,2           | $\varnothing$             | No compatible case   |

The present label 1 alone cannot distinguish $b$ from $c$. The preceding label 0 identifies $b$ as the current state, so the next report is 1.

The last row is a compatibility failure under the retained model. It is not an alternative state estimate from which every prediction becomes established.

<a name="section-46-4"></a>

## 46.4 Compressing a Record Into an Information State

For this known autonomous $F$, retain $m_{n} = I_{n}$ rather than the whole record. Given the next observation, the same set update produces $I_{n+1}$. The possible next reports are $h[F[I_{n}]]$.

**[Result 46.4.1](chapter-46.md#section-46-4).** Any two histories with the same current compatible set give the same possible future report sequences under this model. Following $F$ from each member generates precisely those possibilities. The compatible set is therefore a sufficient information state for this possibility-prediction task.

It need not answer historical questions. Records $0,1$ and $1,1$ both yield $\{b\}$, but their first reported labels differ. Compression has preserved their common future possibilities while discarding a distinction about their pasts.

For finite $X$ with $N$ states, there are at most $2^N$ set-valued records, including the empty compatibility-failure flag. Only some may be reachable. This representation can avoid storing an indefinitely growing log while still requiring more data than the latest label alone.

A compatible set supplies no probabilities over its members. Predicting a probability or expected cost requires the additional weighted model appropriate to that task.

<a name="section-46-5"></a>

## 46.5 Position and Velocity

A present position can conceal different velocities. To show when history resolves them, declare an exact discrete constant-velocity model with known interval $\Delta>0$:

$$
x_{n+1}=x_n+\Delta v_n,\qquad v_{n+1}=v_n.
$$

Observe position only, $y_{n} = x_{n}$. For $n\geq1$,

$$
v_n=\frac{y_n-y_{n-1}}{\Delta}.
$$

The two-position record is sufficient because the model makes velocity constant over the interval. A current position 0 preceded by $-\Delta$ gives velocity +1; the same current position preceded by $+\Delta$ gives velocity −1.

Without that motion assumption, the quotient gives an average rate over the interval and need not equal instantaneous velocity. A differentiable position history near a time supplies its derivative, as [Chapter 42](chapter-42.md) established; two isolated samples generally do not.

Directly observing the present velocity would answer the velocity question without reconstructing it from history. History is necessary relative to the available report and task, rather than necessary for velocity knowledge in every model.

<!-- FIGURE_INSERT_BEGIN 13 -->

<a name="figure-13"></a>

### Figure 13. The same position, two recoverable velocities

<img src="../images/plate-13.svg" alt="Figure 13. The same position, two recoverable velocities. The full reading and scope follow this plate.">

A single position report merges two possible motions. With an exact constant-velocity law, one earlier position and the known interval distinguish them. $$ x_{n+1}=x_n+\Delta v_n,\qquad v_{n+1}=v_n,\qquad v_n=\frac{y_n-y_{n-1}}{\Delta},\quad y_n=x_n. $$

**Reading the figure.** Line style identifies the candidate trajectory. The open marker is their shared present report. Knowing just that marker does not determine the next position; retaining the earlier report does so under the stipulated model.

**Scope.** The exact discrete constant-velocity model of [Chapter 46.5](chapter-46.md#section-46-5), with $\Delta>0$ and plotted time and position normalized by the indicated units. For changing velocity, a two-position quotient need not equal instantaneous velocity.

\[Drawing: see [Figure 13](chapter-46.md#figure-13) in the PDF.\]

<!-- FIGURE_INSERT_END 13 -->

<a name="section-46-6"></a>

## 46.6 Model-Based Reconstruction in EX09

EX09 gives another two-sample reconstruction under different assumptions. Retain its fixed-height equations

$$
\dot x=v,\qquad \dot v=\omega_0^2(x-p),
\qquad \omega_0>0,\qquad |p|\le b.
$$

Suppose $p$ is known and held constant during a known interval $\Delta>0$. Let minus and plus denote the beginning and end. Put $\alpha=\omega_0\Delta$, $C=\cosh\alpha$, and $S=\sinh\alpha$. The solution satisfies

$$
\begin{pmatrix}x_+-p\\v_+/\omega_0\end{pmatrix}
=
\begin{pmatrix}C&S\\S&C\end{pmatrix}
\begin{pmatrix}x_--p\\v_-/\omega_0\end{pmatrix}.
$$

The matrix follows by solving the constant-coefficient equation for $x-p$. Since $C^{2}-S^{2}=1$, its inverse has off-diagonal entries $-S$. Therefore

$$
v_+=\omega_0\,
\frac{C(x_+-p)-(x_--p)}{S}.
$$

$S$ is positive because $\alpha>0$. Two exact positions thus determine the final velocity under the stipulated dynamics and held-input condition. Their simple difference divided by $\Delta$ is generally a different quantity.

The reconstructed pair determines $\xi_+=x_++v_+/\omega_0$ and hence membership in the model’s nominal capture interval $|\xi_+|\leq b$. Identical present positions can yield different answers when their compatible velocities differ.

Unknown inputs or measurement errors change the inference problem. In particular, the displayed velocity depends on $p$; leaving that input unknown does not justify the same unique reconstruction.

<a name="section-46-7"></a>

## 46.7 Dated Information and Current Uncertainty

A stored estimate also has an age. For EX09’s disturbed coordinate, use $\dot{\xi} = \omega_{0}(\xi-p)+d$ with $|d|\leq D$. Suppose the initial value lies in $[\hat{\xi}-\varepsilon,\hat{\xi}+\varepsilon]$, with $\varepsilon,D\geq0$ and $|\hat{\xi}|\leq b$, and hold the admissible input $p=\hat{\xi}$.

After elapsed time $\tau\geq0$, the compatible coordinate values are bounded by an interval centered at $\hat{\xi}$ with half-width

$$
w(\tau)=\varepsilon e^{\omega_0\tau}
+\frac{D}{\omega_0}(e^{\omega_0\tau}-1).
$$

To see the bound, set $e=\xi-\hat{\xi}$. Its solution is the initial error multiplied by $\exp(\omega_0\tau)$, plus the integral of the disturbance weighted by $\exp(\omega_0(\tau-s))$. Bounding those two contributions gives the formula.

An accurately remembered past interval can therefore yield a growing current uncertainty interval. This conclusion belongs to the specified dynamics, input policy, and disturbance bound. Record fidelity and current-state certainty are different properties.

<a name="section-46-8"></a>

## 46.8 Memory as Part of the Current State

A rule can require a retained past value even when the latest observation is exact. For a separate delayed recurrence with fixed $k$, let

$$
e_{n+1}=e_n-k e_{n-1},\qquad
s_n=(e_n,e_{n-1}),\qquad
s_{n+1}=(e_n-k e_{n-1},e_n).
$$

The initial pair must be specified. For $k\ne0$, states $(0,1)$ and $(0,-1)$ share the current error but require different next errors, $-k$ and $+k$.

The pair $s_{n}$ is sufficient for its own next update without storing the whole preceding sequence. The memory coordinate is a current component carrying the particular past value the law uses.

A past observation and a current memory field can therefore contain the same number while serving different roles. The record states what was reported; the initialized state field participates in the declared present update.

<a name="section-46-9"></a>

## 46.9 A Compressed Record of Actions

Memory can govern availability as well as outcomes. Construct a door model with visible labels $L$ for locked and $C$ for unlocked, plus a flag $m\in\{0,1\}$. Start at $(L,0)$.

Unlock is admitted only at $(L,0)$, producing $(C,1)$. Lock is admitted at an unlocked door and produces $(L,m)$. Waiting leaves the state unchanged.

After unlocking and locking, the visible door returns to $L$ but its flag is 1. A further unlock is unavailable. The flag records whether unlocking has occurred since the specified initialization.

For admitted actions $u_{n}$, its update can be written

$$
m_{n+1}=\max\bigl(m_n,\mathbf1_{\{u_n=\mathrm{unlock}\}}\bigr).
$$

The full action log is unnecessary for this flag-based admission rule. Its initialized summary is enough. It does not give the number of waits or the times and order of all earlier actions.

If actions affect the state, a reconstruction record must retain the relevant known actions or account for the admitted alternatives. Unknown input history cannot silently be replaced by one preferred sequence.

<a name="section-46-10"></a>

## 46.10 History That Never Resolves the Lost Detail

EX05’s real sign model supplies a persistent limit. Fix $a>0$, let $F_{a}(x)=-ax$, and observe sign only over the full real carrier.

Any two positive initial values produce the same sign record at every nonnegative time. No finite extension of that record distinguishes their initial magnitudes. Even the entire forward sign sequence leaves those magnitudes unresolved.

Next-sign prediction is nevertheless exact from the current sign alone. History is unnecessary for that task and insufficient for magnitude recovery.

The conclusion changes if the admitted initial values or observations change. A finite initial candidate list with distinct additional measurements is another reconstruction problem. Retaining the original carrier prevents that changed scope from appearing to solve an earlier loss.

<a name="section-46-11"></a>

## 46.11 Sufficiency for a Choice

Concepts · [Sufficiency](appendix-i.md#term-sufficiency)

A choice question also needs its action model and criterion. If the actual state is only known to lie in nonempty $I$, the actions admitted in every compatible case form

$$
\bigcap_{x\in I}\operatorname{Avail}(x).
$$

The union instead lists actions admitted in at least one compatible case. These answer different questions.

In the door model, uncertainty between $(L,0)$ and $(L,1)$ leaves unlocking possible in one case but not admitted in both. A reliable initialized record identifying $m=0$ changes that assessment.

Selecting a preferred action additionally requires consequences and an evaluation rule. Exact state reconstruction can be more than the choice needs, while a correct present classification can still omit a condition governing availability.

<a name="section-46-12"></a>

## 46.12 What the Memory Must Retain

A memory claim should identify the recorded quantities, initialization, timing, known inputs, inference model, and task. State whether the result is a unique fine state, a compatible set, an approximate estimate, or an exact answer to a selected question.

History can be unnecessary, sufficient, or insufficient according to those conditions. A compact present record can preserve what matters for one prediction while losing what matters for another.
