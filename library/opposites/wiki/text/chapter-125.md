[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 945](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=945) · [Previous](chapter-124.md) · [Next](chapter-126.md)

# CHAPTER 125 A Worked Physical Analysis

Equal opposite charges have zero total charge. That statement leaves open what their field does at a selected point, what potential is assigned there, and what holds the charges in place. A worked analysis can keep these questions connected while giving each its own calculation.

Use EX13, the configuration introduced in [Chapter 1](chapter-1.md) and developed in [Chapter 31](chapter-31.md). The present inquiry carries it through question choice, representation, classification, calculation, transformation, assessment, and a proposed abstraction. Its central question is bounded: what does cancellation establish for this pair, and which additional information determines the midpoint field?

<a name="section-125-1"></a>

## 125.1 Fix the Configuration and the Question

Place a point source with charge $+q$ at $+a \mathbf e_{x}$ and a point source with charge $-q$ at $-a \mathbf e_{x}$, with $q,a>0$. Here $\mathbf e_{x}$ is a unit vector along a fixed Cartesian axis. The separation is $2a$; the origin is their midpoint.

Work in vacuum with $k_{e}=1/(4\pi \varepsilon_{0})$. Hold both sources fixed by ideal external constraints. Include no additional electric sources. Evaluate the field and potential away from the two source points, and choose potential zero at infinity.

The source charges, their positions, the observation point, and the constraints are distinct entries. The origin is not another source charge. Specifying where a field is evaluated does not add a charged particle there.

The desired result is a calculation under this model. Applying it to an apparatus would additionally require grounds for treating the apparatus as an adequate instance. The calculation can be complete while that application remains untested.

<a name="section-125-2"></a>

## 125.2 Classify the Relations Without Merging Their Objects

Several contrasts coexist in the same configuration:

| Objects compared                                           | Relation in this model              | Relevant qualification                       |
|------------------------------------------------------------|-------------------------------------|----------------------------------------------|
| Source values $+q$ and $-q$                                | Additive inverses                   | Charge values share one unit and sum to zero |
| Position vectors $+a \mathbf e_{x}$ and $-a \mathbf e_{x}$ | Opposite vectors                    | The stated origin supplies their reference   |
| Two midpoint field contributions                           | Equal vectors in the same direction | Their sum is nonzero                         |
| Mutual forces on the two sources                           | Equal and opposite vectors          | The forces act on different sources          |

The first two rows identify oppositions in specified respects. The third shows that opposite source values need not produce opposite effects at the selected observation point. The fourth concerns a force pair, with different recipients.

The word opposite therefore does not supply the calculation. It directs attention to a relation whose consequences depend on geometry, the relevant law, and the quantity being combined.

<a name="section-125-3"></a>

## 125.3 Calculate the Vector Field

For a point charge $q_{i}$ at position $\mathbf r_{i}$, the electric-field contribution at $\mathbf r$ is $k_{e} q_{i}(\mathbf r-\mathbf r_{i})/|\mathbf r-\mathbf r_{i}|^{3}$. Superposition adds these vector contributions.\[1\] Applying that law to the two fixed sources gives

$$
\mathbf E(\mathbf r)=k_eq\left[
\frac{\mathbf r-a\mathbf e_x}{|\mathbf r-a\mathbf e_x|^3}
-\frac{\mathbf r+a\mathbf e_x}{|\mathbf r+a\mathbf e_x|^3}
\right].
$$

This expression retains the signed charges and each displacement from source to observation point. At the origin, both source distances are $a$.

The positive source’s contribution points away from $+a \mathbf e_{x}$, toward the negative $x$-direction. The negative source’s contribution points toward $-a \mathbf e_{x}$, also in the negative $x$-direction. Hence

$$
\mathbf E_+(0)=-\frac{k_eq}{a^2}\mathbf e_x,\qquad
\mathbf E_-(0)=-\frac{k_eq}{a^2}\mathbf e_x,\qquad
\mathbf E(0)=-\frac{2k_eq}{a^2}\mathbf e_x.
$$

