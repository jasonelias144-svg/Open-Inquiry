/-
A Mathematical Theory of Opposites, Lean companion. Chapter 51: immediate and delayed
proportional feedback.
-/
import Mathlib

namespace AMTO

open Filter Topology

/-- Result 51.3.1 (G18). With `e_n = (1-k)^n e₀`: every initial error converges to zero
exactly when `0 < k < 2`, and every initial error stays bounded exactly when `0 ≤ k ≤ 2`. -/
theorem result_51_3_1 (k : ℝ) :
    ((∀ e0 : ℝ, Tendsto (fun n : ℕ => (1 - k) ^ n * e0) atTop (𝓝 0)) ↔ 0 < k ∧ k < 2) ∧
    ((∀ e0 : ℝ, ∃ M, ∀ n : ℕ, |(1 - k) ^ n * e0| ≤ M) ↔ 0 ≤ k ∧ k ≤ 2) := by
  have habs : ∀ k : ℝ, (|1 - k| < 1 ↔ 0 < k ∧ k < 2) := fun k => by
    rw [abs_lt]; constructor <;> intro h <;> constructor <;> linarith [h.1, h.2]
  have habs' : ∀ k : ℝ, (|1 - k| ≤ 1 ↔ 0 ≤ k ∧ k ≤ 2) := fun k => by
    rw [abs_le]; constructor <;> intro h <;> constructor <;> linarith [h.1, h.2]
  constructor
  · rw [← habs]
    constructor
    · intro h
      have := h 1
      simp only [mul_one] at this
      exact tendsto_pow_atTop_nhds_zero_iff.1 this
    · intro h e0
      simpa using (tendsto_pow_atTop_nhds_zero_iff.2 h).mul_const e0
  · rw [← habs']
    constructor
    · intro h
      by_contra hc
      push Not at hc
      obtain ⟨M, hM⟩ := h 1
      have hgrow := tendsto_pow_atTop_atTop_of_one_lt hc
      obtain ⟨n, hn⟩ := (hgrow.eventually_gt_atTop M).exists
      have := hM n
      rw [mul_one, abs_pow] at this
      linarith
    · intro h e0
      refine ⟨|e0|, fun n => ?_⟩
      rw [abs_mul, abs_pow]
      exact mul_le_of_le_one_left (abs_nonneg _) (pow_le_one₀ (abs_nonneg _) h)

/-- Delayed feedback (Section 51.8): `e_{n+1} = e_n - k e_{n-1}`. The worked numbers under
Result 51.8.1: at `k = 1/8`, the history `e₋₁ = 24, e₀ = 1` gives `e₁ = -2`. -/
theorem result_51_8_1_step : (1 : ℝ) - (1 / 8) * 24 = -2 := by norm_num

/-- The delayed-feedback history: `d 0 = e₋₁`, `d 1 = e₀`, `d (n+2) = d (n+1) - k · d n`. -/
def dseq (k b a : ℝ) : ℕ → ℝ
  | 0 => b
  | 1 => a
  | n + 2 => dseq k b a (n + 1) - k * dseq k b a n

lemma dseq_succ_succ (k b a : ℝ) (n : ℕ) :
    dseq k b a (n + 2) = dseq k b a (n + 1) - k * dseq k b a n := rfl

/-- Result 51.8.1. Every initialized history of delayed feedback tends to zero exactly when
`0 < k < 1`. Sufficiency: `V(a,b) = 2(k+1)a² - 4kab + k(k²+k+2)b²` is nonnegative and drops by
`k(1-k)(k+2)(a²+b²)` at each step. Necessity: for `k ≤ 0` the eigen-history `(ζ, 1)` with
`ζ = (1+√(1-4k))/2 ≥ 1` grows like `ζⁿ`; for `k ≥ 1` the quantity `a² - ab + kb²` is multiplied
by `k` at each step, so the history starting at `(1, 0)` keeps it at least 1. -/
theorem result_51_8_1 (k : ℝ) :
    (∀ b a : ℝ, Tendsto (dseq k b a) atTop (𝓝 0)) ↔ 0 < k ∧ k < 1 := by
  constructor
  · intro h
    by_contra hk
    rcases not_and_or.1 hk with hk0 | hk1
    · -- k ≤ 0: eigen-history
      push Not at hk0
      set ζ := (1 + √(1 - 4 * k)) / 2 with hζ
      have hs : √(1 - 4 * k) ^ 2 = 1 - 4 * k := Real.sq_sqrt (by linarith)
      have hs1 : 1 ≤ √(1 - 4 * k) := Real.one_le_sqrt.2 (by linarith)
      have hζ1 : 1 ≤ ζ := by rw [hζ]; linarith
      have hroot : ζ ^ 2 = ζ - k := by rw [hζ]; nlinarith [hs]
      have hgeo : ∀ n, dseq k 1 ζ n = ζ ^ n := by
        intro n
        induction n using Nat.strong_induction_on with
        | _ n ih =>
          match n with
          | 0 => simp [dseq]
          | 1 => simp [dseq]
          | n + 2 =>
            rw [dseq_succ_succ, ih (n + 1) (by omega), ih n (by omega)]
            rw [show ζ ^ (n + 2) = ζ ^ n * ζ ^ 2 by ring, hroot]; ring
      have ht := h 1 ζ
      have hge : ∀ n, 1 ≤ dseq k 1 ζ n := fun n => by rw [hgeo]; exact one_le_pow₀ hζ1
      have := (ht.eventually (gt_mem_nhds (show (0:ℝ) < 1 by norm_num))).exists
      obtain ⟨n, hn⟩ := this
      linarith [hge n]
    · -- k ≥ 1: the quantity a² - ab + k b² grows by the factor k
      push Not at hk1
      let Q : ℝ → ℝ → ℝ := fun a b => a ^ 2 - a * b + k * b ^ 2
      have hQ : ∀ n, Q (dseq k 0 1 (n + 1)) (dseq k 0 1 n) = k ^ n := by
        intro n
        induction n with
        | zero => simp [Q, dseq]
        | succ n ih =>
          simp only [Q] at ih ⊢
          rw [dseq_succ_succ, show k ^ (n + 1) = k * k ^ n by ring, ← ih]; ring
      have ht := h 0 1
      have ht2 : Tendsto (fun n => Q (dseq k 0 1 (n + 1)) (dseq k 0 1 n)) atTop (𝓝 (Q 0 0)) := by
        have h1 := ht.comp (tendsto_add_atTop_nat 1)
        exact ((h1.pow 2).sub (h1.mul ht)).add ((ht.pow 2).const_mul k)
      rw [show (fun n => Q (dseq k 0 1 (n + 1)) (dseq k 0 1 n)) = fun n => k ^ n from funext hQ,
        show Q 0 0 = 0 by simp [Q]] at ht2
      have hge : ∀ n : ℕ, (1:ℝ) ≤ k ^ n := fun n => one_le_pow₀ hk1
      obtain ⟨n, hn⟩ := (ht2.eventually (gt_mem_nhds (show (0:ℝ) < 1 by norm_num))).exists
      linarith [hge n]
  · rintro ⟨hk0, hk1⟩ b a
    let V : ℝ → ℝ → ℝ := fun a b => 2 * (k + 1) * a ^ 2 - 4 * k * a * b + k * (k ^ 2 + k + 2) * b ^ 2
    have hV0 : ∀ a b, 0 ≤ V a b := by
      intro a b
      simp only [V]
      have hk1' : 0 < k + 1 := by linarith
      have e : (k + 1) * (2 * (k + 1) * a ^ 2 - 4 * k * a * b + k * (k ^ 2 + k + 2) * b ^ 2)
          = 2 * ((k + 1) * a - k * b) ^ 2 + k * (k ^ 3 + 2 * k ^ 2 + k + 2) * b ^ 2 := by ring
      have hnn : 0 ≤ 2 * ((k + 1) * a - k * b) ^ 2 + k * (k ^ 3 + 2 * k ^ 2 + k + 2) * b ^ 2 := by
        have : 0 ≤ k * (k ^ 3 + 2 * k ^ 2 + k + 2) := by positivity
        positivity
      rw [← e] at hnn
      by_contra hneg
      push_neg at hneg
      have := mul_neg_of_pos_of_neg hk1' hneg
      linarith
    set D := k * (1 - k) * (k + 2) with hD
    have hDpos : 0 < D := by rw [hD]; exact mul_pos (mul_pos hk0 (by linarith)) (by linarith)
    let s : ℕ → ℝ := fun n => dseq k b a (n + 1) ^ 2 + dseq k b a n ^ 2
    have hstep : ∀ n, V (dseq k b a (n + 2)) (dseq k b a (n + 1))
        = V (dseq k b a (n + 1)) (dseq k b a n) - D * s n := by
      intro n; simp only [V, s, hD, dseq_succ_succ]; ring
    have htel : ∀ N, D * ∑ n ∈ Finset.range N, s n + V (dseq k b a (N + 1)) (dseq k b a N)
        = V a b := by
      intro N
      induction N with
      | zero => simp [dseq]
      | succ N ih =>
        rw [Finset.sum_range_succ, mul_add, hstep N]; linarith
    have hsum : Summable s := by
      refine summable_of_sum_range_le (c := V a b / D) (fun n => by positivity) (fun N => ?_)
      rw [le_div_iff₀ hDpos]
      have := htel N
      have := hV0 (dseq k b a (N + 1)) (dseq k b a N)
      linarith
    have hs0 := hsum.tendsto_atTop_zero
    have hsq : Tendsto (fun n => dseq k b a n ^ 2) atTop (𝓝 0) := by
      refine squeeze_zero (fun n => sq_nonneg _) (fun n => ?_) hs0
      simp only [s]; nlinarith [sq_nonneg (dseq k b a (n + 1))]
    have habs : Tendsto (fun n => |dseq k b a n|) atTop (𝓝 0) := by
      have := hsq.sqrt
      simpa [Real.sqrt_sq_eq_abs] using this
    exact tendsto_zero_iff_abs_tendsto_zero _ |>.2 habs

end AMTO
