[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 807](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=807) · [Previous](chapter-106.md) · [Next](chapter-108.md)

# CHAPTER 107 Time Horizons, Consequences, and Tradeoffs

A response can meet an immediate requirement while consuming the resources needed for its continuation. It can also impose an immediate cost that makes a later undertaking possible. Neither description settles the judgment until the horizon, affected participants, and requirements are stated.

The previous chapter examined the distribution of decisions and answerability. This chapter concerns their timing: when a benefit occurs, what accompanies it, and which later possibilities a response preserves or closes.

<a name="section-107-1"></a>

## 107.1 State What the Horizon Requires

A horizon specifies the period relevant to an evaluation. It needs an initial time, an endpoint or continuing condition, and a description of what is assessed within it.

Reaching a target by a deadline differs from reaching it at an exact time. Both differ from remaining within acceptable conditions throughout an interval. A total expenditure over the interval is another criterion, and retaining an opportunity afterward is another.

The horizon also needs participants. Who receives an immediate benefit? Who carries a burden during the transition? Who inherits a continuing obligation or an altered environment? A longer account that still omits the affected person has not corrected that omission by extending the calendar.

Short and long are relative descriptions. State the actual duration or relevant stages where possible. The justification for ending an evaluation at one stage should remain open when a significant later consequence could change the judgment.

<a name="section-107-2"></a>

## 107.2 Occurrence, Observation, and Recognition Have Different Times

A consequence can occur before it is observed or acknowledged. A prediction can also precede the event it concerns. These are different entries in the record.

As a constructed illustration, suppose an error enters a document on the first day and is discovered on the third. Discovery does not move the error’s introduction to the third day. Nor would an earlier warning that an error might occur establish that it had already occurred.

Record the action, the alleged effect, the evidence, and when each became available. If the cause remains uncertain, retain that uncertainty. The fact that one event followed another does not by itself establish the causal account.

Assessment at the time of choice uses what was known or could reasonably have been checked then. A later review can add information without treating it as already available, and can identify a missed opportunity for an earlier check.

<a name="section-107-3"></a>

## 107.3 Two Repair Plans with Different Arrival Times

Return to the counterweight target and start:

$$
G_R=\{(a,b):a\ge1,\ b\ge1,\ a\le2b,\ a+b\le R\},
\qquad (a_0,b_0)=(3,1).
$$

Let the amounts be revisable, and compare exactly two prescribed plans at $R=5$. Stipulate a rate of one resource unit per model time unit for the changing coordinate, with holding afterward and no disturbances or further holding costs:

$$
A(t)=\bigl(3,1+\min(t,1/2)\bigr),\qquad
B(t)=\bigl(3-\min(t,1),1\bigr),\qquad t\ge0.
$$

Plan $A$ raises $b$ until the target ratio is met. Plan $B$ reduces $a$ until it is met.

| Plan           | Final arrangement | First target arrival | Final resource total |
|----------------|-------------------|----------------------|----------------------|
| $A$: addition  | $(3,3/2)$         | $1/2$ time unit      | $9/2$                |
| $B$: reduction | $(2,1)$           | $1$ time unit        | $3$                  |

At a deadline of $3/4$, plan $A$ has arrived and is holding its target. Plan $B$ is at $(9/4,1)$, which still violates the ratio. At a deadline of $1$, both have arrived.

At $R=4$, plan $A$ violates the resource ceiling as soon as it makes a positive addition. Plan $B$ remains within that ceiling and reaches $(2,1)$ by reducing $a$ alone. Changing both coordinates is unnecessary.

The underlying target is globally empty for $R<2$, while $(1,1)$ witnesses nonemptiness for every $R\ge2$. That global fact does not determine the arrival time through these two plans. Other repertoires or rates could produce other times.

The start violates the target ratio, so these are repairs rather than claims that the full target holds throughout the transition. The lower bounds and resource ceiling are checked separately along the routes.

