[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 616](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=616) · [Previous](chapter-83.md) · [Next](chapter-85.md)

# CHAPTER 84 Critical Scaling: Rates and Amplitudes

A quantity approaches zero while another grows without bound. Their product may approach a finite value. The result depends on how the two quantities approach their limits and on the coefficients accompanying those rates.

Critical scaling makes these dependencies calculable in a stated physical model and approximation. The passage from that calculation to a universal physical law requires further evidence.

<a name="section-84-1"></a>

## 84.1 Endpoint Descriptions Leave the Product Undetermined

Let $\varepsilon$ decrease to zero through positive real values. Each of the following pairs contains one vanishing and one diverging quantity:

$$
(\varepsilon,C\varepsilon^{-1}),\qquad
(\varepsilon,\varepsilon^{-1/2}),\qquad
(\varepsilon,\varepsilon^{-2}),
\qquad C>0.
$$

Their products approach $C$, zero, and positive infinity respectively. Even among finite positive results, $C$ is arbitrary. The endpoint descriptions alone therefore cannot determine the product.

For every $\varepsilon>0$ these are products of finite real numbers. Taking a limit retains the relation between the two factors along a specified approach. Substituting endpoint symbols and writing $0\times\infty$ discards that information unless an additional operation has been defined to retain it.

<a name="section-84-2"></a>

## 84.2 Cancel the Rates and Retain the Amplitudes

Suppose positive functions satisfy

$$
a(\varepsilon)=A\varepsilon^\alpha[1+o(1)],\qquad
b(\varepsilon)=B\varepsilon^{-\beta}[1+o(1)],
\qquad A,B,\alpha,\beta>0.
$$

Here $o(1)$ denotes a relative correction tending to zero. Equivalently, $a/(A\varepsilon^{\alpha})$ and $b/(B\varepsilon^{-\beta})$ approach one. Positivity makes fixed real powers unambiguous.

For any fixed real $r$,

$$
a^r b=A^rB\varepsilon^{r\alpha-\beta}[1+o(1)].
$$

The product approaches zero if $r\alpha-\beta>0$ and diverges positively if $r\alpha-\beta<0$. A finite positive limit requires

$$
r=\frac{\beta}{\alpha},\qquad
\lim_{\varepsilon\downarrow0}a^r b=A^{\beta/\alpha}B.
$$

This follows directly by multiplying the assumed forms. The exponents determine the required power; the amplitudes determine the remaining value. If either asymptotic assumption fails, this conclusion needs to be reconsidered.

<a name="section-84-3"></a>

## 84.3 Specify a Critical Approach

For a temperature-driven example, take $T_{c}>0$ and define $\varepsilon=(T_{c}-T)/T_{c}>0$ on the ordered side. Let $m$ denote the positive magnitude of a selected scalar order parameter, and let $\xi_-$ denote the connected correlation length within that phase. The subscript identifies approach from below $T_{c}$.

Assume the leading forms

$$
m\sim B\varepsilon^\beta,\qquad
\xi_-\sim\xi_0^-\varepsilon^{-\nu},\qquad
B,\xi_0^-,\beta,\nu>0.
$$

The order parameter decreases while the characteristic correlation length increases. The rate-canceling combination is

$$
m\xi_-^{\beta/\nu}
\longrightarrow B(\xi_0^-)^{\beta/\nu}.
$$

The approach holds the conjugate ordering field at zero in the chosen phase. For a bulk thermodynamic interpretation, a phase can be selected by taking the infinite-volume limit before sending a positive ordering field to zero. At zero field, a finite system with symmetric boundary conditions instead has zero signed order-parameter average. That average must not be substituted for the selected-phase $m$.

Changing the path, retaining a nonzero field, or encountering a finite system size can change the scaling problem. A diverging bulk correlation length is not a claim that a laboratory sample has unlimited extent.

<a name="section-84-4"></a>

## 84.4 Declare a Scalar Mean-Field Model

Choose a real scalar field $\varphi$ and the free-energy functional

$$
\mathcal F[\varphi]=\int d^d x\left[
\frac{c_0}{2}|\nabla\varphi|^2
-\frac{a_0\varepsilon}{2}\varphi^2
+\frac{u_0}{4}\varphi^4-h\varphi\right],
\qquad a_0,c_0,u_0>0.
$$

The integrand is an energy density. The gradient term penalizes spatial variation. The positive quartic coefficient bounds the local potential below. Set $h=0$ and work with a homogeneous minimum, then use quadratic fluctuations about that minimum to define $\xi_-$.

These are declared mean-field and Gaussian approximations. They provide a calculable example; evaluating the full interacting thermal theory would require more than minimizing this functional.\[76\]

The coefficients are held fixed in the following calculation. For a physical application, their relation to temperature, the microscopic system, and the useful approximation range must also be established.

