[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 960](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=960) · [Previous](chapter-126.md) · [Next](chapter-128.md)

# CHAPTER 127 Transferring Patterns Between Domains

A pattern noticed in one subject can suggest a useful question in another. The transfer becomes assessable when it identifies the source structure, the receiving question, the interpretation map, and the conditions needed for the proposed conclusion.

The physical and semantic cases supply immediate tests. Opposite charge values, complementary predicate extensions, and a constrained minimum can each support exact mathematical comparisons. The comparison must retain the particular operation or task that gives the pattern its meaning.

This chapter develops one limited operation correspondence, tests its failure outside that scope, and then carries a fixed-flux minimum into a separately declared control problem. The examples distinguish what a mapping proves from what an application still needs.

<a name="section-127-1"></a>

## 127.1 Begin with the Receiving Question

Choose the receiving question before deciding how much of the source to import. A comparison about classification needs different information from one about dynamics, control, or cost.

For example, “Can this predicate pair be represented by a sign-reversal operation?” asks about an algebraic correspondence. “Do these activities exert opposing effects?” needs a receiving observable and a supported rule of interaction. The first answer does not supply the second.

Likewise, a source minimum can suggest an optimization problem elsewhere. The receiving inquiry must identify what is held fixed, which candidates are admitted, and what cost is being minimized. Preserving only the shape of a successful source solution would leave those requirements unchecked.

A useful transfer is selective. It retains the structure needed by the question and records the source features that have no established counterpart.

<a name="section-127-2"></a>

## 127.2 Write the Interpretation Map and Its Obligations

[Chapter 29](chapter-29.md) distinguished preservation, reverse inference, and exact equivalence for selected structure. Those distinctions guide a transfer record:

| Source feature        | Receiving counterpart to identify           | Required check                                             |
|-----------------------|---------------------------------------------|------------------------------------------------------------|
| Objects and variables | Typed participants, states, or quantities   | The interpretation is defined on the cases being used      |
| Relation or operation | A specified receiving relation or operation | The claimed preservation equation or implication holds     |
| Admissible cases      | Receiving constraints and boundaries        | The mapped candidates satisfy the receiving requirements   |
| Observation or answer | The receiving output sought                 | The map preserves the distinctions that answer needs       |
| Evaluation            | Receiving criteria, units, and cost         | The proposed ranking follows under the declared conversion |

If operations are composed, test the relevant compositions as well as isolated examples. If an inference must run backward, a forward preservation statement is insufficient. If a minimum is to transfer globally, comparing only a selected image inside a larger receiving class may leave better candidates unexamined.

The map therefore needs a stated scope. It may preserve one operation exactly while omitting geometry, dynamics, or valuation. Those omissions become consequential when the question changes.

<a name="section-127-3"></a>

## 127.3 Test Sign Reversal Against Predicate Complement

Take the two source charge values $q$ and $-q$ from EX13, with $q>0$. On this two-element value carrier, define sign reversal $N(c)=-c$.

For EX19 at cue $t$, propose an interpretation $H_{t}(q)=S_{t}$ and $H_{t}(-q)=L_{t}$. The receiving operation is complement $C_{X}(A)=X\setminus A$ on the fixed carrier $X=\{\text{Mira},\text{Sol}\}$. Operation preservation requires

$$
H_t\circ N=C_X\circ H_t.
$$

At cue one, $S_{1}=\{\text{Mira}\}$ and $L_{1}=\{\text{Sol}\}$. The equation holds for both source values: reversing sign corresponds to taking the complement of the assigned extension.

At cue two, $S_{2} = L_{2}=X$. Now $H_{2}(N(q))=X$, while $C_{X}(H_{2}(q))=\varnothing$. The proposed operation correspondence fails. Cues three and four fail the same complement test for their own explicit assignments.

The success at cue one is exact for this operation on these two values and their assigned images. It supplies no electric-field law for the activities. Charge addition, positions, field contributions, and communicative effects have not been mapped by this test.

A familiar contrast can therefore support a precise local correspondence without supporting its extension to every context.

<a name="section-127-4"></a>

## 127.4 Preserve the Question When Strengthening the Claim

The failure above identifies what would need to change. Restricting the claim to cue one preserves the established result. Replacing the activity assignments or redefining the receiving operation creates another construction that needs its own test.

Changing the carrier also matters. Chapter 126’s Rao extension showed that coverage of the original participant set need not become coverage of an enlarged one. A map into part of a receiving carrier does not automatically establish a claim about its entirety.

Evaluation introduces a further obligation. A map preserving a relation can change distances or costs. A copied feasible solution need not be optimal, and a copied optimum need not remain feasible after a new constraint is added.

