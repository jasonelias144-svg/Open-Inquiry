[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 863](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=863) · [Previous](chapter-113.md) · [Next](chapter-115.md)

# CHAPTER 114 Reciprocal Families and Normalized Values

A reciprocal relation can preserve a product while its contributors vary. It can also distinguish a fixed point: the positive input exchanged with itself. Choosing that value as a reference makes its numerical representative one.

These statements concern different parts of the construction. The relation determines a fixed point. A reference determines how it is reported. A family of admissible pairs determines what can vary while the product remains unchanged.

[Chapter 27](chapter-27.md) established the reciprocal geometry, and [Chapter 85](chapter-85.md) examined normalization and physical meaning. This chapter brings those results into the study of composition, adding explicit range conditions, error estimates, and a comparison between reciprocal exchange and convergent iteration.

<a name="section-114-1"></a>

## 114.1 Fix the Coefficient and Domain

Let $a$ and $b$ be positive dimensionless real numbers. Put $K=ab$ and define

$$
R_K:(0,\infty)\to(0,\infty),
\qquad R_K(x)=\frac Kx.
$$

The map exchanges $a$ and $b$. Applying it twice returns the original input, since $K/(K/x)=x$. It is an involution on the declared positive domain.

Its fixed point satisfies $x=K/x$, hence $x^{2}=K$. Positivity selects the unique solution $m=\sqrt{K}$. For $K=16$, the map exchanges 2 and 8 and fixes 4.

The coefficient and domain belong to the result. Enlarging the domain to all nonzero real numbers introduces the second fixed point $-\sqrt{K}$. The positive construction studied here excludes that additional component.

<a name="section-114-2"></a>

## 114.2 Retain the Variation Within a Product Level

The reciprocal family consists of all positive ordered pairs $(x,y)$ satisfying $xy=K$. With $m=\sqrt{K}$, every member has the form

$$
x=me^d,\qquad y=me^{-d},
\qquad d=\log(x/m).
$$

Here $d$ ranges over all real numbers. The product fixes the scale $m$ while leaving the relative distribution free. Exchanging the two contributors sends $d$ to $-d$.

For $K=16$:

| Pair $(x,y)$ | Product | Ratio $x/y$ | $d$       |
|--------------|---------|-------------|-----------|
| $(2,8)$      | 16      | 1/4         | $-\log 2$ |
| $(4,4)$      | 16      | 1           | 0         |
| $(8,2)$      | 16      | 4           | $\log 2$  |

The product alone cannot recover the contributors. Keeping both $K$ and $d$ can: the displayed parameterization reconstructs them uniquely. This is the distinction between an invariant for a specified transformation and a complete description of a configuration.

A report that retains only the product has deliberately removed information about the ratio. Whether that information matters depends on the task.

<a name="section-114-3"></a>

## 114.3 Normalize the Center Without Losing Its Scale

