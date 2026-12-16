[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 937](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=937) · [Previous](chapter-123.md) · [Next](chapter-125.md)

# CHAPTER 124 Following Change and Comparing Responses

A tested map identifies relations and constraints at the level its question requires. To follow change, the inquiry must also specify how states succeed one another, which actions are available, and what information can guide their selection.

A response can reach a fitting endpoint while violating a condition along the way. It can be available under one resource budget and excluded under another. It can preserve a region without restoring a preferred point. These differences become visible when the inquiry retains the trajectory and its conditions of continuation.

The task is to compare what the proposed responses actually establish: existence, access, informed selection, maintenance, and cost. The constructions developed earlier in the book give each of these claims a concrete test.

<a name="section-124-1"></a>

## 124.1 Add a Rule of Change to the Map

A discrete model may use

$$
z_{n+1}=F(z_n,u_n,w_n),
$$

where $z$ is the retained state, $u$ an admitted action, and $w$ a disturbance or other specified external input. The model must say which actions and disturbances are allowed, how time is indexed, and which conditions a trajectory must satisfy.

A state may need position and velocity, an available-resource ledger, a permission, or retained history. Its adequacy depends on the transition and task. An omitted variable matters when compatible cases require different predictions or actions.

An intervention also needs a declared meaning. Selecting another input changes one trajectory under the same rule. Changing an action repertoire changes available transitions. Replacing a target changes what counts as success. These are different modifications, even when they all produce a more favorable assessment.

For a contextual change, record which conditions have changed and how they affect the relations or admissible actions. A sequence of maps can describe successive configurations without yet explaining the process connecting them.

<a name="section-124-2"></a>

## 124.2 Follow the Feature the Question Concerns

EX05 supplies an exact coarse description whose limits are especially instructive. For $a>0$, let

$$
e_{n+1}=-ae_n,\qquad
e_n=(-a)^n e_0,\qquad
h(e)=\operatorname{sign}(e).
$$

For every nonzero initial value, the sign alternates. Yet the magnitude depends on $a$. Starting from $e_{0}=1$ gives:

| $a$ | $e_{1}$ | $e_{2}$ | Magnitude through continued updates |
|-----|---------|---------|-------------------------------------|
| 1/2 | −1/2    | 1/4     | Decays to zero                      |
| 1   | −1      | 1       | Remains one                         |
| 2   | −2      | 4       | Grows without bound                 |

The sign report correctly follows its own two-label alternation. It does not distinguish these three magnitude regimes. A repeated report therefore cannot establish that the full state has returned, that an error has diminished, or that a condition has recovered.

Choose the observable and success criterion before assessing the trajectory. If the task is to reduce magnitude, sign alternation is insufficient. If the task concerns sign alone, the same report can be exactly adequate.

A temporal hypothesis can also require an ordered profile rather than one aggregate. Retaining the feature that changes is part of designing the test.

<a name="section-124-3"></a>

## 124.3 Check That a Displayed Path Has a Common Realization

A second, separate EX05 construction shows another danger. Let the fine states be $a,b,c,d$, with updates $a\to b$, $b\to b$, $c\to d$, and $d\to d$. Let their reports be $0,1,1,2$, respectively.

An edge between reports can be recorded whenever some fine transition witnesses it. This gives $0\to1$ through $a\to b$ and $1\to2$ through $c\to d$. The displayed path $0\to1\to2$ nevertheless has no fine realization from report zero. Its only fine start is $a$, whose trajectory begins $a,b,b$.

The two edges use incompatible intermediate witnesses. Reaching $b$ does not make $c$ available merely because both have report one.

This is not a failure of the exact coarse sign model in the preceding section. In the four-state construction, equal reports can have different next reports, so the deterministic coarse-closure condition fails.

When a proposed response follows a map path, check the common intermediate state, event order, resource conditions, and action permissions. Separate witnesses for individual steps do not establish one executable sequence.

