[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 510](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=510) · [Previous](chapter-70.md) · [Next](chapter-72.md)

# CHAPTER 71 Interference and Quantum Algorithms

An algorithm must do more than create a superposition. It must arrange transformations so that a useful feature becomes accessible through a specified measurement. The preparation, transformations, stopping rule, and interpretation of the outcome belong to one construction.

Two small examples make that construction explicit. Search converts an unknown marked candidate’s relative sign into a concentrated output probability. Period finding converts a coherent arithmetic pattern into a distribution of frequencies.

<a name="section-71-1"></a>

## 71.1 Relative Phase Enters Through the Cross Term

When two coherent paths contribute amplitudes $\alpha$ and $\beta$ to the same final outcome,

$$
|\alpha+\beta|^2
=|\alpha|^2+|\beta|^2+2\operatorname{Re}(\overline\alpha\beta).
$$

Writing $\alpha=r e^{i\varphi}$ and $\beta=s e^{i\psi}$, with $r,s\geq0$, makes the cross term $2rs\cos(\psi-\varphi)$. Relative phase controls its sign; both magnitudes affect its size. These are ingredients of one interference term, rather than separate kinds of “phase interference” and “magnitude interference.”

The contributions 1/2 and 1/2 reinforce to amplitude 1; 1/2 and −1/2 cancel. Negative or complex amplitudes do not imply negative probabilities.

The paths must reach the same retained outcome without distinguishable unwanted records. If orthogonal records remain, ignoring them gives a sum of the separate probabilities instead. Chapter 70’s workspace-overlap formula identifies what information can prevent interference.

<a name="section-71-2"></a>

## 71.2 A Predicate Becomes a Phase Operation

Assume exactly one marked string $w$ among 00, 01, 10, 11. The algorithm receives access to the unknown predicate $f_{w}(x)=[x=w]$, rather than being handed $w$.

