[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 266](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=266) · [Previous](chapter-37.md) · [Next](chapter-39.md)

# CHAPTER 38 Scales, Hierarchies, and Emergence

A collective description can answer a question exactly while omitting distinctions needed for another. Its adequacy depends on the selected property, observation, or prediction. Neither a larger subject nor a shorter description supplies that adequacy by itself.

This chapter separates changes of extent, resolution, and organizational level. It then uses joint parity and coarse dynamics to identify what a collective explanation establishes, what it assumes, and which questions remain open.

<a name="section-38-1"></a>

## 38.1 Three Questions Behind Scale

Three aspects of a description should be recorded separately:

| Aspect                 | Question                                                                         |
|------------------------|----------------------------------------------------------------------------------|
| Spatial scale          | What lengths, spatial extent, or range of spatial variation are under study?     |
| Descriptive resolution | Which represented states can the report distinguish?                             |
| Organizational level   | Which components, modules, activities, or complete arrangements are its subject? |

These distinctions do not establish that the aspects vary independently in every model. A specified geometry, measurement process, and hierarchy can connect them.

Writing one centimeter as ten millimeters changes units. By itself, it changes neither the object’s extent nor which states the description distinguishes. Changing an observation window, discarding spatial variation, and examining a different assembly are further operations that need their own descriptions.

A component can also be examined through its material attributes, its assigned role, or its relation to a complete activity. Moving between those questions need not enlarge the region being observed. The record should state what changed rather than relying on the word scale to identify it.

<a name="section-38-2"></a>

## 38.2 Resolution Requires a Comparison Map

Let $h:X\to Y$ and $\ell:X\to Z$ be observations onto their declared image carriers. Say that $h$ retains at least the distinctions of $\ell$ when there is a map $k:Y\to Z$ with

$$
\ell=k\circ h.
$$

The $\ell$-report can then be calculated from the $h$-report. Equivalently, $\ell$ must be constant on every fiber of $h$. This is Chapter 29’s recovery criterion applied to a comparison of resolutions.

Counting labels alone is insufficient. On $X=\{a,b,c,d\}$, consider:

| Fine state | $p$-report | $q$-report |
|------------|------------|------------|
| $a$        | 0          | $A$        |
| $b$        | 0          | $B$        |
| $c$        | 1          | $A$        |
| $d$        | 1          | $C$        |

The $q$-report has three labels and the $p$-report two. Yet $p$ cannot be recovered from $q$: $a$ and $c$ share $q$-label $A$ and have different $p$-labels. Conversely, $q$ cannot be recovered from $p$ because $a$ and $b$ share $p$-label zero and have different $q$-labels.

The descriptions are incomparable under this recovery relation. A claim that one is finer must identify the common subject and which distinctions refine which. Greater label count does not supply the missing correspondence.

<a name="section-38-3"></a>

## 38.3 Hierarchy and Derived Records

An organizational hierarchy identifies relations among selected parts, modules, and wholes. A family of aggregate maps identifies relations among selected descriptions. Their connection must be supplied rather than assumed.

For a finite scheduling model, let $x=(u,v)$ record two participants’ assignments. Each coordinate belongs to $\{0,1,2\}$: zero means unassigned, and one or two names a slot. Each slot has capacity one.

Define the occupancy record and assigned count by

$$
n_j(x)=\mathbf1_{u=j}+\mathbf1_{v=j},
\qquad
S(x)=n_1(x)+n_2(x).
$$

Here an indicator is one when its condition holds and zero otherwise. Admit only plans with $n_{1}\leq1$ and $n_{2}\leq1$. There are seven such plans.

The occupancy pair determines $S$. The converse fails: $(1,0)$ and $(2,0)$ both have $S=1$ but different occupancies. Occupancies also omit participant identity: $(1,2)$ and $(2,1)$ both give $(n_{1},n_{2})=(1,1)$.

These records can be associated with participant, resource, and schedule questions. Their labels are linked by definitions. One cannot change an occupancy or total independently of the assignments while retaining those definitions.

<a name="section-38-4"></a>

## 38.4 Parity as a Joint Property

For EX02, use $B=\{0,1\}$ and define on the full carrier $B^{3}$ the observable

$$
p(x_1,x_2,x_3)=x_1\oplus x_2\oplus x_3.
$$