<a name="section-84-5"></a>

## 84.5 Find the Ordered Minimum and Its Curvature

Write the homogeneous potential density as $f(\varphi)=-a_{0}\varepsilon\varphi^{2}/2+u_{0}\varphi^{4}/4$. Stationarity requires

$$
f'(m)=-a_0\varepsilon m+u_0m^3=0.
$$

For $\varepsilon>0$, the two minima are $m=\pm\sqrt{a_{0}\varepsilon/u_{0}}$. Select the positive branch. Its value and curvature are

$$
m^2=\frac{a_0\varepsilon}{u_0},\qquad
f(m)=-\frac{a_0^2\varepsilon^2}{4u_0},\qquad
f''(m)=2a_0\varepsilon>0.
$$

The stationary point at $\varphi=0$ has negative curvature $-a_{0}\varepsilon$ and is not the ordered minimum. Thus

$$
m=B\varepsilon^{1/2},\qquad
B=\sqrt{\frac{a_0}{u_0}}.
$$

The exponent is $\beta=1/2$ within this approximation. Its amplitude contains both coefficients. The two signs label symmetry-related ordered phases; choosing the magnitude avoids an unintended sign ambiguity in fractional powers.

<a name="section-84-6"></a>

## 84.6 Derive the Correlation Length from Spatial Response

Put $\varphi=m+\delta\varphi$. The quadratic free energy about the selected minimum is

$$
\mathcal F^{(2)}=\frac12\int d^d x\left[
c_0|\nabla\delta\varphi|^2+2a_0\varepsilon(\delta\varphi)^2\right].
$$

A small spatially varying conjugate field $\delta h$ produces the linear response

$$
(-c_0\nabla^2+2a_0\varepsilon)\delta\varphi=\delta h,
\qquad
\mathcal R(q)=\frac{1}{c_0q^2+2a_0\varepsilon}.
$$

Here $q$ is the wave-number magnitude. In the Gaussian thermal ensemble the connected fluctuation spectrum is proportional to $k_{B} T$ times this response, with Fourier normalization fixed consistently. Its spatial decay scale is obtained by factoring the denominator as $c_{0}(q^{2}+\xi_-^{-2})$. Therefore

$$
\xi_-^2=\frac{c_0}{2a_0\varepsilon},\qquad
\xi_-=\xi_0^-\varepsilon^{-1/2},\qquad
\xi_0^-=\sqrt{\frac{c_0}{2a_0}}.
$$

