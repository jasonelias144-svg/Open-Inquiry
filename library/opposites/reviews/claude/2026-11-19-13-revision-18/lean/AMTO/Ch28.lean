/-
A Mathematical Theory of Opposites, Lean companion. Chapter 28: linear maps, kernels,
rank-nullity, orthogonality, orthogonal decomposition.
-/
import Mathlib

namespace AMTO

open Module

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

/-- Result 28.2.2. A linear map sends 0 to 0 and `-v` to `-A v`; it is determined by its
values on a basis. -/
theorem result_28_2_2 (A : V →ₗ[K] W) (v : V) {ι : Type*} (b : Basis ι K V) (B : V →ₗ[K] W)
    (h : ∀ i, A (b i) = B (b i)) :
    A 0 = 0 ∧ A (-v) = -A v ∧ A = B :=
  ⟨map_zero A, map_neg A v, b.ext h⟩

/-- The remark under 28.2.2: on `ℝ`, the map `y ↦ log K - y` (`K > 0`) is linear exactly
when `K = 1`. -/
theorem result_28_2_2_affine (c : ℝ) (hc : 0 < c) :
    (∃ L : ℝ →ₗ[ℝ] ℝ, ∀ y, L y = Real.log c - y) ↔ c = 1 := by
  constructor
  · rintro ⟨L, hL⟩
    have h0 := hL 0
    rw [map_zero, sub_zero] at h0
    exact Real.eq_one_of_pos_of_log_eq_zero hc h0.symm
  · rintro rfl
    exact ⟨-LinearMap.id, fun y => by simp⟩

/-- Result 28.3.2. `A` is injective exactly when its kernel is `{0}`, surjective exactly when
its image is `W`. -/
theorem result_28_3_2 (A : V →ₗ[K] W) :
    (Function.Injective A ↔ LinearMap.ker A = ⊥) ∧ (Function.Surjective A ↔ LinearMap.range A = ⊤) :=
  ⟨LinearMap.ker_eq_bot.symm, LinearMap.range_eq_top.symm⟩

/-- Result 28.3.3. The inverse of a bijective linear map is linear. -/
theorem result_28_3_3 (A : V →ₗ[K] W) (hA : Function.Bijective A) :
    ∃ B : W →ₗ[K] V, (∀ v, B (A v) = v) ∧ (∀ w, A (B w) = w) := by
  let e := LinearEquiv.ofBijective A hA
  exact ⟨e.symm.toLinearMap, fun v => e.symm_apply_apply v, fun w => e.apply_symm_apply w⟩

/-- Result 28.3.4. Rank-nullity: `dim V = dim ker A + dim im A` for finite-dimensional `V`. -/
theorem result_28_3_4 [FiniteDimensional K V] (A : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker A) + finrank K (LinearMap.range A) := by
  rw [← LinearMap.finrank_range_add_finrank_ker A, add_comm]

/-- Result 28.3.5. For finite-dimensional `V` and `W` of equal dimension, injectivity and
surjectivity are equivalent. -/
theorem result_28_3_5 [FiniteDimensional K V] [FiniteDimensional K W] (A : V →ₗ[K] W)
    (h : finrank K V = finrank K W) : Function.Injective A ↔ Function.Surjective A :=
  LinearMap.injective_iff_surjective_of_finrank_eq_finrank h

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Result 28.6.1. Nonzero orthogonal vectors are independent: `αu + βv = 0` forces
`α = β = 0`. Independence alone does not force a zero inner product. -/
theorem result_28_6_1 (u v : E) (hu : u ≠ 0) (hv : v ≠ 0) (huv : inner ℝ u v = 0)
    (α β : ℝ) (h : α • u + β • v = 0) : α = 0 ∧ β = 0 := by
  have h1 := congrArg (fun w => inner ℝ u w) h
  have h2 := congrArg (fun w => inner ℝ v w) h
  have hvu : inner ℝ v u = 0 := by rw [real_inner_comm]; exact huv
  simp only [inner_add_right, inner_smul_right, inner_zero_right, huv, hvu, mul_zero,
    add_zero, zero_add] at h1 h2
  have hu' : inner ℝ u u ≠ 0 := by simpa using hu
  have hv' : inner ℝ v v ≠ 0 := by simpa using hv
  constructor
  · have : α * inner ℝ u u = 0 := by linarith
    exact (mul_eq_zero.1 this).resolve_right hu'
  · have : β * inner ℝ v v = 0 := by linarith
    exact (mul_eq_zero.1 this).resolve_right hv'

theorem result_28_6_1_example :
    LinearIndependent ℝ ![(1, 0), ((1, 1) : ℝ × ℝ)] ∧ (1 : ℝ) * 1 + 0 * 1 ≠ 0 := by
  refine ⟨?_, by norm_num⟩
  rw [LinearIndependent.pair_iff]
  intro s t h
  simp only [Prod.smul_mk, smul_eq_mul, mul_one, mul_zero, Prod.mk_add_mk, add_zero,
    Prod.mk_eq_zero, zero_add] at h
  constructor <;> linarith [h.1, h.2]

/-- Result 28.9.2. For a finite-dimensional subspace `F` of an inner product space, every
vector decomposes uniquely into a component in `F` and a component in `Fᗮ`. -/
theorem result_28_9_2 (F : Submodule ℝ E) [FiniteDimensional ℝ F] (v : E) :
    ∃! p : E × E, p.1 ∈ F ∧ p.2 ∈ Fᗮ ∧ v = p.1 + p.2 := by
  have hc : IsCompl F Fᗮ := Submodule.isCompl_orthogonal_of_hasOrthogonalProjection
  obtain ⟨a, b, hab, huniq⟩ := Submodule.existsUnique_add_of_isCompl hc v
  refine ⟨((a : E), (b : E)), ⟨a.2, b.2, hab.symm⟩, ?_⟩
  rintro ⟨x, y⟩ ⟨hx, hy, hv⟩
  obtain ⟨h1, h2⟩ := huniq ⟨x, hx⟩ ⟨y, hy⟩ hv.symm
  rw [Prod.mk.injEq]
  exact ⟨congrArg Subtype.val h1, congrArg Subtype.val h2⟩

/-- The example under 28.9.2: `P(x,y) = (x,0)` on `ℝ²` satisfies `P² = P`, has kernel the
vertical axis and erases `y`. -/
theorem result_28_9_2_example :
    let P : ℝ × ℝ → ℝ × ℝ := fun p => (p.1, 0)
    (∀ p, P (P p) = P p) ∧ (∀ p, P p = 0 ↔ p.1 = 0) ∧ P (3, 1) = P (3, 2) := by
  intro P
  refine ⟨fun p => rfl, fun p => ?_, rfl⟩
  simp [P, Prod.ext_iff]

end AMTO
