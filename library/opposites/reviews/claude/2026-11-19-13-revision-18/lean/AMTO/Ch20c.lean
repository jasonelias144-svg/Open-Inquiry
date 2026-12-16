/-
A Mathematical Theory of Opposites, Lean companion. Result 20.7.1: a product of two
endpoint rates, `a^r b`, as `ε → 0⁺`.
-/
import Mathlib

namespace AMTO

open Filter Topology

variable (a b : ℝ → ℝ) (A B α β r : ℝ)

/-- The algebra behind Result 20.7.1: for `ε > 0`, the ratio of `a^r b` to
`A^r B ε^{rα-β}` is the product of the two leading ratios. -/
theorem ratio_split (hA : 0 < A) (hB : 0 < B) (ε : ℝ) (hε : 0 < ε) (ha : 0 < a ε) :
    (a ε) ^ r * b ε / (A ^ r * B * ε ^ (r * α - β))
      = (a ε / (A * ε ^ α)) ^ r * (b ε / (B * ε ^ (-β))) := by
  have hεα : 0 < ε ^ α := Real.rpow_pos_of_pos hε α
  rw [Real.div_rpow ha.le (by positivity), Real.mul_rpow hA.le hεα.le, ← Real.rpow_mul hε.le]
  have e : ε ^ (r * α - β) = ε ^ (α * r) * ε ^ (-β) := by
    rw [← Real.rpow_add hε]; ring_nf
  rw [e]
  have h1 : 0 < ε ^ (α * r) := Real.rpow_pos_of_pos hε _
  have h2 : 0 < ε ^ (-β) := Real.rpow_pos_of_pos hε _
  have h3 : 0 < A ^ r := Real.rpow_pos_of_pos hA _
  field_simp

/-- Result 20.7.1. Suppose `a, b > 0` near `0⁺`, `a(ε) ~ Aε^α` and `b(ε) ~ Bε^{-β}`
with `A, B, α, β > 0`. Then for every real `r`:
(i) `a^r b ~ A^r B ε^{rα-β}`;
(ii) if `r = β/α`, then `a^r b → A^r B`;
(iii) if `r > β/α`, then `a^r b → 0`;
(iv) if `r < β/α`, then `a^r b → +∞`. -/
theorem result_20_7_1 (hA : 0 < A) (hB : 0 < B) (hα : 0 < α)
    (hapos : ∀ ε > 0, 0 < a ε)
    (ha : Tendsto (fun ε => a ε / (A * ε ^ α)) (𝓝[>] 0) (𝓝 1))
    (hb : Tendsto (fun ε => b ε / (B * ε ^ (-β))) (𝓝[>] 0) (𝓝 1)) :
    Tendsto (fun ε => (a ε) ^ r * b ε / (A ^ r * B * ε ^ (r * α - β))) (𝓝[>] 0) (𝓝 1) ∧
    (r = β / α → Tendsto (fun ε => (a ε) ^ r * b ε) (𝓝[>] 0) (𝓝 (A ^ r * B))) ∧
    (β / α < r → Tendsto (fun ε => (a ε) ^ r * b ε) (𝓝[>] 0) (𝓝 0)) ∧
    (r < β / α → Tendsto (fun ε => (a ε) ^ r * b ε) (𝓝[>] 0) atTop) := by
  -- (i)
  have hpos : ∀ᶠ ε in 𝓝[>] (0:ℝ), 0 < ε := self_mem_nhdsWithin
  have key : Tendsto (fun ε => (a ε / (A * ε ^ α)) ^ r * (b ε / (B * ε ^ (-β))))
      (𝓝[>] 0) (𝓝 1) := by
    have := (ha.rpow_const (p := r) (Or.inl one_ne_zero)).mul hb
    simpa using this
  have hi : Tendsto (fun ε => (a ε) ^ r * b ε / (A ^ r * B * ε ^ (r * α - β))) (𝓝[>] 0) (𝓝 1) := by
    refine key.congr' ?_
    filter_upwards [hpos] with ε hε
    exact (ratio_split a b A B α β r hA hB ε hε (hapos ε hε)).symm
  -- the product equals (ratio) * (A^r B) * ε^(rα-β) for ε > 0
  have hprod : ∀ᶠ ε in 𝓝[>] (0:ℝ), (a ε) ^ r * b ε
      = ((a ε) ^ r * b ε / (A ^ r * B * ε ^ (r * α - β))) * (A ^ r * B) * ε ^ (r * α - β) := by
    filter_upwards [hpos] with ε hε
    have : 0 < A ^ r * B * ε ^ (r * α - β) := by positivity
    field_simp
  have hC : 0 < A ^ r * B := by positivity
  refine ⟨hi, ?_, ?_, ?_⟩
  · intro hr
    have e0 : r * α - β = 0 := by rw [hr]; field_simp; ring
    have : Tendsto (fun ε => ((a ε) ^ r * b ε / (A ^ r * B * ε ^ (r * α - β))) * (A ^ r * B)
        * ε ^ (r * α - β)) (𝓝[>] 0) (𝓝 (1 * (A ^ r * B) * 1)) := by
      simp only [e0, Real.rpow_zero]
      exact (hi.mul_const _).mul_const _ |>.congr (fun _ => by simp [e0])
    simpa using this.congr' (hprod.mono fun _ h => h.symm)
  · intro hr
    have hc : 0 < r * α - β := by
      have := (div_lt_iff₀ hα).1 hr; linarith
    have hz : Tendsto (fun ε : ℝ => ε ^ (r * α - β)) (𝓝[>] 0) (𝓝 0) := by
      have := (Real.continuousAt_rpow_const 0 (r * α - β) (Or.inr hc.le)).tendsto
      rw [Real.zero_rpow hc.ne'] at this
      exact this.mono_left nhdsWithin_le_nhds
    have : Tendsto (fun ε => ((a ε) ^ r * b ε / (A ^ r * B * ε ^ (r * α - β))) * (A ^ r * B)
        * ε ^ (r * α - β)) (𝓝[>] 0) (𝓝 (1 * (A ^ r * B) * 0)) := (hi.mul_const _).mul hz
    simpa using this.congr' (hprod.mono fun _ h => h.symm)
  · intro hr
    have hc : 0 < β - r * α := by
      have := (lt_div_iff₀ hα).1 hr; linarith
    have hz : Tendsto (fun ε : ℝ => ε ^ (β - r * α)) (𝓝[>] 0) (𝓝[>] 0) := by
      have h0 := (Real.continuousAt_rpow_const 0 (β - r * α) (Or.inr hc.le)).tendsto
      rw [Real.zero_rpow hc.ne'] at h0
      refine tendsto_nhdsWithin_iff.2 ⟨h0.mono_left nhdsWithin_le_nhds, ?_⟩
      filter_upwards [hpos] with ε hε
      exact Real.rpow_pos_of_pos hε _
    have hinf : Tendsto (fun ε : ℝ => ε ^ (r * α - β)) (𝓝[>] 0) atTop := by
      have := tendsto_inv_nhdsGT_zero.comp hz
      refine this.congr' ?_
      filter_upwards [hpos] with ε hε
      simp only [Function.comp, ← Real.rpow_neg hε.le, neg_sub]
    have hlim : Tendsto (fun ε => ((a ε) ^ r * b ε / (A ^ r * B * ε ^ (r * α - β))) * (A ^ r * B))
        (𝓝[>] 0) (𝓝 (1 * (A ^ r * B))) := hi.mul_const _
    have := Filter.Tendsto.pos_mul_atTop (by simpa using hC) hlim hinf
    exact this.congr' (hprod.mono fun _ h => h.symm)

end AMTO