<!-- FIGURE_INSERT_BEGIN 78 -->

<a name="figure-78"></a>

### Figure 78. An earlier arrival need not leave a larger reserve

<img src="../images/plate-78.svg" alt="Figure 78. An earlier arrival need not leave a larger reserve. The full reading and scope follow this plate.">

At $R=5$, two stipulated repairs start from $(a,b)=(3,1)$. Plan $A$ adds to $b$; plan $B$ reduces $a$. They have different target-arrival times and different resource totals after arrival. $$ A(t)=(3,1+\min(t,\tfrac12)),\qquad B(t)=(3-\min(t,1),1),\qquad q(t)=a(t)-2b(t)\le0\text{ at target.} $$

**Reading the figure.** At $t=3/4$, plan $A$ is already holding in the target while $B$ still violates the ratio. At $t=1$, both qualify, but $B$ uses fewer resources; $A$ retains $a=3$. The diagram compares these two routes, not every possible repair.

**Scope.** Chapter 107.3–107.5. Assumes one unit of coordinate change per time unit, holding after arrival, $R=5$, and no disturbances or holding cost. The initial state violates the target ratio, so neither route satisfies the complete target throughout the transition.

\[Drawing: see [Figure 78](chapter-107.md#figure-78) in the PDF.\]

<!-- FIGURE_INSERT_END 78 -->

<a name="section-107-4"></a>

## 107.4 Compare What Arrival Leaves Available

Within this comparison, a shorter deadline can favor the faster plan. A later deadline admits the slower reduction, which uses fewer resources at its endpoint. Neither advantage establishes a universal preference.

At $R=5$, plan $A$’s final resource slack is $1/2$, while plan $B$’s is $2$. If retaining more of $a$ serves a further purpose, however, plan $A$ preserves $a=3$ and plan $B$ does not.

Suppose the subsequent repertoire permits $a$ only to decrease and $b$ only to increase. After plan $B$, returning to $a=3$ is unavailable through that repertoire. Its spare resource does not supply the missing operation. A broader repertoire could change the answer, but its permissions, costs, and timing would need to be included.

Opportunity cost therefore concerns alternatives actually foregone under the relevant conditions. It should not count every imagined future as though it were an available continuation. Nor should preserving every option become the sole purpose: commitment can close alternatives while accomplishing something worth doing.

<a name="section-107-5"></a>

## 107.5 Arrival Is Not Continued Fit

An endpoint test and an interval requirement have different logical forms:

$$
s(H)\in K
\qquad\text{versus}\qquad
s(t)\in K\ \text{for every }0\le t\le H.
$$

Under uncertainty, the second can require an admissible policy that preserves the condition for every declared disturbance history. Checking the last state alone does not establish that requirement.

A policy satisfying the longer interval also satisfies its shorter prefix when the conditions and permitted policy prefixes remain unchanged. A longer maintenance horizon therefore adds obligations; it should not automatically be treated as more permissive.

Reachability has a different question. Allowing arrival at any time no later than a deadline enlarges the time window. Arrival at an exact later time, however, may require the ability to wait or remain in the target. That additional ability should not be assumed.

Plans $A$ and $B$ included holding after arrival by stipulation. Their later membership follows under that undisturbed construction. An interpreted practical activity would need its actual maintenance requirements.

<a name="section-107-6"></a>

## 107.6 Observation Gaps Can Consume a Guarantee

The ideal support case makes time and information explicit. Retain the fixed-height planar model and coordinate $\xi=x+\dot x/\omega_0$, with positive $\omega_0$. Write the preserved half-width as $r$ here, distinguishing it from the preceding resource ceiling:

$$
\dot\xi=\omega_0(\xi-p)+d,\qquad
|p|\le b,\quad |d|\le D,\quad
0\le D<\omega_0b,\qquad
r=b-\frac{D}{\omega_0}>0.
$$

With continuous exact state information and the declared instantaneous actuation, $p=(b/r)\xi$ preserves $K=[-r,r]$. This is invariance, not a claim that every trajectory approaches the center.

Now suppose the initial enclosure is $\xi(0)\in[\hat\xi-\varepsilon,\hat\xi+\varepsilon]$. Hold $p=\hat\xi$ until a new exact observation at $\tau$. The possible interval remains centered at $\hat\xi$, with half-width

$$
w(t)=\varepsilon e^{\omega_0t}
+\frac{D}{\omega_0}\bigl(e^{\omega_0t}-1\bigr),\qquad
|\hat\xi|+w(\tau)\le r.
$$

The inequality certifies retention of $K$ through the hold and handover, provided continuous exact observation and the preserving feedback then become available immediately. Because $w$ is nondecreasing, the endpoint bound also controls the preceding interval under this particular holding policy.

The observation gap $\tau$ is not the whole evaluation horizon $H$. It is one interval within a plan whose continuation has its own conditions.

<a name="section-107-7"></a>

## 107.7 Reducing Uncertainty Can Change the Time Comparison

Use the stipulated values $\omega_0=1\ \mathrm{s}^{-1}$, $b=1\ \mathrm{m}$, $D=0.2\ \mathrm{m/s}$, and $\hat\xi=0.4\ \mathrm{m}$. Then $r=0.8\ \mathrm{m}$. Compare two valid initial error radii with all other assumptions unchanged.

For $T=\tau/(1\ \mathrm{s})$, the bound in meter units is $0.2+0.3e^T\le0.8$ when $\varepsilon=0.1\ \mathrm{m}$, and $0.2+0.25e^T\le0.8$ when $\varepsilon=0.05\ \mathrm{m}$.

| Initial radius $\varepsilon$ | Largest gap under this contract                  | $|\hat\xi|+w(0.8\ \mathrm{s})$    | Certificate at $0.8\ \mathrm{s}$ |
|------------------------------|--------------------------------------------------|-----------------------------------|----------------------------------|
| $0.1\ \mathrm{m}$            | $\log 2\ \mathrm{s}\approx0.693\ \mathrm{s}$     | Approximately $0.868\ \mathrm{m}$ | Fails                            |
| $0.05\ \mathrm{m}$           | $\log(12/5)\ \mathrm{s}\approx0.875\ \mathrm{s}$ | Approximately $0.756\ \mathrm{m}$ | Holds                            |

Thus a tighter initial enclosure changes which holding interval has the specified guarantee. Failure of the first certificate does not establish that every other policy fails or provide a general human reaction-time law.

No method or resource cost for obtaining the smaller radius has been supplied. If obtaining it takes additional time, equipment, or effort, those belong in the full plan. An improvement in one entry of the model is not automatically a free improvement in the undertaking.

Expected success, success under every declared scenario, and observed success remain distinct. The bounded-disturbance certificate is not a probability estimate.

<a name="section-107-8"></a>

## 107.8 Identify the Actual Tradeoff

A tradeoff arises when an improvement on one criterion accompanies a worsening on another within the comparison being made. The criteria, alternatives, and direction of improvement need to be explicit.

For the counterweight plans, earlier arrival and lower final resource use favor different routes. If retaining $a=3$ also matters, that adds another criterion. Neither route is better on every listed measure.

That finding concerns these two routes. It does not prove that every possible route must impose the same exchange. A different method could improve several criteria, but its existence and availability need demonstration.

Similarly, an uncertainty reduction might lengthen the admissible observation gap while requiring resources needed elsewhere. Its adequacy depends on the actual exchange, not merely the favorable number in the certificate.

A tradeoff is also different from violating an admission condition. If a proposed method lacks the required authorization or imposes an unacceptable harm under the adopted commitments, a larger benefit elsewhere does not automatically convert it into an admissible option.

<a name="section-107-9"></a>

## 107.9 Keep Weighting and Aggregation Visible

A single score can summarize a declared comparison, but it should not conceal how the score was made. Which criteria are combined? What units or scales are used? Whose costs are included, and which weights express the adopted priorities?

Weighting later consequences less heavily changes an evaluation. It does not show that those consequences are less real. Extending the horizon while choosing weights that nearly erase its later stages may add little to the practical assessment.

Conversely, a distant proposed benefit does not automatically outweigh an immediate burden. Its likelihood, grounds, distribution, and the means of reaching it need examination. An enlarged horizon can include speculative benefits as possibilities without reporting them as accomplished outcomes.

When no justified common scale is available, retain several criteria and identify the remaining disagreement. An unresolved comparison can be more informative than a decisive number whose assumptions have disappeared.

<a name="section-107-10"></a>

## 107.10 Follow Cumulative Burdens and Affected Participants

An evaluation should distinguish a temporary allocation, a consumed resource, a recurring cost, and a capacity that can be replenished. Each has a different continuation.

Reducing a revisable plan does not refund effort already spent. Repeating a task does not renew its resource allowance unless replenishment is included. A series of apparently small additions can therefore require an account of their combined burden rather than separate approval as though each began from the original unused capacity.

The person benefiting now may also differ from the person paying later. A shared undertaking can transfer unfinished work, maintenance, or diminished options to someone outside the first decision. Include those effects where they could change the judgment, or state what remains unresolved.

Changing participants across time introduces questions of representation and authority. A present agreement among some participants does not establish that every later burden has been justified to everyone affected.

The inquiry need not pretend to predict every distant event. It should distinguish a supported consequence, a conditional forecast, a significant uncertainty, and a mere imagined possibility.

<a name="section-107-11"></a>

## 107.11 Plan for Reassessment

A response under uncertainty can include conditions for obtaining information and revising the next action. This is a policy within the undertaking, not a promise that all future problems will be solved.

Specify what can be observed, when a review is possible, who can authorize a change, and which resources must remain available for it. A plan that spends the reserve needed for its own correction should disclose that dependence.

The support certificate makes the issue precise: continued exact observation and immediate feedback after the gap are part of the handover contract. Writing the inequality does not supply that continuation.

A promised review requires someone’s time and access. A proposed renegotiation requires participants who can actually reconsider the terms. Learning from an outcome can improve the next response without undoing every cost already incurred.

When the horizon or requirements change, record the revision. A revised estimate can correct the account; a revised purpose can change the undertaking. Neither should silently rewrite what the earlier response was meant to accomplish.

<a name="section-107-12"></a>

## 107.12 A Record Across Horizons

For a proposed response, state the period, participants, requirements, and whether the test concerns arrival, an endpoint, continued fit, cumulative burden, or later opportunities.

Trace the transition as well as the intended result. Record when consequences occur, when evidence becomes available, and which assumptions support forecasts. Include resource use, replenishment, uncertainty, the feasibility of observation and correction, and the alternatives actually foregone.

Then describe the tradeoff in its original criteria before using any aggregate. Identify who benefits, who bears the cost, and which conditions cannot simply be exchanged for a higher score. Retain the grounds for the chosen horizon and the conditions for reassessment.

This makes time part of the structure of fitting response. A present achievement can be assessed together with its duration, consequences, and continuation, without pretending that one horizon answers every question.\[107\]

[Chapter 108](chapter-108.md) turns to conflict, dissent, and residual loss. Even after the horizons and costs are made explicit, requirements can remain incompatible and participants can continue to disagree. The next inquiry gives those limits a place in the account.

SOURCE NOTE

\[107\] The EX06 counterweight target and EX09 ideal-support model are stipulated. Rate-specified repairs, deadlines, and comparisons are conditional developments. No quantities or observation assumptions are measurements of human reaction times, and no universal resource tradeoff is inferred.
