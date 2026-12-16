/-
A Mathematical Theory of Opposites, Lean companion. Chapter 18: reciprocal maps and
coordinate changes.
-/
import Mathlib

namespace AMTO

open Real

/-- The reciprocal map of Definition 18.5.1, `R_K(x) = K/x` with `K = ab`. -/
noncomputable def recip (a b x : ℝ) : ℝ := a * b / x

/-- Result 18.5.2. For positive `a, b`: `R_K` with `K = ab` exchanges `a` and `b`, undoes itself on
positive inputs, has the unique positive fixed point `√(ab)`, and in logarithmic
coordinates is the reflection `y ↦ ln(ab) - y`. -/
theorem result_18_5_2 (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    recip a b a = b ∧ recip a b b = a ∧
    (∀ x, 0 < x → recip a b (recip a b x) = x) ∧
    (∀ x, 0 < x → (recip a b x = x ↔ x = √(a * b))) ∧
    (∀ y, Real.log (recip a b (Real.exp y)) = Real.log (a * b) - y) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · unfold recip; field_simp
  · unfold recip; field_simp
  · intro x hx; unfold recip; field_simp
  · intro x hx
    unfold recip
    constructor
    · intro h
      have hx2 : x ^ 2 = a * b := by
        field_simp at h; nlinarith [h]
      rw [← hx2, Real.sqrt_sq hx.le]
    · intro h
      have hab : 0 ≤ a * b := by positivity
      rw [h, div_eq_iff (by positivity), ← sq, Real.sq_sqrt hab]
  · intro y
    unfold recip
    rw [Real.log_div (by positivity) (Real.exp_pos y).ne', Real.log_exp]

/-- The example after Result 18.5.2: for `a = 2, b = 8` the fixed point is 4, while the
arithmetic midpoint is 5. -/
theorem result_18_5_2_example : √((2:ℝ) * 8) = 4 ∧ ((2:ℝ) + 8) / 2 = 5 := by
  constructor
  · rw [show (2:ℝ) * 8 = 4 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  · norm_num

/-- Result 18.7.1. Under the coordinate change `x' = αx + β` (`α ≠ 0`), the reflection
`x ↦ -x` becomes `x' ↦ 2β - x'`; it equals `x' ↦ -x'` only when `β = 0`. -/
theorem result_18_7_1 (α β : ℝ) (hα : α ≠ 0) :
    (∀ x, α * (-x) + β = 2 * β - (α * x + β)) ∧
    ((∀ x', 2 * β - x' = -x') ↔ β = 0) := by
  constructor
  · intro x; ring
  · constructor
    · intro h; have := h 0; linarith
    · rintro rfl x'; ring

end AMTO
