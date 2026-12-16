[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 1061](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=1061) · [Previous](appendix-g.md) · [Next](appendix-i.md)

# APPENDIX H Reusable Analysis Records and Worked-Case Index

<a name="section-h-1"></a>

## H.1 Choose a record that fits the question

A reusable record leaves enough information for another reader to reconstruct the question, the admitted case, the reasoning, and the result. Its size follows the task.

A four-case classification may need one paragraph and a small table. A control guarantee needs its dynamics, available policy, observation contract, and disturbance class. A physical application needs grounds for using its model. Adding fields is useful when the added distinction can change the answer.

The forms below are aids to reconstruction. A bounded inquiry can finish without completing every possible extension. Record which conclusion is complete and what a further question would require.

Use Chapters 122–124 and 132.

<a name="section-h-2"></a>

## H.2 The compact record

| Field              | What to retain                                                                     |
|--------------------|------------------------------------------------------------------------------------|
| Question           | The claim or quantity to be settled                                                |
| Case and context   | Carrier, sorts, participants, reference, and relevant time or cue                  |
| Givens and grounds | Definitions, supplied assignments, observations, and their sources or status       |
| Test and witness   | The relation, equation, comparison, or counterexample used                         |
| Result and scope   | What follows under those conditions                                                |
| Remaining issue    | A precise unresolved question, unexamined application, or justified stopping point |

A completed compact record can read:

At cue one, ask whether speaking and listening are complementary extensions on $X=\{\text{Mira},\text{Sol}\}$. The constructed specification gives $S=\{\text{Mira}\}$, $L=\{\text{Sol}\}$, including the negative assignments. Their intersection is empty and their union is $X$, so they are complementary on this carrier at this cue. Membership is stipulated; classification is derived. A broader claim about ordinary word meanings has not been examined.

This record answers its classification question. It does not need a model of attention, message transmission, or physiology to do so.

<a name="section-h-3"></a>

## H.3 Extensions for a fuller inquiry

| Module                      | Add when it affects the answer                                                          |
|-----------------------------|-----------------------------------------------------------------------------------------|
| Question and target         | Success criterion, requested accuracy, horizon, and comparison baseline                 |
| Typed inventory             | Objects, values, predicates, relations, transformations, and their domains              |
| Configuration               | Participants, positions, context, and repeated-event identities                         |
| Constraints                 | Admissible states, resources, boundary conditions, and allowed variations               |
| Dynamics and agency         | Initial data, update or flow, available actions, and selecting policy                   |
| Observation and information | Readout, retained history, error bounds, report age, and reconstruction limits          |
| Evaluation                  | Metric, objective, welfare or ethical criterion, and whose outcomes enter               |
| Transfer                    | Source and receiving structures, correspondence, and preservation tests                 |
| Evidence                    | Definitions, derivations, finite checks, approximations, observations, and source scope |
| Continuation                | Decisive failure tests, unresolved assumptions, and the next bounded question           |

A field that is not filled should retain an intelligible status:

| Entry status                 | Meaning in the record                                                 |
|------------------------------|-----------------------------------------------------------------------|
| Stipulated or given          | A premise of the declared construction or inquiry                     |
| Observed or reported         | Identify which, with its observer or report, method, and scope        |
| Derived                      | Follows from stated premises by the supplied argument                 |
| Undetermined by the premises | More than one answer remains compatible with the retained information |
| Not examined                 | This inquiry has not assessed the field                               |
| Not applicable               | The field does not enter the declared task or model                   |

These descriptions are not interchangeable. An unexamined feedback law is not a proof that no feedback exists. An unspecified event is not a recorded non-event. An omitted dynamic model need not prevent a static calculation from being complete.

[Appendix G](appendix-g.md) supplies the result-status distinctions. The present forms retain those statuses alongside the case.

<a name="section-h-4"></a>

## H.4 Completed physical record: a fixed electrostatic pair

