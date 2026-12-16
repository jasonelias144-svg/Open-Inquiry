[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 899](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=899) · [Previous](chapter-118.md) · [Next](chapter-120.md)

# CHAPTER 119 Controls, Counterexamples, and Alternative Models

A failed claim can expose a missing condition, an inadequate observation, or a confusion between different questions. The useful next step is to identify exactly what failed and what remains established.

A control provides a deliberate comparison. A counterexample meets a claim’s premises while defeating its conclusion. An alternative model supplies another rule or representation, whose relevance depends on the question it addresses.

These roles can overlap. A constant map can serve as a dependence control and refute a universal claim about two-input maps. A competing model can agree with every available report and remain unresolved. The work lies in connecting the example to the precise assertion under examination.

<a name="section-119-1"></a>

## 119.1 State the Claim Before Selecting Its Test

For a universal conditional assertion, the logical requirement is straightforward:

$$
\forall x\in X,\quad H(x)\Rightarrow C(x).
$$

A counterexample is an admitted $x$ for which $H(x)$ holds and $C(x)$ fails. A case outside $X$ or failing $H$ does not refute that conditional assertion.

For a model claim, specify the carrier, operation, constraints, observation, and parameter class. Identify whether the conclusion concerns every case, at least one case, an exact equality, an approximation, or a stated probability.

One failed attempt does not refute an existence claim. One successful example does not establish a universal claim. Exhausting every case in a finite declared domain can establish a universal result for that domain.

[Chapter 13](chapter-13.md) used this logic to distinguish counterexamples to exclusion from counterexamples to coverage. Here it organizes tests of composition, recovery, limiting values, and model predictions.

<a name="section-119-2"></a>

## 119.2 Retain a Small Decisive Witness

Consider the claim that ordinary addition recovers both bit inputs from their sum. The two admitted cases

$$
S(0,1)=S(1,0)=1
$$

already defeat it. A decoder receiving only the report 1 would have to return two different ordered pairs for the same report.

Two distinct inputs are the minimum needed for an injectivity failure: on a singleton domain every function is injective. This is a precise minimality statement about the witness size, rather than a general claim that the entire model is the simplest possible.

Keep the input pairs, common output, failed recovery target, and domain together. Replacing the example with a vague statement that sums lose information makes the reason harder to inspect and easier to forget.

Reducing a witness should preserve the premises as well as the failure. Removing the feature that makes the case admitted would destroy its relevance.

<a name="section-119-3"></a>

## 119.3 Use Controls to Distinguish Explanations

A two-input constant map $C(a,b)=1$ has no dependence on either argument by its rule. It refutes the universal assertion that accepting two arguments guarantees dependence on both. Its role as a control is to separate the signature from the dependence property.

Now compare that constant with $S(a,b)=a+b$ on bits:

| Input   | Constant $C$ | Sum $S$ | In the complementary-pair domain? |
|---------|--------------|---------|-----------------------------------|
| $(0,1)$ | 1            | 1       | Yes                               |
| $(1,0)$ | 1            | 1       | Yes                               |
| $(0,0)$ | 1            | 0       | No                                |
| $(1,1)$ | 1            | 2       | No                                |

On the complementary-pair domain, the two output rules agree completely. Observing one throughout that domain does not distinguish a globally constant rule from a sum restricted by the complement relation.

The remaining rows discriminate the rules if those inputs are admitted in the investigation. If complementarity is a required operating condition, leaving it changes the question. Within that restricted domain, the two rules give the same scalar answers.

An unchanged output in a few comparisons is not by itself proof of global independence. The constant rule establishes independence by definition; the restricted observations establish only their stated agreement.

<a name="section-119-4"></a>

## 119.4 Vary the Parameter Targeted by a Universality Claim

To test whether the separate endpoint behaviors determine a unique finite product, keep the approach and rates fixed while varying the retained coefficient:

$$
a(t)=t,\qquad b_C(t)=C/t,
\qquad t>0,\quad C>0,
\qquad a(t)b_C(t)=C.
$$

The factors approach zero and positive infinity for every allowed $C$. Choosing $C=1$ and $C=2$ gives different positive finite products under the same endpoint descriptions.

This defeats uniqueness across that declared coefficient family. It does not defeat product constancy within one family whose $C$ is fixed. It also does not defeat the normalized identity $ab_{C}/C=1$.

The control changes exactly the parameter whose alleged irrelevance is being tested. Recording the held-fixed conditions prevents a valid invariance statement from being confused with an invalid extension across models.

