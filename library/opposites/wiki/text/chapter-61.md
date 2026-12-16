[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 430](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=430) · [Previous](chapter-60.md) · [Next](part-vii.md)

# CHAPTER 61 Maintaining Freedom to Respond

Maintaining a condition can matter because of what remains possible afterward. A response may preserve a useful reserve, commit an expiring resource, or enable an action that was previously unavailable at the present stage.

“Keeping options open” therefore needs a declared meaning. This chapter gathers the preceding distinctions among viability, recovery, information, and cost, using freedom to respond for a specified capacity within a model. Which capacities deserve preservation remains a further question.

<a name="section-61-1"></a>

## 61.1 An Option Needs a Route

Distinguish an action named in a repertoire, an action admitted now, and a goal reachable through an admitted continuation. Unlocking a door can make Enter immediately available even though entering was already reachable by the two-action route Unlock, Enter.

**[Definition 61.1.1](chapter-61.md#section-61-1).** For a precise nominal construction, take a deterministic discrete model with state carrier $X$, admitted actions $U_{t}(z)$, update $F_{t}$, and path constraint $K\subseteq X$. Initially suppose all actions along the proposed route are selectable by the controller. Fix goal labels $\Gamma$, target sets $G_{g}\subseteq X$, and an absolute deadline $N$. For $t\leq N$, define

$$
\begin{aligned}
\mathcal O_N(t,z)=\{g\in\Gamma:\;&\text{an admitted path from }(t,z)\\
&\text{stays in }K\text{ and reaches }G_g\\
&\text{at some }s\in\{t,\ldots,N\}\}.
\end{aligned}
$$

A zero-step success counts when $z$ is already in the target and $K$. Other tasks, such as asymptotic settling or reaching and remaining, need their own continuation criteria.

Naming a target does not furnish a route. An admitted reached state belongs to the model’s carrier and supplies a target witness. Accessibility does not provide an outcome absent from that carrier.

<a name="section-61-2"></a>

## 61.2 Comparing Before and After

The same labels, target meanings, constraints, and deadline must govern a comparison. Suppose $t<N$ and an admitted first action takes $z$ to $z'=F_{t}(z,u)\in K$. Then

$$
\mathcal O_N(t+1,z')\subseteq\mathcal O_N(t,z).
$$

Every successful continuation after that first action was already a possible continuation beforehand: prefix it with $u$. This simple inclusion identifies what an actual commitment can remove from the larger menu of possible routes.

It also clarifies enablement. A new immediate action can appear after $u$ without creating a previously unreachable goal in this complete, fixed model. Its enabling route was included in the earlier profile.

Preserving every goal in this profile means equality across the step. A strict subset records loss; different successor profiles can be incomparable. Neither a raw action count nor one scalar reserve automatically represents these relationships.

Resetting the horizon to a fresh duration after each action changes the comparison. So can adding resources, revising targets, or changing the information conditions. Such revisions may be appropriate, but they must remain visible.

<a name="section-61-3"></a>

## 61.3 Waiting Can Close Options

Consider states $s$, $g$, and $e$, all within $K$. At $s$, Wait returns to $s$, Complete reaches $g$, and Exit reaches $e$. At $g$ and $e$, an admitted wait keeps the state there. Let the goals be $\mathrm{Work}=\{g\}$ and $\mathrm{Departure}=\{e\}$.

With one update remaining before $N$, both goals are reachable from $s$. The consequences of the current choice are:

| Action at time $N-1$ | State at $N$ | Goals met by a continuation starting there by $N$ |
|----------------------|--------------|---------------------------------------------------|
| Wait                 | $s$          | None                                              |
| Complete             | $g$          | Work                                              |
| Exit                 | $e$          | Departure                                         |

Waiting preserves the visible state and its physical action menu, yet consumes the remaining deadline. Completing and exiting each retain one goal while closing the other.

If two updates remain, a single wait still leaves time for either route. The value of waiting depends on the horizon, rather than on an intrinsic classification as cautious or uncommitted.

A completed task may no longer need preservation as a future option. If its completion must remain recognized after leaving its target state, record that achievement in the continuing state description.

<!-- FIGURE_INSERT_BEGIN 29 -->

<a name="figure-29"></a>

### Figure 29. Waiting can preserve the state while closing its options

<img src="../images/plate-29.svg" alt="Figure 29. Waiting can preserve the state while closing its options. The full reading and scope follow this plate.">

With a fixed deadline, unchanged visible state need not mean unchanged possibilities. A single remaining update permits either of two goals, but spending it on waiting leaves neither goal attained. $$ \mathcal O_N(N-1,s)=\{\mathrm{Work},\mathrm{Departure}\},\qquad \mathcal O_N(N,s)=\varnothing\quad\text{after Wait}. $$

**Reading the figure.** From $s$ with one update left, completing reaches $g$ and exiting reaches $e$. Waiting returns to the same visible $s$, but at $N$ no update remains for either goal. The endpoint boxes show goal sets, not new states.

**Scope.** Chapter 61.1–61.3’s deterministic three-state example: $s,g,e$ lie in the admitted path region; $g$ and $e$ satisfy Work and Departure respectively, and waiting at the endpoint does not count as either goal. A different deadline or available repertoire changes the conclusion.

\[Drawing: see [Figure 29](chapter-61.md#figure-29) in the PDF.\]

<!-- FIGURE_INSERT_END 29 -->

<a name="section-61-4"></a>

## 61.4 Viability Does Not Choose the Purpose

Every state in the small model above is viable indefinitely because its wait continuation is explicitly admitted. That fact does not guarantee achievement of either deadline goal.

An indefinitely viable system can lack the route needed for a particular purpose. A response that closes other goals can also achieve the purpose now. Thus preserving all options is not automatically better than committing to one.

Counting actions introduces another problem. Giving the same wait transition a hundred different names increases the action-label count without adding a reachable outcome. Even counting distinct reachable targets depends on which targets the catalog distinguishes.

The option profile is useful because its interpretation is explicit. It measures accessibility of those listed goals under those conditions. It does not provide a complete numerical definition of freedom, agency, or a worthwhile life.

<a name="section-61-5"></a>

## 61.5 Reserve in the Support Model

In nominal EX09 with instantaneous bounded pressure control, every state satisfying $|\xi|\leq b$ has a capture continuation. Yet those states do not all retain the same recovery possibilities.

At $\xi=b$, [Chapter 56](chapter-56.md) showed that boundedness forces pressure $b$ almost everywhere. The system can settle at that support edge, but cannot return to central rest under the same nominal controls. Strictly interior states admit the previously constructed central-return policy. Here the task is asymptotic nominal recovery, rather than finite deadline arrival.

Under the declared bounded disturbances, [Chapter 58](chapter-58.md) instead preserves $K=[-R,R]$, with $R=b-D/\omega_{0}>0$. Its known-state margin is $m=R-|\xi|$. Every member has the stated preserving feedback, while their margins differ.

Remaining in $K$ preserves that guarantee. It does not preserve every possible trajectory, target, extra perturbation tolerance, or observation gap. The margin has length units and refers to a particular boundary; it is not a count of all future responses.

When pressure rate is limited, the current pressure must also be retained, as [Chapter 60](chapter-60.md) demonstrated. An option claim based on $\xi$ alone can then omit a decisive condition.

<a name="section-61-6"></a>

## 61.6 Commitment and Resource Repair

Return to EX06 at resource ceiling $B=4$ and allocation $(3,1)$. With $a,b\geq1$ and $a+b\leq4$, waiting is feasible, but adding to $b$ alone cannot reach $a\leq2b$. Permitting withdrawal from $a$ supplies the repair to $(2,1)$.

Now make the repertoire explicit: $a$ can only decrease, $b$ can only increase, and waits are allowed. At $(3,1)$, no positive addition to $b$ fits the budget. After withdrawing one unit from $a$, positive additions become immediately available.

The withdrawal also closes a return to the original $a=3$ within this repertoire. It enables an immediate action while removing another future configuration. The full route through withdrawal and addition was already a reachable possibility from the original start when that repertoire was declared. Once timing is added, its enabling step must count toward the deadline too.

This is a concrete commitment tradeoff. Reversing it would require an admitted way to increase $a$, with its own resource and timing conditions. The model does not supply that action merely because the original allocation can still be described.

The cost-optimal mixed repair in [Chapter 60](chapter-60.md) answers another question: which permitted repair minimizes the stated cost. It does not show that this repair preserves every future option.

<a name="section-61-7"></a>

## 61.7 Information for a Contingent Response

Suppose a hidden state is either $L$ or $R$. A matching action succeeds; a mismatching action enters an absorbing failure state. The controller initially cannot distinguish the two cases.

Each hidden state has a successful action, but no single blind action guarantees success in both. A possible successful path therefore differs from an assured response.

Add an exact observation action that consumes one update and reveals the hidden state. The matching action consumes another update. With two updates before the deadline, one causal policy observes and then selects the revealed match. With only one update, observing leaves no time to act, while either blind action fails in one admitted case.

The observation did not add a new physical matching action. It enabled reliable conditional selection. If the two-update observation plan was already admitted, that guaranteed plan was available from the initial information state; its future branch was part of the policy.

The earlier nominal prefix inclusion should not be transferred unchanged to goal guarantees conditioned on a newly received report. Such a guarantee can concern a smaller set of candidate states than the earlier guarantee. Actual-state reachability and assurance under incomplete information retain different quantifiers.

<a name="section-61-8"></a>

## 61.8 The Time Used to Learn

During information acquisition, a physical system follows its applied input. Better eventual knowledge does not hold the state still.

For Chapter 59’s specified hold $p=\hat{\xi}$, an initial error radius $\varepsilon$ develops into half-width $w(t)$. Its robust handover test remains

$$
|\hat\xi|+w(\tau)\le R.
$$

The next controller and its continued observation requirements are part of that certificate. A later exact reading can reveal a favorable realized state, but it cannot retrospectively restore the advance guarantee once some admitted histories have left $K$.

Consequently, the option to obtain information must include the route through the waiting interval, its resource use, and the action available when the information arrives. “Wait until certain” is incomplete when certainty has a cost or an arrival time beyond the relevant deadline.

<a name="section-61-9"></a>

## 61.9 Reversibility and Control Across Participants

Reversibility concerns an admitted return, not merely a visually restored configuration. A spent stock, elapsed deadline, altered record, or binding constraint on later actions can remain relevant after visible coordinates return to earlier values.

The required restoration depends on the purpose. Returning position alone, restoring an actuator state, replenishing a resource, and recovering an earlier information condition are different tasks.

Control must also be assigned to the right participant. An action that opens a route for another person need not determine that person’s response. A possible cooperative sequence is not automatically a guarantee available to the first actor.

Preserving access, selecting an action, and assuring an outcome retain different roles. The description should also retain people affected by the result who have no decision assigned in the current protocol.

<a name="section-61-10"></a>

## 61.10 Which Options Matter?

An option can exist without being desirable. Preserving a harmful possibility, prolonging an avoidable conflict, or retaining an option only by imposing costs on others requires a justification beyond the fact of availability.

Nor does a narrowed menu always indicate a worse situation. Completing a task can make its alternative routes unnecessary. A chosen commitment can exchange a broad but unproductive field for a valuable achieved condition.

Evaluation therefore asks which purposes matter, whose options are counted, what losses are acceptable, and which commitments deserve protection. A viable path, a larger reachable set, or a smaller cost under one formula does not settle all these questions.

The dynamic models help by identifying what the choice changes. They can expose a deadline, an unavailable inverse, a hidden dependence on cooperation, or a resource needed for later recovery. Deciding which of those possibilities ought to be maintained requires the corresponding reasons.

<a name="section-61-11"></a>

## 61.11 From Dynamics to Further Formal Laboratories

Part VI has followed states through trajectories, feedback, oscillation, support, disturbance, observation, and constrained response. Its balance can involve continuing motion, and its successful response can depend on information and resources available through time.

Maintaining freedom to respond brings these studies together around a purpose: preserve the continuations that matter, recognize what a commitment closes, and establish what the next action actually requires.

The next part, Logic and Computation, examines how different carriers, operations, and rules structure what a system can express or compute. The same discipline carries forward: declare the states, permitted steps, success conditions, and resources before claiming what follows.
