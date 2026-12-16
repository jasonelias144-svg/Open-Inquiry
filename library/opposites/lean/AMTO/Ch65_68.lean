/-
A Mathematical Theory of Opposites, Lean companion. Chapters 65 to 68: graded similarity
and its transitivity, projective measurement, the subspace lattice, and entanglement criteria.
-/
import Mathlib

namespace AMTO

open Set

/-- Section 65.8: the similarity score `H(a, b) = 1 - |a - b|` on tones in `[0, 1]`. -/
noncomputable def Hsim (a b : ℝ) : ℝ := 1 - |a - b|

/-- Result 65.9.2. `H` is transitive for the Łukasiewicz rule over the whole interval:
`max(0, H(a,b) + H(b,c) - 1) ≤ H(a,c)`, with equality when `b` lies between `a` and `c`. -/
theorem result_65_9_2 {a b c : ℝ} (ha : a ∈ Icc (0 : ℝ) 1) (hc : c ∈ Icc (0 : ℝ) 1) :
    max 0 (Hsim a b + Hsim b c - 1) ≤ Hsim a c ∧
    ((a ≤ b ∧ b ≤ c) ∨ (c ≤ b ∧ b ≤ a) → max 0 (Hsim a b + Hsim b c - 1) = Hsim a c) := by
  have hac : |a - c| ≤ 1 := by
    rw [abs_le]; constructor <;> linarith [ha.1, ha.2, hc.1, hc.2]
  have htri := abs_sub_le a b c
  constructor
  · apply max_le
    · simp only [Hsim]; linarith
    · simp only [Hsim]; linarith
  · rintro (⟨h1, h2⟩ | ⟨h1, h2⟩)
    · have e : Hsim a b + Hsim b c - 1 = Hsim a c := by
        simp only [Hsim]
        rw [abs_of_nonpos (by linarith : a - b ≤ 0), abs_of_nonpos (by linarith : b - c ≤ 0),
          abs_of_nonpos (by linarith : a - c ≤ 0)]; ring
      rw [e]; exact max_eq_right (by simp only [Hsim]; linarith)
    · have e : Hsim a b + Hsim b c - 1 = Hsim a c := by
        simp only [Hsim]
        rw [abs_of_nonneg (by linarith : 0 ≤ a - b), abs_of_nonneg (by linarith : 0 ≤ b - c),
          abs_of_nonneg (by linarith : 0 ≤ a - c)]; ring
      rw [e]; exact max_eq_right (by simp only [Hsim]; linarith)

/-- Section 65.9 and Result 65.9.2, the numbers. For `a = 0.2`, `b = 0.5`, `c = 0.8` the
successive similarities are `0.7, 0.7` and the endpoint similarity is `0.4`; min gives `0.7` and
product `0.49`, both above `0.4`; the crisp cut at `0.7` passes both successive pairs and fails
the endpoint pair. -/
theorem result_65_9_2_numbers :
    Hsim 0.2 0.5 = 0.7 ∧ Hsim 0.5 0.8 = 0.7 ∧ Hsim 0.2 0.8 = 0.4 ∧
    min (0.7 : ℝ) 0.7 = 0.7 ∧ (0.7 : ℝ) * 0.7 = 0.49 ∧ (0.4 : ℝ) < 0.49 ∧
    (0.7 : ℝ) ≤ Hsim 0.2 0.5 ∧ (0.7 : ℝ) ≤ Hsim 0.5 0.8 ∧ ¬ ((0.7 : ℝ) ≤ Hsim 0.2 0.8) := by
  have h1 : Hsim 0.2 0.5 = 0.7 := by
    simp only [Hsim]; rw [abs_of_neg (by norm_num)]; norm_num
  have h2 : Hsim 0.5 0.8 = 0.7 := by
    simp only [Hsim]; rw [abs_of_neg (by norm_num)]; norm_num
  have h3 : Hsim 0.2 0.8 = 0.4 := by
    simp only [Hsim]; rw [abs_of_neg (by norm_num)]; norm_num
  rw [h1, h2, h3]; norm_num

section Projection

open scoped InnerProductSpace
open Submodule

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

