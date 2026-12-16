[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 385](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=385) · [Previous](chapter-54.md) · [Next](chapter-56.md)

# CHAPTER 55 Collective Order and Competing Couplings

Several oscillators can preserve a precise arrangement while their first collective alignment measure vanishes. Pairwise preferences can also conflict, so that no arrangement realizes every preferred difference. Understanding collective order therefore requires both an account of what is measured and a separate account of what the interactions permit.

This chapter develops EX08’s finite populations and three-phase objective. A collective observable describes a configuration, an objective evaluates it, and a dynamical law governs its evolution. Their connections require explicit arguments.

<a name="section-55-1"></a>

## 55.1 A Labeled Population and Its Observables

Fix a positive integer $N$ and a labeled phase tuple $\theta=(\theta_{1},\ldots,\theta_{N})$, with each angle taken modulo $2\pi$. Retain Chapter 54’s circular distance and use its maximum over the $N$ coordinates; local perturbation calculations use the Euclidean norm of phase lifts. Repeated phase values still represent different oscillators. Replacing the tuple by a set of distinct angles would discard their multiplicities.

**[Definition 55.1.1](chapter-55.md#section-55-1).** For each positive integer $m$, define

$$
Z_m(\theta)=\frac1N\sum_{j=1}^N e^{im\theta_j},\qquad
r_m(\theta)=|Z_m(\theta)|.
$$

The complex quantity retains a direction as well as a magnitude. The triangle inequality gives $0\leq r_{m}\leq1$. The familiar first alignment measure is $r_{1}$.

When $Z_{1}\ne0$, its argument is a circular mean direction. It is undefined when $Z_{1}=0$. This direction is not generally the arithmetic mean of selected real phase lifts used in [Chapter 54](chapter-54.md).

These are observables on configurations. No evolution equation, coupling graph, frequency distribution, or continuum limit has yet been specified.

<a name="section-55-2"></a>

## 55.2 What an Alignment Measure Retains

**[Result 55.2.1](chapter-55.md#section-55-2).** The equality $r_{1}=1$ holds exactly when all unit vectors $\exp(i\theta_j)$ coincide. To attain equality in the triangle inequality, their directions must agree. Thus it characterizes complete in-phase alignment modulo $2\pi$.

The equality $r_{1}=0$ instead says that their vector sum vanishes. It does not identify disorder, random phases, unequal frequencies, or absence of a stable timing pattern. Several precisely arranged groups can cancel in that sum.

A common phase shift $\alpha$ multiplies $Z_{m}$ by $\exp(im\alpha)$ and leaves $r_{m}$ unchanged. Permuting oscillator labels leaves every $Z_{m}$ unchanged. Reflecting all phases changes $Z_{m}$ to its complex conjugate and preserves every $r_{m}$.

Even the entire collection of magnitudes therefore cannot recover absolute phase, labels, or reflected orientation in general. If labels carry different natural frequencies or graph connections, information discarded by these observables can matter dynamically.

More generally, $r_{m}=1$ means that all $\exp(i m\theta_j)$ coincide. Original phases can then occupy up to $m$ equally spaced directions, with arbitrary populations among them. It does not require all those directions to be occupied equally.

<a name="section-55-3"></a>

## 55.3 Alignment, Antiphase, and Several Groups

Suppose a fraction $p$ of the population has phase $\alpha$ and the remainder has phase $\alpha+\pi$. Then

$$
Z_1=e^{i\alpha}(2p-1),\qquad
r_1=|2p-1|,\qquad r_2=1.
$$

The first harmonic cancels only when $p=1/2$. With equal oscillator weights, an odd-sized population cannot divide into two equally populated groups. For example, phases $(0,0,\pi)$ give $r_{1}=1/3$, not zero.

Three four-oscillator configurations illustrate why one magnitude is insufficient:

| Phase tuple            | $r_{1}$ | $r_{2}$ | $r_{4}$ |
|------------------------|---------|---------|---------|
| $(0,0,0,0)$            | 1       | 1       | 1       |
| $(0,0,\pi,\pi)$        | 0       | 1       | 1       |
| $(0,\pi/2,\pi,3\pi/2)$ | 0       | 0       | 1       |

The last two have the same first-harmonic cancellation but different second harmonics. The square arrangement has a precise fourth-harmonic alignment.

For $q$ equally populated groups at $\alpha+2\pi\ell/q$, $\ell=0,\ldots,q-1$, the geometric sum gives $r_{m}=1$ when $q$ divides $m$ and $r_{m}=0$ otherwise. Three equally spaced groups have $r_{1} = r_{2}=0$ and $r_{3}=1$.

The word cluster can include two groups as well as three or more. Whether an observed group persists, attracts, or breaks apart remains a dynamical question.

<!-- FIGURE_INSERT_BEGIN 24 -->

<a name="figure-24"></a>

### Figure 24. A missing first harmonic is not missing order

<img src="../images/plate-24.svg" alt="Figure 24. A missing first harmonic is not missing order. The full reading and scope follow this plate.">

Hold the four labeled oscillators and their equal weights fixed. Change only their phase configuration. The same first-harmonic cancellation can hide different higher-harmonic structures. $$ Z_m=\frac14\sum_{j=1}^4 e^{im\theta_j},\qquad r_m=|Z_m|,\qquad m=1,2,4. $$

**Reading the figure.** All circles and all bars use the same scale. Overlapping phase markers display their multiplicities explicitly. The first harmonic measures a vector sum; it is not a complete report of how the four labeled phases are arranged.

**Scope.** Exactly four equally weighted oscillators and the three constructed configurations of [Chapter 55](chapter-55.md). Each $r_m$ is a magnitude, discarding its complex direction. Harmonic signatures here describe static configurations, not stability, coupling, or future evolution.

\[Drawing: see [Figure 24](chapter-55.md#figure-24) in the PDF.\]

<!-- FIGURE_INSERT_END 24 -->

<a name="section-55-4"></a>

## 55.4 Local and Global Descriptions

**[Definition 55.4.1](chapter-55.md#section-55-4).** Declare a partition into nonempty groups $C_{a}$, with sizes $n_{a}$. Define each group’s first complex mean $Z_{1,a}$ by averaging only over its members. Then

$$
Z_1=\sum_a\frac{n_a}{N}Z_{1,a},\qquad
r_1\le\sum_a\frac{n_a}{N}|Z_{1,a}|.
$$

The global complex vectors add with their directions; their magnitudes alone do not determine the sum. Two equally sized internally aligned groups can each have local magnitude one and cancel globally when their directions differ by $\pi$.

Local must refer to a specified subset, graph neighborhood, spatial region, or other grouping. Choosing a partition after seeing the phases and retaining a previously fixed neighborhood are different operations.

Complete global alignment $r_{1}=1$ forces every nonempty subgroup to be internally aligned. Near-complete alignment supplies weaker information. For $N\geq3$, a population of $N-1$ oscillators at zero and one at $\pi$ has $r_{1}=(N-2)/N$, approaching one as $N$ grows, while the exceptional oscillator remains opposite the majority.

Thus a high aggregate value need not control every individual relation. The group definition and the quantifier over its members belong in a local-order claim.

<a name="section-55-5"></a>

## 55.5 Higher Harmonics Are Not Automatically Independent

For $N=2$, choose lifts with mean $\varphi$ and difference $\Delta$. Factoring the two complex terms gives $Z_{m}=\exp(im\varphi)\cos(m\Delta/2)$, hence $r_{m}=|\cos(m\Delta/2)|$. In particular,

$$
r_2=|2r_1^2-1|.
$$

The second magnitude is exactly determined by the first in this two-oscillator case. Recording both does not supply two independent coordinates.

For $N=4$, the table’s two configurations with $r_{1}=0$ and different $r_{2}$ disprove that same functional dependence. The relation depends on the population and admitted configurations.

Additional harmonics can distinguish configurations merged by an earlier report, but their number alone does not establish independent information or complete reconstruction. Labels, common rotation, and other identifications must still be tracked.

<a name="section-55-6"></a>

## 55.6 A Collective Report Need Not Predict Itself

Return to Chapter 54’s symmetric two-phase law with unequal natural frequencies, so $\delta\ne0$. Choose $0<\alpha<\pi$ and compare differences $\Delta=\alpha$ and $\Delta=-\alpha$ at the same mean lift $\varphi$. Both give the same $Z_{1}=\exp(i\varphi)\cos(\alpha/2)$.

Near these states, $r_{1}=\cos(\Delta/2)$. Differentiating it and substituting $\dot{\Delta}=\delta-2K \sin\Delta$ yields

$$
\left.\dot r_1\right|_{\Delta=\alpha}
-\left.\dot r_1\right|_{\Delta=-\alpha}
=-\delta\sin(\alpha/2)\ne0.
$$

Thus the same current collective report has different immediate futures under the same fixed dynamics. The phases have exchanged labels, while the different natural frequencies remain assigned to their original oscillators.

An observable is therefore not automatically an exactly closed reduced state. Here a rule for $r_{1}$ alone cannot recover both futures. Adding variables or restricting the admitted configurations would require another closure test.

<a name="section-55-7"></a>

## 55.7 Competing Pair Preferences

Represent an antiphase preference on an undirected edge $\{i,j\}$ by the target $\theta_{i} - \theta_{j}=\pi$ modulo $2\pi$. These edges record phase targets under stated conditions; their joint feasibility is a separate question.

For a triangle, satisfying the first two edges would give $\theta_{1} - \theta_{2}=\pi$ and $\theta_{2} - \theta_{3}=\pi$. Adding gives $\theta_{1} - \theta_{3}=0$ modulo $2\pi$, conflicting with the third antiphase target.

A square with only its four side edges behaves differently. Assign phases $(0,\pi,0,\pi)$ around it. Every side reaches antiphase. A cycle does not imply frustration merely by being a cycle.

**[Result 55.7.1](chapter-55.md#section-55-7).** More generally, all antiphase targets on a graph can be met exactly when the graph is bipartite. A bipartition assigns one phase to one part and its antipode to the other. Conversely, satisfying the edges in a connected component forces every successive vertex to alternate between those two directions, supplying such a partition. An odd cycle would demand both directions at the same vertex and is impossible.

Connections, their target meanings, and their arrangement matter. A four-cycle and four nodes with all six pair connections are different constraint systems.

<a name="section-55-8"></a>

## 55.8 The Three-Phase Objective

Quantify the three equal repulsive preferences by

$$
Q(\theta)=\sum_{i<j}[1+\cos(\theta_i-\theta_j)].
$$

Each term is nonnegative and reaches its own minimum zero at antiphase. The triangle prevents simultaneous attainment of all three individual minima.

Let $S=\exp(i\theta_1)+\exp(i\theta_2)+\exp(i\theta_3)$. Expanding its squared magnitude gives $|S|^{2}=3+2\sum_{i<j}\cos(\theta_{i} - \theta_{j})$, and therefore

$$
Q=\frac{3+|S|^2}{2}\ge\frac32.
$$

Phases $(0,2\pi/3,4\pi/3)$ have $S=0$ and attain the bound. Each pair contributes $1/2$, so none individually reaches its preferred zero penalty.

The minimizing shape is equally spaced, up to common rotation and label permutation. If three unit vectors sum to zero, the sum of any two has magnitude one. Thus $2+2\cos(\theta_{i} - \theta_{j})=1$ for every pair, giving pairwise cosine −1/2 and the equilateral arrangement.

For comparison, full alignment gives $Q=6$. The two-group configuration $(0,0,\pi)$ gives $Q=2$. Equal spacing gives $Q=3/2$. Maximizing first alignment would therefore move away from the optimum of this specified repulsive objective.

<a name="section-55-9"></a>

## 55.9 An Objective Selects Its Own Comparison

The minimum depends on the weights and the valuation. Give pair $\{1,2\}$ weight 4 and the other two pairs weight 1. Equal spacing then has weighted penalty 3, whereas phases $(0,\pi,0)$ have penalty 2. This witness disproves optimality of equal spacing for the changed objective; it does not claim that 2 is the new minimum.

For the unweighted complete graph on any $N\geq2$, the same expansion gives

$$
Q_N=\sum_{i<j}[1+\cos(\theta_i-\theta_j)]
=\frac{N(N-2)}2+\frac{N^2}{2}r_1^2.
$$

Thus this particular objective is determined by $r_{1}$ even though $r_{1}$ does not determine the configuration. Its lower bound is attained by any configuration with zero vector sum; $N$ equally spaced phases supply one.

Different configurations can consequently tie under the objective while differing under another observable. A score can be sufficient for evaluating one task without being sufficient for reconstructing or predicting the state.

<a name="section-55-10"></a>

## 55.10 Adding a Dynamical Law

A static optimum supplies no evolution by itself. To examine one possible motion, prescribe equal natural frequency $\omega>0$ and the smooth law

$$
\dot\theta_j=\omega-a\frac{\partial Q_N}{\partial\theta_j},
\qquad a>0.
$$

Here $a$ has units of inverse time because $Q_{N}$ is dimensionless. Since $\partial Q_N/\partial\theta_j=-\sum_{k\ne j}\sin(\theta_j-\theta_k)$, this is an explicitly specified repulsive sine interaction without population normalization.

The sum of the derivatives of $Q_{N}$ is zero, as pair terms cancel. Common rotation leaves $Q_{N}$ unchanged. Consequently

$$
\frac{dQ_N}{dt}
=-a\sum_j\left(\frac{\partial Q_N}{\partial\theta_j}\right)^2\le0.
$$

In coordinates rotating at $\omega$, the law is gradient descent. Reversing the sign before the gradient gives gradient ascent and reverses the inequality while leaving the static objective and its minimizers unchanged. Prescribing only common rotation instead leaves every relative configuration unchanged.

Even under descent, decrease alone is not a proof of convergence to a global minimum. For example, exact full alignment has zero gradient and remains an admitted rotating trajectory despite maximizing this objective. Initial conditions, other stationary configurations, and the geometry near the target still require analysis.

<a name="section-55-11"></a>

## 55.11 A Stability Result for the Three-Phase Shape

**[Result 55.11.1](chapter-55.md#section-55-11).** At the equally spaced three-phase configuration, the gradient vanishes. Let $H$ be the Hessian, the matrix of second derivatives of $Q$. For a small perturbation vector $\eta$, its quadratic form is

$$
\eta^{\mathsf T}H\eta
=\frac12\sum_{i<j}(\eta_i-\eta_j)^2.
$$

The common-shift direction has zero quadratic cost. On centered perturbations satisfying $\sum_j\eta_j=0$, the sum of pairwise squared differences is $3\sum_j\eta_j^{2}$. Hence $H$ acts there as 3/2 times the identity.

For the prescribed descent law, the linearized centered perturbations therefore have rate $-3a/2$. The positive transverse Hessian also supplies a local nonlinear estimate: by continuity, $\eta\cdot\nabla Q(\theta^{*}+\eta)\geq c\|\eta\|^{2}$ for some $c>0$ in a sufficiently small centered neighborhood. With $V=\|\eta\|^{2}/2$, descent gives $\dot{V}\leq-2acV$. The decreasing estimate retains that neighborhood and proves local exponential recovery of the relative shape.

The mean phase remains free because the gradient sums to zero. This is stability transverse to common rotation in the phase model, not recovery of a prescribed common timing or of omitted amplitude variables.

Under the reversed gradient law, the same estimate makes $V$ increase locally, so the minimizing shape is unstable. Under common rotation alone, nearby shapes remain nearby without recovering. The static optimum is identical across these laws; its dynamical status changes with the law.

<a name="section-55-12"></a>

## 55.12 An Optimal Family Can Retain Hidden Shape

For $N=4$, consider the continuous family

$$
\theta(\alpha)=(0,\pi,\alpha,\alpha+\pi),\qquad
r_1=0,\quad r_2=|\cos\alpha|,\quad Q_4=4.
$$

Every member minimizes the complete equal-weight repulsive objective. At $\alpha=0$ there are two balanced antiphase groups; at $\alpha=\pi/2$ there is the square arrangement. The second harmonic distinguishes them while both the first magnitude and objective stay unchanged.

Every zero-sum configuration has zero gradient: differentiating $Q_{N}$’s squared-sum form gives zero when $S=0$. Thus each member of this family remains stationary in the rotating coordinates under the descent law.

No individual member attracts a full neighborhood of relative configurations. An arbitrarily close member with a different $\alpha$ is another stationary shape and does not approach it, even after allowing common rotation. Descent of the objective has not selected a unique internal arrangement.

A stability or attraction claim about the entire minimizing set is another question. It needs its own target set, distance, and proof. The single three-phase shape result cannot simply be transferred to this nonisolated family.

<a name="section-55-13"></a>

## 55.13 Collective Order and the Whole Constraint

The finite examples establish several kinds of order: common phase alignment, internal alignment within groups, higher-harmonic structure, and a jointly feasible or optimal pattern of differences. One scalar report can retain a useful feature while merging states with different shapes or futures.

Pairwise preferences acquire collective limits through their shared variables. A triangle cannot place every pair at antipodes, whereas an even cycle can. The stated equal-weight objective has an exact three-phase optimum; a changed weighting changes that comparison. A dynamical law can stabilize a minimizing shape, destabilize it, or leave nearby alternatives unchanged.

These conclusions concern the declared finite phase models. An infinite-population limit requires a limiting construction, and an empirical application requires a justified interpretation. The minimum of a phase penalty supplies no ethical preference or general rule for resolving human conflicts.

Simultaneous constraints concern the whole arrangement. What is possible pair by pair need not be jointly attainable, and a jointly optimal pattern need not restore every disturbance.
