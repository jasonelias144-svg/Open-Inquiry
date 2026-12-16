[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 878](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=878) · [Previous](chapter-115.md) · [Next](chapter-117.md)

# CHAPTER 116 Joint Dependence and Retained Contribution

An output can depend on two contributors while leaving neither recoverable from that output alone. A record can recover both contributors while supplying no account of a physical interaction between them. A constraint can make one contributor inferable from the other even when independent variation is unavailable.

These possibilities require different tests. Dependence concerns changes in an output under admitted changes of inputs. Recovery concerns the distinctions a report preserves. Retained contribution can concern information, a conserved amount, a continuing function, or an identifiable component.

The task is to specify the claim closely enough that a comparison can establish it. The constructions of Chapters 111 and 115 provide controls; this chapter develops the tests and the conditions they need.

<a name="section-116-1"></a>

## 116.1 Give Dependence an Admitted Variation Witness

Concepts · [Dependence](appendix-i.md#term-dependence) · [Independence](appendix-i.md#term-independence)

**[Definition 116.1.1](chapter-116.md#section-116-1).** Let $F:D\to Z$, with $D\subseteq X\times Y$. Say that $F$ depends on its first argument on $D$ when there exist admitted pairs with the same second argument and different outputs:

$$
(a,b),(a',b)\in D,
\qquad F(a,b)\ne F(a',b).
$$

Dependence on the second argument has the corresponding witness with the first argument held fixed. The minimal claim of dependence on both arguments means that each kind of witness exists. The witnesses may occur in different contexts.

This is an existence claim. It does not say that every input change alters the output, or that sensitivity persists whatever value the other input is held at.

For $F(a,b)=ab$ on bits, changing $a$ matters when $b=1$ and makes no difference when $b=0$. The function depends on both arguments over the full Boolean square, while either argument can be masked in a particular context.

A useful dependence statement therefore gives the domain, the held-fixed condition, and an actual witness or proof. A formula containing two variable names is insufficient.

<a name="section-116-2"></a>

## 116.2 Compare Constant, One-Input, Combining, and Retaining Rules

**[Result 116.2.1](chapter-116.md#section-116-2) (G14).** Take $a,b\in\{0,1\}$ and admit all four pairs. In the following table, dependence has the existence meaning just defined, and recovery means reconstructing the complete ordered pair from the output alone.

| Rule                        | Depends on $a$? | Depends on $b$? | Recovers the ordered pair? |
|-----------------------------|-----------------|-----------------|----------------------------|
| Constant $C(a,b)=0$         | No              | No              | No                         |
| Projection $A(a,b)=a$       | Yes             | No              | No                         |
| Ordinary sum $S(a,b)=a+b$   | Yes             | Yes             | No                         |
| XOR $Q(a,b)=a\oplus b$      | Yes             | Yes             | No                         |
| Product $M(a,b)=ab$         | Yes             | Yes             | No                         |
| Ordered pair $P(a,b)=(a,b)$ | Yes             | Yes             | Yes                        |

The projection recovers $a$ but leaves $b$ unresolved. The sum merges $(0,1)$ and $(1,0)$. XOR merges both equal-input pairs into zero and both unequal-input pairs into one. The product merges three input pairs into zero. Pairing retains all four distinctions.

The table separates accepting two inputs, depending on each, and recovering them. These are different properties of a specified rule and domain.

<a name="section-116-3"></a>

## 116.3 Separate Dependence on Both Inputs from an Additive Interaction

Concepts · [Interaction](appendix-i.md#term-interaction)

**[Definition 116.3.1](chapter-116.md#section-116-3).** For a real-valued report on the full Boolean square, define the contrast

$$
\Delta F=F(1,1)-F(1,0)-F(0,1)+F(0,0).
$$

This compares the effect of changing $a$ when $b=1$ with its effect when $b=0$. Ordinary sum has $\Delta S=0$, product has $\Delta M=1$, and the numerical XOR report has $\Delta Q=-2$.

**[Result 116.3.2](chapter-116.md#section-116-3) (G15).** On this square, $\Delta F=0$ holds exactly when the report can be written $F(a,b)=f(a)+g(b)$. One direction follows by cancellation. For the other, choose

$$
f(a)=F(a,0),\qquad
g(b)=F(0,b)-F(0,0).
$$

These choices reproduce three corners automatically; the fourth agrees exactly when $\Delta F=0$.

Thus a sum can depend on each input while having no interaction relative to this additive baseline. A nonzero contrast establishes failure of that separable form on the declared square.

The report matters. Squaring the sum gives values $0,1,1,4$ and contrast 2. A nonlinear readout can therefore change this contrast. Keep the numerical observable and additive baseline beside the result. No claim about physical emergence follows from the contrast alone.

<a name="section-116-4"></a>

## 116.4 Test Recovery Through the Output’s Fibers

Let $q:D\to W$ be the information to be recovered. An output supports exact recovery of $q$ when a decoder $d$ on the realized output set satisfies

$$
d(F(a,b))=q(a,b)
\qquad\text{for every }(a,b)\in D.
$$

As established in Chapters 44 and 49, this is possible exactly when equal reports always require equal answers:

$$
F(a,b)=F(a',b')
\ \Longrightarrow\ 
q(a,b)=q(a',b').
$$

Necessity follows by applying the decoder to the equal outputs. For sufficiency, assign each realized output the common $q$-value of its preimages. The condition makes that assignment well defined.

Recovering $a$ uses $q(a,b)=a$; recovering $b$ uses $q(a,b)=b$. Recovering the entire ordered pair requires $F$ to be injective on $D$.

Dependence witnesses compare outputs that differ. Recovery tests examine inputs whose outputs agree. This difference explains why passing the first test does not settle the second.

<!-- FIGURE_INSERT_BEGIN 87 -->

<a name="figure-87"></a>

### Figure 87. Joint dependence is not individual recoverability

<img src="../images/plate-87.svg" alt="Figure 87. Joint dependence is not individual recoverability. The full reading and scope follow this plate.">

Exclusive OR changes when either bit changes while the other is held fixed. Nevertheless, its output alone does not reveal which input pair produced it, and under one specified sampling law it is independent of either input separately. $$ F(A,B)=A\oplus B,\quad Z=F(A,B),\quad (A,B)\in\{0,1\}^2. $$

**Reading the figure.** One held-fixed witness proves sensitivity to $A$; the symmetric witness proves sensitivity to $B$. Yet the output has two-element fibers. A decoder of the full input pair cannot exist from $Z$ alone. Statistical independence of either input separately is an additional result requiring the declared probability law.

**Scope.** [Chapter 116.2](chapter-116.md#section-116-2), 116.4, and 116.6. Functional dependence, information recovery, and statistical association are different tests. No causal mechanism or unique attribution of a joint effect follows from the truth table alone.

\[Drawing: see [Figure 87](chapter-116.md#figure-87) in the PDF.\]

<!-- FIGURE_INSERT_END 87 -->

<a name="section-116-5"></a>

## 116.5 Record Any Additional Information Used for Recovery

The sum alone does not recover arbitrary real contributors. The sum together with $b$ does: $a=S-b$. This is recovery from the richer report $(S,b)$.

Likewise, XOR together with $b$ recovers $a$ through $a=Q\oplus b$. The extra input splits output fibers that were previously unresolved.

The source of that information matters. A decoder receiving both the outcome and one contributor has a different observation from a decoder receiving only the outcome. A known constraint, a separate measurement, and a stored input can each supply additional information under their own conditions.

State the complete report used in the reconstruction. Otherwise a successful calculation can appear to recover from the result something that was actually supplied alongside it.

<a name="section-116-6"></a>

## 116.6 Distinguish Functional Dependence from a Statistical Comparison

Return to Chapter 43’s parity example. Sample the four input pairs $(0,0),(0,1),(1,0),(1,1)$ with probability one quarter each, and let $Z=A\oplus B$.

Changing either bit with the other fixed always changes $Z$. Functional dependence on both inputs is exact. Yet for each $a,b,z\in\{0,1\}$,

$$
\Pr(Z=z\mid A=a)=\tfrac12,
\qquad
\Pr(Z=z\mid B=b)=\tfrac12.
$$

For a fixed $A$, the two equally likely $B$-values produce opposite $Z$-values; the same reasoning applies with the roles reversed. Thus $Z$ is statistically independent of either input alone under this law, while the joint input record determines it.

There is no conflict between the results. One concerns changes of a deterministic function under comparisons at specified inputs. The other concerns distributions under a specified sampling law and selected conditioning information.

The probability law is part of this example. The truth table alone does not assign probabilities, and a different law need not retain these independence results.

<a name="section-116-7"></a>

## 116.7 Respect Constraints on the Available Variations

Restrict the admitted bit pairs to the complementary domain $D=\{(0,1),(1,0)\}$. The sum is now constantly one. The projection $A(a,b)=a$ distinguishes the two admitted pairs and permits reconstruction of $b=1-a$.

Neither held-fixed input variation is admitted: changing $a$ while retaining $b$ leaves $D$, and changing $b$ while retaining $a$ does likewise. A meaningful comparison within $D$ changes both together.

The projection’s recovery of both values uses the complement constraint. It does not establish separate sensitivity to two independently adjustable arguments. On the unrestricted square, that same projection ignores $b$.

This distinction matters wherever contributors are linked. A constant result along a constraint can coexist with sensitivity outside it. State whether the proposed comparison preserves the defining relation or deliberately breaks it, and give the receiving interpretation of that change.

<a name="section-116-8"></a>

## 116.8 Name the Readout Whose Dependence Is Being Tested

Chapter 115’s allocator computes $u=\min(s,r)$ and records $\operatorname{out}(u,\ell,w)$, where $\ell=s-u$ and $w=r-u$. Fix request $r=3$ and compare:

| Stock $s$ | Allocation readout $u$ | Full outcome $(u,\ell,w)$ |
|-----------|------------------------|---------------------------|
| 2         | 2                      | $(2,0,1)$                 |
| 5         | 3                      | $(3,2,0)$                 |
| 6         | 3                      | $(3,3,0)$                 |

Changing stock from 5 to 6 leaves the allocation readout unchanged while changing the full outcome. Changing stock from 2 to 5 changes both.

An insensitive comparison in the saturated regime does not establish that allocation is independent of stock throughout the domain. Nor does an unchanged allocation imply an unchanged record of the contributor.

The full outcome recovers the inputs through $s=u+\ell$ and $r=u+w$. The allocation readout alone generally cannot. Dependence and retention therefore need the observation rule as well as the underlying construction.

<a name="section-116-9"></a>

## 116.9 Specify How a Quantitative Contribution Is Assigned

Return to a real-valued report on the full Boolean square and compare $F(0,0)$ with $F(1,1)$. One accounting rule changes $a$ first and assigns it $F(1,0)-F(0,0)$, then assigns $b$ the remaining change $F(1,1)-F(1,0)$.

Another rule changes $b$ first. It assigns $b$ the change $F(0,1)-F(0,0)$, then assigns $a$ the remaining change $F(1,1)-F(0,1)$.

Both assignments sum to the same total change. The second assignment to $a$ minus the first equals $\Delta F$. For the product $M(a,b)=ab$:

| Chosen order         | Assigned to $a$ | Assigned to $b$ | Total change |
|----------------------|-----------------|-----------------|--------------|
| Change $a$, then $b$ | 0               | 1               | 1            |
| Change $b$, then $a$ | 1               | 0               | 1            |

Averaging these two orders gives one half to each in this symmetric case. That averaging is an additional assignment rule.

The output dependence is already established, but it does not uniquely allocate the change between contributors. Record the baseline, admissible paths, and assignment convention. A claim about responsibility or fairness needs further criteria.

<a name="section-116-10"></a>

## 116.10 Specify What Retained Contribution Means

Informational retention asks whether a stated property or input value can be decoded. The fiber test supplies an exact criterion. It can establish recovery of a numerical record without showing that an original physical component remains unchanged.

Conservation asks whether a selected quantity satisfies an equation across the interaction. A conserved total can coexist with unrecoverable individual amounts, as equal sums from different pairs show.

Functional retention asks whether a specified task or operation remains available. An arrangement might preserve enough behavior for that task while changing its representation or components. The task and its permitted readouts determine the test.

Component identity requires a criterion for tracking the relevant component through the process. Recovering its former numerical description and identifying its continued physical presence are different findings.

These meanings can support one another in a particular model. Keep the relevant correspondence explicit rather than allowing the word retained to substitute for it.

<a name="section-116-11"></a>

## 116.11 Interpret Controlled Changes in the Receiving Subject

A mathematical witness establishes a function property on its declared domain. Using it as an account of an actual intervention requires an additional interpretation.

Identify what can change, what remains fixed, and how the change is implemented. Check that both compared configurations are available under the model’s constraints. Specify the measured output and the resolution at which a difference can be detected.

An observed absence of change can reflect a constant rule, a masked context, a coarse readout, or an unavailable distinguishing variation. The examples above separate these possibilities through explicit controls.

If a causal claim is intended, the account must connect the implemented change to the proposed mechanism and maintained conditions. A formula’s functional dependence or a sampling association does not supply that connection by itself.

The result can then state its scope precisely: a dependence witness, a recovery guarantee, an additive interaction contrast, an assignment of change, or evidence about an implemented process.

<a name="section-116-12"></a>

## 116.12 Preserve the Distinctions Needed by the Next Question

A joint-dependence record identifies the input sorts, admitted domain, held-fixed comparisons, output rule, and actual witnesses. It states whether the claim concerns existence of sensitivity, sensitivity in a particular context, or failure of a specified separable baseline.

A retention record identifies the information, conserved quantity, function, or component at issue. It includes the report, additional observations, constraints, and decoder or other success criterion. A quantitative assignment also retains its baseline and allocation rule.

These records make the contributors’ roles assessable without assuming that one successful test establishes every form of contribution. They also prepare the next question: what has the arrangement made newly possible?\[116\]

[Chapter 117](chapter-117.md) turns to novelty, capability, and formation, distinguishing a new description, a distinguishable outcome, an available task, and a process that brings a configuration about.

SOURCE NOTE

\[116\] The dependence and recovery controls develop Chapters 111 and 115; the fiber criterion returns to Chapters 44 and 49, and the parity calculation returns to §43.6 with its probability law explicit. The additive contrast and its binary-square separability proof, constrained-domain comparison, allocator readout controls, and ordered assignments of change are explicit constructions. Their conclusions follow from the displayed rules, finite probabilities, identities, and decoder argument. No unique physical attribution or empirical causal mechanism is inferred from functional dependence alone.
