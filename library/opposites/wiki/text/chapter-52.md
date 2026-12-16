[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 362](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=362) · [Previous](chapter-51.md) · [Next](chapter-53.md)

# CHAPTER 52 Equilibrium, Stability, and Attraction

A state can remain fixed while nearby states depart. A motion can stay near a closed orbit without returning to its former phase. A controlled system can remain inside a permitted region while never approaching its center.

Equilibrium, stability, attraction, and invariance answer different questions. Their definitions need the state description, distance, dynamics, and admitted perturbations to remain explicit.

<a name="section-52-1"></a>

## 52.1 Equilibrium and Continuation

Concepts · [Equilibrium](appendix-i.md#term-equilibrium)

Fix an autonomous model with a unique forward evolution $\Phi_{t}$ on a declared state carrier $X$, defined for every nonnegative time. For discrete evolution, $t$ ranges over the nonnegative integers and $\Phi_{t} = F^t$. For continuous evolution, it ranges over nonnegative real times.

An equilibrium $p$ satisfies $\Phi_{t}(p)=p$ at every such time. For a discrete map this is $F(p)=p$. For a differential equation $\dot{x}=f(x)$, it is $f(p)=0$, with the stated solution assumptions.

An unavailable next action is not an equilibrium merely because nothing further was recorded. A fixed-point claim requires an admitted continuation that retains the state.

A forward-invariant set $A$ instead satisfies $\Phi_{t}(A)\subseteq A$. Its members can move within it. An invariant circle carrying periodic motion is therefore different from a set all of whose points are equilibria.

<a name="section-52-2"></a>

## 52.2 Stability Means Small Perturbations Stay Small

Concepts · [Bounded](appendix-i.md#term-bounded) · [Metric](appendix-i.md#term-metric) · [Stability](appendix-i.md#term-stability)

**[Definition 52.2.1](chapter-52.md#section-52-2).** Declare a metric $d$ on $X$: it is nonnegative, $d(x,y)=0$ exactly when $x=y$, it is symmetric, and it satisfies the triangle inequality. The open $\varepsilon$-neighborhood of $p$ is the set of $x$ with $d(x,p)<\varepsilon$.

Recall from [Definition 24.7.1](chapter-24.md#section-24-7) that an equilibrium $p$ is Lyapunov stable when

$$
\begin{gathered}
\forall\varepsilon>0\ \exists\delta>0:\\
d(x_0,p)<\delta
\quad\Longrightarrow\quad
d(\Phi_t(x_0),p)<\varepsilon
\quad\text{for all }t\ge0.
\end{gathered}
$$

The same $\delta$ must work for every admitted initial state in that neighborhood and for every later time. It may depend on $\varepsilon$.

This controls the response to initial perturbations under the fixed dynamics. It does not yet quantify persistent forcing, changes in a parameter, or errors in a controller. Those define additional perturbation problems.

Stability is stronger than saying that one trajectory is bounded. Even boundedness of every trajectory does not say that arbitrarily small initial deviations remain arbitrarily small.

<a name="section-52-3"></a>

## 52.3 Attraction and Its Basin

Concepts · [Attraction](appendix-i.md#term-attraction) · [Basin](appendix-i.md#term-basin) · [Stability](appendix-i.md#term-stability)

**[Definition 52.3.1](chapter-52.md#section-52-3).** The basin of an equilibrium $p$ is

$$
\mathcal B(p)=\{x\in X:d(\Phi_t(x),p)\to0\text{ as }t\to\infty\}.
$$

**[Definition 52.3.2](chapter-52.md#section-52-3).** As in [Definition 24.7.2](chapter-24.md#section-24-7), $p$ is locally attracting when its basin contains a neighborhood of $p$, and asymptotically stable when it is both Lyapunov stable and locally attracting. With the stated forward-existence assumptions, call $p$ globally asymptotically stable when, in addition, its basin is all of $X$.

Every equilibrium belongs to its own basin. That fact does not establish a neighborhood of converging states. The size and geometry of the basin supply the scope of attraction; uncertainty about that scope is a limit of knowledge, rather than another dynamical mechanism.

Attraction concerns a limit. It need not mean exact arrival after a finite time, and a single return or a finite observed recovery does not prove it.

<a name="section-52-4"></a>

## 52.4 The Scalar Feedback Classification

Apply these definitions to Chapter 51’s $F_{k}(e)=(1-k)e$ on $\mathbb{R}$ with distance $|e-e'|$. Zero is an equilibrium for every $k$, including $k=0$. At $k=0$, every other point is an equilibrium too.

Write $\lambda=1-k$. If $|\lambda|\leq1$, then $|e_{n}|\leq|e_{0}|$ at all stages, so $\delta=\varepsilon$ proves stability. If $|\lambda|<1$, every initial error tends to zero.

If $|\lambda|>1$, fix $\varepsilon=1$. For any proposed $\delta>0$, choose $e_{0}=\min(\delta/2,1/2)>0$. A sufficiently large iterate has magnitude at least one, disproving stability. At $|\lambda|=1$, nonzero magnitudes persist and zero is not attracting.

| Gain           | Stability of zero      | Basin of zero |
|----------------|------------------------|---------------|
| $k<0$ or $k>2$ | Unstable               | $\{0\}$       |
| $k=0$          | Stable, not attracting | $\{0\}$       |
| $0<k<2$        | Asymptotically stable  | $\mathbb{R}$  |
| $k=2$          | Stable, not attracting | $\{0\}$       |

Thus stability includes the two boundary gains that attraction excludes. At $k=2$, nearby nonzero states alternate rather than settle. This family’s simple magnitude estimate proves stability; a generic boundedness assertion would not replace that estimate.

<!-- FIGURE_INSERT_BEGIN 21 -->

<a name="figure-21"></a>

### Figure 21. Stability includes states that do not attract

<img src="../images/plate-21.svg" alt="Figure 21. Stability includes states that do not attract. The full reading and scope follow this plate.">

[Chapter 52](chapter-52.md) classifies the scalar feedback update on $\mathbb R$: $$ e_{n+1}=(1-k)e_n,\quad e_n=(1-k)^ne_0,\quad \underbrace{|1-k|\le 1}_{\text{stable at }e=0},\quad \underbrace{|1-k|<1}_{\text{attracting and stable at }e=0}. $$

**Reading the figure.** The boundary gains $k=0$ and $k=2$ preserve small initial errors in magnitude, but do not draw nonzero errors toward zero. The strict interior attracts; outside the closed interval, arbitrarily small errors grow beyond any fixed tolerance.

**Scope.** Exactly the chapter’s discrete linear feedback model, without delays or external inputs. At $k=0$, every state is fixed; at $k=2$, nonzero errors have period two.

\[Drawing: see [Figure 21](chapter-52.md#figure-21) in the PDF.\]

<!-- FIGURE_INSERT_END 21 -->

<a name="section-52-5"></a>

## 52.5 Attraction Alone Need Not Control Excursions

Concepts · [Attraction](appendix-i.md#term-attraction)

A deliberately discontinuous discrete construction separates the definitions. On $\mathbb{R}$, let

$$
F(x)=
\begin{cases}
1,&x=1/m\text{ for some integer }m\ge2,\\
0,&\text{otherwise}.
\end{cases}
$$

Every state reaches zero after at most two updates: exceptional points go to 1, which then goes to 0. The basin of zero is all of $\mathbb{R}$.

Nevertheless zero is unstable. Fix $\varepsilon=1/2$. Every $\delta>0$ admits some $1/m<\delta$ whose next state is 1, outside the $\varepsilon$-neighborhood. Eventual arrival has not prevented a large intermediate excursion.

This example makes no smooth-flow claim; its discontinuity is part of its construction. It shows why the two defining requirements cannot simply be identified without further assumptions.

<a name="section-52-6"></a>

## 52.6 Stability of a Set

Concepts · [Attraction](appendix-i.md#term-attraction)

**[Definition 52.6.1](chapter-52.md#section-52-6).** For a nonempty closed target set $A$, define distance to it by

$$
d(x,A)=\inf_{a\in A}d(x,a).
$$

For the invariant sets considered here, use the same neighborhood tests with $d(x,A)$ replacing $d(x,p)$. Set stability requires sufficiently small distance from $A$ to remain small at all later times. Local attraction requires a neighborhood whose initial states have distance to $A$ tending to zero. Its basin consists of the initial states with that limit.

These definitions allow stable continuing motion. They do not require convergence to one fixed member of $A$ or to one prescribed position along a moving trajectory.

For an equilibrium, stability of the point and stability of its constant trajectory are the same test when the dynamics, metric, and allowed perturbations agree. A different conclusion requires a changed question, such as distance to a whole orbit instead of distance to a timed reference trajectory.

<a name="section-52-7"></a>

## 52.7 EX07: An Unstable Origin and an Attracting Circle

Concepts · [Attraction](appendix-i.md#term-attraction)

Retain the complex model $\dot{z}=[\mu-g|z|^{2}+i\omega]z$, with $\mu,g,\omega>0$ and Euclidean distance in $\mathbb{C}$. Its only equilibrium is $z=0$: a nonzero equilibrium would require a coefficient with imaginary part $\omega$ to vanish.

For $r=|z|>0$, the radial equation is $\dot{r}=r(\mu-gr^{2})$. Let $r_{*}=\sqrt{\mu/g}$. Below $r_{*}$ the radius increases; above it the radius decreases. Chapter 50’s exact solution shows that every positive radius tends to $r_{*}$ while staying between its initial value and $r_{*}$.

The origin is unstable. Fix $\varepsilon=r_{*}/2$. However small $\delta>0$ is chosen, an initial radius $0<r_{0}<\min(\delta,r_{*}/4)$ eventually passes $\varepsilon$ on its way toward $r_{*}$. Yet every trajectory of this model is bounded. This supplies a smooth example of why bounded trajectories do not establish stability of the origin.

Now take the circle $\Gamma=\{z:|z|=r_{*}\}$. Its distance formula is

$$
d(z,\Gamma)=\bigl||z|-r_*\bigr|.
$$

The radial motion never increases this distance and makes it tend to zero for every $z_{0}\ne0$. Choosing $\delta=\min(\varepsilon,r_{*}/2)$ proves set stability and excludes the origin from the relevant local neighborhood. Thus $\Gamma$ is an asymptotically stable periodic orbit as a set, with basin $\mathbb{C}\setminus\{0\}$. The origin’s basin is only $\{0\}$.

<a name="section-52-8"></a>

## 52.8 Orbital Recovery and Phase

On $\Gamma$, the state continues to move because $\dot{z}=i\omega z$. No individual point of the circle is an equilibrium.

Compare the timed reference $z_{\mathrm{ref}}(t)=r_{*}\exp(i\omega t)$ with a phase-shifted solution $z_{\eta}(t)=r_{*}\exp(i(\omega t+\eta))$. Their separation is

$$
|z_\eta(t)-z_{\mathrm{ref}}(t)|
=2r_*|\sin(\eta/2)|.
$$

A small phase difference stays small but does not decay. Both trajectories lie on the same orbit, with zero distance to $\Gamma$. Attraction to the circle therefore does not restore a prescribed timing along it.

State enlargement creates another distinction. The discrete rule $(e,c)\mapsto(\lambda e,c+1)$ can have $e_{n}\to0$ for $|\lambda|<1$ while having no fixed full state, because the counter always advances. A convergence claim about the error coordinate remains a claim about that coordinate.

A report can also assign zero distance to two distinct fine states. Such a report-based distance is not the declared fine-state metric. Stability assessed after that identification concerns the retained description and requires its own statement of what perturbations it distinguishes.

<a name="section-52-9"></a>

## 52.9 Conservation and Restoration

Consider the dimensionless model $\dot{q}=w$, $\dot{w}=-q$. The quantity $H=(q^{2}+w^{2})/2$ satisfies

$$
\dot H=qw+w(-q)=0.
$$

Since $H$ controls Euclidean distance from the origin, small initial radius remains small. The origin is stable. Nonzero radius never decays, so the origin is not attracting.

The term $-q$ is restoring in the position equation $\ddot{q}=-q$. That restoring term does not restore a perturbed orbit to a former amplitude. A restoring force and asymptotic recovery of a selected state or orbit are different claims.

Even stability does not follow from an arbitrary conserved quantity. In the model $\dot{a}=a$, $\dot{b}=-b$, the product $ab$ is conserved. Starting with $b_{0}=0$ and arbitrarily small $a_{0}>0$ gives $a(t)=a_{0} \exp(t)$, so the origin is unstable. The level $ab=0$ contains states arbitrarily far from it.

Conservation can provide a useful bound when the conserved levels control the chosen distance. Its mere existence supplies neither that control nor a decrease toward the target.

<a name="section-52-10"></a>

## 52.10 EX09: A Fixed Support Has a Saddle Equilibrium

For the ideal support model, hold $p=p_{0}$ with $|p_{0}|\leq b$. The equations $\dot{x}=v$ and $\dot{v} = \omega_0^2(x-p_{0})$ have equilibrium $(p_{0},0)$.

Use the metric $d((x,v),(x',v'))=\sqrt{(x-x')^{2}+((v-v')/\omega_{0})^{2}}$, whose two coordinate differences both have units of length. Define $\xi=x+v/\omega_{0}$ and $\eta=x-v/\omega_{0}$. Then

$$
\dot\xi=\omega_0(\xi-p_0),\qquad
\dot\eta=-\omega_0(\eta-p_0).
$$

One coordinate grows away from its equilibrium value while the other decays toward it. Arbitrarily small perturbations with $\xi_{0}\ne p_{0}$ can therefore depart, making the equilibrium unstable.

Its basin is nevertheless more than the equilibrium point:

$$
\mathcal B((p_0,0))
=\{(x,v):x+v/\omega_0=p_0\}.
$$

On this line, $\xi$ remains $p_{0}$ and $\eta$ tends to $p_{0}$, so $x$ tends to $p_{0}$ and $v$ to zero. The line contains no neighborhood in the two-dimensional state carrier. Convergence from these selected starts does not make the equilibrium locally attracting under arbitrary small state perturbations.

<a name="section-52-11"></a>

## 52.11 Invariance under a Specified Disturbance

Now use EX09’s declared disturbed coordinate model $\dot{\xi} = \omega_{0}(\xi-p)+d$, with $|d(t)|\leq D$ and $0\leq D<\omega_0 b$. Let $R=b-D/\omega_{0}>0$ and choose exact-state feedback $p=(b/R)\xi$ on $K=[-R,R]$. The input is admissible throughout $K$. Take piecewise continuous disturbances and continuous solutions satisfying the differential equation between input switches.

For $D>0$, set $\gamma=D/R$. Substitution gives $\dot{\xi}=-\gamma \xi+d$. The integrating-factor solution implies

$$
|\xi(t)|\le e^{-\gamma t}|\xi_0|
+R(1-e^{-\gamma t})\le R
\qquad\text{when }|\xi_0|\le R.
$$

This proves forward invariance for every admitted disturbance history. It does not prove convergence to zero: the admissible constant disturbance $d=D$ keeps the initial value $\xi_0=R$ at $R$. With $d=0$ instead, the same $D>0$ feedback model makes $\xi$ decay to zero.

At $D=0$, $R=b$ and the prescribed feedback is $p=\xi$, giving $\dot{\xi}=0$. The interval is preserved, while nonzero $\xi$ does not approach zero.

Initial-state stability under one fixed unforced law, attraction under a specified input history, and invariance under all disturbances in a bounded class are different tests. A controlled claim must retain the selected feedback and the disturbance quantifier.

<a name="section-52-12"></a>

## 52.12 The Scope of a Stability Claim

A usable claim identifies a point, orbit, or set; its state carrier and metric; the evolution and continuation assumptions; and whether perturbations affect initial conditions, ongoing inputs, observations, or the model itself. It then states the neighborhood or basin over which its conclusion holds.

An equilibrium supplies a constant solution. Stability controls nearby starts through time. Attraction describes approach, with its basin recording which starts participate. An invariant region retains admitted trajectories, while conservation retains a quantity. Each can support another conclusion only through an additional argument.
