/-
A Mathematical Theory of Opposites, Lean companion. Chapters 78 to 80: the two-body atom,
its ground state, plane Poiseuille flow, and the dissipation variational principles.
-/
import Mathlib

namespace AMTO

open Real MeasureTheory intervalIntegral

/-- Result 78.2.2. With `M = mₑ + mₚ`, `μ = mₑmₚ/M`, `P = pₑ + pₚ` and `p = (mₚpₑ - mₑpₚ)/M`
(each Cartesian component), the kinetic terms separate:
`pₑ²/2mₑ + pₚ²/2mₚ = P²/2M + p²/2μ`, and `1/μ = 1/mₑ + 1/mₚ`. -/
theorem result_78_2_2 (me mp pe pp : ℝ) (he : 0 < me) (hp : 0 < mp) :
    pe ^ 2 / (2 * me) + pp ^ 2 / (2 * mp)
      = (pe + pp) ^ 2 / (2 * (me + mp)) + ((mp * pe - me * pp) / (me + mp)) ^ 2 / (2 * (me * mp / (me + mp))) ∧
    1 / (me * mp / (me + mp)) = 1 / me + 1 / mp := by
  have hM : 0 < me + mp := by linarith
  constructor
  · field_simp; ring
  · field_simp; ring

/-- Result 78.2.2. The finite-mass length `a_H = ħ²/(μκ) = a₀ (1 + mₑ/mₚ)` with
`a₀ = ħ²/(mₑκ)`. -/
theorem result_78_2_2_length (ħ κ me mp : ℝ) (hκ : 0 < κ) (he : 0 < me) (hp : 0 < mp) :
    ħ ^ 2 / ((me * mp / (me + mp)) * κ) = ħ ^ 2 / (me * κ) * (1 + me / mp) := by
  have hM : 0 < me + mp := by linarith
  field_simp
  ring

/-- Section 78.4: within the exponential family, `E(a)/|E₁| + 1 = 1/s² - 2/s + 1 = (s - 1)²/s²`
with `s = a/a_H`. -/
theorem section_78_4_family (s : ℝ) (hs : 0 < s) : 1 / s ^ 2 - 2 / s + 1 = (s - 1) ^ 2 / s ^ 2 := by
  field_simp; ring

/-- Result 78.5.1, the eigenvalue check. For `r > 0` and `f(r) = e^{-r/a}`,
`f'' + (2/r) f' = (a⁻² - 2/(a r)) f` (the Laplacian of a radial function); at `a = a_H = ħ²/(μκ)`
the `1/r` terms cancel and `H ψ = E₁ ψ` with `E₁ = -μκ²/(2ħ²)`. -/
theorem result_78_5_1_radial (a r : ℝ) (ha : 0 < a) (hr : 0 < r) :
    HasDerivAt (fun x => Real.exp (-x / a)) (-(1 / a) * Real.exp (-r / a)) r ∧
    HasDerivAt (fun x => -(1 / a) * Real.exp (-x / a)) ((1 / a ^ 2) * Real.exp (-r / a)) r ∧
    (1 / a ^ 2) * Real.exp (-r / a) + (2 / r) * (-(1 / a) * Real.exp (-r / a))
      = (1 / a ^ 2 - 2 / (a * r)) * Real.exp (-r / a) := by
  have h1 : HasDerivAt (fun x => Real.exp (-x / a)) (-(1 / a) * Real.exp (-r / a)) r := by
    have := ((hasDerivAt_id r).neg.div_const a).exp
    simp only [Pi.neg_apply, id] at this
    convert this using 1; ring
  refine ⟨h1, ?_, ?_⟩
  · have := h1.const_mul (-(1 / a))
    convert this using 1; field_simp
  · field_simp; ring

theorem result_78_5_1_eigen (ħ μ κ r : ℝ) (hħ : 0 < ħ) (hμ : 0 < μ) (hκ : 0 < κ) (hr : 0 < r) :
    let a := ħ ^ 2 / (μ * κ); -(ħ ^ 2 / (2 * μ)) * (1 / a ^ 2 - 2 / (a * r)) - κ / r = -(μ * κ ^ 2 / (2 * ħ ^ 2)) := by
  intro a
  simp only [a]
  field_simp
  ring