**[Result 84.6.1](chapter-84.md#section-84-6).** The mean-field correlation-length exponent is $\nu=1/2$. The factor two follows from expansion about the ordered minimum. Using the curvature at $\varphi=0$ would describe a different state and would miss this factor.

This $\xi_-$ belongs to connected fluctuations about a scalar ordered phase. It is not inferred from the unconnected correlation, which also contains the nonzero mean contribution $m^{2}$, or assigned indiscriminately to transverse fluctuations in a multicomponent theory.

<a name="section-84-7"></a>

## 84.7 Read the Finite Product

Since $\beta/\nu=1$ here, multiplication gives

$$
m\xi_-=
\sqrt{\frac{a_0\varepsilon}{u_0}}
\sqrt{\frac{c_0}{2a_0\varepsilon}}
=\sqrt{\frac{c_0}{2u_0}}.
$$

The $\varepsilon$ dependence cancels, as does $a_{0}$. The coefficients $c_{0}$ and $u_{0}$ remain. Within the truncated calculation this identity holds for every $\varepsilon>0$; its physical use remains confined to the approximation’s adequate regime.

The result exposes a useful mechanism. The order-parameter magnitude is set by the quadratic and quartic terms. The correlation length compares the spatial-gradient coefficient with the curvature at that minimum. Their product removes the shared quadratic scale while retaining the gradient-to-quartic ratio.

If the same leading forms hold only asymptotically, with vanishing relative corrections, their product approaches the displayed amplitude combination. Finite corrections at accessible temperatures need not cancel.

A simple rescaling of the approach coordinate does not change this product. If $\varepsilon'=\lambda\varepsilon$ with $\lambda>0$, the amplitudes become $B'=B\lambda^{-\beta}$ and $\xi_{0}'^-=\xi_{0}^-\lambda^{\nu}$. Hence $B'(\xi_{0}'^-)^{\beta/\nu}=B(\xi_{0}^-)^{\beta/\nu}$. Dependence on coefficients must be examined under an identified change; it cannot be inferred merely because amplitudes appear.

<!-- FIGURE_INSERT_BEGIN 55 -->

<a name="figure-55"></a>

### Figure 55. Opposite rates can cancel while amplitudes remain

<img src="../images/plate-55.svg" alt="Figure 55. Opposite rates can cancel while amplitudes remain. The full reading and scope follow this plate.">

A vanishing order parameter and a diverging correlation length can form a finite product. The exponents cancel exactly in this declared mean-field model, but not every coefficient cancels. $$ m=\sqrt{\frac{a_0}{u_0}}\,\varepsilon^{1/2},\quad \xi_-=\sqrt{\frac{c_0}{2a_0}}\,\varepsilon^{-1/2},\qquad m\xi_-=\sqrt{\frac{c_0}{2u_0}}. $$

**Reading the figure.** The plotted example takes dimensionless $\varphi$ and $a=a_0/f_*=1$, $u=u_0/f_*=1$, $c=c_0/(f_*\ell_*^2)=2$. Then $m=\sqrt\varepsilon$, $\xi_-/\ell_*=1/\sqrt\varepsilon$, and their product is $1$. Changing $u$ to $4$ halves the product; changing $c$ to $8$ doubles it.

**Scope.** Chapter 84.3–84.8: scalar mean-field and Gaussian-fluctuation approximation on the selected ordered side, with a fixed field normalization, zero conjugate field, and fixed reference units $f_*,\ell_*$. The constant is model-specific and dimensional before normalization, not a universal number.

\[Drawing: see [Figure 55](chapter-84.md#figure-55) in the PDF.\]

<!-- FIGURE_INSERT_END 55 -->

<a name="section-84-8"></a>

## 84.8 Change a Coefficient and Keep the Powers

For explicit controls, take dimensionless $\varphi$ and fix an energy-density reference $f_{*}$ and length reference $\ell_*$. Write $a=a_{0}/f_{*}$, $u=u_{0}/f_{*}$, and $c=c_{0}/(f_{*}\ell_*^{2})$. The following assigned numerical coefficients give

| $a$ | $u$ | $c$ | $m\xi_-/\ell_*$ |
|-----|-----|-----|-----------------|
| 1   | 1   | 2   | 1               |
| 4   | 1   | 2   | 1               |
| 1   | 4   | 2   | 1/2             |
| 1   | 1   | 8   | 2               |

All four cases have $\beta=\nu=1/2$. Varying $a$ alone preserves the product, whereas varying $u$ or $c$ changes it. These are calculated model instances in fixed reference units, not measurements of four materials.

A change of field convention is another identifiable transformation. If $\varphi'=s\varphi$, $s>0$, then $a_{0}'=a_{0}/s^{2}$, $c_{0}'=c_{0}/s^{2}$, and $u_{0}'=u_{0}/s^{4}$ represent the same functional in the new coordinate. The correlation length is unchanged, while $m'=sm$ and $m'\xi_-=s\,m\xi_-$. A raw product is sensitive to the order parameter’s normalization.

Dimensions also survive rate cancellation. In three dimensions, for dimensionless $\varphi$ and energy measured in joules, $a_{0}$ and $u_{0}$ have units J/m³ and $c_{0}$ has units J/m. Consequently $\sqrt{c_{0}/(2u_{0})}$ has units of length. A numerical value of one in chosen reference units does not make it a dimensionless constant.

<a name="section-84-9"></a>

## 84.9 Keep Approximation and Universality Separate

Critical exponents can be shared by systems in a specified universality class, while their individual amplitudes retain microscopic scale factors. Some amplitude combinations can also be universal when the required factors cancel. Establishing that claim requires the relevant class, observables, conventions, and scaling regime.\[77\]

Our coefficient controls establish the dependence of this particular raw product within the stipulated model. They do not disprove universal amplitude ratios, and they do not establish a universal value for this product across materials.

The scalar mean-field calculation also has a restricted physical reach. For short-range Ising-type criticality below the upper critical dimension four, fluctuations can invalidate its asymptotic predictions near the transition; the marginal four-dimensional case requires attention to logarithmic corrections. Representative three-dimensional Ising values $\beta\approx0.326$ and $\nu\approx0.630$ illustrate the difference from 1/2.\[76\]

With those representative values, $\beta/\nu\approx0.517$. Under the corresponding assumed power laws, $m\xi_-$ itself scales approximately as $\varepsilon^{-0.304}$; the rate-canceling combination instead uses $\xi_-^{\beta/\nu}$. A mean-field exponent equality must not be carried unchanged into another regime.

Likewise, positive curvature identifies a local free-energy minimum. It does not by itself supply a kinetic law, a relaxation rate, or stability under every driving and perturbation protocol. Those questions need dynamics and boundary conditions.

<a name="section-84-10"></a>

## 84.10 Extend the Calculation Beyond Powers

Canceling powers is insufficient if a further singular factor remains. For example,

$$
\varepsilon\left[\varepsilon^{-1}\log(1/\varepsilon)\right]
=\log(1/\varepsilon)\longrightarrow+\infty.
$$

A useful conditional extension considers a finite collection of positive quantities, expressed in fixed reference units, with

$$
Q_i=A_i\exp(b_i/\sqrt\varepsilon)\,
\varepsilon^{p_i}[\log(1/\varepsilon)]^{\ell_i}[1+o(1)],
\qquad A_i>0.
$$

Take $\varepsilon$ sufficiently small that all logarithms are defined, and fix real weights $w_{i}$. For $P=\prod Q_{i}^{w_i}$, logarithms give

$$
\log P=\sum_iw_i\log A_i
+\frac{b\cdot w}{\sqrt\varepsilon}
+(p\cdot w)\log\varepsilon
+(\ell\cdot w)\log\log(1/\varepsilon)+o(1).
$$

The three displayed divergent scales have different asymptotic orders. Under these assumptions, a finite positive limit exists precisely when

$$
b\cdot w=0,\qquad p\cdot w=0,\qquad\ell\cdot w=0.
$$

The remaining limit is $\prod A_{i}^{w_i}$. A nonzero coefficient on the largest surviving divergent scale prevents such a limit. Thus each independent singular rate needs its own cancellation condition.

This is a method for the stated family, rather than an exhaustive taxonomy of transitions or singularities. Oscillatory factors, other asymptotic hierarchies, multiple approach parameters, or corrections that fail to vanish require an expanded analysis. Parameter dependence of the remaining amplitudes is a further question even after every displayed rate cancels.

<a name="section-84-11"></a>

## 84.11 Boundary Values and the Laws of an Operation

The scaling calculation concerns functions and their limits. An operation on newly added boundary values requires a declared carrier and laws; it cannot simply inherit every interior calculation.

One constraint is immediate. In an ordinary ring, distributivity and additive cancellation imply

$$
0\Omega=(0+0)\Omega=0\Omega+0\Omega
\quad\Longrightarrow\quad0\Omega=0.
$$

Adjoining a proposed $\Omega$ while retaining those laws cannot also give $0\Omega=1$ in a nontrivial ring. Such a proposal must change an assumption, use a distinct typed operation, or accept the trivial collapse $0=1$. The precise choice determines what subsequent deductions are available.

An ordered non-Archimedean field offers another explicit possibility: a positive nonzero infinitesimal $\eta$ can have an infinite reciprocal $H$, with $\eta H=1$. Here $\eta$ is not zero. This construction and an asymptotic product answer different formal questions; neither silently supplies a literal ordinary-ring zero with a multiplicative inverse.

The physical example establishes the stated rate and amplitude relation. Applying that result in another algebra requires a correspondence that preserves the relevant operations.

<a name="section-84-12"></a>

## 84.12 State What Has Been Established

The following descriptions ask different questions:

| Description              | Required claim                                                                                    |
|--------------------------|---------------------------------------------------------------------------------------------------|
| Finite positive limit    | The specified approach yields a value strictly between zero and infinity                          |
| Normalized value         | A declared reference or convention fixes the reported scale                                       |
| Invariant under a change | An identified transformation leaves the quantity unchanged                                        |
| Universal within a class | The stated physical class shares the value after the required conventions and factors are handled |
| Dynamically stable       | A specified evolution retains or restores the relevant state under specified perturbations        |

The model product is finite and independent of $\varepsilon$ and $a_{0}$ in its stated calculation. It changes under the displayed variations of $u_{0}$, $c_{0}$, and field normalization. No kinetic law has been supplied. These facts locate its achievement precisely.

Critical scaling turns the zero–infinity intuition into a productive sequence of questions: which observables, along which approach, with which rates, amplitudes, and approximation? Once the rates cancel, the remaining coefficients become part of the result to understand. Ratios and normalization provide the next tools for examining which dependencies can be removed and what physical meaning survives.

Source notes

\[76\] David Tong, Statistical Field Theory, selected §§1.2.3–1.3 and §§2.2–2.2.4: mean-field scope, scalar Landau–Ginzburg free energy, quadratic fluctuations, correlation length, and the Ginzburg criterion. The coefficient-specific calculation above is developed explicitly for the declared model. <https://www.damtp.cam.ac.uk/user/tong/sft/sfthtml/S1.html> <https://www.damtp.cam.ac.uk/user/tong/sft/sfthtml/S2.html>

\[77\] Andrea Pelissetto and Ettore Vicari, “Critical Phenomena and Renormalization-Group Theory,” Physics Reports 368 (2002), 549–727, selected §1.3 discussion of exponents, nonuniversal amplitudes, and universal amplitude combinations. No exhaustive review or new precision estimate is claimed. <https://arxiv.org/abs/cond-mat/0012164> <https://arxiv.org/html/cond-mat/0012164v6>
