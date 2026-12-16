[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 296](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=296) · [Previous](chapter-42.md) · [Next](chapter-44.md)

# CHAPTER 43 Information, Uncertainty, and Dependence

A list of possible states does not say how often they occur. A probability distribution does not say what they mean. A dependence between reports does not identify a causal mechanism. Each addition supplies structure that the others leave open.

The preceding chapters examined distinctions retained by encodings and observables. We now assign probabilities and ask how much uncertainty remains, which reports reduce it, and whether the resulting quantitative claim answers the intended question.

<a name="section-43-1"></a>

## 43.1 Possibilities and Their Weights

Concepts · [Probability](appendix-i.md#term-probability)

Let $\Omega$ be a nonempty finite set of admitted cases. A probability law assigns $p(\omega)\geq0$ with total sum one. A random variable $X:\Omega\to A$ has induced probabilities

$$
p_X(a)=\sum_{\omega:X(\omega)=a}p(\omega).
$$

The probability law is additional to the case set and variable. It may be stipulated for a construction, estimated from data, or used as an explicitly justified account of uncertainty. Those grounds remain different.

A finite list of possibilities does not establish equal likelihood. If only a family of laws is warranted, there may be a range of possible entropy values rather than one numerical answer.

An unobserved variable can still have a specified law and entropy. Conversely, obtaining one observation does not determine its source law. Missing knowledge, missing observations, and uncertainty quantified under a law are related but distinct conditions.

Keep structural admissibility separate from positive probability. An admitted case can receive probability zero under a chosen sampling law. Its exclusion from that law’s positive-probability support does not prove that the original structural conditions forbid it.

<a name="section-43-2"></a>

## 43.2 Entropy and the Information of an Outcome

Concepts · [Entropy](appendix-i.md#term-entropy) · [Information](appendix-i.md#term-information)

For a finite variable, entropy in bits (Definition 34.7.1; also called Shannon entropy) is

$$
H(X)=-\sum_{a:p_X(a)>0}p_X(a)\log_2 p_X(a).
$$

The convention $0 \log_{2}0=0$ follows the limiting value as the probability tends to zero. Entropy is a property of the distribution. It is not a numerical property assigned to an isolated observed symbol independently of a law.\[8\]

For an outcome with positive probability, its self-information, or surprisal, is $-\log_2 p_X(a)$. Entropy is the probability-weighted average of those values.

A fair binary variable has entropy one bit. For probabilities 0.9 and 0.1, the entropy is approximately 0.469 bits. The less likely outcome has surprisal approximately 3.322 bits. A rare outcome can therefore have large surprisal even when the source has low entropy.

For distributions on $m\geq1$ labels, $0\leq H(X)\leq \log_{2}m$. The lower bound is attained by a point-mass law; the upper bound by the uniform law on all $m$ labels. Counting labels gives the maximum available under uniform weighting, not the entropy of every law on those labels.

<a name="section-43-3"></a>

## 43.3 Six Positions Do Not Guarantee Six Bits of Entropy

Concepts · [Entropy](appendix-i.md#term-entropy)

Use EX03’s ordered six-bit words and let $B=(B_{1},\ldots,B_{6})$. Different stipulated laws on the same syntax carrier give different results:

| Source law                                     | Single-bit entropy | Joint entropy |
|------------------------------------------------|--------------------|---------------|
| Uniform on all 64 words                        | 1 bit              | 6 bits        |
| Probability one half each on 000000 and 111111 | 1 bit              | 1 bit         |
| Probability one on a single word               | 0 bits             | 0 bits        |

In the second law, knowing one position determines all six. Adding the six marginal entropies would overcount their joint uncertainty.

The first law gives six bits because all 64 words are equally likely, equivalently because the six fair coordinates are mutually independent. The fixed six-position format alone establishes neither assumption.

An individual realized word does not intrinsically carry the entropy of the source that produced it. Retain the variable and distribution when making that claim.

<a name="section-43-4"></a>

## 43.4 Conditional Entropy and Mutual Information

Concepts · [Dependence](appendix-i.md#term-dependence) · [Independence](appendix-i.md#term-independence)

**[Definition 43.4.1](chapter-43.md#section-43-4).** For finite $X,Y$ with a specified joint law, define

$$
H(X\mid Y)=\sum_{y:p_Y(y)>0}p_Y(y)H(X\mid Y=y).
$$

Within each positive-probability condition, $p_{X}(a|y)=p_{XY}(a,y)/p_{Y}(y)$. No division by a zero-probability condition is required.

**[Result 43.4.2](chapter-43.md#section-43-4).** Expanding the logarithm of $p_{XY} = p_{Y} p_{X|Y}$ gives the chain identity $H(X,Y)=H(Y)+H(X\mid Y)$.

**[Definition 43.4.3](chapter-43.md#section-43-4).** Mutual information is

$$
I(X;Y)=H(X)+H(Y)-H(X,Y)
=H(X)-H(X\mid Y).
$$

**[Result 43.4.4](chapter-43.md#section-43-4).** It is symmetric in $X,Y$. For finite variables, it is nonnegative and equals zero exactly when their joint law factors into the product of its marginals.\[9\]

Here is a finite proof. Write $r(a,b)=p_{XY}(a,b)$ and $s(a,b)=p_{X}(a)p_{Y}(b)$. Wherever $r>0$, $s>0$. Expanding the entropy expressions with the natural logarithm gives

$$
I(X;Y)\log2
=\sum_{r>0}r\log(r/s)
\ge\sum_{r>0}(r-s)\ge0.
$$

The first inequality uses $-\log t\geq1-t$ with $t=s/r$; the second uses the total $s$-mass being one. Equality requires $r=s$ on positive cells and no extra $s$-mass elsewhere, exactly the independence condition.

Thus positive mutual information cannot coexist with statistical independence of those same variables under that same law. An association described as spurious may lack the proposed causal explanation while remaining a statistical dependence.

<a name="section-43-5"></a>

## 43.5 Reduction on Average

Concepts · [Dependence](appendix-i.md#term-dependence) · [Independence](appendix-i.md#term-independence)

**[Result 43.5.1](chapter-43.md#section-43-5).** The identity above implies $H(X\mid Y)\leq H(X)$. This compares average conditional uncertainty with prior uncertainty. A particular observed value can leave greater uncertainty than the prior law did.

For a constructed example, let $Y=0$ with probability $4/5$ and force $X=0$ there. Let $Y=1$ with probability $1/5$ and make $X$ fair under that condition. Then $\Pr(X=1)=1/10$, giving

$$
H(X)\approx0.469,\qquad
H(X\mid Y)=\tfrac15,\qquad
I(X;Y)\approx0.269
$$

in bits. Yet $H(X\mid Y=1)=1$ bit. Receiving that less frequent report increases uncertainty about $X$ relative to the prior, while the average conditional entropy decreases.

The phrase information reduces uncertainty therefore needs its precise averaging statement. It does not guarantee a decrease for every realized report.

<a name="section-43-6"></a>

## 43.6 Parity and the Variables Named in a Dependence Claim

Concepts · [Dependence](appendix-i.md#term-dependence) · [Independence](appendix-i.md#term-independence)

Choose the uniform law on EX02’s even-parity relation

$$
P=\{000,011,101,110\},\qquad
X_3=X_1\oplus X_2.
$$

Each allowed triple has probability one quarter. Every bit is fair, and every pair has the uniform four-value distribution.

| Quantity                    | Value in bits |
|-----------------------------|---------------|
| $H(X_{i})$                  | 1             |
| $H(X_{i},X_{j})$, $i\neq j$ | 2             |
| $I(X_{i};X_{j})$, $i\neq j$ | 0             |
| $H(X_{1},X_{2},X_{3})$      | 2             |
| $H(X_{3}\mid X_{1},X_{2})$  | 0             |
| $I(X_{3};(X_{1},X_{2}))$    | 1             |

Pairwise independence is exact. Joint independence fails because the triple law does not equal the product of three fair marginals: 000 has probability 1/4 rather than 1/8.

There is no failure of mutual information to detect dependence between its specified arguments. $X_{3}$ is independent of $X_{1}$ alone and of $X_{2}$ alone. It is dependent on their joint record $(X_{1},X_{2})$, which determines it.

Conditioning also changes the comparison. Given $X_{3}=0$, the other bits agree; given $X_{3}=1$, they disagree. Either condition leaves one fair bit determining the other. Their conditional mutual information is therefore one bit, although their unconditional mutual information is zero.

<a name="section-43-7"></a>

## 43.7 Constraint, Sampling, Correlation, and Cause

The parity relation by itself specifies no entropy. If 000 instead receives probability one half and each other allowed triple probability one sixth, then

$$
\Pr(X_1=1,X_2=1)=\tfrac16
\ne\tfrac13\cdot\tfrac13=\tfrac19.
$$

Pairwise independence fails under this new law. The same structural constraint remains true throughout.

Conversely, permitting every combination does not require statistically independent sampling. On the full Boolean square, probabilities 3/8 on each diagonal cell and 1/8 on each off-diagonal cell give fair marginals but fail the product condition.

Linear correlation supplies a narrower test. Let $A$ be uniform on $\{-1,0,1\}$ and set $C=A^{2}$. Symmetry gives covariance zero, but $C$ is a nonconstant function of $A$, so the variables are dependent. Zero covariance is not a general substitute for zero mutual information.

Nor does a joint probability table identify causal direction or determine intervention outcomes. Those questions require the additional mechanism and intervention rules developed earlier. Logical determination, statistical dependence, and causal influence can concern the same variables while making different claims.

<a name="section-43-8"></a>

## 43.8 Information Relative to a Task

Concepts · [Information](appendix-i.md#term-information)

Let $Q=q(X)$ be the answer of interest and $Y$ the available report. The quantity $H(Q\mid Y)$ measures remaining uncertainty about that answer under the joint law. Uncertainty about other state properties can remain large.

For uniform six-bit $B$, let $K=\sum_{j}B_{j}$ be its weight. Its probabilities are

$$
\Pr(K=k)=\binom6k/64,\qquad k=0,\ldots,6.
$$

Direct calculation gives $H(K)\approx2.333$ bits. Since $K$ is determined by $B$, the chain identity gives $H(B\mid K)=6-H(K)\approx3.667$ bits.

The weight report leaves substantial positional uncertainty while answering the weight question exactly. It also answers the parity question $Q=K\bmod 2$ exactly: $H(Q\mid K)=0$. A report need not recover the full word to be sufficient for a selected task.

There is a qualification when translating this result back to Chapter 41’s universal recovery criterion. For finite variables, $H(Q\mid Y)=0$ guarantees a deterministic answer with probability one under the specified law. It can ignore admitted cases assigned probability zero.

For example, admit states $a,b$, give a probability one, and report the same label for both. The state has zero conditional entropy under that law, yet the label does not distinguish $a$ from $b$ across the admitted carrier. Recovery on every admitted case requires the earlier fiber test, including any zero-weight cases.

<a name="section-43-9"></a>

## 43.9 Truth Values, Probabilities, and Grades

Concepts · [Grade](appendix-i.md#term-grade) · [Information](appendix-i.md#term-information) · [Probability](appendix-i.md#term-probability)

A classical predicate on a fixed case has membership 0 or 1. A probability $\Pr(A)$ weights cases satisfying that predicate under a law. A fuzzy membership function $u:X\to[0,1]$ instead assigns a declared grade to each case.\[3\] Similar numerical ranges do not make these the same operation.

In EX10’s specified graded algebra, choose $n(u)=1-u$, conjunction min, and disjunction max. At $u=0.3$,

$$
\min(u,n(u))=0.3,\qquad
\max(u,n(u))=0.7.
$$

These are graded operation values. They are not probabilities of simultaneous classical assertions.

If a classical event $A$ has probability 0.3, then its complement has probability 0.7, their intersection has probability zero, and their union probability one. The contrast follows from the different definitions and carriers.

A grade of 0.3 does not supply a binary probability law by itself. One can separately define a Bernoulli variable with probability 0.3, but that construction adds a probabilistic interpretation. Its entropy is not automatically uncertainty in the original membership grade.

Logical implications and fuzzy operations can constrain a probability model when an explicit bridge is supplied. The bridge must state how the structures are related.

<a name="section-43-10"></a>

## 43.10 Meaning and Importance

Concepts · [Entropy](appendix-i.md#term-entropy) · [Information](appendix-i.md#term-information) · [Meaning](appendix-i.md#term-meaning)

Entropy does not rank meanings or practical consequences. A binary instruction with two equally likely alternatives has entropy one bit. If the instruction is fixed in advance, its source entropy is zero even when carrying it out matters greatly.

Randomly generated symbols need not be meaningless: a stipulated scheme can use them as identifiers or other meaningful data. Randomness alone establishes neither semantic emptiness nor practical usefulness.

Shannon’s communication measure separates statistical message selection from semantic interpretation.\[8\] Here that separation can be tested directly. Change the assigned meanings while retaining the same probabilities, and entropy remains unchanged. A different task may nevertheless make a previously adequate report insufficient.

Bijective relabeling also preserves entropy because it permutes the probability list. This invariance does not establish that a distribution is unchanged at every original label, or that the relabeling preserves a chosen interpretation.

<a name="section-43-11"></a>

## 43.11 The Quantitative Claim

An assessable information claim identifies its variables, admitted cases, probability law, conditioning information, logarithm base, and task. State whether it concerns a source average, a realized outcome’s surprisal, a particular conditional law, or dependence between specified reports.

Also distinguish stipulated probabilities from empirical estimates and record what supports them. A useful family of models or a bound can be reported without pretending that an unknown law has been settled.

Information theory now adds quantitative comparisons to the earlier reconstruction account. It measures uncertainty and dependence under declared laws while retaining the separate questions of meaning, truth, admissibility, and action.

SOURCE NOTES

\[8\] Claude E. Shannon, “A Mathematical Theory of Communication,” Bell System Technical Journal 27, 1948, 379–423 and 623–656. Corrected reprint: introduction and selected passages of section 6, covering statistical message selection, finite entropy, and conditional entropy. <https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf>

\[9\] Yury Polyanskiy and Yihong Wu, Lecture Notes on Information Theory, MIT 6.441, Spring 2016, [Chapter 2](chapter-2.md), “Information Measures: Mutual Information.” Selected finite-variable definitions, independence criterion, and the distinction between average conditional entropy and a particular condition. <https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/184197ca5d5418da2415d37e929860b9_MIT6_441S16_chapter_2.pdf>
