/-
A Mathematical Theory of Opposites, Lean companion. Section 68.13: the singlet mixed with
white noise, its separability boundary, and a CHSH test.
-/
import Mathlib

namespace AMTO

namespace Werner

open Matrix ComplexOrder
open scoped Kronecker

/-- Two-qubit basis labels `(a, b)`. -/
abbrev Q := Fin 2 × Fin 2

/-- The Pauli matrices. -/
def σX : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]
def σY : Matrix (Fin 2) (Fin 2) ℂ := !![0, -Complex.I; Complex.I, 0]
def σZ : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]

/-- `ρ_v = v ρ_s + (1 - v) I₄/4`, with `ρ_s` the singlet projector
(`ψ = (|01⟩ - |10⟩)/√2`). -/
noncomputable def rho (v : ℝ) : Matrix Q Q ℂ := fun x y =>
  ((1 - v) / 4 : ℝ) * (if x = y then 1 else 0) +
  (v : ℂ) * (if x = (0, 1) ∧ y = (0, 1) then 1 / 2 else if x = (1, 0) ∧ y = (1, 0) then 1 / 2
    else if x = (0, 1) ∧ y = (1, 0) then -1 / 2 else if x = (1, 0) ∧ y = (0, 1) then -1 / 2 else 0)

/-- `I ⊗ I` and `X⊗X + Y⊗Y + Z⊗Z`. -/
def II : Matrix Q Q ℂ := (1 : Matrix (Fin 2) (Fin 2) ℂ) ⊗ₖ (1 : Matrix (Fin 2) (Fin 2) ℂ)
def SS : Matrix Q Q ℂ := σX ⊗ₖ σX + σY ⊗ₖ σY + σZ ⊗ₖ σZ

/-- Result 68.13.1, the family in Pauli form: `ρ_v = (1/4)(I⊗I - v (X⊗X + Y⊗Y + Z⊗Z))`; at
`v = 1/3` this is the displayed `ρ_{1/3}`. -/
theorem rho_pauli (v : ℝ) : rho v = (1 / 4 : ℂ) • (II - (v : ℂ) • SS) := by
  ext ⟨a, b⟩ ⟨c, d⟩
  fin_cases a <;> fin_cases b <;> fin_cases c <;> fin_cases d <;>
    simp [rho, II, SS, σX, σY, σZ, kroneckerMap_apply] <;> push_cast <;> ring_nf <;>
    simp [Complex.I_sq] <;> ring

noncomputable def r2 : ℂ := ((Real.sqrt 2)⁻¹ : ℝ)

lemma r2_sq : r2 * r2 = 1 / 2 := by
  simp only [r2]
  rw [← Complex.ofReal_mul, ← mul_inv, Real.mul_self_sqrt (by norm_num)]
  push_cast; ring

lemma star_r2 : star r2 = r2 := by simp [r2]

/-- The six one-qubit states: `|j±⟩⟨j±| = (I ± σ_j)/2`, each the projector `u u†` of a unit
vector `u`, hence positive semidefinite. -/
theorem halves :
    (1 / 2 : ℂ) • (1 + σX) = vecMulVec ![r2, r2] (star ![r2, r2]) ∧
    (1 / 2 : ℂ) • (1 - σX) = vecMulVec ![r2, -r2] (star ![r2, -r2]) ∧
    (1 / 2 : ℂ) • (1 + σY) = vecMulVec ![r2, Complex.I * r2] (star ![r2, Complex.I * r2]) ∧
    (1 / 2 : ℂ) • (1 - σY) = vecMulVec ![r2, -Complex.I * r2] (star ![r2, -Complex.I * r2]) ∧
    (1 / 2 : ℂ) • (1 + σZ) = vecMulVec ![1, 0] (star ![1, 0]) ∧
    (1 / 2 : ℂ) • (1 - σZ) = vecMulVec ![0, 1] (star ![0, 1]) := by
  have h := r2_sq
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> ext i j <;> fin_cases i <;> fin_cases j <;>
    simp [vecMulVec_apply, σX, σY, σZ, star_r2] <;> ring_nf <;>
    simp [Complex.I_sq] <;> ring_nf <;>
    first | linear_combination (-2) * h | linear_combination 2 * h | linear_combination h | linear_combination -h

