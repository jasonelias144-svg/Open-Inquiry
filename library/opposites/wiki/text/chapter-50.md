[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 348](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=348) · [Previous](part-vi.md) · [Next](chapter-51.md)

# CHAPTER 50 States, Trajectories, and Interventions

A state describes a case at one stage. A trajectory follows its evolution across stages or times. A rule specifies how that evolution proceeds, while an intervention changes an input, state, parameter, or other declared part of the model.

These objects can be represented together without being identified. The same initial state can have different futures under different inputs. Different policies can produce the same recorded trajectory. A visible return can occur while another state coordinate continues to change.

<a name="section-50-1"></a>

## 50.1 The State Required by the Model

Concepts · [State](appendix-i.md#term-state)

Let $X$ be the state carrier. Choosing it determines which distinctions the model retains at one time. It might contain a scalar error, position and velocity, a complex oscillation amplitude, or a tuple that includes a clock and stored values.

**[Definition 50.1.1](chapter-50.md#section-50-1).** A state is sufficient for a specified update when its retained coordinates, together with the admitted input and known rule, determine the next modeled result. It need not describe every physical fact about the subject.

A reported position alone may fail this requirement when two equal positions have different velocities. A visible door label may fail when credentials or usage counts affect action availability. Relevant memory can be included in the current state, as [Chapter 46](chapter-46.md) showed.

Keep the state carrier $X$ distinct from a constraint set $K\subseteq X$. A state can be expressible in the model while failing the chosen constraint. Neither membership in $X$ nor membership in $K$ establishes that it is reachable from a particular start.

<a name="section-50-2"></a>

## 50.2 Autonomous Discrete Evolution

Concepts · [Transition rule](appendix-i.md#term-transition-rule)

**[Definition 50.2.1](chapter-50.md#section-50-2).** For a total map $F:X\to X$, choose $x_{0}\in X$ and define

$$
x_{n+1}=F(x_n),\qquad x_n=F^n(x_0),\qquad n\in\mathbb N_0.
$$

The trajectory is the ordered sequence, including its initial state. The set of visited states alone omits their order and how often they occur. A finite record ending at $x_{N}$ does not establish that evolution stopped there.

The index counts updates. Interpreting each update as the same physical duration $\Delta>0$ is an additional assumption. Without it, five updates need not mean five equal time intervals.

EX05’s $F_{a}(e)=-ae$, with fixed $a>0$, gives $e_{n}=(-a)^n e_{0}$. Its sign report alternates for nonzero starts, while magnitude depends on $a$. The report’s two-step return is a statement about sign; it need not be a return of $e$.

A rule $F$ defined only on a subset $D\subseteq X$ permits further iteration only while the current state remains in $D$. Assigning a boundary hold to an undefined step creates a changed rule.

<a name="section-50-3"></a>

## 50.3 Actions and Admitted Trajectories

Concepts · [Transition rule](appendix-i.md#term-transition-rule)

A controlled discrete model separates the transition from action selection. Specify available actions $U(x)$, admitted pairs $\Gamma$, and a deterministic result $F$:

$$
\Gamma=\{(x,u):u\in U(x)\},\qquad
F:\Gamma\to X,\qquad
u_n\in U(x_n),\quad x_{n+1}=F(x_n,u_n).
$$

Given an initial state and an admitted action sequence, these conditions determine the successive states. They do not select the actions themselves.

For a separate three-state door model, use $L$ for locked, $C$ for closed and unlocked, and $O$ for open. Admit unlock from $L$ to $C$, open from $C$ to $O$, close from $O$ to $C$, lock from $C$ to $L$, and wait at each state.

Starting at $L$, the actions unlock, open, close, lock produce $L,C,O,C,L$. An opening action at $L$ is unavailable in this model. Waiting is available and leaves the door label unchanged; the two cases have different meanings.

A relation $R\subseteq X\times X$ can instead specify possible successors without selecting one. On finite $X$, a stochastic transition matrix additionally assigns nonnegative successor probabilities summing to one, under the stated conditional transition law. A set of possibilities alone supplies no such probabilities.

<a name="section-50-4"></a>

## 50.4 Constraints, Reachability, and Continuation

Concepts · [Constraint](appendix-i.md#term-constraint) · [Transition rule](appendix-i.md#term-transition-rule)

To require a trajectory to remain in $K$, impose $x_{n}\in K$ at every relevant stage, together with action availability. A path between two permitted endpoints can still pass through an excluded intermediate state.

**[Definition 50.4.1](chapter-50.md#section-50-4).** For a nonnegative horizon $N$, define the reachable set from $x_{0}$ to contain endpoints of admitted paths of at most $N$ steps satisfying the declared constraints. It includes $x_{0}$ through a zero-step path when the start itself is permitted.

This set can be much smaller than $K$. In the door model, $O$ is reachable from $L$ in two actions but not one. Removing unlock makes it unreachable from $L$ at every horizon, even though $O$ remains a named state.

An infinite trajectory requires continuation at every stage. A finite path, a nonempty target, and an indefinitely maintainable condition are therefore separate claims.

<!-- FIGURE_INSERT_BEGIN 19 -->

<a name="figure-19"></a>

### Figure 19. A possible state is not yet a reachable state

<img src="../images/plate-19.svg" alt="Figure 19. A possible state is not yet a reachable state. The full reading and scope follow this plate.">

A transition model supplies both named states and admitted actions. Reachability depends on the starting state, available transitions, and the number of steps allowed. $$ X=\{L,C,O\},\qquad R_{\le N}(L)=\{\text{states reachable in at most \(N\) actions}\}. $$

**Reading the figure.** The same three nodes support different reachable sets as the allowed horizon increases. The loops represent an available *wait* action, not a missing transition or a forced halt. Removing the unlock action would prevent reaching $O$ from $L$ at any horizon in this model.

**Scope.** Chapter 50.3–50.4’s stipulated door system, with actions as single discrete updates and no additional constraints. It is a finite transition model, not a claim about every physical door.

\[Drawing: see [Figure 19](chapter-50.md#figure-19) in the PDF.\]

<!-- FIGURE_INSERT_END 19 -->

<a name="section-50-5"></a>

## 50.5 Policies Select Actions

Concepts · [Policy](appendix-i.md#term-policy) · [Transition rule](appendix-i.md#term-transition-rule)

**[Definition 50.5.1](chapter-50.md#section-50-5).** An open-loop action schedule specifies $u_{n}$ in advance. It still needs availability checks along the resulting path. A state-feedback policy selects an action from the current state:

$$
u_n=\pi(x_n),\qquad
F_\pi(x)=F(x,\pi(x)).
$$

Where $\pi(x)\in U(x)$, this defines the update after the policy is connected to the transition model. A fixed $\pi$ and a time-independent $F$ give an autonomous discrete rule $F_{\pi}$ on that domain. Its selected actions can vary as $x$ varies.

A time-dependent policy $\pi_{n}$ produces a time-dependent update. A policy based on a report uses $\pi(h(x))$; its admissibility must hold at the actual state, including distinctions $h$ may omit. A history-dependent controller needs the relevant history or internal memory in the description used to calculate its decisions.

Autonomy concerns explicit time dependence in the chosen equations. It does not establish who designed the policy or whether the represented subject is physically isolated.

A policy also does not identify one trajectory without the initial state, transition rule, and other inputs or uncertainties. Conversely, one trajectory need not identify the policy. With $F(x,u)=x+u$ on $\mathbb{R}$ and $u\in\{0,1\}$, both an always-zero policy and a policy choosing zero only at $x=0$ keep the start $x_{0}=0$ there forever. They differ at every nonzero state.

<a name="section-50-6"></a>

## 50.6 Continuous Trajectories and Flow

For a continuous autonomous model on a domain $D\subseteq \mathbb{R}^d$, write

$$
\dot x=f(x),\qquad x(0)=x_0.
$$

**[Definition 50.6.1](chapter-50.md#section-50-6).** A trajectory is a differentiable function on a time interval satisfying the equation and remaining in the domain. To represent evolution by a single-valued flow $\varphi_{t}(x_{0})$, require existence and uniqueness on the times being used.

Autonomy and uniqueness give the composition rule

$$
\varphi_0(x)=x,\qquad
\varphi_{t+s}(x)=\varphi_t(\varphi_s(x)),
$$

whenever both sides are defined. Evolving for $s$ and then $t$ follows the same solution as evolving for $t+s$.

**[Definition 50.6.2](chapter-50.md#section-50-6).** A forward-only family is commonly called a semiflow. A two-sided flow additionally allows the relevant negative times and inverse evolution. Neither global existence nor unrestricted reversal follows from writing a differential equation.

For example, the scalar equation $\dot{x}=x^{2}$ with $x_{0}>0$ has solution $x(t)=x_{0}/(1-x_{0}t)$. Direct differentiation verifies it, but the positive-time solution becomes unbounded as $t$ approaches $1/x_{0}$. The formula does not provide a finite state at that time.

<a name="section-50-7"></a>

## 50.7 EX07: A Continuing Oscillation

Retain the declared complex model

$$
\dot z=[\mu-g|z|^2+i\omega]z,\qquad \mu,g,\omega>0.
$$

For $z\ne0$, write $z=r \exp(i\theta)$, giving $\dot{r}=\mu r-gr^{3}$ and $\dot{\theta}=\omega$. With $q=r^{2}$, the radial equation becomes $\dot{q}=2\mu q-2gq^{2}$. For $q_{0}>0$, set $q_{*}=\mu/g$. Its solution is

$$
q(t)=\frac{q_*}{1+(q_*/q_0-1)e^{-2\mu t}},\qquad
\theta(t)=\theta_0+\omega t,\qquad t\ge0.
$$

The radial formula follows by setting $v=1/q$, which gives $\dot{v}=-2\mu v+2g$. Its denominator is positive for $t\geq0$, so every positive initial radius has a forward solution in this model. The separate initial condition $z_{0}=0$ gives the constant solution zero; phase is undefined there.

At $r=\sqrt{\mu/g}$, radius is constant while phase advances. The full state moves around the circle and returns after $2\pi/\omega$. Observing radius alone reports no change throughout that motion.

The model thus makes three objects explicit: the complex state, its continuous trajectory, and the radial report. Their different records can support different claims about rest, return, and persistence.

<a name="section-50-8"></a>

## 50.8 EX09: Input Changes the Evolution

Concepts · [Admissible](appendix-i.md#term-admissible)

Retain EX09 as the stipulated ideal fixed-height support model. Its state is $(x,v)$, with position $x$, velocity $v$, support input $p$, and parameters $\omega_{0},b>0$:

$$
\dot x=v,\qquad
\dot v=\omega_0^2(x-p),\qquad |p|\le b.
$$

Position and $p$ have units of length, $v$ of length per time, and $\omega_{0}$ of inverse time. An initial condition specifies both $x_{0}$ and $v_{0}$. A trajectory additionally needs an input history or a policy that determines $p$. For piecewise continuous inputs with isolated switching times, use solutions of the differential equations between switches and continuous state across them.

At $(x,v)=(0,0)$, holding $p=0$ preserves rest. Choosing $p=b$ instead gives initial acceleration $-\omega_{0}^{2}b$. An ordinary bounded input changes the derivative here; it does not instantaneously reset position or velocity.

Define $\xi=x+v/\omega_{0}$. Differentiating with the stated equations gives $\dot{\xi} = \omega_{0}(\xi-p)$. This selected coordinate can be useful without recovering both $x$ and $v$.

A prescribed $p(t)$ generally gives explicit time dependence. A fixed feedback $p=\pi(x,v)$, chosen to satisfy the input bound, instead gives an autonomous vector field after substitution. For example, clipping $\xi$ to $[-b,b]$ defines an admissible static input rule. Its fixed form alone proves no attraction or recovery guarantee; those need their own analysis.

All these statements concern the declared ideal model. Extensions involving sensing, changing support, height, input rates, or disturbances require additional equations and assumptions.

<a name="section-50-9"></a>

## 50.9 Exact Sampling and Numerical Updates

If a continuous flow exists at every required sampling time, its exact sampled map at interval $\Delta$ is $F_{\Delta}(x)=\varphi_{\Delta}(x)$. Composition gives $F_{\Delta}^n(x)=\varphi_{n\Delta}(x)$.

A numerical update need not be that exact map. For the scalar model $\dot{e}=-\lambda e$ with $\lambda>0$, the exact sample and forward Euler approximation are

$$
e_{n+1}=\exp(-\lambda\Delta)\,e_n
\quad\text{and}\quad
e_{n+1}=(1-\lambda\Delta)e_n,
$$

respectively. Here $\lambda$ has units of inverse time, so $\lambda\Delta$ is dimensionless.

At $\lambda\Delta=3$, the exact multiplier is the positive number $\exp(-3)$, whereas Euler uses $-2$. One sampled sequence decays without changing sign; the other alternates and grows from a nonzero start.

That discrepancy belongs to this approximation of this scalar equation. A recurrence with a negative multiplier can also be a deliberately discrete model with a different interpretation. Its status must be stated before its behavior is attributed to an underlying continuous process.

<a name="section-50-10"></a>

## 50.10 Resets, Parameters, and Changed Rules

An intervention needs a place in the model. Several operations have different mathematical forms:

| Intervention             | Representation                                                | Required account                                         |
|--------------------------|---------------------------------------------------------------|----------------------------------------------------------|
| Select an admitted input | $F(x,u)$ or $f(x,u)$                                          | Availability, bounds, timing                             |
| Reset the state          | $x^{+}=J(x^{-})$                                              | Reset domain and permitted result                        |
| Change a parameter       | $F_{\theta}$ or $f_{\theta}$ with a specified $\theta$ change | Which parameter changes, when, and what else is retained |

A reset is not automatically available because its target state belongs to $X$. A parameter is not automatically an adjustable input because it appears in an equation. Their admissibility belongs to the construction or receiving-domain evidence.

An intervention need not produce a different observed trajectory. Waiting can retain the door label. Changing a multiplier in $F_{a}(e)=-ae$ leaves the initial state $e_{0}=0$ at zero. A parameter change can therefore be real within the model while this selected observation fails to reveal it.

Changing only a goal predicate or reporting convention is another revision. It can alter the evaluation or description of a trajectory without changing the trajectory itself.

<a name="section-50-11"></a>

## 50.11 What an Observed Trajectory Establishes

With a report $h:X\to Y$, the observed record is $y_{n}=h(x_{n})$, or $y(t)=h(x(t))$. A constant report need not mean a constant state, as EX07’s radius shows. Repeated reports need not mean full-state recurrence, as EX05’s sign sequence shows.

Nor does an observed edge establish an action available at every compatible state. A proposed chain of coarse possibilities needs a consistent fine trajectory, rather than independently chosen witnesses for its successive edges.

A dynamic account should therefore retain the state coordinates, initial conditions, clock or step convention, rule, admitted actions, selected policy or input history, constraints, observation map, and claim being tested. Mathematical consequences follow from that account. Its correspondence to an actual process requires the relevant evidence.