The contributions reinforce at the midpoint. Their common direction follows from combining source sign with spatial displacement. Retaining only the charge sum would discard the displacement information used in this calculation.

In SI units, charge is measured in coulombs, $a$ in meters, and $k_{e}$ in N·m²/C². The field expression consequently has units N/C.

<!-- FIGURE_INSERT_BEGIN 96 -->

<a name="figure-96"></a>

### Figure 96. Opposite charges: canceling scalar, reinforcing field

<img src="../images/plate-96.svg" alt="Figure 96. Opposite charges: canceling scalar, reinforcing field. The full reading and scope follow this plate.">

Fix $+q$ at $+a\mathbf e_x$ and $-q$ at $-a\mathbf e_x$. The origin is an observation point, not a third charge.

**Reading the figure.** At the midpoint, the field of the positive charge points away from that charge and the field of the negative charge points toward that charge. Both contributions therefore point left and add, while the two scalar potential contributions cancel.

**Scope.** [Chapter 125](chapter-125.md): ideal fixed point charges in vacuum, Coulomb electrostatics, zero reference potential at infinity. Does not imply source-charge motion or an additional midpoint charge.

\[Drawing: see [Figure 96](chapter-125.md#figure-96) in the PDF.\]

<!-- FIGURE_INSERT_END 96 -->

<a name="section-125-4"></a>

## 125.4 Calculate the Potential and Check Its Spatial Change

With the chosen reference, a point charge contributes $k_{e} q_{i}/|\mathbf r-\mathbf r_{i}|$ to the scalar potential. Potentials add as scalars; the field is related to their spatial variation by $\mathbf E=-\nabla\varphi$.\[7\] Here,

$$
\varphi(\mathbf r)=k_eq\left[
\frac{1}{|\mathbf r-a\mathbf e_x|}
-\frac{1}{|\mathbf r+a\mathbf e_x|}
\right].
$$

The midpoint contributions cancel:

$$
\varphi(0)=\frac{k_eq}{a}-\frac{k_eq}{a}=0,\qquad
Q_{\mathrm{total}}=q-q=0.
$$

Potential and charge total are different quantities. Potential has units J/C, or volts. Their zero values coexist with the nonzero field already calculated.

The field-potential relation provides a check. Along the $x$-axis between the sources, where $|x|<a$,

$$
\varphi(x,0,0)=\frac{2k_eqx}{a^2-x^2},\qquad
E_x(0)=-\left.\frac{d\varphi(x,0,0)}{dx}\right|_{x=0}
=-\frac{2k_eq}{a^2}.
$$

The potential is zero at the midpoint and has a nonzero slope there. Its value at one point does not determine that slope.

This distinction concerns retained information. The potential function contains field information through its spatial derivatives. Compressing it to the single number $\varphi(0)$ loses that information. Changing the potential reference by an additive constant changes neither its derivatives nor the field.

<a name="section-125-5"></a>

## 125.5 Account for the Fixed-Source Constraints

Concepts · [Force](appendix-i.md#term-force)

The two sources attract. To calculate the force on either one, use the field of the other source, excluding its own contribution. Their separation is $2a$, so Coulomb’s law gives\[1\]

$$
\mathbf F_+=-\frac{k_eq^2}{4a^2}\mathbf e_x,\qquad
\mathbf F_-=\frac{k_eq^2}{4a^2}\mathbf e_x.
$$

The mutual forces sum to zero when both recipients are included. Each individual force is nonzero. A zero resultant for the internal pair therefore does not establish that either source can remain fixed without support.

The ideal constraints supply the opposing force required at each source. They are part of the configuration’s specification. An actual support arrangement would need its own assessment, including any effects omitted from the idealization.

A release question changes the inquiry. The fixed-source calculation supplies the initial electrostatic comparison, while a trajectory requires masses, initial velocities, available forces, and a justified dynamical model. Keeping the old field unchanged after changing the source positions would abandon the spatial dependence of the stated law.

<a name="section-125-6"></a>

## 125.6 Test Transformations While Retaining the Observation Rule

Let $E_{*}=2k_e q/a^{2}$ denote the original positive midpoint field magnitude. Keep the Cartesian axes fixed when comparing the following configurations:

| Transformation                                                                   | Observation point after transformation | Field there               |
|----------------------------------------------------------------------------------|----------------------------------------|---------------------------|
| Move the same signed sources from $\pm a \mathbf e_{x}$ to $\pm2a \mathbf e_{x}$ | Origin                                 | $-(E_{*}/4)\mathbf e_{x}$ |
| Exchange which signed source occupies each original position                     | Origin                                 | $+E_{*}\mathbf e_{x}$     |
| Rotate the entire pair by 90° so $\mathbf e_{x}$ maps to $\mathbf e_{y}$         | Origin                                 | $-E_{*}\mathbf e_{y}$     |
| Translate both sources and the observation point by the same vector $\mathbf d$  | $\mathbf d$                            | $-E_{*}\mathbf e_{x}$     |

Every row retains zero total charge and zero potential at the stated midpoint under the same reference convention. Their field results differ according to the transformation.

The first changes distances and reduces magnitude. The second reverses the field direction. The third rotates the field while preserving its magnitude. In the fourth, every source-to-observer displacement remains unchanged, so the field vector is unchanged.

Translating the sources while keeping the observation point fixed would be another comparison. So would changing coordinates while leaving the physical configuration in place. The transformation record must identify which objects and references move.

Reflecting both source positions through the origin while carrying each signed charge with it gives the second row. Merely changing the sources’ names leaves the original field unchanged.

A further comparison keeps the sources fixed and evaluates the original functions at opposite observation points. Substitution gives $\varphi(-\mathbf r)=-\varphi(\mathbf r)$ and $\mathbf E(-\mathbf r)=\mathbf E(\mathbf r)$, with vector components compared in the fixed axes. These identities concern the original spatial fields. They do not describe the different field obtained by actively reflecting the source arrangement.

The source positions remain externally fixed in each static comparison. A transformation between descriptions or prescribed configurations does not itself supply a process for physically moving the sources.

<!-- FIGURE_INSERT_BEGIN 97 -->

<a name="figure-97"></a>

### Figure 97. One canceled charge total, four different field results

<img src="../images/plate-97.svg" alt="Figure 97. One canceled charge total, four different field results. The full reading and scope follow this plate.">

Every configuration has total charge zero and midpoint potential zero. Changing the source geometry or charge assignment nevertheless changes the measured midpoint field. $$ E_*:=\frac{2k_eq}{a^2}>0,\qquad Q_{\mathrm{total}}=0,\qquad\varphi(O)=0. $$

**Reading the figure.** Opposite source values cancel as a scalar total. Their vector-field contributions depend on source positions, observation point, and charge assignment. The four transformations preserve zero total charge but not the same midpoint field vector.

**Scope.** Chapter 125.3–125.6, the ideal fixed point-charge model in vacuum; $k_e=1/(4\pi\varepsilon_0)$, $q,a>0$. The origin is the observation point, not another charge. The diagrams do not model support forces, source motion, or an apparatus.

\[Drawing: see [Figure 97](chapter-125.md#figure-97) in the PDF.\]

<!-- FIGURE_INSERT_END 97 -->

<a name="section-125-7"></a>

## 125.7 Assess What the Model and Report Establish

The source laws and declared geometry establish the displayed results within the point-source vacuum model. Their applicability to a particular arrangement is a further question.

Examine the assumptions on which the intended accuracy depends: source geometry, the adequacy of the point-charge description, the surrounding medium, additional sources, support conditions, and the observation location. The specified domain excludes the source points, where the displayed expressions are undefined.

The requirement $a>0$ also keeps the sources distinct. Substituting $a=0$ into the midpoint formulas would violate their domain. A different limiting or coincident-source question needs a formulation that handles that change explicitly.

The report must fit the task. Total charge alone cannot recover the midpoint field between the original configuration and its doubled-separation version. Both totals are zero, while the field magnitudes differ. A midpoint-potential report also returns zero in both and loses the same distinction.

For the original bounded question, these controls are decisive. The pair’s charge total cancels; its midpoint potential cancels; its midpoint field contributions reinforce. A claim about cancellation must name which of these operations and quantities it concerns.

<a name="section-125-8"></a>

## 125.8 Extract a Precise Mathematical Pattern

A useful abstraction retains the signed source values and a specified linear readout. Order the sources so $q_{1}=q$ at $+a \mathbf e_{x}$ and $q_{2}=-q$ at $-a \mathbf e_{x}$. For scalar weights $w_{1},w_{2}$,

$$
L_w=w_1q_1+w_2q_2=q(w_1-w_2).
$$

For this nonzero $q$, cancellation occurs exactly when the weights agree. The physical quantities provide three realizations:

| Readout                         | $(w_{1},w_{2})$               | Result          |
|---------------------------------|-------------------------------|-----------------|
| Total charge                    | $(1,1)$                       | 0               |
| Midpoint potential              | $(k_{e}/a,k_{e}/a)$           | 0               |
| Midpoint $x$-component of field | $(-k_{e}/a^{2},+k_{e}/a^{2})$ | $-2k_e q/a^{2}$ |

The weights have the units appropriate to their respective readouts. They are not interchangeable coefficients for one physical quantity.

This abstraction identifies why opposite source values sometimes cancel and sometimes do not. Equal weights cancel the pair. The midpoint field component uses unequal weights supplied by the geometry and law.

The abstraction also states its limits. It concerns an additive scalar readout with the declared coefficients. A vector report requires component information or vector-valued weights. A nonlinear receiving process requires its actual rule.

<a name="section-125-9"></a>

## 125.9 Test the Receiving Conditions of a Proposed Transfer

Consider a separate mathematical signal model with two inputs measured in one common unit. Declare an ideal linear mixer $M(s_{1},s_{2})=2s_1+s_{2}$, with dimensionless gains two and one.

For inputs $s_{1}=v$ and $s_{2}=-v$, the unweighted sum is zero while the mixer output is $v$. At $v\ne0$, the weighted output is nonzero. The weighted-sum pattern transfers because the receiving model explicitly supplies common input units, additive combination, and the required unequal coefficients.

This construction establishes the algebraic result. The gains were declared in the receiving model; they were not derived from Coulomb’s law. An actual device would need grounds for the proposed input variables, gains, and linearity over the range in question.

A proposed mapping from speaking and listening to positive and negative charge has a different status. The activity labels alone supply neither signed magnitudes in a common unit nor a field law, spatial weights, or a linear response. EX19’s assignments therefore do not support an electrostatic calculation merely because the predicates are contrasted.

The source case can suggest a question about weighted effects. A demonstrated receiving-domain result requires the corresponding definitions, operations, and grounds.

<a name="section-125-10"></a>

## 125.10 Preserve the Completed Analysis and Its Next Questions

The case record can retain a compact chain: a bounded cancellation question; fixed signed sources and geometry; identified physical laws; separate field, potential, and force calculations; transformations with stated observation rules; and a weighted-readout abstraction with tested receiving conditions.

Its calculations are deductions under the model. The support arrangement and point-source idealization are assumptions. Application to an apparatus, physical relocation of the sources, released-source dynamics, and implementation of a receiving device remain distinct tasks.

The analysis has answered the original question without requiring all of those further tasks to be completed. It also identifies what another inquiry would have to add.\[125\]

[Chapter 126](chapter-126.md), A Worked Semantic Analysis, follows the four-cue speaking/listening case through the method. It will retain the fixed carrier and explicit assignments while distinguishing extensional classification, role converse, action compatibility, and the effects of changing the carrier.

SOURCE NOTE

\[125\] The physical laws are those identified in notes \[1\] and \[7\]: OpenStax, University Physics Volume 2, sections 5.3–5.4 and 7.3–7.4. The official sections were rechecked for Coulomb force, vector superposition, point-charge potential, the potential reference, and $\mathbf E=-\nabla\varphi$. EX13 fixes the configuration; the axis derivative, transformation comparisons, and weighted-readout comparison are deductions under it. The ideal signal mixer is a separate declared mathematical construction. No apparatus experiment, physical support design, moving-source solution, or empirical cross-domain mechanism is claimed.
