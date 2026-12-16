[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 624](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=624) · [Previous](chapter-84.md) · [Next](part-ix.md)

# CHAPTER 85 Ratios, Normalization, and Physical Meaning

A finite result still carries its dimensions, conventions, and parameter dependence. Dividing by another quantity may remove some of these dependencies. Choosing a reference can also make the reported value one. The mathematical operations can look similar while doing different work.

The physical meaning lies in the specified quantities and in what the calculation or measurement establishes about their relation. A number becomes useful when those conditions travel with it.

<a name="section-85-1"></a>

## 85.1 Check Dimensions Before Interpreting a Number

A quotient need not be dimensionless: distance divided by time is a speed. For $R=X/Y$ with $Y\ne0$, dimensions satisfy

$$
[R]=[X][Y]^{-1}.
$$

Equal dimensions are necessary for this quotient to be dimensionless. They do not establish that $X$ and $Y$ are the same observable or belong in the proposed comparison.

For the general critical product $P=m\xi^{\beta/\nu}$, let the order parameter have dimension $U_{m}$ and $\xi$ have dimension of length $L$. Then

$$
[P]=U_mL^{\beta/\nu}.
$$

Cancellation of powers of a dimensionless approach parameter does not cancel these physical dimensions. In the previous scalar model, with dimensionless $m$ and $\beta/\nu=1$, $P$ has the dimension of length.

A dimensionless version can be defined using positive reference quantities $m_{\mathrm{ref}}$ and $\ell_{\mathrm{ref}}$ with the appropriate dimensions:

$$
\widehat P=\frac{m}{m_{\mathrm{ref}}}
\left(\frac{\xi}{\ell_{\mathrm{ref}}}\right)^{\beta/\nu}.
$$

Its limit still contains $B/m_{\mathrm{ref}}$ and $\xi_{0}/\ell_{\mathrm{ref}}$. Removing units is one task; removing unwanted parameter dependence is another.

<a name="section-85-2"></a>

## 85.2 Distinguish Units from a Coordinate Choice

If two lengths $X$ and $Y$ are expressed in the same new unit, their numerical values change by the same positive factor $s$. Their quotient is unchanged: $sX/(sY)=X/Y$. Using different conversion factors without accounting for them does not preserve the comparison.

A change of coordinate origin is different. Under $x'=sx+b$, the ratio $x_{1}/x_{2}$ generally changes. Positions 1 and 2 have ratio $1/2$; shifting the origin so their coordinates become 2 and 3 gives $2/3$. The physical separation has not changed.

A comparison relative to an identified reference point $x_{0}$ instead satisfies

$$
\frac{x_1'-x_0'}{x_2'-x_0'}
=\frac{x_1-x_0}{x_2-x_0},
\qquad x_2\ne x_0.
$$

Thus even a dimensionless coordinate ratio needs an appropriate origin and interpretation. State the transformation under which invariance is claimed. Common rescaling, translation, field redefinition, and a change of material are different operations.

<!-- FIGURE_INSERT_BEGIN 56 -->

<a name="figure-56"></a>

### Figure 56. The anchor, not just the units, controls a ratio

<img src="../images/plate-56.svg" alt="Figure 56. The anchor, not just the units, controls a ratio. The full reading and scope follow this plate.">

