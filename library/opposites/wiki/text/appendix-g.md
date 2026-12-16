[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 1052](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=1052) · [Previous](appendix-f.md) · [Next](appendix-h.md)

# APPENDIX G Results, Conditions, and Counterexamples

<a name="section-g-1"></a>

## G.1 How to read the register

Concepts · [Counterexample](appendix-i.md#term-counterexample) · [Evidence status](appendix-i.md#term-evidence-status)

Each entry retains a statement, its conditions, its status, the supporting argument or witness, and its location in this book. The identifier provides a stable reference within this appendix. It does not rank the result’s importance.

| Status                   | What supports the entry                                                                  |
|--------------------------|------------------------------------------------------------------------------------------|
| Definition               | A declared use of a term or construction                                                 |
| Derived result           | An argument covering the stated assumptions                                              |
| Exhaustive finite proof  | Every admitted case is covered, directly or through a proved reduction                   |
| Counterexample           | An admitted instance satisfies the retained premises and defeats the proposed conclusion |
| Selected numerical check | The specified cases or computations were checked                                         |
| Approximation            | The model, regime, retained terms, and error conditions must be supplied                 |
| Empirical claim          | Observation methods, data, sampling, and limits of the evidence must be supplied         |

An exhaustive finite check can prove a finite claim. A sampled computation does not establish an unrestricted theorem. A counterexample refutes only a claim whose premises admit it.

Agreement with a correction is a statement about agreement. Incorporation is established by inspecting the identified artifact. Retain the actual version and passage when making that documentary claim.

Use Chapters 16.6, 122, 129–131.

<a name="section-g-2"></a>

## G.2 Classical membership results

Concepts · [Profile](appendix-i.md#term-profile)

**G01 — Four regions and four flag classes**

*Statement and conditions:* for classical $A,B\subseteq X$ on a fixed nonempty carrier, the four regions $A\setminus B$, $B\setminus A$, $A\cap B$, and $X\setminus(A\cup B)$ are pairwise disjoint and cover $X$. Their nonempty members form a partition. Exclusion and coverage each have two truth values, yielding the four flag classes.

*Status and support:* derived. Each case has exactly one of the four two-bit membership signatures. Any two different signatures disagree on a classical membership answer. The flag classification records whether the both and neither regions are empty; it does not retain every population or arrangement.

*Location:* Chapters 12.1–12.3 and 14.1; [Result 12.3.1](chapter-12.md#section-12-3).

**G02 — Complementarity does not require two populated poles**

*Statement and conditions:* for $A,B\subseteq X$,

$$
B=X\setminus A
\iff A\cap B=\varnothing\ \text{and}\ A\cup B=X.
$$

*Status and support:* derived by the two inclusions. Exclusion puts $B$ outside $A$; coverage puts every admitted case outside $A$ into $B$. $A=X,B=\varnothing$ is a complementary pair. Requiring both extensions to be nonempty is an additional condition.

On nonempty $X$, complements are distinct. Equal extensions still belong to the other flag classes: $A=B=\varnothing$ is contrary, $A=B=X$ is subcontrary, and equal proper nonempty extensions have both overlap and a gap. Equality does not create a fifth flag combination.

*Location:* [Chapter 14.6](chapter-14.md#section-14-6); [Result 14.6.1](chapter-14.md#section-14-6).

**G03 — Restriction preserves relative complement**

*Statement and conditions:* for $A\subseteq X$ and $U\subseteq X$,

$$
(X\setminus A)\cap U=U\setminus(A\cap U).
$$

*Status and support:* derived elementwise; both sides contain exactly the members of $U$ outside $A$. Taking $U=A$ can empty the restricted complementary pole without defeating complementarity. The identity also holds at $U=\varnothing$; a separate nonempty-carrier convention still governs the classification being used.

*Location:* [Chapter 3.6](chapter-3.md#section-3-6); R1; [Result 3.6.1](chapter-3.md#section-3-6).

**G04 — Complement has no fixed subset on a nonempty carrier**

*Statement and conditions:* $N_{X}(A)=X\setminus A$ has no fixed point when $X\ne\varnothing$.

*Status and support:* derived. If $A=N_{X}(A)$, any chosen $x\in X$ would belong to $A$ exactly when it does not belong. The empty-carrier exception is decisive: $N_{\varnothing}(\varnothing)=\varnothing$. The unrestricted assertion that complement never has a fixed point is therefore false.

*Location:* Chapters 21–23; Appendix D.2; [Result 23.4.1](chapter-23.md#section-23-4).

**G05 — Occupied profiles support a finite reduction**

*Statement and conditions:* with two freely interpreted classical predicates, an occupied-region profile is a nonempty subset of $\{00,01,10,11\}$. There are $2^{4}-1=15$ such profiles, and each is realizable on a four-element carrier.

*Status and support:* finite construction and derived count. Assign one case to each desired signature and, if necessary, duplicate a desired signature to fill four places. A property determined solely by the profile can therefore be checked through this finite family. Population-sensitive properties cannot: the same singleton profile can describe four cases or five.

*Location:* Chapters 12.6 and 16.6; [Result 12.6.3](chapter-12.md#section-12-6).

<a name="section-g-3"></a>

## G.3 What a relational representation can retain

**G06 — Several kinds require a representation that can store them**

*Statement and conditions:* if an ordered node-pair is the edge identity and its assigned value must be one primitive relation kind, two distinct kinds at that pair cannot both be retained as separate values.

*Status and support:* derived from single-valuedness. Typed triples $R\subseteq N\times K\times N$ and a set-valued assignment $\kappa(u,v)=\{k:(u,k,v)\in R\}$ are exactly interconvertible. This does not show that functions in general are inadequate: their codomain can contain the required structured information. Repeated occurrences sharing one triple need further event or edge identities.

*Location:* Chapters 15.6 and 32.2–32.4; R2; [Result 15.6.1](chapter-15.md#section-15-6).

**G07 — Pairwise projections can lose a joint constraint**

*Statement and conditions:* on $\{0,1\}^{3}$, let $J=\{000,011,101,110\}$. Every two-coordinate projection of $J$ is the full binary square, just as for the full cube.

*Status and support:* exhaustive finite counterexample. The projections display all four pairs, yet 001 is absent from $J$ and present in the cube. Thus those projections do not determine the ternary relation. The statement concerns the specified projection; a richer representation with shared tuple identifiers can retain joint structure.

*Location:* Chapter 15.7–15.9; R2; [Result 15.8.1](chapter-15.md#section-15-8).

<!-- FIGURE_INSERT_BEGIN 111 -->

<a name="figure-111"></a>

### Figure 111. Every pairwise projection can miss a joint condition

<img src="../images/plate-111.svg" alt="Figure 111. Every pairwise projection can miss a joint condition. The full reading and scope follow this plate.">

The complete even-parity relation and the unconstrained binary cube agree on each two-coordinate report. The difference appears only when all three coordinates are tested together. $$ J=\{000,011,101,110\}\subsetneq X=\{0,1\}^3, \qquad J=\{(a,b,c):a\oplus b\oplus c=0\}. $$

**Reading the figure.** All pairwise questions receive the same answer for $J$ and for $X$. Yet the complete triple $001$ is admitted only by $X$. A theorem about all three inputs cannot be reconstructed from these three projections alone.

**Scope.** Appendix G.3, result G07; exhaustive finite counterexample on the full three-bit carrier. Coordinates, tuple identities, and the projection operation are fixed. A richer report retaining shared tuple identifiers could preserve the joint constraint.

\[Drawing: see [Figure 111](appendix-g.md#figure-111) in the PDF.\]

<!-- FIGURE_INSERT_END 111 -->

<a name="section-g-4"></a>

## G.4 Exact reports and their limits

**G08 — The fiber criterion gives a unique coarse update**

*Statement and conditions:* let $F:X\to X$ be total and $h:X\to Y$ surjective. A unique total $T:Y\to Y$ satisfying $hF=Th$ exists exactly when

$$
h(x)=h(x')\Rightarrow h(F(x))=h(F(x')).
$$

*Status and support:* derived. Define $T(h(x))=h(F(x))$; the condition makes this independent of the representative, and surjectivity supplies every input. Induction gives $h(F^{n}(x))=T^{n}(h(x))$. Every resulting coarse trajectory lifts from every compatible fine initial state.

This does not establish injectivity, a unique fine lift, or pointwise reflection of a chosen fine relation.

*Location:* Chapters 20, 29.7–29.8, and 45.1–45.5; R3; Results 20.5.3 and 45.2.1.

**G09 — A stitched coarse path can fail when closure fails**

*Statement and conditions:* take $F(a)=b,F(b)=b,F(c)=d,F(d)=d$, with $h(a)=0,h(b)=h(c)=1,h(d)=2$.

*Status and support:* finite counterexample to unrestricted lifting for the existential quotient. Separate edges admit $0\to1\to2$, witnessed by $a\to b$ and $c\to d$. Its only fine start is $a$, which follows $a\to b\to b$. The fiber $\{b,c\}$ has different successor labels, so no exact deterministic $T$ exists. This witness does not refute G08.

*Location:* Chapter 45.9–45.10; EX05; R3; [Result 45.9.3](chapter-45.md#section-45-9).

**G10 — An inverse function does not supply relation reflection**

*Statement and conditions:* let $h$ be the identity bijection on $\{0,1\}$, from the discrete order to the chain order $0\leq1$.

*Status and support:* finite counterexample. Every source comparison is equality and is preserved. The target comparison $0\leq1$ is not a source comparison, so it is not reflected. A relation isomorphism requires both directions. For structures containing only total operations, a bijective operation-preserving map does have an operation-preserving inverse; the relational counterexample does not defeat that result.

*Location:* Chapter 29.2–29.3; [Result 29.3.2](chapter-29.md#section-29-3).

<a name="section-g-5"></a>

## G.5 Resource feasibility and repair

**G11 — The four-unit repair can change one variable**

*Statement and conditions:* take real $a,b$ with $a\geq1,b\geq1,a\leq2b,a+b\leq R$, and nominate the start $(3,1)$. A target exists exactly when $R\geq2$. Retaining $a=3$ requires $b\geq3/2$ and therefore $R\geq9/2$.

*Status and support:* derived inequalities and explicit witnesses. At $R=5$, increasing $b$ to 3/2 works. At $R=4$, reducing $a$ alone to 2 gives the target $(2,1)$. If coordinate reductions are admitted, the path $(3-s,1), 0\leq s\leq1$, stays within the four-unit budget. Its intermediate points need not already satisfy the target ratio.

Thus “addition at fixed $a$ fails” does not imply “both variables must change.” For $R<2$, no target exists; for $2\leq R<4$, targets exist but the nominated start violates the budget.

*Location:* Chapters 37.3–37.4 and 104.4–104.7; EX06; R4; [Result 37.3.1](chapter-37.md#section-37-3).

<a name="section-g-6"></a>

## G.6 Inversion, fixed objects, and orbit counts

**G12 — Inverting a map twice is distinct from applying it twice**

*Statement and conditions:* on $\operatorname{Bij}(X)$, $\operatorname{Inv}(f)=f^{-1}$ satisfies $\operatorname{Inv}^{2}=\mathrm{id}$. Its fixed points are exactly the maps with $f^{2}=\mathrm{id}_{X}$.

*Status and support:* derived from inverse uniqueness. A three-cycle is restored by double inversion although its second iterate is not identity. Conversely, every nonidentity involution is fixed by Inv. EX03’s bit complement fixes no word while itself being fixed under map inversion.

*Location:* Chapter 23.8–23.9; Appendix D.3; R6; [Result 23.8.2](chapter-23.md#section-23-8).

**G13 — Orbit statements require the acting map or family**

*Statement and conditions:* on the 64 bottom-to-top six-bit words, with 0 for yin and 1 for yang, $C$ has 32 pairs; $R$ and $S$ each have eight singleton orbits and 28 pairs. $T$ has fourteen cyclic orbits, including longer cycles.

*Status and support:* coordinate proofs and exhaustive finite classification. Reversal and block exchange each leave three free bits. Rotation periods have state counts $2,2,6,54$. The eight-map commuting family also has fourteen orbits, but a different partition. The full twenty-four-map action has eight orbits, obtained from 192 fixed incidences divided by 24.

Equal orbit counts do not identify a partition, and bijectivity alone does not give a pair partition.

*Location:* Chapters 25.8–25.9 and 26.4–26.9; [Appendix E](appendix-e.md); [Result 25.8.1](chapter-25.md#section-25-8).

<a name="section-g-7"></a>

## G.7 Dependence, recovery, and interaction

**G14 — A new output sort does not establish input dependence**

*Statement and conditions:* on the full Boolean square, compare a constant output $z$ in its declared output sort, the ordinary sum $a+b$, and the ordered pair $(a,b)$.

*Status and support:* exhaustive finite controls. The constant depends on neither input. The sum depends on each but merges $(0,1)$ and $(1,0)$. Pairing retains both through projections. Dependence uses admitted variations with the other argument held fixed; recovery uses the available output. A change of type alone proves neither dependence nor new physical capability.

*Location:* Chapters 111.2–111.4 and 116.1–116.2; EX21; R6; [Result 116.2.1](chapter-116.md#section-116-2).

**G15 — Dependence on both arguments need not be additive interaction**

*Statement and conditions:* for real-valued $F$ on the full Boolean square, define

$$
\Delta F=F(1,1)-F(1,0)-F(0,1)+F(0,0).
$$

Then $\Delta F=0$ exactly when $F(a,b)=f(a)+g(b)$ on that square.

*Status and support:* derived. Separable terms cancel. Conversely, choose $f(a)=F(a,0)$ and $g(b)=F(0,b)-F(0,0)$; the fourth corner agrees exactly when $\Delta F=0$. Sum, product, and numerical XOR have contrasts $0,1,-2$. Squaring the sum changes its contrast to 2. Retain the numerical readout and baseline.

*Location:* [Chapter 116.3](chapter-116.md#section-116-3); [Result 116.3.2](chapter-116.md#section-116-3).

<a name="section-g-8"></a>

## G.8 Carrier, knowledge, and practical compatibility

**G16 — Unknown membership is not a neither witness**

*Statement and conditions:* with classical predicates applicable on a fixed carrier, neither requires both predicates to fail at an admitted case.

*Status and support:* definitional consequence and explicit control. If $P(x)$ is known true and $Q(x)$ is unknown, the compatible signatures are 10 and 11, never 00. Adding a proposed case outside $X$ changes the carrier; it does not refute coverage on the original $X$. Revealing an existing case and enlarging the domain are different operations.

*Location:* Chapters 10, 12.8, and 14.7; R7; [Result 12.8.1](chapter-12.md#section-12-8).

**G17 — Opposed role words do not settle joint action compatibility**

*Statement and conditions:* give two actors the labels idle, speak, and listen, with at most one speaking slot.

*Status and support:* constructed finite counterexamples. The profile $(\text{speak},\text{listen})$ is admitted despite the opposed role descriptions; $(\text{speak},\text{speak})$ is excluded by the shared slot. The profile $(\text{idle},\text{idle})$ is admitted but fails a goal requiring one speaker and one listener. Participants, timing, constraints, and success criteria determine different parts of the conclusion.

*Location:* Chapter 17.4–17.5; R7; [Result 17.4.1](chapter-17.md#section-17-4).

<a name="section-g-9"></a>

## G.9 Dynamic and control results

**G18 — Stability, attraction, and observed recurrence differ**

*Statement and conditions:* for $e_{n+1}=(1-k)e_{n}$ on $\mathbb{R}$, zero is stable for $0\leq k\leq2$ and globally asymptotically stable for $0<k<2$. The delayed pair has the corresponding ranges $[0,1]$ and $(0,1)$, under its supplied two-value history.

*Status and support:* derived from multiplier or characteristic-root arguments. At $k=3$ in the immediate model, $1,-2,4,-8$,… has repeating signs and growing magnitude. In EX07, attraction to the circle restores radius while preserving a phase offset. Neither report recurrence nor distance-to-orbit recovery establishes return of the timed full state.

*Location:* Chapters 51–53 and 118.4–118.6; [Appendix F](appendix-f.md); R5 and R8; [Result 51.3.1](chapter-51.md#section-51-3).

**G19 — Robust membership and feedback implementation are separate**

*Statement and conditions:* for $\dot{\xi}=\omega_{0}(\xi-p)+d$, $|p|\leq b$, $|d|\leq D$, and $0\leq D<\omega_{0}b$, define $R=b-D/\omega_{0}$. Under the exact continuous observation and clipped feedback of Appendix F.8, $[-R,R]$ is preserved for every admitted disturbance.

*Status and support:* derived trajectory bound with a policy-specific guarantee. The interval test $|\hat{\xi}|+\varepsilon\leq R$ establishes possible-state membership only. With $D>0$ and $0<\varepsilon<R/2$, actual $\xi=R$ and estimate $\hat{\xi}=R-\varepsilon$, substituting the estimate into $p=(b/R)\hat{\xi}$ gives outward derivative $\omega_{0}(b/R)\varepsilon$ under $d=D$. The membership test passes while that substituted policy fails.

*Location:* Chapter 58.3–58.10 and [Chapter 59](chapter-59.md); Appendix F.8–F.10; R8; [Result 58.5.1](chapter-58.md#section-58-5).

<a name="section-g-10"></a>

## G.10 Joint objectives and limiting products

**G20 — Equal spacing minimizes one declared three-phase objective**

*Statement and conditions:* admit all three-phase configurations and choose the equal-weight static objective $Q=\sum_{i<j}[1+\cos(\theta_i-\theta_j)]$. With $S=\sum_{j}\exp(i\theta_{j})$,

$$
Q=\frac{3+|S|^2}{2}\ge\frac32.
$$

*Status and support:* derived sharp bound. Equal spacing $0,2\pi/3,4\pi/3$ gives $S=0$ and attains it. This minimizes that objective, not every possible criterion: $(0,\pi,0)$ satisfies more exact antiphase edges. A different weighting, dynamic law, or ethical evaluation needs its corresponding criterion and argument.

*Location:* Chapters 35.4–35.6 and 55.8–55.11; EX08; R8; [Result 35.5.1](chapter-35.md#section-35-5).

**G21 — Canceling rates leaves amplitudes**

*Statement and conditions:* as $t\downarrow0$ through positive values, let $a(t)\sim At^{\alpha}$ and $b(t)\sim Bt^{-\beta}$, with $A,B,\alpha,\beta>0$ and fixed real $r$. A finite positive limit of $a(t)^r b(t)$ occurs exactly when

$$
r=\beta/\alpha,\qquad
a(t)^r b(t)\longrightarrow A^{\beta/\alpha}B.
$$

*Status and support:* derived by separating the power $t^{r\alpha-\beta}$ from the relative-error factors tending to one. With the same separate endpoint behavior, $(t,C/t)$ gives any fixed $C>0$, $(t,t^{-1/2})$ gives a zero product limit, and $(t,t^{-2})$ gives divergence. Endpoint descriptions alone supply neither a product value nor an endpoint multiplication rule.

*Location:* Chapter 113.1–113.4; EX18; R9; [Result 113.3.1](chapter-113.md#section-113-3).

**G22 — Normalization does not remove every parameter**

*Statement and conditions:* for EX07 with $\mu,g,\omega>0$, set $r_{*}=\sqrt{\mu/g}$, $u=r/r_{*}$, and $\tau=\mu t$. Then

$$
\frac{du}{d\tau}=u(1-u^2),\qquad
\frac{d\theta}{d\tau}=\frac{\omega}{\mu}.
$$

*Status and support:* derived rescaling. The radial equation is shared, while the full normalized evolution retains $\omega/\mu$. The raw radius varies with $\mu/g$. Shared qualitative attraction, a normalized value of one, and a parameter-independent dimensional amplitude are different assertions.

*Location:* Chapter 118.7–118.8; R9; [Result 118.8.1](chapter-118.md#section-118-8).

<a name="section-g-11"></a>

## G.11 Repair cross-reference

The retained repairs point to current mathematical and methodological content:

| Repair | Decisive control                                                         | Register location |
|--------|--------------------------------------------------------------------------|-------------------|
| R1     | Restriction can empty a pole while preserving complement                 | G03               |
| R2     | Two kinds at one pair; parity projections omit a joint constraint        | G06–G07           |
| R3     | Exact lifting holds; the inexact path $0\to1\to2$ fails                  | G08–G10           |
| R4     | At $R=4$, $(3,1)$ repairs to $(2,1)$ by reduction alone                  | G11               |
| R5     | Repeating signs coexist with growth                                      | G18               |
| R6     | Double inversion, fixed maps, and constant-output controls               | G04, G12, G14     |
| R7     | Retain the carrier, knowledge state, actors, and joint constraints       | G16–G17           |
| R8     | Distinguish orbit recovery, preservation, implementation, and objectives | G18–G20           |
| R9     | Retain amplitudes, units, model conditions, and residual parameters      | G21–G22           |
| R10    | Read the actual artifact; match evidence to the claim’s scope            | G.1               |

The cross-reference preserves the repair’s reasoning. It does not substitute an identifier for its conditions.

<a name="section-g-12"></a>

## G.12 Adding another result

An additional entry should identify the smallest claim its argument establishes. Record the conditions that make a counterexample admissible, the reduction that makes a finite examination exhaustive, or the approximation that limits a physical calculation.

If an application remains hypothetical, preserve that status. If a new argument changes a previous conclusion, update the statement and its supporting witness together. A concise register should make the reasoning recoverable.\[G1\]

SOURCE NOTE

\[G1\] The register selects arguments from the cited completed chapters, EX05, EX06, EX08, EX18, EX21, and the retained R1–R10 requirements. Appendices D–F provide the detailed operation, finite-action, and control conditions. This is a register of selected supported results and counterexamples, not a fresh audit of every claim in this book or new empirical evidence.
