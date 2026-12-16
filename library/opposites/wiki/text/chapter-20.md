[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 146](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=146) · [Previous](chapter-19.md) · [Next](part-iii.md)

# CHAPTER 20 Definitions, Models, and Claim Status

A reference work needs to preserve how its claims are supported. A definition fixes a meaning. An assumption opens a conditional inquiry. A proof establishes a consequence under stated conditions. An observation records something through a procedure. An interpretation connects a construction to an intended subject. These contributions can support one another, but each supplies something different.

The distinction matters whenever a short conclusion travels farther than its supporting explanation. “The coarse dynamics is exact” and “the product approaches a constant” can both express correct results. Each becomes misleading when the assumptions, quantifiers, or reference conditions disappear. This chapter establishes a status key and a compact record that keep those conditions available.

<a name="section-20-1"></a>

## 20.1 A Claim and Its Role

The status of a contribution is distinct from the truth of its content and from a reader’s knowledge of that truth. [Chapter 19](chapter-19.md) separated truth in a complete interpretation from what an observer’s record settles. A further question is how a statement enters the inquiry: as a stipulation, a premise, an established consequence, an observation, or a proposal.

The same sentence can occupy different roles in different arguments. “The update depends only on the retained state” may be an assumption in one model, a theorem about another, and an empirical hypothesis about a particular device. Its wording does not settle which role it has.

Status labels therefore attach to a contribution in context. They are neither additional truth values nor a scale running from weak opinion to certainty. A definition and an observation answer different questions. A theorem can be fully established under its assumptions while the suitability of those assumptions remains unresolved.

<a name="section-20-2"></a>

## 20.2 Definitions and Assumptions

A stipulative definition introduces a meaning.

