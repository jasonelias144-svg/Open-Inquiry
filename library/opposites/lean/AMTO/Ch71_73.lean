/-
A Mathematical Theory of Opposites, Lean companion. Chapters 71 and 73: the phase oracle,
Grover's rotation and its stopping point, and the Boolean, fuzzy and quantum correspondences.
-/
import Mathlib
import AMTO.Ch65_68

namespace AMTO

open Real

section Oracle

/-- The Boolean oracle `U_f |x⟩|y⟩ = |x⟩|y ⊕ f(x)⟩`, acting on amplitudes. -/
def Uor {X : Type*} (f : X → Bool) (ψ : X × Bool → ℂ) : X × Bool → ℂ :=
  fun p => ψ (p.1, xor p.2 (f p.1))

/-- Result 71.2.2. With the target prepared as `|−⟩ ∝ |0⟩ - |1⟩`, the oracle multiplies each
input branch by `(-1)^{f(x)}`: `U_f(Σ αₓ |x⟩|−⟩) = Σ (-1)^{f(x)} αₓ |x⟩|−⟩`. -/
theorem result_71_2_2_kickback {X : Type*} (f : X → Bool) (α : X → ℂ) :
    Uor f (fun p => α p.1 * (if p.2 then -1 else 1))
      = fun p => (if f p.1 then -1 else 1) * α p.1 * (if p.2 then -1 else 1) := by
  funext ⟨x, y⟩
  rcases hfx : f x with _ | _ <;> cases y <;> simp [Uor, hfx]

open Matrix in
/-- Result 71.2.2. The phase oracle `O_w = I - 2|w⟩⟨w|` is Hermitian and squares to `I`, hence
unitary and norm preserving. -/
theorem result_71_2_2_oracle {N : ℕ} (w : Fin N) :
    let E : Matrix (Fin N) (Fin N) ℂ := Matrix.single w w 1
    let O : Matrix (Fin N) (Fin N) ℂ := 1 - (2 : ℂ) • E
    Oᴴ = O ∧ O * O = 1 ∧ Oᴴ * O = 1 := by
  intro E O
  have hE : E * E = E := by simp [E, Matrix.single_mul_single_same]
  have hH : Oᴴ = O := by
    simp [O, E, Matrix.conjTranspose_sub, Matrix.conjTranspose_single]
  have hsq : O * O = 1 := by
    simp only [O, sub_mul, mul_sub, Matrix.one_mul, Matrix.mul_one, Matrix.smul_mul,
      Matrix.mul_smul, hE, smul_smul]
    module
  exact ⟨hH, hsq, by rw [hH, hsq]⟩

end Oracle

section Grover

/-- Definition 71.5.1: in the plane `(|w⟩, |r⟩)` the iterate is the rotation by `2θ`, and
`G^k |s⟩ = sin((2k+1)θ)|w⟩ + cos((2k+1)θ)|r⟩`. -/
noncomputable def grot (θ : ℝ) (v : ℝ × ℝ) : ℝ × ℝ :=
  (cos (2 * θ) * v.1 + sin (2 * θ) * v.2, -sin (2 * θ) * v.1 + cos (2 * θ) * v.2)

theorem grover_iterates (θ : ℝ) (k : ℕ) :
    (grot θ)^[k] (sin θ, cos θ) = (sin ((2 * k + 1) * θ), cos ((2 * k + 1) * θ)) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply', ih]
    simp only [grot, Prod.mk.injEq]
    push_cast
    constructor
    · rw [show (2 * ((k : ℝ) + 1) + 1) * θ = 2 * θ + (2 * k + 1) * θ by ring, sin_add]; ring
    · rw [show (2 * ((k : ℝ) + 1) + 1) * θ = 2 * θ + (2 * k + 1) * θ by ring, cos_add]; ring

/-- Section 71.5: for `N = 4`, `θ = π/6`, the success after zero, one and two iterations is
`1/4, 1, 1/4`. -/
theorem grover_four :
    sin (π / 6) ^ 2 = 1 / 4 ∧ sin (3 * (π / 6)) ^ 2 = 1 ∧ sin (5 * (π / 6)) ^ 2 = 1 / 4 := by
  refine ⟨by rw [sin_pi_div_six]; norm_num, ?_, ?_⟩
  · rw [show 3 * (π / 6) = π / 2 by ring, sin_pi_div_two]; norm_num
  · rw [show 5 * (π / 6) = π - π / 6 by ring, sin_pi_sub, sin_pi_div_six]; norm_num

