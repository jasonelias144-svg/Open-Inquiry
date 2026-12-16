[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 245](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=245) · [Previous](chapter-34.md) · [Next](chapter-36.md)

# CHAPTER 35 Local Compatibility and Global Frustration

Several requirements can each have a solution while having no solution together. Even checking every pair of requirements can leave an obstruction that appears only in their complete conjunction. The decisive question is whether one arrangement supplies a common witness.

When preferred settings conflict, a second question arises: how should departures from those settings be assessed? Feasibility, optimization, equivalence, and stability then require separate answers. Three phases preferring mutual antiphase provide a case in which each answer can be made explicit.

<a name="section-35-1"></a>

## 35.1 Conditions on One Configuration

Let $X$ be the carrier of complete configurations, and let $C_1,\dots,C_m$ be subsets describing hard requirements. Individual feasibility says each $C_i$ is nonempty. Joint feasibility requires

$$
K=\bigcap_{i=1}^{m}C_i\ne\varnothing.
$$

The distinction is between allowing the witness to depend on the requirement and finding one witness for all of them:

$$
\forall i\ \exists x\in X:\ x\in C_i,
\qquad
\exists x\in X\ \forall i:\ x\in C_i.
$$

**[Definition 35.1.1](chapter-35.md#section-35-1).** Pairwise compatibility of requirements means $C_{i}\cap C_{j}$ is nonempty for each distinct pair. Its witnesses can still differ. Without additional conditions on the family, this does not establish a common point of every $C_i$.

A preference introduces a further distinction. It can identify an ideal setting without excluding every departure from it. Turning that ideal into a hard requirement, or assigning a penalty to deviations, specifies different assessment problems.

<a name="section-35-2"></a>

## 35.2 Three Antiphase Requirements

Let each phase belong to the circle $T=\mathbb{R}/(2\pi\mathbb{Z})$, with complete carrier $X=T^{3}$. The coordinates remain labeled. Require

$$
\theta_2-\theta_1=\pi,\qquad
\theta_3-\theta_2=\pi,\qquad
\theta_1-\theta_3=\pi
\pmod{2\pi}.
$$

Write the corresponding subsets of $X$ as $C_{12},C_{23},C_{31}$. Any two requirements can be met:

| Requirements retained | A common witness |
|-----------------------|------------------|
| $C_{12}$ and $C_{23}$ | $(0,\pi,0)$      |
| $C_{23}$ and $C_{31}$ | $(0,0,\pi)$      |
| $C_{31}$ and $C_{12}$ | $(0,\pi,\pi)$    |

But adding the first two phase differences gives $\theta_{3}-\theta_{1}=2\pi=0$ modulo $2\pi$. The third requires those same phases to differ by $\pi$ modulo $2\pi$. Hence $K$ is empty.

This is a classical unsatisfiability result: the conjunction is false at every state in $X$. The separate requirements are well formed, and every proper subfamily is satisfiable. The conflict belongs to their simultaneous use on the same three coordinates.

More generally, directed phase differences around any closed cycle must sum to zero modulo $2\pi$, because the coordinate terms telescope. A cycle of $n$ antiphase requirements prescribes $n\pi$. For $n\geq3$, an odd cycle is incompatible; an even cycle admits alternating phases. The conclusion concerns these particular requirements, not cycles in general.

<a name="section-35-3"></a>

## 35.3 Supplied Edge Rules and Projected Solutions

Each antiphase edge rule is a nonempty binary relation on $T$. These are supplied requirements whose common realization is being sought.

They are not the projections of $K$. Since $K$ is empty, all its coordinate projections are empty. The claim that each supplied edge is feasible must not be restated as a claim that the empty joint solution set has feasible projections.

[Chapter 34](chapter-34.md) began with an inhabited parity relation and discarded information through projection. Here the pair rules are retained, and their conjunction itself has no witness. A faithful binary description can therefore encode the entire incompatibility. No missing higher-arity predicate is needed to explain this example.

The full conjunction is exactly the appropriate test when all three ideals are imposed as hard requirements. When they remain preferences, departures can instead be admitted and evaluated. The representation must identify which of these questions is intended.

<!-- FIGURE_INSERT_BEGIN 8 -->

<a name="figure-8"></a>

### Figure 8. Every pair can work while the whole cannot

<img src="../images/plate-8.svg" alt="Figure 8. Every pair can work while the whole cannot. The full reading and scope follow this plate.">

For three labeled phases, each edge demands antiphase: $$ C_{12}:\ \theta_2-\theta_1\equiv\pi,\qquad C_{23}:\ \theta_3-\theta_2\equiv\pi,\qquad C_{31}:\ \theta_1-\theta_3\equiv\pi\pmod{2\pi}. $$

**Reading the figure.** Each pair of conditions admits a configuration, but the witnesses differ. Compatibility of all pairs does not supply one witness satisfying the conjunction. A soft optimum repairs the optimization problem, not the impossible hard conjunction.

**Scope.** The exact three-phase antiphase model in [Chapter 35](chapter-35.md); the edges are supplied constraints, not projections of a joint feasible set.

\[Drawing: see [Figure 8](chapter-35.md#figure-8) in the PDF.\]

<!-- FIGURE_INSERT_END 8 -->

<a name="section-35-4"></a>

## 35.4 Choosing a Penalty

Admit every configuration in $X$ and choose the equal-weight objective

$$
Q(\theta)=\sum_{i<j}[1+\cos(\theta_i-\theta_j)].
$$

Each term ranges from zero at antiphase to two at coincidence. Its shape expresses one selected way of assessing deviation. Naming antiphase as the ideal does not determine the cosine function, equal weights, or additive aggregation.

Compare three arrangements:

| Arrangement         | $Q$ | Exact antiphase pairs |
|---------------------|-----|-----------------------|
| $(0,0,0)$           | 6   | 0                     |
| $(0,\pi,0)$         | 2   | 2                     |
| $(0,2\pi/3,4\pi/3)$ | 3/2 | 0                     |

The last arrangement performs better under $Q$ while meeting none of the three ideals exactly. If the criterion were instead the number of exactly satisfied edges, the middle arrangement would outperform it. That count has maximum two: meeting any two edges forces coincidence on the third.

These objectives express different comparisons. A smaller cosine penalty must not be reported as a larger number of satisfied hard requirements.

<a name="section-35-5"></a>

## 35.5 The Sharp Global Bound

**[Result 35.5.1](chapter-35.md#section-35-5) (G20).** Introduce three unit complex numbers $z_j=\exp(i\theta_j)$, and put $S=z_1+z_2+z_3$. Expanding the squared magnitude gives

$$
|S|^2=3+2\sum_{i<j}\cos(\theta_i-\theta_j).
$$

Consequently,

$$
Q=3+\frac{|S|^2-3}{2}
=\frac{3+|S|^2}{2}\ge\frac32.
$$

At $\theta=(0,2\pi/3,4\pi/3)$, the three unit vectors sum to zero. Each cosine is −1/2, and $Q=3/2$. This proves both the lower bound and its attainment, rather than merely locating a stationary point.

The isolated minimum of each edge penalty is zero. Their sum cannot reach zero on $X$; its minimum is 3/2. This positive gap measures frustration for the chosen objective. Other penalty scales or aggregation rules can assign a different numerical gap to the same incompatible ideals.

Equal spacing distributes the penalty as one half on each edge. The arrangement $(0,\pi,0)$ distributes it as zero, zero, and two. The first distribution has the smaller total under the declared equal-weight sum.

<a name="section-35-6"></a>

## 35.6 All Minimizers and Their Symmetries

Equality requires $S=0$. If three unit numbers sum to zero, then $z_{1}+z_{2}=-z_{3}$, so

$$
1=|z_1+z_2|^2
=2+2\cos(\theta_1-\theta_2).
$$

Thus $\cos(\theta_{1}-\theta_{2})=-1/2$. Repeating the argument for the other pairs gives the same value. After a common rotation sets $\theta_{1}=0$, exactly two labeled possibilities remain:

$$
A=(0,2\pi/3,4\pi/3),
\qquad
B=(0,4\pi/3,2\pi/3).
$$

The third coordinate is fixed by the zero-sum condition once the first two are chosen. These two configurations and their common rotations exhaust the minimizers.

There are two rotation orbits, as [Chapter 25](chapter-25.md) anticipated. A rotation taking $A$ to $B$ would have to leave their first coordinate zero, so its angle would be zero modulo $2\pi$. It would then fail to exchange their unequal second coordinates.

Reflection $\theta_j\mapsto-\theta_j$ relates the two orbits. Exchanging labels 2 and 3 also relates them. Either operation enlarges the admitted equivalence beyond common rotation. Under rotation together with reflection, or rotation together with all label permutations, there is one minimizer class.

Thus uniqueness requires an explicit action. Equal weights make label permutations symmetries of this objective; that fact does not by itself authorize disregarding participant identity in an application.

<a name="section-35-7"></a>

## 35.7 A Weighted Problem with an Exact Threshold

Keep weights one on edges 12 and 23, and give edge 13 weight $t>0$:

$$
Q_t=[1+\cos(\theta_1-\theta_2)]
+[1+\cos(\theta_2-\theta_3)]
+t[1+\cos(\theta_1-\theta_3)].
$$

The ideal of every positively weighted edge remains antiphase. Its incompatibility remains unchanged. The altered question is how deviations are combined.

Rotate $\theta_{2}$ to zero. Choose real representatives $\theta_{1}=m+d$ and $\theta_{3}=m-d$. Then

$$
Q_t=2+2\cos m\cos d+2t\cos^2d.
$$

For fixed $d$, minimizing over $m$ replaces the middle term by $-2|\cos d|$. Every $u=|\cos d|$ in $[0,1]$ is available. Hence the complete minimization reduces to

$$
\min Q_t=\min_{0\le u\le1}(2-2u+2tu^2)
=
\begin{cases}
2t,&0<t\le\frac12,\\
2-\dfrac1{2t},&t>\frac12.
\end{cases}
$$

For $t\leq1/2$, the quadratic is minimized at $u=1$. A representative is $(\pi,0,\pi)$: the two unit-weight edges attain antiphase, and the $t$-weighted edge coincides.

For $t>1/2$, its minimum occurs at $u=1/(2t)$. A representative has $m=\pi$ and $d=\arccos(1/(2t))$. At $t=1$, this gives equal spacing and recovers $3/2$.

In particular, $t=1/10$ gives the global minimum 1/5 at the two-perfect-edge arrangement. Equal spacing would score 21/20. This is an exact solution of the weighted problem, not only a comparison showing that equal spacing has ceased to be optimal.

<a name="section-35-8"></a>

## 35.8 Admissible States and Attainment

Concepts · [Admissible](appendix-i.md#term-admissible)

Keep $Q$ unchanged but restrict every phase to $\{0,\pi\}$. There are eight labeled configurations. The two constant configurations score six; the six others score two. The discrete minimum is two, because equal spacing is unavailable.

Restricting phases instead to $\{0,\pi/2,\pi,3\pi/2\}$ also gives minimum two. Each $z_{j}$ is one of $1,i,-1,-i$. Their three-term sum has integer real and imaginary parts whose sum is odd, so it cannot vanish. Therefore $|S|^{2}\geq1$ and $Q\geq2$. The arrangement $(0,\pi/2,\pi)$ attains the bound.

Restriction can also remove attainment entirely. Exclude every zero-sum configuration while retaining all other points of $T^{3}$. Then $Q>3/2$ everywhere in the remaining carrier, but the configurations

$$
(0,2\pi/3,4\pi/3+1/n),
\qquad n=1,2,\ldots,
$$

remain admitted and have scores tending to 3/2. The infimum is 3/2 and there is no minimizer.

An optimum exists in the unrestricted example because an explicit admitted configuration attains the proved bound. Existence in another admissible set needs its own argument. A limiting score alone does not supply an allowed optimal state.

<a name="section-35-9"></a>

## 35.9 An Objective Does Not Specify Motion

An objective assigns scores to states. An evolution rule assigns motion. To connect them, add a model, such as the gradient flow

$$
\dot\theta_j=-\frac{\partial Q}{\partial\theta_j}.
$$

In local real phase coordinates this gives

$$
\frac{dQ}{dt}
=-\sum_j\left(\frac{\partial Q}{\partial\theta_j}\right)^2\le0.
$$

Reversing the flow’s sign makes the same objective nondecreasing. Both models have stationary points at every static minimizer, but their local behavior differs.

At an equal-spacing configuration, the Hessian of $Q$ has diagonal entries one and off-diagonal entries −1/2:

$$
H=\frac32 I-\frac12\mathbf1\mathbf1^{\mathsf T},
\qquad \mathbf1=(1,1,1)^{\mathsf T}.
$$

Its common-rotation eigenvalue is zero. On the plane $v_{1}+v_{2}+v_{3}=0$, both eigenvalues are $3/2$. The negative-gradient linearization contracts these relative perturbations; the positive-gradient linearization expands them.

The nonlinear local conclusion can also be justified. Rotation invariance gives $\sum_j\partial_j Q=0$, so the mean of continuous phase lifts stays fixed in either flow. Near a selected minimizer, the Hessian remains positive on that mean-fixed plane. Integrating it along the segment from $\theta^{*}$ to $\theta^{*}+v$ gives $c>0$ with $v\cdot\nabla Q(\theta^{*}+v)\geq c|v|^{2}$. Thus negative-gradient motion obeys

$$
\frac{d}{dt}|v|^2\le-2c|v|^2,
$$

and small relative perturbations decay. Reversing the sign reverses this inequality and makes the minimizer unstable in relative directions. A common rotation remains neutral.

Even the chosen negative-gradient model does not converge to a minimum from every initial state. At complete coincidence its gradient is zero, so that exact state remains at $Q=6$. Monotone decrease alone is insufficient for a claim of global attraction.

These conclusions belong to the added flows. No physical oscillator dynamics, natural frequencies, response delays, or empirical relaxation law has been inferred from the static penalty.

<a name="section-35-10"></a>

## 35.10 Which Change Repairs Which Problem?

Dropping one hard antiphase edge restores feasibility; the witnesses in [Section 35.2](chapter-35.md#section-35-2) show how. Retaining all three edges and minimizing $Q$ instead solves a different task while leaving every original hard conjunction unsatisfied.

Changing weights modifies a ranking of admitted states. It does not make three antiphase differences close consistently around an odd cycle. Enlarging an auxiliary record carrier also leaves the old obstruction intact: if $K=\varnothing$, then $K\times W=\varnothing$ for any added carrier $W$.

Requiring different edges at different times can admit a schedule, but it changes simultaneity. A sequence that meets each requirement somewhere is not one state meeting all requirements together.

The distinction between feasibility and justification matters in human applications. Satisfiability of an isolated preference does not establish its legitimacy. Likewise, an aggregate objective does not establish whose interests should receive its weights, whether departures are acceptable, or whether an optimum constitutes agreement. Those assessments require the relevant values, interests, and constraints.

<a name="section-35-11"></a>

## 35.11 Four Questions to Carry Forward

For the unrestricted equal-weight case, the answers can now be kept separate:

| Question                                       | Answer under the stated model                                                                         |
|------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| Can all hard antiphase requirements hold?      | No; their conjunction is empty.                                                                       |
| Does $Q$ attain a minimum?                     | Yes; its minimum is 3/2.                                                                              |
| Is the minimizer unique up to common rotation? | No; there are two labeled rotation orbits.                                                            |
| Is it dynamically stable?                      | Relative stability follows for the added negative-gradient flow; the reversed flow is unstable there. |

A configuration can optimize a declared aggregate while leaving every local ideal unmet. Explaining that result requires the individual conditions, their shared variables, the admissible arrangements, and the criterion that compares them.