We can make these obligations constructive by choosing a source theorem with an explicit admissible class and cost, then defining a receiving problem that actually retains them.

<a name="section-127-5"></a>

## 127.5 Identify the Source Minimum and Its Conditions

Use EX14’s steady, fully developed flow between stationary no-slip plates $y=\pm h$. In [Chapter 80](chapter-80.md), the one-dimensional fixed-flux comparison held $h>0$, viscosity $\mu>0$, and prescribed flux per unit width $J_{0}>0$ fixed.

Admit real profiles $U$ that are absolutely continuous, have square-integrable derivatives, vanish at both plates, and satisfy $\int U\,dy=J_{0}$. The comparison permits local negative values. Its candidates need not all solve one prescribed pressure-driven momentum equation.

The unique minimizing profile and its cost identity are

$$
U_*(y)=\frac{3J_0}{4h^3}(h^2-y^2),\qquad
\mathcal D[U]-\mathcal D[U_*]
=\mu\int_{-h}^{h}(U'-U_*')^2\,dy\ge0,
$$

where $\mathcal D[U]=\mu\int(U')^{2}\,dy$. The identity follows by expanding the square and integrating the cross term by parts. Zero endpoint variations and zero change in total flux eliminate that term.

Equality forces $U-U_{*}$ to be a constant with zero endpoint values, hence zero. This proves the global minimum in the stated class.

The transferable theorem concerns that constrained quadratic comparison. It does not assert that every fluid trajectory minimizes every possible cost.

<!-- FIGURE_INSERT_BEGIN 99 -->

<a name="figure-99"></a>

### Figure 99. An exact transfer can fail under an added bound

<img src="../images/plate-99.svg" alt="Figure 99. An exact transfer can fail under an added bound. The full reading and scope follow this plate.">

A fixed-flux quadratic minimum maps bijectively to a declared control problem. The transferred control is globally optimal *before* the receiving problem adds an amplitude ceiling. $$ v_*(t)=6t(1-t),\qquad \int_0^1 v_*(t)\,dt=1,\qquad \max v_*=\frac32. $$

**Reading the figure.** Both functions meet the endpoints and have integral one. The source minimum, transferred into the unbounded receiving class, has peak $3/2$ and violates the new ceiling. The alternative meets the ceiling but is not asserted to minimize the restricted cost.

**Scope.** Chapter 127.5–127.8. Receiving system $\dot z=v$, $z(0)=0$, $z(1)=1$; absolutely continuous inputs with square-integrable derivatives, $v(0)=v(1)=0$, cost $\int_0^1\dot v^2dt$. The map preserves rankings in the original class, not after an untransported constraint is added.

\[Drawing: see [Figure 99](chapter-127.md#figure-99) in the PDF.\]

<!-- FIGURE_INSERT_END 99 -->

<a name="section-127-6"></a>

## 127.6 Construct a Receiving Control Problem

Declare a separate mathematical system $\dot{z}=v$ on $0\leq t\leq T$, with $T>0$, $z(0)=0$, and desired total change $z(T)=W>0$. The input $v$ is absolutely continuous, has square-integrable derivative, and satisfies $v(0)=v(T)=0$.

There is no amplitude or input-rate bound in this first receiving problem. Signed inputs are allowed. Minimize the assigned input-change cost $\mathcal J[v]=\int_{0}^{T}\dot{v}^{2}\,dt$. This is a definition of the receiving comparison, not a physical energy law inherited from the fluid.

**[Definition 127.6.1](chapter-127.md#section-127-6).** Define the profile map by

$$
y(t)=\frac{2h}{T}t-h,\qquad
v(t)=A\,U(y(t)),\qquad
A=\frac{2hW}{TJ_0}>0.
$$

The constant $A$ supplies the appropriate conversion between source velocity and receiving input units. The source’s spatial coordinate becomes an index along receiving time; the map does not identify fluid evolution with the control system’s dynamics.

The endpoint conditions correspond directly. Changing variables also gives

$$
\int_0^T v(t)\,dt=W,\qquad
\mathcal J[v]
=\int_0^T\dot v(t)^2\,dt
=\frac{2hA^2}{\mu T}\,\mathcal D[U].
$$

Thus admissibility is preserved and cost changes by a positive constant factor. The inverse is $U(y)=v(T(y+h)/(2h))/A$. It returns every admitted receiving input to an admitted source profile with flux $J_{0}$.

The correspondence covers the entire two declared comparison classes. It does more than map one attractive candidate to another.

<a name="section-127-7"></a>

## 127.7 Carry the Minimum Through the Verified Map

**[Result 127.7.1](chapter-127.md#section-127-7).** The positive cost factor preserves every cost ranking. The bijection ensures that no receiving candidate lies outside the comparison. Consequently the image of $U_{*}$ is the unique receiving minimizer:

$$
v_*(t)=\frac{6W}{T^3}t(T-t),\qquad
\mathcal J[v_*]=\frac{12W^2}{T^3}.
$$

Its integral is $W$, and its endpoints vanish. The state trajectory is $z_{*}(t)=W[3(t/T)^{2}-2(t/T)^{3}]$, which starts at zero and reaches $W$ at time $T$.

This is an exact mathematical transfer for the specified task. It relies on matching the admissible classes, boundary conditions, integral constraint, derivative regularity, and quadratic objective.

It does not say that a real actuator has unlimited input range or that this assigned cost measures everything important about using it. Such application claims would require the receiving system’s own evidence and constraints.

The result also does not transfer the source fluid’s mechanism. Viscous dissipation and the receiver’s assigned input-change cost remain different quantities whose mathematical rankings correspond under the map.

<a name="section-127-8"></a>

## 127.8 Add a Constraint and Test the Transferred Candidate Again

Use normalized units with $T=W=1$. The transferred optimum is $v_{*}(t)=6t(1-t)$, whose peak is 3/2.

Now add the receiving amplitude bound $0\leq v\leq4/3$. The copied optimum violates it. The earlier proof remains valid for the unbounded receiving class; its candidate is inadmissible in this revised problem.

The revised task is nevertheless feasible. One input satisfying its endpoints, integral, and amplitude bound is

$$
\widetilde v(t)=
\begin{cases}
16t/3,&0\le t\le1/4,\\
4/3,&1/4\le t\le3/4,\\
16(1-t)/3,&3/4\le t\le1.
\end{cases}
$$

The two ramps and central plateau have total area one. This continuous piecewise linear input is absolutely continuous with square-integrable derivative. Its cost is 128/9; it is offered as a feasibility witness, not as the revised optimum.

The broken condition is identifiable: the original profile correspondence did not retain this additional amplitude constraint. Solving the constrained optimization requires a new argument or a corresponding constraint and analysis on the source side.

The example separates a failed extension of a transfer from a failure of the original theorem. It also shows why checking a candidate’s output alone is insufficient when the receiving task adds path or input constraints.

<a name="section-127-9"></a>

## 127.9 Keep Mathematical Structure and Subject Evidence Distinct

The examples support several kinds of outcome:

| Status                               | What has been established                                                                 | What further application needs                                       |
|--------------------------------------|-------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| Heuristic resemblance                | A comparison suggests a question or candidate mapping                                     | Defined receiving objects, relations, and tests                      |
| Declared mathematical correspondence | A proved result transfers within the specified models                                     | Grounds for representing the intended subject by the receiving model |
| Tested subject application           | Evidence supports the receiving variables, rules, and selected result in a stated setting | Its uncertainty, coverage, and conditions for continued use          |

A mathematical proof is sufficient evidence for its conditional mathematical conclusion. An empirical application adds a different question: do the receiving definitions and assumptions describe the subject adequately?

The distinction allows useful invention. A suggested analogy can lead to a new model whose properties are worth proving. Its application can then be investigated without treating the original resemblance as an observation of a common mechanism.

Evaluation also remains local to the receiving purpose. A cost-preserving map between two assigned functionals does not determine whether either functional represents the interests, losses, or constraints that matter in an actual decision.

<a name="section-127-10"></a>

## 127.10 Retain the Successful Correspondence and Its Failures

A transfer record should preserve the source theorem, receiving question, interpretation map, admitted cases, relevant operations, criteria, and proof or test. It should identify which claim succeeded, where an extension failed, and what evidence remains missing.

The sign-complement comparison succeeds at one cue and fails at another. The profile map carries a global constrained minimum into a declared control problem. An added amplitude bound then excludes the transferred candidate while leaving other inputs feasible.

These outcomes give different next tasks. One may restrict a correspondence, revise an interpretation, add a receiving constraint, or investigate the subject more closely. The useful result is the tested scope of the transfer.\[127\]

[Chapter 128](chapter-128.md), Alternative Models and the Limits of the Lens, asks whether another representation explains or supports the task more effectively, and what would justify revising the oppositional account itself.

SOURCE NOTE

\[127\] The preservation tests return to [Chapter 29](chapter-29.md). The sign values come from EX13; the cue-indexed complement tests use EX19 and [Chapter 126](chapter-126.md). EX14 and [Chapter 80](chapter-80.md) supply the proved fixed-flux minimum and its admissible function class. The affine spatial-to-temporal profile map, receiving integrator problem, resulting optimum, and amplitude-bound counterexample are explicit mathematical constructions developed here. No general fluid-to-behavior mechanism, actual actuator performance, or empirical effectiveness claim is inferred.
