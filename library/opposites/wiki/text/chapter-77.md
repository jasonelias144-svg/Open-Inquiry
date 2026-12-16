[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 558](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=558) · [Previous](chapter-76.md) · [Next](chapter-78.md)

# CHAPTER 77 Lagrangian Mechanics and Stationary Action

Newtonian mechanics describes motion through forces and momentum changes. The Lagrangian formulation can express the same dynamics through a scalar function and a comparison among trajectories. Its usefulness becomes especially clear when several motions are coupled or constrained.

The comparison requires precision: which paths are allowed, which endpoints and times remain fixed, and which functional is varied. Stationary action then becomes a calculable condition. Economy of effort and paths of least resistance require their own objectives and constraints.

<a name="section-77-1"></a>

## 77.1 Coordinates Describe a Configuration

Let $q=(q_{1},\ldots,q_{n})$ be independent generalized coordinates in a local region of configuration space. They specify an allowed arrangement; velocities $\dot{q}$ are additional state data. A coordinate may be a distance or an angle, so its units must be retained.

For particle positions $\mathbf r_{i}(q,t)$, the chain rule gives

$$
\dot{\mathbf r}_i
=\sum_a\frac{\partial\mathbf r_i}{\partial q_a}\dot q_a
+\frac{\partial\mathbf r_i}{\partial t}.
$$

The kinetic energy $K=\sum_i m_i|\dot{\mathbf r}_i|^2/2$ can consequently depend on $q$, $\dot{q}$, and $t$. For the conservative mechanical class considered here, with ideal constraints represented by the coordinates, choose $L(q,\dot{q},t)=K-U$. The Lagrangian has units of energy. This form does not exhaust all possible Lagrangians.\[50,53\]

The coordinates organize the calculation without deciding which arrangement is desirable. A configuration also differs from a complete trajectory: the latter specifies how the coordinates change through time.

<a name="section-77-2"></a>

## 77.2 Action Compares Whole Paths