lemma halves_psd : ∀ P ∈ ({σX, σY, σZ} : Finset (Matrix (Fin 2) (Fin 2) ℂ)),
    ((1 / 2 : ℂ) • (1 + P)).PosSemidef ∧ ((1 / 2 : ℂ) • (1 - P)).PosSemidef := by
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := halves
  intro P hP
  simp only [Finset.mem_insert, Finset.mem_singleton] at hP
  rcases hP with rfl | rfl | rfl
  · rw [h1, h2]; exact ⟨posSemidef_vecMulVec_self_star _, posSemidef_vecMulVec_self_star _⟩
  · rw [h3, h4]; exact ⟨posSemidef_vecMulVec_self_star _, posSemidef_vecMulVec_self_star _⟩
  · rw [h5, h6]; exact ⟨posSemidef_vecMulVec_self_star _, posSemidef_vecMulVec_self_star _⟩

/-- Result 68.13.1. The uniform mixture of the six product preparations `|j+⟩|j-⟩` and
`|j-⟩|j+⟩` (`j = X, Y, Z`), with `|j±⟩⟨j±| = (I ± σ_j)/2`, is `ρ_{1/3}`. -/
theorem six_products :
    (1 / 6 : ℂ) • ∑ P ∈ ({σX, σY, σZ} : Finset (Matrix (Fin 2) (Fin 2) ℂ)),
        (((1 / 2 : ℂ) • (1 + P)) ⊗ₖ ((1 / 2 : ℂ) • (1 - P)) +
          ((1 / 2 : ℂ) • (1 - P)) ⊗ₖ ((1 / 2 : ℂ) • (1 + P)))
      = rho (1 / 3) := by
  have hXY : σX ≠ σY := by
    intro h; have := congrFun (congrFun h 0) 1; simp [σX, σY] at this
    have := congrArg Complex.im this; simp at this
  have hXZ : σX ≠ σZ := by
    intro h; have := congrFun (congrFun h 0) 0; simp [σX, σZ] at this
  have hYZ : σY ≠ σZ := by
    intro h; have := congrFun (congrFun h 0) 0; simp [σY, σZ] at this
  rw [Finset.sum_insert (by simp [hXY, hXZ]), Finset.sum_insert (by simp [hYZ]),
    Finset.sum_singleton]
  ext ⟨a, b⟩ ⟨c, d⟩
  fin_cases a <;> fin_cases b <;> fin_cases c <;> fin_cases d <;>
    simp [rho, σX, σY, σZ, kroneckerMap_apply] <;> push_cast <;> ring_nf <;>
    simp [Complex.I_sq] <;> ring_nf

/-- Result 68.13.1. For `0 ≤ v ≤ 1/3`, `ρ_v = 3v ρ_{1/3} + (1 - 3v) I₄/4`, a convex combination
of `ρ_{1/3}` and the maximally mixed state (itself the average of the four computational product
states): an explicit separable decomposition. -/
theorem below_third (v : ℝ) :
    rho v = ((3 * v : ℝ) : ℂ) • rho (1 / 3) + ((1 - 3 * v : ℝ) : ℂ) • ((1 / 4 : ℂ) • II) := by
  rw [rho_pauli, rho_pauli]
  push_cast
  module

/-- The partial transpose on `B`: `|a,b⟩⟨c,d| ↦ |a,d⟩⟨c,b|`. -/
def ptB (M : Matrix Q Q ℂ) : Matrix Q Q ℂ := fun x y => M (x.1, y.2) (y.1, x.2)

lemma ptB_kronecker (A B : Matrix (Fin 2) (Fin 2) ℂ) : ptB (A ⊗ₖ B) = A ⊗ₖ Bᵀ := by
  ext ⟨a, b⟩ ⟨c, d⟩; simp [ptB, kroneckerMap_apply]

lemma ptB_sum {ι : Type*} (s : Finset ι) (f : ι → Matrix Q Q ℂ) :
    ptB (∑ k ∈ s, f k) = ∑ k ∈ s, ptB (f k) := by
  ext x y; simp [ptB, Matrix.sum_apply]

lemma ptB_smul (c : ℂ) (M : Matrix Q Q ℂ) : ptB (c • M) = c • ptB M := by
  ext x y; simp [ptB]

/-- A separable two-qubit state: a convex combination of products of local states. -/
def Separable (ρ : Matrix Q Q ℂ) : Prop :=
  ∃ (ι : Type) (_ : Fintype ι) (p : ι → ℝ) (A B : ι → Matrix (Fin 2) (Fin 2) ℂ),
    (∀ k, 0 ≤ p k) ∧ (∀ k, (A k).PosSemidef ∧ (B k).PosSemidef) ∧
    ρ = ∑ k, ((p k : ℝ) : ℂ) • (A k ⊗ₖ B k)

