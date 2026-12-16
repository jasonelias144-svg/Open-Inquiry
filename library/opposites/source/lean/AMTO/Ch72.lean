/-
A Mathematical Theory of Opposites, Lean companion. Result 72.6.1: query lower bounds for
finding one mark among `N` candidates, classical and quantum.
-/
import Mathlib

namespace AMTO

open scoped InnerProductSpace

section Classical

/-- A deterministic classical strategy with `T` queries: the next query and the final guess
depend on the answers so far. -/
structure Strategy (N T : ℕ) where
  next : List Bool → Fin N
  guess : List Bool → Fin N

/-- The answers received when the mark is `w`. -/
def answers {N T : ℕ} (S : Strategy N T) (w : Fin N) : ℕ → List Bool
  | 0 => []
  | t + 1 => answers S w t ++ [decide (S.next (answers S w t) = w)]

/-- The query path when every answer is zero. -/
def zeroPath {N T : ℕ} (S : Strategy N T) (t : ℕ) : Fin N := S.next (List.replicate t false)

lemma answers_zero {N T : ℕ} (S : Strategy N T) (w : Fin N) :
    ∀ t, (∀ i < t, zeroPath S i ≠ w) → answers S w t = List.replicate t false := by
  intro t
  induction t with
  | zero => intro _; rfl
  | succ t ih =>
    intro h
    rw [answers, ih (fun i hi => h i (by omega))]
    have : S.next (List.replicate t false) ≠ w := h t (by omega)
    simp [this, List.replicate_succ']

/-- Result 72.6.1, classical. A deterministic strategy with `T` queries succeeds for at most
`T + 1` marks: the marks it can find on its zero-answer path, and its final unqueried guess. -/
theorem result_72_6_1_deterministic {N T : ℕ} (S : Strategy N T) :
    (Finset.univ.filter fun w => S.guess (answers S w T) = w).card ≤ T + 1 := by
  classical
  have hsub : (Finset.univ.filter fun w => S.guess (answers S w T) = w) ⊆
      insert (S.guess (List.replicate T false)) ((Finset.range T).image (zeroPath S)) := by
    intro w hw
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hw
    by_cases h : ∃ i < T, zeroPath S i = w
    · obtain ⟨i, hi, rfl⟩ := h
      exact Finset.mem_insert_of_mem (Finset.mem_image.2 ⟨i, Finset.mem_range.2 hi, rfl⟩)
    · push Not at h
      rw [answers_zero S w T h] at hw
      rw [← hw]; exact Finset.mem_insert_self _ _
  calc _ ≤ (insert (S.guess (List.replicate T false)) ((Finset.range T).image (zeroPath S))).card :=
        Finset.card_le_card hsub
    _ ≤ ((Finset.range T).image (zeroPath S)).card + 1 := Finset.card_insert_le _ _
    _ ≤ T + 1 := by
        have := Finset.card_image_le (s := Finset.range T) (f := zeroPath S)
        simp at this; omega

/-- Result 72.6.1, classical. A randomized strategy is a probability mixture of deterministic
ones; if it succeeds with probability at least `2/3` on every mark, then `T ≥ 2N/3 - 1`. -/
theorem result_72_6_1_classical {N T : ℕ} {ι : Type*} [Fintype ι] (μ : ι → ℝ)
    (hμ : ∀ s, 0 ≤ μ s) (hμ1 : ∑ s, μ s = 1) (S : ι → Strategy N T)
    (hsucc : ∀ w : Fin N, 2 / 3 ≤ ∑ s, μ s * (if (S s).guess (answers (S s) w T) = w then 1 else 0)) :
    2 * (N : ℝ) / 3 - 1 ≤ T := by
  classical
  have hsum : ∑ w : Fin N, ∑ s, μ s * (if (S s).guess (answers (S s) w T) = w then 1 else 0)
      ≤ (T + 1 : ℝ) := by
    rw [Finset.sum_comm]
    calc ∑ s, ∑ w : Fin N, μ s * (if (S s).guess (answers (S s) w T) = w then (1 : ℝ) else 0)
        = ∑ s, μ s * ((Finset.univ.filter fun w => (S s).guess (answers (S s) w T) = w).card : ℝ) := by
          refine Finset.sum_congr rfl fun s _ => ?_
          rw [← Finset.mul_sum, Finset.sum_boole]
      _ ≤ ∑ s, μ s * (T + 1 : ℝ) := by
          refine Finset.sum_le_sum fun s _ => mul_le_mul_of_nonneg_left ?_ (hμ s)
          exact_mod_cast result_72_6_1_deterministic (S s)
      _ = T + 1 := by rw [← Finset.sum_mul, hμ1, one_mul]
  have hlow : ∑ _w : Fin N, (2 / 3 : ℝ) ≤
      ∑ w : Fin N, ∑ s, μ s * (if (S s).guess (answers (S s) w T) = w then 1 else 0) :=
    Finset.sum_le_sum fun w _ => hsucc w
  have hconst : ∑ _w : Fin N, (2 / 3 : ℝ) = N * (2 / 3) := by simp
  linarith

end Classical

section Quantum

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- The query-address projections: `P w` are idempotent, self-adjoint, and their squared norms
add up to at most the squared norm (orthogonal outcomes) or exactly to it (a complete family). -/
structure Addresses (N : ℕ) (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℂ E] where
  P : Fin N → E →L[ℂ] E
  complete : ∀ x, ∑ w, ‖P w x‖ ^ 2 = ‖x‖ ^ 2

/-- The run of a `T`-query algorithm: `φ 0 = U₀ ψ`, `φ (t+1) = U_{t+1} (O φ t)`, with the
oracle `O_w = I - 2Π_w`, or `O = I` without a mark. -/
def run (U : ℕ → E →ₗᵢ[ℂ] E) (O : E → E) (ψ : E) : ℕ → E
  | 0 => U 0 ψ
  | t + 1 => U (t + 1) (O (run U O ψ t))

/-- Result 72.6.1, the hybrid step. If `O_w` is an isometry with `‖O_w x - x‖ = 2‖Π_w x‖`, the
marked and unmarked runs differ after `T` queries by at most `2 Σ_{t<T} ‖Π_w φ⁰_t‖`. -/
theorem hybrid (U : ℕ → E →ₗᵢ[ℂ] E) (O : E → E) (hO : ∀ x y, ‖O x - O y‖ = ‖x - y‖)
    (Pi : E → E) (hP : ∀ x, ‖O x - x‖ = 2 * ‖Pi x‖) (ψ : E) :
    ∀ T, ‖run U O ψ T - run U id ψ T‖ ≤ 2 * ∑ t ∈ Finset.range T, ‖Pi (run U id ψ t)‖ := by
  intro T
  induction T with
  | zero => simp [run]
  | succ T ih =>
    show ‖U (T + 1) (O (run U O ψ T)) - U (T + 1) (run U id ψ T)‖
      ≤ 2 * ∑ t ∈ Finset.range (T + 1), ‖Pi (run U id ψ t)‖
    rw [← map_sub, LinearIsometry.norm_map, Finset.sum_range_succ, mul_add]
    calc ‖O (run U O ψ T) - run U id ψ T‖
        ≤ ‖O (run U O ψ T) - O (run U id ψ T)‖ + ‖O (run U id ψ T) - run U id ψ T‖ :=
          norm_sub_le_norm_sub_add_norm_sub _ _ _
      _ = ‖run U O ψ T - run U id ψ T‖ + 2 * ‖Pi (run U id ψ T)‖ := by rw [hO, hP]
      _ ≤ _ := by linarith

/-- Result 72.6.1, Cauchy–Schwarz over addresses: `Σ_w ‖Π_w φ‖ ≤ √N ‖φ‖`. -/
theorem sum_addresses {N : ℕ} (A : Addresses N E) (x : E) :
    ∑ w, ‖A.P w x‖ ≤ Real.sqrt N * ‖x‖ := by
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ : Fin N => (1 : ℝ))
    (fun w => ‖A.P w x‖)
  simp only [one_mul, one_pow, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul, mul_one, A.complete x] at hcs
  have h0 : 0 ≤ ∑ w, ‖A.P w x‖ := Finset.sum_nonneg fun w _ => norm_nonneg _
  calc ∑ w, ‖A.P w x‖ = Real.sqrt ((∑ w, ‖A.P w x‖) ^ 2) := (Real.sqrt_sq h0).symm
    _ ≤ Real.sqrt (N * ‖x‖ ^ 2) := Real.sqrt_le_sqrt hcs
    _ = Real.sqrt N * ‖x‖ := by rw [Real.sqrt_mul (by positivity), Real.sqrt_sq (norm_nonneg _)]

