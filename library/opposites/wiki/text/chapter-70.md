[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 502](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=502) · [Previous](chapter-69.md) · [Next](chapter-71.md)

# CHAPTER 70 Reversible and Quantum Computation

A deterministic rule supplies one successor. A reversible rule must also preserve enough information to identify its predecessor. Quantum evolution adds coherent amplitudes while imposing a stronger global constraint: the transformation must preserve inner products and have a unitary inverse.

These requirements concern complete descriptions. Retaining a result while forgetting its input, workspace, clock, or measurement record can change which transformations remain reversible.

<a name="section-70-1"></a>

## 70.1 Reversibility Depends on the Retained Map

For a finite logical carrier $S$, a reversible gate is a bijection $G:S\to S$. A sequence $G_{L}\cdots G_{1}$ is undone by $G_{1}^{-1}\cdots G_{L}^{-1}$: reverse the order and invert each operation.

Ordinary AND maps four input pairs to two possible outputs. The output 0 has three predecessors, so AND alone has no inverse. A reversible implementation must retain additional distinctions.

The previous incrementer illustrates another level. Numerical successor is one-to-one on nonnegative integers, but its whole configuration update can merge configurations. Put Carry at cell 0 on an otherwise blank tape. Whether cell 0 initially contains 0 or blank, the corresponding rule writes 1, enters Halt, and stays at 0. The successor configurations are identical.

These are distinct global configurations, even though both need not be initial configurations under the earlier input convention. Their merger prevents using that unchanged full update as a unitary map on all configuration basis states.

Reversibility of the computed function, the instruction-level evolution, and a restricted input/output interface are therefore separate questions.

<a name="section-70-2"></a>

## 70.2 Toffoli Retains the Inputs

The Toffoli gate is the permutation

$$
T(a,b,c)=\bigl(a,b,c\mathbin{\oplus}(a\land b)\bigr),
\qquad a,b,c\in\{0,1\}.
$$

| Input abc | Output abc |
|-----------|------------|
| 000       | 000        |
| 001       | 001        |
| 010       | 010        |
| 011       | 011        |
| 100       | 100        |
| 101       | 101        |
| 110       | 111        |
| 111       | 110        |

Only the last two basis strings are exchanged. The controls $a,b$ remain available, and applying the same controlled flip twice restores $c$. Thus $T^{-1}=T$.

With $c=0$, the final target contains $\operatorname{AND}(a,b)$. The three-bit output retains enough information to distinguish all four input pairs.