/-- Result 66.5.2. The orthogonal projection `P_M` satisfies `P² = P` and `P† = P`, and every
vector splits into orthogonal parts whose squared norms add up. -/
theorem result_66_5_2_projection (M : Submodule ℂ E) (v : E) :
    M.starProjection (M.starProjection v) = M.starProjection v ∧
    (∀ x y : E, ⟪M.starProjection x, y⟫_ℂ = ⟪x, M.starProjection y⟫_ℂ) ∧
    ‖v‖ ^ 2 = ‖M.starProjection v‖ ^ 2 + ‖v - M.starProjection v‖ ^ 2 := by
  refine ⟨?_, fun x y => M.starProjection_isSymmetric x y, ?_⟩
  · exact starProjection_eq_self_iff.2 (starProjection_apply_mem M v)
  · have h0 : ⟪M.starProjection v, v - M.starProjection v⟫_ℂ = 0 :=
      inner_right_of_mem_orthogonal (starProjection_apply_mem M v)
        (sub_starProjection_mem_orthogonal v)
    have := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero _ _ h0
    rw [add_sub_cancel] at this
    simpa [sq] using this

omit [FiniteDimensional ℂ E] in
/-- Result 66.5.2. The Cauchy–Schwarz bound `|⟨u,v⟩|² ≤ ‖u‖² ‖v‖²`. -/
theorem result_66_5_2_cauchy_schwarz (u v : E) : ‖⟪u, v⟫_ℂ‖ ^ 2 ≤ ‖u‖ ^ 2 * ‖v‖ ^ 2 := by
  rw [← mul_pow]
  exact pow_le_pow_left₀ (norm_nonneg _) (norm_inner_le_norm u v) 2

/-- The probability of the outcome `M` for a pure state: `p_ψ(M) = ‖P_M ψ‖²`. -/
noncomputable def prob (M : Submodule ℂ E) (ψ : E) : ℝ := ‖M.starProjection ψ‖ ^ 2

/-- Result 66.5.2. `⟨ψ, P_M ψ⟩ = ‖P_M ψ‖²`; for a normalized state the probability lies in
`[0, 1]`, the complementary subspace gets `1 - p`, the zero subspace gets `0` and the whole
space gets `1`. -/
theorem result_66_5_2_probability (M : Submodule ℂ E) (ψ : E) (hψ : ‖ψ‖ = 1) :
    ⟪ψ, M.starProjection ψ⟫_ℂ = (prob M ψ : ℂ) ∧
    0 ≤ prob M ψ ∧ prob M ψ ≤ 1 ∧ prob Mᗮ ψ = 1 - prob M ψ ∧
    prob ⊥ ψ = 0 ∧ prob ⊤ ψ = 1 := by
  have hpy := (result_66_5_2_projection M ψ).2.2
  have hperp : Mᗮ.starProjection ψ = ψ - M.starProjection ψ := by
    rw [starProjection_orthogonal_val]
  refine ⟨?_, by unfold prob; positivity, ?_, ?_, ?_, ?_⟩
  · have hidem : M.starProjection (M.starProjection ψ) = M.starProjection ψ :=
      starProjection_eq_self_iff.2 (starProjection_apply_mem M ψ)
    have h1 : ⟪ψ, M.starProjection ψ⟫_ℂ = ⟪M.starProjection ψ, M.starProjection ψ⟫_ℂ := by
      conv_lhs => rw [← hidem]
      exact (M.starProjection_isSymmetric ψ (M.starProjection ψ)).symm
    rw [h1, inner_self_eq_norm_sq_to_K]; simp [prob]
  · unfold prob; rw [hψ] at hpy; nlinarith [sq_nonneg ‖ψ - M.starProjection ψ‖]
  · unfold prob; rw [hperp]; rw [hψ] at hpy; linarith
  · simp [prob, starProjection_bot]
  · simp [prob, starProjection_top, hψ]

/-- Result 66.5.2. After an observed outcome with `p > 0`, the vector `P_M ψ / √p` is
normalized. -/
theorem result_66_5_2_update (M : Submodule ℂ E) (ψ : E) (hp : 0 < prob M ψ) :
    ‖(1 / Real.sqrt (prob M ψ) : ℂ) • M.starProjection ψ‖ = 1 := by
  have hn : 0 < ‖M.starProjection ψ‖ := by
    unfold prob at hp; exact lt_of_le_of_ne (norm_nonneg _) (by intro h; rw [← h] at hp; simp at hp)
  rw [norm_smul]
  simp only [prob, Real.sqrt_sq (norm_nonneg _), one_div, norm_inv, Complex.norm_real,
    Real.norm_eq_abs, abs_of_pos hn]
  field_simp

