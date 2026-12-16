[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 494](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=494) · [Previous](chapter-68.md) · [Next](chapter-70.md)

# CHAPTER 69 Classical Turing Machines and Logic Circuits

A transition rule can inspect very little while acting on a configuration that contains much more. A circuit can describe one update, or a bounded sequence of updates, without becoming the same physical architecture as the machine it simulates.

This chapter constructs a complete binary incrementer, proves its behavior on every permitted input, and translates both its arithmetic function and its machine evolution into circuit descriptions. The translations state the information and resources retained.

<a name="section-69-1"></a>

## 69.1 The Machine Model and Its Conventions

**[Definition 69.1.1](chapter-69.md#section-69-1).** Use a deterministic one-tape machine

$$
M=(Q,\Sigma,\Gamma,\square,\delta,q_{\mathrm{start}},q_{\mathrm{halt}}),
\qquad
\delta:(Q\setminus\{q_{\mathrm{halt}}\})\times\Gamma
\longrightarrow Q\times\Gamma\times\{L,R,S\}.
$$

Here $Q$ and $\Gamma$ are finite, $\Sigma\subseteq \Gamma$ is the input alphabet, and the blank □ belongs to $\Gamma$ but not $\Sigma$. A rule $\delta(q,a)=(q',b,d)$ means: read $a$ in state $q$, write $b$, enter $q'$, and move in direction $d$. The displacements of $L,R,S$ are $-1,+1,0$.

Tape cells are indexed by the integers. At every finite time, only finitely many cells differ from blank. Entering the designated halt state ends the computation; $\delta$ has no rule from that state.

Allowing a stationary move and a tape unbounded in both directions specifies this conventional variant. The incrementer below uses those conventions directly.

The model distinguishes finite instructions from potentially growing storage. It supplies no actual device with infinitely many manufactured cells.

<a name="section-69-2"></a>

## 69.2 A Control State Is One Component of a Configuration

Write a complete configuration as

$$
c=(q,\tau,h),
\qquad
\tau:\mathbb Z\longrightarrow\Gamma,
\qquad h\in\mathbb Z,
$$

where $\tau$ is blank outside a finite set. If $\delta(q,\tau(h))=(q',b,d)$, the induced configuration update is

$$
F_M(q,\tau,h)=(q',\,\tau[h\leftarrow b],\,h+\Delta(d)).
$$

The local instruction table $\delta$ and the full update $F_{M}$ have different domains. Turing’s original account already distinguishes the finite control condition from the complete tape-and-head configuration.\[35\]

Knowing $q$ alone generally does not determine even the next control state. Knowing the pair $(q,\tau(h))$ determines the immediate instruction, but need not determine the next scanned symbol.

For example, start Seek at cell 0 on tapes 00 and 01. Both have the same current state and scanned symbol 0. Both execute the same right move. Their next scanned symbols differ. The local action description therefore cannot replace the configuration for predicting a whole run.

<a name="section-69-3"></a>

## 69.3 The Complete Six-Rule Incrementer

Let $Q=\{\mathrm{Seek},\mathrm{Carry},\mathrm{Halt}\}$, $\Sigma=\{0,1\}$, and $\Gamma=\{0,1,\square\}$. Start in Seek at cell 0. The nonempty input word $w$ occupies cells 0 through $n-1$, with its most significant bit on the left; every other cell is blank. Leading zeros are permitted.

| Current state | Read | Write | Move | Next state |
|---------------|------|-------|------|------------|
| Seek          | 0    | 0     | $R$  | Seek       |
| Seek          | 1    | 1     | $R$  | Seek       |
| Seek          | □    | □     | $L$  | Carry      |
| Carry         | 1    | 0     | $L$  | Carry      |
| Carry         | 0    | 1     | $S$  | Halt       |
| Carry         | □    | 1     | $S$  | Halt       |

These are all six nonhalting state/symbol pairs. Halt has no outgoing rule.

Seek finds the right boundary. Carry turns trailing ones into zeros until it finds a zero to replace by one, or reaches the blank immediately before an all-ones input.

The blank differs from the digit 0. In particular, Carry on blank creates a new leading digit. Carry itself is a control instruction about pending addition; it is not an extra numeral digit.

<a name="section-69-4"></a>

## 69.4 Two Complete Runs

The following trace lists the tape word remaining in the original input cells, the control state, and the head index after each step. All omitted cells are blank.

| Step | State | Cells 0–3 | Head |
|------|-------|-----------|------|
| 0    | Seek  | 0111      | 0    |
| 1    | Seek  | 0111      | 1    |
| 2    | Seek  | 0111      | 2    |
| 3    | Seek  | 0111      | 3    |
| 4    | Seek  | 0111      | 4    |
| 5    | Carry | 0111      | 3    |
| 6    | Carry | 0110      | 2    |
| 7    | Carry | 0100      | 1    |
| 8    | Carry | 0000      | 0    |
| 9    | Halt  | 1000      | 0    |

The step at the right blank is a genuine transition. The final write is another. Counting only digit changes would omit part of the specified computation.

For input 111, Seek visits head indices $0,1,2,3$, then enters Carry at 2. The remaining configurations are:

| Step | State | Cells −1–2 | Head |
|------|-------|------------|------|
| 4    | Carry | □111       | 2    |
| 5    | Carry | □110       | 1    |
| 6    | Carry | □100       | 0    |
| 7    | Carry | □000       | −1   |
| 8    | Halt  | 1000       | −1   |

Both outputs represent eight. Their positions differ: the second occupies cells −1 through 2. The machine does not automatically move its head back to cell 0 or relocate its output.

Our output convention reads the contiguous nonblank block from left to right. It preserves the original width unless overflow adds one leading cell.

<a name="section-69-5"></a>

## 69.5 Why Every Permitted Input Halts Correctly

**[Result 69.5.1](chapter-69.md#section-69-5).** Let $k$ be the number of trailing ones in an $n$-bit input. After exactly $n$ Seek moves and one boundary transition, the tape is unchanged and Carry scans cell $n-1$.

After $j$ Carry-on-1 transitions, for $0\leq j\leq k$, the last $j$ original bits have become zero, every earlier input bit is unchanged, and the head is at $n-1-j$. This invariant follows directly by induction on $j$.

If $k<n$, write $w=u0 1^k$. After $k$ such transitions, the head scans that 0; the final rule gives output $u1 0^k$ and halts. The suffix values change from $2^k-1$ to $2^k$, an increase of one.

If $k=n$, the input is $1^{n}$. Carry replaces all $n$ ones by zeros and reaches cell −1. Writing 1 there produces $1\,0^{n}$, increasing the represented value from $2^{n}-1$ to $2^{n}$.

Thus the six rules compute the successor of every nonempty finite binary input, including those with leading zeros. The proof covers arbitrary $n$; the two displayed runs are witnesses, not its substitute.

Under the stated transition count,

$$
t(w)=n+k+2,\qquad 0\leq k\leq n,
\qquad n+2\leq t(w)\leq2n+2.
$$

The distinct cells visited are 0 through $n$ in the nonoverflow case, and −1 through $n$ in the overflow case: $n+1$ or $n+2$ cells. These are bounds for this machine and this space convention.

<a name="section-69-6"></a>

## 69.6 One Controller Step Has a Boolean Circuit

Finite states and tape symbols can be encoded as fixed-width bit strings. For illustration use the state codes $\mathrm{Seek}\mapsto00$, $\mathrm{Carry}\mapsto01$, $\mathrm{Halt}\mapsto10$, and the symbol codes $\square\mapsto00$, $0\mapsto01$, $1\mapsto10$ for the separate symbol carrier.

The repeated code 00 has two typed roles; it does not identify Seek with blank. The unused pattern 11 needs a convention if a total Boolean circuit is desired.

Let $q_{1}q_{0}$ and $a_{1}a_{0}$ be the encoded current state and symbol. A row-selector $m_{q,a}$ is the conjunction of the four literals matching that row. For example,

$$
m_{{\mathrm{Carry}},0}
=(\neg q_1)\land q_0\land(\neg a_1)\land a_0.
$$

For the six nonhalting rows, the next-state Halt indicator and right-move indicator are

$$
H_{\mathrm{next}}=m_{{\mathrm{Carry}},0}\lor m_{{\mathrm{Carry}},\square},
\qquad
R_{\mathrm{cmd}}=m_{{\mathrm{Seek}},0}\lor m_{{\mathrm{Seek}},1}.
$$

Every encoded output bit is similarly the OR of the row-selectors that require that bit to be 1. This constructs a finite controller circuit from the complete table. It is a concrete instance of the truth-table construction from [Chapter 63](chapter-63.md).

Registers holding a configuration can feed such logic repeatedly. A combinational circuit alone does not store the unbounded tape, implement its addressing, or supply repeated clocked updates.

<a name="section-69-7"></a>

## 69.7 A Direct Circuit for the Arithmetic Function

The same numerical task also has a circuit that need not reproduce Seek’s walk.

Number input bits from the least significant end: $b_{0},\ldots,b_{n-1}$. Set $c_{0}=1$ and use

$$
y_i=b_i\mathbin{\oplus}c_i,\qquad
c_{i+1}=b_i\land c_i
\quad(0\leq i<n).
$$

This is a chain of half-adder stages. The final carry $c_{n}$ is retained as an overflow bit. The local arithmetic identity

$$
b_i+c_i=y_i+2c_{i+1}
$$

telescopes after multiplication by $2^{i}$:

$$
\sum_{i=0}^{n-1}b_i2^i+1
=\sum_{i=0}^{n-1}y_i2^i+c_n2^n.
$$

The fixed circuit emits $n+1$ bits $c_{n}y_{n-1}\ldots y_{0}$. The machine emits $n$ bits when $c_{n}=0$ and $n+1$ when $c_{n}=1$. Removing only the circuit’s extra leading zero when $c_{n}=0$ makes the word conventions agree, while preserving any leading zeros of the original $n$-bit input.

With XOR and AND counted as gates, this construction uses $n$ of each before simplification and has depth $O(n)$. Replacing XOR by a fixed AND/OR/NOT circuit preserves those asymptotic upper bounds. They describe this construction, without asserting optimality.

<!-- FIGURE_INSERT_BEGIN 41 -->

<a name="figure-41"></a>

### Figure 41. One answer, two retained histories

<img src="../images/plate-41.svg" alt="Figure 41. One answer, two retained histories. The full reading and scope follow this plate.">

The six-rule Turing incrementer and a direct ripple-carry circuit compute the same successor. What each construction retains about the computation is different. $$ (0111)_2+1=(1000)_2,\qquad n=4,\quad k=3,\quad t_{\mathrm{machine}}=n+k+2=9. $$

**Reading the figure.** The upper track records three points in a nine-transition machine run; it does not suppress the intervening steps from the count. The lower track implements the numerical successor directly, stage by stage, without simulating the machine’s head motion.

**Scope.** The machine begins on cell 0 with the four-bit input $0111$ and uses the six rules and output conventions of [Chapter 69](chapter-69.md). The circuit uses the same number representation but an extra overflow wire. This is an example of function preservation, not equivalence of internal processes or physical runtimes.

\[Drawing: see [Figure 41](chapter-69.md#figure-41) in the PDF.\]

<!-- FIGURE_INSERT_END 41 -->

<a name="section-69-8"></a>

## 69.8 Unrolling the Machine Itself

A different circuit translation reproduces configurations.

**[Result 69.8.1](chapter-69.md#section-69-8).** Fix a machine $M$, an input length $n$, and a positive step budget $T$. Extend its halted configurations by $\bar{F}_M(c)=c$ so that all runs have a well-defined description at time $T$. This padding convention does not turn a halted machine into one that performs additional original steps.

In $T$ moves, the head cannot escape the interval $[-T,T]$. A window from $-T-1$ through $n+T$ contains the input, every possible visited cell, and blank guard cells.

Label each cell by its symbol and either “no head” or its control state when the head is there. For fixed $M$, each label uses a constant number of bits. The next label at cell $i$ depends only on the present labels at $i-1,i,i+1$: a head can write at its current cell and can enter a neighbor. Once halted, all labels remain fixed.

Each local update is a fixed finite truth table, hence a constant-size Boolean circuit. Define its unused or invalid patterns arbitrarily while preserving its action on valid configurations. Replicate the local circuits across the window and then through $T$ time layers.

This explicit construction gives

$$
\text{size}=O\!\left(T(n+T)\right),
\qquad
\text{depth}=O(T),
$$

using bounded-fan-in gates, with constants depending on $M$. Initialization contributes $O(n+T)$ additional gates or fixed wires. If $T\geq n$, the size bound is $O(T^{2})$.

The output can be the entire encoded time-T configuration. A desired decision bit or padded output record must then be selected or decoded explicitly. The construction is an upper bound, not a claim that every machine requires that many gates.

<a name="section-69-9"></a>

## 69.9 What the Translation Preserves

Let $E$ encode the windowed configurations and let $C_{\mathrm{step}}$ be one layer of the preceding construction. For the valid configurations under consideration,

$$
C_{\mathrm{step}}(E(c))=E(\overline F_M(c)).
$$

Induction gives agreement after $T$ layers. This is an exact relation between specified encodings and operations.

Encoding only the control state generally cannot satisfy the corresponding relation for the whole evolution, as the earlier two-tape-content example showed. The failure concerns information lost by the encoding.

The direct increment circuit preserves the chosen input/output arithmetic. The layered simulation preserves intermediate configurations as well. These are different translation requirements and can have different costs.

Neither identifies Boolean gate evaluation with head motion as a physical process. A hardware implementation additionally supplies storage, timing, signal representation, and connectivity.

<a name="section-69-10"></a>

## 69.10 A Circuit Family Needs a Generation Rule

**[Definition 69.10.1](chapter-69.md#section-69-10).** One fixed combinational circuit has finitely many inputs. For arbitrary input lengths use a family $\{C_{n}\}$. Effective uniformity means that one terminating algorithm, given $n$ in a specified encoding, produces $C_{n}$. Efficiency claims must also bound the generator’s resources.\[36\]

For the incrementer, a generator can emit the $n$ half-adder stages directly. For a machine with a computable common time bound $T(n)$, it can emit the configuration layers described above.

Conversely, an effective generator and a finite circuit evaluator form an algorithm. For a total machine without a supplied time bound, a generator can simulate all finitely many $n$-bit inputs until all halt, obtain a maximum running time, and then build a circuit. This may be prohibitively costly, but it explains why effectiveness and efficiency are separate requirements.

Variable-length outputs require padding and a length or delimiter convention. Partial computations that can diverge need an additional treatment; a finite total circuit at each length does not directly represent nontermination.

**[Result 69.10.2](chapter-69.md#section-69-10).** Uniformity prevents a hidden source of answers. If $A$ is an undecidable subset of positive integers, choose $C_{n}$ to ignore its inputs and output 1 exactly when $n\in A$. Every individual circuit is trivial, but a terminating generator for the family would decide $A$. Existence of all the circuits therefore does not supply an effective algorithm.

<a name="section-69-11"></a>

## 69.11 Finite Checks, Proofs, and Measured Resources

Exhaustively checking every $n$-bit input verifies one finite truth table. It can reveal a missing blank rule, an overflow error, or an incorrect head position. It does not establish behavior at every greater width.

The incrementer’s induction establishes termination and numerical correctness for all permitted lengths. The local-update construction and its layer induction establish the stated simulation for arbitrary finite budgets. These are distinct general arguments.

A resource comparison must retain its units. Machine transitions, Boolean gates, circuit depth, visited cells, description length, and elapsed physical time measure different things. Fewer arithmetic gates than simulated tape updates can reflect a better implementation of the same function.

The construction’s $T$ is a budget, while $t(w)$ is an actual halting time. A circuit unrolled for $T$ steps can report whether halting has occurred by then. Failure to halt within that budget does not establish eventual nontermination.

<a name="section-69-12"></a>

## 69.12 The Oppositions Carried by the Computation

The incrementer distinguishes digit 0 from digit 1, either digit from blank, Seek from Carry, movement from writing, and a running configuration from a halted one. These pairs act on different carriers.

Carry-on-1 changes a digit by complementation, but incrementing a whole word is not bitwise complement. At fixed width, successor has modular behavior; the present machine instead retains overflow by extending the output. Forward deterministic evolution also need not have a unique inverse on the whole configuration space.

The essential record is the machine specification, admissible input, complete configuration, transition convention, output decoder, and measured resource. The corresponding circuit record adds encoding, gate basis, size, depth, and family generation.

\[35\] A. M. Turing, “On Computable Numbers, with an Application to the Entscheidungsproblem,” Proceedings of the London Mathematical Society, series 2, 42 (1936–37), 230–265. Selected §§1–2 on finite control, scanned symbols, and complete configurations. The present finite-input incrementer and halting conventions are specified independently. <https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf>

\[36\] John E. Savage, Models of Computation: Exploring the Power of Computing, [Chapter 3](chapter-3.md), “Machines with Memory,” selected controller/unrolling and Turing/circuit passages; [Chapter 8](chapter-8.md), “Complexity Classes,” selected §8.13 on circuit families, uniform generation, and output encodings. The local-label simulation and its stated bounds are constructed explicitly here. <https://cs.brown.edu/people/jsavage/book/pdfs/ModelsOfComputation_Chapter3.pdf> <https://cs.brown.edu/people/jsavage/book/pdfs/ModelsOfComputation_Chapter8.pdf>
