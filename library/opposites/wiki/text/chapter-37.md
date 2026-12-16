[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 259](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=259) · [Previous](chapter-36.md) · [Next](chapter-38.md)

# CHAPTER 37 Resources, Boundaries, and Coupling

A contribution can be individually possible and jointly unavailable. Its realization may depend on a shared supply, an outlet, another participant’s allocation, or an action that the selected repertoire does not permit.

These dependencies require records of quantities, constraints, connections, and controls. A change in allocation within one feasible field differs from an increase in resources, a changed connection, or an enlarged action repertoire. The same apparent obstruction can call for different changes depending on which record creates it.

<a name="section-37-1"></a>

## 37.1 A Resource Can Be a State Variable

A resource is something whose availability matters to the selected activity. A model might represent its stock, allocation, rate of supply, or capacity over a specified interval. These quantities need units and a time convention. A stock of material and a rate of delivery cannot be substituted for one another without that additional structure.

Resource and variable are compatible descriptions: one identifies a role in the activity, the other a role in the mathematics. For example, declare nonnegative stock $r_{n}$ and incoming amount $I_{n}$, with inflow available before withdrawal $C_{n}$. A simple inventory model is

$$
r_{n+1}=r_n+I_n-C_n,\qquad
0\le C_n\le r_n+I_n.
$$

The stock can rise or fall while its nonnegativity remains a hard requirement. A hard constraint can also have a time-dependent bound. Fixed versus changing and hard versus penalized are separate distinctions.

Replacing a hard bound by an overrun penalty changes the assessment problem: configurations previously excluded can receive finite scores. That mathematical change must be distinguished from obtaining an additional physical supply.

<a name="section-37-2"></a>

## 37.2 A Budget and Its Coordinates

For nonnegative allocations $x_{i}$ with declared nonnegative unit costs $c_{i}$, a budget can take the form

$$
\sum_i c_i x_i\le R.
$$

The terms $c_{i}x_{i}$ must be expressed in the common budget unit. Several resource types can instead require several inequalities; satisfying one total need not satisfy every material, time, or channel limit.

An additive expression does not establish independent choices.