Concepts · [Normalization](appendix-i.md#term-normalization)

Choose the fixed point as a reference and write $u=x/m$ and $v=y/m$. Then $uv=1$, the pairing becomes $u\mapsto1/u$, and the fixed point is represented by one.

Families with $K=16$ and $K=100$ both acquire this normalized description. Their original fixed points remain 4 and 10. The common formula displays their shared reciprocal structure while suppressing the different scales in the normalized coordinates.

Keeping $m$ alongside $u$ and $v$ preserves recoverability: $x=mu$ and $y=mv$. Discarding $m$ removes that scale information from the report.

Thus a normalized one can have a precise structural role. It represents the fixed point of the transported map. Its appearance does not establish that every original family had the same numerical center or product.

<a name="section-114-4"></a>

## 114.4 Change Coordinates Together with the Map

Concepts · [Normalization](appendix-i.md#term-normalization)

Logarithmic coordinates make the exchange especially simple. With $d=\log(x/m)$, reciprocal pairing sends $d$ to $-d$, so the same fixed point is represented by zero.

A bounded coordinate gives another exact representation. Define

$$
z=\frac{u-1}{u+1},\qquad -1<z<1,
\qquad u=\frac{1+z}{1-z}.
$$

For the partner $1/u$, direct substitution gives

$$
\frac{1/u-1}{1/u+1}=-z.
$$

The positive half-line has become a bounded interval, the exchange is again reflection, and the fixed point is zero. The endpoints −1 and 1 are excluded from this chart’s admitted values.

Nothing has selected a new original fixed point. The map and its domain have been transported through a bijection. The numerical representative changed from $m$ to one to zero as the coordinates changed.

Distances require their own record. If a metric is transported with the coordinates, its geometric relations are preserved. Adopting ordinary coordinate distance afresh can introduce a different geometry, as [Chapter 27](chapter-27.md) showed for ordinary and logarithmic midpoints.

<a name="section-114-5"></a>

## 114.5 Keep Units and Reference Quantities Explicit

Concepts · [Normalization](appendix-i.md#term-normalization)

For positive quantities $Q$ of one physical kind, a same-kind reciprocal map can use a fixed positive quantity $Q_{c}$ of that kind:

$$
\mathcal R(Q)=\frac{Q_c^2}{Q}.
$$

The squared scale supplies the dimensions needed for the output to have the same kind as the input. The fixed quantity is $Q_{c}$.

Take $Q_{c}=2$ meters. The map exchanges 1 meter and 4 meters. Its numerical descriptions are:

| Unit used for all length readings | Input reading | Partner reading | Numerical map     | Fixed reading |
|-----------------------------------|---------------|-----------------|-------------------|---------------|
| Meter                             | 1             | 4               | $q\mapsto4/q$     | 2             |
| Centimeter                        | 100           | 400             | $q\mapsto40000/q$ | 200           |

Both rows describe the same quantities and the same transformation. Keeping the old numerical coefficient after changing the readings would specify another physical map.

More generally, choose a fixed positive reference quantity $Q_{0}$ and set $q=Q/Q_{0}$ and $\rho=Q_{c}/Q_{0}$. The dimensionless map is $q\mapsto \rho^{2}/q$. Choosing $Q_{0} = Q_{c}$ makes $\rho=1$. Re-expressing those same two quantities in another unit leaves their ratio unchanged.

A reciprocal relation between different quantity kinds needs a different description. A duration and an inverse duration can have a dimensionless product, but equating them does not define a same-kind fixed quantity. The numerical domain and the interpreted input and output kinds must both be retained.

<a name="section-114-6"></a>

## 114.6 Identify Which Parameter Changes the Rule

The expression $ab/x$ contains two named parameters, but only their product determines this map. Replacing $(a,b)$ by $(ca,b/c)$, with $c>0$, leaves $K$ and $R_{K}$ unchanged.

Changing $K$ while keeping the coordinates fixed changes the rule and its fixed point. Normalizing every case by its own $\sqrt{K}$ gives the common rule $1/u$, but the normalization now varies with the family.

For comparisons across families, a fixed positive reference $K_{0}$ can retain the difference through $K/K_{0}$. With $K_{0}=16$, products 16 and 100 become 1 and 25/4. Dividing each product by itself instead reports one in both cases and places all the difference in the omitted references.

The appropriate choice depends on what the comparison is meant to preserve. A shared normalized form establishes a correspondence between the families. A claim that their raw values are independent of $K$ would require something further and is false for these definitions.

<a name="section-114-7"></a>

## 114.7 Use an Independently Specified Reference to Test a Relation

Suppose $K$ is specified before a pair is checked. Define its normalized product $N=xy/K$ and residual $\varepsilon_{R}=N-1$. If a proposed partner is $y=(K/x)(1+\delta)$, with $\delta>-1$, then

$$
N=1+\delta,\qquad \varepsilon_R=\delta.
$$

The residual measures departure from that reciprocal relation. The following are constructed checks against $K=16$:

| Pair    | Normalized product $N$ | Residual $\varepsilon_{R}$ |
|---------|------------------------|----------------------------|
| $(2,8)$ | 1                      | 0                          |
| $(2,9)$ | 9/8                    | 1/8                        |
| $(5,5)$ | 25/16                  | 9/16                       |

If $K$ is instead defined separately as the product of each checked pair, $N=1$ follows automatically. That choice can organize the data into product levels, but it supplies no independent test of a previously proposed coefficient.

An independently specified reference may itself be uncertain. Its source and uncertainty then belong to the comparison. Independence here concerns how the reference is obtained; it does not promise perfect knowledge.

<a name="section-114-8"></a>

## 114.8 Propagate Error Through the Normalization

Assume an exact underlying pair satisfies $xy=K$. Let reported values be $\hat{x}=x(1+e)$, $\hat{y}=y(1+f)$, and $\hat{K}=K(1+g)$, with all three multipliers positive. Then

$$
\widehat N=\frac{\widehat x\widehat y}{\widehat K}
=\frac{(1+e)(1+f)}{1+g},
\qquad
\widehat N-1=\frac{e+f+ef-g}{1+g}.
$$

If $|e|\leq E$, $|f|\leq F$, and $|g|\leq G<1$, the triangle inequality and the lower bound $1+g\geq1-G$ give

$$
|\widehat N-1|
\le\frac{E+F+EF+G}{1-G}.
$$

The denominator matters. A normalization reference with a poorly controlled relative error can weaken the comparison even when the contributor readings are accurate.

Conversely, an exact normalized product can conceal errors in the separate readings. Replacing $x$ by $cx$ and $y$ by $y/c$ leaves their product unchanged for any $c>0$, while changing their ratio by $c^{2}$.

Checking the product therefore tests only the relationship recorded by that product. Claims about the individual contributors require additional information. As in [Chapter 113](chapter-113.md), correlated variation can cancel in the reported result.

<a name="section-114-9"></a>

## 114.9 Check the Feasible Range of Reciprocal Partners

The map is closed on all positive reals. An application may admit only a bounded range $D=[L,U]$, with $0<L\leq U$.

A pair is feasible under this common range restriction exactly when both $x$ and $K/x$ belong to $D$. The possible first coordinates therefore form

$$
E=D\cap[K/U,K/L]
=\left[\max(L,K/U),\ \min(U,K/L)\right],
$$

provided the lower endpoint does not exceed the upper one. Otherwise $E$ is empty. The interval follows directly by solving $L\leq K/x\leq U$ for positive $x$.

For $K=16$ and $D=[2,6]$, the feasible set is $[8/3,6]$. The pair $(2,8)$ remains a mathematical reciprocal pair but violates the chosen range. The pair $(4,4)$ is feasible.

**[Result 114.9.1](chapter-114.md#section-114-9).** More generally, a feasible pair exists under these symmetric interval bounds exactly when $L^{2}\leq K\leq U^{2}$, or equivalently $\sqrt{K}$ belongs to $D$. Necessity follows by bounding the product of two admitted values. Sufficiency follows by taking the equal pair $(\sqrt{K},\sqrt{K})$.

Once $E$ is nonempty, reciprocal exchange preserves it: each feasible partner is itself the first member of the reversed feasible pair. Closure on the full mathematical domain and feasibility in a restricted application are separate results.

<a name="section-114-10"></a>

## 114.10 Add a Convergence Rule Explicitly

A fixed point identifies an unchanged input. Repeated application of an involution need not approach it.

For $x_{n+1}=K/x_{n}$, applying the map twice gives $x_{n+2} = x_{n}$. Every nonfixed positive starting value therefore alternates between two distinct values. In $d_{n}=\log(x_{n}/m)$, the update is $d_{n+1}=-d_{n}$.

An additional rule can produce convergence. Choose a fixed $0<\lambda<1$ and define

$$
x_{n+1}=x_n^{1-\lambda}
\left(\frac K{x_n}\right)^\lambda.
$$

This takes a weighted average of the current and reciprocal logarithmic coordinates. Consequently,

$$
d_{n+1}=(1-2\lambda)d_n,
\qquad d_n=(1-2\lambda)^n d_0.
$$

Since $|1-2\lambda|<1$, $d_{n}$ approaches zero and $x_{n}$ approaches $m$. At $\lambda=1/2$, the fixed point is reached in one step. At $\lambda=1$, the rule returns to the original two-cycle behavior.

The convergence belongs to this specified update. It supplies an explicit mathematical mechanism for selecting the fixed point, beyond the reciprocal pairing alone. Interpreting the update as a physical process would require an account of what implements it and why its assumptions hold.

<!-- FIGURE_INSERT_BEGIN 85 -->

<a name="figure-85"></a>

### Figure 85. A fixed point need not attract repeated exchanges

<img src="../images/plate-85.svg" alt="Figure 85. A fixed point need not attract repeated exchanges. The full reading and scope follow this plate.">

The positive reciprocal involution fixes the midpoint but alternates every other starting value. A distinct, explicitly weighted update instead contracts logarithmic distance to that same point. $$ R(x)=\frac{16}{x},\quad m=4,\quad d=\log(x/4),\qquad R:\ d\mapsto-d. $$

**Reading the figure.** Both panels begin at $x_0=8$ (so $d_0=\log2$). Exchange alone produces $8,2,8,2,\ldots$; the weighted rule approaches $x=4$. An unchanged point is not automatically an attracting point.

**Scope.** [Chapter 114.1](chapter-114.md#section-114-1) and 114.10. The contraction belongs to the added update, not the reciprocal law itself. These are exact deterministic mathematical iterations, not an inferred physical relaxation mechanism.

\[Drawing: see [Figure 85](chapter-114.md#figure-85) in the PDF.\]

<!-- FIGURE_INSERT_END 85 -->

<a name="section-114-11"></a>

## 114.11 Give a Distinguished Value an Application-Specific Meaning

A value can be distinguished because it is a fixed point, a preserved product, a chosen reference, or the limit selected by an update. These roles can coincide in one model while requiring different evidence in an application.

One matching pair cannot establish a reciprocal law across inputs. At an observed positive pair $(x_{0},y_{0})$, both the constant rule $y=y_{0}$ and the reciprocal rule $y=x_0y_0/x$ fit that pair. At another positive input $x_{1}\ne x_{0}$, their predictions differ. A comparison across inputs can distinguish them if its resolution and conditions permit.

Likewise, several products normalized separately to one do not establish a common raw coefficient. A physical significance claim needs identified quantities, a justified reference, controlled changes, an error account, and observations capable of discriminating the proposed relation from alternatives.

If the claim concerns an attained state, add the process that selects it. If it concerns recovery after disturbance, add an evolution and a perturbation question. The mathematical construction clarifies what each claim would require.

<a name="section-114-12"></a>

## 114.12 Carry the Relation Together with the Reference

A reciprocal-family record includes the positive domain, coefficient, partner rule, fixed point, and any restricted feasible range. A normalized record includes its reference quantities and enough scale information to recover the original values when that matters.

Coordinate changes transport the map and domain. Parameter comparisons state which quantities change and which remain fixed. Error estimates include the normalization reference as well as the contributors. A product report identifies which remaining differences it leaves unresolved.

The construction then supports several precise conclusions: reciprocal exchange is reversible; the equal positive pair is fixed; normalized families can share a form; and an added update can select the center. Each conclusion keeps the rule that establishes it.\[114\]

[Chapter 115](chapter-115.md) turns to typed interactions and constructed wholes. It asks how declared input and output kinds shape a combination, including cases where contributors cannot be treated as interchangeable values of one numerical kind.

SOURCE NOTE

\[114\] The reciprocal involution, logarithmic representation, product-level variation, and scale-sensitive normalization develop the results of §§27.2–27.8; the distinction between an independently specified reference and a case-by-case fitted one returns to §§85.1–85.3. The bounded coordinate, normalized residual, relative-error quotient, feasible-interval criterion, and weighted logarithmic iteration are explicit constructions with the algebra and inequalities given here. Tables contain constructed exact values. No empirical reciprocal law or physical relaxation process is inferred from these definitions.
