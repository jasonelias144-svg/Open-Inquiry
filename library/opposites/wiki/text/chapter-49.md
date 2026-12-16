[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 339](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=339) · [Previous](chapter-48.md) · [Next](part-vi.md)

# CHAPTER 49 Preserving What Matters for a Task

A representation earns its usefulness through the conclusions it supports. It can discard much of a situation while retaining precisely the distinction a question requires. It can also retain an impressive amount of detail while merging the cases that require different answers or actions.

The task supplies the criterion. We must state what is being asked, what counts as success, and which assumptions connect the available record to that success.

<a name="section-49-1"></a>

## 49.1 Fix the Question and the Success Condition

Let $X$ be the admitted cases, $h:X\to Y$ a report with $Y=h(X)$, and $q:X\to V$ the required answer. Exact sufficiency means that some $D:Y\to V$ satisfies

$$
D(h(x))=q(x)\qquad\text{for every }x\in X.
$$

As established earlier, this holds precisely when $q$ is constant on every fiber of $h$. A report fails the test if two cases receive the same report and require different answers.

An exact answer to a selected question need not recover the complete case. Full-state recovery instead asks for a decoder returning $x$ itself, which requires $h$ to be injective. These are distinct tests.

Terms such as adequate, complete, partial, and approximate need equally explicit criteria. A report can be exactly sufficient for one question and insufficient for another. Changing the question does not demonstrate two different sufficiency statuses for the same task.

<a name="section-49-2"></a>

## 49.2 Classification and Prediction

A classification asks whether $x$ belongs to a specified set $P$. Exact recovery requires $P$ to be a union of whole report fibers. Prediction asks a different question: for known dynamics $F$ and horizon $n$, can the report determine $q(F^n(x))$?

Retain EX05 with $F(x)=-x/2$ on $\mathbb{R}$ and $h(x)=\operatorname{sign}(x)$. The next sign is exactly $-h(x)$, and repeated application predicts every later sign. The report is dynamically closed for this observable.

Now ask whether the next magnitude is at most 1/2. Initial states $x=1/2$ and $x=2$ have the same positive report. Their next magnitudes are 1/4 and 1, so the required answers differ. Exact sign prediction has not supplied this threshold prediction.

For the entire future report sequence, the closure equation $hF=Th$ gives the appropriate guarantee under the known autonomous model. A specific future question may require less information than full closure. Unknown parameters, inputs, or observation times change the inference problem and must be represented or bounded.

<a name="section-49-3"></a>

## 49.3 Choosing an Acceptable Action

A choice need not reconstruct every fact about the state. It must select an action that meets the declared requirement.

Let $\mathcal A$ be a finite ordered action set, and let $G(x)\subseteq\mathcal A$ contain the acceptable actions at $x$. Acceptability includes the availability and outcome conditions relevant to the task. A policy based on the report must satisfy

$$
\pi(h(x))\in G(x)\qquad\text{for every }x\in X.
$$

Such a policy exists precisely when

$$
\bigcap_{x\in h^{-1}(\{y\})}G(x)\ne\varnothing
\qquad\text{for every }y\in Y.
$$

Necessity follows because one reported value produces one selected action. For sufficiency, choose the first action in each nonempty intersection under the stated ordering.

Suppose two states share a report, with $G(u)=\{\mathrm{wait},\mathrm{left}\}$ and $G(v)=\{\mathrm{wait},\mathrm{right}\}$. Choosing wait meets the requirement in both. Identical acceptable-action sets are unnecessary for this task.

If the requirement changes so $G(u)=\{\mathrm{left}\}$ and $G(v)=\{\mathrm{right}\}$, no report-based policy can guarantee success. The union of acceptable actions lists possibilities available in some compatible case; it does not supply an action acceptable throughout the fiber.

Preserving every available action, selecting some safe action, and selecting an optimal action are different requirements. Costs, priorities, and horizons must enter the definition of $G$ or the separate optimization criterion.

<!-- FIGURE_INSERT_BEGIN 18 -->

<a name="figure-18"></a>