/-- Result 68.13.1. Every separable state's partial transpose is positive: it is a convex sum
of `ρ_A ⊗ ρ_Bᵀ`, each positive. -/
theorem separable_ptB_posSemidef (ρ : Matrix Q Q ℂ) (h : Separable ρ) : (ptB ρ).PosSemidef := by
  obtain ⟨ι, _, p, A, B, hp, hAB, rfl⟩ := h
  rw [ptB_sum]
  apply Matrix.posSemidef_sum
  intro k _
  rw [ptB_smul, ptB_kronecker]
  exact ((hAB k).1.kronecker (hAB k).2.transpose).smul (by exact_mod_cast hp k)

/-- Result 68.13.1. The partial transpose of `ρ_v` has eigenvalue `(1 - 3v)/4` on
`Φ⁺ ∝ (1,0,0,1)` and `(1 + v)/4` on `Φ⁻ ∝ (1,0,0,-1)`, `Ψ⁺ ∝ (0,1,1,0)`, `Ψ⁻ ∝ (0,1,-1,0)`: four
orthogonal eigenvectors, so these are all its eigenvalues. -/
theorem ptB_eigen (v : ℝ) :
    let Φp : Q → ℂ := fun x => if x = (0, 0) ∨ x = (1, 1) then 1 else 0
    let Φm : Q → ℂ := fun x => if x = (0, 0) then 1 else if x = (1, 1) then -1 else 0
    let Ψp : Q → ℂ := fun x => if x = (0, 1) ∨ x = (1, 0) then 1 else 0
    let Ψm : Q → ℂ := fun x => if x = (0, 1) then 1 else if x = (1, 0) then -1 else 0
    ptB (rho v) *ᵥ Φp = (((1 - 3 * v) / 4 : ℝ) : ℂ) • Φp ∧
    ptB (rho v) *ᵥ Φm = (((1 + v) / 4 : ℝ) : ℂ) • Φm ∧
    ptB (rho v) *ᵥ Ψp = (((1 + v) / 4 : ℝ) : ℂ) • Ψp ∧
    ptB (rho v) *ᵥ Ψm = (((1 + v) / 4 : ℝ) : ℂ) • Ψm := by
  intro Φp Φm Ψp Ψm
  refine ⟨?_, ?_, ?_, ?_⟩ <;> funext ⟨a, b⟩ <;> fin_cases a <;> fin_cases b <;>
    simp [mulVec, dotProduct, Fintype.sum_prod_type, ptB, rho, Φp, Φm, Ψp, Ψm] <;>
    push_cast <;> ring

/-- Result 68.13.1. For `v > 1/3`, `ρ_v` is entangled: `⟨Φ⁺|ρ_v^{T_B}|Φ⁺⟩ < 0`, which no separable
state allows. For `0 ≤ v ≤ 1/3` it is separable (by `six_products` and `below_third`). -/
theorem entangled_above_third (v : ℝ) (hv : 1 / 3 < v) : ¬ Separable (rho v) := by
  intro h
  have hpsd := separable_ptB_posSemidef _ h
  set Φp : Q → ℂ := fun x => if x = (0, 0) ∨ x = (1, 1) then 1 else 0 with hΦ
  have hval : star Φp ⬝ᵥ (ptB (rho v) *ᵥ Φp) = (((1 - 3 * v) / 2 : ℝ) : ℂ) := by
    rw [(ptB_eigen v).1]
    simp [dotProduct, Fintype.sum_prod_type, hΦ]
    push_cast; ring
  have hnn := hpsd.dotProduct_mulVec_nonneg Φp
  rw [hval] at hnn
  have : (0 : ℝ) ≤ (1 - 3 * v) / 2 := by exact_mod_cast hnn
  linarith

