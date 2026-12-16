[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 848](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=848) · [Previous](chapter-111.md) · [Next](chapter-113.md)

# CHAPTER 112 Operations, Domains, and Boundary Cases

A composition needs more than a familiar operation sign. Its inputs must be admitted, its output must belong somewhere, and the rules used in a calculation must actually hold for the declared operation.

Boundary cases make these requirements visible. A request can leave the permitted range. An intermediate value can fail the next step’s admission condition. A formula can simplify while retaining a missing input. An enlarged carrier can support a new operation without preserving every old law.

The question is therefore both constructive and discriminating: which operation has been defined, where does it apply, and what follows from its rules?

<a name="section-112-1"></a>

## 112.1 Declare the Operation and Its Admitted Inputs

Let $A$ and $B$ be input carriers and $C$ an output carrier. A total binary-input map assigns a value in $C$ to every pair in $A\times B$. A partial map assigns values only on a specified subset $D$ of that product:

$$
m:D\to C,\qquad D\subseteq A\times B.
$$

An input can have the correct broad type and still lie outside $D$. A real quotient, for example, requires a nonzero denominator. The formula alone does not remove that condition.

Composition also checks intermediate values. If one map produces an element of $C$, a following map must admit that element. Having individually meaningful symbols at the beginning and end does not establish that every intermediate step is available.

This declaration should precede a claimed law. Commutativity, associativity, cancellation, and reversibility concern specified operations on specified inputs. Their familiar names cannot settle their applicability.

<a name="section-112-2"></a>

## 112.2 Begin with Partial Addition on a Bounded Carrier

Take the three-element carrier $S=\{-1,0,1\}$. Define $p(a,b)$ by ordinary addition only when the sum remains in $S$:

$$
D=\{(a,b)\in S^2:a+b\in S\},
\qquad p(a,b)=a+b\quad\text{for }(a,b)\in D.
$$

Its table is

| First input / second input | −1        | 0   | 1         |
|----------------------------|-----------|-----|-----------|
| −1                         | Undefined | −1  | 0         |
| 0                          | −1        | 0   | 1         |
| 1                          | 0         | 1   | Undefined |

Seven pairs are admitted. The pairs $(-1,-1)$ and $(1,1)$ are excluded because their ordinary sums leave $S$.

Undefined does not mean zero. It means that this partial operation supplies no output for the pair. Nor does it establish what a real implementation will do when presented with that request. Rejection, a warning, a changed state, and an alternative computation require a specified response.

The bounded carrier creates a precise distinction between an ordinary numerical sum and an admitted result of $p$.

<!-- FIGURE_INSERT_BEGIN 83 -->

<a name="figure-83"></a>

### Figure 83. A boundary rule changes the law of composition

<img src="../images/plate-83.svg" alt="Figure 83. A boundary rule changes the law of composition. The full reading and scope follow this plate.">

Take the bounded carrier $S=\{-1,0,1\}$. Partial addition $p$ admits a pair only if its ordinary sum remains in $S$. Clipped addition $c$ instead saturates every result at the boundary. $$ p(a,b)=a+b\quad\text{if }a+b\in S;\qquad c(a,b)=\max(-1,\min(1,a+b)). $$

**Reading the figure.** A failed intermediate admission is different from a defined output. Totality obtained by clipping does not restore associativity: both clipped bracketings exist but disagree. Similar notation therefore need not mean the same operation or license the same algebraic rearrangements.

**Scope.** Chapter 112.2–112.6. Values are exact on the stipulated three-element carrier. $\bot$ is a display marker for undefined pairs, not a number in $S$ and not an execution policy for a device.

