[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 423](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=423) · [Previous](chapter-59.md) · [Next](chapter-61.md)

# CHAPTER 60 Control Limits and the Cost of Response

A response can satisfy its action limits while failing its purpose. Several successful responses can also differ in duration, expenditure, disruption, or the options they leave afterward.

The control problem therefore needs both admission conditions and a comparison rule. This chapter extends EX06’s resource repair and EX09’s support model, then derives a simple time–effort tradeoff. The results identify what follows from specified constraints and costs without making those costs universal measures of value.

<a name="section-60-1"></a>

## 60.1 What Must a Feasible Response Satisfy?

Declare the initial state, dynamics, observation conditions, action repertoire, path constraints, target, and horizon. Input admission concerns the actions themselves. Task feasibility additionally concerns the trajectory they produce.

A pressure law can satisfy $|p|\leq b$ at every time and still drive $\xi$ outside the nominal capture interval. [Chapter 56](chapter-56.md) already supplied such a trajectory. Clipping a command guarantees its amplitude bound; it does not automatically preserve the original stability, recovery, or optimality argument.

For a policy required to work from an initial set and across disturbances, retain those quantifiers. One causal policy must meet the declared conditions for every admitted initial state and disturbance history. Its possible observations follow the stated sensing model. Requiring a formula to work for every arbitrary real number presented as an observation is a different condition.

Availability can depend on time, state, contact mode, remaining resources, and controller memory. A proposed value that ignores these dependencies may not represent an available action.

<a name="section-60-2"></a>

## 60.2 An Objective and Its Comparison Field

For a fixed initial state and nominal dynamics, a common finite-horizon objective is

$$
J_T(u)=\Phi(z(T))+\int_0^T\ell(z(t),u(t))\,dt.
$$

Here $\Phi$ evaluates the terminal state, while $\ell$ assigns a running cost. Initial conditions, evolution, and any input, path, or terminal requirements define the feasible trajectories. This separation between objective and constraints is standard in mathematical optimization and optimal control.\[25,26\]

An optimal solution must be feasible and attain the lowest objective value in the declared comparison field. A local optimum concerns a specified neighborhood; an optimum within one controller family need not be best among all admitted policies. An optimal trajectory from one initial state is also different from an optimal feedback law across a state domain.

A feasible candidate need not be optimal. Conversely, an unconstrained optimizer or an optimizer of a relaxed problem may be infeasible for the original problem. The objective, horizon, and comparison field belong in every optimality claim.

<a name="section-60-3"></a>

## 60.3 Hard Requirements and Soft Penalties

A hard constraint excludes violating candidates from the problem’s admitted solutions. It may represent a physical bound or a requirement imposed by the task. Its status as hard does not, by itself, establish a law of nature.

A soft target allows deviation while assigning it a penalty. For a dimensionless example, let the physical action range be $0\leq u\leq2$, prefer $u\leq1$, and minimize

$$
F_\lambda(u)=(u-2)^2+\lambda\max(0,u-1)^2,\qquad \lambda>0.
$$

On $[0,1]$, the smallest value is 1 at $u=1$. Above 1, completing the square gives the unique minimizer

$$
u_\lambda=1+\frac{1}{1+\lambda},\qquad
F_\lambda(u_\lambda)=\frac{\lambda}{1+\lambda}<1.
$$

Every finite positive $\lambda$ therefore permits a preferred-limit violation. Making this squared penalty large approaches the hard cap without enforcing it exactly. This example concerns this penalty; it is not a theorem that every penalty construction must behave identically.

Imposing $u\leq1$ as an actual constraint instead gives the constrained minimizer $u=1$. The two formulations encode different permitted compromises.

<!-- FIGURE_INSERT_BEGIN 28 -->

<a name="figure-28"></a>

### Figure 28. A soft penalty is not a hard boundary

<img src="../images/plate-28.svg" alt="Figure 28. A soft penalty is not a hard boundary. The full reading and scope follow this plate.">

A preferred limit can be assigned a cost while still being exceeded by the optimizer. Excluding those actions as inadmissible is a different mathematical operation. $$ F_\lambda(u)=(u-2)^2+\lambda\max(0,u-1)^2,\quad 0\le u\le2; \qquad u_\lambda^*=1+\frac{1}{1+\lambda}>1. $$

**Reading the figure.** The gray half of the graph is the range admissible under a hypothetical hard cap. Both plotted penalties still optimize to its right. Greater penalty weight reduces, but does not eliminate, the violation in this example.

**Scope.** Chapter 60.3’s dimensionless scalar example, with the physical range $0\le u\le2$. The black curve is $F_1$ and the dashed gray curve is $F_4$. These optima are exact; not every penalty construction behaves this way.

