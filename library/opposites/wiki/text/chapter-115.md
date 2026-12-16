[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 871](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=871) · [Previous](chapter-114.md) · [Next](chapter-116.md)

# CHAPTER 115 Typed Interactions and Constructed Wholes

A combination begins with things that can enter it and a rule that determines what comes out. The contributors may be numbers, records, signals, requests, or states. Their numerical appearance alone does not settle their roles or make every proposed operation meaningful.

Declaring input and output kinds makes part of that structure explicit. It tells us what an operation accepts and what another operation can receive from it. The declaration also creates questions: which inputs are actually admitted, which distinctions survive, and what property of the result has been established?

[Chapter 111](chapter-111.md) compared constants, sums, and ordered pairs. [Chapter 112](chapter-112.md) examined admission and boundary rules. This chapter uses those results to construct a typed interaction, derive its properties, and follow its output into another step.

<a name="section-115-1"></a>

## 115.1 Declare the Inputs, Output, and Admitted Combinations

Let $X$ and $Y$ be input sorts and $Z$ an output sort. A deterministic interaction can be represented by

$$
F:D\to Z,\qquad D\subseteq X\times Y.
$$

Here a sort identifies a declared kind of value and its carrier. The domain $D$ states which combinations of those values are admitted. The rule $F$ assigns one output to each admitted pair.

Writing $F:X\times Y\to Z$ asserts admission of every pair of the stated sorts. If some combinations fail a compatibility condition, use the restricted $D$ instead. A correct broad type does not by itself guarantee admission.

This chapter uses deterministic maps. A construction allowing several possible outcomes would need a relation or another specified outcome rule. The chosen representation belongs to the account of the interaction.

<a name="section-115-2"></a>

## 115.2 Distinguish a Numerical Reading from Its Role

Two sorts can use the same numerical readings while remaining different kinds of input. Define Stock to contain records stock(s), and Request to contain records request(r), where $s$ and $r$ are nonnegative integers.

The records stock(3) and request(3) have equal numerical readings. Their roles differ. One states an available amount; the other states an amount sought. Treat the tagged records as distinct objects.

The tags do not establish that any goods exist or that a request has been fulfilled. They specify how the numbers enter this constructed model.

Units and roles both matter. Two amounts can share a unit while occupying different roles. Conversely, two positive real readings can represent a length and a duration, for which ordinary addition has no common quantity interpretation in this account. Chapter 18’s distinction between quantities and readings remains active.

<a name="section-115-3"></a>

## 115.3 Compare the Basic Controls with Their Signatures Attached

For a separate numerical example, admit all real pairs $(a,b)$ and compare:

| Construction | Signature                           | Rule           | What its output records            |
|--------------|-------------------------------------|----------------|------------------------------------|
| Constant     | $C:\mathbb{R}^{2}\to\{z_{0}\}$      | $C(a,b)=z_{0}$ | One report for every admitted pair |
| Sum          | $S:\mathbb{R}^{2}\to\mathbb{R}$     | $S(a,b)=a+b$   | The numerical total                |
| Ordered pair | $P:\mathbb{R}^{2}\to\mathbb{R}^{2}$ | $P(a,b)=(a,b)$ | Both values in assigned positions  |

The constant has a declared output sort while ignoring every input distinction. The sum varies with each argument, but $(1,4)$ and $(2,3)$ both give 5. The pair has coordinate readouts that recover $a$ and $b$.

These controls extend Chapter 111’s finite comparison to real inputs. Their signatures help state the constructions; their rules establish the differences between them. Merely writing two inputs and a new output symbol does not establish joint dependence or recovery of the contributors.

<a name="section-115-4"></a>

## 115.4 Check What a New Output Type Adds

Consider a tagged sum $H(a,b)=\mathrm{whole}(a+b)$, with output sort consisting of records $\mathrm{whole}(s)$ for real $s$. A readout $U$ removes the tag:

$$
U(\operatorname{whole}(s))=s,
\qquad U(H(a,b))=a+b.
$$

The tagged output can be useful. It can prevent an intermediate total from being confused with an input amount or route the record to an appropriate next step.

It retains exactly the distinctions retained by the sum. The pairs $(1,4)$ and $(2,3)$ still produce the same output, now whole(5). The tag and its inverse readout recode the total.

A different output kind can therefore organize a process without adding information about its contributors. Further claims about a new capability or a physical formation require their own demonstration.

<a name="section-115-5"></a>

## 115.5 Distinguish a Joint Record from a Tagged Alternative

A product sort $X\times Y$ contains a value of $X$ together with a value of $Y$, in assigned positions. An ordered stock-and-request record supplies both amounts to a binary rule.

A tagged alternative, written $X\sqcup Y$, instead contains either a left-tagged $X$ value or a right-tagged $Y$ value. It identifies which alternative is present; one such value does not supply both contributors.

