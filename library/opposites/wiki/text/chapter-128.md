[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 967](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=967) · [Previous](chapter-127.md) · [Next](chapter-129.md)

# CHAPTER 128 Alternative Models and the Limits of the Lens

An account earns its place through what it helps the inquiry distinguish, explain, predict, construct, or do. Its usefulness cannot be established merely by finding a way to describe every case in its vocabulary.

The oppositional lens therefore belongs among the objects of examination. We can compare its results with another representation, identify what it omits, and ask whether a simpler account answers the question with adequate grounds. A failed comparison may require another observable, another model, or a different way of approaching the subject.

This chapter uses EX05 and EX19 to make those choices concrete. It also considers a small cycle that resists one particular opposition template, while remaining available for investigation on its own terms.

<a name="section-128-1"></a>

## 128.1 Compare Accounts Against One Stated Task

Begin with the same question, admitted cases, evidence, time convention, and success criterion. Otherwise the comparison may reward an account for quietly solving a different problem.

A report sufficient for deciding whether an error changes sign may be insufficient for deciding whether its magnitude decreases. A table adequate for classifying stipulated memberships may supply no explanation of why an actual person acted. A map that displays a route may omit whether the participant can execute it.

A numerical account can express an opposition, and an oppositional account can include causal structure. Those descriptions alone do not select a preferred model. Compare their actual variables, assumptions, predictions, and demands on the evidence.

State what the richer account adds. Additional detail is useful when it preserves a consequential distinction, supports another needed answer, or makes a claim more testable. A larger vocabulary is not itself such a result.

<a name="section-128-2"></a>

## 128.2 Distinguish Three Kinds of Alternative

Alternative accounts can differ in importantly different ways:

| Comparison           | Example                                                                         | Appropriate test                                                   |
|----------------------|---------------------------------------------------------------------------------|--------------------------------------------------------------------|
| Equivalent encodings | EX19’s two predicate extensions and its four occupancy regions                  | Recover each record from the other under the same carrier and cues |
| Partial reports      | EX05’s sign and magnitude reports                                               | Check which target answers each report preserves                   |
| Competing claims     | Two candidate gains, or a fixed-role claim confronted with changing assignments | Identify a case or observation on which their conclusions differ   |

Equivalent encodings need not compete over which is true. Their practical differences can concern readability, calculation, or the effort required to maintain them.

Partial reports can each be exact for their own questions. Their comparison concerns sufficiency for the selected task.

Competing claims require grounds for accepting, rejecting, or retaining them. A disagreement about a proposed transition law cannot be settled by drawing its variables in another format.

<a name="section-128-3"></a>

## 128.3 Let the Magnitude Question Select Its Representation

For EX05, retain the real update with $a>0$. Its sign and magnitude reports have exact updates:

$$
\begin{aligned}
e_{n+1}&=-ae_n,\qquad a>0,\\
s_{n+1}&=-s_n,\qquad s_n=\operatorname{sign}(e_n),\\
m_{n+1}&=a m_n,\qquad m_n=|e_n|.
\end{aligned}
$$

For a nonzero start, the sign alternates for every positive gain. The magnitude decreases, remains constant, or increases according to whether $a$ is below, equal to, or above one.

If the question concerns recovery toward zero, the magnitude recurrence directly supplies the relevant comparison. An additional description of two alternating sides does not distinguish the gain regimes.

The reports also lose different information. Initial states 1 and 2 have the same sign and different magnitudes. Initial states 1 and −1 have the same magnitude and different signs. Neither report reconstructs the other on the full real carrier.

When both answers matter, the joint report $(s,m)$ recovers $e$ through $e=sm$ for consistent sign-magnitude pairs. That is a reason to retain both coordinates. When only magnitude matters, the nonnegative scalar recurrence may be sufficient.

This choice concerns the task. It does not make the exact sign description false or establish a universal preference for smaller reports.

<a name="section-128-4"></a>

## 128.4 Use a Discriminating Comparison

Suppose the exact initial value is $e_{0}=1$ and the candidate gains are $a=1/2$ and $a=2$. Their sign sequences agree, but their first-step magnitudes differ.

Reuse Chapter 119’s declared error contract: a reported first-step magnitude lies within $\varepsilon=1/10$ of the actual value.