<!-- FIGURE_INSERT_BEGIN 95 -->

<a name="figure-95"></a>

### Figure 95. Two reported steps need not form one real path

<img src="../images/plate-95.svg" alt="Figure 95. Two reported steps need not form one real path. The full reading and scope follow this plate.">

If edges in a coarse graph are witnessed by different fine-state transitions, their concatenation need not describe any possible fine trajectory. Consecutive steps must agree on the intervening state. $$ \begin{gathered} f(a)=b,\quad f(b)=b,\quad f(c)=d,\quad f(d)=d,\\ h(a)=0,\quad h(b)=h(c)=1,\quad h(d)=2. \end{gathered} $$

**Reading the figure.** The edge $0\to1$ is realized by $a\to b$; the edge $1\to2$ by $c\to d$. But $b\ne c$ despite $h(b)=h(c)=1$. Starting at $a$, the actual report sequence is $0,1,1,\ldots$, never $0,1,2$.

**Scope.** [Chapter 124.3](chapter-124.md#section-124-3), separate constructed EX05 fine-state system. The dashed connector denotes equal reports, *not* an admissible transition. A valid coarse sequence requires compatible fine witnesses or stronger closure conditions.

\[Drawing: see [Figure 95](chapter-124.md#figure-95) in the PDF.\]

<!-- FIGURE_INSERT_END 95 -->

<a name="section-124-4"></a>

## 124.4 Separate an Existing Target from an Available Repair

EX06 uses real quantities $a,b$ with $a\geq1$, $b\geq1$, and resource ceiling $a+b\leq B$. The target additionally requires $a\leq2b$. The nominated start is $(3,1)$.

A target exists exactly when $B\geq2$, because $(1,1)$ is then available and every target needs at least two units. The nominated start meets the budget only when $B\geq4$. Target existence at $B=3$ therefore supplies no budget-admissible path starting at $(3,1)$.

For $B\geq4$, examine the permitted repairs. Two candidate paths, parameterized by $0\leq \theta\leq1$, are

$$
\gamma_+(\theta)=(3,1+\theta/2),\qquad
\gamma_-(\theta)=(3-\theta,1).
$$

The addition path ends at $(3,3/2)$ and needs a ceiling of at least 9/2. The reduction path ends at $(2,1)$ and stays within a ceiling of four. Both keep the lower bounds throughout.

At $B=4$, addition alone at fixed $a=3$ cannot repair the ratio: the budget requires $b\leq1$ while the target requires $b\geq3/2$. If reducing $a$ is allowed, the second path provides a repair. Changing both quantities is unnecessary for feasibility.

The paths begin outside the target and enter it at their endpoints. Requiring the target ratio at the initial instant would exclude this repair question. The budget and lower bounds, however, remain path constraints.

The parameter $\theta$ does not supply a duration. A claim about speed or deadline would need rates or an explicit timing rule.

<a name="section-124-5"></a>

## 124.5 Compare Costs Within the Declared Repertoire

Feasibility does not choose the preferred repair. Retain Chapter 60’s repertoire: withdraw $r$ from $a$ and add $s$ to $b$, producing endpoint $(3-r,1+s)$, with $0\leq r\leq2$ and $s\geq0$. Withdrawal can occur first, followed by addition; there are no rate limits in this example.

The endpoint constraints and assigned cost are

$$
r+2s\ge1,\qquad
4-r+s\le B,\qquad
C=\alpha r+\beta s,\quad \alpha,\beta>0.
$$

The coefficients are penalties per model amount in compatible units. They are additional comparison data, not consequences of the ratio requirement.

For $B\geq4$, a cost-minimizing repair lies on $r+2s=1$. Otherwise both changes can be scaled down until equality, lowering cost. The resulting endpoint lies between the budget-admissible start and the previous endpoint, so the budget remains satisfied. On the equality boundary,

$$
r=1-2s,\qquad
0\le s\le\min\left(\frac12,\frac{B-3}{3}\right),\qquad
C=\alpha+(\beta-2\alpha)s.
$$

The sign of $\beta-2\alpha$ selects the appropriate endpoint of this interval; equality makes all its points equally costly.

| $B$ | $(\alpha,\beta)$ | Minimizing $(r,s)$ | Endpoint    | Minimum cost |
|-----|------------------|--------------------|-------------|--------------|
| 5   | $(1,1)$          | $(0,1/2)$          | $(3,3/2)$   | 1/2          |
| 5   | $(1,3)$          | $(1,0)$            | $(2,1)$     | 1            |
| 4   | $(1,1)$          | $(1/3,1/3)$        | $(8/3,4/3)$ | 2/3          |

At the four-unit ceiling, reducing $a$ alone is feasible, while the mixed repair is cheaper under the displayed equal penalties. “Both must change” is false as a feasibility claim and true of the unique minimizer under this particular repertoire and cost.

Changing the penalties, permitted actions, timing constraints, or purpose can change the ranking. An unexplained preference should not be attributed to the constraint itself.

<a name="section-124-6"></a>

## 124.6 Ask What the Selecting Policy Can Know

An action is a selected input. A policy is a rule selecting inputs from available observations, time, and retained information. A state-specific action can exist without being selectable from the report the policy actually receives.

EX09’s ideal support model uses the coordinate $\xi=x+v/\omega_{0}$. Exact position $x$ alone does not determine $\xi$ when velocity $v$ is unknown. Two states with the same position can therefore require different values under a specified $\xi$-based feedback.

That observation does not prove that every position-based policy must fail. It shows that the particular exact-state rule has not been implemented by observing position. A proposed alternative requires its own analysis.

Retain the order of the guarantee. A separate successful action for each fully known state does not establish one policy that succeeds from an ambiguous report. Under continuing disturbances, a guarantee also needs to say which disturbance histories one policy must handle.

Information and action availability belong in the same account. Learning which response is needed helps only if that response remains available when the information arrives.

<a name="section-124-7"></a>

## 124.7 Distinguish Maintenance from Recovery

In EX09’s fixed-height idealization, $\omega_{0}=\sqrt{G/h}>0$. The support input satisfies $|p|\leq b$, and the admitted disturbance has $|d(t)|\leq D$. The scalar dynamics and preserved interval are

$$
\dot\xi=\omega_0(\xi-p)+d,\qquad
0\le D<\omega_0b,\qquad
R=b-\frac{D}{\omega_0}>0,\qquad K=[-R,R].
$$

[Chapter 58](chapter-58.md) supplied a globally clipped feedback whose value inside $K$ is $p=(b/R)\xi$. It preserves $K$ for every initial state in $K$ and every admitted disturbance history, under the stated model and continued exact-state feedback.

That conclusion is interval maintenance. It is not convergence to zero. For $D>0$, $\xi=R$ together with the admitted constant disturbance $d=D$ remains at the positive boundary under this policy. A successful preservation claim can coexist with failure of a stronger centering requirement.

If the task changes to convergence, recovery to rest, or maintenance under a different disturbance class, examine the new conditions explicitly. The existing certificate retains its valid scope.

The formula for $R$ also retains its strict regime. At $D\geq \omega_{0}b$, it supplies no positive preserved interval and no robust-singleton guarantee. The boundary case requires a separate argument.

<a name="section-124-8"></a>

## 124.8 Include the Age of the Information

A current uncertainty bound does not remain current automatically. [Chapter 59](chapter-59.md) specified a particular observation-gap policy. At time zero, the report $\hat{\xi}$ has enclosure $|\xi(0)-\hat{\xi}|\leq\varepsilon$, with $\varepsilon\geq0$. Assume $|\hat{\xi}|\leq b$ and hold the already applied input at $p=\hat{\xi}$ until a new exact observation at time $\tau$.

During this hold, the possible interval remains centered at $\hat{\xi}$ with half-width

$$
w(t)=\varepsilon e^{\omega_0t}
+\frac{D}{\omega_0}\bigl(e^{\omega_0t}-1\bigr).
$$

The condition $|\hat{\xi}|+w(\tau)\leq R$ keeps every candidate state in $K$ through the gap. It supports continued preservation after $\tau$ when the stipulated continuous exact observation and exact-state feedback become available immediately.

For a concrete calculation in declared compatible units, set $\omega_{0}=1$, $b=1$, $D=1/4$, $\hat{\xi}=0$, and $\varepsilon=1/4$. Then $R=3/4$ and $w(t)=(1/2)e^{t}-1/4$. The condition holds exactly when $\tau\leq\log2$.

This is a time budget for the specified hold-and-handover contract. Beyond it, some admitted initial-state/disturbance choices fall outside $K$ at handover. It does not follow that every realized trajectory fails or that every other policy has the same limit.

One new exact measurement also does not supply indefinite continuous observation. If it starts another hold, uncertainty evolves under that new policy. The information schedule is part of the response being assessed.

<a name="section-124-9"></a>

## 124.9 Compare Responses Against Separate Requirements

A response record can now distinguish five claims:

| Requirement | What must be established                                                                          |
|-------------|---------------------------------------------------------------------------------------------------|
| Existence   | A target or successful trajectory satisfies the stated mathematical conditions                    |
| Access      | The relevant participant or controller has the required actions, resources, permissions, and path |
| Information | An available policy can select its actions from the reports it receives                           |
| Maintenance | The required condition continues over the stated horizon and disturbance class                    |
| Cost        | The declared objective ranks the admitted responses under comparable assumptions                  |

The cases show why these entries need separate answers. EX06 has targets below the budget needed by the nominated start. Its feasible repairs receive different rankings under different penalties. EX09’s preserved interval needs an observation-and-action policy; its continuation guarantee is stronger than a snapshot and weaker than convergence to a preferred point.

For a practical comparison, also retain whose purposes the criteria serve and which burdens each response places on affected people. A lower modeled cost supports a preference only to the extent that the cost and hard requirements represent what matters in that decision.

When criteria conflict, record the tradeoff. When a response fails, identify the failed requirement closely enough to guide the next revision.

<a name="section-124-10"></a>

## 124.10 Return to the Representation When the Task Changes

A failure can reveal that the map omitted magnitude, intermediate identity, resource reserve, velocity, report age, or a condition on action availability. Add the distinction that the failed inference requires, and recheck the conclusions depending on it.

Other failures require a change to the action repertoire, objective, target, or disturbance assumptions. State that change and justify it. A more favorable result under revised conditions answers the revised question.

The inquiry can then retain the trajectory, selected policy, decisive constraints, comparison criteria, grounds, and remaining uncertainty. This connects the tested map with a response that another reader can reconstruct and assess.\[124\]

[Chapter 125](chapter-125.md), A Worked Physical Analysis, applies the method to the specified electrostatic configuration. It will keep the classification, geometry, field calculation, boundary assumptions, and relevant transformations together, identifying where a static analysis answers the question and where added dynamics would be needed.

SOURCE NOTE

\[124\] EX05’s exact sign dynamics and separate stitched-path failure return to Chapters 20 and 38 and the subsequent dynamical treatments. EX06’s budget-admissible repairs return to [Chapter 37](chapter-37.md); the linear-cost minimization is the declared construction of [Chapter 60](chapter-60.md). EX09’s disturbance-preservation and observation-gap contracts return to Chapters 58 and 59. The numerical logarithmic time budget is a direct calculation under that existing scalar contract, not a general reaction-time or delay law. This chapter introduces no new empirical study, physical controller implementation, or universal preference among responses.