Concepts · [Potential](appendix-i.md#term-potential)

Record H-P1 — EX13

Question: does zero total source charge make this configuration’s field vanish, and what does zero midpoint potential establish?

Specification: place $+q$ at $+a \mathbf e_{x}$ and $-q$ at $-a \mathbf e_{x}$, with $q,a>0$. Work in vacuum, set $k_{e}=1/(4\pi \varepsilon_{0})$, hold both point sources fixed by ideal external constraints, and include no additional electric sources. Choose potential zero at infinity.

Typed inventory: the two source identities, their signed charge values, their position vectors, and the observation point are distinct entries. The observation domain is

$$
D=\mathbb R^3\setminus\{a\mathbf e_x,-a\mathbf e_x\}.
$$

The origin is an observation location, not another source. Potential $\varphi:D\to \mathbb{R}$ is scalar; field $\mathbf E:D\to \mathbb{R}^{3}$ is vector-valued.

Rule and calculation: the declared electrostatic superposition laws give

$$
\begin{aligned}
\varphi(\mathbf r)&=k_eq\left[
\frac1{|\mathbf r-a\mathbf e_x|}
-\frac1{|\mathbf r+a\mathbf e_x|}
\right],\\
\mathbf E(\mathbf r)&=k_eq\left[
\frac{\mathbf r-a\mathbf e_x}{|\mathbf r-a\mathbf e_x|^3}
-\frac{\mathbf r+a\mathbf e_x}{|\mathbf r+a\mathbf e_x|^3}
\right].
\end{aligned}
$$

At the midpoint,

$$
Q_{\mathrm{total}}=0,\qquad
\varphi(0)=0,\qquad
\mathbf E(0)=-\frac{2k_eq}{a^2}\mathbf e_x.
$$

Each midpoint field contribution points in the negative $x$-direction. Opposite source values therefore reinforce this particular vector observation. Along the intervening axis, $\varphi(x,0,0)=2k_e q x/(a^2-x^2)$; its derivative at zero checks $E_{x}(0)=-2k_{e}q/a^{2}$.

The charge total, a potential value, and a potential gradient are different reports. The full potential function retains the gradient through $\mathbf E=-\nabla\varphi$; the single number $\varphi(0)$ does not.

Constraints: each source feels the other’s nonzero attractive force:

$$
\mathbf F_+=-\frac{k_eq^2}{4a^2}\mathbf e_x,\qquad
\mathbf F_-=\frac{k_eq^2}{4a^2}\mathbf e_x.
$$

These forces have different recipients. Their zero sum does not keep each source fixed. The stipulated supports supply the corresponding opposing forces.

Units: $q$ is measured in coulombs and $a$ in meters; $k_{e}$ has units N·m²/C². $\mathbf E$ has units N/C, $\varphi$ has units J/C, and each force has units N.

Status and completed answer: the configuration and supports are model premises; the displayed values follow by substitution in the stated laws. Neutral total charge and zero midpoint potential coexist with a nonzero field. This settles the bounded calculation.

Further questions: an actual apparatus needs an adequacy assessment. Released-source trajectories need masses, initial velocities, and an appropriate evolving-source model. Those are unexamined extensions of this record.

Location and grounds: Chapters 74–75 and 125, including their physical-law source notes.

<a name="section-h-5"></a>

## H.5 Completed semantic record: four cue-indexed assignments

Record H-S1 — EX19

Question: how do the speaking and listening extensions classify at each cue, and which conclusions require the complete membership specification?

Specification: keep $X=\{\text{Mira},\text{Sol}\}$. The cues are ordered contexts, not measured durations. $S_{t}$ and $L_{t}$ are classical activity predicates on the participants at cue $t$. The construction stipulates every positive and negative membership:

| Cue | Speaking $S_{t}$  | Listening $L_{t}$ | Exclusion, coverage | Classification                 |
|-----|-------------------|-------------------|---------------------|--------------------------------|
| 1   | $\{\text{Mira}\}$ | $\{\text{Sol}\}$  | 1,1                 | Complementary extensions       |
| 2   | $X$               | $X$               | 0,1                 | Overlapping cover              |
| 3   | $\{\text{Mira}\}$ | $\{\text{Mira}\}$ | 0,0                 | Overlap and gap                |
| 4   | $\varnothing$     | $\varnothing$     | 1,0                 | Disjoint extensions with a gap |

Test: exclusion means $S_{t}\cap L_{t} = \varnothing$; coverage means $S_{t}\cup L_{t}=X$. The retained witnesses are:

| Cue | Speaking only     | Listening only   | Both              | Neither          |
|-----|-------------------|------------------|-------------------|------------------|
| 1   | $\{\text{Mira}\}$ | $\{\text{Sol}\}$ | $\varnothing$     | $\varnothing$    |
| 2   | $\varnothing$     | $\varnothing$    | $X$               | $\varnothing$    |
| 3   | $\varnothing$     | $\varnothing$    | $\{\text{Mira}\}$ | $\{\text{Sol}\}$ |
| 4   | $\varnothing$     | $\varnothing$    | $\varnothing$     | $X$              |

Every participant has one classical two-bit membership signature at each cue. The nonempty regions partition $X$. Speaking and listening themselves cover $X$ only at the first two cues.

Information control: set aside the complete key and retain only “Mira speaks and Sol listens” on this same carrier. Sol’s speaking and Mira’s listening are then unspecified. Four completions remain. All cover $X$, but only the completion excluding both additional memberships has exclusion. The two positive assertions establish coverage without establishing complementarity.

Converse control: add a separate completed-transfer premise with message $m$ and event $e$:

$$
\operatorname{Receives}(b,a,m,e)
\iff\operatorname{Sends}(a,b,m,e).
$$

This exchanges participant roles while retaining one message and event. It is not predicate complementation or a reverse transfer. The activity table alone did not establish this completed event, understanding, or agreement.

Compatibility control: a one-speaker capacity rule rejects cue two but permits cue three. A different rule forbidding each person’s overlap rejects both cues. Admissibility therefore depends on the actual rule; neither rule is supplied as a physiological law by the constructed assignments.

Carrier control: at cue two, enlarge $X$ to $X'=\{\text{Mira},\text{Sol},\text{Rao}\}$, keep the earlier memberships, and explicitly stipulate that Rao does neither activity. Coverage then fails on $X'$ while overlap remains. Saying that Rao does not speak would not establish the missing listening assignment.

Status and completed answer: memberships and comparison rules are stipulated. Regions, flags, completion possibilities, and the carrier-change result are derived. The calculation classifies these assignments, rather than assigning one permanent lexical class to the two ordinary words.

Further questions: a corpus inquiry, physiological experiment, or evaluation of communicative success would require its own identified evidence and criteria. None was conducted in this record.

Location and grounds: Chapters 31 and 126; the complete EX19 specification.

<a name="section-h-6"></a>

## H.6 Record what changed between versions

| Change                         | What must be kept distinct                               |
|--------------------------------|----------------------------------------------------------|
| New information                | An existing case becomes better known                    |
| Changed membership or state    | The represented case changes under retained definitions  |
| Changed carrier                | Cases are admitted or removed                            |
| Changed interpretation         | The predicate, reference, or classification rule changes |
| Changed constraints or actions | Feasibility or reachability changes                      |
| Changed dynamics or parameters | A different evolution must be assessed                   |

A comparison can involve several changes, but should identify them. Adding Rao and supplying Rao’s memberships is a carrier change with additional givens. Learning an unknown membership on the original carrier is another operation.

Likewise, releasing the fixed charges changes the dynamic question and its constraints. A new calculation should not silently inherit the old fixed-source continuation.

A concise revision note retains the earlier claim, the changed premise, the resulting conclusion, and any earlier conclusion that still holds within its original scope.

<!-- FIGURE_INSERT_BEGIN 112 -->

<a name="figure-112"></a>

### Figure 112. A change of carrier is not a change of membership

<img src="../images/plate-112.svg" alt="Figure 112. A change of carrier is not a change of membership. The full reading and scope follow this plate.">

In the worked speaking/listening record, the original two participants both perform both activities at cue two. Enlarge the carrier by one participant who performs neither: earlier assignments stay fixed, yet coverage changes. $$ X=\{\mathrm{Mira},\mathrm{Sol}\},\quad S=L=X,\qquad X'=X\cup\{\mathrm{Rao}\},\quad S'=S,\ L'=L. $$

**Reading the figure.** The original positive and negative assignments have not been corrected or contradicted. The comparison asks a new question on a larger universe. If Rao’s memberships were *unreported* rather than stipulated negative, the new coverage flag would instead remain undetermined.

**Scope.** Appendix H.5–H.6; constructed EX19 cue-two assignments and an explicitly enlarged carrier. Filled symbols indicate both activities; the open symbol indicates neither by stipulation. No empirical claim about actual people or communicative effectiveness is made.

\[Drawing: see [Figure 112](appendix-h.md#figure-112) in the PDF.\]

<!-- FIGURE_INSERT_END 112 -->

<a name="section-h-7"></a>

## H.7 Add dynamics or transfer only with their required structure

For a dynamic question, retain the initial state or history, the update or differential equation, the admissible actions, what selects them, the available observations, and the target being tested. The error alone does not close a delayed update; an uncertainty interval alone does not implement the controller that observes an exact state.

[Appendix F](appendix-f.md) supplies complete model contracts. A record using one should retain its actual parameter, policy, and observation conditions rather than copying only a stability interval or reserve formula.

For a transfer, identify source and receiving objects, a correspondence, the structures to preserve, and a receiving-domain test. If $h:X\to Y$ is meant to preserve an update, the relevant equation is $hF=Th$. Relation preservation and reflection require their respective directions; practical actions need corresponding admission conditions.

A shared representational pattern can guide a question without establishing a shared physical mechanism. In H-P1, replacing a spatial function by one scalar loses distinctions. In H-S1, replacing region witnesses by a class name also loses distinctions. Each loss can be tested within its own specified representation. A proposed correspondence between those subjects requires a further record.

Use Chapters 29, 46, 58–59, and 127.

<a name="section-h-8"></a>

## H.8 Worked-case index

These are selected locations where this book develops the indicated question. The index is not an exhaustive list of mentions. A shared case can contain several branches; the row points to the developed task and its conditions.

| Case                                 | Question to pursue                                                          | Selected completed uses                         | Condition to take with it                                                   |
|--------------------------------------|-----------------------------------------------------------------------------|-------------------------------------------------|-----------------------------------------------------------------------------|
| EX01 — Predicate regions             | Which exclusion and coverage conditions hold?                               | Chapters 12–14, 129                             | Fixed carrier and classical membership assignments                          |
| EX02 — Typed and joint relations     | What do pair records or projections omit?                                   | Chapters 15, 32, 43                             | Relation kinds, event identity, arity, and any chosen distribution          |
| EX03 — Six-line words                | Which states pair, remain fixed, or share an orbit?                         | Chapters 25–26, 94; [Appendix E](appendix-e.md) | Bottom-to-top encoding and the acting map or family                         |
| EX04 — Reciprocal reflection         | Which center and fixed point follow from the reciprocal rule?               | Chapters 27, 114                                | Positive domain, coefficient, units, and coordinates                        |
| EX05 — Coarse dynamics               | Does a report close exactly, and does a path have a fine realization?       | Chapters 20, 45–46                              | Total maps, fibers, observation, and retained history                       |
| EX06 — Resource repair               | Which target and repair path are available?                                 | Chapters 37, 104                                | Budget, start, target, and admitted actions                                 |
| EX07 — Attracting circle             | What recovers, and what phase information persists?                         | Chapters 53, 118                                | Positive parameters, basin, metric, and timed reference                     |
| EX08 — Phase relations               | Which locking or joint optimum is established?                              | Chapters 35, 54–55                              | Coupling law or the separately declared objective                           |
| EX09 — Support and reserve           | Can the state be captured or preserved under the specified policy?          | Chapters 56–59                                  | Full state, pressure bounds, disturbance units, and observation contract    |
| EX10 — Boolean and fuzzy structures  | Which operations and identities belong to the chosen algebra?               | Chapters 63–65                                  | Carrier, membership interpretation, and actual operation definitions        |
| EX11 — Hilbert and joint-state cases | Which lattice or joint-state distinctions survive a report?                 | Chapters 66–68                                  | Subspaces, operators, preparation, and selected measurement                 |
| EX12 — Computational cases           | What does the incrementer or finite quantum example compute?                | Chapters 69, 71–72                              | Machine rules, oracle access, output verification, and counted resource     |
| EX13 — Electrostatic pair            | What cancels, what reinforces, and what holds the sources fixed?            | Chapters 74–75, 125                             | Signed sources, geometry, field domain, reference, and supports             |
| EX14 — Channel flow                  | Which profile solves the model or minimizes the fixed-flux cost?            | Chapters 79–80, 127                             | Boundary data, viscosity, flux, and comparison class                        |
| EX15 — Vortex                        | Which circulation, pressure, or transport quantity persists?                | [Chapter 81](chapter-81.md)                     | Finite core, admitted region, viscosity, and sustaining environment         |
| EX16 — Resonator and modes           | What drive, coupling, and loss produce the response?                        | Chapters 82–83                                  | Governing operator, boundaries, mode, and readout                           |
| EX17 — Bach passages                 | Which feature is inverted, transposed, or continued?                        | Chapters 90–92                                  | Identified edition, voice, passage, and time coordinate                     |
| EX18 — Limiting products             | What remains after rates cancel or variables are normalized?                | Chapters 84–85, 113                             | Shared approach, positive forms, amplitudes, units, and approximation scope |
| EX19 — Semantic construction         | Which assignments, converse roles, and compatibility tests are established? | Chapters 31, 126                                | Carrier, cue, complete key, and any added event or rule                     |
| EX20 — Incentive comparison          | When do individual incentives differ from joint benefit?                    | [Chapter 102](chapter-102.md)                   | Stipulated payoffs, horizon, available strategies, and evaluation           |
| EX21 — Construction controls         | Does a result depend on, retain, or recover its contributors?               | Chapters 111, 116                               | Admitted input variations, output type, readout, and task                   |

Use the question column to enter a case. Use the conditions column before transporting its result. The detailed derivations and source qualifications remain at the cited locations.

<a name="section-h-9"></a>

## H.9 Completion and continuation

H-P1 completes a calculation within an ideal physical model. H-S1 completes a classification of stipulated assignments. Their applications can remain unexamined while those bounded results are settled.

Preserve the completed part, identify any live uncertainty, and state what a next inquiry would need. A record earns its usefulness by making another examination possible, including an examination that changes its conclusion.\[H1\]

SOURCE NOTE

\[H1\] The forms develop the completed method chapters and Chapter 132’s bounded-result guidance. EX13 and [Chapter 125](chapter-125.md) supply H-P1; EX19 and [Chapter 126](chapter-126.md) supply H-S1. The current shared EX01–EX21 catalog and selected completed chapter passages ground the index. Givens, derived results, undetermined questions, unexamined applications, and nonapplicable fields retain different statuses. This appendix reports no new apparatus experiment, observed conversation, full-score audit, physiological test, or general transfer mechanism.