| Candidate gain | Predicted magnitude | Compatible reported interval |
|----------------|---------------------|------------------------------|
| 1/2            | 1/2                 | $[2/5,3/5]$                  |
| 2              | 2                   | $[19/10,21/10]$              |

These intervals are disjoint. More generally, two predictions with the same absolute error bound have disjoint compatible intervals when

$$
|m_1-m_2|>2\varepsilon.
$$

A report compatible with only one candidate excludes the other under the declared initial-value and error assumptions. A reported magnitude of 1 would fall outside both displayed intervals, challenging that combined account.

Such a result does not automatically identify the replacement law. The model family, initial condition, or error contract may need examination. An actual instrument would require grounds for its stated error bound.

The comparison also shows what would justify revising the selected lens. If magnitude determines success, collecting only sign labels cannot discriminate these candidates, even though those labels are correctly classified. The observation and its question need to change together.

<a name="section-128-5"></a>

## 128.5 Test Whether Fixed Opposing Roles Fit the Source

EX19 supplies a different comparison. Suppose a fixed-role model declares $S_{t}=\{\text{Mira}\}$ and $L_{t}=\{\text{Sol}\}$ at every cue. It matches cue one and fails at cue two, where both participants belong to both predicates, as well as at the later stipulated profiles.

The failure concerns the fixed-role proposal. A cue-indexed activity table retains the changes without assigning each person a permanent pole.

For the bounded question “Is listening the complement of speaking at every cue?”, one decisive witness can settle the answer. Mira’s membership in both predicates at cue two defeats the universal claim. A complete atlas of every region is unnecessary for that particular refutation.

Other questions need more. Asking who belongs to both predicates at each cue requires the overlap record. Asking about gaps requires the neither region. Asking whether a particular message was received requires the event information distinguished in [Chapter 126](chapter-126.md).

The appropriate account therefore depends on what must be answered and checked. A concise answer should retain its decisive grounds, rather than compressing the result into an unsupported label.

<a name="section-128-6"></a>

## 128.6 Include the Cost and Arbitrary Choices of Formalization

A formal model can make assumptions inspectable. Producing it also requires choices about carriers, units, boundaries, time resolution, variables, and relation meanings. Record which choices come from the subject and which are conventions adopted for analysis.

Renaming participants can preserve all relevant memberships. Moving a boundary can change coverage. Altering a threshold can change the report’s update properties. These choices do different work and should not be treated as equally harmless.

Compare the effort required to obtain and maintain each account: source reading, measurement, annotation, calculation, interpretation, and correction. A short formula can depend on observations that are difficult to obtain. A longer record can make the decisive witness easier to inspect.

The comparison needs a declared criterion where costs matter. Symbol count alone does not measure acquisition cost, explanatory value, or practical burden. Nor does the existence of a more detailed encoding show that its extra information serves the present task.

Formalization should remain available at the depth the question requires. Its availability does not require its continuous use.

<a name="section-128-7"></a>

## 128.7 Keep a Cycle on Its Own Terms

Consider a separate three-state construction: $T$ sends $A$ to $B$, $B$ to $C$, and $C$ to $A$. After three updates, each state returns to itself.

Try to describe every one-step update exactly by a two-state opposition flip $J(s)=1-s$ on $\{0,1\}$. A label map $h$ would need $h\circ T=J\circ h$. Applying that requirement three times gives

$$
h(A)=h(T^3(A))=J^3(h(A))=J(h(A)).
$$

But $J$ has no fixed point. The required equality is impossible. No such two-state labeling exists.

The cycle can still be represented by three directed edges. The obstruction concerns forcing its update into one two-state flip with the same clock. It is not a prohibition on using binary relations, a network, or another richer representation.

Retain the three states and their cyclic operation when those are what the question needs. A framework may be broad enough to catalog the cycle while an opposed pair adds nothing useful to its explanation.

When a phenomenon does not fit a current template, preserve the phenomenon and its conditions. The template is what must answer to the case.

<!-- FIGURE_INSERT_BEGIN 100 -->

<a name="figure-100"></a>

### Figure 100. A three-cycle cannot become an exact two-state flip