/-- Result 68.13.1. For `0 ≤ v ≤ 1/3`, `ρ_v` is separable: the six product preparations with
weight `3v/6` each and the maximally mixed product state `(I/2) ⊗ (I/2)` with weight `1 - 3v`. -/
theorem separable_below_third (v : ℝ) (h0 : 0 ≤ v) (h1 : v ≤ 1 / 3) : Separable (rho v) := by
  classical
  let P : Fin 7 → Matrix (Fin 2) (Fin 2) ℂ × Matrix (Fin 2) (Fin 2) ℂ := ![
    ((1 / 2 : ℂ) • (1 + σX), (1 / 2 : ℂ) • (1 - σX)), ((1 / 2 : ℂ) • (1 - σX), (1 / 2 : ℂ) • (1 + σX)),
    ((1 / 2 : ℂ) • (1 + σY), (1 / 2 : ℂ) • (1 - σY)), ((1 / 2 : ℂ) • (1 - σY), (1 / 2 : ℂ) • (1 + σY)),
    ((1 / 2 : ℂ) • (1 + σZ), (1 / 2 : ℂ) • (1 - σZ)), ((1 / 2 : ℂ) • (1 - σZ), (1 / 2 : ℂ) • (1 + σZ)),
    ((1 / 2 : ℂ) • 1, (1 / 2 : ℂ) • 1)]
  let p : Fin 7 → ℝ := ![v / 2, v / 2, v / 2, v / 2, v / 2, v / 2, 1 - 3 * v]
  refine ⟨Fin 7, inferInstance, p, fun k => (P k).1, fun k => (P k).2, ?_, ?_, ?_⟩
  · intro k; fin_cases k <;> simp [p] <;> first | linarith | norm_num
  · have hX := halves_psd σX (by simp)
    have hY := halves_psd σY (by simp)
    have hZ := halves_psd σZ (by simp)
    have hhalf : (0 : ℂ) ≤ 1 / 2 := by
      rw [show (1 / 2 : ℂ) = ((1 / 2 : ℝ) : ℂ) by push_cast; ring]
      exact_mod_cast (by norm_num : (0 : ℝ) ≤ 1 / 2)
    have hI : ((1 / 2 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)).PosSemidef :=
      PosSemidef.one.smul hhalf
    intro k
    fin_cases k
    · exact ⟨hX.1, hX.2⟩
    · exact ⟨hX.2, hX.1⟩
    · exact ⟨hY.1, hY.2⟩
    · exact ⟨hY.2, hY.1⟩
    · exact ⟨hZ.1, hZ.2⟩
    · exact ⟨hZ.2, hZ.1⟩
    · exact ⟨hI, hI⟩
  · rw [below_third, ← six_products]
    ext ⟨a, b⟩ ⟨c, d⟩
    rw [Fin.sum_univ_seven]
    have hXY : σX ≠ σY := by
      intro h; have := congrFun (congrFun h 0) 1; simp [σX, σY] at this
      have := congrArg Complex.im this; simp at this
    have hXZ : σX ≠ σZ := by
      intro h; have := congrFun (congrFun h 0) 0; simp [σX, σZ] at this
    have hYZ : σY ≠ σZ := by
      intro h; have := congrFun (congrFun h 0) 0; simp [σY, σZ] at this
    rw [Finset.sum_insert (by simp [hXY, hXZ]), Finset.sum_insert (by simp [hYZ]),
      Finset.sum_singleton]
    fin_cases a <;> fin_cases b <;> fin_cases c <;> fin_cases d <;>
      simp [P, p, II, σX, σY, σZ, kroneckerMap_apply] <;> push_cast <;> ring_nf

/-- The spin observable along a real axis `a`: `a·σ = a₀ X + a₁ Y + a₂ Z`. -/
noncomputable def sig (a : Fin 3 → ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (a 0 : ℂ) • σX + (a 1 : ℂ) • σY + (a 2 : ℂ) • σZ

/-- Section 68.13: every member of the family has correlation `E_v(a, b) = -v a·b`:
`tr[ρ_v (a·σ ⊗ b·σ)] = -v (a₀b₀ + a₁b₁ + a₂b₂)`. -/
theorem correlation (v : ℝ) (a b : Fin 3 → ℝ) :
    trace (rho v * (sig a ⊗ₖ sig b)) = ((-v * (a 0 * b 0 + a 1 * b 1 + a 2 * b 2) : ℝ) : ℂ) := by
  simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Fintype.sum_prod_type, Fin.sum_univ_two,
    kroneckerMap_apply]
  simp [rho, sig, σX, σY, σZ]
  push_cast
  ring_nf
  simp [Complex.I_sq]
  ring