<a name="section-119-5"></a>

## 119.5 Test What an Unchanged Report Leaves Unresolved

Chapter 118’s scalar models give a sharper observation control. For

$$
e_{n+1}=-ae_n,\qquad a>0,
\qquad e_n=(-a)^ne_0,
$$

every nonzero trajectory alternates in sign. With $e_{0}=1$, both $a=1/2$ and $a=2$ produce the report sequence positive, negative, positive, negative, indefinitely.

The first model approaches zero; the second grows without bound. No lengthening of that sign record distinguishes them, because the equality of reports follows for every stage from the formula.

The failure belongs to the proposed inference from sign recurrence to full-state stability. The sign report remains correct for its own question.

A useful response is to identify an additional observation that splits the relevant possibilities. Here magnitude can do so. The next section makes that comparison quantitative.

<a name="section-119-6"></a>

## 119.6 Design a Comparison with Enough Resolution

Keep the exact initial value $e_{0}=1$ and compare the two candidate gains using the first-step magnitude $m=|e_{1}|$. Suppose the reported magnitude has an independently justified absolute error bound $\varepsilon=1/10$.

| Candidate gain | Predicted magnitude | Compatible reported interval |
|----------------|---------------------|------------------------------|
| $a=1/2$        | $1/2$               | $[2/5,3/5]$                  |
| $a=2$          | 2                   | $[19/10,21/10]$              |

The intervals are disjoint. More generally, predictions $m_{1}$ and $m_{2}$ with this same error bound have disjoint compatible intervals whenever

$$
|m_1-m_2|>2\varepsilon.
$$

If one reported value were compatible with both, the triangle inequality would bound the prediction difference by $2\varepsilon$. At equality, the closed intervals can meet at one point.

This is a test design under explicit assumptions, not a claim about an actual instrument. Initial-value uncertainty or a different error model would require corresponding prediction ranges.

A report outside both intervals challenges the combined model, initial-condition, and error assumptions. It does not automatically identify a replacement explanation. A report compatible with both leaves the candidates unresolved by that comparison.

<a name="section-119-7"></a>

## 119.7 Distinguish Finite Agreement from Identification

Two rules can agree at every checked input while differing elsewhere. For example, $f(x)=x$ and $g(x)=x^{2}$ agree at zero and one but give 2 and 4 at $x=2$.

