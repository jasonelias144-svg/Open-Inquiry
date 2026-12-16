[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 906](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=906) · [Previous](chapter-119.md) · [Next](part-xii.md)

# CHAPTER 120 Open Questions in Composition and Generation

Composition has become a collection of precise questions. What can enter an interaction? What does its rule produce? Which distinctions remain available? What task becomes possible, and through which process?

The preceding chapters established conditional answers and supplied controls against stronger unsupported claims. Those results now provide starting points for further inquiry. A proved result can open a new question about its assumptions, transfer, implementation, or use.

This chapter closes the present part by keeping that distinction clear. A theorem proved under stated hypotheses is a completed mathematical result at that scope. Whether those hypotheses describe a particular subject is a further question. Extending the result to another domain is another mathematical or interpretive undertaking.

<a name="section-120-1"></a>

## 120.1 Preserve the Established Results with Their Conditions

The main constructions can be retained as a working inventory:

| Subject                       | Established result                                                        | Conditions that travel with it                                        |
|-------------------------------|---------------------------------------------------------------------------|-----------------------------------------------------------------------|
| Operations and typed outcomes | Rules determine admitted outputs and available compositions               | Carriers, domains, laws, intermediate values, and readouts            |
| Linked limits                 | Matched rates can give a finite positive product with retained amplitudes | Approach family, positivity, asymptotic assumptions, and error regime |
| Reciprocal families           | A specified positive reciprocal map has a distinguished fixed point       | Coefficient, domain, coordinates, and reference scale                 |
| Dependence and recovery       | Sensitivity and exact reconstruction require different tests              | Admitted variations, output fibers, target information, and decoder   |
| Capability and formation      | A declared action model can establish a route to a task or arrangement    | Initial state, resources, actions, budget, and structural criterion   |
| Stability and robustness      | Particular dynamics support particular recovery and disturbance bounds    | Target, metric, parameter range, perturbations, and forward existence |
| Controls and repair           | A decisive counterexample can delimit and improve a claim                 | Premises, witness, revised scope, and dependent conclusions           |

These results need not be weakened merely because they are conditional. Their conditions make them available for checking and transfer.

The remaining work is to determine which construction serves a selected subject and whether its required assumptions, observations, or operations are supported there.

<a name="section-120-2"></a>

## 120.2 Mark the Status of Each Question

Different kinds of incompleteness call for different work:

| Present status                                      | What the next step needs                                              |
|-----------------------------------------------------|-----------------------------------------------------------------------|
| A term or success condition is unspecified          | A definition that permits a discriminating comparison                 |
| A mathematical problem is posed but unsettled here  | A construction, proof, counterexample, or relevant established result |
| A conditional result is proved                      | A check of its hypotheses before a new application or extension       |
| A conclusion is excluded under retained assumptions | An explicitly changed assumption or requirement                       |
| A proposed application lacks support                | A subject-specific model, implementation, or observation              |

A question unresolved in this inquiry is not automatically an open problem in its receiving discipline. Reading that discipline may supply an existing answer, a sharper formulation, or a reason to change the question.

Likewise, a missing definition is not yet an existence problem. A rejected universal statement does not remain mathematically undecided after an admitted counterexample has defeated it. Keeping these statuses distinct preserves both established knowledge and genuine room for investigation.

<a name="section-120-3"></a>

## 120.3 Make Representation Design a Stated Problem

Chapter 49’s task-family criterion gives a useful way to formulate one continuing question. Let $D$ be admitted cases and $q_{1},\ldots,q_{m}$ the answers that a report must preserve. Seek a report $h$ and decoders on its realized values satisfying

$$
d_i(h(x))=q_i(x)
\qquad\text{for every }x\in D
\text{ and each }i.
$$

The questions define an equivalence relation:

$$
x\sim x'
\quad\Longleftrightarrow\quad
q_i(x)=q_i(x')\text{ for every }i.
$$

On finite $D$, any sufficient report needs at least as many distinct realized values as there are equivalence classes. It cannot merge two classes requiring different answers. Reporting the class itself attains that count and supports all the required decoders.

For the full four-pair bit domain, this settles two small cases:

| Required answers              | Minimum number of distinct report values | A sufficient report            |
|-------------------------------|------------------------------------------|--------------------------------|
| Ordinary total $a+b$          | 3                                        | The sum                        |
| Total $a+b$ and first bit $a$ | 4                                        | The ordered pair, or $(a+b,a)$ |

The total has classes $\{00\},\{01,10\},\{11\}$. Adding the first-bit question splits the middle class. All four cases then require different reports.

These counts concern distinguishable values, rather than a physical storage or measurement-cost minimum. An application can restrict the allowable reports and assign costs to producing or reading them. Selecting the least costly sufficient report within that declared family is a more specific design problem. An abstract class label is not automatically an available measurement.

<!-- FIGURE_INSERT_BEGIN 91 -->

<a name="figure-91"></a>

### Figure 91. The minimum report depends on the questions asked

<img src="../images/plate-91.svg" alt="Figure 91. The minimum report depends on the questions asked. The full reading and scope follow this plate.">

For four ordered bit pairs, a sum report is sufficient to recover the total but not the individual bits. Adding a question about the first bit forces the middle fiber to split. $$ D=\{00,01,10,11\},\qquad x\sim x' \iff q_i(x)=q_i(x')\ \text{for every required question }q_i. $$

**Reading the figure.** With only the total as task, $\{00\}$, $\{01,10\}$, $\{11\}$ are three equivalence classes. The added first-bit question separates $01$ from $10$, requiring four distinct report values. Reporting the equivalence class attains the lower bound.

