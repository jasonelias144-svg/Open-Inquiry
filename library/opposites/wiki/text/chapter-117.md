[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 885](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=885) · [Previous](chapter-116.md) · [Next](chapter-118.md)

# CHAPTER 117 Novelty, Capability, and Formation

A combination can produce a new description, reveal a distinction, make a task possible, or bring an arrangement into existence. These achievements can coincide, but each has its own comparison and evidence.

An ordered record can preserve information that a total omits. A new control action can open a route through an unchanged state carrier. A formation process can assemble existing components while leaving a desired operation unavailable. Newness alone does not identify which development has occurred.

Chapters 39 and 50 connected capability with admitted actions and trajectories. Chapters 111–116 examined constructions, readouts, and retained contribution. This chapter uses those distinctions to specify what is new, what becomes possible, and what process establishes formation.

<a name="section-117-1"></a>

## 117.1 Give Novelty a Reference and an Observation

Concepts · [Novelty](appendix-i.md#term-novelty)

Let $S$ be a set of cases, $E\subseteq S$ a reference collection, and $h:S\to Y$ a declared observation. A candidate $s_{*}$ is observationally new relative to that collection when

$$
h(s_*)\notin h(E).
$$

This definition concerns the distinctions $h$ records. It does not assert that every aspect of the candidate differs from every earlier case.

The reference can be a collection of known arrangements, outputs of a baseline procedure, or outcomes previously reached under specified conditions. These choices answer different questions. State which collection is used and how it was obtained.

The observation matters too. A freshly assigned serial label can distinguish records while leaving the arrangement or task unchanged. If arrangement is the question, the observation must record relevant structural differences.

The resulting claim is newness relative to the stated comparison. A broader originality claim needs a correspondingly broader comparison.

<a name="section-117-2"></a>

## 117.2 Identify Which Distinction Makes an Outcome New

Concepts · [Novelty](appendix-i.md#term-novelty)

Take reference collection $E=\{(0,1)\}$ and candidate $(1,0)$. Compare two observations:

| Observation  | Reference report | Candidate report | New relative to this report? |
|--------------|------------------|------------------|------------------------------|
| Ordinary sum | 1                | 1                | No                           |
| Ordered pair | $(0,1)$          | $(1,0)$          | Yes                          |

The candidate has a new assignment to positions while retaining the old total. Both findings are correct. They concern different observations.

A coordinate recoding need not change either finding. Let $e:S\to S'$ be a bijection, transport the reference to $E'=e(E)$, and use $h'=h\circ e^{-1}$. Then

$$
h'(e(s_*))=h(s_*),
\qquad h'(E')=h(E).
$$

The observational novelty test is preserved under that correspondence. Different written representatives can describe the same comparison structure.

This does not make representation unimportant. It establishes exactly what a pure recoding preserves, while leaving changes of observations or available procedures to be assessed separately.

<a name="section-117-3"></a>

## 117.3 Separate a New Record from an Acquired Readout

Concepts · [Novelty](appendix-i.md#term-novelty)

Chapter 115’s tagged sum $\operatorname{whole}(a+b)$ recodes a total. Its tag can guide later processing, but its inverse readout returns only that same total. The collision between $(1,4)$ and $(2,3)$ remains.

The ordered pair $(a,b)$ supports recovery of both inputs. Whether introducing that pair adds a capability depends on the baseline. A recipient who previously received only $a+b$ has acquired additional information if the original contributors are now supplied. A recipient who already received both contributors had the information needed to construct the pair.

The comparison must include the available readouts and operations. A useful stored index, interface, or representation can make a task accessible within a budget even when its answer was mathematically determined by data already present.

Such a gain concerns the changed procedure, access, or cost. Demonstrate that gain under the chosen task conditions rather than inferring it from a new output name.

<a name="section-117-4"></a>

## 117.4 Define Capability Through a Task and Available Actions

Concepts · [Capability](appendix-i.md#term-capability) · [Complementary contribution](appendix-i.md#term-complementary-contribution) · [Novelty](appendix-i.md#term-novelty)

For a reachability task, specify an initial state $s_{0}$, admitted actions, their transition rules, path constraints, and a nonnegative budget $C$. Let $R_{\leq C}(s_{0})$ contain the endpoints of admitted finite paths whose total cost does not exceed $C$. It includes the start through the zero-action path when the start is admitted.

For target set $G$, the task is possible when $R_{\leq C}(s_{0})$ intersects $G$. A capability gain over a baseline can therefore have the form

$$
R_{\le C}^{\mathrm{base}}(s_0)\cap G=\varnothing,
\qquad
R_{\le C}^{\mathrm{revised}}(s_0)\cap G\ne\varnothing.
$$

The positive claim needs an admitted path. The baseline exclusion needs an argument appropriate to its model; one failed attempt does not establish impossibility.

Keep the initial conditions, target, budget, and constraints matched, or state their changes. More resources, a different target, and a reorganized procedure can each change success, but they describe different developments.

<a name="section-117-5"></a>

## 117.5 Transport Actions and Costs When Comparing Representations

Concepts · [Capability](appendix-i.md#term-capability)

Suppose a bijection $e:S\to S'$ merely recodes the states. Transport each partial action $g$ by

$$
g'=e\circ g\circ e^{-1},
\qquad D_{g'}=e(D_g),
$$

and retain the corresponding action costs, constraints, starts, and targets.

Every admitted old path then maps step by step to an admitted new path of the same cost. Applying $e^{-1}$ gives the reverse correspondence. The revised reachable set is exactly the image of the old one, so target reachability at the matched budget is unchanged.

This is the action-level counterpart of the observational comparison in §117.2 and the transport discipline of [Chapter 39](chapter-39.md).

A representation change that makes a needed operation cheaper does not satisfy the same-cost assumption. Its practical benefit can be real. The comparison should record the changed computational or operational costs, including any encoding, decoding, or preparation the task requires.

<a name="section-117-6"></a>

## 117.6 Construct a Formation Model with Resources in Its State

Consider a finite assembly model. Its stage label is $L$, $J$, or $O$: two specified parts are loose; they are joined; or the joined assembly has performed a specified operation once.

Add two resource flags $c,p\in\{0,1\}$. They record an available coupling allowance and an available operating allowance. A state is $(\sigma,c,p)$ in $\{L,J,O\}\times\{0,1\}^{2}$.

Declare two partial actions, each costing one action unit:

$$
\begin{aligned}
\operatorname{join}(L,1,p)&=(J,0,p),\\
\operatorname{operate}(J,c,1)&=(O,c,0).
\end{aligned}
$$

There are no other actions. A path can end at any reached state. The cost unit is stipulated; it is not automatically a unit of elapsed physical time.

The model describes formation of a connection followed by a one-time operation. Its resource flags are explicit bookkeeping assumptions. No material-specific assembly law or physical device is established by these definitions.

<a name="section-117-7"></a>

## 117.7 Compare Formation and Operation under Matched Conditions

From initial state $(L,1,1)$, both declared actions give the path

$$
(L,1,1)
\xrightarrow{\operatorname{join}}
(J,0,1)
\xrightarrow{\operatorname{operate}}
(O,0,0).
$$

Let $G$ contain the states with stage $O$. The following comparisons are exact:

| Available actions | Initial state | Budget | Target reachable? |
|-------------------|---------------|--------|-------------------|
| join only         | $(L,1,1)$     | 2      | No                |
| join and operate  | $(L,1,1)$     | 1      | No                |
| join and operate  | $(L,1,1)$     | 2      | Yes               |
| join and operate  | $(L,0,1)$     | 2      | No                |
| join and operate  | $(L,1,0)$     | 2      | No                |

In the first row, the joined arrangement can be formed, but the operating action is absent. In the second, both actions exist but the budget is insufficient. The final two rows expose missing resources: one prevents joining, while the other permits joining but prevents operation.

There is no hidden alternative route because the complete action rules have been declared. From a loose state, only join can advance the stage; from a joined state, only operate can reach $O$.

The enlarged action set assumes that operate is available. The path proves the consequence within that revised model. An implementation must separately establish that the proposed action can actually be performed under the stated conditions.

<!-- FIGURE_INSERT_BEGIN 88 -->

<a name="figure-88"></a>

### Figure 88. Formation is not the same as operation

<img src="../images/plate-88.svg" alt="Figure 88. Formation is not the same as operation. The full reading and scope follow this plate.">

A complete, resource-bearing transition model distinguishes joining two parts from performing a later operation. Both actions are necessary, and each consumes a different declared allowance. $$ \begin{aligned} \mathrm{join}(L,1,p)&=(J,0,p),\\ \mathrm{operate}(J,c,1)&=(O,c,0). \end{aligned} \qquad \text{Cost of each admitted action}=1. $$

**Reading the figure.** The intermediate joint is a formed arrangement, not an achieved operation. The complete action inventory proves the reachable and unreachable cases under the stated initial states, costs, and resource flags.

**Scope.** Chapters 117.6–117.7. This is a finite stipulated assembly model. The arrows do not establish that real components can be physically joined or operated, nor that the finished arrangement remains stable after the single operation.

\[Drawing: see [Figure 88](chapter-117.md#figure-88) in the PDF.\]

<!-- FIGURE_INSERT_END 88 -->

<a name="section-117-8"></a>

## 117.8 Include Capabilities Gained Through Better Information

A task can become possible without adding actions or state labels. Chapter 49’s policy criterion makes this distinction precise.

Let an unknown bit $x$ be either zero or one. Both answer actions, 0 and 1, are available, and success requires answering $x$ correctly in every admitted case. Compare deterministic policies based on two reports: a constant report $h_{0}(x)=\ast$ and the exact report $h_{1}(x)=x$.

Under the constant report, a policy must give the same answer in both cases, so it fails in one. Under the exact report, the policy that returns the reported bit succeeds in both.

For each individual case, a correct answer action was already available. The gain is the ability to select the correct one from the available information across all cases. Individual reachability and report-based guaranteed success are different task criteria.

This example assumes the richer report is available. Producing it can require a measurement, memory, communication channel, or computation. Its acquisition and cost belong in an application-level capability claim.

<a name="section-117-9"></a>

## 117.9 Give Physical Formation a Process and a Structural Criterion

Within the assembly model, formation changes stage $L$ to $J$ under the joining rule. It changes the arrangement of specified parts; the model does not claim creation of additional material.

A physical interpretation needs a correspondence between those labels and an actual structural distinction. It also needs an account of how joining occurs, which conditions permit it, and what observation establishes the result.

List the initial components and resources, the admitted stages, and the transitions that connect them. Include conditions affecting availability or success. A stated final structure and an implemented path to it are separate findings.

Likewise, writing down an interaction rule establishes a mathematical construction whose consequences can be derived. Demonstrating physical formation requires evidence that the relevant process and structural change occurred. The mathematical construction can organize that investigation without replacing it.

<a name="section-117-10"></a>

## 117.10 Use Observations That Distinguish the Intended Target

Suppose an observer reports loose at stage $L$ and ready at both $J$ and $O$. In the assembly model, reaching ready does not establish that the specified operation has occurred: the joined but unoperated state has the same report.

This is the recovery problem from [Chapter 116](chapter-116.md). The target property “stage $O$” cuts through a report fiber. A report-based declaration of completion needs an additional observation or a narrower, independently justified domain.

A record of commands alone also needs its interpretation. In the deterministic model, an admitted action sequence and initial state determine the path. A physical command record establishes the corresponding actual path only when the actions’ execution and the relevant conditions are supported.

Choose observations around the formation or capability claim being tested. An attractive final description, a successful command submission, and a measured target condition can be different records.

<a name="section-117-11"></a>

## 117.11 Separate Achievement, Usefulness, and Persistence

A new report can be accurate without being useful for the next task. A new arrangement can be distinguishable without enabling the selected operation. A capability can be available while costing more than an alternative way to achieve the same goal.

Usefulness therefore needs a task and comparison criteria. Cost, accessibility, accuracy, repair, and other requirements enter where they affect that task. The mere fact that a result is new supplies no ranking among the alternatives.

Persistence is another question. A finite path to $G$ proves reachability under its assumptions. It does not establish indefinite operation, recovery after disturbance, or robustness across changed resources and parameters.

The assembly model deliberately supplies no maintenance or disturbance dynamics. Those require further rules. Formation and a one-time operating achievement can be assessed without silently adding a stability claim.

<a name="section-117-12"></a>

## 117.12 Keep the Claim and Its Demonstration Together

The distinctions can be retained in a compact record:

| Claim                               | Comparison to state                                | Demonstration needed                                          |
|-------------------------------------|----------------------------------------------------|---------------------------------------------------------------|
| New description or report           | Reference collection and observation               | A stated difference under that observation and correspondence |
| Newly available task                | Matched baseline, actions, information, and budget | A successful procedure and an appropriate baseline exclusion  |
| Formation                           | Initial components and structural criterion        | An admitted process; physical evidence for a physical claim   |
| Persistent or recoverable operation | Evolution, disturbances, and conditions            | The corresponding continuation or stability result            |

Where several achievements coincide, state how they connect. A richer report can enable a policy; a new action can reach a formed arrangement; that arrangement can support an operation. Each connection needs the rule or evidence that establishes it.

The question of generation then becomes concrete: which difference has occurred, what has become possible, and through what process?\[117\]

[Chapter 118](chapter-118.md) examines invariance, universality, and stability, distinguishing preserved descriptions, parameter-independent claims, and behavior under continued evolution or disturbance.

SOURCE NOTE

\[117\] The description/capability/formation distinction and transported-model comparison return to §39.8; admitted paths and reachability return to §§50.3–50.4; report-based task success returns to §49.3. Chapters 111 and 115–116 supply the construction and recovery controls. The observational novelty criterion, resource-bearing assembly model, exact budget comparisons, and unknown-bit policy example are explicit constructions. Their mathematical conclusions follow from the declared maps, complete action rules, and finite case comparisons. No physical assembly, device capability, or empirical persistence result is inferred from the definitions.
