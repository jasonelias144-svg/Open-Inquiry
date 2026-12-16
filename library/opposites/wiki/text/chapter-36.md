[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 253](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=253) · [Previous](chapter-35.md) · [Next](chapter-37.md)

# CHAPTER 36 Parts, Wholes, and Participation

A whole account must identify what is being assembled, how its parts are related, and which properties are being explained. An inventory supplies some of that information. Connections, admissible states, functional roles, and boundary conditions can supply more.

The relations need separate definitions. Membership in an inventory, being a structural part, and participating in an activity answer different questions. Their distinctions become useful when the same installed component can remain a part while its role, activity, or contribution changes.

<a name="section-36-1"></a>

## 36.1 Membership and a Declared Part Relation

**[Definition 36.1.1](chapter-36.md#section-36-1).** Let $O$ be a carrier of objects. Choose a part relation $\preceq$ on $O$ satisfying

$$
x\preceq x,\qquad
(x\preceq y\land y\preceq x)\Rightarrow x=y,\qquad
(x\preceq y\land y\preceq z)\Rightarrow x\preceq z.
$$

These are reflexivity, antisymmetry, and transitivity.

**[Definition 36.1.2](chapter-36.md#section-36-1).** Proper part, written $x\prec y$, means $x\preceq y$ and $x\ne y$. It is irreflexive. For transitivity, $x\prec y\prec z$ implies $x\preceq z$; equality $x=z$ would force $x=y$ by antisymmetry, contradicting properness.

These are chosen laws for this account. They do not assert that every possible collection has a corresponding assembled object, or that an object’s connections can be recovered from its parts alone.

If $I(w)$ is an inventory of primitive components, $x\in I(w)$ records inclusion in that inventory. The set $I(w)$ and the object $w$ have different roles in the description. A model can represent objects and their organization using sets; set notation itself does not discard organization. The question is which relations the representation retains.

<a name="section-36-2"></a>

## 36.2 One Hierarchy, Several Records

Take $O=\{a,b,c,m,w\}$. The primitive components are $a,b,c$. The module $m$ contains $a$ and $b$; the assembly $w$ contains $m$ and $c$.

The diagram draws arrows from each containing object to its immediate components:

<img src="../images/inline-diagram-36-2.svg" alt="Immediate component structure. Assembly w points to module m and component c. Module m points to components a and b. Arrows show immediate components, not all indirect descendants.">

<details>
<summary>
Diagram source
</summary>

``` text
flowchart TD
    w["Assembly w"] --> m["Module m"]
    w --> c["Component c"]
    m --> a["Component a"]
    m --> b["Component b"]
```

</details>

Generate $\preceq$ from $a\preceq m$, $b\preceq m$, $m\preceq w$, and $c\preceq w$ by adding identities and transitive consequences. The resulting order has eleven pairs: five identities and six proper-part pairs. In particular, $a\preceq w$ and $b\preceq w$.

Choose $I(m)=\{a,b\}$ and $I(w)=\{a,b,c\}$. Then $m\prec w$ but $m\notin I(w)$, because $I(w)$ lists primitive components. The proper parts of $w$ are $\{a,b,c,m\}$. Primitive inventory and hierarchical composition retain different information.

This hierarchy still leaves the internal connections unspecified. The same parts and nesting can support different rules for transfer among them.

<a name="section-36-3"></a>

## 36.3 Organization and a Calculable Capacity

Use an ideal flow model with declared capacities

$$
\operatorname{cap}(a)=2,\qquad
\operatorname{cap}(b)=5,\qquad
\operatorname{cap}(c)=3.
$$

All flows are nonnegative real numbers, and connections impose no additional loss. Let $u,v,t$ be flows through $a,b,c$. First connect $a$ and $b$ as parallel branches whose combined output passes through $c$:

$$
K_{\parallel}
=\{(u,v,t):0\le u\le2,\ 0\le v\le5,\ 0\le t\le3,\ t=u+v\}.
$$

The whole’s output is $Q(u,v,t)=t$. For general nonnegative capacities $\alpha,\beta,\gamma$, this arrangement has

$$
Q_{\max}=\min(\alpha+\beta,\gamma).
$$

Every feasible $t$ is bounded by both $\alpha+\beta$ and $\gamma$. To attain $M=\min(\alpha+\beta,\gamma)$, choose $u=\min(\alpha,M)$, $v=M-u$, and $t=M$. Then $v\geq0$; if $v$ is positive, $v=M-\alpha\leq \beta$. The state therefore attains the bound.

Here the module considered alone can deliver seven, while the complete assembly can deliver three.

Now connect $a$ and $b$ in series, followed by $c$. Retain the same part hierarchy and primitive capacities, but require

$$
K_{\mathrm{series}}
=\{(u,v,t):0\le u\le2,\ 0\le v\le5,\ 0\le t\le3,\ u=v=t\}.
$$

Its maximum throughput is $\min(2,5,3)=2$, attained at $(2,2,2)$.

| Connections within $m$ | Capacity of $m$ alone | Capacity of $w$ |
|------------------------|-----------------------|-----------------|
| Parallel branches      | 7                     | 3               |
| Series path            | 2                     | 2               |

The inventory and part order do not determine these capacities without the connection rules. Comparing the two records also does not establish that an available action can physically rewire one into the other.

<a name="section-36-4"></a>

## 36.4 Installed, Assigned, and Active

Functional participation requires a further relation. Use component carrier $C=\{a,b,c\}$, assembly carrier $H=\{m,w\}$, and role carrier $R=\{\mathrm{branch},\mathrm{outlet},\mathrm{upstream},\mathrm{downstream}\}$. In the parallel record, assign the relation $A\subseteq C\times H\times R$ by

$$
A=\{(a,m,\mathrm{branch}),\ (b,m,\mathrm{branch}),\ (c,w,\mathrm{outlet})\}.
$$

For a feasible state $x=(u,v,t)$, define $f_{x}(a)=u$, $f_{x}(b)=v$, and $f_{x}(c)=t$. Let positive current participation mean

$$
\Pi_x(d,h,r)
\Longleftrightarrow
(d,h,r)\in A\ \land\ f_x(d)>0.
$$

At $(0,3,3)$, $a$ remains installed, remains a proper part of $m$ and $w$, and retains its assigned branch role. Its positive current participation is false. At $(2,1,3)$, that participation is true. Both states attain whole throughput three.

The definition deliberately concerns positive transfer. An inquiry into reserve availability, structural support, or readiness would need another participation predicate. Being inactive under one definition does not erase every other relationship.

A role can also change with the connection record. In the series arrangement, replace their branch assignments with $(a,m,\text{upstream})$ and $(b,m,\text{downstream})$. Their declared capacity attributes remain two and five. Those attributes are held fixed for this comparison; that modeling choice is not a claim that capacities are independent of every possible environment or operating condition.

<a name="section-36-5"></a>

## 36.5 Composition and Continuing Support

A compositional account asks what objects constitute the selected assembly and how they are connected. A participatory account asks how they take part in a specified activity and what sustains its performance. The same assembly supports both accounts.

To make an external dependence explicit, retain the parallel arrangement and declare an incoming supply limit $\sigma\geq0$ on total flow. Add $t\leq \sigma$. The maximum becomes

$$
Q_{\max}=\min(\alpha+\beta,\gamma,\sigma).
$$

This follows from the previous construction with outlet bound $\min(\gamma,\sigma)$. At $\sigma=0$, all throughputs are zero. At $\sigma=2$, the maximum is two; at $\sigma\geq3$, the original maximum three is available.

The supply limit is a boundary parameter in this model, rather than another installed component. Loss of supply stops the specified transfer activity while leaving the recorded part hierarchy intact. Moving the supply source inside the selected whole would require an enlarged object and connection record.

Composition and sustained activity therefore need not define mutually exclusive kinds of whole. They can be complementary questions about one arrangement. A functional description must identify the performance being studied; it need not presume that every participating object has an intention or a consciously chosen purpose.

<a name="section-36-6"></a>

## 36.6 Dependence in Both Directions

Component capacities constrain the output. The complete arrangement also restricts which component contributions are jointly admissible.

In the original parallel model, a feasible fixed $v$ gives

$$
u\le\min(2,3-v).
$$

At full throughput, the complete family of allocations is

$$
\{(u,3-u,3):0\le u\le2\}.
$$

Thus a capacity of two does not guarantee that two units remain available alongside every use of $b$. At $(1,2,3)$, increasing $u$ by $\varepsilon$ with $0<\varepsilon\leq1$ requires decreasing $v$ by $\varepsilon$ if throughput is to remain three.

This is a compatibility condition. It specifies neither a causal adjustment mechanism nor an authority by which one component changes another. A controller, negotiation rule, or transition law would supply additional information.

The expression “the whole constrains the parts” can refer precisely to these joint admissibility conditions. It need not introduce a separate agent acting on the components.

<a name="section-36-7"></a>

## 36.7 Unequal Effects of Named Components

Retain the parallel connections and compare records in which one capacity is set to zero:

| Capacity record $(a,b,c)$ | Maximum whole throughput |
|---------------------------|--------------------------|
| $(2,5,3)$                 | 3                        |
| $(0,5,3)$                 | 3                        |
| $(2,0,3)$                 | 2                        |
| $(2,5,0)$                 | 0                        |

The effects differ because the components occupy different positions and have different capacities. Disabling $a$ leaves enough branch capacity in $b$ to fill the outlet. Disabling $c$ removes every positive outlet flow.

These are capacity changes on retained objects. Removing an object would also require revising the inventory and connection record. The unchanged maximum after disabling $a$ concerns one criterion under the retained conditions. It does not establish that $a$ has no relevance to reserve, maintenance, cost, or a future requirement.

Equal role names also need not imply interchangeability. Swapping $u$ and $v$ in the feasible state $(0,3,3)$ gives $(3,0,3)$, which violates the bound of two on $a$. That coordinate exchange, with attributes held fixed, is not a symmetry of the admissible field. A simultaneous renaming that also transports the attributes is a different comparison.

<a name="section-36-8"></a>

## 36.8 Aggregates and Particularity

The aggregate map $h(u,v,t)=t$ sends both $(0,3,3)$ and $(2,1,3)$ to three. It retains output while losing the allocation between branches.

Consequently, positive participation by $a$ cannot be recovered from $h$ alone: the same retained value would have to yield both false and true. This is Chapter 29’s fiber criterion applied to a particular participation question.

The loss belongs to this chosen map. A complete assembly record can retain the component identities, their relations, and their individual states alongside aggregate output. Describing a whole does not require discarding those details.

Likewise, a collective property needs an explanation suited to the property. The isolated parallel module has capacity seven, a number different from either primitive capacity. The complete assembly has capacity three, numerically equal to $c$’s capacity. In both cases the result follows from the capacities and connection equations. Numerical novelty alone neither supplies nor replaces that explanation.

The later discussion of emergence will examine these explanatory questions more closely. Here the relevant achievement is already concrete: changing organization changes the feasible field and its calculated performance.

<a name="section-36-9"></a>

## 36.9 Participation Across a Declared Boundary

EX02’s participant set $\{\text{Mira},\text{Sol}\}$ can support both sends-to and trusts links. The inventory of participants alone does not identify which typed relations hold.

For a specified exchange event $e$, sender and receiver roles can be recorded as $(\text{Mira},\text{sender},e)$ and $(\text{Sol},\text{receiver},e)$. These are participations in an activity. They do not assert that either person is a structural part of the other under the assembly’s part relation.

An exchange description may include a channel among its conditions even when that channel lies outside a selected participant boundary. Enlarging the record to include the channel changes what is explicitly represented. It does not follow that the original participants were causally independent of it.

The boundary identifies what is included in a chosen account. Whether that account is sufficient for a prediction or explanation depends on the retained relations and external conditions. Different boundaries can serve different questions without every one being adequate for every task.

<a name="section-36-10"></a>

## 36.10 Joint Benefit Is Another Declared Comparison

Participation in one activity also leaves room for different individual incentives. In EX20, two participants choose $C$ or $D$. Stipulate the following payoffs in participant order:

| Choices | Payoffs | Sum of payoffs |
|---------|---------|----------------|
| $CC$    | $(3,3)$ | 6              |
| $CD$    | $(0,5)$ | 5              |
| $DC$    | $(5,0)$ | 5              |
| $DD$    | $(1,1)$ | 2              |

At either fixed choice of the other participant, choosing $D$ gives the larger individual payoff: five rather than three, or one rather than zero. Yet both participants receive more at $CC$ than at $DD$.

The joint record exposes the discrepancy between these individual comparisons and the sum criterion. It also preserves the distribution: $CD$ and $DC$ have equal sums but reverse who receives zero and who receives five.

Calling an outcome better for the whole therefore requires the selected comparison. Here $CC$ both maximizes the stated sum and gives each participant more than $DD$. These are separate facts established by the table.

The numbers are stipulated rather than measured. They do not establish a moral obligation or exhaust the participants’ interests. Ethical conclusions require the relevant values, interests, and further conditions.

<a name="section-36-11"></a>

## 36.11 From Organization to Resource Constraints

A part-and-whole claim becomes assessable when its records identify the objects, the part relation, the connections, the permitted states, and the property being explained. Participation adds a specified activity, role, and condition of performance. Boundary dependence adds the relevant external constraints.

This keeps both directions of inquiry available: what the parts and their connections make possible, and what membership in the selected arrangement requires of each contribution. Aggregate results can then be compared while their underlying allocations remain visible.

The shared outlet shows that nominal component capacities and jointly available contributions can differ. A changed budget, bottleneck, boundary, or connection defines a further comparison of the available configurations.
