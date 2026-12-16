[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 855](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=855) · [Previous](chapter-112.md) · [Next](chapter-114.md)

# CHAPTER 113 Limiting Processes and Finite Products

Two quantities can change in different directions while their product approaches a definite value. That result depends on how they change together. Describing one as shrinking and the other as growing leaves much of the relevant information unstated.

[Chapter 112](chapter-112.md) distinguished an operation on admitted inputs from a completion at a boundary. This chapter follows families of admitted inputs toward a limit. It recovers the earlier rate-cancellation result and then asks how errors, correlated variation, and additional parameters affect the conclusion.

The aim is to identify which relationships determine a finite result and what remains available when a simplified description omits those relationships.

<a name="section-113-1"></a>

## 113.1 Specify the Shared Approach

Concepts · [Finite](appendix-i.md#term-finite) · [Limit](appendix-i.md#term-limit)

Let $t$ be a positive dimensionless parameter approaching zero. Take $a(t)$ and $b(t)$ to be positive finite real numbers for every admitted $t$ in an interval $0<t<t_{0}$. Their product $P(t)=a(t)b(t)$ is an ordinary real product at each such input.

The parameter can index a sequence of configurations or an approach within a mathematical model. It need not be physical time. A limit calculation alone supplies no speed of execution, resource allowance, or process that realizes the family.

The shared parameter records a dependence. Changing how $b$ is paired with $a$ can change the product even when $a$ still approaches zero and $b$ still grows without bound.

Keep the interval, direction of approach, fixed parameters, and admitted configurations explicit. A result established along one family is not automatically a result for every approach to the same boundary description.

<a name="section-113-2"></a>

## 113.2 Compare Outcomes with the Same Individual Endpoint Behavior

Concepts · [Finite](appendix-i.md#term-finite) · [Limit](appendix-i.md#term-limit)

Three elementary families illustrate the difference:

| First factor | Second factor           | Product   | Behavior as $t$ decreases to zero         |
|--------------|-------------------------|-----------|-------------------------------------------|
| $t$          | $C/t$, with fixed $C>0$ | $C$       | The same positive finite value throughout |
| $t$          | $t^{-1/2}$              | $t^{1/2}$ | Approaches zero                           |
| $t$          | $t^{-2}$                | $t^{-1}$  | Grows without bound                       |

In every row, the first factor approaches zero and the second grows without bound. Their products have different behavior. Even within the first row, every positive $C$ is permitted.

The endpoint descriptions therefore determine neither finiteness nor a particular finite value. The pairing law carries information that those descriptions omit.

Each calculation concerns finite terms at admitted positive $t$. The limit of the product remains a conclusion about that family. Treating the endpoint descriptions as the inputs of a new operation would require the separate declaration discussed in [Chapter 112](chapter-112.md).

<a name="section-113-3"></a>

## 113.3 Cancel the Rates under Explicit Hypotheses

Concepts · [Limit](appendix-i.md#term-limit)

Suppose, more generally, that

$$
a(t)\sim At^\alpha,
\qquad b(t)\sim Bt^{-\beta},
\qquad A,B,\alpha,\beta>0.
$$

The symbol $\sim$ means that the ratio to the stated leading expression approaches one. These assumptions give more information than the separate endpoint descriptions.

For a fixed real exponent $r$, write $a=At^{\alpha}(1+u)$ and $b=Bt^{-\beta}(1+v)$, where $u$ and $v$ approach zero. Positivity makes the powers available. Then

$$
a(t)^r b(t)
=A^rB\,t^{r\alpha-\beta}(1+u(t))^r(1+v(t)).
$$

**[Result 113.3.1](chapter-113.md#section-113-3) (G21).** The final two factors approach one. A finite positive limit therefore occurs exactly when

$$
r=\frac{\beta}{\alpha},
\qquad
\lim_{t\downarrow0}a(t)^r b(t)=A^{\beta/\alpha}B.
$$

For $r\alpha-\beta>0$ the limit is zero; for $r\alpha-\beta<0$ it diverges positively. These conclusions hold under the stated asymptotic forms. They are the conditional power-balance result developed earlier in the book.

For example, $a(t)=2t^{2}$ and $b(t)=3t^{-3}$ require $r=3/2$. The resulting product $a(t)^{3/2}b(t)$ is exactly $3\cdot2^{3/2}$. The exponents select the compensating power; they do not remove the amplitudes.

<a name="section-113-4"></a>

## 113.4 Retain the Magnitude and Its Units

Changing $A$ or $B$ changes the remaining value while leaving the balancing exponents unchanged. A calculation of rate cancellation therefore needs its amplitude record.

A geometric family makes the point concrete. Let $\ell_{0}$ be a fixed positive length and $C$ a fixed positive dimensionless constant. Construct rectangles with width $\ell_{0}t$ and length $\ell_{0}C/t$. Their area is $\ell_{0}^{2}C$ for every positive $t$.

The shape changes while the area remains fixed. Changing $C$ changes the area; changing $\ell_{0}$ changes its scale. The family does not select a universal area merely because its two dimensions vary reciprocally.

Every member of the family is a finite mathematical configuration. Realizing particular members would require a separate account of materials, dimensions, and available actions.

Likewise, dividing a product by its retained amplitude can give a normalized limit of one. That is a useful coordinate choice with a declared reference. It does not establish that the unnormalized quantity had a parameter-independent value.

<a name="section-113-5"></a>

## 113.5 Turn Relative Errors Into a Product Bound

At matched powers, write

$$
a=At^\alpha(1+u),\qquad
b=Bt^{-\alpha}(1+v),\qquad
\frac{ab}{AB}-1=u+v+uv.
$$

If $|u(t)|\leq Kt^p$ and $|v(t)|\leq Lt^q$ throughout a stated regime, with $K,L\geq0$ and $p,q>0$, then

$$
\left|\frac{ab}{AB}-1\right|
\le Kt^p+Lt^q+KLt^{p+q}.
$$

This gives a quantitative approximation where the bounds are valid. It can support a tolerance at a specified $t$, rather than only a statement about what happens eventually.

The bound need not be sharp. Let $a=2t(1+t)$ and $b=3t^{-1}(1-t)$, with $0<t<1$. Both factors are positive, and

$$
ab=6(1-t^2).
$$

Here $u=t$ and $v=-t$. Their first-order contributions cancel, leaving a relative error of $t^{2}$. The general bound gives $2t+t^{2}$ because it does not use that correlation.

| $t$    | Product  | Absolute difference from 6 |
|--------|----------|----------------------------|
| 1/10   | 5.94     | 0.06                       |
| 1/100  | 5.9994   | 0.0006                     |
| 1/1000 | 5.999994 | 0.000006                   |

The additional relationship between errors improves the conclusion. A bound based only on their separate magnitudes need not recover that improvement.

<a name="section-113-6"></a>

## 113.6 Check an Absolute Error Against the Shrinking Scale

Suppose the intended factors are $t$ and $1/t$, but the first is represented by $t+\eta(t)$, where $\eta(t)\geq0$. The represented product is

$$
(t+\eta(t))\frac1t=1+\frac{\eta(t)}t.
$$

An absolute error tending to zero is not enough to preserve the intended product limit. Its size relative to $t$ matters:

| Added error $\eta(t)$  | Represented product | Limiting behavior              |
|------------------------|---------------------|--------------------------------|
| $t^{2}$                | $1+t$               | Approaches 1                   |
| $kt$, with fixed $k>0$ | $1+k$               | Retains a changed finite value |
| $\sqrt{t}$             | $1+t^{-1/2}$        | Grows without bound            |

In all three cases the added error tends to zero and the first factor still tends to zero. The unbounded partner can nevertheless amplify the error into a changed finite result or divergence.

Within this model, preserving the limit one requires $\eta(t)/t\to0$. This is a relative-scale condition, stronger than $\eta(t)\to0$ alone.

The example is an explicit approximation model. Applying it to measurement or computation requires evidence about the actual error and its dependence on the changing scale.

<a name="section-113-7"></a>

## 113.7 Distinguish Boundedness from Convergence

Concepts · [Bounded](appendix-i.md#term-bounded)

Define $h(t)=2+\sin(1/t)$. It remains between one and three. If $a(t)=t$ and $b(t)=h(t)/t$, the first factor approaches zero and the second grows without bound, while their product is $h(t)$.

The product is bounded but has no limit. Two sequences show why:

$$
t_n=\frac1{\pi/2+2\pi n},
\qquad
s_n=\frac1{3\pi/2+2\pi n}.
$$

Both approach zero as $n$ increases, but $h(t_{n})=3$ and $h(s_{n})=1$. A single limiting value cannot satisfy both subsequences.

The obstruction is not a failure of ordinary multiplication. It is a lack of convergence in the retained amplitude. The fixed-amplitude hypotheses in the power-balance result are substantive conditions.

<a name="section-113-8"></a>

## 113.8 Allow Correlated Variation to Cancel Exactly

The same oscillating $h$ supplies a different construction. Set

$$
a(t)=t\,h(t),\qquad
b(t)=\frac1{t\,h(t)}.
$$

Now $ab=1$ exactly. Since $t\leq a(t)\leq3t$, the first factor approaches zero. Since $b(t)\geq1/(3t)$, the second grows without bound.

The amplitudes relative to $t$ and $1/t$ oscillate instead of approaching fixed positive constants. Yet their joint variation cancels exactly.

This does not contradict the earlier conditional theorem. It shows that its separate fixed-amplitude hypotheses are sufficient for the stated calculation, not necessary for every possible finite product. A different relationship can establish a product directly.

The comparison with the preceding section is instructive. In one construction the oscillating factor remains in the product; in the other it is paired with its reciprocal and disappears. The result depends on their relationship, not on separate descriptions of the oscillation alone.

<a name="section-113-9"></a>

## 113.9 Record Additional Parameters and the Order of Limits

Introduce a second dimensionless parameter $\eta$ and consider the family

$$
P_\eta(t)=\frac{t}{t+\eta},
\qquad t>0,\quad\eta\ge0.
$$

For each fixed $\eta>0$, sending $t$ to zero gives a limit of zero. For each fixed $t>0$, sending $\eta$ to zero gives a limit of one. Consequently,

$$
\lim_{\eta\downarrow0}\lim_{t\downarrow0}P_\eta(t)=0,
\qquad
\lim_{t\downarrow0}\lim_{\eta\downarrow0}P_\eta(t)=1.
$$

The order of the two limiting operations changes the result. A statement that both parameters become small does not settle which calculation is intended.

Joint approaches add further possibilities. Along $\eta=kt$, for a fixed $k\geq0$, the value is exactly $1/(1+k)$. The ratio between the parameters selects the retained value along that path.

An extra parameter therefore belongs in the limit record when its behavior can change the answer. Holding it fixed, setting it to zero, and coupling it to the approaching variable are different conditions.

<!-- FIGURE_INSERT_BEGIN 84 -->

<a name="figure-84"></a>

### Figure 84. A common boundary admits different limiting values

<img src="../images/plate-84.svg" alt="Figure 84. A common boundary admits different limiting values. The full reading and scope follow this plate.">

Two parameters can both approach zero without selecting one limiting value. The relative rate of approach matters, even when the expression has an elementary closed form. $$ P_\eta(t)=\frac{t}{t+\eta},\qquad t>0,\quad\eta\geq0;\qquad P_{kt}(t)=\frac{1}{1+k}. $$

**Reading the figure.** Each approach uses admitted positive $t$ and nonnegative $\eta$. Along $\eta=kt$, the exact value is $1/(1+k)$: a common boundary description does not determine a unique limit. The two iterated limits also disagree.

**Scope.** Chapter 113.9–113.10. Parameter approach is a mathematical family, not necessarily elapsed time. The formula is undefined at $(0,0)$; none of the displayed paths makes that corner an admitted input.

\[Drawing: see [Figure 84](chapter-113.md#figure-84) in the PDF.\]

<!-- FIGURE_INSERT_END 84 -->

<a name="section-113-10"></a>

## 113.10 Distinguish a Fixed-Input Approximation from a Uniform One

For fixed $t>0$, the family $P_{\eta}(t)$ approaches one as $\eta$ approaches zero. The error is $\eta/(t+\eta)$, which tends to zero at that fixed $t$.

This approximation is not uniformly accurate across all $0<t\leq1$. For any $0<\eta\leq1$, choose $t=\eta/2$. Then $P_{\eta}(t)=1/3$, and the error from one is 2/3.

Thus making $\eta$ smaller cannot force the error below one-half for every $t$ in that interval. The chosen $t$ can move toward the boundary with $\eta$.

This is a precise difference between pointwise and uniform control. An approximation adequate at each input held fixed can fail to provide one error guarantee across a changing range of inputs.

The earlier relative-scale test explains the failure. What matters is $\eta/t$, not $\eta$ alone. A practical use near the boundary would need a lower bound on $t$, a suitable relation between the parameters, or another justified error estimate.

<a name="section-113-11"></a>

## 113.11 State What a Finite Product Establishes

A finite product can answer a mathematical question about a family, an invariant, or a normalized observable. Its scope depends on the assumptions and on which quantity was actually calculated.

An exact invariant differs from a convergent product. A convergent product differs from a merely bounded one. A useful error bound differs from an asymptotic assertion without a specified finite-input tolerance. A normalized value differs from a universal raw magnitude.

None of these findings, by itself, specifies a formation process or dynamic stability. The parameter may index configurations without giving a time evolution. A family can preserve an area without supplying a mechanism that restores it after disturbance.

For an application, identify what relates the factors and what evidence supports that relationship. The calculation then clarifies what follows from the model; it does not supply an omitted coupling or a causal explanation merely because the numerical result is finite.

<a name="section-113-12"></a>

## 113.12 Keep the Dependencies Beside the Limit

A usable limit record states the approaching parameter, domain, direction, fixed quantities, and any additional parameters. It identifies the paired family and the quantity whose limit is sought.

Record the rate and amplitude assumptions, including positivity where real powers are used. If an approximation matters at finite inputs, retain its error bounds and the regime where they hold. If variations are correlated, preserve the relationship rather than replacing it with separate magnitude estimates.

Test the conclusion against changed rates, changed amplitudes, oscillation, and different approach paths where these could distinguish the claim. State whether the result concerns an exact product, convergence, boundedness, pointwise approximation, or uniform control.

The finite value is then accompanied by the information that determines it. That makes the result available for comparison, transfer, and correction without asking endpoint labels to carry more than they contain.\[113\]

[Chapter 114](chapter-114.md) turns to reciprocal families and normalized values, examining how a chosen pairing and reference determine what remains fixed.

SOURCE NOTE

\[113\] The conditional power-balance result returns to [Result 20.7.1](chapter-20.md#section-20-7) and the developments in Chapters 27 and 84, with positivity and the asymptotic hypotheses retained. The error-rate bound, correlated-error factors, relative-error controls, oscillating paired families, and two-parameter quotient are explicit mathematical constructions. Their universal statements use the displayed algebra, bounds, and subsequence or path arguments; numerical examples illustrate those results rather than proving them by sampling. No empirical measurement law or physical formation mechanism is asserted.