/-- Result 68.13.1, the CHSH bound. With correlations `E(a, b) = -v a·b` for unit Pauli axes,
`|S| ≤ v (‖b₀ + b₁‖ + ‖b₀ - b₁‖) ≤ 2√2 v`. -/
theorem chsh_bound (v : ℝ) (hv : 0 ≤ v) (a₀ a₁ b₀ b₁ : EuclideanSpace ℝ (Fin 3))
    (ha₀ : ‖a₀‖ = 1) (ha₁ : ‖a₁‖ = 1) (hb₀ : ‖b₀‖ = 1) (hb₁ : ‖b₁‖ = 1) :
    let E : EuclideanSpace ℝ (Fin 3) → EuclideanSpace ℝ (Fin 3) → ℝ := fun a b => -v * inner ℝ a b
    |E a₀ b₀ + E a₀ b₁ + E a₁ b₀ - E a₁ b₁| ≤ v * (‖b₀ + b₁‖ + ‖b₀ - b₁‖) ∧
    v * (‖b₀ + b₁‖ + ‖b₀ - b₁‖) ≤ 2 * Real.sqrt 2 * v := by
  intro E
  constructor
  · have e : E a₀ b₀ + E a₀ b₁ + E a₁ b₀ - E a₁ b₁
        = -v * (inner ℝ a₀ (b₀ + b₁) + inner ℝ a₁ (b₀ - b₁)) := by
      simp only [E, inner_add_right, inner_sub_right]; ring
    rw [e, abs_mul, abs_neg, abs_of_nonneg hv]
    apply mul_le_mul_of_nonneg_left _ hv
    calc |inner ℝ a₀ (b₀ + b₁) + inner ℝ a₁ (b₀ - b₁)|
        ≤ |inner ℝ a₀ (b₀ + b₁)| + |inner ℝ a₁ (b₀ - b₁)| := abs_add_le _ _
      _ ≤ ‖a₀‖ * ‖b₀ + b₁‖ + ‖a₁‖ * ‖b₀ - b₁‖ :=
          add_le_add (abs_real_inner_le_norm _ _) (abs_real_inner_le_norm _ _)
      _ = ‖b₀ + b₁‖ + ‖b₀ - b₁‖ := by rw [ha₀, ha₁, one_mul, one_mul]
  · have hpar : ‖b₀ + b₁‖ ^ 2 + ‖b₀ - b₁‖ ^ 2 = 4 := by
      rw [norm_add_sq_real, norm_sub_sq_real, hb₀, hb₁]; ring
    have hs : (‖b₀ + b₁‖ + ‖b₀ - b₁‖) ^ 2 ≤ (2 * Real.sqrt 2) ^ 2 := by
      rw [mul_pow, Real.sq_sqrt (by norm_num)]
      nlinarith [sq_nonneg (‖b₀ + b₁‖ - ‖b₀ - b₁‖)]
    have hAB := (pow_le_pow_iff_left₀ (by positivity) (by positivity) two_ne_zero).1 hs
    calc v * (‖b₀ + b₁‖ + ‖b₀ - b₁‖) ≤ v * (2 * Real.sqrt 2) := mul_le_mul_of_nonneg_left hAB hv
      _ = 2 * Real.sqrt 2 * v := by ring

/-- Result 68.13.1, attainment: orthogonal Bob axes and aligned Alice axes give `|S| = 2√2 v`;
so the CHSH tests violate `2` exactly when `v > 1/√2`, while entanglement begins above `1/3`. -/
theorem chsh_attained (v : ℝ) :
    let e : Fin 3 → EuclideanSpace ℝ (Fin 3) := fun i => EuclideanSpace.single i 1
    let b₀ := e 0
    let b₁ := e 1
    let a₀ := (-(Real.sqrt 2)⁻¹ : ℝ) • (b₀ + b₁)
    let a₁ := (-(Real.sqrt 2)⁻¹ : ℝ) • (b₀ - b₁)
    let E : EuclideanSpace ℝ (Fin 3) → EuclideanSpace ℝ (Fin 3) → ℝ := fun a b => -v * inner ℝ a b
    E a₀ b₀ + E a₀ b₁ + E a₁ b₀ - E a₁ b₁ = 2 * Real.sqrt 2 * v ∧
    (2 < 2 * Real.sqrt 2 * v ↔ (Real.sqrt 2)⁻¹ < v) := by
  intro e b₀ b₁ a₀ a₁ E
  have hs : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs0 : 0 < Real.sqrt 2 := by positivity
  constructor
  · simp [E, a₀, a₁, b₀, b₁, e, inner_add_left, inner_sub_left, inner_add_right, inner_sub_right,
      inner_smul_left, EuclideanSpace.inner_single_left]
    field_simp
    rw [hs]; ring
  · constructor
    · intro h
      rw [inv_lt_iff_one_lt_mul₀ hs0]; nlinarith
    · intro h
      rw [inv_lt_iff_one_lt_mul₀ hs0] at h; nlinarith

end Werner

end AMTO