**[Definition 37.2.1](chapter-37.md#section-37-2).** For a nonempty feasible set $K\subseteq A\times B$, let $P_A$ and $P_B$ be its coordinate projections. Full combinatorial independence means

$$
K=P_A\times P_B.
$$

Every individually occurring value can then be combined with every occurring value of the other coordinate. One permitted increase at one state establishes much less. This question also differs from statistical independence under a probability law and from causal influence under an intervention model.

<a name="section-37-3"></a>

## 37.3 The Counterweight Resource Case

Concepts · [Constraint](appendix-i.md#term-constraint)

Return to EX06’s real quantities $a,b$ in common model units. Separate the budget-admissible states from the successful target states:

$$
\begin{aligned}
B_R&=\{(a,b):a\ge1,\ b\ge1,\ a+b\le R\},\\
F_R&=\{(a,b)\in B_R:a\le2b\}.
\end{aligned}
$$

**[Result 37.3.1](chapter-37.md#section-37-3) (G11).** Take $R\geq0$. The target set is nonempty exactly when $R\geq2$: every target needs at least two units, and $(1,1)$ is a witness whenever that bound is available.

The nominated start $(3,1)$ belongs to $B_{R}$ exactly when $R\geq4$, and it always fails the target ratio. Holding $a=3$ requires $b\geq3/2$, so such a target exists exactly when $R\geq9/2$.

| Resource condition | What follows                                             |
|--------------------|----------------------------------------------------------|
| $R\geq9/2$         | The target $(3,3/2)$ retains $a=3$.                      |
| $4\leq R<9/2$      | The start meets the budget, but no target retains $a=3$. |
| $2\leq R<4$        | Targets exist; the nominated start violates the budget.  |
| $R<2$              | No target exists.                                        |

At $R=5$, raising $b$ to 3/2 fits. At $R=4$, reducing $a$ to 2 while retaining $b=1$ fits. The latter changes only one contribution. Both-variable adjustment is not required by the stated target.

<a name="section-37-4"></a>

## 37.4 A Target Witness and an Admitted Path

Concepts · [Constraint](appendix-i.md#term-constraint)

Suppose the allowed controls include coordinate changes whose entire paths remain in $B_{R}$. For $0\leq s\leq1$, consider

$$
\gamma_+(s)=(3,1+s/2),
\qquad
\gamma_-(s)=(3-s,1).
$$

The addition path stays within $B_5$ and ends at $(3,3/2)$. The reduction path stays within $B_4$ and ends at $(2,1)$. Both restore the ratio at their endpoints.

Neither path starts in $F_{R}$, so these are repairs of an initially failing ratio. Requiring the target condition at every intermediate point, including the start, would exclude the stated repair problem.

If the repertoire permits only increases of $b$ at fixed $a=3$, no repair is available at $R=4$: the budget gives $b\leq1$ and the target requires $b\geq3/2$. Allowing the reduction path changes reachability while leaving $F_4$ unchanged.

For $2\leq R<4$, a budget-feasible path cannot begin at $(3,1)$, because that point is already outside $B_{R}$. One would need a different start, a transition model allowing initial budget violation, or a changed resource condition. Existence of some target supplies none of those automatically.

<a name="section-37-5"></a>

## 37.5 Slack and a Forced Tradeoff

At a budget-feasible state, define slack $s=R-(a+b)$. A proposed change remains within the same budget only if

$$
\Delta a+\Delta b\le s.
$$

At $(3,1)$ with $R=5$, slack is one. Increasing $b$ by one half is budget-feasible without reducing $a$. This is a particular available change, not global independence of the two quantities.

Indeed, $F_5$ contains $(3,3/2)$ and $(1,4)$. Its coordinate projections therefore contain $a=3$ and $b=4$, but their combination $(3,4)$ is excluded. The target field is coupled despite the slack at the nominated start.

At a saturated budget, $s=0$. A positive $\Delta b$ then requires $\Delta a\leq-\Delta b$. If full expenditure is retained as an equality, the changes must sum to zero. This is a precise forced tradeoff under the specified held-fixed conditions.

The original inequality permits expenditure to fall. The repair $(2,1)$ does that. Another $R=4$ repair, $(8/3,4/3)$, retains expenditure four and makes $a=2b$; both quantities change there. Its existence does not make that two-coordinate strategy necessary.

Tradeoffs therefore concern a feasible field, a starting state, and the conditions retained during the proposed change. A tight budget does not turn every successful repair into an exchange of one quantity for another.

<a name="section-37-6"></a>

## 37.6 Bottlenecks and External Limits

Chapter 36’s parallel assembly provides a different resource comparison. Its branch capacities are $\alpha,\beta$, its outlet capacity is $\gamma$, and an external supply bound is $\sigma$. The maximum throughput is

$$
Q_{\max}=\min(\alpha+\beta,\gamma,\sigma).
$$

With $\alpha=2$, $\beta=5$, $\gamma=3$, and $\sigma\geq3$, the outlet limits performance to three. Increasing $\alpha$ from two to four leaves that maximum unchanged. Increasing $\gamma$ to four raises the maximum to four only if $\sigma\geq4$.

If $\sigma=2$, both changes leave the maximum at two. The extra internal capacity is real within the comparison record, but it does not increase this output while the external supply remains limiting.

Resource improvement and performance improvement are thus different claims. Their connection depends on which bounds are active. Other criteria, such as reserve capacity, would need separate evaluation.

<a name="section-37-7"></a>

## 37.7 Which Boundary Is Being Changed?

A descriptive boundary selects what an account includes. A state constraint selects admitted configurations. An action guard selects where a proposed change is available. A resource limit can supply both a state constraint and a coupling between allocations; these roles need not be mutually exclusive.

Making an external parameter visible does not place it under the participants’ control. For example, enlarge the counterweight record to

$$
\widehat F
=\{(a,b,R):0\le R\le5,\ (a,b)\in F_R\}.
$$

Projecting away $R$ gives

$$
\pi_{a,b}[\widehat F]=F_5.
$$

Any witness uses a budget no greater than five; conversely, every point of $F_5$ has the witness $R=5$. But this projected set describes feasibility under some admitted budget. It does not establish feasibility at the actual fixed budget four.

In particular, $(3,3/2)$ appears in the projection but has no lift with $R=4$. Enlarging the description to include a supply source, or allowing several environmental values in an analysis, does not itself provide an action that changes the current supply.

<!-- FIGURE_INSERT_BEGIN 9 -->

<a name="figure-9"></a>

### Figure 9. The available repair depends on the boundary

<img src="../images/plate-9.svg" alt="Figure 9. The available repair depends on the boundary. The full reading and scope follow this plate.">

Retain the [Chapter 37](chapter-37.md) counterweight model. The *budget* defines admission; the *target ratio* defines success: $$ B_R=\{(a,b):a\ge1,\ b\ge1,\ a+b\le R\},\qquad F_R=\{(a,b)\in B_R:a\le2b\}. $$

**Reading the figure.** The dashed triangles are budget-feasible configurations; the shaded portions also satisfy the target ratio. Both arrows remain within their respective budgets. Neither starts inside the target, so the repair condition is achieved at the endpoint, not at every intermediate state.

**Scope.** Straight-line repairs are admitted under the stated coordinate-change repertoire. The panels use identical axes. A changed resource boundary alters available repairs without changing the target ratio.

\[Drawing: see [Figure 9](chapter-37.md#figure-9) in the PDF.\]

<!-- FIGURE_INSERT_END 9 -->

<a name="section-37-8"></a>

## 37.8 Constraints, Functions, and Dynamics

A coupling can be specified by a joint admissibility condition, a functional equation, or an evolution rule. These forms can overlap: $y=f(x)$ is also a constraint on pairs, and an update rule can itself be a function.

Their explanatory tasks remain distinguishable. The budget $a+b\leq R$ limits simultaneous assignments. A functional relation may determine one coordinate from another. A dynamic rule specifies how states change.

For a separate example, admit every state in $\mathbb{R}^{2}$ and declare

$$
F(x,y)=(x,y+x).
$$

The current-state carrier is a full product, so the coordinates are combinatorially independent there. Nevertheless, the next $y$-value depends on the current $x$-value under this update. Changing $x$ by $\delta$ while holding current $y$ fixed changes next $y$ by $\delta$.

Conversely, a static equality constraint can couple current coordinates without supplying any evolution law. Neither admissible-state geometry nor an additive score alone determines a mechanism, and an observed association would require its own probabilistic and evidential account.

<a name="section-37-9"></a>

## 37.9 Changing a Connection or Requirement

Holding other conditions fixed, increasing $R$ enlarges the counterweight target set:

$$
R\le R'\quad\Rightarrow\quad F_R\subseteq F_{R'}.
$$

Reallocating $a$ and $b$ within $F_4$ and replacing budget four by five are different operations. So is replacing the target ratio $a\leq2b$ by $a\leq3b$. The start $(3,1)$ meets that revised ratio at budget four, but the success criterion has changed.

Connection changes need not produce nested feasible fields. In [Chapter 36](chapter-36.md), the parallel record requires $t=u+v$, while the series record requires $u=v=t$. The parallel state $(0,3,3)$ fails the series equation; the series state $(2,2,2)$ fails the parallel equation. Neither complete state set contains the other.

The parallel arrangement has the larger maximum output under those capacities, but that ordering of maxima does not establish inclusion of all feasible states. A comparison must retain the selected property and the connection equations that produced it.

<a name="section-37-10"></a>

## 37.10 EX13: A Physical Connection Has Its Own Conditions

In the separate electrostatic case, let $a$ now denote a distance. Place $+q$ at $+a \mathbf e_{x}$ and $-q$ at $-a \mathbf e_{x}$, with $q,a>0$, in vacuum. Exclude source points, retain fixed external supports, assume no other electric-field sources, and choose potential zero at infinity.

Applying the point-charge superposition laws gives at the origin

$$
\varphi(0)=0,\qquad
\mathbf E(0)=-\frac{2k_e q}{a^2}\mathbf e_x,
\qquad k_e=\frac1{4\pi\varepsilon_0}.
$$

Changing $a$ while retaining the charge values changes the midpoint field. Doubling $a$ reduces its magnitude to one quarter. Zero total source charge and zero midpoint potential do not eliminate this spatial dependence.\[1,7\]

The charges attract with force magnitude

$$
\frac{k_e q^2}{4a^2}.
$$

Fixed separation therefore requires the retained supports or another declared balancing condition. Removing those conditions asks a different dynamical question; the two-charge pair alone is not an unforced equilibrium at that separation.\[1\]

These are applications of the stated physical laws to this configuration. They do not identify charge sign with a consumable budget or provide a universal resource model for every opposition.

<a name="section-37-11"></a>

## 37.11 From Constraints to Descriptive Levels

Resource and coupling claims become precise when they state what can vary, what is held fixed, which configurations are admitted, and which changes can be performed. A new allocation, a new supply, a new criterion, and a new connection can remove different obstructions.

Their effects must also be assessed at the chosen level of description. An unchanged throughput can conceal new reserve capacity; a shared output can conceal different allocations; an expanded projection can conceal dependence on an unavailable environmental value.
