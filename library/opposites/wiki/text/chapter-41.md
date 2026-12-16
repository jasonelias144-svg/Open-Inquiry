[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 283](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=283) · [Previous](chapter-40.md) · [Next](chapter-42.md)

# CHAPTER 41 Encoding, Decoding, and Interpretation

A pattern can identify a state, identify a class of states, or support a selected answer while leaving other questions unresolved. These achievements have different reconstruction conditions. Calling all of them a successful reading conceals which distinctions the representation actually retains.

Encoding assigns a report to a subject. Decoding attempts reconstruction under a stated criterion. Interpretation supplies the report’s meaning within a scheme. Their roles can overlap, but each claim needs its own domain and test.

<a name="section-41-1"></a>

## 41.1 The Maps and Their Domains

**[Definition 41.1.1](chapter-41.md#section-41-1).** Let $X$ be a nonempty subject carrier, $P$ a pattern carrier, and

$$
e:X\to P,\qquad A=e[X]\subseteq P.
$$

The encoding $e$ assigns one pattern to each admitted subject. Its realized range $A$ contains the reports that can arise under this exact rule. A word in $P$ outside $A$ is syntactically available but unrealized in this scheme.

**[Definition 41.1.2](chapter-41.md#section-41-1).** A proposed state decoder is $d:A\to X$. An interpretation can be written $i:A\to M$, where $M$ contains the meanings supplied by the scheme. A reader for a selected question $q:X\to V$ instead has the form $d_{q}:A\to V$.

These output sorts matter. Recovering a subject, returning its class, and answering whether one predicate holds are different specifications. No decoder is faithful merely because it assigns an output to every report.

<a name="section-41-2"></a>

## 41.2 Exact State Recovery

Exact recovery requires

$$
d\circ e=\operatorname{id}_X.
$$

**[Result 41.2.1](chapter-41.md#section-41-2).** Such a decoder exists on $A$ exactly when $e$ is injective. To prove necessity, suppose $e(x)=e(y)$. Applying $d$ gives $x=d(e(x))=d(e(y))=y$. For sufficiency, injectivity makes each $p\in A$ the report of exactly one $x$; define $d(p)$ to be that subject.

Thus $d$ is the inverse of $e$ viewed as a bijection $X\to A$. Surjectivity onto the larger syntax carrier $P$ is unnecessary. Conversely, injectivity makes exact decoding possible; it does not make an arbitrarily chosen reader correct.

A total program on $P$ may also need an invalid-report output. In the preceding activity example, 011000 lies outside the sixteen-word image. Assigning it a plausible activity state would not constitute recovery under the declared encoding. A validity check and a state decoder perform different tasks.

<a name="section-41-3"></a>

## 41.3 A Many-to-One Six-Bit Encoding

For a concrete loss, take $X=H=\{0,1\}^6$ and retain only the number of positions containing 1:

$$
w:H\to W=\{0,1,\ldots,6\},\qquad
w(x)=\sum_{j=1}^{6}x_j.
$$

The six positions remain distinguished and ordered as in EX03. The weight report deliberately discards some positional information.

| Report $k$                 | 0   | 1   | 2   | 3   | 4   | 5   | 6   |
|----------------------------|-----|-----|-----|-----|-----|-----|-----|
| Number of compatible words | 1   | 6   | 15  | 20  | 15  | 6   | 1   |

These counts are binomial coefficients: choosing $k$ of the six positions specifies a word. They sum to 64. In particular, 111000 and 000111 both have report 3, although every position differs.

Define $r(k)$ as the word with its first $k$ positions equal to 1 and its remaining positions equal to 0. Then

$$
w\circ r=\operatorname{id}_W,
\qquad r(w(000111))=111000\ne000111.
$$

The first equation says that $r$ selects a representative carrying the requested weight. It supplies a right inverse of $w$, not recovery of every original word. The weight class itself can be recovered exactly; selecting one member does not establish which member occurred.

<a name="section-41-4"></a>

## 41.4 Exact Recovery of a Chosen Answer

Let $q:X\to V$ state the question to be answered. An exact answer reader exists precisely when

$$
q=d_q\circ e.
$$

**[Result 41.4.1](chapter-41.md#section-41-4).** The necessary and sufficient condition is that $q$ be constant on each encoding fiber $e^{-1}(\{p\})$. Necessity follows because equal reports receive equal decoded answers. For sufficiency, assign to $p$ the common $q$-value of its compatible subjects. Every fiber over $A$ is nonempty, so this defines $d_{q}$ there.

Weight therefore recovers the number of 1s and whether that number is even. It cannot recover the first bit throughout $H$: 111000 and 000111 have the same weight and different first bits.

Partial recovery of a state can consequently be exact recovery of a specified property. The word partial must name what remains available. Preserving some unspecified feature provides no usable reconstruction guarantee.

**[Result 41.4.2](chapter-41.md#section-41-4).** No later deterministic processing can restore a distinction already erased by $e$ alone. If $e(x)=e(y)$, then $j(e(x))=j(e(y))$ for every function $j$ defined on those reports. New distinguishing evidence must enter through another input.

<a name="section-41-5"></a>

## 41.5 Restricted, Partial, and Approximate Decoding

Another recovery claim restricts the subject scope to $K\subseteq X$. Exact decoding on $K$ requires $e$ restricted to $K$ to be injective. The seven canonical words $r[W]$ form such a scope for weight. The same $r$ that fails on all $H$ recovers every member of this restricted family.

That result is useful only when membership in $K$ is warranted. A report of weight 3 does not itself establish that the original word belonged to the canonical family.

A partial state decoder can instead return a subject only for reports whose fibers contain exactly one member. For weight, reports 0 and 6 permit unique recovery; reports 1 through 5 remain unresolved. Declining a unique answer accurately describes those fibers.

Approximation requires another criterion. For a nonnegative loss function $L$ on reconstructed and original subjects, a uniform guarantee might require

$$
L(d(e(x)),x)\le\varepsilon\quad\text{for every }x\in X.
$$

The loss, scope, and tolerance must be supplied. In Hamming distance, the canonical reconstruction of 000111 has error six. Calling that reconstruction partial does not establish any smaller error bound.

<a name="section-41-6"></a>

## 41.6 Interpretation and Further Loss

An interpretation can translate a weight report $k$ into the statement “exactly $k$ positions contain 1.” Those seven meanings remain distinct, so this translation retains every distinction between weight reports. Interpretation need not lose information.

Alternatively, let $i(k)$ report only below half, exactly half, or above half. Reports 1 and 2 then receive the same meaning. This interpretation merges distinctions that the weight encoding had retained.

There are now two possible locations of loss: $e$ may merge subjects, and $i$ may merge the resulting reports. A question recoverable from $e$ may cease to be recoverable from $i\circ e$. For example, parity of weight distinguishes reports 1 and 2, but their shared below-half meaning cannot supply that answer.

When $M=X$ and $i$ satisfies $i\circ e=\mathrm{id}_{X}$, an interpretation also serves as an exact state decoder. The operations are distinguished by their assigned roles and conditions, rather than by a rule that their functions must always differ.

Assigning a rich verbal meaning does not, by itself, undo a many-to-one encoding. Whether that meaning discriminates the original subjects remains a question about the full correspondence.

<a name="section-41-7"></a>

## 41.7 What Context Contributes

Let $c:X\to K$ supply additional context. The full report is now

$$
E(x)=(e(x),c(x)).
$$

Exact state recovery becomes possible precisely when $E$ is injective: no two distinct subjects may agree on both components. Equivalently, $e$ must be injective within each fixed-context class.

For weight, knowing the first three bits sometimes resolves the remainder. Weight 3 with initial block 111 forces the remaining block to be 000. Weight 3 with initial block 100 instead leaves three words: 100011, 100101, and 100110.

Knowing the first five bits always suffices for an authentic weight report, since

$$
x_6=k-\sum_{j=1}^{5}x_j.
$$

The reconstructed value must be 0 or 1. A purported context with five initial 1s and weight 0 fails this consistency check; it describes no subject in $H$.

Context has supplied distinctions missing from the weight alone. The successful recovery belongs to the combined report. Any comparison of representational capacity must count those extra inputs.

Context can also identify which dictionary applies. If several schemes remain possible, retain compatible scheme-subject pairs rather than silently fixing one. A word can have a unique reading within each dictionary while remaining ambiguous across dictionaries.

<a name="section-41-8"></a>

## 41.8 Compatibility, Errors, and Evidence

For an exact deterministic scheme, the compatibility set is

$$
\mathcal I(p)=e^{-1}(\{p\}).
$$

A singleton permits unique recovery under the assumptions. Several members leave a distinction unresolved. An empty set signals incompatibility with the retained scheme. It does not provide evidence for every conclusion, despite the formal vacuity of universal statements over an empty set.

These sets also assign no probabilities by themselves. Twenty words of weight 3 need not be equally likely. A ranking or probability distribution requires further assumptions or evidence.

If corruption is allowed, replace the exact graph of $e$ by a declared compatibility relation $R\subseteq X\times P$ between subjects and received reports. Its fibers collect the subjects that could produce each received report under the permitted errors.

For example, encode all 64 words by identity and permit at most one bit to change. Every received six-bit word is compatible with seven originals: itself and its six one-bit neighbors. The original encoding is injective, yet these error assumptions prevent unique recovery. Every received word is also a valid codeword, so syntax validity cannot detect the corruption in this scheme.

Meaning, mathematical recovery under assumptions, and evidence that a particular transmission met those assumptions remain separate contributions to the account.

<a name="section-41-9"></a>

## 41.9 Predictive Recovery Without State Recovery

EX05 supplies a different success. Fix $a>0$ and use

$$
F_a(x)=-ax,\qquad h(x)=\operatorname{sign}(x),
\qquad T(s)=-s.
$$

On $X=\mathbb{R}$ and $Y=\{-1,0,1\}$, $h\circ F_{a}=T\circ h$. The sign report predicts the next sign exactly, and induction gives every later sign. Positive magnitudes share the same sign trajectory; the entire sign sequence still cannot identify which positive magnitude was the initial state.

Choose the representative reader $r(-1)=-1$, $r(0)=0$, $r(1)=1$. It satisfies $h\circ r=\mathrm{id}_{Y}$. For $s=1$, however,

$$
r(T(1))=-1,\qquad F_a(r(1))=-a.
$$

Unless $a=1$, decoding the next sign differs from evolving the selected representative. Even exact initial recovery on $\{-1,0,1\}$ does not make that restricted carrier closed under $F_{a}$.

The representation retains predictive sign structure while losing amplitude. Likewise, six-bit weight obeys $w(C(x))=6-w(x)$ under complement. Weight 3 is fixed by this coarse rule although no six-bit word is fixed by complement. Preserved evolution and exact state identification impose different demands.

<a name="section-41-10"></a>

## 41.10 Convention and Faithfulness

**[Result 41.10.1](chapter-41.md#section-41-10).** Suppose $b:P\to P'$ is a bijective relabeling. Define

$$
e'=b\circ e,\qquad d'=d\circ b^{-1}
\quad\text{on }b[A].
$$

Then $d'\circ e'=d\circ e$. A consistent dictionary change therefore preserves the original recovery guarantee. Interpretations can be transported by the same rule, $i'=i\circ b^{-1}$.

For six settings, changing from 1=enabled to 1=disabled replaces each code by its complement while describing the same setting state. Under the original fixed dictionary, complementing the code instead describes reversed settings. The comparison must retain which dictionary is in force.

Freedom to choose labels does not make all uses equally convenient. Required context, code length, reading cost, robustness under a specified error model, and preservation of the desired operations are further design criteria. Their assessment needs those conditions stated.

Nor does a conventional encoding establish its empirical application. A flawless decoder for stipulated settings still needs evidence that an actual recording procedure supplied the stipulated input accurately.

<a name="section-41-11"></a>

## 41.11 The Reconstruction Claim

A reconstruction claim should therefore identify the admitted subjects, encoding, received-report assumptions, available context, output question, and criterion of success. State whether the result holds for every admitted subject, a restricted family, selected properties, or a declared error tolerance.

This account permits a representation to be selective without being defective. Weight can answer a counting question exactly; sign can predict a sign trajectory exactly; a full positional record can support questions those reports cannot answer. The next inquiry concerns how choosing the question and observable selects the description through which a subject becomes available for study.