\[Drawing: see [Figure 28](chapter-60.md#figure-28) in the PDF.\]

<!-- FIGURE_INSERT_END 28 -->

<a name="section-60-4"></a>

## 60.4 Paying for a New Action Changes the Model

EX09’s $|p|\leq b$ is a pressure bound relative to its fixed support. Paying a penalty does not create a pressure point outside that support.

If stepping is introduced, the state, available actions, contact geometry, transition times, and costs must describe it. A new support location can enlarge the response repertoire, but this is a larger model. It does not turn the original fixed-support impossibility into an allowed violation merely by renaming it a soft limit.

An emergency action must be available through a specified mechanism. A preference against using it and a condition making it unavailable are different kinds of limit.

<a name="section-60-5"></a>

## 60.5 Rate Limits Add State and History

Additionally take pressure to be absolutely continuous, with $|\dot{p}|\leq\rho$ almost everywhere, finite $\rho>0$, and initial pressure $p_{0}$. Then

$$
p(t)\in[-b,b]\cap[p_0-\rho t,p_0+\rho t].
$$

A requested change $\Delta p$ needs at least $|\Delta p|/\rho$ time. The instantaneous pressure choices used in earlier proofs are no longer all available immediately.

The difference is decisive even nominally. Take $D=0$, $\xi(0)=b$, and $p(0)=0$. Any admitted rate-limited pressure is continuous, so $\dot{\xi}(0)=\omega_{0}b>0$. The state moves above $b$ immediately and leaves the nominal capture interval. Later pressure choices bounded by $b$ cannot restore capture under Chapter 56’s model.

By contrast, the augmented initial state $\xi=b$, $p=b$ admits constant pressure $b$ and constant $\xi$. Thus $\xi$ alone no longer records all information needed for this feasibility question. One can use state $(\xi,p)$, control $v=\dot{p}$, and the corresponding amplitude and rate constraints.

A proof permitting an immediate handover jump cannot simply be reused when this actuator state is added.

<a name="section-60-6"></a>

## 60.6 Expenditure, Penalty, and Inventory

A cost can represent consumed resources, a disfavored outcome, elapsed time, or another declared criterion. These interpretations need their own units and accounting rules.

For EX09, $\int p^{2}\,dt$ has units length²·time. It is a possible squared-pressure-coordinate penalty, not automatically physical energy. Likewise, a squared-force integral is not mechanical work merely because both concern effort; work involves force acting through displacement. An energy interpretation needs an actuator or mechanical model supplying the conversion.

An explicitly depleting resource can instead be modeled by

$$
\dot q=-c(z,u),\qquad c(z,u)\ge0,\qquad q(0)=q_0,\qquad q(t)\ge0.
$$

This adds a remaining-stock state. Its constraint requires cumulative consumption not to exceed $q_{0}$. Replenishment would need another term.

The pressure range itself is not such a stock in the existing scalar support model. Using a pressure coordinate does not progressively consume that coordinate’s availability unless additional equations say so. A cost assigned to using the edge and a resource depleted by doing so are different constructions.

<a name="section-60-7"></a>

## 60.7 EX06: Declaring the Repair Cost

Write the resource ceiling as $B$ to distinguish it from EX09’s length $R$. The initial allocation is $(a,b)=(3,1)$, so require $B\geq4$. Throughout the path retain $a\geq1$, $b\geq1$, and $a+b\leq B$; the terminal target additionally requires $a\leq2b$.

Allow withdrawal $r$ from $a$ and addition $s$ to $b$, with $0\leq r\leq2$ and $s\geq0$. The endpoint is $(3-r,1+s)$. Withdrawals can occur first, followed by additions. This order retains the path constraints whenever the endpoint meets the budget. No rate or duration constraint is imposed in this allocation example.

The endpoint requirements reduce to

$$
r+2s\ge1,\qquad 4-r+s\le B.
$$

Assign a comparison cost $C=\alpha r+\beta s$, with $\alpha,\beta>0$ in compatible cost-per-amount units. Withdrawal and addition now have stated penalties. Neither coefficient is derived from the target ratio itself.

The cost is additional model data: the withdrawn amount need not be physically destroyed, and its assigned penalty need not equal a literal inventory loss.

<a name="section-60-8"></a>

## 60.8 Which Repair Minimizes That Cost?

With positive coefficients, a minimizing repair lies on $r+2s=1$. Otherwise both changes can be scaled down to equality, reducing cost. The scaled endpoint lies between the original start and the previous endpoint, preserving the budget because $B\geq4$.

On that boundary,

$$
r=1-2s,\qquad
0\le s\le\bar s=\min\!\left(\frac12,\frac{B-3}{3}\right),\qquad
C=\alpha+(\beta-2\alpha)s.
$$

If $\beta>2\alpha$, choose $s=0$ and $r=1$. If $\beta<2\alpha$, choose $s$ at its upper bound and $r=1-2s$. If $\beta=2\alpha$, every point on this feasible boundary has the same cost.

| $B$ | $\alpha$ | $\beta$ | Minimizing $(r,s)$ | Minimum $C$ |
|-----|----------|---------|--------------------|-------------|
| 5   | 1        | 1       | (0, 1/2)           | 1/2         |
| 5   | 1        | 3       | (1, 0)             | 1           |
| 4   | 1        | 1       | (1/3, 1/3)         | 2/3         |

At $B=4$, addition alone cannot reach the target, while removal alone can. Under the displayed equal costs, changing both variables is cheaper: the endpoint $(8/3,4/3)$ meets the ratio and exactly uses the budget.

Changing both was never required for feasibility. It becomes optimal under this particular action repertoire and cost. Altering either can change the comparison.

<a name="section-60-9"></a>

## 60.9 Fixed Time and Minimum Squared Effort

**[Result 60.9.1](chapter-60.md#section-60-9).** For a separate scalar construction, let $\dot{z}=u$, $z(0)=0$, $z(T)=L>0$, and $0\leq u\leq U$ with $U>0$. Take finite $T>0$ and piecewise continuous inputs. Feasibility requires $L\leq UT$, and constant $u=L/T$ proves sufficiency.

Minimize the squared-input criterion $J_{T}=\int_{0}^{T}u(t)^{2}\,dt$. Every feasible input satisfies $\int_{0}^{T}u(t)\,dt=L$, so

$$
\int_0^T\left(u(t)-\frac LT\right)^2\,dt
=J_T-\frac{L^2}{T}\ge0.
$$

Consequently, the minimum is $L^{2}/T$, attained by constant $u=L/T$ whenever $T\geq L/U$. This is a proved optimum for this initial state, terminal condition, horizon, action bound, and cost.

The minimum arrival time is instead $L/U$, attained by $u=U$. A longer permitted horizon lowers the minimum squared effort. Whether the extra time is acceptable is a further criterion.

<a name="section-60-10"></a>

## 60.10 Free Time Can Remove the Optimum

If every finite $T\geq L/U$ is allowed and only squared effort is minimized, the values $L^{2}/T$ approach zero as $T$ grows. No feasible finite-time arrival has zero effort. The infimum is zero, but no finite-time minimizer attains it.

A nonempty feasible field therefore need not contain an optimal response. “Make the response slower” gives improving candidates here, without furnishing a best finite duration.

Now assign a positive time price $\eta$ and effort weight $\zeta$, with units making the terms comparable. Minimizing $\eta T+\zeta L^{2}/T$ over $T\geq L/U$ gives

$$
T^*=\max\!\left\{\frac LU,\ L\sqrt{\frac{\zeta}{\eta}}\right\},
\qquad \eta>0,\ \zeta>0.
$$

The derivative is $\eta-\zeta L^{2}/T^{2}$, which changes sign at the unconstrained minimizing duration. The lower feasible-time bound supplies the maximum above.

The optimum now depends on the chosen weights. The dynamics and amplitude limit alone did not select their values.

<a name="section-60-11"></a>

## 60.11 Nominal, Worst-Case, and Expected Cost

An action schedule minimizing nominal cost need not minimize cost under disturbance. For a robust comparison, one can minimize the worst value of the chosen trajectory cost over admitted disturbance histories, while requiring the policy to satisfy its constraints for every such history.

The same causal policy must remain in place across that comparison. Choosing a different action retrospectively for each complete disturbance history grants additional information.

Expected cost requires a probability law. A hard amplitude bound alone provides none. A worst-case criterion and an expected criterion can rank policies differently even when both use the same dynamics and action limits.

Likewise, optimizing one demonstrated trajectory does not establish a feasible feedback policy for all states or observations. The original information and uncertainty conditions remain part of the optimization problem.

<a name="section-60-12"></a>

## 60.12 When Cost Changes Feasibility

Changing an objective while keeping all constraints fixed changes the ranking of feasible responses. It does not by itself alter which responses are feasible.

Adding a budget $J_{T}\le C_{\max}$ does impose another constraint. It can shrink the available trajectory set and the goals reachable under that budget. If expenditure affects future availability, the remaining resource also belongs in the continuing state description.

Multiple criteria need not have an agreed exchange rate. Minimum duration, minimum expenditure, maximum reserve, and minimum disruption can select different responses. Recording their tradeoffs does not require pretending that a single preferred weighting has already been supplied.

The resource-repair and time–effort examples make the distinction concrete: weights select among possibilities, while ceilings and action constraints determine which possibilities enter the comparison.

<a name="section-60-13"></a>

## 60.13 The Means of Maintaining a Condition

The means of maintaining a condition belong in its description. A fitting endpoint may require an unavailable jump, consume a limited stock, delay another purpose, or become preferable only under a chosen measure of cost.

Mathematics can establish feasibility and optimality relative to explicit requirements. Which costs should count, whose losses matter, and which conditions should remain nonnegotiable require further justification. The examples here are conditional constructions, not validated training or operating prescriptions.

SOURCE NOTES

\[25\] Stephen Boyd and Lieven Vandenberghe, “Convex Optimization,” accompanying lecture slides, revised with Parth Nobel. <https://web.stanford.edu/~boyd/cvxbook/bv_cvxslides.pdf>. Selected framework reference for constraints, feasible points, optimal values, local optimality, and nonattainment.

\[26\] Russ Tedrake, “Trajectory Optimization,” in Underactuated Robotics, online MIT course notes. <https://underactuated.mit.edu/trajopt.html>. Framework reference for finite-horizon running and terminal costs, trajectory constraints, and the distinction between optimization from one initial condition and a feedback policy over a domain. The examples and displayed optima in this chapter are derived explicitly above.
