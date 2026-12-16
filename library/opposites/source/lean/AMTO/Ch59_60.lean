/-
A Mathematical Theory of Opposites, Lean companion. Chapters 59 and 60: the age of applied
information, and a minimum-effort transfer.
-/
import Mathlib

namespace AMTO

open Real MeasureTheory intervalIntegral Set

/-- Result 59.8.1. Acquisitions at times `k·Tₛ` (`k = 0, 1, 2, ...`), each applied after the
fixed latency `L`. At any time `t ≥ L`, the most recently applied sample is
`k = ⌊(t - L)/Tₛ⌋`: it has been applied (`k Tₛ + L ≤ t`) and the next has not
(`t < (k+1) Tₛ + L`), and its age `t - k Tₛ` lies in `[L, L + Tₛ)`. Every age in that range
occurs. -/
theorem result_59_8_1 {Ts L : ℝ} (hTs : 0 < Ts) (hL : 0 ≤ L) :
    (∀ t, L ≤ t →
      let k := ⌊(t - L) / Ts⌋
      0 ≤ k ∧ (k : ℝ) * Ts + L ≤ t ∧ t < ((k : ℝ) + 1) * Ts + L ∧
        L ≤ t - k * Ts ∧ t - k * Ts < L + Ts) ∧
    (∀ a, L ≤ a → a < L + Ts → ∃ t, L ≤ t ∧ t - ⌊(t - L) / Ts⌋ * Ts = a) := by
  constructor
  · intro t ht
    have h1 := Int.floor_le ((t - L) / Ts)
    have h2 := Int.lt_floor_add_one ((t - L) / Ts)
    have h0 : (0 : ℝ) ≤ (t - L) / Ts := div_nonneg (by linarith) hTs.le
    have hk0 : 0 ≤ ⌊(t - L) / Ts⌋ := Int.floor_nonneg.2 h0
    rw [le_div_iff₀ hTs] at h1
    rw [div_lt_iff₀ hTs] at h2
    refine ⟨hk0, by linarith, by linarith, by linarith, by linarith⟩
  · intro a ha1 ha2
    refine ⟨a, ha1, ?_⟩
    have : ⌊(a - L) / Ts⌋ = 0 := by
      rw [Int.floor_eq_iff]
      constructor
      · simp only [Int.cast_zero]; exact div_nonneg (by linarith) hTs.le
      · rw [div_lt_iff₀ hTs]; simp only [Int.cast_zero, zero_add, one_mul]; linarith
    rw [this]; simp

/-- Result 60.9.1, feasibility. With `z' = u`, `z(0) = 0`, the terminal condition `z(T) = L` is
`∫₀ᵀ u = L`. If `0 ≤ u ≤ U` on `[0, T]` then `L ≤ U T`; conversely the constant input `L/T`
is admitted when `L ≤ U T` and meets the condition. -/
theorem result_60_9_1_feasible {T L U : ℝ} (hT : 0 < T) (hL : 0 < L) (u : ℝ → ℝ)
    (hu : IntervalIntegrable u volume 0 T) (hbound : ∀ t ∈ Icc 0 T, 0 ≤ u t ∧ u t ≤ U)
    (hint : ∫ t in (0)..T, u t = L) : L ≤ U * T := by
  have := intervalIntegral.integral_mono_on hT.le hu (intervalIntegrable_const)
    (fun t ht => (hbound t ht).2)
  rw [hint, intervalIntegral.integral_const, smul_eq_mul, sub_zero] at this
  linarith

theorem result_60_9_1_constant {T L U : ℝ} (hT : 0 < T) (hL : 0 < L) (hLU : L ≤ U * T) :
    0 ≤ L / T ∧ L / T ≤ U ∧ ∫ _ in (0)..T, L / T = L ∧ ∫ _ in (0)..T, (L / T) ^ 2 = L ^ 2 / T := by
  refine ⟨div_nonneg hL.le hT.le, (div_le_iff₀ hT).2 hLU, ?_, ?_⟩
  · rw [intervalIntegral.integral_const, smul_eq_mul, sub_zero]; field_simp
  · rw [intervalIntegral.integral_const, smul_eq_mul, sub_zero]; field_simp

/-- Result 60.9.1, the minimum effort. For every feasible input,
`∫₀ᵀ (u - L/T)² = J_T - L²/T ≥ 0`, so `J_T ≥ L²/T`, the value of the constant input. -/
theorem result_60_9_1_min {T L : ℝ} (hT : 0 < T) (u : ℝ → ℝ)
    (hu : IntervalIntegrable u volume 0 T) (hu2 : IntervalIntegrable (fun t => u t ^ 2) volume 0 T)
    (hint : ∫ t in (0)..T, u t = L) :
    ∫ t in (0)..T, (u t - L / T) ^ 2 = (∫ t in (0)..T, u t ^ 2) - L ^ 2 / T ∧
    L ^ 2 / T ≤ ∫ t in (0)..T, u t ^ 2 := by
  have hexp : ∀ t, (u t - L / T) ^ 2 = u t ^ 2 - (2 * (L / T)) * u t + (L / T) ^ 2 := fun t => by
    ring
  have hid : ∫ t in (0)..T, (u t - L / T) ^ 2 = (∫ t in (0)..T, u t ^ 2) - L ^ 2 / T := by
    simp_rw [hexp]
    rw [intervalIntegral.integral_add (hu2.sub (hu.const_mul _)) intervalIntegrable_const,
      intervalIntegral.integral_sub hu2 (hu.const_mul _), intervalIntegral.integral_const_mul,
      hint, intervalIntegral.integral_const, smul_eq_mul, sub_zero]
    field_simp
    ring
  refine ⟨hid, ?_⟩
  have hnn : 0 ≤ ∫ t in (0)..T, (u t - L / T) ^ 2 :=
    intervalIntegral.integral_nonneg hT.le (fun t _ => sq_nonneg _)
  linarith

/-- Result 60.9.1, the minimum arrival time. If `0 ≤ u ≤ U` and the input reaches `L` by time
`τ > 0`, then `τ ≥ L/U`; the input `u = U` reaches `L` exactly at `τ = L/U`. -/
theorem result_60_9_1_time {τ L U : ℝ} (hτ : 0 < τ) (hU : 0 < U) (u : ℝ → ℝ)
    (hu : IntervalIntegrable u volume 0 τ) (hbound : ∀ t ∈ Icc 0 τ, u t ≤ U)
    (hint : ∫ t in (0)..τ, u t = L) :
    L / U ≤ τ ∧ ∫ _ in (0)..(L / U), U = L := by
  constructor
  · have := intervalIntegral.integral_mono_on hτ.le hu (intervalIntegrable_const) hbound
    rw [hint, intervalIntegral.integral_const, smul_eq_mul, sub_zero] at this
    rw [div_le_iff₀ hU]; linarith
  · rw [intervalIntegral.integral_const, smul_eq_mul, sub_zero]; field_simp

end AMTO
