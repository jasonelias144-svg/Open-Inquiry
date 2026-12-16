[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 393](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=393) · [Previous](chapter-55.md) · [Next](chapter-57.md)

# CHAPTER 56 Support, Momentum, and Balance

A body can be directly above its support and still be moving too quickly to settle within it. A body beyond the support region can, under an ideal model, have enough inward motion to settle without moving that region. Position, motion, and available control therefore have to be considered together.

EX09 makes their relationship explicit. Its assumptions yield a capture coordinate combining position and momentum. They also allow a precise distinction between remaining at rest, settling somewhere on the support, and returning to a chosen resting point.

<a name="section-56-1"></a>

## 56.1 The State and the Control

Work in an inertial frame with stationary level ground. Represent the body by a point mass $M>0$ at horizontal position $x$ and constant height $h>0$. Let $v=\dot{x}$, and let gravity have downward acceleration $G>0$.

The horizontal state is $(x,v)\in \mathbb{R}^{2}$. The fixed support region is $[-b,b]$, with $b>0$. A pressure point $p(t)$ can be selected within that region. The pressure point and the center of mass are different variables; the pressure point is also different from the location of a foot as a whole.

Fixed support means that this region stays fixed. It does not require $p$ to stay at its center or remain constant. Admit piecewise continuous pressure histories with finitely many switches on each finite interval, always satisfying $|p(t)|\leq b$.

Assume that the contact can realize the required force with zero net moment about the center of mass. No pressure-rate bound, friction constraint, joint limit, sensing error, or ongoing disturbance is included initially. These omissions identify the nominal model rather than a complete account of a person.

<a name="section-56-2"></a>

## 56.2 From Contact Force to Horizontal Acceleration

Let $R_{x}$ and $R_{z}$ be the horizontal and upward components of the contact resultant, acting through the ground point $(p,0)$. Constant height gives zero vertical acceleration, so $R_{z}=MG$. Newton’s force law and the zero-moment condition supply the remaining relation.\[21\]

The displacement from the center of mass to the contact point has components $(p-x,-h)$. Vanishing planar moment requires

$$
(p-x)R_z+hR_x=0.
$$

Consequently $R_{x}=MG(x-p)/h$. Substituting this into $M \ddot{x} = R_{x}$ yields

$$
\ddot x=\omega_0^2(x-p),\qquad
\omega_0=\sqrt{G/h}.
$$

The sign is destabilizing for a fixed pressure point: $x>p$ gives positive acceleration. This support arrangement does not behave like a spring pulling $x$ back toward $p$.

The equation is linear because the height and moment assumptions make the force ratio fixed. It is not the unrestricted equation of a rigid pendulum with constant length and changing height.

<a name="section-56-3"></a>

## 56.3 Rest Is a Continuation, Not Just a Snapshot