The even-parity relation $P=p^{-1}(\{0\})$ is $\{000,011,101,110\}$; its odd complement $O=p^{-1}(\{1\})$ contains the other four assignments.

As [Chapter 34](chapter-34.md) proved, $P$ and $O$ have the same full pairwise relation projections $B^{2}$. Those projected tables therefore cannot distinguish the complementary joint conditions. The full ordered triple determines parity directly.

On that full carrier there is also a state-level limitation: observing only the first two coordinates cannot determine parity, since 000 and 001 share that observation and have different parity values. The same argument works for any chosen two positions by changing the unobserved bit.

This is a precise joint-property claim. It concerns a three-place observable and specified reductions of its inputs or feasible relation. It does not say that pairs lack their own parity functions, or that retaining all actual coordinate pairs of one identified triple would fail to recover its coordinates.

The joint condition is computable from the complete bits. Its loss under a selected projection and its derivation from retained data are different results.

<a name="section-38-5"></a>

## 38.5 What a Collective Derivation Establishes

An emergence claim can pose an explanatory task: identify a collective property and show how the stated components, relations, constraints, and observations account for it.

The parity calculation meets that task in a bounded way. It defines the joint property and proves that the chosen pairwise relation tables omit its distinction. Chapter 36’s flow calculation meets another: its connection equations and capacities determine the maximum throughput of an assembly.

Neither result is supplied by assigning the label emergent. Each depends on the actual definitions and argument. Nor must a collective property be numerically different from every component attribute: the whole’s throughput capacity can equal its outlet’s capacity while still requiring an account of the connections.

The explanation’s scope follows its premises. The flow model stipulates capacities and connections. Its capacity derivation does not also explain how those connections arose. Another model might address their formation, just as a broader model might derive attributes that this one takes as given.

Likewise, a structural derivation does not settle a comparison of interests or values. These are limits of the particular arguments, rather than universal prohibitions on further explanation.

<a name="section-38-6"></a>

## 38.6 When a Coarse State Has an Exact Update

Let $F:X\to X$ be a total fine update on a nonempty carrier $X$, and $h:X\to Y$ a surjective observation. An exact deterministic coarse update is a total $T:Y\to Y$ satisfying

$$
h\circ F=T\circ h.
$$

Such a $T$ exists precisely when