<img src="../images/plate-100.svg" alt="Figure 100. A three-cycle cannot become an exact two-state flip. The full reading and scope follow this plate.">

An exact same-clock encoding must commute with the updates. A three-state cycle and a binary flip have incompatible return structures. $$ T:A\mapsto B\mapsto C\mapsto A,\qquad J(0)=1,\quad J(1)=0. $$

**Reading the figure.** No labeling $h:\{A,B,C\}\to\{0,1\}$ preserves every one-step update as an exact binary flip. The obstruction comes from the parity of the return periods, not from any inability to draw a binary-coded network.

**Scope.** [Chapter 128.7](chapter-128.md#section-128-7), a stipulated finite dynamical system. The result excludes the precise semiconjugacy $h\circ T=J\circ h$ with the same update clock. It does not prohibit other encodings, coarser summaries, or different time scales.

\[Drawing: see [Figure 100](chapter-128.md#figure-100) in the PDF.\]

<!-- FIGURE_INSERT_END 100 -->

<a name="section-128-8"></a>

## 128.8 Diagnose the Limit Before Choosing the Revision

Several different outcomes can arise:

| Outcome                    | Decisive issue                                                       | Appropriate response                                             |
|----------------------------|----------------------------------------------------------------------|------------------------------------------------------------------|
| Contradicted claim         | An admitted witness defeats the proposed relation or prediction      | Correct the claim and revisit dependent conclusions              |
| Inadequate report          | Retained information merges cases requiring different answers        | Add the needed distinction or choose another representation      |
| Underspecified application | No justified interpretation connects the framework to the subject    | Read or investigate the subject before asserting the application |
| Disproportionate apparatus | A checked simpler account settles the task with less relevant burden | Use that account while preserving its grounds                    |

Scope should be stated before relying on it. A claim made about all four cues cannot be protected from cue two by declaring that cue outside the scope after the counterexample appears. A revised restricted claim can be useful when its change is recorded and justified.

Conversely, a framework need not be judged false because a particular task does not benefit from it. Failure of a claim, lack of an application, and unnecessary machinery call for different judgments.

A model comparison should leave these distinctions visible enough that another reader can challenge the choice.

<a name="section-128-9"></a>

## 128.9 Preserve What the Categories Leave Open

A relational map selects features. A source passage may also contain reasons, tones, exceptions, unresolved questions, or descriptions that the selected categories do not retain.

Keep access to that material where it could change the interpretation. An unclassified detail can become important later. Its absence from the current model does not establish its irrelevance to the subject.

The same applies to a participant’s account of a situation. A coded pause, disagreement, or withdrawal does not by itself determine its reason. Where that reason matters, an adequate inquiry needs grounds beyond the code.

This gives the framework a practical boundary. It can organize an investigation without replacing every form of reading, observation, participation, or judgment that the investigation requires.

The atlas can also develop. A new distinction should be assessed through the cases it clarifies and the tests it supports. Keeping an unresolved entry is preferable to assigning a confident category to make the inventory appear complete.

<a name="section-128-10"></a>

## 128.10 Make the Lens Answerable to Its Results

The comparison record should identify the task, alternatives, assumptions, required information, decisive tests, costs, and reasons for the selected account. It should also name what would justify reconsideration.

For the present examples, a task that depends on magnitude requires more than sign alternation; a changing activity record defeats fixed participant roles; and a three-state cycle resists an exact two-state flip description. Each conclusion identifies a particular limitation and a constructive next step.

The theory remains useful when its distinctions improve the inquiry and when it can recognize the need for another account. Treating the framework’s own limits as investigable is part of that usefulness.\[128\]

[Chapter 129](chapter-129.md), Teaching, Learning, and Judgment, turns to developing this capacity in practice: recognizing cases, producing and testing analyses, and judging when a particular tool is warranted.

SOURCE NOTE

\[128\] The EX05 sign and magnitude comparison returns to [Chapter 38](chapter-38.md); the bounded-error test reuses Chapter 119’s explicit model and error contract. The EX19 membership and witness comparisons use Chapters 31 and 126. The three-state cycle and impossibility of a commuting map to a two-state flip are a new mathematical control with a stated same-clock requirement. The chapter makes no empirical claim about instrument accuracy, comparative model performance, or educational effectiveness.
