[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 333](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=333) · [Previous](chapter-47.md) · [Next](chapter-49.md)

# CHAPTER 48 Representational Capacity and Its Limits

A small symbolic system can be useful across a vast range of situations. Its usefulness can grow through new interpretations, combinations, and questions. The number of distinctions made by one fixed message remains a separate matter.

The six-line system makes both features visible. It supplies sixty-four patterns, yet those patterns can classify more than sixty-four things and participate in indefinitely many applications. We need to identify what the finite count bounds.

<a name="section-48-1"></a>

## 48.1 Six Positions, Sixty-Four Words

Concepts · [Finite](appendix-i.md#term-finite)

Retain EX03’s encoding from bottom to top, with 0 assigned to yin and 1 to yang for the book’s calculations. Its formal code space is

$$
\mathcal H=\{0,1\}^6,\qquad |\mathcal H|=2^6=64.
$$

There are two choices at each of six distinguished positions. Multiplying those choices counts sixty-four words. The all-zero and all-one words are two members of that space, rather than its only alternatives.

This is a count of syntactically admitted words. A particular application may use fewer. Constraints between positions can rule out some combinations, while a particular population may fail to realize others.

The count also assigns no probabilities. Admitting every combination does not establish that a process produces the words uniformly or that its six recorded bits are statistically independent.

<a name="section-48-2"></a>

## 48.2 What Exact Recovery Requires

Concepts · [Representation](appendix-i.md#term-representation)

**[Result 48.2.1](chapter-48.md#section-48-2).** Let $X$ be the admitted situations, $e:X\to H$ an encoding into a nonempty $H\subseteq\mathcal H$, and $q:X\to V$ the answer the task requires. Suppose a decoder $D:H\to V$ satisfies

$$
D(e(x))=q(x)\qquad\text{for every }x\in X.
$$

If two situations have the same code, their required answers must agree. Otherwise the decoder would need to return two different answers on the same input.

Consequently,

$$
|q(X)|\le |e(X)|\le |H|\le64.
$$

The bound concerns different exactly recoverable answers. If $q$ identifies the entire situation, exact encoding requires $|X|\leq64$. If $q$ asks only for a classification, $X$ can be much larger, even infinite.

One pattern can therefore represent many situations by assigning them the same class. It cannot, using that pattern alone under a fixed decoding rule, identify which of those situations occurred.

<a name="section-48-3"></a>

## 48.3 An Infinite Domain with Sixty-Four Classes

Take $X=\mathbb{R}^{6}$. Interpret the six positions as answers to six threshold questions:

$$
e(x_1,\ldots,x_6)
=\bigl(\mathbf1_{[0,\infty)}(x_1),\ldots,
\mathbf1_{[0,\infty)}(x_6)\bigr).
$$

Every word occurs: choose $x_{i}=1$ for a 1 and $x_{i}=-1$ for a 0. Each word also represents infinitely many vectors. For example, $(1,1,1,1,1,1)$ and $(2,2,2,2,2,2)$ both produce 111111.

The code answers all six threshold questions exactly. It does not recover the six magnitudes, distinguish zero from a positive value, or identify a unique vector. These losses follow from the chosen predicates.

Thus the represented domain’s size and the number of distinguishable classes are different counts. An infinite application domain does not violate the sixty-four-word limit; it makes the many-to-one nature of this encoding explicit.

A pattern can also name a set of possibilities. That set can be infinite while the code still selects among at most sixty-four such reported sets.

<a name="section-48-4"></a>

## 48.4 Six Bits: Which Information Quantity?

For a finite source variable $M$ and encoded word $Y=e(M)$, use Chapter 43’s probability-based definitions. The finite-alphabet bounds give

$$
I(M;Y)\le H(Y)\le\log_2 64=6.
$$

The last bound follows by comparison with the uniform law: $H(Y)=6-\sum_y p_y\log_2(64p_y)$, and the subtracted divergence is nonnegative. Equality $H(Y)=6$ requires all sixty-four words to have probability $1/64$. If $Y$ is a deterministic encoding, $I(M;Y)=H(Y)$; the source can still contain distinctions that $Y$ loses.

This bounds average entropy and mutual information. It is not a six-bit ceiling on the surprisal of each individual outcome.

For example, assign one word probability $1/4096$ and distribute the remaining probability equally among the other sixty-three. The rare word’s surprisal is $-\log_{2}(1/4096)=12$ bits. The whole source’s entropy is approximately 5.979 bits, below six.

The unusual observation was more surprising than an outcome of a uniform sixty-four-word source. It has not created a sixty-fifth codeword or enlarged the six binary positions. A claim about “information in a message” must specify whether it means code length, average uncertainty, source-record dependence, or the surprisal of the observed outcome.

<a name="section-48-5"></a>

## 48.5 Context Changes What Can Be Recovered

Suppose a source case is $m=(c,j)$, where $c\in\{0,1\}$ identifies a context and $j\in\{0,\ldots,63\}$ identifies an alternative within it. There are 128 admitted cases. Transmit only the six-bit representation of $j$.

The received word identifies $j$ but leaves $c$ unresolved. If the receiver already knows $c$, it can recover the complete pair $(c,j)$. Across the two contexts, the same sixty-four words can therefore serve 128 different cases.

| Available record                   | Number of record values | Recovery of the source pair        |
|------------------------------------|-------------------------|------------------------------------|
| Word $j$ alone                     | 64                      | Two compatible contexts per word   |
| Context $c$ and word $j$           | 128                     | Exact recovery of $(c,j)$          |
| Word $j$ with $c$ fixed in advance | 64                      | Exact recovery within that context |

For a uniform source over the 128 pairs, the full source entropy is seven bits. Knowing $c$ leaves six bits to be supplied by $j$. The jointly available context and word distinguish all 128 cases; the word alone does not.

Shared context need not be retransmitted on every use, but its availability must be part of the recovery account. An unknown choice of dictionary cannot perform the work of a known dictionary.

<!-- FIGURE_INSERT_BEGIN 17 -->

<a name="figure-17"></a>

### Figure 17. A code does not carry its context for free

<img src="../images/plate-17.svg" alt="Figure 17. A code does not carry its context for free. The full reading and scope follow this plate.">

A six-bit message can name one of sixty-four alternatives. Two contexts double the number of source cases, but not the capacity of the unchanged message alone. $$ M=(c,j),\quad c\in\{0,1\},\quad 0\le j<64,\qquad Y=e(M)=j. $$

**Reading the figure.** Each square represents one codeword, not one binary digit. The two source grids contain 128 distinct pairs; the destination grid contains the 64 six-bit messages. The outlined cells illustrate two cases whose codeword is identical.

**Scope.** The stipulated finite model of [Chapter 48.5](chapter-48.md#section-48-5). A known context can enable exact decoding of the source pair; an unknown or redundant label adds no new distinction. No equal-probability assumption is needed for the count.

\[Drawing: see [Figure 17](chapter-48.md#figure-17) in the PDF.\]

<!-- FIGURE_INSERT_END 17 -->

<a name="section-48-6"></a>

## 48.6 Accounting for Context

For finite variables, the corresponding conditional bound is

$$
I(M;Y\mid C)\le H(Y\mid C)\le6
$$

when $Y$ has at most sixty-four values in each known context. The complete record $(C,Y)$ can distinguish more because it includes another variable.

Including a context label does not necessarily add information. If $C$ is calculated from $Y$, such as the parity of its six bits, the pair $(C,Y)$ still has only sixty-four possible values. Its context coordinate repeats a distinction already determined by the word.

More generally, adding a label increases useful information about a target only when it resolves something relevant that the previous record left open. A new field can be constant, redundant, or unrelated to that target.

The same accounting applies to a message’s time, location, color, or orientation. If the receiver uses one of these to distinguish sources, it belongs in the record whose capacity is being assessed. Calling it context does not make its contribution disappear.

<a name="section-48-7"></a>

## 48.7 Transformations Organize the Space

EX03’s line complementation $C$ sends each bit to its opposite. It is a bijection of $\mathcal H$: applying it twice restores the original word. Reversal and the stated line rotation are also bijections. Each reorganizes the same sixty-four words.

Displaying $x$ together with $C(x)$ creates a twelve-position display, but only sixty-four such displays are possible. Once $x$ is known, its complement is determined. The second half supplies a relation and can support a consistency check; it does not supply six independent message bits.

A different representation can identify each word with its complement, retaining only the unordered pair $\{x,C(x)\}$. No word equals its complement, so these pairs partition $\mathcal H$ into thirty-two classes. Recovering which member occurred requires a further distinction.

For a uniform original word, the pair label has entropy five bits and leaves one bit of uncertainty about the original. The transformation itself lost nothing; the decision to identify its two related states discarded a distinction.

Opposites can therefore structure a representation without increasing its number of independent choices. Whether their exchange preserves or loses information depends on what the resulting record retains.

<a name="section-48-8"></a>

## 48.8 Sequences Expand the Message Space

If a message contains $n$ ordered words and every sequence is admitted, its space is

$$
\mathcal H^n,\qquad |\mathcal H^n|=64^n=2^{6n}.
$$

Two words permit 4,096 sequences; three permit 262,144. The increase comes from additional positions. Repeating one word twice under a fixed rule instead permits only sixty-four doubled messages.

Constraints between successive words can reduce the sequence count. Probabilities can reduce its entropy below the logarithm of that count. Symbol boundaries and ordering also belong to the protocol.

A finite alphabet can support arbitrarily long finite messages. There is then no single finite bound on the lengths allowed across the entire language. For each fixed length $n$, however, the stated finite bound applies. Indefinitely extensible expression and unlimited information in one word of fixed length remain different claims.

<a name="section-48-9"></a>

## 48.9 Finite Expressions Can Denote Infinite Objects

The finite expression $\mathbb{N}$ denotes an infinite set under a mathematical convention. A finite rule can define an infinite sequence, such as the sequence whose every entry is zero. A universal statement can concern every member of an infinite domain.

These are legitimate forms of infinite reference. They do not require the expression to select independently among all members of the set or all possible infinite sequences.

The all-zero rule fixes every later entry through the same condition. It does not leave an independently chosen bit at every position for the finite expression to communicate. Similarly, naming the real line does not identify an arbitrary real number on it.

A representation’s extension, its consequences under agreed rules, and the alternatives distinguishable by a particular message are therefore separate questions. The finite-code bound constrains the last question. It does not prohibit finite definitions of infinite structures.

<a name="section-48-10"></a>

## 48.10 Dictionaries, Pointers, and Expansion

Suppose sixty-four words are assigned to sixty-four long documents. A receiver with that dictionary can use one word to retrieve an entire document. The recovered text may be thousands of pages long.

The word selects one of sixty-four stored alternatives. The dictionary supplies their detailed contents. Replacing the dictionary can change what the same word retrieves, but a receiver needs the appropriate dictionary to carry out that interpretation.

Likewise, a short instruction can generate a long output under an agreed procedure. The expansion combines the instruction with the procedure and any other inputs. Output length is not a count of independently selected distinctions carried by the instruction alone.

This leaves room for substantial expressive power. A compact language can coordinate access to accumulated knowledge, organize reasoning, and guide further inquiry. Its success depends partly on what its users already know and what its operations produce.

<a name="section-48-11"></a>

## 48.11 A Ceiling Is Not a Guarantee

Sixty-four formal words give an upper bound on distinctions available from one such word. A practical protocol might admit only 000000 and 111111. It then uses six positions to select between two source alternatives. Under a fair choice, its source entropy is one bit.

A physical receiver might merge even those two alternatives. Conversely, extra measurements or known context can help recover distinctions that one readout misses, as the preceding chapter showed.

Capacity also leaves the task’s quality unsettled. A sixty-four-class partition can answer the intended question exactly, or merge the one difference on which a decision depends. The count alone does not assess that choice.

For the six-line system, the productive question is therefore which distinctions a particular interpretation assigns to the positions, which combinations it admits, what context supplies, and what inference the resulting word supports. Historical or divinatory validity does not follow from the combinatorial count.