**[Definition 70.2.1](chapter-70.md#section-70-2).** More generally, for a specified Boolean function $f$ with an $m$-bit output, define

$$
U_f|x,y\rangle=|x,y\mathbin{\oplus}f(x)\rangle.
$$

The XOR is componentwise. This is a permutation, and $U_{f}^{2}=I$, even when $f$ is many-to-one. Initialization $y=0$ makes the output register contain $f(x)$; an unknown initial $y$ instead gives its XOR with $f(x)$.

Defining this map does not provide an efficient circuit for an arbitrary $f$. Its construction remains a resource question.

<!-- FIGURE_INSERT_BEGIN 42 -->

<a name="figure-42"></a>

### Figure 42. A reversible computation retains the distinction

<img src="../images/plate-42.svg" alt="Figure 42. A reversible computation retains the distinction. The full reading and scope follow this plate.">

An ordinary Boolean AND gate merges inputs. The Toffoli transformation produces the AND result on a prepared target while retaining the two controls. $$ f(a,b)=a\land b,\qquad T(a,b,c)=(a,b,c\oplus(a\land b)),\qquad T^2=I. $$

**Reading the figure.** The left map cannot be inverted from its single output bit. The right map is the restriction of a reversible three-bit permutation to the prepared inputs $c=0$. Its outputs are distinct. On the full eight-element carrier, Toffoli exchanges $110$ and $111$ and fixes the other six strings.

**Scope.** This is logical reversibility on a finite binary carrier. The gate is not a physical energy model. Copying a computational-basis value is not a license to clone an arbitrary unknown quantum state, and reversible embedding alone establishes no algorithmic speedup.

\[Drawing: see [Figure 42](chapter-70.md#figure-42) in the PDF.\]

<!-- FIGURE_INSERT_END 42 -->

<a name="section-70-3"></a>

## 70.3 Compute, Retain the Output, Then Uncompute

A reversible implementation can accumulate workspace information instead of overwriting it. Suppose a reversible circuit $V$ satisfies

$$
V|x,0^w,0^m\rangle=|x,g_x,f(x)\rangle.
$$

Append an $m$-bit target $z$. Apply $V$, XOR the computed output into $z$, and apply $V^{\dagger}$ to the first three registers:

$$
\begin{aligned}
|x,0^w,0^m,z\rangle
&\longmapsto |x,g_x,f(x),z\rangle\\
&\longmapsto |x,g_x,f(x),z\mathbin{\oplus}f(x)\rangle\\
&\longmapsto |x,0^w,0^m,z\mathbin{\oplus}f(x)\rangle.
\end{aligned}
$$

The desired result survives while the work registers return to their prepared state. This is the compute–copy–uncompute strategy developed by Bennett.\[37\]

The copying operation here copies computational-basis values by controlled XOR. On a coherent superposition it acts linearly; it does not clone an arbitrary unknown quantum state. For example, copying the computational label of $\lvert+\rangle$ into $\lvert0\rangle$ produces the Bell state $(\lvert00\rangle+\lvert11\rangle)/\sqrt{2}$, rather than $\lvert+\rangle\lvert+\rangle$.

Unwanted workspace records can obstruct later interference. In a state $\sum_x\alpha_x|x\rangle|g_x\rangle$, tracing out the workspace multiplies an $x,x'$ off-diagonal term by $\langle g_{x'}|g_{x}\rangle$. Orthogonal records remove that coherence from the retained subsystem. Proper uncomputation restores a common work state. Discarding the workspace alone does not guarantee that restoration.

<a name="section-70-4"></a>

## 70.4 Logical and Physical Reversibility

Logical reversibility describes the retained information map. Thermodynamic reversibility describes an ideal physical process with no entropy production. A logical permutation does not specify such a physical process.

A physical gate also has controls, energy exchange, noise, preparation, and timing. A Toffoli truth table supplies no energy-per-operation estimate, and a mathematically invertible circuit may have a dissipative implementation.

Conversely, globally reversible dynamics can appear many-to-one after environmental records are ignored. That is reversibility of a larger description together with loss in a reduced description; it does not establish record-free erasure.

Bennett’s construction restores correlated intermediate records by reversing the operations that created them. It does not make arbitrary unknown data disappear while leaving every other degree of freedom unchanged.

Thus logical invertibility, thermodynamic reversibility, unitary evolution of an isolated model, and engineering efficiency require their own descriptions.

<a name="section-70-5"></a>

## 70.5 Permutations Extend to Quantum Gates

A permutation of an orthonormal computational basis extends linearly to a unitary operator. Its matrix has one 1 in every row and column, so its adjoint is its inverse.

**[Result 70.5.1](chapter-70.md#section-70-5).** Consequently, Toffoli and the reversible map $U_{f}$ act consistently on superpositions:

$$
U_f\!\left(\sum_x\alpha_x|x\rangle|0^m\rangle\right)
=\sum_x\alpha_x|x\rangle|f(x)\rangle.
$$

This coherent evaluation does not expose a readable list of all values $f(x)$. A computational-basis measurement samples an outcome according to the Born rule.

For an $L$-gate circuit,

$$
U=U_L\cdots U_1,\qquad
U^{-1}=U^\dagger=U_1^\dagger\cdots U_L^\dagger.
$$

The inverse schedule applies $U_{L}^{\dagger}$ first. Even when individual gates are involutions, their composition need not be one. Reversing the schedule remains essential.

Classical reversible computation follows one definite basis configuration. Quantum computation can preserve relative phases between different configurations. Reversibility supplies a condition for both; it does not by itself supply a quantum algorithmic advantage.

<a name="section-70-6"></a>

## 70.6 A Phase Becomes an Output Distinction

Recall the Hadamard gate $H$ and Pauli $Z$. Since $H|0\rangle=|+\rangle$, $H^{2}=I$, and $Z|+\rangle=|-\rangle$,

$$
H H|0\rangle=|0\rangle,
\qquad
H Z H|0\rangle=|1\rangle.
$$

The intermediate plus and minus states have the same computational-basis probabilities. The final Hadamard converts their relative-phase difference into a definite output-bit difference.

If the intermediate computational-basis measurement is instead performed and its outcome forgotten, $\lvert+\rangle\langle+\rvert$ becomes $I_{2}/2$. A subsequent Hadamard leaves that density state unchanged, giving equal final probabilities.

Thus replacing coherent evolution by an outcome-forgotten measurement changes the computation. The issue is the specified state transformation and retained record.

This small identity displays an interference mechanism. It establishes no asymptotic speedup.

<a name="section-70-7"></a>

## 70.7 A Quantum Machine Uses Complete Configuration Amplitudes

Let $C$ be the countable set of finite-tape configurations $c=(q,\tau,h)$ for a fixed finite control and tape alphabet. Use the Hilbert space $\ell^{2}(C)$, whose orthonormal basis is $\{|c\rangle:c\in C\}$. A normalized pure state has the form

$$
|\Psi\rangle=\sum_{c\in C}\alpha_c|c\rangle,
\qquad \sum_c|\alpha_c|^2=1.
$$

A finite input begins in a specified basis configuration. Finite branching then gives a finite superposition after any finite number of steps, while $\ell^{2}(C)$ supplies the complete Hilbert space.

A schematic local transition is

$$
U|q,\tau,h\rangle
=\sum_{q',b,d}
\delta\bigl(q,\tau(h);q',b,d\bigr)
|q',\tau[h\leftarrow b],h+\Delta(d)\rangle.
$$

Here the transition entries are complex amplitudes. For the standard two-way-tape variant used in the selected Bernstein–Vazirani treatment, $d$ ranges over $L,R$. Stationary-move variants require their corresponding conditions; the classical table is not transplanted without examination.\[38\]

Tape contents, control state, and head position can all participate in the superposition. A generic triple consisting only of “a Hilbert space, an operator, and a measurement” leaves out locality, finite specification, input encoding, and completion conventions needed to define a computational model.

<a name="section-70-8"></a>

## 70.8 Local Normalization Is Insufficient

For unitary evolution, distinct input configurations must retain their inner products. In matrix form, orthonormal columns require

$$
\sum_d\overline{U_{dc}}U_{dc'}=\delta_{cc'}.
$$

Checking only the $c=c'$ cases verifies individual column lengths and misses cross-column compatibility.

For example,

$$
W=\begin{pmatrix}1&1\\0&0\end{pmatrix}
$$

maps both $\lvert0\rangle$ and $\lvert1\rangle$ to the unit vector $\lvert0\rangle$. Nevertheless, it sends $\lvert+\rangle$ to $\sqrt{2}\lvert0\rangle$ and $\lvert-\rangle$ to zero. It cannot describe a closed quantum evolution.

For a square finite-dimensional matrix, orthonormal columns imply unitarity. In an infinite-dimensional space, an isometry can fail to be onto. The one-way shift $S|n\rangle=|n+1\rangle$ on $n=0,1,\ldots$ satisfies $S^{\dagger}S=I$ but misses $|0\rangle$, so $SS^{\dagger}\neq I$. The bilateral shift on integer-indexed head positions has the inverse shift and is unitary.

The global requirement is therefore

$$
U^\dagger U=UU^\dagger=I.
$$

For a local quantum machine, compatibility must also cover configurations whose different head positions can produce overlapping successors. Bernstein and Vazirani derive local conditions sufficient for their specified machine model; the finite $W$ counterexample establishes only the failure of normalization alone.\[38\]

<a name="section-70-9"></a>

## 70.9 Completion Cannot Be an Unexamined Absorbing State

The previous chapter padded a halted classical configuration by leaving it fixed. That convention was useful for circuit simulation, but it cannot generally be inserted into a unitary machine unchanged.

If an incoming basis configuration $c$ evolves to a halted configuration $f$, while $f$ is also fixed, then

$$
U|c\rangle=|f\rangle,\qquad U|f\rangle=|f\rangle.
$$

The distinct orthogonal inputs have the same successor. Unitarity fails.

A completed output can remain stable while other retained degrees of freedom, such as a clock or head position, continue to change. A carefully defined quantum-machine halting protocol must specify such behavior and the permitted observations.

For the circuit calculations here, we use a simpler convention: a classical procedure specifies a finite gate schedule, the gates are applied, and the designated output register is measured afterward. We do not assume a universal rule for stopping arbitrary superposed computations.

Synchronization, tape alignment, and workspace cleanup matter when different computational paths are meant to interfere.

<a name="section-70-10"></a>

## 70.10 Readout Is an Operation with a Record

For a declared projective readout $\{P_{y}\}$ with $\sum_y P_y=I$, a density state $\rho$ gives

$$
p_y=\operatorname{tr}(P_y\rho),
\qquad
\rho_y=\frac{P_y\rho P_y}{p_y}\quad(p_y>0).
$$

If the outcome is forgotten, the retained state is $\sum_y P_y\rho P_y$. The selected branch and the averaged channel differ from unitary conjugation $U\rho U^{\dagger}$. A general measurement instrument can use operations beyond projective readout, as [Chapter 67](chapter-67.md) explained.

An enlarged system can nevertheless model the creation of a measurement record unitarily. A CNOT sends

$$
(\alpha|0\rangle+\beta|1\rangle)|0\rangle_R
\longmapsto
\alpha|0\rangle|0\rangle_R+\beta|1\rangle|1\rangle_R.
$$

Tracing out $R$ removes the computational off-diagonal terms. Retaining $R$ preserves a larger state on which inverse CNOT can undo this ideal record-creation interaction.

That inverse operation assumes access to the full retained record and coherent control. An accessible classical outcome, an ignored record, and a fully controlled quantum record are different operational conditions.

<a name="section-70-11"></a>

## 70.11 Finite Specification and Accuracy Are Resources

A computation must have a finite effective description. One option is a fixed finite gate set with computable matrix entries and an algorithm generating the circuit family. A quantum-machine formulation similarly restricts how its finitely many transition amplitudes are specified.

For efficient claims, the cost of obtaining the needed precision matters. Bernstein and Vazirani use amplitudes whose real and imaginary parts can be approximated within $2^{-m}$ in time polynomial in $m$. An unexplained arbitrary real constant cannot serve as a free store of answers.\[38\]

**[Result 70.11.1](chapter-70.md#section-70-11).** Approximate gates also accumulate error. Suppose ideal and implemented unitary gates satisfy $\|U_{j}-V_{j}\|\leq\varepsilon_{j}$ in operator norm. Inserting intermediate products and using that unitary factors have norm 1 gives

$$
\left\|U_L\cdots U_1-V_L\cdots V_1\right\|
\leq\sum_{j=1}^{L}\varepsilon_j.
$$

The same bound holds for the distance between their outputs on a normalized input. For computational-basis readout, total variation distance is no larger than that vector distance, by Cauchy–Schwarz applied to the differences of squared amplitudes.

Uniform per-gate error $\varepsilon$ therefore gives the sufficient bound $L\varepsilon$. This is an ideal coherent approximation bound, not a complete model of physical noise. Compilation length, precision generation, calibration, and error correction need their own accounting.

<a name="section-70-12"></a>

## 70.12 A Valid Evolution Still Needs a Resource Comparison

| Resource          | What the specification must retain                              |
|-------------------|-----------------------------------------------------------------|
| Input preparation | Encoding, state preparation, and any data-access procedure      |
| Ancillas          | Their number, required initial states, and availability         |
| Workspace         | Intermediate records and the operations that clean them         |
| Evolution         | Gate basis, count, depth, and permitted interactions            |
| Accuracy          | Approximation rule, physical error model, and success criterion |
| Readout           | Measured register, outcome interpretation, and repetitions      |
| Classical work    | Circuit generation, control, and postprocessing                 |

A known initial ancilla is a resource. The inverse of a computation can restore a particular correlated work register, but it does not supply a universal reset of an arbitrary unknown state at no cost.

A unitary operator can require a very long circuit under the permitted gate set. An invertible circuit can implement an unhelpful transformation. A useful algorithm must connect its transformations to the stated task and justify its resource bounds.

The distinctions carried forward are input/output function versus retained evolution, classical permutation versus coherent transformation, relative phase versus probability, inverse evolution versus discarded record, and valid dynamics versus efficient computation.

\[37\] Charles H. Bennett, “Logical Reversibility of Computation,” IBM Journal of Research and Development 17(6) (1973), 525–532. Selected opening and compute–copy–reverse-workspace discussion. The circuit form and finite checks are developed explicitly here; no complete thermodynamic implementation or energy bound is derived. <https://worrydream.com/refs/Bennett_1973_-_Logical_Reversibility_of_Computation.pdf>

\[38\] Ethan Bernstein and Umesh Vazirani, “Quantum Complexity Theory,” SIAM Journal on Computing 26(5) (1997), 1411–1473. Selected §§3.2–3.5 and §5.2 on finite/effective transition descriptions, configurations, measurement, precision, completion conventions, and well-formedness. No full universal-machine construction, 63-page proof audit, or modern complexity separation is claimed. <https://web.cs.miami.edu/home/burt/learning/csc595.251/Bernstein-Vazirani-QTM.pdf>