/-- Result 72.6.1, outcome probabilities. For unit vectors `a`, `b` and an orthogonal projection
`P`, `|‖Pa‖² - ‖Pb‖²| ≤ ‖a - b‖`. -/
theorem prob_diff_le (K : Submodule ℂ E) [K.HasOrthogonalProjection] (a b : E) (ha : ‖a‖ = 1)
    (hb : ‖b‖ = 1) :
    |‖K.starProjection a‖ ^ 2 - ‖K.starProjection b‖ ^ 2| ≤ ‖a - b‖ := by
  set P := K.starProjection
  set u := a - b
  set v := a + b
  have hsym : ∀ x y, ⟪P x, y⟫_ℂ = ⟪x, P y⟫_ℂ := fun x y => K.starProjection_isSymmetric x y
  have hidem : ∀ x, P (P x) = P x := fun x =>
    Submodule.starProjection_eq_self_iff.2 (K.starProjection_apply_mem x)
  have hpy : ∀ x, ‖x‖ ^ 2 = ‖P x‖ ^ 2 + ‖x - P x‖ ^ 2 := fun x => by
    have h0 : ⟪P x, x - P x⟫_ℂ = 0 :=
      Submodule.inner_right_of_mem_orthogonal (K.starProjection_apply_mem x)
        (Submodule.sub_starProjection_mem_orthogonal x)
    have := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero _ _ h0
    rw [add_sub_cancel] at this
    simpa [sq] using this
  have hn : ∀ x : E, (⟪x, x⟫_ℂ).re = ‖x‖ ^ 2 := fun x => by
    simpa using (inner_self_eq_norm_sq (𝕜 := ℂ) x)
  -- ‖Pa‖² - ‖Pb‖² = Re⟪Pu, Pv⟫ and also = -Re⟪(I-P)u, (I-P)v⟫
  have key1 : ‖P a‖ ^ 2 - ‖P b‖ ^ 2 = (⟪P u, P v⟫_ℂ).re := by
    have e : ⟪P u, P v⟫_ℂ = ⟪P a, P a⟫_ℂ - ⟪P b, P b⟫_ℂ + (⟪P a, P b⟫_ℂ - ⟪P b, P a⟫_ℂ) := by
      simp only [u, v, map_sub, map_add, inner_sub_left, inner_add_right]; ring
    rw [e]
    have hab : (⟪P a, P b⟫_ℂ).re = (⟪P b, P a⟫_ℂ).re := by
      rw [← inner_conj_symm (P a) (P b), Complex.conj_re]
    simp only [Complex.add_re, Complex.sub_re, hn, hab, sub_self, add_zero]
  have key2 : ‖P a‖ ^ 2 - ‖P b‖ ^ 2 = -(⟪u - P u, v - P v⟫_ℂ).re := by
    have e : ⟪u - P u, v - P v⟫_ℂ = ⟪a - P a, a - P a⟫_ℂ - ⟪b - P b, b - P b⟫_ℂ
        + (⟪a - P a, b - P b⟫_ℂ - ⟪b - P b, a - P a⟫_ℂ) := by
      simp only [u, v, map_sub, map_add, inner_sub_left, inner_add_right, inner_sub_right,
        inner_add_left]; ring
    rw [e]
    have hab : (⟪a - P a, b - P b⟫_ℂ).re = (⟪b - P b, a - P a⟫_ℂ).re := by
      rw [← inner_conj_symm (a - P a) (b - P b), Complex.conj_re]
    simp only [Complex.add_re, Complex.sub_re, hn, hab, sub_self, add_zero]
    have h1 := hpy a
    have h2 := hpy b
    rw [ha] at h1; rw [hb] at h2
    linarith
  have hv2 : ‖v‖ ≤ 2 := by
    calc ‖v‖ ≤ ‖a‖ + ‖b‖ := norm_add_le _ _
      _ = 2 := by rw [ha, hb]; norm_num
  have c1 : |(⟪P u, P v⟫_ℂ).re| ≤ ‖P u‖ * ‖P v‖ :=
    (Complex.abs_re_le_norm _).trans (norm_inner_le_norm _ _)
  have c2 : |(⟪u - P u, v - P v⟫_ℂ).re| ≤ ‖u - P u‖ * ‖v - P v‖ :=
    (Complex.abs_re_le_norm _).trans (norm_inner_le_norm _ _)
  have c3 : ‖P u‖ * ‖P v‖ + ‖u - P u‖ * ‖v - P v‖ ≤ ‖u‖ * ‖v‖ := by
    have hu := hpy u
    have hv := hpy v
    have hnn : 0 ≤ ‖u‖ * ‖v‖ := by positivity
    nlinarith [sq_nonneg (‖P u‖ * ‖v - P v‖ - ‖u - P u‖ * ‖P v‖), norm_nonneg (P u),
      norm_nonneg (P v), norm_nonneg (u - P u), norm_nonneg (v - P v)]
  have h2 : 2 * |‖P a‖ ^ 2 - ‖P b‖ ^ 2| ≤ ‖u‖ * ‖v‖ := by
    calc 2 * |‖P a‖ ^ 2 - ‖P b‖ ^ 2| = |(⟪P u, P v⟫_ℂ).re| + |(⟪u - P u, v - P v⟫_ℂ).re| := by
          rw [two_mul]; nth_rewrite 1 [key1]; rw [key2, abs_neg]
      _ ≤ ‖P u‖ * ‖P v‖ + ‖u - P u‖ * ‖v - P v‖ := add_le_add c1 c2
      _ ≤ ‖u‖ * ‖v‖ := c3
  have : ‖u‖ * ‖v‖ ≤ ‖u‖ * 2 := mul_le_mul_of_nonneg_left hv2 (norm_nonneg _)
  linarith