**[Result 119.7.1](chapter-119.md#section-119-7).** More generally, for $k\geq1$ distinct sampled real inputs $x_{1},\ldots,x_{k}$ and any rule $f:\mathbb{R}\to \mathbb{R}$, define

$$
g(x)=f(x)+c\prod_{j=1}^{k}(x-x_j),
\qquad c\ne0.
$$

The added term vanishes at every sampled input and is nonzero at every other real input. Among unrestricted real-valued maps, finite agreement therefore cannot uniquely identify the rule on all real inputs.

The model class matters. If the admitted candidates are affine functions and two distinct input values are known exactly, those two values determine the affine rule. That identification uses the class restriction as well as the observations.

Likewise, exhaustive checking can settle a claim on a finite carrier. The limitation is neither that examples are worthless nor that finite evidence can never be decisive. The conclusion must match the admitted class and coverage.

<!-- FIGURE_INSERT_BEGIN 90 -->

<a name="figure-90"></a>

### Figure 90. Finite agreement does not identify an unrestricted rule

<img src="../images/plate-90.svg" alt="Figure 90. Finite agreement does not identify an unrestricted rule. The full reading and scope follow this plate.">

Two models can match every observed sample and still disagree elsewhere. Identification requires either additional evidence or a restriction on the admitted class of possible models. $$ f(x)=x,\qquad g(x)=x^2,\qquad f(0)=g(0),\quad f(1)=g(1). $$

**Reading the figure.** For arbitrary distinct sampled real inputs $x_j$, the added product vanishes at all samples but not at other real inputs. Thus finitely many exact checks do not identify an unrestricted real-valued rule.

**Scope.** [Chapter 119.7](chapter-119.md#section-119-7). This counterexample does not deny finite identification under a restricted model class: two exact distinct samples determine an affine function. Nor does it deny exhaustive verification on a declared finite domain.

\[Drawing: see [Figure 90](chapter-119.md#figure-90) in the PDF.\]

<!-- FIGURE_INSERT_END 90 -->

<a name="section-119-8"></a>

## 119.8 Repair the Claim at the Level That Failed

The failed claim that a sum recovers both inputs admits several different repairs:

| Repair                           | What changes          | Valid revised conclusion                     |
|----------------------------------|-----------------------|----------------------------------------------|
| Ask only for the total           | Recovery target       | The sum gives that target directly           |
| Restrict bit pairs to $a\leq b$  | Admitted domain       | Sums $0,1,2$ distinguish $(0,0),(0,1),(1,1)$ |
| Report the sum together with $a$ | Available information | $b$ is recovered as $S-a$                    |
| Report the ordered pair          | Output rule           | Coordinate readouts recover both inputs      |

These are different constructions. The sorted-domain repair is stated for bits; ordered real pairs can still share a sum, as $(1,4)$ and $(2,3)$ show.

A repair needs a fresh justification under its revised conditions. Narrowing the domain can make a claim true, but it changes the scope. Adding information can make recovery possible, but it changes the report received by the decoder.

State which element changed rather than carrying the original conclusion forward without its new conditions.

<a name="section-119-9"></a>

## 119.9 Keep Alternatives When Their Questions Differ

A sum answers a total question. An ordered pair answers a contributor-recovery question. Chapter 115’s allocation outcome answers a resource-accounting question with explicit remainders. These rules need not compete for one universal title of best combination.

Compare alternatives through the intended task, input interpretation, and available output readouts. A compact report may suffice for a total while omitting positions needed by another task. A richer record can support both if the necessary readouts are available, while incurring costs relevant to its implementation.

When models claim to answer the same question, align their domains, conditions, observations, and predictions before comparing them. Different notation alone supplies no disagreement. Agreement under one coarse observation supplies no equivalence for every richer question.

An alternative remains useful when it preserves a valid scope or supports a distinct task. A direct counterexample to its own stated claim still requires correction.

<a name="section-119-10"></a>

## 119.10 Follow the Repair Through Dependent Conclusions

Suppose an argument claims that the sum recovers $a$ and then uses that supposed decoder to select an action depending on $a$. The collision between $(0,1)$ and $(1,0)$ defeats both the recovery claim and a guaranteed distinction between those cases from the sum alone.

Replacing recoverable with useful in a summary does not supply the missing decoder. The total remains available, but the action task still needs a corrected report, restriction, or rule.

Trace which later conclusions actually used the failed premise. Update their scope, proof, comparison tables, diagrams, or instructions as needed. Independent results do not become false merely because a neighboring claim failed.

Retain the counterexample beside the revised statement. It explains the condition that was added and provides a check against reintroducing the stronger unsupported version.

<a name="section-119-11"></a>

## 119.11 State What the Test Has and Has Not Settled

A mathematical counterexample establishes failure under declared definitions. An empirical comparison additionally needs supported input conditions, an observation procedure, an error account, and evidence that the intended comparison occurred.

Record whether a result refutes the claim, excludes one candidate under the maintained assumptions, leaves several candidates compatible, or reveals that the proposed comparison was unavailable.

An unavailable distinguishing observation is a limit of the present test. An unchanged coarse report can coexist with a changed fine state. A failed realization can reflect an omitted resource or action rather than a contradiction in the underlying mathematical construction.

These diagnoses lead to different next steps: narrow a statement, enrich a report, change a procedure, supply a missing condition, or preserve unresolved alternatives. The evidence determines which response is warranted.

<a name="section-119-12"></a>

## 119.12 Preserve a Usable Correction Record

A correction record includes the original assertion and quantifiers, admitted class, decisive case or comparison, and the exact point of failure. It then states the revised claim, changed conditions, and supporting argument.

Keep the smallest adequate witness, any unresolved alternatives, and the consequences for dependent conclusions. Separate a proved repair from a proposed one. Record limits of coverage and observation so that later work can choose a genuinely discriminating test.

A counterexample then contributes more than rejection. It identifies a boundary and helps determine what can be said accurately on either side of it.\[119\]

[Chapter 120](chapter-120.md), Open Questions in Composition and Generation, gathers the conditional constructions established so far and specifies what further definitions, proofs, processes, or observations they need.

SOURCE NOTE

\[119\] Counterexample requirements return to §13.2; the recovery and approximation criteria return to [Chapter 49](chapter-49.md). Chapters 111 and 115–118 supply the constant, sum, pairing, amplitude, and hidden-magnitude controls. The restricted-domain comparison, bounded-error prediction intervals, finite-sample alternative formula, and repair table are explicit constructions. Their conclusions follow from the stated domains, algebra, triangle inequality, and readouts. No actual instrument, empirical causal discrimination, or universal model-identification guarantee is asserted by these examples.