These constructions answer different questions. A handler for an incoming stock update or an incoming request can use the alternative sort. An allocation rule requiring current stock and a request needs both, perhaps by retrieving the missing value from an explicitly represented state.

Calling either record a whole does not settle what it contains. Its fields, alternatives, and available readouts do.

<a name="section-115-6"></a>

## 115.6 Construct an Allocation Outcome

Use the Stock and Request sorts from §115.2. Let Outcome contain records $\operatorname{out}(u,\ell,w)$ with three nonnegative integer fields: planned allocation, stock left unallocated, and request left unfilled.

For stock(s) and request(r), define

$$
u=\min(s,r),\qquad
\ell=s-u,\qquad w=r-u,
\qquad
F(\operatorname{stock}(s),\operatorname{request}(r))
=\operatorname{out}(u,\ell,w).
$$

This is a total map $\mathrm{Stock}\times\mathrm{Request}\to\mathrm{Outcome}$. Since $u$ does not exceed either input amount, all three output fields are nonnegative integers.

| Stock $s$ | Request $r$ | Planned allocation $u$ | Stock left $\ell$ | Request unfilled $w$ |
|-----------|-------------|------------------------|-------------------|----------------------|
| 5         | 3           | 3                      | 2                 | 0                    |
| 2         | 4           | 2                      | 0                 | 2                    |
| 0         | 4           | 0                      | 0                 | 4                    |
| 4         | 0           | 0                      | 4                 | 0                    |

Zero allocation is an admitted result of this rule. A different policy could reject some requests, but that would require another rule or domain declaration.

The present calculation produces proposed amounts. It does not itself move goods or establish that an allocation has been executed.

<!-- FIGURE_INSERT_BEGIN 86 -->

<a name="figure-86"></a>

### Figure 86. A typed output can retain inputs while changing their roles

<img src="../images/plate-86.svg" alt="Figure 86. A typed output can retain inputs while changing their roles. The full reading and scope follow this plate.">

Stock and request carry different tags even when they use the same numerical readings. An allocation rule reorganizes their amounts into an outcome with distinct fields, and an explicit readout supplies the next step. $$ \begin{gathered} F:\mathrm{Stock}\times\mathrm{Request}\to\mathrm{Outcome},\\ F(s,r)=(u,\ell,w),\qquad u=\min(s,r),\quad \ell=s-u,\quad w=r-u. \end{gathered} $$

**Reading the figure.** The full outcome reconstructs both input amounts, but the allocation field $u$ alone generally cannot. The readout $L$ deliberately retains only remaining stock for the next typed operation; no rule allows an entire Outcome record to serve automatically as Stock.

**Scope.** Chapter 115.6–115.9. These are planned allocations on tagged nonnegative integers. The equations do not establish that real goods moved or that an actual request was fulfilled.