**[Definition 20.2.1](chapter-20.md#section-20-2).** For subsets $A$ and $B$ of a carrier $X$, we can define relative complementarity by

$$
\operatorname{Comp}_X(A,B)
\quad\Longleftrightarrow\quad
B=X\setminus A.
$$

This abbreviation defines a new predicate through an existing expression. The characterization by exclusion and coverage is then established by an argument:

$$
B=X\setminus A
\quad\Longleftrightarrow\quad
A\cap B=\varnothing
\ \text{and}\ 
A\cup B=X.
$$

The definition fixes what the introduced term means. The argument shows that another condition is equivalent to it. Neither step establishes that every pair called “opposites” in ordinary language is complementary.

Definitions also need admissible expressions. Writing an equation with a new symbol does not automatically establish that an object satisfying it exists, that its value is unique, or that its use is consistent with retained rules. A definition by a condition must discharge whichever of those obligations its intended use requires.

An assumption has a different role. Taking a carrier to be nonempty restricts the inquiry. Taking an update to be deterministic selects a kind of model. Those premises can yield exact conclusions without being observations of an external system. Their continued use should keep their conditional role visible.

<a name="section-20-3"></a>

## 20.3 The Status Key

Concepts · [Evidence status](appendix-i.md#term-evidence-status)

The following labels identify contributions in the result register and in the records of later chapters. In the running text, definitions and proved results carry the words Definition and Result, in bold and numbered by section. A record can use several labels when it states what each applies to.

| Label | Contribution              | What must remain available                                                 |
|-------|---------------------------|----------------------------------------------------------------------------|
| DEF   | Definition                | The introduced meaning, declarations, and domain                           |
| ASM   | Assumption                | The premise and the inquiry in which it is retained                        |
| RES   | Proved conditional result | The statement, hypotheses, and argument establishing it                    |
| CHK   | Finite check              | The checked class, coverage, procedure, and arithmetic used                |
| APP   | Approximation             | The approximated quantity, regime, and error statement or asymptotic order |
| INT   | Interpretation            | The proposed correspondence between a representation and its subject       |
| OBS   | Observation record        | The object, procedure, conditions, and recorded outcome                    |
| EMP   | Empirical claim           | The claim about its intended subject and the evidence bearing on it        |
| CONJ  | Open conjecture           | A definite proposed claim whose establishment remains open                 |
| COM   | Adopted commitment        | The value or practical commitment adopted and the reasons offered for it   |

RES records an established consequence under its hypotheses. CHK describes an examination whose reach must be specified: exhaustive or sampled, exact or numerical. A complete correct examination can establish a finite claim and receive both labels. An approximation with a proved error bound can receive APP and RES.

An interpretation may be explicit while its adequacy remains untested. An observation record can support an empirical claim without establishing every explanation proposed for it. The constructed examples in this chapter supply mathematical cases; they report no external experiment.

A question is not yet a conjecture. “What happens near the boundary?” requests an inquiry. “Every admitted path has the same finite limit” proposes a claim that can be examined. Recording the latter as CONJ identifies an obligation; it supplies no evidence for the answer.

<a name="section-20-4"></a>

## 20.4 Coherence, Consequence, and Application

Three questions should remain distinguishable:

1.  Is there an admitted model satisfying the assumptions?
2.  What follows in every admitted model satisfying them?
3.  How well does the construction represent the intended subject for the present task?

For closed statements, let $\Gamma$ be the assumptions and $K$ the declared class of models. The consequence claim

$$
\Gamma\models_K\varphi
$$

says that every model in $K$ satisfying $\Gamma$ also satisfies $\varphi$. Open formulas additionally require their assignments to be retained. The language, interpretation rules, and model class belong to the claim’s scope.

Showing that a model satisfies $\Gamma$ establishes satisfiability within the surrounding mathematical framework. It does not establish that a particular physical, social, or linguistic subject realizes that model. Conversely, if no admitted model satisfies $\Gamma$, the formal consequence test is vacuous; it supplies no successful representation of the subject.

Application requires a correspondence: what represents what, how relevant quantities or relations are identified, and which conditions hold. Its adequacy depends on the task. A representation sufficient to predict a sign may discard information needed to predict a magnitude. Mathematical coherence is valuable, but adequacy requires these additional connections and their support.

<a name="section-20-5"></a>

## 20.5 A Conditional Result: Exact Coarse Dynamics

Concepts · [Fiber](appendix-i.md#term-fiber)

EX05 provides a result with conditions worth preserving. Let $X$ and $Y$ be nonempty sets, let $F:X\to X$ and $h:X\to Y$ be total maps, and suppose $h$ is surjective.

**[Definition 20.5.1](chapter-20.md#section-20-5).** The fiber over $y$ is the collection of fine states with $h(x)=y$.

**[Definition 20.5.2](chapter-20.md#section-20-5).** Define the fiber condition:

$$
h(x)=h(x')
\quad\Longrightarrow\quad
h(F(x))=h(F(x'))
\qquad(x,x'\in X).
$$

**[Result 20.5.3](chapter-20.md#section-20-5) (G08).** There is a unique total map $T:Y\to Y$ satisfying

$$
h\circ F=T\circ h
$$

if and only if the fiber condition holds.

For necessity, suppose $T$ exists. Equal values $h(x)=h(x')$ have equal images under $T$, so

$$
h(F(x))=T(h(x))=T(h(x'))=h(F(x')).
$$

For sufficiency, let $y\in Y$ and set

$$
T(y)=h(F(x))
\quad\text{for any }x\text{ with }h(x)=y.
$$

Surjectivity supplies a preimage. The fiber condition makes the value independent of the selected preimage. Thus $T$ is a total, well-defined map, and its definition gives the required equation. Any other map satisfying that equation must take the same value at every $y$, again by surjectivity. This proves uniqueness.

**[Result 20.5.4](chapter-20.md#section-20-5).** Induction then gives

$$
h(F^n(x))=T^n(h(x))
\qquad(n=0,1,2,\ldots).
$$

Every orbit of this exact coarse map lifts from every compatible fine initial state. Choosing different fine preimages can still give different fine orbits. Exact coarse updating does not reconstruct information that $h$ discarded.

For example, take $X=\mathbb{R}$, $Y=\{-1,0,1\}$, $h(x)=\operatorname{sign}(x)$, and $F_{a}(x)=-ax$ with $a>0$. Then $T(s)=-s$ is exact. Nonzero magnitudes decay when $0<a<1$, persist when $a=1$, and grow when $a>1$. The same exact sign rule serves all three cases. It is sufficient for sign evolution and insufficient, by itself, to distinguish those magnitude behaviors.

<a name="section-20-6"></a>

## 20.6 Finite Checks and Counterexamples

A finite examination has a definite boundary. Checking every case in a finite structure can prove a statement about that structure. Checking selected examples of an infinite family generally leaves other cases open. A general reduction can bridge the two, as [Chapter 16](chapter-16.md) showed for properties determined entirely by the fifteen nonempty occupied profiles of a predicate pair.

Consider a separate finite EX05 construction:

| Fine state $x$ | $h(x)$ | $F(x)$ | $h(F(x))$ |
|----------------|--------|--------|-----------|
| $a$            | 0      | $b$    | 1         |
| $b$            | 1      | $b$    | 1         |
| $c$            | 1      | $d$    | 2         |
| $d$            | 2      | $d$    | 2         |

Here $X=\{a,b,c,d\}$ and $Y=\{0,1,2\}$. The states $b$ and $c$ lie in the same fiber but have different coarse successors. The fiber condition fails, so [Result 20.5.3](chapter-20.md#section-20-5) excludes an exact deterministic $T$ for these $F$ and $h$.

An existential quotient can still admit an edge $y\to z$ whenever some fine state in the fiber over $y$ projects to $z$ after one update. It admits $0\to1$ through $a\to b$ and $1\to2$ through $c\to d$. Nevertheless, the path $0\to1\to2$ has no fine lift: $a$ is the only initial preimage of 0, and its trajectory begins $a,b,b$.

**[Result 20.6.1](chapter-20.md#section-20-6).** This is an exact finite counterexample to an unrestricted assertion that every path assembled from those quotient edges has a fine lift. Its verification can receive RES and CHK. It does not refute the exact-map result, because its aggregation fails that result’s fiber condition.

A counterexample must satisfy the hypotheses of the claim it challenges and fail its conclusion. The label “counterexample” cannot replace those checks. Equally, an unsuccessful or flawed attempted verification should be recorded as such, rather than being credited with the force of a sound completed argument.

<a name="section-20-7"></a>

## 20.7 Asymptotic Results, Approximations, and Open Extensions

EX18 distinguishes an established conditional limit from a proposed interpretation of endpoints. Let $\varepsilon>0$ be dimensionless and tend to zero. Suppose $a(\varepsilon)$ and $b(\varepsilon)$ are positive and

$$
a(\varepsilon)\sim A\varepsilon^\alpha,
\qquad
b(\varepsilon)\sim B\varepsilon^{-\beta},
\qquad
A,B,\alpha,\beta>0.
$$

The symbol $\sim$ means that the ratio of each side to its stated leading expression tends to one.

**[Result 20.7.1](chapter-20.md#section-20-7).** For a real exponent $r$,

$$
a(\varepsilon)^r b(\varepsilon)
\sim
A^rB\,\varepsilon^{r\alpha-\beta}.
$$

Indeed, dividing the two sides gives the product of the first asymptotic ratio raised to $r$ and the second ratio. Positivity makes the real power available; continuity at one makes that product tend to one. Consequently, the limit is positive and finite precisely when

$$
r=\frac{\beta}{\alpha},
\qquad
\lim_{\varepsilon\downarrow0}a(\varepsilon)^r b(\varepsilon)=A^rB.
$$

For larger $r$ the limit is zero; for smaller $r$ it diverges to positive infinity. These are conditional mathematical results, not conclusions inferred merely from seeing one factor shrink and another grow.

An approximation needs its own precision. Write

$$
a=A\varepsilon^\alpha(1+u),
\qquad
b=B\varepsilon^{-\alpha}(1+v).
$$

**[Result 20.7.2](chapter-20.md#section-20-7).** If $|u|,|v|\leq\delta<1$ throughout a stated regime, then

$$
\left|\frac{ab}{AB}-1\right|
=|u+v+uv|
\le 2\delta+\delta^2.
$$

The inequality is a proved error bound. Using $ab\approx AB$ is an approximation whose quality depends on $\delta$. A statement that $u$ and $v$ tend to zero establishes a limit, but supplies no numerical tolerance at a chosen $\varepsilon$ without further bounds.

The amplitudes remain in the answer. Changing $A$ or $B$ changes the finite constant. Dividing by $A^rB$ normalizes the limit to one; that normalization does not establish that the original constant is universal. Invariance needs a specified family of transformations or parameter changes. Dynamic stability needs a stated evolution and perturbation question.

**[Result 20.7.3](chapter-20.md#section-20-7).** A literal algebra containing an infinite element raises a further question. In an ordinary ring, distributivity and additive cancellation imply

$$
0\Omega=(0+0)\Omega=0\Omega+0\Omega,
\qquad\text{hence}\qquad 0\Omega=0.
$$

A literal extension seeking a different value must specify its operations and which laws it retains or changes. The endpoint limits above neither construct that extension nor settle every possible alternative. They establish their own rate-dependent results. The broader program remains open with a distinct coherence obligation.

<a name="section-20-8"></a>

## 20.8 A Result-Register Entry That Preserves Its Conditions

A compressed record should retain enough information to recover exactly what was established. The following entry illustrates the convention.

| Field                | Entry R20.01                                                                                                                                        |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| Result               | A unique total $T:Y\to Y$ with $h\circ F=T\circ h$ exists if and only if $h\circ F$ is constant on every fiber of $h$.                              |
| Conditions           | $X$ and $Y$ are nonempty sets; $F:X\to X$ and $h:X\to Y$ are total; $h$ is surjective.                                                              |
| Status               | RES. The four-state failure case is separately verified by CHK.                                                                                     |
| Support              | [Result 20.5.3](chapter-20.md#section-20-5) and its necessity, construction, and uniqueness arguments in §20.5.                                     |
| Consequence          | For every $x$ and every nonnegative integer $n$, $h(F^{n}(x))=T^{n}(h(x))$; every exact coarse orbit lifts from every compatible initial preimage.  |
| Boundary witness     | §20.6 supplies an aggregation failing the fiber condition and a quotient path without a lift.                                                       |
| Application question | Do the intended system’s states, update, and aggregation satisfy the declared assumptions? No external implementation is established by this entry. |

Surjectivity matters to the compressed claim. If $h$ omits a point of $Y$, the equation does not constrain $T$ there, so uniqueness on all of $Y$ can fail. Totality matters to updating every admitted state. The fiber condition matters to existence. Removing these conditions changes the result.

A companion entry R20.02 can record [Result 20.7.1](chapter-20.md#section-20-7) as RES, retain positivity and the two asymptotic assumptions, give $A^rB$ as the finite limit at $r=\beta/\alpha$, and point to §20.7. Its error-bound subentry receives RES and APP with the $\delta$ condition attached. Neither entry receives EMP merely because its variables can be given physical names.

A supporting locator should lead to the actual proof, checked table, observation record, or source passage. A chapter title or an unexplained status badge is insufficient when it leaves the reader unable to inspect the support.

<a name="section-20-9"></a>

## 20.9 Locating Disagreement and Revision

The record makes disagreement more precise. A reader can accept the coarse-map theorem while questioning whether a chosen aggregation satisfies its hypotheses. Another can accept the asymptotic calculation while challenging the proposed leading laws for an external subject. These disagreements concern different obligations.

A failed assumption in an application does not refute the theorem conditional on that assumption. A corrected calculation can refute a claimed derivation. A counterexample meeting every hypothesis requires a revision of the result or its proof. A changed definition requires a new comparison before old conclusions are transferred. Revision should identify which component changed and preserve the earlier claim’s actual scope.

Adopted commitments also retain their role. Care, agency, or a chosen standard of fairness can guide an inquiry and its uses. An algebraic symmetry does not by itself establish that practical commitment; reasons for adopting it belong in their own record.

Part II has supplied a language for stating relations, conditions, domains, and support. Part III uses that language to examine transformations. Its first task is to specify what a “reversal” does: changing a direction, exchanging relational roles, or undoing a map each calls for its own operation and conditions.