**[Definition 71.2.1](chapter-71.md#section-71-2).** A coherent Boolean oracle acts by

$$
U_f|x,y\rangle=|x,y\mathbin{\oplus}f(x)\rangle.
$$

**[Result 71.2.2](chapter-71.md#section-71-2).** Prepare its target as $\lvert-\rangle=(\lvert0\rangle-\lvert1\rangle)/\sqrt{2}$. Since $X\lvert-\rangle=-\lvert-\rangle$,

$$
U_f(|x\rangle|-\rangle)
=(-1)^{f(x)}|x\rangle|-\rangle.
$$

The target returns to the same state while the input branch acquires a sign. One call to this Boolean oracle therefore implements the phase oracle

$$
O_w=I-2|w\rangle\langle w|.
$$

It is Hermitian and squares to $I$, so it preserves norms. The sign is relative to unmarked branches; multiplying every branch by −1 would give only a global phase.

A unit-cost coherent Boolean query is our access convention. Computing a predicate from stored values can additionally require fetching data, comparing it, and uncomputing workspace. Those costs are not automatically one physical operation.

<a name="section-71-3"></a>

## 71.3 The Diffuser Is a Unitary Reflection

Prepare the two-qubit state

$$
|s\rangle=H^{\otimes2}|00\rangle
=\frac{|00\rangle+|01\rangle+|10\rangle+|11\rangle}{2}.
$$

**[Definition 71.3.1](chapter-71.md#section-71-3).** Define $D=2|s\rangle\langle s|-I$. Because $P=|s\rangle\langle s|$ satisfies $P^{2}=P=P^{\dagger}$, we have $D^{\dagger}=D$ and $D^{2}=I$.

For any amplitude vector $a=(a_{00},a_{01},a_{10},a_{11})$, let its arithmetic mean be $\mu=(\sum_x a_x)/4$. Then

$$
(Da)_x=2\mu-a_x.
$$

This holds for complex amplitudes too. $D$ is a reflection of a vector, not a process that replaces all its entries by their average.

The diffuser is independent of $w$. One exact implementation is

$$
D=H^{\otimes2}
\operatorname{diag}(1,-1,-1,-1)H^{\otimes2}.
$$

The central diagonal gate can be made from $Z$ on each qubit and a controlled phase $\operatorname{diag}(1,1,1,-1)$. Preparation and diffusion thus have explicit finite gate descriptions in this example.

<a name="section-71-4"></a>

## 71.4 The Complete Four-Candidate Calculation

Choose $w=11$ for displaying the arithmetic. This choice labels the unknown mark in the calculation; it gives the algorithm no prior answer.

| Stage          | Amplitude 00 | Amplitude 01 | Amplitude 10 | Amplitude 11 |
|----------------|--------------|--------------|--------------|--------------|
| Initial        | 1/2          | 1/2          | 1/2          | 1/2          |
| After $O_{11}$ | 1/2          | 1/2          | 1/2          | −1/2         |
| After $D$      | 0            | 0            | 0            | 1            |

After the oracle, $\mu=1/4$. Hence each unmarked amplitude becomes $2(1/4)-1/2=0$, while the marked amplitude becomes $2(1/4)-(-1/2)=1$.

All four computational-basis probabilities remain 1/4 immediately after the phase oracle. Only after diffusion does measurement identify 11 with certainty. Relabeling the marked basis vector gives the corresponding result for every possible $w$.

Both operations preserve total norm. The useful change is a redistribution of amplitude across outputs.

If the address register is measured in the computational basis after the oracle and that outcome is forgotten, its state becomes $I_{4}/4$. Diffusion leaves $I_{4}/4$ unchanged, and success falls to 1/4. Replacing coherent evolution by that measurement removes the demonstrated advantage.

<!-- FIGURE_INSERT_BEGIN 43 -->

<a name="figure-43"></a>

### Figure 43. Phase becomes an observable amplitude difference

<img src="../images/plate-43.svg" alt="Figure 43. Phase becomes an observable amplitude difference. The full reading and scope follow this plate.">

In the four-candidate, unique-mark search problem, a phase oracle changes a sign without changing any immediate basis-state probability. Diffusion then converts that relative-phase information into a definite output. $$ |s\rangle=\tfrac12\!\sum_{x\in\{00,01,10,11\}}|x\rangle,\qquad O_{11}=I-2|11\rangle\langle11|,\qquad D=2|s\rangle\langle s|-I. $$

**Reading the figure.** The three panels share a common amplitude scale and keep all four basis labels fixed. Only the marked branch $11$ changes sign under the oracle. The diffuser reflects amplitudes about their mean, canceling the other three and concentrating the normalized state at $11$.

**Scope.** Exactly four candidates, exactly one mark, ideal coherent oracle and diffusion, and a computational-basis readout. The displayed oracle labels the mark for analysis; the algorithm is not supplied its location. A one-query result in this model does not give a full physical runtime or speedup claim.

\[Drawing: see [Figure 43](chapter-71.md#figure-43) in the PDF.\]

<!-- FIGURE_INSERT_END 43 -->

<a name="section-71-5"></a>

## 71.5 Two Reflections Rotate; They Do Not Improve Forever

**[Definition 71.5.1](chapter-71.md#section-71-5).** For $N\geq2$ candidates with one mark, define the normalized unmarked state $|r\rangle$ and angle $\theta$ by

$$
|r\rangle=\frac1{\sqrt{N-1}}\sum_{x\ne w}|x\rangle,
\qquad
|s\rangle=\sin\theta\,|w\rangle+\cos\theta\,|r\rangle,
\qquad
\sin\theta=\frac1{\sqrt N}.
$$

With the corresponding $N$-dimensional $O_{w}$ and $D$, the iterate $G=DO_{w}$ preserves this two-dimensional plane. In the ordered basis $(\lvert w\rangle,\lvert r\rangle)$,

$$
G=
\begin{pmatrix}
\cos2\theta&\sin2\theta\\
-\sin2\theta&\cos2\theta
\end{pmatrix},
\qquad
G^k|s\rangle
=\sin((2k+1)\theta)|w\rangle+\cos((2k+1)\theta)|r\rangle.
$$

Multiplication verifies the one-step rotation; induction gives the $k$-step expression. The success probability is $\sin^{2}((2k+1)\theta)$.\[39\]

For $N=4$, $\theta=\pi/6$: success after zero, one, and two iterations is $1/4,1,1/4$. An unnecessary second iteration loses the certainty already achieved.

**[Result 71.5.2](chapter-71.md#section-71-5).** For large $N$, choosing an integer $k$ near $\pi/(4\theta)-1/2$ gives $O(\sqrt{N})$ iterations with high success probability under the unique-mark promise. This is a query upper bound in the stated model, not a physical runtime estimate. Multiple or unknown numbers of marks require their own angle and stopping treatment.

<a name="section-71-6"></a>

## 71.6 Exact Queries, Verification, and Fresh Trials

Under the same unique-mark promise, a deterministic classical exact algorithm needs three predicate queries in the worst case. After three negative answers, it can infer the fourth candidate. Two negative answers leave two possibilities, so two queries cannot always suffice.

The ideal quantum construction identifies the mark with one coherent Boolean query. Its preparation, diffusion gates, auxiliary target, and readout remain additional resources. The phase-query convention also differs from a value-table implementation that fetches and then erases a value; Boyer and colleagues explicitly count two such table lookups per iteration.\[39\]

Our four-candidate case has success 1 and needs no repetition in the ideal model. More generally, if a fresh run succeeds with probability $p$ and proposed answers can be checked, $R$ independent runs fail together with probability $(1-p)^R$. The verification cost belongs in the count.

Repeatedly measuring the same collapsed register does not create independent fresh trials. Nor is majority voting the universal rule for search outputs or period candidates: one should use the task’s specified verification procedure.

<a name="section-71-7"></a>

## 71.7 A Different Structure: Modular Periodicity

Consider $g(x)=2^x\bmod 15$. Its repeating values are:

| $x$ modulo 4 | $g(x)$ |
|--------------|--------|
| 0            | 1      |
| 1            | 2      |
| 2            | 4      |
| 3            | 8      |

The least positive period is 4, since $2^{4}\equiv1 \pmod{15}$ and neither exponent 1 nor 2 gives 1.

Use a 16-state first register and a four-qubit function register. Initialize both to zero, prepare the first uniformly, and coherently evaluate $g$ while retaining $x$:

$$
\frac14\sum_{x=0}^{15}|x\rangle|0\rangle
\longmapsto
\frac14\sum_{x=0}^{15}|x\rangle|g(x)\rangle.
$$

As in [Chapter 70](chapter-70.md), a reversible XOR embedding extends the specified action to a unitary on every target value. For a general modular-exponentiation algorithm, constructing the arithmetic and cleaning its workspace are substantive parts of the cost.

Each function value occurs with probability $1/4$. Conditional on observing $g(j)$, where $j\in\{0,1,2,3\}$, the first register becomes

$$
|C_j\rangle=\frac12\sum_{k=0}^{3}|j+4k\rangle.
$$

These are coherent residue-class superpositions. If the function register is ignored, the first register is the mixture $(1/4)\sum_j|C_j\rangle\langle C_j|$. It still retains coherence within each class. Ignoring the function register does not mean measuring every address.

<a name="section-71-8"></a>

## 71.8 The Fourier Sum Selects Four Frequencies

**[Definition 71.8.1](chapter-71.md#section-71-8).** Define the positive-sign quantum Fourier transform by

$$
F_Q|x\rangle
=\frac1{\sqrt Q}\sum_{y=0}^{Q-1}
e^{2\pi ixy/Q}|y\rangle.
$$

The inner product of two columns is a normalized geometric sum: 1 for identical columns and 0 otherwise. Thus $F_{Q}$ is unitary. The opposite sign gives its inverse; the sign convention must remain explicit.

For $Q=16$, the amplitude of $y$ in $F_{16}|C_{j}\rangle$ is

$$
A_j(y)=\frac18e^{2\pi ijy/16}
\sum_{k=0}^{3}e^{2\pi iky/4}.
$$

The sum is 4 when $y$ is divisible by 4 and 0 otherwise. Therefore

$$
F_{16}|C_j\rangle
=\frac12\sum_{\ell=0}^{3}
e^{2\pi ij\ell/4}|4\ell\rangle.
$$

Measurement gives $0,4,8,12$, each with probability 1/4. The offset $j$ changes phases but not these probabilities. Averaging over unobserved function outcomes gives the same distribution.

By contrast, replacing $|C_{j}\rangle$ by the classical mixture of its four address basis states gives a uniform Fourier distribution over all 16 outcomes. Each basis state has equal Fourier probabilities, and an incoherent mixture cannot recover the canceled cross terms.

<!-- FIGURE_INSERT_BEGIN 44 -->

<a name="figure-44"></a>

### Figure 44. The Fourier transform tests retained coherence

<img src="../images/plate-44.svg" alt="Figure 44. The Fourier transform tests retained coherence. The full reading and scope follow this plate.">

The same four address probabilities lead to different frequency distributions depending on whether the residue-class amplitudes retain their relative phases. $$ |C_1\rangle=\frac12\bigl(|1\rangle+|5\rangle+|9\rangle+|13\rangle\bigr),\quad F_{16}|x\rangle=\frac14\sum_{y=0}^{15}e^{2\pi ixy/16}|y\rangle. $$

**Reading the figure.** Each plotted height is a probability on a shared vertical scale. A four-periodic residue class in a 16-address register produces support at frequencies $0,4,8,12$. An equally weighted classical mixture of those addresses instead produces a flat distribution after the same unitary transform.

**Scope.** The exact $Q=16$, period-four constructed example of [Chapter 71](chapter-71.md), with this book’s positive-exponent Fourier convention. The classical mixture is $\rho=\tfrac14\sum_{k=0}^{3}|1+4k\rangle\langle1+4k|$. Samples constrain the period; an individual outcome need not determine it.

\[Drawing: see [Figure 44](chapter-71.md#figure-44) in the PDF.\]

<!-- FIGURE_INSERT_END 44 -->

<a name="section-71-9"></a>

## 71.9 Samples Need Interpretation and Verification

The Fourier measurement is a sample, not a direct announcement of the period.

| Outcome $y$ | $y/16$ in lowest terms | Information about the period  |
|-------------|------------------------|-------------------------------|
| 0           | 0                      | Uninformative                 |
| 4           | 1/4                    | Candidate 4                   |
| 8           | 1/2                    | Candidate 2, a proper divisor |
| 12          | 3/4                    | Candidate 4                   |

Candidate 2 fails because $2^{2}\bmod 15=4$. Candidate 4 passes because $2^{4}\bmod 15=1$. In this example, rejecting its smaller positive divisors 1 and 2 also establishes that 4 is the least order. In general, a successful power check alone certifies a multiple of the order, not automatically its minimality.

A fresh sample gives a denominator 4 with probability 1/2 here. Repetition can supply missing information; one should not silently interpret the denominator 2 sample as the full period.

For the verified $r=4$, the value $2^{r/2}=4$ is neither 1 nor −1 modulo 15. The factor step gives

$$
\gcd(2^2-1,15)=3,\qquad
\gcd(2^2+1,15)=5.
$$

The outputs can be checked classically: $3\times5=15$. For general bases and moduli, unsuitable orders or trivial greatest common divisors require another attempt.\[40\]

<a name="section-71-10"></a>

## 71.10 The Toy Register and the General Algorithm

The 16-state example makes the cancellation exact because the period 4 divides 16. It does not satisfy the usual general order-finding register-size condition $M^{2}\leq Q<2M^{2}$ for modulus $M=15$.

Choosing $Q=256$ satisfies that condition and uses eight first-register qubits. The same period-four construction then gives Fourier peaks $0,64,128,192$. Dividing by $Q$ again gives $0,1/4,1/2,3/4$.

For a general period $r$ that does not divide $Q$, the finite geometric sums produce peaks near multiples of $Q/r$ rather than only exact integer peaks. Continued fractions convert sufficiently accurate samples $y/Q$ into rational candidates; the denominator bounds, approximation accuracy, and probability of obtaining useful samples require proof.

Shor’s general algorithm supplies those ingredients together with efficient coherent modular arithmetic and classical postprocessing.\[40\] The displayed 15 example illustrates the mechanism; it does not reproduce that general proof or establish a hardware advantage.

The general input length is the number of bits representing $M$. A small Fourier calculation or a circuit specialized to the already known period cannot substitute for a uniform algorithm on growing inputs.

<a name="section-71-11"></a>

## 71.11 Two Mechanisms, Two Kinds of Useful Output

| Construction       | Pattern used                             | Transformation                     | Useful output                    |
|--------------------|------------------------------------------|------------------------------------|----------------------------------|
| Unique-mark search | Predicate marking one address            | Repeated phase flip and reflection | A marked address                 |
| Period finding     | Equal function values on residue classes | Fourier transformation             | A sample constraining the period |

Search concentrates probability at a solution. Period finding can leave several equally likely outcomes because several frequencies carry related information.

Neither construction makes every evaluated function value readable. Their usefulness depends on the relation between the prepared state, the allowed operation, and the measured feature.

The oracle and diffuser are unitary involutions; their composition supplies the search rotation. The Fourier transform is a different unitary with a different action. A common language of phase and interference does not identify these algorithms.

<a name="section-71-12"></a>

## 71.12 What the Resource Claim Must Count

For each example, retain separately the input promise, state preparation, coherent function access, workspace cleanup, transformation gates and depth, readout, classical verification, precision, and fresh repetitions.

One Grover iteration means one phase query under the stated convention; it does not mean one elementary gate. A Fourier transform is not a free change of notation when it must be physically implemented. The selected modern circuit treatment keeps the phase-query and gate counts separate.\[41\]

The probability of the useful event also belongs to the claim. Exact success in the ideal four-candidate case, high probability near a search stopping point, and partial-information period samples have different repetition requirements.

The oppositional structures are likewise distinct: marked/unmarked, relative sign reversal, reinforcement/cancellation, coherent superposition/classical mixture, forward/inverse transformation, and successful/unsuccessful inference. Their objects and operations have now been specified.

\[39\] Michel Boyer, Gilles Brassard, Peter Høyer, and Alain Tapp, “Tight bounds on quantum searching,” arXiv:quant-ph/9605034v1, 23 May 1996. Selected unique-solution recurrence, iteration/stopping formula, and table-lookup convention. The four-candidate and classical exact-query calculations are developed explicitly here. <https://arxiv.org/pdf/quant-ph/9605034>

\[40\] Peter W. Shor, “Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer,” arXiv:quant-ph/9508027v2, 25 January 1996. Selected §5 order-finding, Fourier, register-size, continued-fraction, and factor-recovery passages. The exact $Q=16$ and $Q=256$ controls are illustrative constructions, not a complete audit of the general algorithm. <https://arxiv.org/pdf/quant-ph/9508027>

\[41\] Ronald de Wolf, Quantum Computing: Lecture Notes, version 6, 27 August 2026. Selected [Chapter 7](chapter-7.md) phase-query/reflection treatment and [Chapter 5](chapter-5.md) period-finding preparation. The 239-page book is not read or audited in full. <https://homepages.cwi.nl/~rdewolf/qcnotes.pdf>