A common change of coordinate origin alters a ratio of position coordinates. The ratio of displacements from the same specified reference stays unchanged under any common nonzero affine scaling. $$ x'=s x+b,\quad s\ne0,\qquad \frac{x'_1}{x'_2}\ne \frac{x_1}{x_2}\ \text{in general},\qquad \frac{x'_1-x'_0}{x'_2-x'_0}=\frac{x_1-x_0}{x_2-x_0}. $$

**Reading the figure.** Changing the coordinate origin reassigns numbers to unchanged positions. The ratio of coordinates changes; the fraction of the distance from $P_0$ to $P_2$ occupied by $P_0P_1$ does not.

**Scope.** [Chapter 85.2](chapter-85.md#section-85-2). The selected example uses $x_0=0,x_1=1,x_2=2$ and $x'=x+1$. For general affine changes, the denominator $x_2-x_0$ must be nonzero. This diagram does not establish that every dimensionless ratio is physically meaningful or universal.

\[Drawing: see [Figure 56](chapter-85.md#figure-56) in the PDF.\]

<!-- FIGURE_INSERT_END 56 -->

<a name="section-85-3"></a>

## 85.3 Normalization Can Preserve a Prediction or Conceal a Difference

**[Definition 85.3.1](chapter-85.md#section-85-3).** For a quantity $X$ and a nonzero reference $X_{\mathrm{ref}}$, define $\hat{X}=X/X_{\mathrm{ref}}$. If $X_{\mathrm{ref}}$ is specified independently, a predicted $\hat{X}=1$ asserts $X=X_{\mathrm{ref}}$ and can be tested.

If $X_{\mathrm{ref}}$ is chosen to equal the observed $X$ separately in every case, $\hat{X}=1$ follows by definition. The reference values then contain the differences removed from the normalized report. They must remain available if those differences matter.

The mean-field result supplies a useful example. With dimensionless $m$, define the model length $\ell_{\mathrm{amp}}=\sqrt{c_{0}/(2u_{0})}$. Then

$$
\mathcal N=\frac{m\xi_-}{\ell_{\mathrm{amp}}}
=m\xi_-\sqrt{\frac{2u_0}{c_0}}=1
$$

within the stipulated calculation. This does not make the raw product $m\xi_-$ independent of $c_{0}$ and $u_{0}$. It states a relation between that product and the coefficients. If those coefficients are determined independently, the relation has testable content. Defining $\ell_{\mathrm{amp}}$ from the same measured product would instead fix the normalization tautologically.

Normalization is therefore more general than changing a unit. It can select an observable scale, a field convention, or a model-dependent reference. Record the choice and its source.

<a name="section-85-4"></a>

## 85.4 Calculate Both Sides of the Scalar Transition

Use the same scalar functional as before, now with signed reduced temperature $t=(T-T_{c})/T_{c}$ and quadratic coefficient $r=a_{0}t$:

$$
\mathcal F[\varphi]=\int d^d x\left[
\frac{c_0}{2}|\nabla\varphi|^2+
\frac{r}{2}\varphi^2+\frac{u_0}{4}\varphi^4-h\varphi\right],
\qquad a_0,c_0,u_0>0.
$$

Hold these coefficients fixed, set $h=0$, and compare temperatures at equal $\varepsilon=|t|>0$. The plus sign denotes the disordered side, $t>0$; the minus sign denotes a selected ordered phase, $t<0$.

Above the transition, the homogeneous minimum is $\varphi=0$ and its curvature is $a_{0}\varepsilon$. Below, $m^{2}=a_{0}\varepsilon/u_{0}$ and the curvature is $2a_{0}\varepsilon$. Write these positive curvatures as $\kappa_{+}$ and $\kappa_{-}$:

$$
\kappa_+=a_0\varepsilon,\qquad
\kappa_-=2a_0\varepsilon.
$$

The Gaussian connected correlation length satisfies $\xi^{2}=c_{0}/\kappa$. Differentiating the homogeneous stationarity equation $r\varphi+u_{0}\varphi^{3}=h$ gives the susceptibility $\chi=\partial \varphi/\partial h=1/\kappa$ on the selected branch. Consequently

$$
\xi_+^2=\frac{c_0}{a_0\varepsilon},\qquad
\xi_-^2=\frac{c_0}{2a_0\varepsilon},\qquad
\chi_+=\frac{1}{a_0\varepsilon},\qquad
\chi_-=\frac{1}{2a_0\varepsilon}.
$$

These are mean-field and Gaussian results for the declared model, with the same phase-selection and approximation qualifications as the previous chapter.\[76\]

<a name="section-85-5"></a>

## 85.5 Interpret the Amplitude Ratios in the Correct Direction

At matched $\varepsilon$, division yields

$$
\frac{\xi_+}{\xi_-}=\sqrt2,\qquad
\frac{\chi_+}{\chi_-}=2.
$$

The disordered-side correlation length is √2 times the ordered-side length in this calculation. Its susceptibility is twice the ordered-side susceptibility. Reversing the verbal interpretation while retaining the quotient would describe the opposite relation.

More generally, if $\xi_\pm\sim \xi_{0}^\pm\varepsilon^{-\nu}$ with the same exponent and the same approach convention, then $\xi_{+}/\xi_{-}$ tends to the amplitude ratio $\xi_{0}^{+}/\xi_{0}^{-}$. The quotient compares amplitudes after their shared rate cancels. It is not itself a critical exponent.

Matching the approach matters. If the two distances instead satisfy $\varepsilon_{+}=\lambda\varepsilon_{-}$, $\lambda>0$, the same model gives

$$
\frac{\xi_+(\varepsilon_+)}{\xi_-(\varepsilon_-)}
=\sqrt{\frac{2}{\lambda}},\qquad
\frac{\chi_+(\varepsilon_+)}{\chi_-(\varepsilon_-)}
=\frac{2}{\lambda}.
$$

A comparison at unequal distances is a different quantity. Its change does not refute the matched-distance prediction.

<a name="section-85-6"></a>

## 85.6 Identify Exactly Which Factors Cancel

For the matched scalar calculation, $a_{0}$, $c_{0}$, and $\varepsilon$ cancel from the correlation-length ratio. The susceptibility ratio cancels $a_{0}$ and $\varepsilon$. The quartic coefficient $u_{0}$ has already disappeared from the ordered-state curvature after the equilibrium condition is imposed.

Those cancellations use the same coefficient conventions on both sides and the same definition of the observables. A different two-branch model need not retain them. For example, assigning positive $a_{\pm}$ and $c_{\pm}$ separately gives

$$
\frac{\xi_+^2}{\xi_-^2}
=\frac{2c_+a_-}{a_+c_-},\qquad
\frac{\chi_+}{\chi_-}=\frac{2a_-}{a_+}
$$

at matched $\varepsilon$, under the corresponding branchwise approximations. This explicitly changes the coefficient assumptions; it is not a contradiction within the original single-functional calculation.

Universality requires more than a finite dimensionless expression. Some amplitude ratios are shared within specified physical universality classes, with their definitions and scaling limits fixed.\[77\] The values √2 and 2 derived here retain their mean-field scope. They are not assigned to every material or every interacting critical theory.

<a name="section-85-7"></a>

## 85.7 Organize Cancellation Into Independent Conditions

Suppose positive quantities have leading forms

$$
Q_i=\overline A_i\prod_\alpha g_\alpha^{M_{\alpha i}}
\varepsilon^{p_i}[1+o(1)],
\qquad g_\alpha>0.
$$

The $g_{\alpha}$ are independently variable dimensionless scale factors in the stated amplitude model. The remaining coefficients $\bar{A}_i$ are independent of them. Let the columns of $D$ record each quantity’s dimensions in a fixed basis of physical units.

For fixed real weights $w_{i}$, form $P=\prod Q_{i}^{w_i}$. Three separate tests are

$$
\begin{aligned}
p\cdot w&=0 &&\text{(power-rate cancellation)},\\
Dw&=0 &&\text{(dimensionless product)},\\
Mw&=0 &&\text{(declared scale-factor cancellation)}.
\end{aligned}
$$

When these hold, the limit is $\prod\bar{A}_{i}^{w_{i}}$, independent of the specified $g_{\alpha}$. Additional singular scales require the additional rate conditions developed in the previous chapter.

This is a practical search for candidate invariants. It establishes independence only from the factors included in the model. A physical universality claim still needs justification that the relevant nonuniversal factors, observable definitions, and limiting conditions have been handled.

<a name="section-85-8"></a>

## 85.8 A Measured Ratio Retains Its Measurement Conditions

A common multiplicative gain can cancel. If two ideal positive signals $X_{\pm}$ produce readings $y_{\pm} = gX_{\pm}$ with the same nonzero gain $g$, then $y_{+}/y_{-}=X_{+}/X_{-}$.

Offsets generally survive. With $y_{\pm}=gX_{\pm}+\delta_{\pm}$, the quotient is

$$
\frac{y_+}{y_-}=\frac{gX_++\delta_+}{gX_-+\delta_-}.
$$

Even a shared offset need not cancel. Assigned values $X_{+}=2$, $X_{-}=1$, $g=3$, and $\delta_{+}=\delta_{-}=1$ give $7/4$ instead of 2. Different gains, backgrounds, preparation conditions, or approach distances likewise need explicit treatment.

For small errors about nonzero positive readings, linearization gives $\delta R/R\approx\delta y_{+}/y_{+}-\delta y_{-}/y_{-}$. The corresponding variance estimate is

$$
\frac{\operatorname{Var}(R)}{R^2}\approx
\frac{\operatorname{Var}(y_+)}{y_+^2}
+\frac{\operatorname{Var}(y_-)}{y_-^2}
-\frac{2\operatorname{Cov}(y_+,y_-)}{y_+y_-}.
$$

Shared uncertainty can be correlated. Treating the two errors as independent can therefore misstate the ratio’s uncertainty. This approximation also becomes unreliable when denominator fluctuations are large enough to approach zero.

A theoretical amplitude ratio requires estimating the appropriate asymptotic amplitudes; a quotient of two finite-temperature readings need not already equal it. The calculation, calibration, and extrapolation are separate parts of the evidence.

<a name="section-85-9"></a>

## 85.9 Keep the Reciprocal Identity in Its Proper Role

For every finite positive $\xi$,

$$
\left(\frac1\xi\right)\xi=1.
$$

If $\xi$ diverges along a specified approach while remaining finite at every preceding point, this product still has limit one. Its value follows from defining the first factor as the reciprocal of the second.

The identity can express a useful choice of scale: a correlation length measured in units of itself is one. It supplies no independent prediction about how $\xi$ depends on temperature, material parameters, or system size.

It also supplies no $2/\pi$ constant. Substituting a physical critical quantity for the reciprocal requires a derived relation; resemblance between zero–infinity narratives cannot perform that substitution.

<a name="section-85-10"></a>

## 85.10 Locate the BKT Constant in Its Actual Observable

For the standard neutral two-dimensional superfluid film, define the long-distance phase stiffness $J_{R}$ by the equilibrium cost of a slowly varying dimensionless phase $\theta$:

$$
\Delta\mathcal F=\frac{J_R}{2}\int d^2x\,|\nabla\theta|^2,
\qquad
K_R=\frac{J_R}{k_BT}.
$$

$J_{R}$ has units of energy; $K_{R}$ is dimensionless. In the conventional mass-density notation, $J_R=\hbar^2\rho_s^R/m_p^2$, where $\rho_{s}^R$ is the renormalized superfluid mass per area and $m_{p}$ is the particle mass. The standard BKT jump relation is

$$
\lim_{T\uparrow T_c}K_R(T)
=\lim_{T\uparrow T_c}\frac{\hbar^2\rho_s^R(T)}{m_p^2k_BT}
=\frac2\pi.
$$

This limit approaches from the superfluid side and concerns the renormalized response at long distances in the equilibrium thermodynamic setting.\[78\] A bare microscopic stiffness or a finite-scale response is not automatically this limiting quantity.

One may report $\tilde{K}=(\pi/2)K_{R}$, whose predicted critical value is one. That rescaling preserves a physical claim about stiffness. By comparison, the reciprocal identity equals one for every positive $\xi$ without requiring a transition theory. Equal reported numbers can have different mathematical and physical grounds.

<a name="section-85-11"></a>

## 85.11 Read Each Result with Its Conditions

The examples now support a concrete comparison:

| Expression                   | Result                                      | What establishes it                                                                                               |
|------------------------------|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| $(1/\xi)\xi$                 | 1                                           | Reciprocal identity for finite positive $\xi$                                                                     |
| $m\xi_-/\ell_{\mathrm{ref}}$ | $\sqrt{c_{0}/(2u_{0})}/\ell_{\mathrm{ref}}$ | Mean-field result with a fixed external length reference and dimensionless $m$                                    |
| $m\xi_-/\ell_{\mathrm{amp}}$ | 1                                           | Model relation using $\ell_{\mathrm{amp}}=\sqrt{c_0/(2u_0)}$; independently determined coefficients permit a test |
| $\xi_{+}/\xi_{-}$            | √2                                          | Matched-distance scalar mean-field calculation                                                                    |
| $\chi_{+}/\chi_{-}$          | 2                                           | Matched-distance scalar mean-field response                                                                       |
| $K_{R}(T_{c}^{-})$           | $2/\pi$                                     | BKT stiffness-jump prediction with its physical definitions and limiting conditions                               |

A value, its interpretation, and the evidence for it are distinguishable. The quotient $\xi_{+}/\xi_{-}$ identifies a direction of comparison; its value quantifies that comparison; the model calculation establishes the stated relation within its approximation. Measurement requires its own evidence.

A finite resultant, a normalized unity, and a universal physical relation require different accounts. Connecting them requires a map that preserves the relevant operations and assumptions.

<a name="section-85-12"></a>

## 85.12 Carry the Physical Distinctions Into Comparison

Force, flow, vortices, waves, resonance, and scaling have supplied several ways in which opposing tendencies can enter a physical description. Their results depend on specified variables, couplings, boundaries, evolution laws, or limits. Conservation, cancellation, response, and normalization perform different tasks within those descriptions.

The next part turns toward movement, music, and traditions of change. Physical models can illuminate a structural comparison when the receiving domain supplies an adequate interpretation. A shared word or a common numerical value does not establish that interpretation by itself.

This leaves room for practical, philosophical, and poetic understanding alongside mathematical models. Read each practice and text on its own terms, identify the relation being compared, and carry over only the claims that the comparison supports.

Source notes

Existing notes 76–77 supply the selected scalar mean-field/Gaussian background and the qualified distinction between individual amplitudes and universal amplitude combinations. The two-sided coefficient, normalization, and measurement calculations above are developed explicitly.

\[78\] David R. Nelson and J. M. Kosterlitz, “Universal Jump in the Superfluid Density of Two-Dimensional Superfluids,” Physical Review Letters 39 (1977), 1201–1205, abstract; J. Michael Kosterlitz, Nobel Lecture slides, “Crucial predictions of our theory,” selected indexed formulas for the measured stiffness and superfluid-side limit. The symbolic relation and its conventions are used; no full-paper or experimental-data audit is claimed. <https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.39.1201> <https://www.nobelprize.org/uploads/2018/06/kosterlitz-lecture-slides.pdf>
