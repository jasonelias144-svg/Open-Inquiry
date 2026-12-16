[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 451](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=451) · [Previous](chapter-63.md) · [Next](chapter-65.md)

# CHAPTER 64 Fuzzy Sets and Graded Membership

<a name="section-64-1"></a>

## 64.1 A Function, a Grade, and an Interpretation

Concepts · [Grade](appendix-i.md#term-grade) · [Negation](appendix-i.md#term-negation)

A fuzzy set $F$ on a declared carrier $X$ is represented here by a membership function $\mu_{F}:X\to[0,1]$. Its value $\mu_{F}(x)$ gives the membership grade assigned to $x$ under the specified meaning of $F$. An ordinary subset $A\subseteq X$ is recovered by taking $\mu_{F} = \chi_{A}$, whose values are only 0 and 1. This membership representation is the foundational construction in Zadeh’s account of fuzzy sets.\[28\]

The function specifies grades throughout the carrier; a grade is one evaluated output. Knowing $\mu_{F}(x_{0})=0.7$ does not determine the grades of other cases. Conversely, knowing the function does not identify the current case until its input is supplied.

The notation must also carry its interpretation. “Light,” “warm,” and “suitable” require a reference context. When that context may change, write $\mu_{F,c}(x)$, with $c$ recording the relevant conditions. A decimal does not establish those conditions or validate the membership rule.

The definition alone requires neither continuity nor monotonicity, and neither a grade of 1 somewhere nor grades summing to 1 across the carrier. Such properties can be imposed when appropriate. The constant function $\mu_{F}(x)=0.3$ is mathematically admissible, although an application still needs a reason for using it.

<a name="section-64-2"></a>

## 64.2 An Explicit Tonal Example

Concepts · [Grade](appendix-i.md#term-grade)

Let $X=[0,1]$ be a normalized tonal coordinate $g$, running from a designated black endpoint to a designated white endpoint. Treat this as a constructed coordinate for a display exercise. No identification with linear physical luminance or perceived brightness is assumed.

Define $F$ to mean “light under the selected rendition.” Choose full rejection up to $g=0.25$, full membership from $g=0.75$, and a linear transition between them:

$$
\mu_F(g)=
\begin{cases}
0,&0\le g\le0.25,\\
2g-0.5,&0.25<g<0.75,\\
1,&0.75\le g\le1.
\end{cases}
$$

The transition assigns $\mu_{F}(0.4)=0.3$, $\mu_{F}(0.5)=0.5$, and $\mu_{F}(0.6)=0.7$. The coordinate and membership grade are different quantities, connected by the displayed function. They happen to agree at 0.5; that coincidence does not identify their roles.

The last three columns below answer crisp threshold questions. A 1 means that the grade meets the indicated inclusive threshold.

| Tone $g$ | $\mu_{F}(g)$ | Grade $\geq0.3$ | Grade $\geq0.5$ | Grade $\geq0.7$ |
|----------|--------------|-----------------|-----------------|-----------------|
| 0        | 0            | 0               | 0               | 0               |
| 0.25     | 0            | 0               | 0               | 0               |
| 0.4      | 0.3          | 1               | 0               | 0               |
| 0.5      | 0.5          | 1               | 1               | 0               |
| 0.6      | 0.7          | 1               | 1               | 1               |
| 0.75     | 1            | 1               | 1               | 1               |
| 1        | 1            | 1               | 1               | 1               |

These outputs follow exactly from the stipulated model. They provide no empirical calibration of a viewer’s judgments.

<!-- FIGURE_INSERT_BEGIN 31 -->

<a name="figure-31"></a>

### Figure 31. One graded predicate, several crisp questions

<img src="../images/plate-31.svg" alt="Figure 31. One graded predicate, several crisp questions. The full reading and scope follow this plate.">

The same graded membership function generates different ordinary subsets as the acceptance threshold changes. A single cut loses the original grade; the entire positive-cut family recovers it. $$ \mu_F(g)=\min\!\bigl(1,\max(0,2g-\tfrac12)\bigr),\qquad F_\alpha=\{g:\mu_F(g)\ge\alpha\}=[\tfrac14+\tfrac\alpha2,1],\quad 0<\alpha\le 1. $$

**Reading the figure.** The upper ramp assigns a grade to each selected tone. The lower three intervals are crisp subsets of the same carrier. All left endpoints are included because the cut uses $\ge$, not $>$.

**Scope.** [Chapter 64.2](chapter-64.md#section-64-2) and 64.7–64.8: $g\in[0,1]$ is a stipulated tonal coordinate, not a calibrated physical or perceptual brightness measure. The entire family of positive cuts reconstructs the membership function; an isolated threshold does not.

\[Drawing: see [Figure 31](chapter-64.md#figure-31) in the PDF.\]

<!-- FIGURE_INSERT_END 31 -->

<a name="section-64-3"></a>

## 64.3 Intermediate Membership and Incomplete Knowledge

Suppose $g=0.4$ is known exactly. Its membership grade is exactly 0.3 under this model. The intermediate grade expresses the selected predicate’s graded application, without uncertainty about the coordinate or the evaluated grade.

Now define the crisp subset $C=\{g\in X:g\geq0.5\}$. At $g=0.4$, membership in $C$ is false. If an observer knows only that $g$ lies between 0.4 and 0.6, that observer cannot settle $C$-membership from the interval alone. This is incomplete knowledge about a crisp question, a different situation from assigning a precisely known tone an intermediate fuzzy grade.

The associated statements retain their own semantics. “$\mu_{F}(0.4)=0.3$” is an exact mathematical assertion. A chosen graded semantics may also interpret the atomic formula $F(g)$ by the truth degree $\mu_{F}(g)$. Membership can therefore serve as a graded truth degree when that interpretation is declared. Calling every truth value necessarily Boolean would erase the very change of semantics being studied.

<a name="section-64-4"></a>

## 64.4 Membership, Probability, Frequency, and Confidence

A membership grade concerns a case under a predicate’s specified rule. A probability concerns an event under a probabilistic model. An observed frequency counts occurrences across repetitions. These quantities can coexist and can have different values.

For a concrete probabilistic construction, let the uncertain tonal coordinate $G$ take two values:

$$
\Pr(G=0.4)=0.3,\qquad
\Pr(G=0.8)=0.7.
$$

For the crisp question $C=\{g:g\geq0.5\}$, the probability of acceptance is 0.7. The expected fuzzy grade instead is

$$
\mathbb E[\mu_F(G)]
=0.3(0.3)+0.7(1)=0.79.
$$

These calculations answer different questions even though both outputs lie in $[0,1]$. Nor may one generally replace the expected grade with the grade of the expected input. Here $\mathbb E[G]=0.68$, giving $\mu_{F}(\mathbb E[G])=0.86$ rather than 0.79. The saturation in the membership function makes that substitution fail in this example.

Frequency requires actual repetitions and a specified counting rule. If every observed tone is exactly 0.4, the observed proportion satisfying $g\geq0.5$ is 0, while every evaluated fuzzy grade is 0.3. The grade is not the fraction of these observations accepted by that crisp rule.

A confidence number likewise requires its own definition and grounds. It might qualify an estimated parameter or report reliability under a stated procedure. The value $\mu_{F}(g)$ supplies neither such an assessment nor the probability that the membership function is correct. A membership model can itself be uncertain or poorly supported.

<a name="section-64-5"></a>

## 64.5 Context, Calibration, and Measurement Error

**[Definition 64.5.1](chapter-64.md#section-64-5).** The two transition endpoints are modeling choices. More generally, for $0\leq\ell<h\leq1$, define

$$
\mu_{\ell,h}(g)
=\min\!\left(1,\max\!\left(0,\frac{g-\ell}{h-\ell}\right)\right).
$$

Our example uses $\ell=0.25,h=0.75$. Another context might specify $\ell=0.4,h=0.9$; then the same coordinate $g=0.6$ receives grade 0.4 instead of 0.7. The change comes from a changed predicate calibration, rather than a changed tone.

A useful calibration needs evidence or a declared design purpose for its endpoints and interpolation. Different observers, viewing conditions, or tasks may motivate different functions. A mathematically exact curve can still be inadequate for its intended subject. The numerical precision of a computed output does not establish empirical precision of the model.

Input uncertainty can be propagated separately. Under the original function, knowing $g\in[0.4,0.6]$ gives $\mu_{F}(g)\in[0.3,0.7]$, with both bounds attained. The interval alone assigns no probabilities to those grades.

More generally, for any two coordinates $g,g'\in[0,1]$, this ramp satisfies

$$
\lvert\mu_F(g)-\mu_F(g')\rvert\le2\lvert g-g'\rvert.
$$

Its unclipped affine part has slope 2, and clipping to $[0,1]$ cannot increase distances. Thus a coordinate error bounded by 0.01 changes the evaluated grade by at most 0.02, provided the membership function itself remains fixed. This does not bound uncertainty about the chosen calibration.

<a name="section-64-6"></a>

## 64.6 A Middle Category Can Have Full Membership

A single scale between endpoints does not require every middle category to be weakly instantiated. On the same tonal carrier, define a different vocabulary:

$$
\begin{aligned}
\mu_{\mathrm{dark}}(g)&=\max(0,1-2g),\\
\mu_{\mathrm{middle}}(g)&=1-\lvert2g-1\rvert,\\
\mu_{\mathrm{light}}(g)&=\max(0,2g-1).
\end{aligned}
$$

All three grades lie in $[0,1]$ and their sum is 1. For $g\leq0.5$ the first two sum to 1 and the third is 0; for $g\geq0.5$ the last two sum to 1 and the first is 0.

At $g=0.5$, middle membership is 1 and the two endpoint-category memberships are 0. Under the earlier ramp, $F$-membership at that same tone is 0.5. These functions answer different classification questions. The middle tone can fully instantiate a middle category while partially satisfying another predicate.

This vocabulary is an alternative model, not an automatic decomposition of $F$. Its unit-sum property was constructed explicitly. It does not make the categories mutually exclusive crisp events or turn their grades into probabilities. For instance, at $g=0.25$ the dark and middle grades are both 0.5.

<!-- FIGURE_INSERT_BEGIN 32 -->

<a name="figure-32"></a>

### Figure 32. The middle can be fully present

<img src="../images/plate-32.svg" alt="Figure 32. The middle can be fully present. The full reading and scope follow this plate.">

A position between endpoints need not have weak membership in every category. Three different predicates can assign different grades to the same coordinate without contradiction. $$ \mu_D(g)=\max(0,1-2g),\qquad \mu_M(g)=1-|2g-1|,\qquad \mu_L(g)=\max(0,2g-1). $$

**Reading the figure.** The three plots share the same horizontal and vertical scales. Their values at the marked middle coordinate are $0,1,0$. Changing the predicate changes what \`\`full membership’’ means, not where the tone lies.

**Scope.** [Chapter 64.6](chapter-64.md#section-64-6): a constructed three-predicate vocabulary on $[0,1]$, with $\mu_D+\mu_M+\mu_L=1$ at each coordinate. The unit sum is designed; these grades are not automatically probabilities or mutually exclusive crisp memberships.

\[Drawing: see [Figure 32](chapter-64.md#figure-32) in the PDF.\]

<!-- FIGURE_INSERT_END 32 -->

<a name="section-64-7"></a>

## 64.7 Thresholds Produce Ordinary Subsets

For $0<\alpha\leq1$, the inclusive $\alpha$-cut of a fuzzy set is

$$
F_\alpha=\{x\in X:\mu_F(x)\ge\alpha\}.
$$

This is an ordinary subset of $X$. For our ramp, solving the inequality gives

$$
F_\alpha=[0.25+0.5\alpha,\,1],
\qquad 0<\alpha\le1.
$$

Thus thresholds $0.3,0.5,0.7$ yield tonal boundaries $0.4,0.5,0.6$ respectively. Equality is included. Increasing $\alpha$ makes acceptance more demanding: if $0<\alpha\leq \beta\leq1$, then $F_{\beta}\subseteq F_{\alpha}$, since every grade meeting $\beta$ also meets $\alpha$.

The zero-level convention requires care. If the same weak inequality is used at $\alpha=0$, the cut is all of $X$, including zero-grade cases. The support $\{g:\mu_{F}(g)>0\}$ is instead $(0.25,1]$. The core $\{g:\mu_{F}(g)=1\}$ is $[0.75,1]$. Neither should be substituted for the zero cut without saying so.

A threshold defines the crisp question being answered. It can be specified by an external requirement, selected for a purpose, or estimated from data; its justification remains part of the application. The membership function alone does not select it.

<a name="section-64-8"></a>

## 64.8 What a Reduction Retains and Loses

At $\alpha=0.5$, tones 0.6 and 0.9 both pass, despite having grades 0.7 and 1. A single accepted/rejected label cannot recover their original grades. It also cannot recover the tone, since the membership function itself maps every $g\geq0.75$ to the same grade 1.

**[Result 64.8.1](chapter-64.md#section-64-8).** The complete family of positive cuts retains more information:

$$
\mu_F(x)
=\sup\bigl(\{0\}\cup
\{\alpha\in(0,1]:x\in F_\alpha\}\bigr).
$$

If the grade is $u>0$, the admitted positive levels are exactly $(0,u]$, whose supremum is $u$. If the grade is 0, the union in the formula contains only 0. This proves reconstruction from all cuts, without claiming reconstruction from one cut or economical storage of the entire family.

Even a numerical ordering does not uniquely determine grades. Replacing $\mu_{F}$ by $\mu_{F}^{2}$ preserves the order of cases but changes interior values; the new $\alpha$-cut is the old $\sqrt{\alpha}$-cut. Therefore statements such as “twice as much membership” require an interpretation of the chosen scale beyond its ordering alone.

<a name="section-64-9"></a>

## 64.9 One Declared Set of Operations

To combine grades in the present introductory model, choose

$$
n(u)=1-u,\qquad
T(u,v)=\min(u,v),\qquad
S(u,v)=\max(u,v).
$$

Apply these pointwise to membership functions. At endpoint grades 0 and 1 they reproduce Boolean NOT, AND, and OR. In the interior, their effects must be computed under these definitions. For $u=0.3$, the negated grade is 0.7, and

$$
T(u,n(u))=0.3,\qquad
S(u,n(u))=0.7.
$$

Thus the Boolean zero-conjunction and unit-disjunction identities for a value with its complement do not hold throughout this selected graded algebra. The calculation does not assert that two contradictory classical statements are both true.

Negation remains involutive and fixes the central grade 0.5. This fixed point belongs to the value transformation; it does not establish an equilibrium, an optimal tone, or a state of ignorance. Other operation families require their own definitions and law checks.

<a name="section-64-10"></a>

## 64.10 Thresholding a Negation

Let $N(F)$ denote the fuzzy set with membership $1-\mu_{F}$. Its $\alpha$-cut and the ordinary complement of $F_{\alpha}$ are

$$
\begin{aligned}
N(F)_\alpha&=\{x:\mu_F(x)\le1-\alpha\},\\
X\setminus F_\alpha&=\{x:\mu_F(x)<\alpha\}.
\end{aligned}
$$

These conditions generally differ. For the ramp, the two thresholded fuzzy predicates give:

| $\alpha$ | $F_{\alpha}$ | $N(F)_\alpha$ | Joint classification               |
|----------|--------------|---------------|------------------------------------|
| 0.3      | $[0.4,1]$    | $[0,0.6]$     | Overlap $[0.4,0.6]$; full coverage |
| 0.5      | $[0.5,1]$    | $[0,0.5]$     | Overlap $\{0.5\}$; full coverage   |
| 0.7      | $[0.6,1]$    | $[0,0.4]$     | Disjoint; gap $(0.4,0.6)$          |

At the central threshold, both inclusive cuts contain the middle tone. Their crisp membership conditions are not classical negations of one another. At the higher threshold, neither condition holds for the tones in the gap. Changing the threshold changes the extensions being classified.

**[Result 64.10.1](chapter-64.md#section-64-10).** Thresholding min and max does preserve intersection and union at a common positive $\alpha$: $\min(u,v)\geq \alpha$ exactly when both grades meet $\alpha$, and $\max(u,v)\geq \alpha$ exactly when at least one does. Preserving those operations does not automatically preserve negation.

We now have several distinct objects: a tonal coordinate, a predicate’s membership function, a grade, an uncertain input, a probability distribution, a crisp cut, and a relation between two cuts.

\[28\] L. A. Zadeh, “Fuzzy sets,” Information and Control 8(3) (1965), 338–353, <doi:10.1016/S0019-9958(65)90241-X>. Foundational membership representation; selected introduction and definitions consulted through an accessible transcription of the original paper. The tonal constructions and displayed calculations are specified here. Publisher: <https://www.sciencedirect.com/science/article/pii/S001999586590241X>
