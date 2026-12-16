[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 438](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=438) · [Previous](part-vii.md) · [Next](chapter-63.md)

# CHAPTER 62 Binary Arithmetic: Quantity, Position, and Carry

The word 0111 can represent seven, a pattern of memberships, or a machine’s stored data. Its marks alone do not select among those roles. Even after choosing arithmetic, word length and signed interpretation remain part of the representation.

Carrying changes how a total is represented while preserving that total. Binary addition also shows why an intermediate control value must be retained rather than silently discarded.

<a name="section-62-1"></a>

## 62.1 Digits, Words, and Unsigned Value

**[Definition 62.1.1](chapter-62.md#section-62-1).** Let $B=\{0,1\}$ be the digit alphabet. For a fixed positive width $n$, write a word as $w=b_{n-1}\ldots b_{1}b_{0}\in B^{n}$. The rightmost position has index zero. Define its unsigned value by

$$
U_n(w)=\sum_{i=0}^{n-1}b_i2^i,\qquad
0\le U_n(w)\le2^n-1.
$$

The digit $b_{i}$ is not its positional weight $2^i$; its contribution is $b_{i}2^{i}$. Thus 1101 has value $8+4+0+1=13$. Its zero digit contributes no quantity at that position, but the position is still present.

**[Result 62.1.2](chapter-62.md#section-62-1).** At fixed width, different words have different unsigned values. At the highest differing position $k$, its weight $2^k$ exceeds the total $2^k-1$ of all lower weights, so lower differences cannot cancel it. The $2^{n}$ words consequently represent exactly the integers from zero through $2^{n}-1$.

Across widths, leading zeros can preserve value: $U_{3}(011)=U_{2}(11)=3$. Word equality and equality of represented quantities are therefore different relations. The empty word is excluded from the present input convention.

<a name="section-62-2"></a>

## 62.2 The Interpretation Includes the Width

Unsigned value is one declared interpretation. A two’s-complement signed interpretation of the same $n$-bit word is

$$
S_n(w)=U_n(w)-b_{n-1}2^n
=-b_{n-1}2^{n-1}+\sum_{i=0}^{n-2}b_i2^i.
$$

The lower sum is empty when $n=1$. The signed range is $-2^{n-1}$ through $2^{n-1}-1$. At width four, 1101 has unsigned value 13 and signed value −3.

For unsigned values, extending on the left with zeros preserves the number. To extend a negative two’s-complement word while preserving its signed value, repeat its leading sign bit: 1101 becomes 11101, still representing −3. Extending it as 01101 instead represents positive 13.

These are specified encoding conventions, not different truths asserted about one uninterpreted integer. MIT’s computation-structures material gives the standard positional and two’s-complement framework used here.\[27\]

<a name="section-62-3"></a>

## 62.3 The Complete Column Rule

**[Definition 62.3.1](chapter-62.md#section-62-3).** To add words $a$ and $b$ of width $n$, retain an incoming carry $c_{i}\in B$ at each position. Ordinary addition starts with $c_{0}=0$. At position $i$, define

$$
q_i=a_i+b_i+c_i,\qquad
s_i=q_i\bmod2,\qquad
c_{i+1}=\left\lfloor\frac{q_i}{2}\right\rfloor.
$$

The local integer $q_{i}$ can be 0, 1, 2, or 3. Its output consists of the sum digit $s_{i}$ and a carry to the next position.

| $a_{i}$ | $b_{i}$ | $c_{i}$ | $s_{i}$ | $c_{i+1}$ |
|---------|---------|---------|---------|-----------|
| 0       | 0       | 0       | 0       | 0         |
| 0       | 0       | 1       | 1       | 0         |
| 0       | 1       | 0       | 1       | 0         |
| 0       | 1       | 1       | 0       | 1         |
| 1       | 0       | 0       | 1       | 0         |
| 1       | 0       | 1       | 0       | 1         |
| 1       | 1       | 0       | 0       | 1         |
| 1       | 1       | 1       | 1       | 1         |

A carry is produced when at least two of the three inputs are one. Requiring both operand digits to be one would miss propagation such as $1+0+1$.

On bits, XOR means addition modulo two; AND is one exactly when both inputs are one; OR is one when at least one input is one. The table gives $s_{i} = a_{i}$ XOR $b_{i}$ XOR $c_{i}$ and carry ($a_{i}$ AND $b_{i}$) OR ($a_{i}$ AND $c_{i}$) OR ($b_{i}$ AND $c_{i}$). These are functions on digit values; a logical interpretation can be supplied separately.

<a name="section-62-4"></a>

## 62.4 Why Carry Preserves the Sum

**[Result 62.4.1](chapter-62.md#section-62-4).** Each column satisfies $q_{i} = s_{i}+2c_{i+1}$. Multiplying by its positional weight gives

$$
(a_i+b_i+c_i)2^i=s_i2^i+c_{i+1}2^{i+1}.
$$

Two units at one position equal one unit at the next. Summing over the positions cancels the internal carry terms and yields

$$
U_n(a)+U_n(b)+c_0=U_n(s)+2^nc_n.
$$

This is the correctness relation for the whole addition. The low $n$-bit word and final carry together retain the complete unsigned sum.

Internal carries are intermediate values, not errors. Omitting one before the next column is evaluated changes the calculation. The last carry has a different role: it lies beyond the chosen output width and must either be retained as an extra digit or handled by an explicitly chosen width convention.

<a name="section-62-5"></a>

## 62.5 Incrementing 0111

To increment $w=b_{n-1}\ldots b_{0}$, add an all-zero second word with initial carry $c_{0}=1$. The recurrence reduces to $s_{i} = b_{i}$ XOR $c_{i}$ and $c_{i+1} = b_{i}$ AND $c_{i}$.

Starting with 0111, work from right to left:

| Position $i$ | Input $b_{i}$ | Incoming $c_{i}$ | Output $s_{i}$ | Outgoing $c_{i+1}$ |
|--------------|---------------|------------------|----------------|--------------------|
| 0            | 1             | 1                | 0              | 1                  |
| 1            | 1             | 1                | 0              | 1                  |
| 2            | 1             | 1                | 0              | 1                  |
| 3            | 0             | 1                | 1              | 0                  |

The result is 1000 with final carry zero: seven has become eight.

More generally, a run of $r$ trailing ones contributes $2^r-1$. Increment changes those ones to zeros and the next zero to one, since $(2^r-1)+1=2^r$. Higher digits remain unchanged.

If every input digit is one, the carry passes beyond the existing word. Retaining it extends 111 to 1000. If the width must remain three, the low word is 000 and the final carry is one. These are different output conventions for the same complete calculation.

<a name="section-62-6"></a>

## 62.6 Fixed Width and Two Overflow Questions

**[Result 62.6.1](chapter-62.md#section-62-6).** Keeping only $n$ output bits defines arithmetic modulo $2^{n}$:

$$
U_n(s)\equiv U_n(a)+U_n(b)+c_0\pmod{2^n}.
$$

For unsigned addition, a final carry of one means the complete sum exceeds the largest $n$-bit unsigned value. Three-bit $111+001$ gives complete result 1000, but retained low word 000. Zero is the residue modulo eight, not the original integer sum.

Signed overflow asks whether the mathematical signed result lies outside the range of $S_{n}$. It is not the same test as final carry-out.

At width four, $0111+0001$ produces 1000 with final carry zero. Unsigned $7+1=8$ is correctly represented; signed $+7+1=+8$ is outside the signed range, and interpreting 1000 gives −8.

Conversely, $1111+0001$ produces low word 0000 with final carry one. The signed interpretation is $-1+1=0$, which fits. The unsigned interpretation is $15+1$, which does not fit without the extra bit.

The arithmetic recurrence is unchanged. The representability question depends on the chosen interpretation.

<a name="section-62-7"></a>

## 62.7 XOR Does Not Retain Integer Carry

For two bits with no incoming carry,

$$
a+b=(a\mathbin{\mathrm{XOR}}b)+2(a\mathbin{\mathrm{AND}}b).
$$

The XOR output alone retains only parity. At $a=b=1$, it gives zero while ordinary integer addition gives two.

Applying the identity at every position gives, for equal-width unsigned words,

$$
U_n(a)+U_n(b)
=U_n(a\mathbin{\mathrm{XOR}}b)
+2U_n(a\mathbin{\mathrm{AND}}b).
$$

Here the final expression is ordinary integer arithmetic; multiplication by two can require another output position.

For 0111 and 0001, XOR gives 0110, with value six. Their AND word is 0001, so the integer sum is $6+2=8$. Ordinary addition produces 1000. Calling XOR “addition” is valid for its declared componentwise modulo-two operation, but does not make it carry-retaining positional addition.

<a name="section-62-8"></a>

## 62.8 Word Complement and Arithmetic Negation

At fixed width $n$, let $C_{n}$ flip every digit. Then

$$
U_n(C_n(w))=2^n-1-U_n(w).
$$

Flipping twice restores the word. The value formula depends on width: complementing 011 gives 100, with value four; complementing 0011 gives 1100, with value twelve. Both original words represented three.

Ordinary integer negation of three is −3. A bit flip alone does not perform that operation.

**[Definition 62.8.1](chapter-62.md#section-62-8).** Define $N_{n}(w)$ by complementing and then adding one while retaining $n$ bits. Its unsigned value satisfies

$$
U_n(N_n(w))\equiv-U_n(w)\pmod{2^n}.
$$

It is an additive inverse for the modulo-$2^{n}$ operation. Under signed interpretation it gives the ordinary negated value whenever that value is representable.

For four-bit 0011, flipping gives 1100 and adding one gives 1101, whose signed value is −3. But signed 1000 represents −8. Complementing and adding one returns 1000; positive eight is outside the four-bit signed range. The modular inverse still exists, while ordinary signed negation cannot be represented at that width.

<a name="section-62-9"></a>

## 62.9 The Same Word as a Membership Vector

Fix an ordered carrier $X=(x_{3},x_{2},x_{1},x_{0})$, and let each position report whether its corresponding element belongs to a subset. The word 0111 now describes $A=\{x_{2},x_{1},x_{0}\}$; 0001 describes $B=\{x_{0}\}$.

Bitwise XOR gives 0110, the membership vector for their symmetric difference $\{x_{2},x_{1}\}$. Their union instead has vector 0111.

Interpreting those same input words as unsigned quantities and adding gives 1000. Read again as a membership vector, that output names $\{x_{3}\}$. It is neither the union nor the symmetric difference of $A$ and $B$.

Nothing contradictory occurred. The word carrier was shared, but the operation and interpretation changed. Positional weights matter for quantity; the assigned carrier elements matter for membership.

Logical false and true can be encoded by 0 and 1 through a declared map. Numerical digit values do not acquire that logical role merely from their written shape. The same caution applies when later chapters introduce grades, probabilities, or amplitudes.

<a name="section-62-10"></a>

## 62.10 A Procedure Needs Its Intermediate State

The column procedure retains its position index and incoming carry. Operand digits, output digits, and carry values may all belong to $B$ while performing different roles.

A final carry can become a new leading output digit, but it was not already another input position. Likewise, a machine control state called Carry is not the numeral digit 1. EX12’s later tape implementation will distinguish control states, data symbols, head position, and blanks; a blank is not simply a zero digit.

The stated $n$-column scan performs $n$ local stages. Inputs with $n$ trailing ones propagate the increment carry through all of them. That counts stages in this procedure; it does not prove that every circuit architecture requires $n$ units of physical time. The computation-structures material separately treats carry propagation and alternative adder organizations.\[27\]

An abstract arithmetic identity, a sequential algorithm, a circuit, and a physical implementation therefore need their own resource descriptions.

<a name="section-62-11"></a>

## 62.11 Operations Before Interpretations of Opposition

Binary digits supply two alternatives, but the relations built from them differ. Digit flipping is an involution at fixed width. Modular negation is an additive inverse. XOR combines coordinates without positional carry. Integer addition retains the regrouping that changes the next position.

A theory of opposites can compare these structures precisely by identifying the carrier, interpretation, and operation. Sharing the marks 0 and 1 does not make every distinction classical negation or every cancellation an integer sum.

SOURCE NOTE

\[27\] MIT OpenCourseWare, 6.004 Computation Structures, Spring 2017, selected “1.1 Annotated Slides” and “8.1 Annotated Slides.” <https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c1/c1s1/> and <https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c8/c8s1/>. References for positional and signed encodings, two’s complement, and carry-based adder organization. The column identities, examples, and representation comparisons are developed explicitly in this chapter.