/-- Result 66.5.2. For a one-dimensional `M` spanned by a unit `φ`, the probability is
`|⟨φ, ψ⟩|²`. -/
theorem result_66_5_2_line (φ ψ : E) (hφ : ‖φ‖ = 1) :
    prob (ℂ ∙ φ) ψ = ‖⟪φ, ψ⟫_ℂ‖ ^ 2 := by
  simp only [prob, starProjection_singleton, hφ, one_pow, norm_smul, mul_one]
  simp

/-- Result 66.5.2, the example in `ℂ³`. For `M = span(e₀, e₁)` and `ψ = (e₀ + e₁)/√2`, the
probability of `M` is `1`, while the overlap with the single unit vector `e₀` gives `1/2`. -/
theorem result_66_5_2_example :
    let e : Fin 3 → EuclideanSpace ℂ (Fin 3) := fun i => EuclideanSpace.single i 1
    let ψ : EuclideanSpace ℂ (Fin 3) := ((1 / Real.sqrt 2 : ℝ) : ℂ) • (e 0 + e 1)
    let M : Submodule ℂ (EuclideanSpace ℂ (Fin 3)) := Submodule.span ℂ {e 0, e 1}
    prob M ψ = 1 ∧ ‖⟪e 0, ψ⟫_ℂ‖ ^ 2 = 1 / 2 := by
  intro e ψ M
  have hmem : ψ ∈ M := by
    apply Submodule.smul_mem
    exact Submodule.add_mem _ (Submodule.subset_span (by simp))
      (Submodule.subset_span (by simp))
  have hs : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs0 : Real.sqrt 2 ≠ 0 := by positivity
  have hinner : ⟪e 0, ψ⟫_ℂ = ((1 / Real.sqrt 2 : ℝ) : ℂ) := by
    simp [ψ, e, EuclideanSpace.inner_single_left]
  constructor
  · simp only [prob, starProjection_eq_self_iff.2 hmem]
    rw [EuclideanSpace.norm_eq]
    rw [Real.sq_sqrt (Finset.sum_nonneg (fun i _ => sq_nonneg _))]
    simp [ψ, e, Fin.sum_univ_three]
    norm_num
  · rw [hinner, Complex.norm_real, Real.norm_eq_abs, sq_abs, div_pow, hs]; norm_num

end Projection

section Lattice

/-- Result 67.4.1. The subspace lattice of a qubit is not distributive: with
`A = span|0⟩`, `B = span|+⟩`, `C = span|−⟩` (spans of `(1,0)`, `(1,1)`, `(1,-1)`),
`A ∧ (B ∨ C) = A` but `(A ∧ B) ∨ (A ∧ C) = 0`. -/
theorem result_67_4_1 :
    let A : Submodule ℂ (Fin 2 → ℂ) := Submodule.span ℂ {![1, 0]}
    let B : Submodule ℂ (Fin 2 → ℂ) := Submodule.span ℂ {![1, 1]}
    let C : Submodule ℂ (Fin 2 → ℂ) := Submodule.span ℂ {![1, -1]}
    B ⊔ C = ⊤ ∧ A ⊓ (B ⊔ C) = A ∧ A ⊓ B = ⊥ ∧ A ⊓ C = ⊥ ∧ (A ⊓ B) ⊔ (A ⊓ C) = ⊥ ∧ A ≠ ⊥ := by
  intro A B C
  have hBC : B ⊔ C = ⊤ := by
    rw [eq_top_iff]
    intro x _
    rw [Submodule.mem_sup]
    refine ⟨((x 0 + x 1) / 2) • ![1, 1], Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self _),
      ((x 0 - x 1) / 2) • ![1, -1], Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self _), ?_⟩
    funext i; fin_cases i <;> simp <;> ring
  have hAB : A ⊓ B = ⊥ := by
    rw [eq_bot_iff]
    intro x hx
    obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := And.intro (Submodule.mem_span_singleton.1 hx.1)
      (Submodule.mem_span_singleton.1 hx.2)
    have h1 := congrFun (ha.trans hb.symm) 1
    have hb0 : b = 0 := by simpa using h1.symm
    rw [Submodule.mem_bot, ← hb, hb0, zero_smul]
  have hAC : A ⊓ C = ⊥ := by
    rw [eq_bot_iff]
    intro x hx
    obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := And.intro (Submodule.mem_span_singleton.1 hx.1)
      (Submodule.mem_span_singleton.1 hx.2)
    have h1 := congrFun (ha.trans hb.symm) 1
    have hb0 : b = 0 := by simpa using h1.symm
    rw [Submodule.mem_bot, ← hb, hb0, zero_smul]
  have hA : A ≠ ⊥ := by
    intro h
    have : (![1, 0] : Fin 2 → ℂ) ∈ A := Submodule.mem_span_singleton_self _
    rw [h, Submodule.mem_bot] at this
    have := congrFun this 0
    simp at this
  refine ⟨hBC, by rw [hBC, inf_top_eq], hAB, hAC, by rw [hAB, hAC, sup_bot_eq], hA⟩