/-- Result 72.6.1, quantum. If a `T`-query algorithm (unitaries `U_t`, oracle `O_w = I - 2Π_w`)
outputs every mark `w` with probability at least `2/3` (output projections `Q_w`, orthogonal so
that the no-mark output probabilities `q_w` add up to at most `1`), then
`2/3 - 1/N ≤ (1/N) Σ_w ‖ψ_T^w - ψ_T^0‖ ≤ 2T/√N`, so `T ≥ (√N/2)(2/3 - 1/N)`. -/
theorem result_72_6_1_quantum {N T : ℕ} (hN : 0 < N) (A : Addresses N E)
    (U : ℕ → E →ₗᵢ[ℂ] E) (O : Fin N → E → E)
    (hO : ∀ w x y, ‖O w x - O w y‖ = ‖x - y‖) (hOP : ∀ w x, ‖O w x - x‖ = 2 * ‖A.P w x‖)
    (ψ : E) (hψ : ‖ψ‖ = 1)
    (Q : Fin N → Submodule ℂ E) [∀ w, (Q w).HasOrthogonalProjection]
    (hQ : ∀ x, ∑ w, ‖(Q w).starProjection x‖ ^ 2 ≤ ‖x‖ ^ 2)
    (hsucc : ∀ w, 2 / 3 ≤ ‖(Q w).starProjection (run U (O w) ψ T)‖ ^ 2) :
    Real.sqrt N / 2 * (2 / 3 - 1 / N) ≤ T := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hsN : 0 < Real.sqrt N := Real.sqrt_pos.2 hNr
  -- all runs stay normalized
  have hnorm : ∀ (O' : E → E), (∀ x, ‖O' x‖ = ‖x‖) → ∀ t, ‖run U O' ψ t‖ = 1 := by
    intro O' hO' t
    induction t with
    | zero => simp [run, hψ]
    | succ t ih => simp [run, hO', ih]
  have hOnorm : ∀ w x, ‖O w x‖ = ‖x‖ := by
    intro w x
    have h0 : O w 0 = 0 := by
      have := hOP w 0; simp at this; exact this
    have := hO w x 0; rwa [h0, sub_zero, sub_zero] at this
  have hw1 : ∀ w t, ‖run U (O w) ψ t‖ = 1 := fun w => hnorm (O w) (hOnorm w)
  have h01 : ∀ t, ‖run U id ψ t‖ = 1 := hnorm id (fun x => rfl)
  -- upper bound on the average distance
  have hup : ∑ w, ‖run U (O w) ψ T - run U id ψ T‖ ≤ 2 * T * Real.sqrt N := by
    calc ∑ w, ‖run U (O w) ψ T - run U id ψ T‖
        ≤ ∑ w, 2 * ∑ t ∈ Finset.range T, ‖A.P w (run U id ψ t)‖ :=
          Finset.sum_le_sum fun w _ => hybrid U (O w) (hO w) (A.P w) (hOP w) ψ T
      _ = 2 * ∑ t ∈ Finset.range T, ∑ w, ‖A.P w (run U id ψ t)‖ := by
          rw [← Finset.mul_sum, Finset.sum_comm]
      _ ≤ 2 * ∑ _t ∈ Finset.range T, Real.sqrt N := by
          gcongr with t _
          have := sum_addresses A (run U id ψ t)
          rwa [h01, mul_one] at this
      _ = 2 * T * Real.sqrt N := by simp; ring
  -- lower bound from the success requirement
  have hlow : ∑ w, (2 / 3 - ‖(Q w).starProjection (run U id ψ T)‖ ^ 2)
      ≤ ∑ w, ‖run U (O w) ψ T - run U id ψ T‖ := by
    apply Finset.sum_le_sum
    intro w _
    have := prob_diff_le (Q w) _ _ (hw1 w T) (h01 T)
    have := (abs_le.1 this).2
    linarith [hsucc w]
  have hq : ∑ w, ‖(Q w).starProjection (run U id ψ T)‖ ^ 2 ≤ 1 := by
    have := hQ (run U id ψ T); rwa [h01, one_pow] at this
  rw [Finset.sum_sub_distrib] at hlow
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hlow
  -- combine: N (2/3) - 1 ≤ 2 T √N
  have hcomb : (N : ℝ) * (2 / 3) - 1 ≤ 2 * T * Real.sqrt N := by linarith
  have hsq : Real.sqrt N * Real.sqrt N = N := Real.mul_self_sqrt hNr.le
  have : Real.sqrt N / 2 * (2 / 3 - 1 / N) = ((N : ℝ) * (2 / 3) - 1) / (2 * Real.sqrt N) := by
    field_simp
    nlinarith [hsq]
  rw [this, div_le_iff₀ (by positivity)]
  linarith

end Quantum

end AMTO
