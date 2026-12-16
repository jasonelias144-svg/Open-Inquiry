/-
A Mathematical Theory of Opposites, Lean companion. Chapter 20, Section 20.7:
rates at an endpoint, error bounds, and `0·Ω` in a ring.
-/
import Mathlib

namespace AMTO

open Filter Topology

/-- Result 20.7.2. If `|u|, |v| ≤ δ` then `|u + v + uv| ≤ 2δ + δ²`; and with
`a = Aε^α(1+u)`, `b = Bε^{-α}(1+v)` one has `ab/(AB) - 1 = u + v + uv`. -/
theorem result_20_7_2 (u v δ : ℝ) (hu : |u| ≤ δ) (hv : |v| ≤ δ) :
    |u + v + u * v| ≤ 2 * δ + δ ^ 2 := by
  have hδ : 0 ≤ δ := le_trans (abs_nonneg u) hu
  calc |u + v + u * v| ≤ |u| + |v| + |u| * |v| := by
        rw [← abs_mul]; exact (abs_add_le _ _).trans (by gcongr; exact abs_add_le _ _)
    _ ≤ δ + δ + δ * δ := by gcongr
    _ = 2 * δ + δ ^ 2 := by ring

theorem result_20_7_2_identity (A B ε α u v : ℝ) (hA : A ≠ 0) (hB : B ≠ 0) (hε : 0 < ε) :
    (A * ε ^ α * (1 + u)) * (B * ε ^ (-α) * (1 + v)) / (A * B) - 1 = u + v + u * v := by
  have h1 : ε ^ α * ε ^ (-α) = 1 := by
    rw [← Real.rpow_add hε, add_neg_cancel, Real.rpow_zero]
  have e : (A * ε ^ α * (1 + u)) * (B * ε ^ (-α) * (1 + v))
      = (A * B) * ((ε ^ α * ε ^ (-α)) * ((1 + u) * (1 + v))) := by ring
  rw [e, h1, one_mul, mul_div_cancel_left₀ _ (mul_ne_zero hA hB)]
  ring

/-- Result 20.7.3. In any ring, distributivity and additive cancellation force `0 · Ω = 0`. -/
theorem result_20_7_3 {R : Type*} [Ring R] (Ω : R) : 0 * Ω = 0 := by
  have h : 0 * Ω = 0 * Ω + 0 * Ω := by rw [← add_mul, add_zero]
  have := congrArg (fun t => t - 0 * Ω) h
  simpa using this.symm

end AMTO
