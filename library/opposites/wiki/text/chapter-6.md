[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 53](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=53) · [Previous](chapter-5.md) · [Next](chapter-7.md)

# CHAPTER 6 Intermediates, Extremes, and Boundaries

A contrast can organize a field without placing every case at one of two extremes. Intermediate values may be admitted, a boundary may need its own rule, and a named endpoint may remain unoccupied.

The distinctions concern several things at once: the available scale, the values actually represented, the categories defined on them, and the information retained by an observation. Keeping these apart helps us understand what a middle position is and what follows from finding one.

This chapter also introduces graded membership. A precise value, a degree of membership, and uncertainty about a value can all be represented numerically. Their numbers answer different questions.

<a name="section-6-1"></a>

## 6.1 Order and Measurement

Concepts · [Threshold](appendix-i.md#term-threshold)

An order tells us which values precede or exceed others. It need not supply distances, equal intervals, or an operation for mixing them.

Consider five settings ordered

$$
A<B<C<D<E.
$$

One numerical coding assigns them $0,1,2,3,4$. Another assigns $0,1,2,8,100$. Both preserve their order.

$C$ remains the middle setting by rank: two settings lie below it and two above. But the arithmetic average of the endpoint codes is 2 under the first coding and 50 under the second. The second average does not even name an admitted setting.

The second coding is another representation of the order. It is not a claim that the two representations preserve distances. To interpret a numerical midpoint as an equal physical interval, mixture, or division of effort requires further structure.

A useful account therefore states what its scale supports. An order can establish between-ness. A metric can establish distance. An averaging operation can define a particular middle value. Those contributions can be connected when their relationship is specified.

<a name="section-6-2"></a>

## 6.2 Bounds and Attained Extremes

Take the admitted value interval

$$
I=[0,4].
$$

Both endpoints belong to it. Zero is its least value and 4 its greatest. Suppose a complete constructed collection has exactly three records, with values $1,2,3$. Neither endpoint is populated in that collection.

The value space and the collection’s attained range are different. If $1,2,3$ instead describe only an inspected sample, the narrower conclusion is that neither endpoint has been observed. The sample alone does not establish that the wider collection lacks endpoint cases.

Now choose another domain,

$$
J=(0,4).
$$

Its values remain strictly above 0 and below 4. The two numbers are bounds, but neither belongs to $J$. There is no least or greatest member: any admitted value has another admitted value closer to either bound.

An extreme can therefore mean an attained endpoint or a bound approached without attainment. These are different mathematical arrangements.

The value space also differs from the collection measured. An observable may assign values in $I$ while its actual records realize only a few of them. The presence of an intermediate value in the allowed scale does not establish that a represented object has that value.

A gap in a classification needs an actual witness in the collection under consideration. A place where such a witness could occur does not establish that one occurs.

<a name="section-6-3"></a>

## 6.3 Thresholds and Boundary Assignment

A threshold converts an ordered value into a category assignment. Its boundary convention is part of its definition.

On $I$, compare four possible pairs of rules at the cut 2:

| Lower category | Upper category | What happens at 2 |
|----------------|----------------|-------------------|
| $x<2$          | $x>2$          | Neither applies   |
| $x\leq2$       | $x>2$          | Lower applies     |
| $x<2$          | $x\geq2$       | Upper applies     |
| $x\leq2$       | $x\geq2$       | Both apply        |

The numerical values have not changed. Their category memberships differ because the rules differ.

The first pair leaves a single boundary value uncovered. Separated cuts can leave an entire intermediate region: lower defined by $x\leq1$ and upper by $x\geq3$ leave every value in $(1,3)$ outside both.

Here numerical values themselves are the cases. For a separate collection of records, the observable’s attained values decide whether the gap is populated. If that collection has just two records with values 1 and 3, the same two threshold categories cover both records.

The threshold comparison retains the scale, the observable, the represented collection, and the boundary rules. The threshold names alone do not determine the profile.

A boundary convention can be chosen for a particular task. Once chosen, it makes an exact assignment at the cut. Whether that convention serves the task is a further question about its purpose and consequences.

<a name="section-6-4"></a>

## 6.4 Continuous Values and Discrete Displays

A discrete report can be derived from a continuously varying quantity.

Suppose $x$ can take any value in $[0,4]$. Define a rounded display by

$$
Q(x)=\left\lfloor x+\frac12\right\rfloor,
$$

where the floor sign selects the greatest integer not exceeding its argument. This rule assigns half-unit ties upward.

A displayed value of 2 then corresponds to

$$
1.5\leq x<2.5.
$$

The display groups many distinct values into one code. For example,

$$
Q(1.8)=Q(2.2)=2.
$$

If a decision requires $x\geq2$, however, those two values fall on different sides of its threshold. The display alone cannot decide which case is present.

The underlying value, the rounded report, and the decision category perform different functions. Changing one of their rules need not change the others.

The converse caution also matters. A model whose admitted settings are exactly $0,1,2,3,4$ does not acquire a setting 2.2 merely because the numerical labels have values between them. Extending the model to continuous values is another modeling choice.

Before interpreting an intermediate reading, identify whether it belongs to the represented system, the measurement, the display, or a classification made from the display.

<a name="section-6-5"></a>

## 6.5 Unpopulated, Unavailable, Unknown, and Undefined

Several different conditions can leave an expected entry missing.

| Condition              | Example                                                                   | What is missing                          |
|------------------------|---------------------------------------------------------------------------|------------------------------------------|
| Unpopulated endpoint   | The complete collection has values $\{1,2,3\}$, although $I$ admits 4     | A witness in that collection             |
| Unavailable transition | Position 4 is admitted, but a paid step cannot reach it with zero credits | An enabled route                         |
| Unknown reading        | A record supplies no value for $x$                                        | Information about the case               |
| Undefined observable   | The ordinary real reciprocal $g(x)=1/x$ is asked for at $x=0$             | A value under that function’s definition |
| Excluded bound         | Zero bounds $J=(0,4)$ but is not in $J$                                   | Membership in the declared domain        |

These conditions call for different responses. Another observation can address a missing reading. More resources may enable a route. A different function or an explicit extension may answer a question outside the original function’s domain. None follows merely from filling the blank with zero.

For the ordinary real reciprocal, approaching 0 through positive inputs gives unbounded outputs. Those defined outputs do not assign a real value to $g(0)$. A proposed extension would need its own objects and rules.

Likewise, an unoccupied endpoint does not make a scale incomplete. A collection can realize a restricted range within a well-defined value space.

The record should preserve which kind of absence is present. Otherwise an observation problem can be mistaken for a boundary of the model, or a blocked action for an impossible target.

<a name="section-6-6"></a>

## 6.6 A Precise Cut and an Uncertain Reading

An exact classification rule can coexist with incomplete measurement information.

Define $H$ by $x\geq2$. If $x$ is known to be exactly 2, the rule puts it in $H$. If the only established information is

$$
1.9\leq x\leq2.1,
$$

some admitted values satisfy $H$ and others do not. The uncertainty concerns which value is present, rather than how the threshold is defined.

If a later observation establishes $x=2.05$, the classification becomes settled under the same rule. No boundary convention has changed.

Bounds on a reading also do not supply a probability distribution. A uniform distribution across the interval would be an additional assumption. Different distributions compatible with the bounds can assign different probabilities to being above the cut.

A record can therefore retain an exact predicate, an interval of possible measurements, and an unresolved membership. This is different from assigning a known value a partial degree of membership.

<a name="section-6-7"></a>

## 6.7 Graded Membership

A classical category can be represented by an indicator function taking values 0 and 1. On the four-card collection, the red-marked category has membership vector

$$
(1,1,0,0)
$$

in the order $a,b,c,d$. Its complement has vector $(0,0,1,1)$.

A fuzzy-set representation permits a membership function

$$
\mu:X\longrightarrow[0,1].
$$

Each admitted object receives a grade under that function. This membership-function representation is the foundational description given in Zadeh’s account of fuzzy sets. \[3\]

For a worked model, use a new value interval $[0,10]$. Define a graded description $H$, called high, by

$$
\mu_H(x)=
\begin{cases}
0,&0\leq x\leq3,\\
(x-3)/4,&3<x<7,\\
1,&7\leq x\leq10.
\end{cases}
$$

The function supplies an exact grade for every admitted value. In particular,

$$
\mu_H(4.2)=0.3,\qquad \mu_H(5)=0.5.
$$

These are stipulated descriptions of known values. Applying this curve to a particular subject would require reasons for its thresholds and shape.

Allowing grades between 0 and 1 does not require every grade to be attained. For example, the function $\mu(x)=x$ on $X=(0,1)$ assigns no object grade 0 or grade 1, although its declared codomain $[0,1]$ contains both endpoints.

Nor must every membership function be continuous. The ramp above is one chosen construction. The allowed grade range and the function’s actual properties remain distinguishable.

<a name="section-6-8"></a>

## 6.8 The Operators Belong to the Model

Once grades are introduced, their combination rules must be stated.

For the present example, choose the graded complement

$$
n(u)=1-u,
$$

and use minimum for conjunction and maximum for disjunction. At the grade $u=0.3$, these give

$$
n(u)=0.7,
$$

$$
\min(u,n(u))=0.3,\qquad
\max(u,n(u))=0.7.
$$

At each case, classical indicator functions assign grade 0 to the intersection of a category with its complement and grade 1 to their union. The chosen graded operations produce different values at this intermediate grade.

At binary grades 0 and 1, these same operations recover the corresponding classical calculations. The extension to intermediate grades changes which identities hold throughout the algebra.

This is not a report that an earlier classical claim and its denial have both become true. The representation and its operations have changed.

[Chapter 65](chapter-65.md) compares other graded operators. Their consequences follow from their definitions; the same words and, or, and not can name different operations.

<a name="section-6-9"></a>

## 6.9 Membership and Probability

A membership grade and a probability can have the same numerical value while answering different questions.

Keep the high-membership function just defined. A known level of 5 has grade 0.5.

Now add a separate sampling rule: a random level $Z$ equals 5 or 8, each with probability one half. Define the event $E$ to mean $Z\geq7$. Before observing the result, $E$ has probability 0.5.

If the observed result is 5, $E$ is false, while the membership grade $\mu_H(5)$ remains 0.5. The probability about the sampled event and the grade assigned to the known value have different conditions.

The same model can use both. The sampled membership grade is 0.5 when $Z=5$ and 1 when $Z=8$. Its average is

$$
\frac12(0.5)+\frac12(1)=0.75,
$$

which differs from the probability 0.5 of $E$.

This calculation does not make probability and graded membership incompatible. It shows why their relationship needs an explicit model. A distribution describes how sampling is represented; a membership function describes how each value is graded.

The numerical interval $[0,1]$ alone does not identify which meaning a number carries. The record must retain the function, event, sampling rule, or other conditions that give it its role.

<a name="section-6-10"></a>

## 6.10 What an Intermediate Case Contributes

Intermediate cases can reveal possibilities hidden by a two-pole description. They can also expose a missing measurement rule, an unpopulated region, or a distinction that a coarse display cannot retain.

Their presence does not automatically determine what should be chosen.

Suppose the task requires a level of at least 8 on the $[0,10]$ scale. The numerical middle 5 does not meet it. Even grade 1 under the chosen high function does not establish that requirement: level 7 has full membership in $H$ but remains below the task’s threshold.

The membership description and the task criterion must therefore be assessed together. A fitting response depends on what the situation requires, what can be reached, and what consequences the choice has.

For a usable record, retain the admitted values, the values actually represented, the order or measure, the thresholds, and the boundary conventions. If grades or probabilities appear, identify the functions and rules that give them meaning.

To investigate a case, begin with one scale and two category rules. Find a boundary case and an intermediate case, if the domain admits them. Then change the display resolution, the threshold, or the represented collection one at a time. State which memberships change and why.

Distinguish what the model permits from what has been observed and what an available action can realize. Admissibility, observation, and available action remain separate entries in a comparison.

SOURCE NOTE

\[3\] L. A. Zadeh, “Fuzzy Sets,” Information and Control 8(3), 1965, 338–353. DOI: 10.1016/S0019-9958(65)90241-X. Publication record and English abstract on the journal reprint page: <https://www.mathnet.ru/eng/fssc12> The reference supports the membership-function representation. The piecewise function, sampling example, and operator calculations in this chapter are explicitly defined worked constructions.