open scoped InnerProductSpace in
/-- Result 67.5.1. The orthomodular law: if `E ⊆ F` then `F = E ∨ (E^⊥ ∧ F)`. -/
theorem result_67_5_1 {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
    [FiniteDimensional ℂ V] (E F : Submodule ℂ V) (h : E ≤ F) : F = E ⊔ (Eᗮ ⊓ F) :=
  (Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection h).symm

end Lattice

section Entanglement

/-- Result 68.1.1. A two-qubit vector `a|00⟩ + b|01⟩ + c|10⟩ + d|11⟩` factors as a product
`(x₀|0⟩ + x₁|1⟩) ⊗ (y₀|0⟩ + y₁|1⟩)` exactly when `ad - bc = 0`. -/
theorem result_68_1_1 (a b c d : ℂ) :
    (∃ x y : Fin 2 → ℂ, a = x 0 * y 0 ∧ b = x 0 * y 1 ∧ c = x 1 * y 0 ∧ d = x 1 * y 1) ↔
    a * d - b * c = 0 := by
  constructor
  · rintro ⟨x, y, rfl, rfl, rfl, rfl⟩; ring
  · intro h
    by_cases ha : a = 0
    · by_cases hb : b = 0
      · exact ⟨![0, 1], ![c, d], by simp [ha], by simp [hb], by simp, by simp⟩
      · have hc : c = 0 := by
          have : b * c = 0 := by rw [ha] at h; linear_combination -h
          exact (mul_eq_zero.1 this).resolve_left hb
        exact ⟨![b, d], ![0, 1], by simp [ha], by simp, by simp [hc], by simp⟩
    · refine ⟨![1, c / a], ![a, b], by simp, by simp, by simp; field_simp, ?_⟩
      simp; field_simp; linear_combination h

/-- Result 68.1.1, normalization. A product factorization of a normalized vector can be
rescaled into normalized factors. -/
theorem result_68_1_1_normalize (x y : Fin 2 → ℂ)
    (hn : ∑ i, ∑ j, Complex.normSq (x i * y j) = 1) :
    ∃ x' y' : Fin 2 → ℂ, (∑ i, Complex.normSq (x' i) = 1) ∧ (∑ j, Complex.normSq (y' j) = 1) ∧
      ∀ i j, x' i * y' j = x i * y j := by
  set sx := ∑ i, Complex.normSq (x i) with hsx
  set sy := ∑ j, Complex.normSq (y j) with hsy
  have hprod : sx * sy = 1 := by
    rw [← hn, hsx, hsy, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => (Complex.normSq_mul _ _).symm
  have hsx0 : 0 < sx := by
    have : 0 ≤ sx := Finset.sum_nonneg fun i _ => Complex.normSq_nonneg _
    rcases eq_or_lt_of_le this with h | h
    · rw [← h, zero_mul] at hprod; norm_num at hprod
    · exact h
  set s := Real.sqrt sx with hs
  have hs0 : 0 < s := Real.sqrt_pos.2 hsx0
  have hs2 : s ^ 2 = sx := Real.sq_sqrt hsx0.le
  refine ⟨fun i => x i / (s : ℂ), fun j => (s : ℂ) * y j, ?_, ?_, fun i j => ?_⟩
  · simp only [Complex.normSq_div, Complex.normSq_ofReal]
    rw [← Finset.sum_div, ← hsx]
    field_simp
    nlinarith [hs2]
  · simp only [Complex.normSq_mul, Complex.normSq_ofReal]
    rw [← Finset.mul_sum, ← hsy]
    nlinarith [hs2, hprod]
  · have : (s : ℂ) ≠ 0 := by exact_mod_cast hs0.ne'
    field_simp

/-- Result 68.1.1, the example. `(|00⟩ + |10⟩)/√2 = |+⟩ ⊗ |0⟩` is a product: superposition alone
is not entanglement. -/
theorem result_68_1_1_example :
    let r : ℂ := ((1 / Real.sqrt 2 : ℝ) : ℂ)
    r * 0 - 0 * r = 0 ∧ r = r * 1 ∧ (0 : ℂ) = r * 0 ∧ r = r * 1 ∧ (0 : ℂ) = r * 0 := by
  intro r; simp

open Matrix ComplexOrder in
/-- Result 68.3.2. For a pure bipartite state with coefficient matrix `C` (so
`ψ = Σ C_{ij} |i⟩|j⟩`), the reduced states are `ρ_A = C Cᴴ` and `ρ_B = Cᵀ (Cᵀ)ᴴ`. Both have the
rank of `C`, and `C Cᴴ` and `Cᴴ C` have the same nonzero eigenvalues (their characteristic
polynomials agree up to a power of `X`). The state is a product (`C = x yᵀ`, `C ≠ 0`) exactly
when either reduced state has rank one. -/
theorem result_68_3_2 {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]
    (C : Matrix m n ℂ) :
    (C * Cᴴ).rank = C.rank ∧ (Cᵀ * Cᵀᴴ).rank = C.rank ∧
    Polynomial.X ^ Fintype.card n * (C * Cᴴ).charpoly
      = Polynomial.X ^ Fintype.card m * (Cᴴ * C).charpoly ∧
    (C.rank = 1 ↔ C ≠ 0 ∧ ∃ x : m → ℂ, ∃ y : n → ℂ, C = vecMulVec x y) := by
  refine ⟨rank_self_mul_conjTranspose C, by rw [rank_self_mul_conjTranspose, rank_transpose],
    charpoly_mul_comm' C Cᴴ, ?_⟩
  have hzero : ∀ D : Matrix m n ℂ, D.rank = 0 → D = 0 := by
    intro D hD
    rw [Matrix.rank, Submodule.finrank_eq_zero, LinearMap.range_eq_bot] at hD
    ext i j
    have := congrFun (LinearMap.congr_fun hD (Pi.single j 1)) i
    simpa using this
  constructor
  · intro h1
    have hC : C ≠ 0 := by
      rintro rfl; rw [rank_zero] at h1; exact zero_ne_one h1
    refine ⟨hC, ?_⟩
    rw [Matrix.rank, finrank_eq_one_iff'] at h1
    obtain ⟨⟨u, hu⟩, -, hspan⟩ := h1
    have hcol : ∀ j, ∃ c : ℂ, c • u = fun i => C i j := by
      intro j
      obtain ⟨c, hc⟩ := hspan ⟨C.mulVecLin (Pi.single j 1), LinearMap.mem_range_self _ _⟩
      refine ⟨c, ?_⟩
      have := congrArg Subtype.val hc
      simp only [SetLike.val_smul] at this
      rw [this]
      funext i
      simp
    choose c hc using hcol
    refine ⟨u, c, ?_⟩
    ext i j
    have := congrFun (hc j) i
    simp only [Pi.smul_apply, smul_eq_mul] at this
    rw [vecMulVec_apply, ← this, mul_comm]
  · rintro ⟨hC, x, y, rfl⟩
    apply le_antisymm (rank_vecMulVec_le x y)
    rcases Nat.eq_zero_or_pos (vecMulVec x y).rank with h | h
    · exact absurd (hzero _ h) hC
    · exact h

end Entanglement

end AMTO