\[Drawing: see [Figure 86](chapter-115.md#figure-86) in the PDF.\]

<!-- FIGURE_INSERT_END 86 -->

<a name="section-115-7"></a>

## 115.7 Derive the Output Constraints and Recovery Maps

The definition immediately gives the accounting identities

$$
u+\ell=s,\qquad u+w=r,
\qquad \min(\ell,w)=0.
$$

At least one remainder is zero because the smaller input has been fully allocated in the calculation. The broad Outcome sort also contains records such as $\operatorname{out}(1,1,1)$, but that record cannot be produced by $F$: both positive remainders would permit another unit to be allocated.

Let $Z_{0}$ be the subset of Outcome satisfying $\min(\ell,w)=0$. The exact image of $F$ is $Z_{0}$. To see sufficiency, start with any record in $Z_{0}$ and reconstruct

$$
s=u+\ell,\qquad r=u+w.
$$

Their minimum is $u+\min(\ell,w)=u$, so applying $F$ returns the original record. These reconstructed amounts also recover the original inputs whenever the record came from $F$.

Thus $F$ is a bijection between $\mathrm{Stock}\times\mathrm{Request}$ and $Z_{0}$. Three output fields do not supply three independent amounts: the image constraint matters. The record reorganizes two input amounts into task-relevant fields while retaining enough information to reconstruct them.

Both the conservation identities and the recovery result follow from the rule. They concern this mathematical accounting construction.

<a name="section-115-8"></a>

## 115.8 Compose Through an Explicit Readout

A later request needs the remaining stock as an input. Define

$$
L:\mathrm{Outcome}\to\mathrm{Stock},
\qquad
L(\operatorname{out}(u,\ell,w))=\operatorname{stock}(\ell).
$$

The well-typed two-request expression is then

$$
F\bigl(L(F(\operatorname{stock}(s),\operatorname{request}(r_1))),
\operatorname{request}(r_2)\bigr).
$$

The readout is part of the composition. Feeding the entire first Outcome directly into $F$’s Stock position would not match the declared input sort.

For initial stock 5 and successive requests 3 and 4:

| Step   | Incoming stock | Request | Planned allocation | Remaining stock | Unfilled request |
|--------|----------------|---------|--------------------|-----------------|------------------|
| First  | 5              | 3       | 3                  | 2               | 0                |
| Second | 2              | 4       | 2                  | 0               | 2                |

The total planned allocation is 5. Retaining the two outcomes also records which request received which amount. Retaining only the final stock would discard that distinction.

The projection $L$ intentionally keeps only the field needed for the next stock input. Other tasks may need the fields it omits, so they require access to the outcome record or another retained observation.

<a name="section-115-9"></a>

## 115.9 Check the Next Step’s Admission Condition

Matching an output sort to an input sort still leaves any narrower domain condition to check.

Suppose a following dispatch rule accepts Outcome records only when $u>0$. The allocation output for stock(0) and request(4) has the correct broad sort but lies outside that dispatch domain. A direct dispatch composition is unavailable at that input.

The construction can declare a branch that records no allocation, a partial dispatch rule, or an explicit failure alternative. Each choice gives a different complete process description.

An unfilled request is already an ordinary field in $F$’s output. Treating it as an error, a queue entry, or a new request requires an additional interpretation and rule. Type compatibility does not silently supply that policy.

<a name="section-115-10"></a>

## 115.10 State Which Comparisons and Laws Are Meaningful

Commutativity ordinarily compares an operation after exchanging its inputs. Here the Stock and Request sorts differ. To reverse their positions, first declare a map $G:\mathrm{Request}\times\mathrm{Stock}\to\mathrm{Outcome}$, for example by $G(\mathrm{request}(r),\mathrm{stock}(s))=F(\mathrm{stock}(s),\mathrm{request}(r))$.

That equality defines $G$ through $F$. It does not demonstrate that stock and request are interchangeable roles. Reassigning numerical amounts to those roles gives a different input configuration.

Associativity likewise needs compatible intermediate operations before two bracketings can be compared. $F$’s output is an Outcome, rather than either of its two input sorts. The readouts and following rules must be specified before a repeated expression is meaningful.

Processing order can matter even when a final total agrees. With stock 5, processing request 3 before request 4 allocates 3 and 2 to them respectively. Processing request 4 first allocates 4 to it and leaves 1 for request 3. Both orders exhaust the stock. They produce different allocations to the named requests.

Keeping roles and order in the record makes that difference assessable.

<a name="section-115-11"></a>

## 115.11 Connect the Construction to Its Intended Use

The allocation construction has established several properties: totality on the declared input product, nonnegative output fields, accounting identities, an exact image, reconstruction of the inputs, and a typed route into another allocation step.

Its usefulness depends on the question. For a report of planned fulfillment, $u$ can suffice. For continuing the stock calculation, $\ell$ is required. For reconstructing both input amounts, the full record provides a readout. The output adequate for one task may omit distinctions needed by another.

Interpreting the record as an actual inventory or completed transfer adds obligations to the model. The input readings must correspond to available goods and a real request; the proposed allocation must be carried out; and the resulting state must be observed appropriately. The formula’s accounting identities do not themselves establish those events.

The same separation applies to other constructed wholes. Define the object, derive its properties, identify the task those properties support, and provide the process and evidence needed for the intended interpretation. This permits useful invention while keeping its achievement explicit.

<a name="section-115-12"></a>

## 115.12 Keep a Typed Construction Record

A construction record states input sorts, output sort, admitted combinations, and the rule. It includes the output’s actual image where that is narrower than its broad type, together with the readouts and adapters used by later steps.

Record the relevant units, roles, order, domain conditions, and handling of unavailable steps. State the properties established from the definition and the observations or processes needed to interpret it elsewhere.

Where an opposition constrains the contributors, add that relation to the admitted domain and state which variations preserve it. The type signature alone does not supply the opposition, the interaction law, or the task.\[115\]

A constructed whole then becomes a specified object whose consequences can be investigated. [Chapter 116](chapter-116.md) turns to joint dependence and retained contribution, asking how controlled changes reveal which contributors matter and what remains represented in the result.

SOURCE NOTE

\[115\] The constant, sum, and ordered-pair controls return to [Chapter 111](chapter-111.md); intermediate-domain and quantity checks return to §§18.2–18.3 and §112.1. The tagged sum, product-versus-alternative distinction, stock/request allocation, exact image and inverse readout, sequential composition, and restricted dispatch example are explicit mathematical constructions. Their stated properties follow from the declared carriers, minimum rule, identities, and readouts. Tables give exact constructed cases. No physical allocation, empirical causal dependence, or newly acquired practical capability is inferred from the type declarations alone.