**[Definition 77.2.1](chapter-77.md#section-77-2).** Fix times $t_{0}<t_{1}$ and endpoint configurations $q(t_{0})=q_{A}$, $q(t_{1})=q_{B}$. For sufficiently smooth paths in the coordinate region, define

$$
S[q]=\int_{t_0}^{t_1}L(q(t),\dot q(t),t)\,dt.
$$

Action has units J·s. It is a functional: its input is a path and its output a scalar. Neither its definition nor its units identify it with expended energy.

Around a candidate $q_{*}$, consider $q_{\varepsilon}=q_{*}+\varepsilon\eta$, where $\varepsilon$ is dimensionless and $\eta(t_{0})=\eta(t_{1})=0$. The first variation is $\delta S[q_{*};\eta]=(d/d\varepsilon)S[q_{\varepsilon}]$ at $\varepsilon=0$. Stationarity means this derivative vanishes for every allowed $\eta$.\[51\]

These comparison paths satisfy the stated geometric and endpoint conditions; they need not already solve the equations of motion. Requiring every comparison to solve those equations would remove the variations used in the derivation. Endpoint velocities are not fixed in this version of the problem. Allowing endpoints or endpoint times to vary would change its boundary conditions.

<a name="section-77-3"></a>

## 77.3 Deriving the Euler–Lagrange Equation

Assume $L$ has the required continuous derivatives and $q_{*}$ is twice differentiable. Differentiation under the integral gives

$$
\delta S
=\int_{t_0}^{t_1}\sum_a
\left(
\frac{\partial L}{\partial q_a}\eta_a
+\frac{\partial L}{\partial\dot q_a}\dot\eta_a
\right)\,dt.
$$

Although $q$ and $\dot{q}$ are separate arguments when taking these partial derivatives, the path variation satisfies $\delta\dot q = \dot{\eta}$. Integration by parts yields

$$
\delta S
=\left[\sum_a\frac{\partial L}{\partial\dot q_a}\eta_a\right]_{t_0}^{t_1}
+\int_{t_0}^{t_1}\sum_a
\left[
\frac{\partial L}{\partial q_a}
-\frac{d}{dt}\left(\frac{\partial L}{\partial\dot q_a}\right)
\right]\eta_a\,dt.
$$

The endpoint-zero variations remove the displayed boundary term. Since each interior variation is otherwise arbitrary, stationarity requires

$$
\frac{d}{dt}\left(\frac{\partial L}{\partial\dot q_a}\right)
-\frac{\partial L}{\partial q_a}=0
\qquad\text{for each independent coordinate }q_a.
$$

**[Result 77.3.1](chapter-77.md#section-77-3).** These are the Euler–Lagrange equations.\[50,51\] For Cartesian particles with constant masses and position-dependent $U$, they give $m_i\ddot{\mathbf r}_i=-\nabla_i U$. The path comparison and local force equation are equivalent under these assumptions. A trajectory-level formulation can therefore produce local differential equations.

The resulting equations can instead be solved from initial position and velocity. Fixed-endpoint and initial-value problems impose different data; a specified pair of endpoints need not determine exactly one solution.

<a name="section-77-4"></a>

## 77.4 The Oscillator as an Explicit Companion

Use EX16’s unforced, undamped companion, with $m,k>0$ and displacement $x$:

$$
L=\frac m2\dot x^2-\frac k2x^2,
\qquad
\frac{\partial L}{\partial\dot x}=m\dot x,
\qquad
\frac{\partial L}{\partial x}=-kx.
$$

The Euler–Lagrange equation is $m \ddot{x}+kx=0$, precisely Newton’s equation with restoring force $-kx$. With $\omega_{0}=\sqrt{k/m}$, its solutions are $x(t)=A \cos(\omega_{0}t)+B \sin(\omega_{0}t)$. Angular frequency $\omega_{0}$ has units s⁻¹; ordinary frequency is $\omega_{0}/(2\pi)$ in hertz.

Here $L=K-U$ while the conserved mechanical energy is $K+U=m\dot{x}^{2}/2+kx^{2}/2$. The subtraction in $L$ encodes the equation of motion; it does not assert that the two positive energy contributions annihilate. Nor does the action’s scalar value determine the oscillator’s energy without the path and its time dependence.

<a name="section-77-5"></a>

## 77.5 Stationary Need Not Mean Minimal

A minimum requires an inequality comparing the functional with its values on other admissible paths. In this smooth problem with two-sided variations, a minimum must be stationary; stationarity alone does not establish a minimum. Second variations help classify a stationary path, but minimality is not defined as a second-order derivative condition.\[51\]

Consider the oscillator on $[0,T]$ with $x(0)=x(T)=0$. The path $x_{*}=0$ is stationary for every $T>0$. Since its Lagrangian is quadratic, the following difference is exact:

$$
S[\varepsilon\eta]-S[0]
=\frac{\varepsilon^2}{2}\int_0^T
\left(m\dot\eta^2-k\eta^2\right)\,dt.
$$

For $\eta(t)=A \sin(n\pi t/T)$, with nonzero $A$ and positive integer $n$,

$$
S[\varepsilon\eta]-S[0]
=\frac{m\varepsilon^2A^2T}{4}
\left[\left(\frac{n\pi}{T}\right)^2-\omega_0^2\right].
$$

If $T>\pi/\omega_{0}$, the $n=1$ direction lowers the action, while sufficiently large $n$ raises it. Both changes occur for arbitrarily small nonzero $\varepsilon$. Thus the stationary zero path is a saddle.

For a complete short-interval comparison, use the endpoint-zero inequality

$$
\int_0^T\dot\eta^2\,dt
\ge\frac{\pi^2}{T^2}\int_0^T\eta^2\,dt,
$$

with equality exactly for multiples of $\sin(\pi t/T)$.\[52\] It gives:

| Duration             | Action classification of $x_{*}=0$ with zero endpoints          |
|----------------------|-----------------------------------------------------------------|
| $0<T<\pi/\omega_{0}$ | Strict global minimum in the stated path class                  |
| $T=\pi/\omega_{0}$   | Non-strict global minimum; a sine family has the same action    |
| $T>\pi/\omega_{0}$   | Saddle; admissible directions both increase and decrease action |

At $T=\pi/\omega_{0}$, every path $x=A \sin(\omega_{0}t)$ satisfies both the equation and zero endpoints. If $x(0)=0$ but $x(T)$ is prescribed nonzero at that duration, no oscillator solution meets those endpoint data. Existence and uniqueness must therefore be assessed, rather than inferred from the stationarity principle.

The oscillator still has bounded motions $A \cos(\omega_{0}t)+B \sin(\omega_{0}t)$. A saddle of this path functional does not imply instability of its equilibrium under initial-state perturbations. The comparison space and the dynamical question are different.

<!-- FIGURE_INSERT_BEGIN 48 -->

<a name="figure-48"></a>

### Figure 48. Stationary action need not be least action

<img src="../images/plate-48.svg" alt="Figure 48. Stationary action need not be least action. The full reading and scope follow this plate.">

For Chapter 77’s undamped oscillator, fix zero endpoints and choose $m=k=1$ in compatible normalized units, so $\omega_0=1$ and $T=2\pi$. The stationary path $x_*(t)=0$ admits endpoint-preserving variations $x_{\varepsilon}=\varepsilon\eta_n$ with $\eta_n(t)=\sin(n\pi t/T)$. $$ S[x]=\int_0^{T}\!\left(\tfrac12\dot x^2-\tfrac12 x^2\right)dt, \quad \delta S[0;\eta_n]=0,\quad \Delta S_n=S[\varepsilon\eta_n]-S[0]. $$

**Reading the figure.** Both directions have zero first variation at the central path. Yet arbitrarily small allowed departures can either decrease or increase the action. The zero path is stationary but is a saddle of this functional, not a minimum.

**Scope.** Fixed endpoints and time, smooth path variations, and the specified quadratic oscillator. A saddle of the path action is not a claim that the oscillator’s initial-value equilibrium is dynamically unstable; the questions use different comparison spaces.

\[Drawing: see [Figure 48](chapter-77.md#figure-48) in the PDF.\]

<!-- FIGURE_INSERT_END 48 -->

<a name="section-77-6"></a>

## 77.6 Constraints Can Simplify Equations While Retaining Reactions

Consider a point mass $m$ on an ideal massless rigid link of length $\ell$, with fixed pivot, moving in a vertical plane under gravity. Let $\theta$ measure its angle from the downward vertical. The link imposes a holonomic constraint: a relation among positions that one angle can incorporate.

Using $U=0$ at the bottom,

$$
K=\frac12m\ell^2\dot\theta^2,
\qquad
U=mg\ell(1-\cos\theta),
\qquad
m\ell^2\ddot\theta+mg\ell\sin\theta=0.
$$

The last equation follows by taking the two derivatives of $L=K-U$. The ideal link reaction is radial, while allowed virtual displacements and velocities are tangential. Its virtual work and actual power therefore vanish for this fixed-pivot model.

Eliminating the radial coordinate removes the reaction from the angular equation. The reaction remains physically present and must be reconstructed if link loads or structural limits matter. A moving support can do work, and its explicit time dependence needs accounting. Constraints on velocities that cannot be integrated into position relations also require their own treatment.\[50,53\]

<a name="section-77-7"></a>

## 77.7 Conjugate Momentum and Energy

**[Definition 77.7.1](chapter-77.md#section-77-7).** Define the momentum conjugate to $q_{a}$ as $p_{a}=\partial L/\partial\dot{q}_{a}$. If $L$ is independent of $q_{a}$, the Euler–Lagrange equation gives $\dot{p}_{a}=0$. This is the conservation associated with a cyclic coordinate. For an angle, the conjugate quantity can have angular-momentum units; it need not be a Cartesian linear momentum.

**[Definition 77.7.2](chapter-77.md#section-77-7).** Define the Lagrangian energy function

$$
E_L=\sum_a\dot q_a p_a-L.
$$

**[Result 77.7.3](chapter-77.md#section-77-7).** Differentiating, the terms $\ddot{q}_{a} p_{a}$ cancel those from differentiating $L$. Along an unforced Euler–Lagrange solution, the remainder is $dE_{L}/dt=-\partial L/\partial t$. Therefore an autonomous Lagrangian, with no explicit time dependence, conserves $E_{L}$.

For the oscillator and fixed-pivot pendulum, $E_{L}=K+U$. A general coordinate or interaction model needs the displayed calculation before identifying $E_{L}$ with a particular physical energy.

These are elementary symmetry–conservation relations within the framework of Noether’s theorem.\[50\] A symmetry statement must specify its transformation of the coordinates and velocities, and any time dependence. Conservation is a consequence along solutions, not a substitute for specifying that transformation and the equations.

<a name="section-77-8"></a>

## 77.8 Different Lagrangians Can Describe the Same Motion

**[Result 77.8.1](chapter-77.md#section-77-8).** Let $f(q,t)$ be a smooth scalar with units J·s and define $L'=L+df/dt$. Its action satisfies

$$
S'[q]=S[q]+f(q_B,t_1)-f(q_A,t_0).
$$

For the fixed endpoint data, the added quantity is constant across comparison paths. Hence $\delta S'=\delta S$, and the equations of motion agree.\[50\] Their action values can differ while all these stationary paths remain the same.

Adding a constant $C$ to $U$ is a simple case: $L$ decreases by $C$ and $S$ decreases by $C(t_{1}-t_{0})$, without changing the forces or stationarity. The scalar action value depends on the chosen representative and boundary convention. The dynamics depends on the variation under the declared conditions.

<a name="section-77-9"></a>

## 77.9 Drive and Damping Need a Force Account

**[Definition 77.9.1](chapter-77.md#section-77-9).** For forces not already represented in $U$, define generalized forces through virtual work:

$$
\delta W=\sum_aQ_a\eta_a,
\qquad
Q_a=\sum_i\mathbf F_i^{\mathrm{other}}
\cdot\frac{\partial\mathbf r_i}{\partial q_a}.
$$

Their units follow the coordinate: force for a displacement, torque for an angle. With ideal constraint reactions treated appropriately, the equations become $d/dt(\partial L/\partial\dot{q}_{a})-\partial L/\partial q_{a} = Q_{a}$.\[53,54\] Equivalently, the Lagrange–d’Alembert statement is $\delta S+\int\sum_{a}Q_{a}\eta_{a}\,dt=0$. The added virtual-work term need not be the variation of a potential.

For EX16, take the same oscillator $L$ but now set $Q=F_{0} \cos(\Omega t)-c \dot{x}$, with $c>0$. Then

$$
m\ddot x+c\dot x+kx=F_0\cos(\Omega t),
\qquad
\frac{d}{dt}(K+U)
=F_0\cos(\Omega t)\dot x-c\dot x^2.
$$

The drive supplies or removes power according to phase; damping removes mechanical energy at the nonnegative rate $c\dot{x}^{2}$. Keeping $L=K-U$ while discarding $Q$ would describe a different system. The unforced stationary-action calculation does not erase these influences.

<a name="section-77-10"></a>

## 77.10 Contact and Control Remain Physical Constraints

For a mechanical model in independent coordinates, a common form is

$$
M(q)\ddot q+h(q,\dot q)
=B(q)u+J(q)^T\lambda.
$$

Here $M$ is the mass matrix, $h$ collects the specified remaining inertial and conservative terms, $Bu$ represents actuator generalized forces, and $J^{T}\lambda$ represents contact forces through the contact Jacobian. This equation requires compatible contact kinematics and force conditions.\[54\]

For example, an ideal non-adhesive ground contact can push but cannot pull. With gap $g_{n}$ and normal force $N$, a unilateral model uses $g_{n}\geq0$, $N\geq0$, and $g_{n}N=0$. A sticking Coulomb contact additionally requires zero relative tangential velocity and tangential force within $|f_{t}|\leq\mu_{f}N$. Sliding and impact need their corresponding laws.

Consequently, reducing friction does not automatically improve a supported movement: it can reduce available horizontal force. A path that demands tensile ground reaction or unavailable actuator force fails the declared model. Smooth-looking motion alone does not establish these requirements.\[54\]

<a name="section-77-11"></a>

## 77.11 Economy Requires Its Own Objective

The mechanics can support a precise investigation of coordinated movement. Specify the task, initial state, duration, contacts, actuator limits, and disturbances. Then decide what should be reduced while preserving successful completion.

Even for the driven oscillator, three trajectory quantities ask different questions:

| Functional                                      | Units | What it measures in the declared model     |
|-------------------------------------------------|-------|--------------------------------------------|
| $S=\int(K-U)\,dt$                               | J·s   | Lagrangian action                          |
| $E_{\mathrm{loss}}=\int c\dot{x}^{2}\,dt$       | J     | Mechanical energy dissipated by the damper |
| $C_{u}=\int u(t)^{2}\,dt$, with force input $u$ | N²·s  | A chosen squared-force control cost        |

A squared-force cost is a mathematical choice; interpreting it as physiological effort would require justification. The same applies to movement duration, peak load, or another proposed objective. Their optima depend on which task and admissible controls are held fixed.

For a martial or other skilled movement, useful questions include whether a change lowers the selected cost, retains support, and leaves the next required action available. These are testable proposals once their variables and comparisons are specified. Stationary action supplies mechanical equations; it does not select an ethical aim or automatically establish an optimum for a trained human movement.

<a name="section-77-12"></a>

## 77.12 What the Reformulation Contributes

The Lagrangian method brings configuration, coupling, and constraints into a common calculation. Its first variation recovers local equations, and its symmetries help identify conserved quantities. The oscillator demonstrates why stationarity, minimality, and dynamical stability must retain their own comparison conditions.

The subtraction $K-U$ provides one exact operation within a defined model. Its interpretation follows from the action and derivatives, rather than from subtraction alone. Similarly, eliminating a coordinate can simplify an equation while leaving a physical reaction present; a symmetry can preserve a quantity while allowing continuing motion.

Quantum binding introduces a state space, Hamiltonian, and interpretation suited to the atomic problem. The classical energy and interaction vocabulary remains available for the comparison.

Source notes

\[50\] David Tong, Classical Dynamics, “The Lagrangian Formalism,” selected §§2.1–2.4: action, Euler–Lagrange equations, generalized coordinates, constraints, total-derivative freedom, and elementary symmetry/conservation relations. The oscillator classification and mechanical examples are developed explicitly here. <https://davidtong.org/teaching/classical-dynamics/dynhtml/S2> <https://davidtong.org/pdfs/teaching/classical-dynamics/clas2.pdf>

\[51\] Richard P. Feynman, Robert B. Leighton, and Matthew Sands, The Feynman Lectures on Physics, Volume II, [Chapter 19](chapter-19.md), selected fixed-endpoint first-variation derivation and clarification that stationary action need not be minimal. <https://www.feynmanlectures.caltech.edu/II_19.html>

\[52\] ETH Zürich, Analysis IV, FS2026, Problem Set 9, §9.5 and its solution: endpoint-zero Wirtinger inequality and equality condition. The duration-dependent oscillator classification follows by applying that inequality to the displayed exact quadratic difference. <https://metaphor.ethz.ch/x/2026/fs/401-2464-00L/newex/ps9sol.pdf>

\[53\] MIT OpenCourseWare, 2.003SC Engineering Dynamics, Fall 2011, “Lagrange Equations,” selected overview of kinetic/potential energy and generalized forces defined through nonconservative virtual work. <https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/pages/lagrange-equations/>

\[54\] Russ Tedrake, Underactuated Robotics, “Multi-Body Dynamics” and “Highly-articulated Legged Robots,” selected generalized-force, constraint-force, actuation, and contact/friction passages. The single-oscillator power balance and example cost comparisons are derived here; no human movement optimum is established. <https://underactuated.mit.edu/multibody.html> <https://underactuated.mit.edu/humanoids.html>