**Scope.** [Chapter 120.3](chapter-120.md#section-120-3). Minimality concerns the number of distinct report values under stated task questions. It is not an estimate of bits stored, real measurement costs, physical acquisition, or the size of an implementation.

\[Drawing: see [Figure 91](chapter-120.md#figure-91) in the PDF.\]

<!-- FIGURE_INSERT_END 91 -->

<a name="section-120-4"></a>

## 120.4 Decide Which Relations and Variations Belong to the Subject

The admitted domain can contain relationships that determine what a comparison means. Complementary bits admit coupled changes; independent changes leave their defining relation. A reciprocal family fixes a product while allowing the ratio to vary.

For a new subject, identify which relationships are constitutive, which are approximate, and which can be changed by available actions. This determines whether a proposed dependence test is meaningful and whether the result concerns the original arrangement or a redesigned one.

Operation extensions need equally explicit requirements. State the new inputs and the laws or continuity conditions to be retained. Then test whether the requested extension exists. Earlier boundary examples show that some requirements can be incompatible, while other completions remain possible under different declarations.

The next investigation should preserve those distinctions. It should also permit correction of the initial classification when direct study of the subject reveals another relevant relationship.

<a name="section-120-5"></a>

## 120.5 Establish the Link Between a Limiting Family and Its Application

The rate-cancellation theorem answers a defined mathematical question. It does not identify the right observables for every subject or establish their actual asymptotic forms.

An application needs quantities, units, a common approach, and evidence for the dependence linking the factors. It also needs an account of amplitudes and the range in which approximation errors are controlled.

The useful questions are then specific. Which parameters are held fixed? Which can change the retained value? Is the approximation adequate near the boundary under one error estimate, or only at each input held fixed? Does a normalization use an independently obtained reference or the very value being checked?

These questions can lead to measurements, a revised model, or a different observable. They do not reopen the already disproved claim that separate endpoint descriptions uniquely determine a raw product.

<a name="section-120-6"></a>

## 120.6 Specify What Contribution Is to Remain Available

Retained contribution can mean recoverable information, a conserved amount, a continuing function, or a persisting component. The receiving task determines which criterion is relevant.

For an informational question, specify the target and available report, then apply the fiber test. For a functional question, specify the operation that must remain possible. For component identity, provide a criterion that tracks the component through the process.

Application-level dependence also requires meaningful variations. The mathematical existence of two input values is not by itself an implemented intervention. State what can be held fixed, what changes, and which observed result would distinguish the proposed relationship.

Further inquiry can ask how much detail a task needs, what additional information is accessible, or what a changed arrangement preserves. The existing constructions give controls for these questions without choosing their answers in advance.

<a name="section-120-7"></a>

## 120.7 Supply a Formation Process and an Available Task

Chapter 117’s finite assembly model already settles its declared reachability cases. With both allowances and both actions, the operating target is reached in two unit-cost steps. Removing an action, resource, or sufficient budget produces the stated exclusions.

For a real assembly or undertaking, the further work concerns the correspondence. Identify actual components, admissible actions, resources, observations, and the criterion for a completed arrangement or successful operation. Establish that the modeled transitions can be implemented.

A description of a final whole can guide that process. A typed output can organize its records. A mathematical path can expose the necessary order and conditions. Each contributes something specific; the physical or practical realization still needs its own support.

This also leaves room for capabilities gained through information or organization. A better report can enable a policy without adding physical action choices. A new connection can make an existing operation accessible. The comparison must identify what changed and what task now succeeds.

<a name="section-120-8"></a>

## 120.8 Define the Robustness Sought Before Widening the Claim

The preceding stability results retain their scopes. A stable orbit can attract radius without restoring phase. Attraction for each fixed gain can coexist with no uniform recovery time over an entire parameter range. Continuing disturbances can leave a bounded residual error.

For a proposed application, choose the target feature and permitted perturbations before asking for stronger recovery. State the metric, clock, parameter margins, and performance tolerance. If the required bound fails under the existing assumptions, decide which assumption or requirement can legitimately change.

For example, the scalar family acquires a uniform decay estimate after a fixed margin from the gain boundary is supplied. A phase-restoration task would need a model that controls the phase difference left free by the original cycle dynamics.

These are directions for further modeling and testing. The result sought should be stated closely enough that a proof or observation can support it, or a counterexample can show why another formulation is needed.

<a name="section-120-9"></a>

## 120.9 Keep the Next Investigation Concrete

A useful open-question record includes a bounded subject, intended answer or construction, known results, proposed assumptions, and a success criterion. It also identifies what would count against the proposal and which evidence or operation is presently missing.

Choose a tractable case where it can clarify the larger question. A finite comparison may settle an admission or recovery issue before a more elaborate model is justified. Other subjects may require direct observation or further source reading first. The order should respond to the actual uncertainty.

Preserve unresolved alternatives when available evidence does not discriminate them. Keep excluded claims with their decisive witnesses. When a new result changes the question, record the transition so that later work can recover why the inquiry moved.

Progress can take the form of a theorem, a construction, a better observation, a corrected assumption, or a more informative question. A result can be both settled within its scope and generative of another investigation.

<a name="section-120-10"></a>

## 120.10 Carry the Inquiry Forward

This part has examined composition through operations, linked variation, reciprocal structure, typed outcomes, retained distinctions, available tasks, formation, and recovery. Their connections become useful when the relevant domains, rules, observations, and processes remain visible.

The questions now available are more discriminating than the broad assertion that a whole emerges from its contributors. They ask what the whole does, what it preserves, how it can be reached, and which comparison establishes the claimed development.

Those questions remain open to the subject. A new context can require another representation, reveal an omitted constraint, or supply an interaction the initial model did not contain. The established results provide tools for that encounter and conditions against which proposed transfers can be checked.\[120\]

Part XII, A Living Method of Inquiry, begins with [Chapter 121](chapter-121.md), From Vocabulary to a Method of Inquiry. It assembles these practices into a reusable investigation while retaining the judgment needed to choose, revise, or depart from a particular sequence.

SOURCE NOTE

\[120\] The inventory summarizes conditional results developed in Chapters 111–119. The task-family equivalence criterion returns to §49.10; the two-bit report counts follow from the displayed classes and their required distinctions. The questions about transfer, implementation, and robustness are scoped research and design questions, not claims that corresponding problems are unsolved throughout a discipline. This chapter introduces no new empirical finding or physical formation result. It distinguishes completed conditional proofs from unsettled applications and supplies the transition to the method developed in Part XII.
