[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 484](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=484) · [Previous](chapter-67.md) · [Next](chapter-69.md)

# CHAPTER 68 Entanglement and the Structure of the Joint State

Two preparations can agree on every observation confined to either subsystem and still disagree on a measurement of their correlations. The missing information belongs to the joint description. Entanglement makes this distinction especially sharp, but ordinary correlated mixtures already warn against reconstructing a whole from its marginals.

The example uses two distinguishable qubits, $A$ and $B$, with a specified tensor partition. All Pauli outcomes below are dimensionless ±1. For physical spin components, the corresponding outcomes carry the factor $\hbar/2$.

<a name="section-68-1"></a>

## 68.1 Product Structure Depends on the Declared Subsystems

Concepts · [Entanglement](appendix-i.md#term-entanglement)

The joint space is $H_{A}\otimes H_{B}$, with computational basis $\lvert00\rangle$, $\lvert01\rangle$, $\lvert10\rangle$, $\lvert11\rangle$. A pure product state has the form $|u\rangle_A\otimes|v\rangle_B$. A pure state is entangled across $A|B$ when it has no such factorization.

**[Result 68.1.1](chapter-68.md#section-68-1).** For a normalized two-qubit vector,

$$
|\psi\rangle=a|00\rangle+b|01\rangle+c|10\rangle+d|11\rangle,
\qquad
C_\psi=\begin{pmatrix}a&b\\c&d\end{pmatrix},
$$

product factorization is equivalent to $\operatorname{rank}(C_{\psi})=1$, or $ad-bc=0$. A product gives an outer product of its two coefficient columns. Conversely, a nonzero rank-one matrix factors into two columns, which can be normalized while absorbing an overall phase.

Superposition alone therefore does not establish entanglement: $(|00\rangle+|10\rangle)/\sqrt{2}=|+\rangle\otimes|0\rangle$ is a product.

The partition matters. An abstract four-dimensional space does not by itself identify which operations belong to $A$ and which to $B$. Changing local coordinates preserves the product/entangled distinction; choosing a different identification of the subsystems changes the question being asked.

<a name="section-68-2"></a>

## 68.2 Mixed Separability Is an Existence Claim

Concepts · [Entanglement](appendix-i.md#term-entanglement) · [Mixture](appendix-i.md#term-mixture)

**[Definition 68.2.1](chapter-68.md#section-68-2).** A product density state is $\rho_{A}\otimes\rho_{B}$. Its local measurement probabilities factor. A separable density state allows shared classical randomness:

$$
\rho_{AB}=\sum_k p_k\,\rho_A^{(k)}\otimes\rho_B^{(k)},
\qquad p_k\geq0,\qquad \sum_kp_k=1.
$$

Each factor is a density operator. An entangled density state admits no decomposition of this form. A correlated separable state generally differs from the single product $\rho_{A}\otimes\rho_{B}$.

The criterion asks whether some product ensemble exists. One displayed ensemble of entangled vectors cannot establish mixed-state entanglement: $I_{4}/4$ is both the uniform mixture of the four computational product states and the uniform mixture of the four Bell states.

For a pure density state $\lvert\psi\rangle\langle\psi\rvert$, separability reduces to vector factorization. To see why, refine any proposed product ensemble into pure product terms. For every $w$ perpendicular to $\psi$, its expectation in the ensemble is a sum of nonnegative squared overlaps and equals zero. Every term of positive weight must therefore lie in the one-dimensional span of $\psi$. A product term can lie there only if $\psi$ itself is a product.

For a general mixed state, saying that its “components are mixed” is ambiguous. Reduced states, ensemble terms, and physical subsystems are different objects.

<a name="section-68-3"></a>

## 68.3 What a Reduced State Retains

Concepts · [Entanglement](appendix-i.md#term-entanglement) · [Mixture](appendix-i.md#term-mixture)

**[Definition 68.3.1](chapter-68.md#section-68-3).** Define the local density operators by $\rho_A=\operatorname{tr}_B\rho_{AB}$ and $\rho_B=\operatorname{tr}_A\rho_{AB}$. In a product basis,

$$
(\rho_A)_{ij}=\sum_b(\rho_{AB})_{ib,jb},
\qquad
\operatorname{tr}\!\left[\rho_{AB}(M_A\otimes I_B)\right]
=\operatorname{tr}(\rho_A M_A).
$$

The second identity follows by inserting the first. It says that the reduced state retains every local expectation, including every local effect probability. It does not retain all joint expectations.

For a pure bipartite state, diagonalizing its coefficient matrix by singular value decomposition gives the Schmidt form

$$
|\psi\rangle=\sum_r\sqrt{\lambda_r}\,
|u_r\rangle_A|v_r\rangle_B,
\qquad \lambda_r>0,\qquad \sum_r\lambda_r=1.
$$

**[Result 68.3.2](chapter-68.md#section-68-3).** The two local families are orthonormal. Partial tracing gives reduced eigenvalues $\lambda_{r}$ on both sides. Thus a pure joint state is a product exactly when either reduced state has rank one; more than one Schmidt term means entanglement.

That criterion requires joint purity. Mixed local states alone do not certify entanglement in an arbitrary joint preparation.

<a name="section-68-4"></a>

## 68.4 The Same Local States, Two Different Wholes

Concepts · [Entanglement](appendix-i.md#term-entanglement) · [Mixture](appendix-i.md#term-mixture) · [Superposition](appendix-i.md#term-superposition)

The shared example compares

$$
|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2},
\qquad
\rho_\Phi=|\Phi^+\rangle\langle\Phi^+|,
\qquad
\rho_{\mathrm{mix}}=\frac{|00\rangle\langle00|+|11\rangle\langle11|}{2}.
$$

In the ordered computational basis,

$$
\rho_\Phi=\frac12
\begin{pmatrix}
1&0&0&1\\
0&0&0&0\\
0&0&0&0\\
1&0&0&1
\end{pmatrix},
\qquad
\rho_{\mathrm{mix}}=\frac12
\begin{pmatrix}
1&0&0&0\\
0&0&0&0\\
0&0&0&0\\
0&0&0&1
\end{pmatrix}.
$$

Both give $\rho_{A} = \rho_{B} = I_{2}/2$. Yet $\rho_{\Phi}$ has purity $\operatorname{tr}(\rho_{\Phi}^{2})=1$, whereas $\operatorname{tr}(\rho_{\mathrm{mix}}^{2})=1/2$. The Bell vector has $ad-bc=1/2$ and is entangled; the mixture is separable by its displayed preparation.

The off-diagonal terms $\lvert00\rangle\langle11\rvert$ and $\lvert11\rangle\langle00\rvert$ distinguish coherent superposition from classical mixing in this basis.

For the pure Bell pair, each reduced entropy is $-\operatorname{tr}(\rho_{A}\log_{2}\rho_{A})=1$ bit, the maximal two-qubit pure-state entanglement, conventionally one ebit. The separable mixture has the same local entropies. Reduced entropy is therefore an entanglement measure here only under the pure-joint-state premise.

<!-- FIGURE_INSERT_BEGIN 39 -->

<a name="figure-39"></a>

### Figure 39. Equal local states, unequal joint correlations

<img src="../images/plate-39.svg" alt="Figure 39. Equal local states, unequal joint correlations. The full reading and scope follow this plate.">

Two preparations have exactly the same reduced density operators, $\rho_A=\rho_B=I_2/2$, yet can be distinguished by comparing outcomes of complementary joint measurements: $$ \rho_{\Phi}=|\Phi^+\rangle\langle\Phi^+|,\quad |\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2},\qquad \rho_{\mathrm{mix}}=\frac{|00\rangle\langle00|+|11\rangle\langle11|}{2}. $$

**Reading the figure.** Each $2\times2$ grid gives the joint probabilities for ordered outcomes $(A,B)\in\{+1,-1\}^2$. The upper row matches between preparations. The lower row separates them. Neither subsystem alone reveals the distinction because each local measurement is individually unbiased in both preparations.

**Scope.** The probabilities are for the two stated states and matched local Pauli $Z$ or $X$ tests on identically prepared pairs. The statistics distinguish these preparations; this comparison alone is not a universal entanglement test. Shading encodes probability, not an extra outcome.

\[Drawing: see [Figure 39](chapter-68.md#figure-39) in the PDF.\]

<!-- FIGURE_INSERT_END 39 -->

<a name="section-68-5"></a>

## 68.5 Complementary Correlations Expose the Difference

Recall $Z=\operatorname{diag}(1,-1)$ and $X|0\rangle=|1\rangle$, $X|1\rangle=|0\rangle$. The $X$ eigenstates are $|\pm\rangle$. Expanding the Bell vector gives

$$
|\Phi^+\rangle=\frac{|++\rangle+|--\rangle}{\sqrt2}.
$$

For measurements on identically prepared pairs, the complete distributions are:

| Preparation and local tests | $\Pr(+,+)$ | $\Pr(+,-)$ | $\Pr(-,+)$ | $\Pr(-,-)$ | Mean product |
|-----------------------------|------------|------------|------------|------------|--------------|
| Bell pair, $Z$ and $Z$      | 1/2        | 0          | 0          | 1/2        | 1            |
| Mixture, $Z$ and $Z$        | 1/2        | 0          | 0          | 1/2        | 1            |
| Bell pair, $X$ and $X$      | 1/2        | 0          | 0          | 1/2        | 1            |
| Mixture, $X$ and $X$        | 1/4        | 1/4        | 1/4        | 1/4        | 0            |

Each individual outcome remains unbiased. The difference appears when the two records are compared.

$Z\otimes Z$ fixes both $\lvert00\rangle$ and $\lvert11\rangle$. $X\otimes X$ exchanges them, preserving their coherent sum but giving zero expectation on either computational product term separately.

This distinguishes the two specified preparations statistically. A single matching $X$ outcome does not identify the preparation with certainty, and the table alone does not imply that every possible source displaying some correlation is entangled.

<a name="section-68-6"></a>

## 68.6 A Separability Bound Makes the Diagnosis Explicit

A stronger test can exclude every separable two-qubit state under trusted Pauli measurements.

Write a qubit density operator as $(I+r_{x}X+r_{y}Y+r_{z}Z)/2$. Positivity gives $|r|\leq1$, since its eigenvalues are $(1\pm|r|)/2$. For a product state with local vectors $r$ and $s$,

$$
\left|\langle X\otimes X+Z\otimes Z\rangle\right|
=|r_xs_x+r_zs_z|
\leq\sqrt{r_x^2+r_z^2}\sqrt{s_x^2+s_z^2}
\leq1.
$$

Convex averaging preserves this bound for every separable state. The Bell pair gives 2; the classical mixture gives 1. The violation certifies entanglement within this declared state-and-measurement model.

This is an entanglement witness, not yet a Bell-inequality test without trusted local quantum descriptions. The assumptions under which a numerical bound holds are part of what the bound establishes.

<a name="section-68-7"></a>

## 68.7 Four Bell States, Different Joint Signs

Complete the Pauli family with

$$
Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},
\qquad
|\Phi^\pm\rangle=\frac{|00\rangle\pm|11\rangle}{\sqrt2},
\qquad
|\Psi^\pm\rangle=\frac{|01\rangle\pm|10\rangle}{\sqrt2}.
$$

These four orthonormal states all reduce locally to $I_{2}/2$. Their joint signs differ:

| Bell state | $\langle Z\otimes Z\rangle$ | $\langle X\otimes X\rangle$ | $\langle Y\otimes Y\rangle$ |
|------------|-----------------------------|-----------------------------|-----------------------------|
| $\Phi^{+}$ | 1                           | 1                           | −1                          |
| $\Phi^{-}$ | 1                           | −1                          | 1                           |
| $\Psi^{+}$ | −1                          | 1                           | 1                           |
| $\Psi^{-}$ | −1                          | −1                          | −1                          |

Locally, $XZ=-ZX$. Jointly, the two minus signs cancel:

$$
(X\otimes X)(Z\otimes Z)
=(Z\otimes Z)(X\otimes X)=-Y\otimes Y.
$$

Thus the two commuting joint parity observables have a common Bell eigenbasis. Their eigenvalues label the four states; the $Y$ parity is minus their product. This does not assign simultaneous definite values to local $X$ and $Z$. A joint parity measurement and separate local measurements can have different disturbance even when they reveal the same one parity.\[34\]

A local $Z$ operation changes $\Phi^{+}$ to $\Phi^{-}$; a local $X$ changes $\Phi^{+}$ to $\Psi^{+}$. Local unitaries preserve separability in both directions and preserve the Schmidt coefficients. A change from agreement to opposition in one named test therefore need not change the amount of entanglement.

<!-- FIGURE_INSERT_BEGIN 40 -->

<a name="figure-40"></a>

### Figure 40. Four locally identical states have four joint sign profiles

<img src="../images/plate-40.svg" alt="Figure 40. Four locally identical states have four joint sign profiles. The full reading and scope follow this plate.">

All four Bell preparations have the same two local density operators. Two commuting joint parity tests nevertheless identify four distinct patterns, whose remaining $Y$ parity is determined by the first two signs. $$ |\Phi^\pm\rangle=\frac{|00\rangle\pm|11\rangle}{\sqrt2},\quad |\Psi^\pm\rangle=\frac{|01\rangle\pm|10\rangle}{\sqrt2},\qquad \rho_A=\rho_B=\tfrac12I_2. $$

**Reading the figure.** Each quadrant represents one Bell state with definite $XX$ and $ZZ$ eigenvalues. The four states differ only in joint sign profiles here; every local single-qubit state is $I_2/2$. The $YY$ sign follows from the operator identity.

**Scope.** [Chapter 68.7](chapter-68.md#section-68-7): ideal two-qubit Bell states and Pauli parity observables. Joint parity compatibility does not mean local $X$ and $Z$ commute; the figure is not a claim that the two local measurements reveal both joint parities without disturbance.

\[Drawing: see [Figure 40](chapter-68.md#figure-40) in the PDF.\]

<!-- FIGURE_INSERT_END 40 -->

<a name="section-68-8"></a>

## 68.8 The Singlet and Geometric Opposition

For the singlet $\Psi^{-}$, the table extends to arbitrary unit measurement axes $a$ and $b$. Let $\sigma_{a}=a_{x}X+a_{y}Y+a_{z}Z$ and $\Pi_{s}(a)=(I+s\sigma_a)/2$, with $s=\pm1$. Its density operator is

$$
\rho_s=\frac14\left(I\otimes I-X\otimes X-Y\otimes Y-Z\otimes Z\right).
$$

Using $\operatorname{tr}(\sigma_i\sigma_j)=2\delta_{ij}$ in $\operatorname{tr}[\rho_s\Pi_s(a)\otimes\Pi_t(b)]$ gives

$$
\Pr(s,t\mid a,b)=\frac{1-st\,a\cdot b}{4},
\qquad
E(a,b)=\sum_{s,t}st\,\Pr(s,t\mid a,b)=-a\cdot b.
$$

Equal axes give opposite outcomes, perpendicular axes zero mean product, and reversed axes agreement. All marginals remain 1/2.

The separable mixture of $\lvert01\rangle$ and $\lvert10\rangle$ also gives perfect $Z$ opposition, but its correlation is only $-a_zb_z$. Rotating both tests away from $Z$ distinguishes the preparations.

Even within pure states, opposition along one axis does not measure entanglement. The normalized family $\cos\theta|01\rangle-\sin\theta|10\rangle$, $0\leq\theta\leq\pi/2$, always gives $Z$ opposition. Its endpoints are products, its interior is entangled, and its $X$ and $Y$ correlations are $-\sin2\theta$.

The singlet’s minus sign under exchanging $A$ and $B$ is a global phase, leaving its density state unchanged. Antisymmetry, negative correlation, vector negation, and entanglement remain distinct statements.

<a name="section-68-9"></a>

## 68.9 No-Signaling Concerns Unconditioned Outcomes

**[Result 68.9.1](chapter-68.md#section-68-9).** Suppose Alice applies a local operation, keeps no selected outcome, and has no intervening interaction with Bob. Represent the operation by operators $K_{k}$ on $A$ satisfying $\sum_k K_k^\dagger K_k=I_A$:

$$
\rho'_{AB}
=\sum_k(K_k\otimes I_B)\rho_{AB}(K_k^\dagger\otimes I_B).
$$

For every Bob effect $F_{B}$, cyclicity of the full trace gives

$$
\begin{aligned}
\operatorname{tr}\!\left[\rho'_{AB}(I_A\otimes F_B)\right]
&=\sum_k\operatorname{tr}\!\left[
\rho_{AB}(K_k^\dagger K_k\otimes F_B)\right]\\
&=\operatorname{tr}\!\left[\rho_{AB}(I_A\otimes F_B)\right].
\end{aligned}
$$

Therefore $\rho'_B=\rho_{B}$. Bob’s unconditioned local statistics do not reveal Alice’s choice of such a trace-preserving operation. This holds for entangled and separable joint states alike.

The locality and trace-preservation premises matter. A selected outcome branch need not preserve trace, and a later joint interaction is a different operation. No-signaling does not say that the joint state cannot change.

<a name="section-68-10"></a>

## 68.10 Conditioning Requires a Record

**[Definition 68.10.1](chapter-68.md#section-68-10).** If outcome $k$ is retained, define its unnormalized Bob state and its probability by

$$
\widetilde\rho_B^{\,k}
=\operatorname{tr}_A\!\left[
(K_k\otimes I)\rho_{AB}(K_k^\dagger\otimes I)\right],
\quad
p_k=\operatorname{tr}\widetilde\rho_B^{\,k},
\quad
\rho_B^{\,k}=\frac{\widetilde\rho_B^{\,k}}{p_k}\quad(p_k>0).
$$

The average $\sum_k p_k\rho_B^k$ remains $\rho_{B}$.

For $\Phi^{+}$, Alice’s ideal $Z$ outcome + selects Bob’s $\lvert0\rangle$; outcome − selects $\lvert1\rangle$. Her $X$ outcomes select $\lvert+\rangle$ or $\lvert-\rangle$. Both outcome-forgotten ensembles average to $I_{2}/2$.

For the classical 00/11 mixture, a $Z$ outcome selects the same computational state on Bob’s side. Conditioning is therefore not unique to entanglement. Its $X$ outcomes, however, leave Bob’s conditional state $I_{2}/2$, unlike the coherent pair.

Alice cannot choose which random outcome occurs. Bob needs the setting and outcome record to identify the conditional subensemble. Communicating that record is an additional physical process; the selected description supplies no independent faster-than-light message.

<a name="section-68-11"></a>

## 68.11 Which Operations Need the Joint Description

Local unitary changes can rearrange correlations while preserving entanglement. Independent local channels also update the reduced states locally. If their operators are $K_{k}$ and $L_{l}$, summing the unused side with its completeness relation gives $\rho_A'=\sum_k K_k\rho_A K_k^\dagger$ and the corresponding formula for $B$.

A joint interaction can require information absent from the two marginals. Define CNOT on basis vectors by

$$
U_{\mathrm{CNOT}}|a,b\rangle=|a,a\mathbin{\oplus}b\rangle,
\qquad a,b\in\{0,1\}.
$$

It is a basis permutation and is its own inverse. It sends $|+\rangle|0\rangle$ to $\Phi^{+}$, and sends $\Phi^{+}$ and $\Phi^{-}$ to $|+\rangle|0\rangle$ and $|-\rangle|0\rangle$ respectively.

The two Bell inputs had identical marginals; the output $A$ states differ. Consequently, an encoding that retains only $(\rho_{A},\rho_{B})$ admits no exact deterministic update for this joint operation on all joint inputs. This repeats the earlier question of whether an operation descends through a proposed encoding.

By contrast, forgetting the outcome of a local computational-basis measurement on one half of $\Phi^{+}$ sends $\rho_{\Phi}$ to $\rho_{\mathrm{mix}}$. It preserves both marginals while removing this pair’s entanglement. CNOT is invertible on the joint state; this dephasing channel is many-to-one.

<a name="section-68-12"></a>

## 68.12 Bell Inequalities Add a Different Set of Assumptions

Consider settings $x,y\in\{0,1\}$, outcomes $s,t\in\{\pm1\}$, and a local probabilistic model

$$
\Pr(s,t\mid x,y)
=\int d\lambda\,p(\lambda)\,
\Pr(s\mid x,\lambda)\,\Pr(t\mid y,\lambda).
$$

**[Definition 68.12.1](chapter-68.md#section-68-12).** The same $p(\lambda)$ is assumed independent of the chosen settings. Define the correlation $E_{xy}$ and $S=E_{00} + E_{01} + E_{10} - E_{11}$.

For deterministic responses $A_{0},A_{1},B_{0},B_{1}\in\{\pm1\}$, the expression $A_{0}(B_{0} + B_{1})+A_{1}(B_{0} - B_{1})$ equals ±2: exactly one parenthesis vanishes. Stochastic responses are convex mixtures of deterministic ones, so $|S|\leq2$. This is the CHSH bound under the stated factorization and setting-independence assumptions.\[34\]

For the singlet choose $A_{0}=Z$, $A_{1}=X$, $B_{0}=(Z+X)/\sqrt{2}$, $B_{1}=(Z-X)/\sqrt{2}$. The correlation formula gives

$$
(E_{00},E_{01},E_{10},E_{11})
=\frac{1}{\sqrt2}(-1,-1,-1,1),
\qquad S=-2\sqrt2.
$$

The quantum prediction violates that model’s bound while each marginal stays unbiased. A violation and a signaling channel are different criteria.

These are ideal model predictions. An experimental inference additionally needs specified sampling, setting generation, detection, and statistical treatment; the calculation does not itself validate an apparatus.

<a name="section-68-13"></a>

## 68.13 Entanglement and a Chosen Bell Test Have Different Thresholds

A useful controlled family is singlet mixed with white noise:

$$
\rho_v=v\rho_s+(1-v)\frac{I_4}{4},
\qquad 0\leq v\leq1.
$$

Every member has marginals $I_{2}/2$ and correlation $E_{v}(a,b)=-v a\cdot b$. Here $v$ is the mixing weight; the singlet overlap is $(1+3v)/4$.

**[Result 68.13.1](chapter-68.md#section-68-13).** The separability boundary can be proved directly. At $v=1/3$, uniformly mix the six product preparations $|j+\rangle|j-\rangle$ and $|j-\rangle|j+\rangle$ for $j=X,Y,Z$. Their average is

$$
\rho_{1/3}=\frac14\left[
I\otimes I-\frac{X\otimes X+Y\otimes Y+Z\otimes Z}{3}\right].
$$

For $v\leq1/3$, use $\rho_{v}=3v\rho_{1/3}+(1-3v)I_{4}/4$, an explicit separable decomposition.

For $v>1/3$, transpose only $B$’s matrix indices. This maps $|a,b\rangle\langle c,d|$ to $|a,d\rangle\langle c,b|$. The resulting eigenvalues are $(1-3v)/4$ once and $(1+v)/4$ three times. Every separable state’s partial transpose is positive: it is a convex sum of $\rho_A^{(k)}\otimes(\rho_B^{(k)})^T$, each positive. The negative eigenvalue therefore proves entanglement. No converse criterion in arbitrary dimensions is needed.

For this family, optimization over nontrivial projective Pauli-axis CHSH tests, without filtering or other preprocessing, gives

$$
|S|_{\max}=2\sqrt2\,v.
$$

Indeed $|S|\leq v(|b_{0} + b_{1}|+|b_{0} - b_{1}|)\leq2\sqrt{2}v$; the last inequality follows by squaring, using the orthogonality of the sum and difference, and their squared lengths summing to 4. Orthogonal Bob axes and suitably aligned Alice axes attain the bound.

Thus entanglement begins above $v=1/3$, while these CHSH tests violate 2 only above $v=1/\sqrt{2}$. Absence of this violation does not prove separability or establish a local model for every measurement, inequality, or protocol. Constant-output observables can attain the classical value 2 when the restricted spin-test maximum is smaller; they do not change the violation threshold.

<a name="section-68-14"></a>

## 68.14 What Belongs to the Whole

A local state is complete for local probabilities. It need not be complete for joint probabilities or for predicting marginals after a joint interaction. This limitation already occurs for classical correlated distributions; entanglement adds the failure of every convex product-state description.

The relevant opposition record therefore includes the tensor partition, preparation, purity, local and joint observables, outcome labels, transformations, and retained records. Equal and opposite signs concern specified tests. Separability concerns the joint state. No-signaling concerns unconditioned local statistics under specified operations.

Entanglement can serve as a resource without being a communication channel by itself. Quantum teleportation requires a shared pair, a joint measurement, two transmitted classical bits, and a correction. Nor does entanglement alone establish computational speedup: a task and a resource comparison remain necessary.

\[34\] John Preskill, Lecture Notes for Ph219/CS219, [Chapter 4](chapter-4.md), “Quantum Entanglement,” 2 November 2001. Selected Bell-state, joint-parity, CHSH, mixed-separability, and partial-transpose passages; definitions and finite calculations are developed explicitly here. Earlier note \[31\] supplies the state framework; selected Schmidt-decomposition and conditional-ensemble passages were also consulted. No complete chapter, experimental-status, or protocol-security audit is claimed. <https://www.preskill.caltech.edu/ph229/notes/chap4_01.pdf> <https://www.preskill.caltech.edu/ph219/chap2_15.pdf>