Concepts · [Equilibrium](appendix-i.md#term-equilibrium)

For a selected constant pressure $p_{0}$, an equilibrium has $x=p_{0}$ and $v=0$. Its acceleration is zero, and the contact force balances gravity without a moment. Static equilibrium means rest in the chosen frame with the required force and torque conditions.\[21\]

Zero velocity at one instant does not establish this continuation. If $x\ne p_{0}$, the model immediately accelerates. Likewise, choosing $p=x$ eliminates the current horizontal acceleration but does not eliminate a nonzero current velocity.

Every point $(c,0)$ with $|c|\leq b$ can be an admissible static equilibrium when $p=c$ is selected. A body at rest away from the support’s center is not thereby unbalanced; the available pressure choice matters.

Existence of an exact resting trajectory also does not establish perturbation stability. [Chapter 52](chapter-52.md) showed that a fixed-pressure equilibrium is a saddle under arbitrary small two-coordinate state perturbations. A feedback law or another recovery action changes that question.

<a name="section-56-4"></a>

## 56.4 Momentum in a Length Coordinate

**[Definition 56.4.1](chapter-56.md#section-56-4).** Write horizontal linear momentum as $\ell=Mv$. Its rate is $\dot\ell=M\omega_0^2(x-p)$. Define the capture coordinate

$$
\xi=x+\frac{v}{\omega_0}
=x+\frac{\ell}{M\omega_0}.
$$

Both terms have units of length. The velocity term multiplies velocity by the characteristic time $1/\omega_{0}$. The momentum term therefore uses momentum per unit mass, not an unspecified quantity of motion.

Differentiation gives

$$
\dot\xi=v+\frac{\ddot x}{\omega_0}
=\omega_0(\xi-p).
$$

The instantaneous capture-point framework uses the same position-velocity combination.\[20\] Its particular capture meaning here will follow from a successful control construction and a necessity proof.

Mass cancels from the acceleration and capture-coordinate formulas when position and velocity are fixed. At the same position and fixed nonzero momentum, different masses instead give different $\ell/(M\omega_0)$. A momentum comparison must retain what is held fixed.

<a name="section-56-5"></a>

## 56.5 The State Component That the Report Discards

Define $\eta=x-v/\omega_{0}$. Then $x=(\xi+\eta)/2$ and $v=\omega_{0}(\xi-\eta)/2$, while

$$
\dot\xi=\omega_0(\xi-p),\qquad
\dot\eta=-\omega_0(\eta-p).
$$

For a prescribed input history, $\xi$ has an exactly closed equation. It nevertheless merges different positions and velocities. The remaining coordinate $\eta$ is needed to reconstruct the full state.

For constant $p$, $\xi$ departs exponentially from $p$ unless initially equal to it; $\eta$ approaches $p$. The control problem is therefore to choose an admissible pressure that prevents the growing component from departing.

A full-state policy $p=\pi(x,v)$ need not become a function of $\xi$ alone. Closure of the controlled coordinate equation under a supplied input is distinct from having enough information to implement every possible policy.

<a name="section-56-6"></a>

## 56.6 A Pressure Choice That Produces Capture

Hold $p=c$. Solving the first modal equation gives $\xi(t)=c+(\xi_{0}-c)\exp(\omega_0 t)$. Bounded motion requires $c=\xi_{0}$.

With that exact choice, the full solution is

$$
x(t)=c+(x_0-c)e^{-\omega_0t},\qquad
v(t)=-\omega_0(x_0-c)e^{-\omega_0t},
\qquad c=\xi_0.
$$

At time zero, its velocity is $v_{0}$ because $c=x_{0} + v_{0}/\omega_{0}$. Direct substitution verifies the original equations. The state approaches $(c,0)$.

This is asymptotic capture. Except when the initial state is already $(c,0)$, the trajectory does not arrive exactly at rest in finite time. Setting the pressure point immediately does not reset the moving mass.

When $x_{0}>c$, velocity is negative while acceleration is positive: the mass moves inward and is being slowed. Acceleration toward the positive side can therefore brake a negative velocity. Direction of force alone does not describe the recovery.

<a name="section-56-7"></a>

## 56.7 The Exact Nominal Capture Condition

**[Definition 56.7.1](chapter-56.md#section-56-7).** Define nominal capture as existence of an admitted pressure history such that $(x(t),v(t))\to(c,0)$ for some $c\in[-b,b]$, with no movement of the support region and no additional state constraints.

**[Result 56.7.2](chapter-56.md#section-56-7).** The constant-pressure construction proves sufficiency when $|\xi_{0}|\leq b$. To prove necessity for every admitted pressure history, use the integrating factor:

$$
e^{-\omega_0t}\xi(t)
=\xi_0-\omega_0\int_0^t e^{-\omega_0s}p(s)\,ds.
$$

A captured state has bounded $\xi$, making the left side tend to zero. Hence

$$
\xi_0=\omega_0\int_0^\infty e^{-\omega_0s}p(s)\,ds.
$$

The weights are nonnegative and integrate to one. Since every pressure value lies in $[-b,b]$, their weighted average also lies there. Thus nominal capture is possible exactly when $|\xi_{0}|\leq b$.

In the full state plane, this gives

$$
C=\left\{(x,v):\left|x+\frac{v}{\omega_0}\right|\le b\right\}.
$$

This is a strip between the lines $v=\omega_{0}(-b-x)$ and $v=\omega_{0}(b-x)$. The capture interval is its one-coordinate description, not a replacement for the entire moving state.

If $\xi_{0}>b$, a direct comparison gives $\xi(t)\geq b+(\xi_{0}-b)\exp(\omega_0 t)$ for every admitted pressure history. Reflection gives the negative-side result. Outside $C$ therefore means noncapture under these exact controls, not merely failure of the constant-pressure construction.

<a name="section-56-8"></a>

## 56.8 Position Alone Does Not Decide Capture

For an illustrative calculation, choose $G=9.81$ m/s², $h=1$ m, and $b=0.10$ m. Then $\omega_{0}\approx3.132$ s⁻¹. Values below are rounded.

| $x_{0}$, meters | $v_{0}$, meters/second | $\xi_{0}$, meters | Nominal capture |
|-----------------|------------------------|-------------------|-----------------|
| 0               | 0                      | 0                 | Yes             |
| 0               | 0.20                   | 0.0639            | Yes             |
| 0               | 0.50                   | 0.1596            | No              |
| 0.08            | 0                      | 0.0800            | Yes             |
| 0.12            | −0.20                  | 0.0561            | Yes             |

The first three states have identical position and different capture outcomes. The final state is beyond the support interval in position, yet its inward motion gives an admissible capture point.

For that final state, select $p=\xi_{0}$, approximately 0.0561 m. The exact equality defines the policy; the decimal is rounded. The settling trajectory follows from [Section 56.6](chapter-56.md#section-56-6). No separate position boundary or friction limit has been imposed.

At $x=0.08$ m and $v=0$, choosing $p=0.08$ m preserves static equilibrium. Choosing $p=0$ instead produces positive acceleration. The position does not carry an equilibrium classification independently of the selected input.

These are consequences of the declared parameters and equations, not measured human balance thresholds.

<a name="section-56-9"></a>

## 56.9 Capture Somewhere and Return to a Chosen Point

The constant-pressure policy settles at $\xi_{0}$. It does not generally restore the original resting location. A more specific recovery goal needs another admissible control argument.

For example, every state with $|\xi_{0}|<b$ can be made to approach the central equilibrium $(0,0)$ in this nominal model. If $0<\xi_{0}<b$, first choose $p=b$. Then $\xi(t)=b+(\xi_{0}-b)\exp(\omega_0 t)$ decreases to zero at

$$
T=\frac1{\omega_0}\log\left(\frac{b}{b-\xi_0}\right).
$$

At that time switch to $p=0$. The growing coordinate is now zero and remains so, while $\eta$ decays; therefore $x$ and $v$ approach zero. For negative $\xi_{0}$, reflect the construction using $p=-b$. If $\xi_0=0$, choose $p=0$ from the start.

This argument permits pressure switches and imposes no other state or force constraints. It proves the specified return within that scope.

The boundary behaves differently. At $\xi_0=b$, the weighted-average equality requires $p=b$ almost everywhere for bounded $\xi$. Thus $\xi$ stays $b$ and the state cannot approach the central equilibrium. It can still be captured at $(b,0)$. The negative boundary is analogous.

As $|\xi_{0}|$ approaches $b$ from inside, the first-stage time grows without bound. The closed capture interval and the set permitting return to this interior target therefore have different boundary behavior.

<a name="section-56-10"></a>

## 56.10 Action Availability Is Not an Automatic Guarantee

Membership in $C$ means that a successful pressure history exists. It does not mean that every admitted history preserves capturability.

From initial rest at the center, holding $p=b$ gives $\xi(t)=b[1-\exp(\omega_0 t)]$. It passes below $-b$ after time $(\log2)/\omega_{0}$ even though the pressure remains admissible. A control bound alone does not select a successful policy.

An ordinary bounded pressure switch changes acceleration, leaving $x$, $v$, and $\xi$ continuous. A separately idealized horizontal impulse $J$ through the center of mass instead changes momentum immediately, with position unchanged and $M(v_+-v_-)=J$. Therefore

$$
\xi_+-\xi_- =\frac{J}{M\omega_0}.
$$

The resulting state can be tested against the nominal strip if the other assumptions remain in force. Pressure selection and momentum reset are distinct interventions with different trajectory effects.

<a name="section-56-11"></a>

## 56.11 The Role of Angular Momentum

The zero-moment assumption can be exposed by extending the force accounting while keeping $h$ constant. Take $x$ horizontal and $z$ upward in a right-handed frame. Let $H_{y}$ be angular momentum about the center of mass along the transverse $y$-axis. With no additional external moment,

$$
\dot H_y=MG(x-p)-hM\ddot x.
$$

Define $p_{\mathrm{eff}}=p+\dot H_y/(MG)$. Then $\ddot{x} = \omega_0^2(x-p_{\mathrm{eff}})$ and $\dot{\xi} = \omega_{0}(\xi-p_{\mathrm{eff}})$. Zero angular-momentum rate makes $p_{\mathrm{eff}}=p$; allowing a nonzero rate changes the effective control location.

This is the distinction between center of pressure and centroidal moment pivot used in the robotics framework.\[20\] A bound on $p$ supplies no identical bound on $p_{\mathrm{eff}}$ without a corresponding constraint on angular-momentum rate.

A small angular-momentum value is not a proof of small rate. Nor does the extended equation permit unlimited sustained momentum generation. It identifies an omitted quantity whose evolution and limits must be supplied before the capture conclusion is transferred.

<a name="section-56-12"></a>

## 56.12 Which Constraints the Model Has Actually Checked

Finite support is already represented by $|p|\leq b$. The nominal model omits a full account of contact-force feasibility and the articulated system producing the pressure history.

For instance, adding a friction requirement $|R_{x}|\leq\mu_{f} R_{z}$, $\mu_{f}\geq0$, would impose the further zero-moment constraint

$$
|x-p|\le\mu_f h.
$$

It was absent from the capture proof. Pressure-rate bounds, force limits, joint ranges, and a restricted position region similarly change which trajectories are admitted. The central-return construction must also be reconsidered when such conditions are added.

Changing height alters vertical force balance and the time scale. Moving a foot changes the support region. Uncertain state estimates and ongoing disturbances change what a policy knows and must tolerate. None is supplied by retaining the same symbol $\xi$.

Noncapture in the nominal model does not establish inevitable failure under a larger action set. Nominal capture likewise does not certify a particular human movement. The model states exactly which existence claim has been proved and which physical conditions remain outside it.

<a name="section-56-13"></a>

## 56.13 Balance as a State-and-Action Relation

Position specifies where the mass is. Momentum specifies its current motion. Available support specifies which force arrangements the ideal controller may select. Their combination determines whether the stated resting goal is accessible.

Static equilibrium, capture somewhere on the support, return to a chosen point, and stability under perturbation are different questions. The same model can answer them differently at the same state, especially at a control boundary.

The mechanical model specifies how opposed forces, existing momentum, and control capacity enter one recovery problem. It provides a bridge to studies of supported movement without reducing the whole activity to a point-mass equation.

SOURCE NOTES

\[20\] Robert J. Griffin, Georg Wiedebach, Sylvain Bertrand, Alexander Leonessa, and Jerry Pratt, “Walking Stabilization Using Step Timing and Location Adjustment on the Humanoid Robot, Atlas,” arXiv:1703.00477v2 (2017). Selected equations 1–4 and 7 and the discussion of pressure/CMP control. The nominal capture-set and central-return proofs above are derived from the stated EX09 assumptions, rather than attributed as whole-body or human capture theorems. <https://arxiv.org/pdf/1703.00477>

\[21\] OpenStax, University Physics Volume 1, [Section 12.1](chapter-12.md#section-12-1), “Conditions for Static Equilibrium,” selected force, torque, and rest conditions. The planar force derivation and state/control interpretation are made explicit here. <https://openstax.org/books/university-physics-volume-1/pages/12-1-conditions-for-static-equilibrium>