/-- Result 71.5.2. With `sin θ = 1/√N` (`N ≥ 2`) and `k` an integer within `1/2` of
`π/(4θ) - 1/2`, the success probability `sin²((2k+1)θ)` is at least `1 - 1/N`, and
`k ≤ (π/4)√N + 1/2 = O(√N)`. -/
theorem result_71_5_2 {N : ℕ} (hN : 2 ≤ N) (θ : ℝ) (hθ : sin θ = 1 / Real.sqrt N)
    (hθ0 : 0 < θ) (hθ1 : θ ≤ π / 2) (k : ℤ) (hk : |(k : ℝ) - (π / (4 * θ) - 1 / 2)| ≤ 1 / 2) :
    1 - 1 / (N : ℝ) ≤ sin ((2 * k + 1) * θ) ^ 2 ∧ (k : ℝ) ≤ π / 4 * Real.sqrt N + 1 / 2 := by
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have hsN : 0 < Real.sqrt N := Real.sqrt_pos.2 hNpos
  set δ := (2 * k + 1) * θ - π / 2 with hδ
  have hδθ : |δ| ≤ θ := by
    have e : δ = 2 * θ * ((k : ℝ) - (π / (4 * θ) - 1 / 2)) := by
      rw [hδ]; field_simp; ring
    rw [e, abs_mul, abs_of_pos (by positivity)]
    nlinarith [abs_nonneg ((k : ℝ) - (π / (4 * θ) - 1 / 2))]
  constructor
  · have hsin : sin ((2 * k + 1) * θ) = cos δ := by
      rw [show (2 * (k : ℝ) + 1) * θ = δ + π / 2 by rw [hδ]; ring, sin_add_pi_div_two]
    rw [hsin]
    have hcos : cos θ ≤ cos δ := by
      rw [← cos_abs δ]
      apply cos_le_cos_of_nonneg_of_le_pi (abs_nonneg δ) (by linarith [pi_pos]) hδθ
    have hcos0 : 0 ≤ cos θ := cos_nonneg_of_neg_pi_div_two_le_of_le (by linarith [pi_pos]) hθ1
    have h1 : cos θ ^ 2 = 1 - 1 / N := by
      rw [cos_sq', hθ, div_pow, Real.sq_sqrt hNpos.le]; ring
    rw [← h1]
    exact pow_le_pow_left₀ hcos0 hcos 2
  · have hθge : 1 / Real.sqrt N ≤ θ := by rw [← hθ]; exact sin_le hθ0.le
    have h1 : π / (4 * θ) ≤ π / 4 * Real.sqrt N := by
      rw [div_le_iff₀ (by positivity)]
      have : 1 ≤ θ * Real.sqrt N := by
        rw [div_le_iff₀ hsN] at hθge; linarith
      nlinarith [pi_pos]
    have := (abs_le.1 hk).2
    linarith

end Grover

section Correspondences

open Classical

variable {X : Type*}

/-- `Φ(A)(x) = 1` when `x ∈ A`, else `0`. -/
noncomputable def Phi (A : Set X) (x : X) : ℝ := if x ∈ A then 1 else 0

/-- Result 73.3.1. `Φ(A ∩ B) = min(Φ A, Φ B)`, `Φ(A ∪ B) = max(Φ A, Φ B)`, `Φ(X ∖ A) = 1 - Φ A`;
`Φ` is a bijection onto the binary-valued functions; it preserves and reflects inclusion;
symmetric difference is coordinatewise XOR (`|Φ A - Φ B|`); ordinary addition leaves the cube. -/
theorem result_73_3_1 (A B : Set X) :
    Phi (A ∩ B) = (fun x => min (Phi A x) (Phi B x)) ∧
    Phi (A ∪ B) = (fun x => max (Phi A x) (Phi B x)) ∧
    Phi Aᶜ = (fun x => 1 - Phi A x) ∧
    (A ⊆ B ↔ ∀ x, Phi A x ≤ Phi B x) ∧
    Phi (symmDiff A B) = (fun x => |Phi A x - Phi B x|) ∧
    (∀ f : X → ℝ, (∀ x, f x = 0 ∨ f x = 1) → ∃! C : Set X, Phi C = f) ∧
    (1 : ℝ) + 1 ∉ ({0, 1} : Set ℝ) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, by norm_num⟩
  · funext x; by_cases ha : x ∈ A <;> by_cases hb : x ∈ B <;> simp [Phi, ha, hb]
  · funext x; by_cases ha : x ∈ A <;> by_cases hb : x ∈ B <;> simp [Phi, ha, hb]
  · funext x; by_cases ha : x ∈ A <;> simp [Phi, ha]
  · constructor
    · intro h x; by_cases ha : x ∈ A
      · simp [Phi, ha, h ha]
      · by_cases hb : x ∈ B <;> simp [Phi, ha, hb]
    · intro h x hx
      have := h x
      by_contra hb
      simp [Phi, hx, hb] at this
      linarith
  · funext x
    by_cases ha : x ∈ A <;> by_cases hb : x ∈ B <;> simp [Phi, ha, hb, Set.mem_symmDiff]
  · intro f hf
    refine ⟨{x | f x = 1}, ?_, ?_⟩
    · funext x; rcases hf x with h | h <;> simp [Phi, h]
    · intro C hC
      ext x
      have := congrFun hC x
      by_cases hx : x ∈ C <;> simp [Phi, hx] at this ⊢ <;> linarith

/-- Result 73.4.2. No map from grades into a nontrivial Boolean algebra preserves standard
negation `μ ↦ 1 - μ`: the fixed grade `1/2` would need an element equal to its own complement. -/
theorem result_73_4_2_no_negation {B : Type*} [BooleanAlgebra B] [Nontrivial B] (f : ℝ → B)
    (hf : ∀ μ, f (1 - μ) = (f μ)ᶜ) : False := by
  have h := hf (1 / 2)
  rw [show (1 : ℝ) - 1 / 2 = 1 / 2 by norm_num] at h
  have hb : f (1 / 2) = ⊥ := by
    have : f (1 / 2) ⊓ (f (1 / 2))ᶜ = ⊥ := inf_compl_eq_bot
    rwa [← h, inf_idem] at this
  have ht : f (1 / 2) = ⊤ := by
    have : f (1 / 2) ⊔ (f (1 / 2))ᶜ = ⊤ := sup_compl_eq_top
    rwa [← h, sup_idem] at this
  exact bot_ne_top (hb.symm.trans ht)

/-- Result 73.4.2. Cuts preserve meet and join; on a one-point carrier `μ = 1/2` at `α = 1/2`
passes both `μ` and `1 - μ`; the grades `0.6` and `0.9` have the same `0.5`-cut. -/
theorem result_73_4_2_cuts (u v α : ℝ) :
    (α ≤ min u v ↔ α ≤ u ∧ α ≤ v) ∧ (α ≤ max u v ↔ α ≤ u ∨ α ≤ v) ∧
    ((1 / 2 : ℝ) ≤ 1 / 2 ∧ (1 / 2 : ℝ) ≤ 1 - 1 / 2) ∧
    ((0.5 : ℝ) ≤ 0.6 ∧ (0.5 : ℝ) ≤ 0.9) :=
  ⟨le_min_iff, le_max_iff, by norm_num, by norm_num⟩

end Correspondences

section Subspaces

open Classical Submodule

variable {X : Type*} [Fintype X]

/-- The coordinate subspace `J(A) = span{e_x : x ∈ A}` of `ℂ^X`. -/
noncomputable def Jsub (A : Set X) : Submodule ℂ (EuclideanSpace ℂ X) :=
  span ℂ ((fun x => EuclideanSpace.single x (1 : ℂ)) '' A)

lemma mem_Jsub (A : Set X) (v : EuclideanSpace ℂ X) : v ∈ Jsub A ↔ ∀ x, x ∉ A → v x = 0 := by
  constructor
  · intro hv
    induction hv using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨z, hz, rfl⟩ := hy
      intro x hx
      have : x ≠ z := fun h => hx (h ▸ hz)
      simp [Pi.single_apply, this]
    | zero => intro x _; simp
    | add y z _ _ hy hz => intro x hx; simp [hy x hx, hz x hx]
    | smul c y _ hy => intro x hx; simp [hy x hx]
  · intro h
    have hv : v = ∑ x, v x • EuclideanSpace.single x (1 : ℂ) := by
      ext i; simp [Pi.single_apply, mul_ite, mul_one, mul_zero, Finset.sum_ite_eq']
    rw [hv]
    apply Submodule.sum_mem
    intro x _
    by_cases hx : x ∈ A
    · exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨x, hx, rfl⟩)
    · rw [h x hx, zero_smul]; exact Submodule.zero_mem _

/-- Result 73.5.1. `J(A ∩ B) = J(A) ∧ J(B)`, `J(A ∪ B) = J(A) ∨ J(B)`, `J(X ∖ A) = J(A)^⊥`,
`A ⊆ B ↔ J(A) ⊆ J(B)`, `J(∅) = 0`, `J(X) = H`. -/
theorem result_73_5_1 (A B : Set X) :
    Jsub (A ∩ B) = Jsub A ⊓ Jsub B ∧ Jsub (A ∪ B) = Jsub A ⊔ Jsub B ∧ Jsub Aᶜ = (Jsub A)ᗮ ∧
    (A ⊆ B ↔ Jsub A ≤ Jsub B) ∧ Jsub (∅ : Set X) = ⊥ ∧ Jsub (Set.univ : Set X) = ⊤ := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · ext v
    simp only [Submodule.mem_inf, mem_Jsub]
    constructor
    · intro h; exact ⟨fun x hx => h x (fun h' => hx h'.1), fun x hx => h x (fun h' => hx h'.2)⟩
    · rintro ⟨ha, hb⟩ x hx
      by_cases hxa : x ∈ A
      · exact hb x (fun hxb => hx ⟨hxa, hxb⟩)
      · exact ha x hxa
  · simp only [Jsub, Set.image_union, Submodule.span_union]
  · ext v
    rw [mem_Jsub, Submodule.mem_orthogonal]
    constructor
    · intro h u hu
      rw [mem_Jsub] at hu
      simp only [EuclideanSpace.inner_eq_star_dotProduct, dotProduct]
      apply Finset.sum_eq_zero
      intro x _
      by_cases hx : x ∈ A
      · simp [h x (by simpa using hx)]
      · simp [hu x hx]
    · intro h x hx
      simp only [Set.mem_compl_iff, not_not] at hx
      have := h (EuclideanSpace.single x 1) (Submodule.subset_span ⟨x, hx, rfl⟩)
      simpa [EuclideanSpace.inner_single_left] using this
  · constructor
    · intro h; exact Submodule.span_mono (Set.image_mono h)
    · intro h x hx
      have hmem : EuclideanSpace.single x (1 : ℂ) ∈ Jsub B := h (Submodule.subset_span ⟨x, hx, rfl⟩)
      rw [mem_Jsub] at hmem
      by_contra hxb
      have := hmem x hxb
      simp at this
  · simp [Jsub]
  · rw [eq_top_iff]; intro v _; rw [mem_Jsub]; intro x hx; exact absurd (Set.mem_univ x) hx

/-- Result 73.6.1. No injective map of the qubit subspace lattice into a Boolean algebra
preserves both meet and join. -/
theorem result_73_6_1 {B : Type*} [BooleanAlgebra B]
    (f : Submodule ℂ (Fin 2 → ℂ) → B) (hinj : Function.Injective f)
    (hinf : ∀ x y, f (x ⊓ y) = f x ⊓ f y) (hsup : ∀ x y, f (x ⊔ y) = f x ⊔ f y) : False := by
  obtain ⟨-, h1, h2, h3, h4, h5⟩ := result_67_4_1
  set A : Submodule ℂ (Fin 2 → ℂ) := Submodule.span ℂ {![1, 0]}
  set Bs : Submodule ℂ (Fin 2 → ℂ) := Submodule.span ℂ {![1, 1]}
  set C : Submodule ℂ (Fin 2 → ℂ) := Submodule.span ℂ {![1, -1]}
  have hdist : f (A ⊓ (Bs ⊔ C)) = f ((A ⊓ Bs) ⊔ (A ⊓ C)) := by
    rw [hinf, hsup, hsup, hinf, hinf, inf_sup_left]
  have := hinj hdist
  rw [h1, h4] at this
  exact h5 this

end Subspaces

end AMTO
