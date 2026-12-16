/-
A Mathematical Theory of Opposites, Lean companion. Chapter 27: reciprocal maps,
midpoints, means.
-/
import Mathlib

namespace AMTO

open Real

/-- `R_K(x) = K/x` (Definition 18.5.1). -/
noncomputable def RK (K x : ℝ) : ℝ := K / x

/-- Result 27.3.1. For `K = ab` with `a, b > 0`: `R_K` exchanges `a` and `b`; its positive
fixed point is `√K`; on nonzero reals `-√K` is a second fixed point; in logarithmic
coordinates it is `y ↦ log K - y`; and `(2,8)`, `(1,16)`, `(4,4)` all give `K = 16`. -/
theorem result_27_3_1 (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    RK (a * b) a = b ∧ RK (a * b) b = a ∧
    (∀ x, 0 < x → (RK (a * b) x = x ↔ x = √(a * b))) ∧
    RK (a * b) (-√(a * b)) = -√(a * b) ∧
    (∀ y, Real.log (RK (a * b) (Real.exp y)) = Real.log (a * b) - y) ∧
    ((2:ℝ) * 8 = 16 ∧ (1:ℝ) * 16 = 16 ∧ (4:ℝ) * 4 = 16) := by
  have hK : 0 < a * b := by positivity
  have hs : 0 < √(a * b) := Real.sqrt_pos.2 hK
  refine ⟨?_, ?_, ?_, ?_, ?_, by norm_num⟩
  · unfold RK; field_simp
  · unfold RK; field_simp
  · intro x hx; unfold RK
    constructor
    · intro h
      have : x ^ 2 = a * b := by field_simp at h; nlinarith
      rw [← this, Real.sqrt_sq hx.le]
    · intro h; rw [h, div_eq_iff hs.ne', ← sq, Real.sq_sqrt hK.le]
  · unfold RK
    rw [div_neg, neg_inj, div_eq_iff hs.ne', ← sq, Real.sq_sqrt hK.le]
  · intro y; unfold RK
    rw [Real.log_div hK.ne' (Real.exp_pos y).ne', Real.log_exp]

/-- Result 27.4.1, ordinary distance: the unique metric midpoint of `a` and `b` is `(a+b)/2`. -/
theorem result_27_4_1_lin (a b m : ℝ) :
    (|a - m| = |a - b| / 2 ∧ |m - b| = |a - b| / 2) ↔ m = (a + b) / 2 := by
  constructor
  · rintro ⟨h1, h2⟩
    rcases le_total a b with hab | hab
    · rw [abs_of_nonpos (by linarith : a - b ≤ 0)] at h1 h2
      rcases abs_cases (a - m) with ⟨h, -⟩ | ⟨h, -⟩ <;>
      rcases abs_cases (m - b) with ⟨h', -⟩ | ⟨h', -⟩ <;> linarith
    · rw [abs_of_nonneg (by linarith : 0 ≤ a - b)] at h1 h2
      rcases abs_cases (a - m) with ⟨h, -⟩ | ⟨h, -⟩ <;>
      rcases abs_cases (m - b) with ⟨h', -⟩ | ⟨h', -⟩ <;> linarith
  · rintro rfl
    constructor
    · rw [show a - (a + b) / 2 = (a - b) / 2 by ring, abs_div, abs_two]
    · rw [show (a + b) / 2 - b = (a - b) / 2 by ring, abs_div, abs_two]

/-- Result 27.4.1, logarithmic distance `|log x - log y|` on positive reals: the unique
midpoint is `√(ab)`. -/
theorem result_27_4_1_log (a b m : ℝ) (ha : 0 < a) (hb : 0 < b) (hm : 0 < m) :
    (|log a - log m| = |log a - log b| / 2 ∧ |log m - log b| = |log a - log b| / 2) ↔
      m = √(a * b) := by
  have key := result_27_4_1_lin (log a) (log b) (log m)
  have hsq : log √(a * b) = (log a + log b) / 2 := by
    rw [Real.log_sqrt (by positivity), Real.log_mul ha.ne' hb.ne']
  rw [key]
  constructor
  · intro h
    have : log m = log √(a * b) := by rw [hsq, h]
    exact Real.log_injOn_pos (Set.mem_Ioi.2 hm) (Set.mem_Ioi.2 (Real.sqrt_pos.2 (by positivity))) this
  · rintro rfl; exact hsq

/-- The table and remarks under 27.4.1: for 2 and 8 the ordinary midpoint is 5 (distances
3, 3) and the logarithmic midpoint is 4 (distances `log 2`, `log 2`); `R_16` preserves
logarithmic distance but sends the pair (2,4), 2 apart, to (8,4), 4 apart. -/
theorem result_27_4_1_example :
    (2 + 8) / 2 = (5:ℝ) ∧ |(2:ℝ) - 5| = 3 ∧ |(5:ℝ) - 8| = 3 ∧ √((2:ℝ) * 8) = 4 ∧
    log 4 - log 2 = log (2:ℝ) ∧ log 8 - log 4 = log (2:ℝ) ∧
    (∀ x y : ℝ, 0 < x → 0 < y → |log (RK 16 x) - log (RK 16 y)| = |log x - log y|) ∧
    RK 16 2 = 8 ∧ RK 16 4 = 4 ∧ |(2:ℝ) - 4| = 2 ∧ |(8:ℝ) - 4| = 4 := by
  refine ⟨by norm_num, by norm_num [abs_of_neg], by norm_num [abs_of_neg], ?_, ?_, ?_, ?_,
    by norm_num [RK], by norm_num [RK], by norm_num [abs_of_neg], by norm_num⟩
  · rw [show (2:ℝ) * 8 = 4 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  · rw [← Real.log_div (by norm_num) (by norm_num)]; norm_num
  · rw [← Real.log_div (by norm_num) (by norm_num)]; norm_num
  · intro x y hx hy
    unfold RK
    rw [Real.log_div (by norm_num) hx.ne', Real.log_div (by norm_num) hy.ne']
    rw [show log 16 - log x - (log 16 - log y) = -(log x - log y) by ring, abs_neg]

/-- Result 27.5.1. `(a+b)/2 - √(ab) = (√a - √b)²/2 ≥ 0`, with equality exactly when `a = b`;
and `R_K(m e^u) = m e^{-u}` for `m = √K`. -/
theorem result_27_5_1 (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (a + b) / 2 - √(a * b) = (√a - √b) ^ 2 / 2 ∧ 0 ≤ (a + b) / 2 - √(a * b) ∧
    ((a + b) / 2 - √(a * b) = 0 ↔ a = b) := by
  have e : (a + b) / 2 - √(a * b) = (√a - √b) ^ 2 / 2 := by
    rw [Real.sqrt_mul ha]
    nlinarith [Real.sq_sqrt ha, Real.sq_sqrt hb]
  refine ⟨e, by rw [e]; positivity, ?_⟩
  rw [e]
  constructor
  · intro h
    have : √a = √b := by nlinarith [sq_nonneg (√a - √b)]
    rw [← Real.sq_sqrt ha, ← Real.sq_sqrt hb, this]
  · rintro rfl; simp

theorem result_27_5_1_partner (K u : ℝ) (hK : 0 < K) :
    RK K (√K * Real.exp u) = √K * Real.exp (-u) := by
  have hs : 0 < √K := Real.sqrt_pos.2 hK
  unfold RK
  rw [Real.exp_neg]
  field_simp
  rw [Real.sq_sqrt hK.le]

/-- Result 27.7.1. On positive inputs, `R_K` and `R_J` (with `K, J > 0`) commute exactly when
`K = J`, and then their composite is the identity; every positive scaling `x ↦ s x` is
`R_s ∘ R_1`. -/
theorem result_27_7_1 (K J : ℝ) (hK : 0 < K) (hJ : 0 < J) :
    ((∀ x, 0 < x → RK K (RK J x) = RK J (RK K x)) ↔ K = J) ∧
    (K = J → ∀ x, 0 < x → RK K (RK J x) = x) ∧
    (∀ s x : ℝ, 0 < x → RK s (RK 1 x) = s * x) := by
  refine ⟨⟨fun h => ?_, fun h x hx => by rw [h]⟩, ?_, ?_⟩
  · have h1 := h 1 one_pos
    unfold RK at h1
    field_simp at h1
    nlinarith [h1]
  · rintro rfl x hx; unfold RK; field_simp
  · intro s x hx; unfold RK; field_simp

end AMTO
