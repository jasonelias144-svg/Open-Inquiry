[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 129](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=129) · [Previous](chapter-16.md) · [Next](chapter-18.md)

# CHAPTER 17 Assertions, Actions, and Effects

A condition can be described, an action selected, and a result produced. Each has its own place in an account of change. Knowing what a statement means does not establish that its condition holds. Knowing which action was chosen does not establish that it occurred or achieved its purpose.

The transition from classification to intervention therefore requires a richer record: the state, the actors, the available acts, the rule connecting acts to outcomes, and the evidence about what happened.

<a name="section-17-1"></a>

## 17.1 A Condition and an Action Rule

Concepts · [Action](appendix-i.md#term-action)

Let $X$ be a state carrier. A condition can be represented by a predicate $\varphi:X\to\{0,1\}$. Asserting that the condition holds at $x$ claims $\varphi(x)=1$.

**[Definition 17.1.1](chapter-17.md#section-17-1).** An action label $u$ belongs to an action carrier $U$. To describe what it can do, specify an availability set $\operatorname{Avail}(x)\subseteq U$ and a transition rule on admitted pairs:

$$
D=\{(x,u):x\in X,\ u\in\operatorname{Avail}(x)\},
\qquad F:D\to X.
$$

Here $F$ is deterministic: each admitted state-action pair has one modeled next state. Several actions can be available at the same state. Determinism of their outcomes does not select which action is chosen.

The statement “the door is open” is evaluated at a state. The action “open the door” needs availability and an update rule. Their related wording supplies neither an identity of objects nor an automatic inference from one to the other.

<a name="section-17-2"></a>

## 17.2 Enabled, Chosen, and Executed

Concepts · [Action](appendix-i.md#term-action)

Use a constructed door model with states $X=\{L,C,O\}$: closed and locked, closed and unlocked, and open with the lock disengaged. Define the complete transition table below. A dash marks an unavailable action.

| State | Unlock | Lock | Open | Close | Wait |
|-------|--------|------|------|-------|------|
| $L$   | $C$    | —    | —    | —     | $L$  |
| $C$   | —      | $L$  | $O$  | —     | $C$  |
| $O$   | —      | —    | —    | $C$   | $O$  |

At $C$, opening is enabled while the assertion “the door is open” is false. At $O$, that assertion is true while opening is unavailable under this rule.

Availability provides alternatives. A choice selects among them. The transition rule specifies the outcome if an admitted act is executed. A record of an actual execution additionally needs evidence of the event and relevant states. An action name appearing in a plan supplies none of that evidence by itself.

From $L$, opening is not currently enabled, although $O$ can be reached by unlocking and then opening. Current action availability and target reachability answer different questions.

A dash differs from waiting. Waiting has a defined outcome equal to the current door state. An unavailable action has no outcome under this rule. Attempts, including unsuccessful attempts, can be modeled by adding suitable actions and outcomes.

<a name="section-17-3"></a>

## 17.3 Effects Relative to an Observable

Concepts · [Action](appendix-i.md#term-action) · [Effect](appendix-i.md#term-effect) · [Enablement](appendix-i.md#term-enablement) · [Opposed effects](appendix-i.md#term-opposed-effects)

**[Definition 17.3.1](chapter-17.md#section-17-3).** Choose a real-valued observable $q:X\to\mathbb R$. For an admitted pair, define

$$
\delta_q(x,u)=q(F(x,u))-q(x).
$$

This effect compares a specified result with its starting state under one observable. Positive, negative, and zero values describe changes in that quantity.

For the door’s open indicator, take

$$
q(L)=q(C)=0,\qquad q(O)=1.
$$

Opening at $C$ has effect $+1$; closing at $O$ has effect $-1$. Unlocking at $L$ has effect zero on this indicator while changing the state from $L$ to $C$. Zero change in one observable can coexist with a substantial change in another recorded feature.

Opening at $L$ has no effect value under the rule. Substituting zero for that unavailable case would confuse an undefined comparison with a defined zero change.

The displayed opening and closing effects use different starts. Comparing two actions as alternatives requires a common starting state and observable, together with both availability conditions. Opposing action words alone do not establish that comparison, cancellation, or an available sequence.

<a name="section-17-4"></a>

## 17.4 Two Actors and a Joint Constraint

At the first cue of the constructed activity passage, Mira speaks and Sol listens. These claims concern different people at the same cue. They can both hold without assigning contradictory truth answers to either predicate.

To represent chosen acts, add a separate allocation model. Give each person the task labels idle, speak, and listen. A joint profile lists Mira’s choice first and Sol’s second. Suppose the stage has one speaking slot, so a profile is admitted exactly when at most one person selects speak.

Then $(\text{speak},\text{listen})$ is admitted. So are $(\text{speak},\text{idle})$ and $(\text{idle},\text{speak})$. Each person can speak individually, but $(\text{speak},\text{speak})$ is excluded by the shared slot.

**[Result 17.4.1](chapter-17.md#section-17-4) (G17).** Individual availability therefore does not establish joint compatibility. The actors, timing, and shared constraint supply the test. The compatible speaking/listening profile also shows that opposed role descriptions need not designate competing acts.

The one-label-per-person allocation is a declared scheduling convention. The earlier cue-two record stipulating both activities for each person would need a richer repertoire if represented as simultaneous acts. Its stipulated memberships supply no physiological multitasking result or action mechanism.

<a name="section-17-5"></a>

## 17.5 Compatibility and Success

The profile $(\text{idle},\text{idle})$ is also admitted by the speaking-slot rule. It fails a goal requiring one speaker and one listener. Compatibility states that the acts can fit the declared constraints; success requires the chosen goal as well.

Even the one-speaker/one-listener profile supplies only an allocation. Message identity, a channel, and a completed transfer require further relational content. Listening activity alone does not establish receipt or understanding of a specified message.

For a completed transfer, the receiving converse preserves its participants, message, and event, as developed in [Chapter 15](chapter-15.md). That equivalence belongs to the declared transfer relation. The activity words by themselves do not supply it.

Jointly admitted acts may have different purposes; a useful contribution depends on the specified goal and interaction. Logical membership, action compatibility, completed exchange, and goal satisfaction retain their respective tests.

<a name="section-17-6"></a>

## 17.6 Intended, Modeled, and Recorded Results

Given an adopted goal $G\subseteq X$, intention can aim at an outcome in $G$. A transition model states what an admitted act produces or permits. An observation record states what was measured or otherwise established in a particular occurrence.

| Record          | What it supplies                                                  |
|-----------------|-------------------------------------------------------------------|
| Intended result | The outcome or goal the actor seeks                               |
| Modeled result  | An outcome fixed or permitted by the declared rule and conditions |
| Recorded result | Evidence about the particular event and resulting state           |

**[Definition 17.6.1](chapter-17.md#section-17-6).** To allow several modeled outcomes, replace the deterministic result by a nonempty set $\operatorname{Post}(x,u)\subseteq X$ for each admitted pair. Possible success means

$$
\operatorname{Post}(x,u)\cap G\ne\varnothing.
$$

Guaranteed success within that outcome model means

$$
\operatorname{Post}(x,u)\subseteq G.
$$

The nonempty-outcome requirement matters: an unavailable case is not certified as successful through an empty set of outcomes.

For a separate model of an opening attempt at $C$, let $\operatorname{Post}(C,\text{attempt-open})=\{C,O\}$ and $G=\{O\}$. Success is possible but not guaranteed. A constructed record ending at $C$ would fail the intended goal while remaining among the permitted outcomes. Intention alone settles neither verdict.

<a name="section-17-7"></a>

## 17.7 A Resource Repair as an Intervention

Use the target conditions from [Chapter 16](chapter-16.md):

$$
a\geq1,\quad b\geq1,\quad a\leq2b,\quad a+b\leq R.
$$

Start at $(3,1)$. For this intervention model, permit the proposed updates below whenever their endpoints satisfy both lower bounds and the resource budget. The ratio is an endpoint goal, rather than an admission condition on the already failing start.

| Proposed update       | Candidate endpoint | At $R=4$                   | At $R=5$             |
|-----------------------|--------------------|----------------------------|----------------------|
| Increase $b$ by $0.5$ | $(3,1.5)$          | Budget excludes the update | Admitted; target met |
| Decrease $a$ by $1$   | $(2,1)$            | Admitted; target met       | Admitted; target met |

At $R=4$, the decrease changes $a$ by $-1$, leaves $b$ unchanged, and reduces $a+b$ by one. It repairs the ratio without increasing $b$ or changing both variables.

At $R=5$, the admitted increase instead changes $b$ by $+0.5$ and raises the total by $0.5$. At $R=4$, that same candidate endpoint gives no admitted action effect under the specified rule.

If the update represents a continuous process, its path constraints must also be checked. The decrease path $(3-t,1)$, $0\leq t\leq1$, preserves the lower bounds and budget while restoring the ratio at its endpoint. The conditions establishing that repair do not establish a general preference for decreasing one contribution rather than increasing another.

<a name="section-17-8"></a>

## 17.8 Recorded Change and Action Attribution

A change between two recorded states can include more than the selected control’s contribution. A declared numerical model makes the distinction exact. For real $n,d$, let

$$
\Phi(n,u;d)=n+u+d,
$$

where $u\in\{0,-1\}$ is the chosen control and $d$ is a background increment. Start at $n=4$, choose $u=-1$, and take $d=2$. The result is $5$, giving total change $+1$.

Under the same background with control $u=0$, the result would be $6$. The selected control’s contribution relative to that comparison is

$$
\Phi(4,-1;2)-\Phi(4,0;2)=5-6=-1.
$$

The total transition increases the recorded quantity, while the control lowers it relative to the stated baseline. These are two different comparisons of the same declared model.

An attribution therefore retains the baseline and what is held fixed. A before-and-after increase alone supplies no equivalent account of the selected act’s contribution. The example is a construction, not an empirical report.

<a name="section-17-9"></a>

## 17.9 Changing the State, the Judgment, or the Record

A fixed predicate can change truth along a trajectory because its argument changes. The door’s open predicate is false at $C$ and true at $O$ under one unchanged interpretation.

A judgment can also change while the door stays put. If an adopted target changes from $G_0=\{O\}$ to $G_1=\{L\}$, the same state $O$ moves from satisfying the target to failing it. The target interpretation has changed; no door movement follows.

An assertion can itself be performed as an action. Extend the door record to $(d,r)$, where $r\in\{0,1\}$ indicates whether the claim “open” has been recorded. Permit a recording action $(d,0)\mapsto(d,1)$ for any door state $d$. It changes the record without moving the door and can record false content when $d\ne O$.

The assertion’s content, the occurrence of asserting or recording it, and the effects of that occurrence occupy different fields. Keeping them separate allows their relationships to be modeled, including cases where communication changes later choices or available acts.

<a name="section-17-10"></a>

## 17.10 A Record of Intervention

A usable intervention record retains the initial state, actors, selected action or joint profile, availability conditions, and transition rule. It adds the intended goal, predicted outcomes, and evidence about execution and the resulting state. An effect comparison retains its observable and baseline.

Material capability, procedural permission, and an adopted ethical commitment can impose different conditions on action. An application should say which conditions its availability set represents. The modeled effectiveness of an act alone does not select the commitments used to judge it.

For an exercise, compare unlocking at $L$, waiting at $L$, and opening at $L$. Identify the state change, the effect on the open indicator, and the case where no action result is defined.

Next, compare the two individually available speaking assignments with their forbidden joint profile. State the additional constraint that makes the individual and joint questions differ.

Finally, use the opening-attempt outcome set to distinguish possible success, guaranteed success, and a particular failed occurrence. Then use the numerical background example to distinguish total change from contribution relative to the chosen baseline.