/-- Result 79.9.1. The only profile with `μU'' = -G` on the channel and `U(±h) = 0` is the plane
Poiseuille profile `U(y) = (G/(2μ))(h² - y²)`, with centre speed `U₀ = Gh²/(2μ)`. -/
theorem result_79_9_1 (G μ h : ℝ) (hμ : 0 < μ) (U U' : ℝ → ℝ)
    (hU : ∀ y, HasDerivAt U (U' y) y) (hU' : ∀ y, HasDerivAt U' (-G / μ) y)
    (hh : U h = 0) (hmh : U (-h) = 0) (hh0 : h ≠ 0) :
    ∀ y, U y = G / (2 * μ) * (h ^ 2 - y ^ 2) := by
  set W : ℝ → ℝ := fun y => U y - G / (2 * μ) * (h ^ 2 - y ^ 2) with hW
  have hW' : ∀ y, HasDerivAt W (U' y + G / μ * y) y := by
    intro y
    have := (hU y).sub (((hasDerivAt_pow 2 y).const_sub (h ^ 2)).const_mul (G / (2 * μ)))
    convert this using 1; field_simp; ring
  have hW'' : ∀ y, HasDerivAt (fun y => U' y + G / μ * y) 0 y := by
    intro y
    have := (hU' y).add ((hasDerivAt_id y).const_mul (G / μ))
    simp only [id, mul_one] at this
    convert this using 1; ring
  -- W' is constant, so W is affine
  have hc : ∀ y, U' y + G / μ * y = U' 0 + G / μ * 0 := fun y =>
    is_const_of_deriv_eq_zero (fun y => (hW'' y).differentiableAt) (fun y => (hW'' y).deriv) y 0
  set k := U' 0 with hk
  have haff : ∀ y, W y = W 0 + k * y := by
    intro y
    have hlin : ∀ y, HasDerivAt (fun y => W y - k * y) 0 y := by
      intro y
      have h1 : HasDerivAt (fun y => k * y) k y := by simpa using (hasDerivAt_id y).const_mul k
      have := (hW' y).sub h1
      convert this using 1; rw [hc y]; simp [hk]
    have := is_const_of_deriv_eq_zero (fun y => (hlin y).differentiableAt) (fun y => (hlin y).deriv) y 0
    simp at this; linarith
  have hWh : W h = 0 := by simp [hW, hh]
  have hWmh : W (-h) = 0 := by simp [hW, hmh]
  have h1 := haff h
  have h2 := haff (-h)
  have hk0 : k = 0 := by
    have : 2 * k * h = 0 := by linarith
    rcases mul_eq_zero.1 this with h3 | h3
    · linarith
    · exact absurd h3 hh0
  have hW0 : W 0 = 0 := by rw [hk0] at h1; linarith
  intro y
  have := haff y
  rw [hW0, hk0, zero_mul, add_zero] at this
  simp only [hW] at this
  linarith

/-- Result 80.5.2. For the channel, `φ = μ (U')² = G² y²/μ`, and the dissipation per unit length
and width is `∫_{-h}^{h} φ = 2G²h³/(3μ) = G J` with flux `J = ∫ U = 2Gh³/(3μ)`. -/
theorem result_80_5_2 (G μ h : ℝ) (hμ : 0 < μ) :
    (∀ y, μ * (-(G / μ) * y) ^ 2 = G ^ 2 * y ^ 2 / μ) ∧
    ∫ y in (-h)..h, G ^ 2 * y ^ 2 / μ = 2 * G ^ 2 * h ^ 3 / (3 * μ) ∧
    ∫ y in (-h)..h, G / (2 * μ) * (h ^ 2 - y ^ 2) = 2 * G * h ^ 3 / (3 * μ) ∧
    2 * G ^ 2 * h ^ 3 / (3 * μ) = G * (2 * G * h ^ 3 / (3 * μ)) := by
  refine ⟨fun y => by field_simp, ?_, ?_, by ring⟩
  · simp_rw [mul_div_assoc]
    rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_div, integral_pow]
    field_simp; ring
  · rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_sub intervalIntegrable_const
      (by exact (continuous_pow 2).intervalIntegrable _ _), intervalIntegral.integral_const,
      integral_pow]
    simp; field_simp; ring

/-- Result 80.8.1. At fixed flux, every admissible variation `η` (zero at both walls, zero net
flux) adds exactly `∫ (η')²`: `∫ (U' + η')² = ∫ (U')² + ∫ (η')²` for `U' = -2cy`, so the
parabola minimizes the dissipation globally; its value is `D_min = 3μJ²/(2h³)`. -/
theorem result_80_8_1 (c h : ℝ) (η η' : ℝ → ℝ)
    (hη : ∀ y ∈ Set.uIcc (-h) h, HasDerivAt η (η' y) y)
    (hη'i : IntervalIntegrable η' volume (-h) h)
    (hη'2 : IntervalIntegrable (fun y => η' y ^ 2) volume (-h) h)
    (hηi : IntervalIntegrable η volume (-h) h)
    (hend : η h = 0 ∧ η (-h) = 0) (hflux : ∫ y in (-h)..h, η y = 0) :
    ∫ y in (-h)..h, (-2 * c * y + η' y) ^ 2
      = (∫ y in (-h)..h, (-2 * c * y) ^ 2) + ∫ y in (-h)..h, η' y ^ 2 := by
  have hu : ∀ y ∈ Set.uIcc (-h) h, HasDerivAt (fun y => -2 * c * y) (-2 * c) y := fun y _ => by
    simpa using (hasDerivAt_id y).const_mul (-2 * c)
  have hcross : ∫ y in (-h)..h, (-2 * c * y) * η' y = 0 := by
    rw [integral_mul_deriv_eq_deriv_mul hu hη intervalIntegrable_const hη'i, hend.1, hend.2,
      intervalIntegral.integral_const_mul, hflux]
    ring
  have hi1 : IntervalIntegrable (fun y => (-2 * c * y) ^ 2) volume (-h) h :=
    (by fun_prop : Continuous fun y : ℝ => (-2 * c * y) ^ 2).intervalIntegrable _ _
  have hi2 : IntervalIntegrable (fun y => 2 * ((-2 * c * y) * η' y)) volume (-h) h :=
    (hη'i.continuousOn_mul (by fun_prop : Continuous fun y : ℝ => -2 * c * y).continuousOn).const_mul 2
  have hexp : ∀ y, (-2 * c * y + η' y) ^ 2 = (-2 * c * y) ^ 2 + 2 * ((-2 * c * y) * η' y) + η' y ^ 2 :=
    fun y => by ring
  simp_rw [hexp]
  rw [intervalIntegral.integral_add (hi1.add hi2) hη'2, intervalIntegral.integral_add hi1 hi2,
    intervalIntegral.integral_const_mul, hcross]
  ring

theorem result_80_8_1_value (μ J h : ℝ) (hh : 0 < h) :
    let c := 3 * J / (4 * h ^ 3)
    (∫ y in (-h)..h, c * (h ^ 2 - y ^ 2) = J) ∧
    μ * ∫ y in (-h)..h, (-2 * c * y) ^ 2 = 3 * μ * J ^ 2 / (2 * h ^ 3) := by
  intro c
  constructor
  · rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_sub intervalIntegrable_const
      (by exact (continuous_pow 2).intervalIntegrable _ _), intervalIntegral.integral_const,
      integral_pow]
    simp only [c]; simp; field_simp; ring
  · simp_rw [mul_pow]
    rw [intervalIntegral.integral_const_mul, integral_pow]
    simp only [c]; field_simp; ring

/-- Result 80.10.1. At fixed drive `G`, for `F[w] = (μ/2)∫(w')² - G∫w`, every wall-zero variation
`η` of the profile with `μU' = -G y` adds exactly `(μ/2)∫(η')²`. -/
theorem result_80_10_1 (G μ h : ℝ) (hμ : 0 < μ) (η η' : ℝ → ℝ)
    (hη : ∀ y ∈ Set.uIcc (-h) h, HasDerivAt η (η' y) y)
    (hη'i : IntervalIntegrable η' volume (-h) h)
    (hη'2 : IntervalIntegrable (fun y => η' y ^ 2) volume (-h) h)
    (hηi : IntervalIntegrable η volume (-h) h) (hend : η h = 0 ∧ η (-h) = 0) :
    (μ / 2 * ∫ y in (-h)..h, (-(G / μ) * y + η' y) ^ 2) - G * ∫ y in (-h)..h, (G / (2 * μ) * (h ^ 2 - y ^ 2) + η y)
      = ((μ / 2 * ∫ y in (-h)..h, (-(G / μ) * y) ^ 2) - G * ∫ y in (-h)..h, G / (2 * μ) * (h ^ 2 - y ^ 2))
        + μ / 2 * ∫ y in (-h)..h, η' y ^ 2 := by
  have hu : ∀ y ∈ Set.uIcc (-h) h, HasDerivAt (fun y => -(G / μ) * y) (-(G / μ)) y := fun y _ => by
    simpa using (hasDerivAt_id y).const_mul (-(G / μ))
  have hcross : ∫ y in (-h)..h, (-(G / μ) * y) * η' y = (G / μ) * ∫ y in (-h)..h, η y := by
    rw [integral_mul_deriv_eq_deriv_mul hu hη intervalIntegrable_const hη'i, hend.1, hend.2,
      intervalIntegral.integral_const_mul]
    ring
  have hi1 : IntervalIntegrable (fun y => (-(G / μ) * y) ^ 2) volume (-h) h :=
    (by fun_prop : Continuous fun y : ℝ => (-(G / μ) * y) ^ 2).intervalIntegrable _ _
  have hi2 : IntervalIntegrable (fun y => 2 * ((-(G / μ) * y) * η' y)) volume (-h) h :=
    (hη'i.continuousOn_mul (by fun_prop : Continuous fun y : ℝ => -(G / μ) * y).continuousOn).const_mul 2
  have hiU : IntervalIntegrable (fun y => G / (2 * μ) * (h ^ 2 - y ^ 2)) volume (-h) h :=
    (by fun_prop : Continuous fun y : ℝ => G / (2 * μ) * (h ^ 2 - y ^ 2)).intervalIntegrable _ _
  have hexp : ∀ y, (-(G / μ) * y + η' y) ^ 2
      = (-(G / μ) * y) ^ 2 + 2 * ((-(G / μ) * y) * η' y) + η' y ^ 2 := fun y => by ring
  simp_rw [hexp]
  rw [intervalIntegral.integral_add (hi1.add hi2) hη'2, intervalIntegral.integral_add hi1 hi2,
    intervalIntegral.integral_const_mul, hcross, intervalIntegral.integral_add hiU hηi]
  field_simp
  ring

/-- Result 80.10.1, the table. With `J = 2Gh³/(3μ)` and `D = 2G²h³/(3μ) = 3μJ²/(2h³)`: doubling
`h` at fixed `G` multiplies `J` and `D` by 8; at fixed `J` it divides `G` and `D` by 8; doubling
`μ` at fixed `G` divides `J` and `D` by 2; at fixed `J` it multiplies `G` and `D` by 2. -/
theorem result_80_10_1_table (G μ h J : ℝ) (hμ : 0 < μ) (hh : 0 < h) :
    let Jf := fun G μ h : ℝ => 2 * G * h ^ 3 / (3 * μ)
    let Df := fun G μ h : ℝ => 2 * G ^ 2 * h ^ 3 / (3 * μ)
    let Gf := fun J μ h : ℝ => 3 * μ * J / (2 * h ^ 3)
    let DJ := fun J μ h : ℝ => 3 * μ * J ^ 2 / (2 * h ^ 3)
    Jf G μ (2 * h) = 8 * Jf G μ h ∧ Df G μ (2 * h) = 8 * Df G μ h ∧
    Gf J μ (2 * h) = Gf J μ h / 8 ∧ DJ J μ (2 * h) = DJ J μ h / 8 ∧
    Jf G (2 * μ) h = Jf G μ h / 2 ∧ Df G (2 * μ) h = Df G μ h / 2 ∧
    Gf J (2 * μ) h = 2 * Gf J μ h ∧ DJ J (2 * μ) h = 2 * DJ J μ h ∧
    Df G μ h = DJ (Jf G μ h) μ h := by
  intro Jf Df Gf DJ
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> simp only [Jf, Df, Gf, DJ] <;> field_simp <;> ring

end AMTO
