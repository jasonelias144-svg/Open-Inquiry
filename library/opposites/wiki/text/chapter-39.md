[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 272](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=272) · [Previous](chapter-38.md) · [Next](part-v.md)

# CHAPTER 39 Changing Relations and Structural Possibility

A change can occur within a fixed arrangement or alter the conditions under which arrangements are possible. A participant moves, a connection is added, a resource increases, or an action becomes available. These changes can occur together, but each needs its own comparison.

The distinction depends on what the model records as state, structure, observation, and criterion. A change described as structural at one level can also be represented as a state transition in a larger model. The task is to preserve those meanings while identifying what actually changed.

<a name="section-39-1"></a>

## 39.1 Recording the Model Being Changed

Concepts · [Valuation](appendix-i.md#term-valuation)

Let $\theta$ identify a selected structural and environmental record: nodes, relations, resources, and other rules held fixed during the analysis. A useful action model is

$$
M_\theta=(K_\theta,U_\theta,D_\theta,\Phi_\theta,
h_\theta,G_\theta,v_\theta).
$$

Here $K_{\theta}$ is the admitted state carrier, $U_\theta$ the action labels, $D_\theta\subseteq K_\theta\times U_\theta$ the admitted inputs, and $\Phi_\theta:D_\theta\to K_\theta$ the resulting-state rule. The record also includes observation $h_\theta$, target $G_\theta\subseteq K_\theta$, and a declared valuation or payoff record $v_{\theta}$.

This is a working selection of fields. Additional actors, permissions, time conventions, or costs can be added when the inquiry requires them.

| Change being compared                 | What must be retained                                  |
|---------------------------------------|--------------------------------------------------------|
| State $x$ changes at fixed $\theta$   | The admitted action and its resulting state            |
| Structural or resource record changes | Old and new relations, constraints, and state carriers |
| Control repertoire changes            | Action labels, domains, and transition rules           |
| Observation changes                   | Old and new reporting maps                             |
| Goal or valuation changes             | Old and new success conditions or rankings             |

The rows are not mutually exclusive. Their consequences must be calculated from the fields actually revised.

<a name="section-39-2"></a>

## 39.2 Changed Truth and Changed Rule

Keep the fitting predicate $H(a,b)$, defined by $a\leq2b$, fixed. Moving from $(3,1)$ to $(2,1)$ changes its truth from false to true. The predicate’s extension has not been revised; the current point has moved into it.

Replacing the requirement by $a\leq3b$ is different. At the unchanged point $(3,1)$, the revised requirement is true. That establishes satisfaction of another criterion, rather than a repair measured by the original one.

Likewise, a relational variable can be included in the complete state. Changing its value then changes that state. One can hold selected component attributes fixed during a relation change, but relation and state changes are not universally exclusive categories.

Every comparison therefore needs the old state, the old rule, and their proposed counterparts. A newly favorable classification does not identify which of them changed.

<a name="section-39-3"></a>

## 39.3 EX06: Resources, States, and Controls

Retain Chapter 37’s budget carrier and target:

$$
\begin{aligned}
B_R&=\{(a,b):a\ge1,\ b\ge1,\ a+b\le R\},\\
F_R&=\{(a,b)\in B_R:a\le2b\}.
\end{aligned}
$$

For this action model, set $K_R=B_R$ and $G_R=F_R$. Increasing $R$ from four to five gives $B_{4}\subseteq B_{5}$ and $F_{4}\subseteq F_{5}$. The point $(3,3/2)$ becomes budget-admissible and meets the original target. The actual allocation need not change when the bound changes: $(3,1)$ belongs to both budget carriers and still fails the ratio in both.

Make the controls explicit. On the ambient real plane, consider the update formulas

$$
\Phi_{\uparrow}(a,b)=(a,b+1/2),
\qquad
\Phi_{\downarrow}(a,b)=(a-1,b),
$$

each admitted only when both its starting and resulting states belong to $B_{R}$.

From $(3,1)$, the upward update is blocked at $R=4$ and reaches the target at $R=5$. The downward update reaches $(2,1)$ at $R=4$.

With budget four and only the upward control, no target is reachable from the start. Adding the downward control supplies a successful action without enlarging $B_4$ or changing $F_4$. Increasing resources and expanding controls can therefore remove different obstructions.

The resource comparison does not itself implement a provisioning action. Such an action needs its own conditions and successor rule.

<a name="section-39-4"></a>

## 39.4 Structure Can Enter a Larger State

If structural records can change, include them in the represented state:

$$
\Omega=\{(\theta,x):x\in K_\theta\}.
$$

An admitted redesign or provisioning step can then be described by an action on $\Omega$. For example, $(4,(3,1))$ and $(5,(3,1))$ are two different enlarged states even though their allocations agree.

This representation does not supply the transition between them. A proposed structural action must specify when it is admitted, what record and state result, and any relevant resource, actor, or authorization conditions.

Its result must also belong to the new state carrier. If a revised budget excludes the old allocation, retaining the old coordinates does not produce an admitted successor. The model needs a valid simultaneous adjustment, an explicit transition regime, or another treatment of that incompatibility.

“State change” and “structural change” thus describe different aspects of a declared comparison. They need not name processes that can never coincide.

<a name="section-39-5"></a>

## 39.5 Connections and Reachability

Let $V=\{s,m,t\}$ be a fixed node carrier. Interpret each directed edge as an available one-step move, with the current state being the occupied node.

Start with $E_{0}=\{(s,m)\}$. Every node remains in the admitted carrier $V$, but $t$ is unreachable from $s$. Replace the edge record by

$$
E_1=E_0\cup\{(m,t)\}.
$$

The path $s\to m\to t$ is now admitted. A target-reaching capability has changed although the node-state carrier has not grown.

For another comparison, put $E_{2}=E_{0}\cup\{(m,s)\}$. This creates a directed cycle, while $t$ remains unreachable from $s$. Under the declared structural criterion “contains a directed cycle,” the organization has changed without improving the particular capability of reaching $t$.

These claims concern the stated move interpretation. Constructing an edge, granting an actor access to it, and traversing it are further actions when those distinctions matter. Drawing the new graph does not perform them.

<a name="section-39-6"></a>

## 39.6 Adding Nodes Requires a Correspondence

When node carriers differ, comparisons need a map identifying what is retained. Take $n\notin V$ and $V'=V\cup\{n\}$. The inclusion identifies each old node with its counterpart.

If component states are binary assignments $x:V\to B$, where $B=\{0,1\}$, adding $n$ requires an initial value $c\in B$. One explicit extension is

$$
\iota_c(x)|_V=x,\qquad
\iota_c(x)(n)=c.
$$

Both $c=0$ and $c=1$ retain the old assignments but give different new states. The old data alone do not select between them. New relations and constraints must also be checked; an assignment extension is not automatically feasible in the enlarged assembly.

Conversely, removing a node can require a projection that loses information. Whether old targets, observations, or control claims survive depends on their correspondence through that map.

Adding an option, participant, or resource channel needs an explicit comparison. State which old identities and meanings remain, what new data are introduced, and which old claims still have counterparts.

<a name="section-39-7"></a>

## 39.7 EX20: Changed Payoffs and Changed Play

In the stipulated two-participant model, keep the four choice profiles $CC, CD, DC, DD$. Its original payoffs are respectively $(3,3)$, $(0,5)$, $(5,0)$, $(1,1)$.

Changing choices from $CC$ to $DD$ moves between profiles under the same payoff table. It does not change the incentive rule. Under that original table, each participant prefers $D$ at either fixed choice of the other.

For a separate comparison, change only the $CC$ payoff from $(3,3)$ to $(6,6)$:

| Profile | Original payoffs | Revised payoffs |
|---------|------------------|-----------------|
| $CC$    | $(3,3)$          | $(6,6)$         |
| $CD$    | $(0,5)$          | $(0,5)$         |
| $DC$    | $(5,0)$          | $(5,0)$         |
| $DD$    | $(1,1)$          | $(1,1)$         |

Against $C$, a participant now prefers $C$, receiving six rather than five. Against $D$, that participant still prefers $D$, receiving one rather than zero. Both $CC$ and $DD$ now have the property that neither participant can improve their own payoff by changing their choice alone.

The choice-profile carrier has not expanded, and the revised table does not determine which profile occurs. It changes the payoff comparisons. Implementing new consequences would require a mechanism supporting them; writing the new numbers is only a model revision.

Likewise, replacing one-shot play by repeated interaction introduces histories, observation rules, and an assessment across time. It does not by itself provide a strategy or guarantee a cooperative outcome. Those claims require the expanded model.

The payoff numbers remain stipulated. Neither table supplies a complete ethical evaluation of its participants or outcomes.

<a name="section-39-8"></a>

## 39.8 New Description, Capability, and Formation

A new description changes how an arrangement is represented. A new capability concerns what can be realized from specified starts under specified actions and conditions. A new formation concerns a declared structural difference, such as an added participant, connection, or cycle.

These assessments can overlap. An added edge can change organization and enable a new route. An altered control repertoire can change reachability while retaining the same node and feasible-state carriers. A new observation can become useful to a controller when a further policy specifies how that information affects action.

The required evidence differs. Description needs an interpretation or comparison map. Capability needs a witness or argument about admitted actions and reachable targets. Formation needs an explicit account of the changed organization and the criterion under which it is classified.

A mere change of labels can preserve all of these structures. With matched action labels, a bijection that consistently transports states, relations, action domains, updates, observations, targets, and valuations supplies corresponding trajectories rather than a new route through the represented arrangement. Renaming and redesign must be distinguished by their recorded effects.

<a name="section-39-9"></a>

## 39.9 Keeping Claims Through Change

For each retained claim, ask what survives under the declared correspondence. A resource increase can preserve old feasible allocations. A restriction can remove their witnesses. A changed payoff table can reverse a preference without changing the available choice profiles. A new connection can alter reachability without adding nodes.

None of these results follows from the word transformation alone. The old condition, its intended new counterpart, and the reason for preservation or failure must remain visible.

Part IV has now examined plural configurations through their participants, relations, joint conditions, resources, organization, and possible revisions. The next part turns to representation, information, and memory: how patterns carry these distinctions, what an observation permits a reader to recover, and when a retained history is needed.
