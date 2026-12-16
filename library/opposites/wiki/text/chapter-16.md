[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 123](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=123) · [Previous](chapter-15.md) · [Next](chapter-17.md)

# CHAPTER 16 Quantifiers, Conditions, and Scope

A claim has a range. It concerns certain cases, under certain interpretations and conditions, with a particular demand on how many cases satisfy it. Changing that demand can turn a true statement into a false one while leaving every membership assignment unchanged.

A short table entry also needs its result and scope. Its conditions belong to the result. A summary remains useful when it preserves enough scope to distinguish what has been established from what is being asked next.

<a name="section-16-1"></a>

## 16.1 A Case, Some Case, and Every Case

Concepts · [Witness](appendix-i.md#term-witness)

Fix a carrier $X$ and its interpretation. Write $\varphi(x)$ for a condition on a case $x$. Any other parameters remain fixed unless explicitly varied.

The expression $\varphi(c)$ concerns the case named by $c\in X$. The existential claim

$$
\exists x\in X\;\varphi(x)
$$

requires at least one admitted witness. The universal claim

$$
\forall x\in X\;\varphi(x)
$$

requires the condition at every admitted case.

A true instance supplies an existential witness. A universal statement supplies each correctly referenced instance. An existential statement alone does not identify an arbitrarily chosen name as its witness, and a successful instance alone does not establish the universal.

For example, on $X=\{a,b,c,d\}$, let $A=\{a,b\},B=\{b,c\}$, with predicates $P,Q$ interpreted by those extensions. The case $b$ establishes

$$
\exists x\in X\;\bigl(P(x)\land Q(x)\bigr).
$$

It does not establish that every case satisfies both predicates. The case $d$ satisfies neither. Naming the witness retains information that the existential formula alone leaves open.

<a name="section-16-2"></a>

## 16.2 Negation Changes the Quantifier

In this classical setting,

$$
\neg\bigl(\forall x\in X\;\varphi(x)\bigr)
\iff
\exists x\in X\;\neg\varphi(x),
$$

and

$$
\neg\bigl(\exists x\in X\;\varphi(x)\bigr)
\iff
\forall x\in X\;\neg\varphi(x).
$$

Failure of a universal statement therefore requires a counterexample. Failure of an existential statement requires the absence of every qualifying witness.

In the example, $d$ refutes universal coverage because $\neg(P(d)\lor Q(d))$. The claim that coverage fails means that some case falls outside both extensions. It does not mean that every case does.

The distinction matters when recording negative findings. Failure to find a witness among selected observations, by itself, leaves a larger existential question open. A proof that no admitted case can qualify, or a complete finite examination, can settle it negatively.

Our main predicate-pair classification uses nonempty carriers. A restricted range can nevertheless be empty. Over an empty range, a universal claim has no counterexample and is true under these semantics; an existential claim is false. Even on nonempty $X$, a universal assertion about all $P$-cases does not guarantee that any $P$-case exists.

<a name="section-16-3"></a>

## 16.3 The Order of Quantifiers

Consider people $N=\{\text{Mira},\text{Sol}\}$, messages $M=\{m,n\}$, and the complete assignment relation

$$
\operatorname{Assigned}
=\{(\text{Mira},m),(\text{Sol},n)\}.
$$

Then

$$
\forall p\in N\;\exists r\in M\;
\operatorname{Assigned}(p,r)
$$

is true: every person has an assigned message. The witness may depend on the person.

By contrast,

$$
\exists r\in M\;\forall p\in N\;
\operatorname{Assigned}(p,r)
$$

is false. It requires one message assigned to everyone. Neither $m$ nor $n$ supplies that common witness.

The second statement would imply the first: a message serving everyone could serve each person in turn. The example blocks the reverse inference.

This is another form of the shared-witness question. Separate successes can use different values. A claim requiring one value throughout the range makes a stronger demand, and its quantifier must retain that position.

<a name="section-16-4"></a>

## 16.4 Bound Variables and Safe Substitution

A quantifier binds its variable within its scope. Renaming a bound variable consistently can preserve the claim; accidentally binding a previously free variable can change it.

For a concrete control, take $U=\{0,1\}$. The sentence

$$
\forall x\in U\;\exists y\in U\;(x\ne y)
$$

is true. Each element has a different partner.

To instantiate the outer variable with a free variable also named $y$, first rename the inner bound variable to $z$. The correct instance is

$$
\exists z\in U\;(y\ne z),
$$

which holds for either value assigned to the free $y$.

A naive replacement producing $\exists y\in U\;(y\ne y)$ instead gives a false sentence. The inner quantifier has captured the inserted variable. Every argument still has the correct sort, yet the intended instance has been lost. Correct substitution must preserve scope as well as typing.

<a name="section-16-5"></a>

## 16.5 Conditions and Consequences

The classical conditional $\varphi\Rightarrow\psi$ fails exactly when $\varphi$ is true and $\psi$ false. Its truth alone does not establish $\varphi$, a causal connection, or the truth of $\psi$.

For example, the premises

$$
\forall x\in X\;(P(x)\Rightarrow Q(x)),
\qquad P(c)
$$

together support $Q(c)$. Both premises must hold in the same interpretation with the same references. The universal conditional alone supplies no $P$-membership.

Nor does $Q(c)$ reverse the implication. In a separate interpretation on our four-case carrier, let $P$ hold only at $a$, and $Q$ at $a,b$. The universal conditional holds, and $Q(b)$ is true, while $P(b)$ is false.

**[Definition 16.5.1](chapter-16.md#section-16-5).** Semantic consequence makes the wider range explicit. Write $\Gamma\models_{\mathcal K}\psi$ when every model in the admitted class $\mathcal K$, under every suitable assignment of free variables, satisfies $\psi$ whenever it satisfies all premises in $\Gamma$. One shared model and assignment must serve the premises and conclusion.

An established consequence preserves truth under its conditions. Applying it to a subject also requires support for those conditions. If no admitted model satisfies the premises together, the consequence holds vacuously and supplies no realized example of them.

<a name="section-16-6"></a>

## 16.6 Witnesses, Exhaustive Checks, and General Proofs

Concepts · [Counterexample](appendix-i.md#term-counterexample) · [Profile](appendix-i.md#term-profile) · [Witness](appendix-i.md#term-witness)

Different claims call for different support. A single admitted both witness settles an overlap claim. For the complementary assignment $A=\{a,b\},B=\{c,d\}$, checking all four cases establishes coverage on that finite carrier. An arbitrary-carrier complement theorem needs an argument covering its full stated range.

Such an argument was given in [Chapter 14](chapter-14.md). Exclusion puts every member of $B$ outside $A$; coverage puts every admitted case outside $A$ into $B$. The two inclusions establish $B=X\setminus A$. The reasoning applies to an arbitrary case, rather than depending on four particular names.

An exhaustive finite examination can be a proof of a finite claim. It can also support a broader theorem when an additional argument reduces every relevant case to the checked family. The reduction belongs to the proof.

For example, every nonempty two-predicate occupied-region profile is realizable on a four-case carrier. If a property depends only on that profile, and every such profile is checked, the realization result connects the finite check to all admitted nonempty carriers.

A claim about the number of cases cannot automatically use that bridge. The singleton profile $\{10\}$ can occur on four cases or five, while the population differs. Scope includes what the claimed property depends on.

A countermodel has an equally precise obligation: it must satisfy the retained premises while defeating the proposed conclusion. An example excluded by those premises cannot refute their conditional result.

<a name="section-16-7"></a>

## 16.7 Resource Conditions Attached to a Witness

For a real resource parameter $R$, return to real configurations $(a,b)$ and define the target set

$$
F_R=\{(a,b)\in\mathbb R^2:
a\geq1,\ b\geq1,\ a\leq2b,\ a+b\leq R\}.
$$

The resource parameter $R$ remains fixed while asking whether a qualifying configuration exists.

The set is nonempty exactly when $R\geq2$. Necessity follows from $a+b\geq2$. Sufficiency follows because $(1,1)$ satisfies every target condition whenever $R\geq2$.

Holding $a=3$ asks a different existential question. The ratio condition requires $b\geq1.5$, so the budget requires $R\geq4.5$. Conversely, $(3,1.5)$ is a qualifying witness whenever that resource condition holds.

Thus at $R=4$, targets exist, but none has $a=3$. The configuration $(2,1)$ qualifies. From the starting configuration $(3,1)$, it changes only $a$; changing both variables is unnecessary.

The starting configuration itself violates the target ratio. For $2\leq R<4$, targets still exist but the start also violates the reduced budget. A target-existence theorem does not assert that the nominated start already satisfies the conditions of a proposed process.

<a name="section-16-8"></a>

## 16.8 Admissibility, Actuality, and Information

Quantifiers acquire their subject matter from their declared range. They can range over observed entities, constructed configurations, or admitted possibilities. They are not confined by their syntax to actual observations.

For a small possibility model, let $W=\{w_0,w_1\}$, designate $w_0$ as the current case, and let a condition $\varphi$ hold only at $w_1$. Then

$$
\exists w\in W\;\varphi(w)
$$

is true, while $\varphi(w_0)$ is false and $\forall w\in W\;\varphi(w)$ is false. The condition is possible within this admitted range, absent at the designated case, and not necessary within $W$.

Information introduces another range. If accurate information narrows the candidates for the current case to $I=\{w_0\}$, it settles that the current case fails $\varphi$. It leaves $w_1$ admissible in $W$.

Replacing $W$ itself with $\{w_0\}$ would instead remove the possibility witness. Narrowing candidates for actuality and changing admissibility can use the same written subset while performing different operations.

The interpretation must also say what admits the cases: mathematical consistency, specified constraints, competing hypotheses, or another rule. Existence in that range has the force supplied by that interpretation.

<a name="section-16-9"></a>

## 16.9 Possibility and Practical Access

Reachability adds allowed actions or paths. A target can belong to an admitted state carrier without being attainable from the designated start under the chosen repertoire.

At $R=4$, start from $(3,1)$ and permit only increases of $b$, holding $a=3$, with the budget enforced throughout. The budget requires $b\leq1$, while fitting the ratio would require $b\geq1.5$. No target is reachable under those rules, although $F_4\ne\varnothing$.

Now permit the path

$$
a(t)=3-t,\qquad b(t)=1,\qquad 0\leq t\leq1.
$$

Both lower bounds hold, and $a(t)+b(t)=4-t\leq4$. Its endpoint is the target $(2,1)$. Under this declared path repertoire, a budget-feasible repair is available.

The ratio is restored at the endpoint; it is not satisfied throughout the path. Requiring it at every instant, including the already failing start, would describe a different problem. Endpoint restoration and preservation of an initially satisfied condition require different claims.

These results concern the stipulated state and action model. Applying the path to a real process requires an interpretation supporting those controls and constraints.

<a name="section-16-10"></a>

## 16.10 Keeping the Conditions in the Summary

For the resource model, a compact summary can retain its operative conditions:

| Result                                                 | Scope and conditions                                                       | Witness or argument                              |
|--------------------------------------------------------|----------------------------------------------------------------------------|--------------------------------------------------|
| A target exists                                        | $R\geq2$, with the stated definition of $F_R$                              | $(1,1)$                                          |
| A target with $a=3$ exists                             | $R\geq4.5$                                                                 | $(3,1.5)$                                        |
| No target is reachable by increasing only $b$          | Start $(3,1)$, $R=4$, $a$ fixed, budget enforced                           | Required bounds $b\geq1.5$ and $b\leq1$ conflict |
| A target is reachable by the displayed decrease of $a$ | Start $(3,1)$, $R=4$, displayed path permitted, ratio required at endpoint | $(3-t,1)$, ending at $(2,1)$                     |

The table preserves which variable is held fixed, which range is being tested, and which conditions govern the path. Removing those fields would change the claims its short result column appears to make.

As an exercise, negate the statement that every person has an assigned message. Compare its negation with the statement that no person has an assigned message. Then explain why one message assigned to everyone is stronger than each person having some assigned message.

Next, classify the support in the resource table: an explicit witness, a general bound, or a permitted path. Identify which facts about an intended application would still require evidence.

Finally, explain how learning the designated case in $W$ can change an observer’s conclusion without changing the model’s admissible possibilities.