$$
h(x)=h(x')
\quad\Rightarrow\quad
h(F(x))=h(F(x')).
$$

Necessity follows because the same present coarse label has one image under $T$. For sufficiency, choose any representative $x$ of $y$ and define $T(y)=h(F(x))$. Surjectivity supplies a representative; the condition makes its choice irrelevant. It also makes $T$ unique.

Induction then gives

$$
h(F^n(x))=T^n(h(x)),
\qquad n=0,1,2,\ldots.
$$

Every compatible fine initial state generates a lift of the entire deterministic coarse trajectory. Exact coarse evolution therefore preserves more than independently witnessed transitions: it preserves one consistent projected history.

This closure concerns the chosen $h$ and $F$. It does not reconstruct the fine state or preserve every observable defined on it.

<a name="section-38-7"></a>

## 38.7 Exact Prediction Can Hide Motion

Take $X=\{a,b,c\}$, with $F(a)=b$, $F(b)=a$, and $F(c)=c$. Observe $h(a)=h(b)=u$ and $h(c)=v$. The exact coarse update fixes both labels.

The coarse state $u$ is fixed while its fine states alternate. Fine period two becomes coarse period one. Whether the fine state is $a$ cannot be recovered from $u$, even though every future coarse label is determined exactly.

EX05 gives another distinction. On the real line, let

$$
F_c(e)=-ce,\qquad c>0,
\qquad h(e)=\operatorname{sign}(e).
$$

The coarse update $T(s)=-s$ works for every positive $c$. For nonzero initial $e_{0}$, its labels alternate, while

$$
|F_c^n(e_0)|=c^n|e_0|.
$$

Fine magnitude decays for $c<1$, persists for $c=1$, and grows for $c>1$. The same coarse rule and nonzero initial label therefore do not determine those different fine behaviors. Zero remains fixed.

The observation definition matters. Replace exact sign by a report that labels $|e|\leq1$ as zero and otherwise reports the sign. Under $F_{1/2}$, inputs 3/2 and 3 both have positive labels, but their successors −3/4 and −3/2 have labels zero and negative. This revised observation fails deterministic closure.

A threshold or noise model must therefore be included in the description whose adequacy is being tested. Exactness of an ideal sign report does not establish exactness of another measurement rule.

<a name="section-38-8"></a>

## 38.8 One-Step Possibilities Can Form a False Path

For the separate four-state EX05 control, define:

| Fine state $x$ | $F(x)$ | $h(x)$ |
|----------------|--------|--------|
| $a$            | $b$    | 0      |
| $b$            | $b$    | 1      |
| $c$            | $d$    | 1      |
| $d$            | $d$    | 2      |

The fiber $\{b,c\}$ has two different next labels, so no exact deterministic update exists on these three coarse labels.

One can still record the possible one-step successors:

$$
\Gamma(y)=\{h(F(x)):h(x)=y\}.
$$

Here $\Gamma(0)=\{1\}$, $\Gamma(1)=\{1,2\}$, and $\Gamma(2)=\{2\}$. Each reported edge has a valid fine witness.

Nevertheless, the graph path $0\to1\to2$ has no fine lift. Its only initial fine state is $a$. The fine orbit reaches $b$ and stays there, so its reports are zero followed by repeated ones. The second edge $1\to2$ instead uses $c\to d$. Joining the edges silently replaces $b$ by $c$ inside their shared coarse fiber.

The failure belongs to this inexact observation. An exact commuting coarse update, under the conditions of [Section 38.6](chapter-38.md#section-38-6), has the lifting property already proved there.

<a name="section-38-9"></a>

## 38.9 Retaining a Compatible History

**[Definition 38.9.1](chapter-38.md#section-38-9).** For a proposed finite report sequence $y_{0},\ldots,y_{n}$, retain the fine possibilities compatible with its entire prefix:

$$
I_0=h^{-1}(\{y_0\}),
\qquad
I_{t+1}=F[I_t]\cap h^{-1}(\{y_{t+1}\}).
$$

**[Result 38.9.2](chapter-38.md#section-38-9).** At each step, update the retained fine states and keep only those matching the next report. Induction shows that $I_t$ contains exactly the fine states reachable after that reported prefix. Thus $I_n$ is nonempty exactly when some compatible initial fine state realizes the whole finite sequence.

For $0,1,2$ in the four-state example, the retained sets are $\{a\}$, then $\{b\}$, then the empty set. The final report is ruled out despite both coarse edges being individually possible.

This record retains historical information omitted by the current label alone. It does not create a deterministic next label whenever unresolved alternatives remain. Refining a conflicting fiber or retaining additional memory defines a richer description whose own prediction claims must be checked.

The original fine update need not have changed. A richer account of what its history permits is a change of description.

<a name="section-38-10"></a>

## 38.10 Adequacy Depends on the Question

The scheduling count $S$ is sufficient for asking how many participants are assigned. It is insufficient for asking which slot a named participant receives.

It can also omit action availability. Plans $(1,0)$ and $(2,0)$ both have $S=1$. Assigning the second participant to slot one violates capacity in the first plan and respects it in the second. A count adequate for an output question is therefore inadequate for this action-domain question.

A structural hierarchy does not supply an actor’s authority either. Authority to change assignments would require an additional relation between actors and actions, alongside the state-dependent capacity tests.

Likewise, exact prediction of a selected coarse trajectory supplies no general proof that every fine intervention has a corresponding coarse control, or conversely. Intervention and action claims require their own maps and admission conditions.

Adequacy belongs to a stated task and correspondence. More detail can retain a needed distinction; a smaller exact model can answer its selected question without carrying every detail. The relevant test is what the proposed description establishes.

<a name="section-38-11"></a>

## 38.11 Changed Description and Changed Organization

The finite examples distinguish a joint property, a reduction that loses it, an exact coarse evolution, and an inexact succession of coarse possibilities. These are different relationships between a model and its descriptions.

Their derivations introduce no additional physical substance. Applying them to a physical system would require an interpretation of the states, relations, observations, and evidence. A change in the number of reported labels alone settles no general question about physical constitution.

Changing the description of an arrangement differs from changing its relations or possibilities. Changes to nodes, connections, constraints, boundaries, and controls can change the feasible configuration family itself. [Chapter 39](chapter-39.md) examines these comparisons.