\[Drawing: see [Figure 83](chapter-112.md#figure-83) in the PDF.\]

<!-- FIGURE_INSERT_END 83 -->

<a name="section-112-3"></a>

## 112.3 Check the Admission of Nested Expressions

Consider $p(p(a,b),c)$ and $p(a,p(b,c))$. Each requires its inner operation to be defined before the outer operation can be applied.

Where both bracketings are defined, their values agree with the ordinary sum $a+b+c$. They need not, however, be defined for the same triples.

At $(a,b,c)=(1,1,-1)$, the left bracketing fails immediately because $p(1,1)$ is undefined. The right bracketing succeeds:

$$
p(1,p(1,-1))=p(1,0)=1.
$$

Thus equality where both sides are admitted is different from a law asserting matching admission and equal values for every triple. Any account of associativity for a partial operation must state which requirement it adopts.

Operationally, the order of execution can matter even when the ordinary unrestricted total would be the same. A computation that needs an unavailable intermediate state is not justified by its intended final value.

<a name="section-112-4"></a>

## 112.4 Compare a Total Operation Made by Clipping

One can instead define a total map on $S^{2}$ by clipping the ordinary sum at the two boundaries:

$$
c(a,b)=\max\bigl(-1,\min(1,a+b)\bigr).
$$

Every input pair now receives a value in $S$. In particular, $c(1,1)=1$ and $c(-1,-1)=-1$. On the seven pairs admitted by $p$, the new map agrees with $p$.

That agreement does not make $c$ ordinary addition everywhere. The new boundary values change the operation. At the triple used above,

$$
c(c(1,1),-1)=c(1,-1)=0,
\qquad
c(1,c(1,-1))=c(1,0)=1.
$$

The total clipped operation is not associative. Both expressions exist, and their values differ.

This distinguishes two effects of a boundary. Partial addition can make one execution order unavailable. Clipped addition admits both orders while changing what they produce.

<a name="section-112-5"></a>

## 112.5 State Which Kind of Completion Is Intended

The same excluded request can receive several different treatments:

| Construction                                        | Result for the inputs $(1,1)$ | What has changed?                                                |
|-----------------------------------------------------|-------------------------------|------------------------------------------------------------------|
| Partial addition on $S$                             | Undefined                     | The request remains outside the admitted domain                  |
| Clipped addition on $S$                             | 1                             | Boundary requests receive a saturated value                      |
| Error-reporting map from $S^{2}$ to $S\cup\{\bot\}$ | $\bot$                        | A distinct output records that the ordinary sum leaves $S$       |
| Ordinary addition on the integers                   | 2                             | The carrier is enlarged so that the ordinary result is available |

For the error-reporting map, define the output as $a+b$ when that sum belongs to $S$ and as $\bot$ otherwise. The error marker is not a number in $S$. A following operation that accepts only $S$ cannot receive it without an additional handling rule.

Ordinary integer addition offers another construction: embed $S$ in the integers and use the integer operation. It preserves the values of $p$ wherever $p$ was defined, while admitting inputs and outputs beyond the smaller carrier.

Each construction is coherent under its own declaration. Their different meanings should remain visible when their symbols or interfaces look similar.

<a name="section-112-6"></a>

## 112.6 Test Which Familiar Laws Survive

Clipped addition retains some useful properties. It is commutative because its defining expression treats $a$ and $b$ symmetrically. Zero remains an identity, since clipping an element already in $S$ leaves it unchanged. Each $a$ also satisfies $c(a,-a)=0$.

These facts do not supply all the laws of ordinary addition. Associativity has already failed. Cancellation fails too:

$$
c(1,0)=1=c(1,1),\qquad 0\ne1.
$$

The same output with the same first input does not determine the second input. Clipping has discarded the distinction needed for cancellation.

The presence of an identity and opposite values that combine to zero therefore does not establish a group structure or permit arbitrary rearrangement of a calculation. The complete collection of required laws matters.

For a practical process, this becomes a question about what an attempted reversal can recover. If a boundary operation has discarded information, reversing an apparent direction need not reconstruct the earlier input.

<a name="section-112-7"></a>

## 112.7 Extend a Map Without Assuming Every Associated Identity

The real reciprocal map excludes zero. Define a total map $R$ on the reals by setting $R(0)=0$ and $R(x)=1/x$ for nonzero $x$.

This map is an involution. At zero it returns zero twice; at every nonzero input it applies the ordinary reciprocal twice. Thus $R(R(x))=x$ throughout its enlarged domain.

The identity $xR(x)=1$ still holds only for nonzero $x$. At zero the product is zero. The chosen value $R(0)=0$ defines an extension of a map, not a value for ordinary division by zero that preserves every reciprocal identity.

This construction shows why an extension needs a list of intended laws. Totality and involutivity can hold while another familiar equation fails at the new input.

Further requirements can restrict the choice. If ordinary real continuity at zero is demanded, no finite assigned value can make this reciprocal extension continuous: along $x=1/n$, the reciprocal values are $n$ and do not approach a finite real number.

<a name="section-112-8"></a>

## 112.8 Preserve Domain Conditions Through Simplification

Return to the real quotient from [Chapter 18](chapter-18.md):

$$
q(x)=\frac{x^2-1}{x-1}=x+1\qquad(x\ne1).
$$

Factoring the numerator and canceling $x-1$ is valid on the stated domain. The simplified expression agrees there, but the original quotient still has no value at one.

An extended function can assign a value at that missing input. If no further condition is imposed, agreement at every original input does not choose the added value. If continuity at one is required, the value is determined as two.

The extension is then justified by the original values together with the continuity requirement. It is not obtained by forgetting the condition under which cancellation was performed.

This gives a constructive use for boundary analysis: an additional property can select a completion where an algebraic rewrite alone cannot.

<a name="section-112-9"></a>

## 112.9 Test Whether Different Approaches Require Different Results

Some missing values cannot be supplied by a single continuous completion. Consider $F(x,y)=x/y$ on the real pairs with $y\ne0$, and ask whether it can be continuously extended to $(0,0)$.

Two admitted paths approach that point as $t$ decreases to zero through positive values:

$$
F(t,t)=1,\qquad F(2t,t)=2.
$$

If a continuous extension at the origin existed, both paths would have to approach its assigned value there. Their different constant values rule that out.

This result concerns continuity at the origin for this function. One can assign an arbitrary value at the missing pair as a set-theoretic extension, but that does not satisfy the continuity requirement.

The approach path can therefore carry information that a boundary label omits. When a later calculation follows a particular family, retain that family and its dependencies. Its result need not be the value of a path-independent operation at the endpoint.

<a name="section-112-10"></a>

## 112.10 Derive the Consequences of Retained Laws

An extension can also be constrained by algebraic laws. In any ring, distributivity and additive cancellation give, for every element $u$,

$$
0u=(0+0)u=0u+0u,
\qquad\text{hence}\qquad 0u=0.
$$

Adding an element to the carrier while keeping those laws cannot give its product with zero a nonzero value. The consequence applies to every element admitted to that ring.

A different operation can have different laws. State the change and calculate its consequences. Reusing the multiplication sign does not establish that the new operation is ring multiplication.

The bounded-addition examples illustrate the same discipline. Extending admission by clipping gave a total operation, but associativity and cancellation were not inherited. Each desired property requires an argument under the new definition.

<a name="section-112-11"></a>

## 112.11 Follow the Operational Meaning Into an Application

Interpret $S$ as the states of a constructed bounded register and an input from $S$ as a requested increment. A partial-update contract admits the request only when the ordinary new state remains in $S$.

At state one, an increment request of one fails that admission test. Under a clipped-update contract, the resulting state remains one. The requested increment was one, but the actual state change was zero.

An error-reporting interface can instead return a distinct failure signal. Whether that signal leaves the old state in place, invokes another procedure, or terminates the computation needs a declared handling rule. The output marker alone does not supply the rest of the process.

These are different operational contracts. A report that the request was received does not establish that its full intended effect occurred. A boundary state also need not reveal whether clipping took place unless the observation retains that event.

In other subjects, the corresponding distinctions must be read on their own terms. A numerical constraint, an unavailable resource, and missing permission are different conditions. A rule for completing a numerical map does not automatically settle how a participant’s refusal or a practical limit should be handled.

<a name="section-112-12"></a>

## 112.12 Keep an Operation Record

Record the input and output carriers, admitted pairs, defining rule, and treatment of excluded requests. For a composition, include the intermediate admission conditions and the order of execution.

Then state the laws actually established. Identify which transformations preserve the result, which inverse or cancellation claims hold, and where information is lost. If the domain is enlarged, say which old values remain unchanged and which additional properties are required.

For a boundary completion, distinguish an arbitrary assignment, a continuous extension, and a value obtained along a specified family. If no completion satisfies the desired laws, retain that finding as part of the account.

This makes the operation available for reliable reuse. A reader can determine which expressions are admitted, which rearrangements are justified, and which changes would require a different construction.\[112\]

[Chapter 113](chapter-113.md) develops limiting processes and finite products, following the dependencies that determine what a family approaches.

SOURCE NOTE

\[112\] Partial addition, clipped addition, the error-reporting map, and bounded-register interpretation are constructions on $S=\{-1,0,1\}$. Their finite-operation checks and the real quotient example retain their stated domains. The zero-product result follows from the displayed ring laws; no behavior of an unspecified device is inferred.