### Figure 18. A report is sufficient only relative to its task

<img src="../images/plate-18.svg" alt="Figure 18. A report is sufficient only relative to its task. The full reading and scope follow this plate.">

Two states can share a report yet admit a common successful action. Under a stricter task they can share the same report without admitting any common action. $$ \pi(h(x))\in G(x)\ \forall x,\qquad \bigcap_{x\in h^{-1}(\{y\})}G(x)\ne\varnothing \ \text{for each reported }y. $$

**Reading the figure.** The two panels preserve the states $u,v$ and their shared report. Only the acceptability sets change. The left task permits the common policy action *wait*; the right task does not permit any report-only policy guaranteed to succeed for both states.

**Scope.** The finite two-state, finite-action construction of [Chapter 49.3](chapter-49.md#section-49-3), with $u,v$ being the whole fiber of $y$. These are stipulated task constraints, not empirical observations or a general theory of optimal choice.

\[Drawing: see [Figure 18](chapter-49.md#figure-18) in the PDF.\]

<!-- FIGURE_INSERT_END 18 -->

<a name="section-49-4"></a>

## 49.4 Approximation Needs an Error Criterion

An exact failure can still permit an acceptable approximation. For a real-valued target $q$ and tolerance $\varepsilon\geq0$, a uniform error requirement is

$$
|D(h(x))-q(x)|\le\varepsilon
\qquad\text{for every }x\in X.
$$

**[Result 49.4.1](chapter-49.md#section-49-4).** If two states in one fiber have target values differing by more than $2\varepsilon$, no common answer meets this condition. The triangle inequality proves the obstruction: two errors each at most $\varepsilon$ would bound their target difference by $2\varepsilon$.

At the boundary, recovery may be possible. Target values 0 and $2\varepsilon$ can both be represented within $\varepsilon$ by the answer $\varepsilon$. Calling this report inadequate because it is not exact would ignore the stated task.

An average-error criterion under a probability law is another test. Small average error need not control every admitted case, particularly a rare one. A claim of preservation must say whether it guarantees exact answers, bounded error, an expected loss, or a specified probability of success.

<a name="section-49-5"></a>

## 49.5 Explanation and Intervention

A record sufficient for observed predictions can leave alternative mechanisms unresolved. Consider two explicitly constructed binary models with a fair external variable $U$:

Model 1 sets $A=U$ and $B=A$. Model 2 sets $B=U$ and $A=B$.

Both generate the same observed pairs: $(A,B)=(0,0)$ or $(1,1)$, each with probability 1/2. Their observational joint distributions agree completely.

Define an intervention by replacing only the equation for $A$ with $A=1$, leaving $U$’s law and the other equation unchanged. Model 1 then gives $B=1$ with certainty. Model 2 leaves $B=U$, still equally likely to be zero or one.

The observational distribution alone cannot choose between those intervention predictions. A representation intended to support this explanatory distinction must retain the relevant structural assumptions or evidence that discriminates them.

This construction does not make every explanation an intervention model. It identifies a particular inference that a particular summary fails to support. Descriptive agreement and a causal interpretation require their own connecting assumptions.

<a name="section-49-6"></a>

## 49.6 Two Joint Quantum Preparations

EX11 gives a precise example in which full local state descriptions leave a joint question unsettled. Use the orthonormal one-qubit basis $|0\rangle=(1,0)^{T}$ and $|1\rangle=(0,1)^{T}$, and write $|ij\rangle=|i\rangle\otimes|j\rangle$. The tensor product acts by $(A\otimes B)(u\otimes v)=(Au)\otimes(Bv)$, extended linearly.

Define the Pauli operators

$$
\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

Compare the preparations

$$
|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2},\qquad
\rho_{\mathrm B}=|\Phi^+\rangle\langle\Phi^+|,\qquad
\rho_{\mathrm M}=\frac{|00\rangle\langle00|+|11\rangle\langle11|}{2}.
$$

The first density operator contains the two off-diagonal terms $\lvert00\rangle\langle11\rvert/2$ and $\lvert11\rangle\langle00\rvert/2$; the mixture does not. Both are normalized positive density operators.

For these calculations, an observable $O$ has expectation $\operatorname{tr}(\rho O)$, and an outcome projector $P$ has probability $\operatorname{tr}(\rho P)$. A subsystem’s state is obtained by partial trace.\[16\] The density operator describes a preparation’s prediction rules; it is not the outcome of a single measurement.

<a name="section-49-7"></a>

## 49.7 What the Local Descriptions Preserve

In the stated basis, partial trace over the second subsystem satisfies

$$
\operatorname{tr}_2(|ij\rangle\langle k\ell|)
=\delta_{j\ell}|i\rangle\langle k|.
$$

The Bell state’s off-diagonal terms vanish under this operation because their second-subsystem indices differ. Its two diagonal terms remain. The mixture has the same retained terms. Tracing over the first subsystem gives the corresponding result:

$$
\operatorname{tr}_2\rho_{\mathrm B}
=\operatorname{tr}_2\rho_{\mathrm M}
=\frac{I_2}{2},\qquad
\operatorname{tr}_1\rho_{\mathrm B}
=\operatorname{tr}_1\rho_{\mathrm M}
=\frac{I_2}{2}.
$$

Thus the report consisting of both separate reduced states is identical for these two preparations. For any outcome projector $P$ acting on the first qubit alone,

$$
\operatorname{tr}\bigl(\rho(P\otimes I_2)\bigr)
=\operatorname{tr}\bigl((\operatorname{tr}_2\rho)P\bigr).
$$

The local outcome probabilities consequently agree. The local state is sufficient for these local predictions while the pair of local states fails to identify the joint preparation. Recording the two marginal prediction rules has omitted how outcomes are related across the pair.

<a name="section-49-8"></a>

## 49.8 What a Joint Measurement Adds

The operator $\sigma_{z}\otimes\sigma_{z}$ gives eigenvalue $+1$ on both $|00\rangle$ and $|11\rangle$. Its expectation is therefore 1 in either preparation.

The operator $\sigma_{x}\otimes\sigma_{x}$ exchanges $|00\rangle$ with $|11\rangle$. It leaves $|\Phi^{+}\rangle$ fixed, giving expectation 1. In the mixture, its diagonal expectations on $|00\rangle$ and $|11\rangle$ are both zero, giving expectation 0.

The outcome-product statistics can be obtained by measuring $\sigma_{x}$ on each qubit and comparing the paired results. Separate marginal records omit that pairing. Since the product has eigenvalues ±1, its probabilities are obtained from the projectors $(I_{4}\pm\sigma_{x}\otimes\sigma_{x})/2$:

| Quantity                                                | Bell preparation $\rho_{\mathrm B}$ | Mixture $\rho_{\mathrm M}$ |
|---------------------------------------------------------|-------------------------------------|----------------------------|
| Mean of $\sigma_{z}\otimes\sigma_{z}$                   | 1                                   | 1                          |
| Mean of $\sigma_{x}\otimes\sigma_{x}$                   | 1                                   | 0                          |
| Probability of $\sigma_{x}\otimes\sigma_{x}$ outcome +1 | 1                                   | 1/2                        |
| Probability of $\sigma_{x}\otimes\sigma_{x}$ outcome −1 | 0                                   | 1/2                        |

This measurement supplies different statistical predictions. A single $+1$ outcome remains compatible with either preparation. A $-1$ outcome rules out the ideal Bell candidate under the stated assumptions, but it need not occur for the mixture in one trial.

If independently prepared mixture pairs are measured $n$ times, the probability of seeing only +1 outcomes is $2^{-n}$. Repetition improves this particular statistical test under its independence and preparation assumptions; it does not turn a finite string of +1 outcomes into a logically certain identification.

A different candidate set changes the identification task. The two pure Bell states $|\Phi^{+}\rangle$ and $|\Phi^{-}\rangle=(|00\rangle-|11\rangle)/\sqrt{2}$ have deterministic $\sigma_{x}\otimes\sigma_{x}$ outcomes $+1$ and $-1$ respectively. This observable separates those two ideal candidates in one trial. It does not separate all possible joint states.

The example establishes the insufficiency of local marginals for this joint distinction. It neither derives a Bell inequality nor supplies a claim about communication, cryptography, or an actual apparatus.

<a name="section-49-9"></a>

## 49.9 Interpretation and the Direction of Transfer

A word’s interpretation supplies the question its distinctions answer. Reusing a pattern for a new subject therefore requires a new adequacy test, even when the pattern and its operations are unchanged.

For a source predicate $P\subseteq X$, target predicate $Q\subseteq Y$, and map $h:X\to Y$, forward preservation means $x\in P$ implies $h(x)\in Q$. Reflecting membership requires the reverse implication. Exact classification requires both:

$$
P=h^{-1}[Q].
$$

A small control exposes the difference. Let $X=\{a,b\}$, $Y=\{y\}$, $h(a)=h(b)=y$, $P=\{a\}$, and $Q=\{y\}$. Every source member maps to a target member. Yet the target reports membership for $h(b)$ too, so it cannot decide source membership exactly.

Similarly, projecting every admitted source transition does not establish that every proposed target path has a compatible source realization. EX05’s inexact four-state observation already supplies that failure. An exact deterministic coarse update has the stronger closure guarantee established in [Chapter 45](chapter-45.md).

A transfer record must therefore identify the claim being carried, the mapping, its domain, the direction of inference, and the lost distinctions. A shared name or diagram does not supply an unproved converse.

<a name="section-49-10"></a>

## 49.10 A Family of Tasks

**[Definition 49.10.1](chapter-49.md#section-49-10).** One representation may be assessed against several questions. For a declared family $\mathcal Q$ of answer functions on $X$, define

$$
x\sim_{\mathcal Q}x'
\quad\Longleftrightarrow\quad
q(x)=q(x')\text{ for every }q\in\mathcal Q.
$$

These equivalence classes give the coarsest partition that preserves all the selected answers exactly. Every fiber of a report sufficient for the whole family must lie within one such class. Adding a question can require splitting classes; removing one can permit further merging.

This is a mathematical description of required distinctions, not a guarantee that an instrument can measure the class or that a usable decoder has been implemented.

For prediction and control, the questions may involve future states, allowed inputs, costs, and horizons. Their answers must first be defined under those assumptions. A compressed history or compatible-state set can be enough for some of them without preserving every past event or assigning probabilities.

There need be no single best representation for all purposes. Two reports can preserve different question families, while their joint record refines both. Whether that added detail is useful depends on the intended inference and its cost.

<a name="section-49-11"></a>

## 49.11 From Representation to Change

A practical assessment can now state the admitted cases, observation or encoding, required answer or action, success criterion, model assumptions, and evidence supporting the connection. Include a discriminating pair: two cases the report merges, or two models that agree on earlier tests but disagree on the question now being asked.

When a test fails, identify the revision. A finer report changes retained information. A wider error tolerance changes success. A restricted domain changes admitted cases. A different dynamical or causal assumption changes the model. Each can yield a useful new result when its effect remains visible.

Part V has followed distinctions through patterns, encodings, observations, aggregation, probability, memory, physical readout, and capacity. Across these subjects, preservation is relative to a question and a justified inference. More symbols, more data, and more elaborate interpretation help only through what they enable the task to establish.

The next part turns to change and dynamic balance: how states evolve, how interventions alter their possibilities, and what allows a fitting condition to be reached, recognized, maintained, or recovered through time.

SOURCE NOTE

\[16\] John Preskill, Lecture Notes for Ph219/CS219: Quantum Information, [Chapter 2](chapter-2.md), “Foundations I: States and Ensembles,” updated July 2015, especially §2.3.1 and equations 2.54–2.69. Selected density-operator, local-measurement, and partial-trace discussion. The two-preparation matrices, correlations, probabilities, and repeated-test calculation above are explicit calculations for EX11; no complete-course or experimental audit is claimed. <https://www.preskill.caltech.edu/ph219/chap2_15.pdf>
