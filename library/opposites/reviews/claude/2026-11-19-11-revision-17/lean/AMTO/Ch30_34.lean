/-
A Mathematical Theory of Opposites, Lean companion. Chapters 30, 32 and 34: an invariant that
gives stability, typed relations, reconstruction from pairwise projections.
-/
import Mathlib

namespace AMTO

open Filter

/-- Result 30.6.1. For a norm-preserving linear map `Q` (an orthogonal matrix) on a real
normed space: the norm is invariant, `‖Qⁿ x‖ = ‖x‖`, zero is an equilibrium, zero is stable
(small initial norms stay equally small) and zero is not attracting (a nonzero state never
approaches zero). -/
theorem result_30_6_1 {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (Q : E →ₗᵢ[ℝ] E) :
    (∀ x, ‖Q x‖ = ‖x‖) ∧ (∀ x (n : ℕ), ‖Q^[n] x‖ = ‖x‖) ∧ Q 0 = 0 ∧
    (∀ ε > 0, ∃ δ > 0, ∀ x, ‖x‖ < δ → ∀ n : ℕ, ‖Q^[n] x‖ < ε) ∧
    (∀ x, x ≠ 0 → ¬ Tendsto (fun n : ℕ => Q^[n] x) atTop (nhds 0)) := by
  have hit : ∀ x (n : ℕ), ‖Q^[n] x‖ = ‖x‖ := by
    intro x n
    induction n generalizing x with
    | zero => rfl
    | succ n ih => rw [Function.iterate_succ_apply, ih, Q.norm_map]
  refine ⟨Q.norm_map, hit, map_zero Q, fun ε hε => ⟨ε, hε, fun x hx n => by rwa [hit]⟩, ?_⟩
  intro x hx ht
  have h1 : Tendsto (fun n : ℕ => ‖Q^[n] x‖) atTop (nhds ‖(0:E)‖) := ht.norm
  simp only [hit, norm_zero] at h1
  have := tendsto_nhds_unique h1 tendsto_const_nhds
  exact hx (norm_eq_zero.1 this.symm)

/-- Result 32.3.1. A typed relation `R ⊆ U × K × V` and the set-valued record
`κ(u,v) = {k | (u,k,v) ∈ R}` are exactly interconvertible. -/
theorem result_32_3_1 {U K V : Type*} :
    ∃ e : Set (U × K × V) ≃ (U → V → Set K),
      ∀ R u v k, k ∈ e R u v ↔ (u, k, v) ∈ R :=
  ⟨{ toFun := fun R u v => {k | (u, k, v) ∈ R}
     invFun := fun κ => {t | t.2.1 ∈ κ t.1 t.2.2}
     left_inv := fun R => by ext ⟨u, k, v⟩; rfl
     right_inv := fun κ => by funext u v; ext k; rfl },
   fun _ _ _ _ => Iff.rfl⟩

variable {A B C : Type*}

def P12 (R : Set (A × B × C)) : Set (A × B) := {p | ∃ c, (p.1, p.2, c) ∈ R}
def P13 (R : Set (A × B × C)) : Set (A × C) := {p | ∃ b, (p.1, b, p.2) ∈ R}
def P23 (R : Set (A × B × C)) : Set (B × C) := {p | ∃ a, (a, p.1, p.2) ∈ R}

/-- The reconstruction of Definition 34.4.1. -/
def Jrec (R : Set (A × B × C)) : Set (A × B × C) :=
  {t | (t.1, t.2.1) ∈ P12 R ∧ (t.1, t.2.2) ∈ P13 R ∧ (t.2.1, t.2.2) ∈ P23 R}

theorem subset_Jrec (R : Set (A × B × C)) : R ⊆ Jrec R :=
  fun ⟨a, b, c⟩ h => ⟨⟨c, h⟩, ⟨b, h⟩, ⟨a, h⟩⟩

/-- Result 34.4.2. `J(R)` has exactly the same three pairwise projections as `R`. -/
theorem result_34_4_2 (R : Set (A × B × C)) :
    P12 (Jrec R) = P12 R ∧ P13 (Jrec R) = P13 R ∧ P23 (Jrec R) = P23 R := by
  refine ⟨?_, ?_, ?_⟩ <;> ext ⟨x, y⟩ <;> constructor
  · rintro ⟨c, h, -, -⟩; exact h
  · rintro ⟨c, h⟩; exact ⟨c, subset_Jrec R h⟩
  · rintro ⟨b, -, h, -⟩; exact h
  · rintro ⟨b, h⟩; exact ⟨b, subset_Jrec R h⟩
  · rintro ⟨a, -, -, h⟩; exact h
  · rintro ⟨a, h⟩; exact ⟨a, subset_Jrec R h⟩

/-- Result 34.4.3. `J(R)` is the largest relation with those projections, and `J(J(R)) = J(R)`. -/
theorem result_34_4_3 (R S : Set (A × B × C)) :
    (P12 S = P12 R → P13 S = P13 R → P23 S = P23 R → S ⊆ Jrec R) ∧ Jrec (Jrec R) = Jrec R := by
  refine ⟨fun h1 h2 h3 t ht => ?_, ?_⟩
  · have := subset_Jrec S ht
    simp only [Jrec, Set.mem_setOf_eq, h1, h2, h3] at this ⊢
    exact this
  · obtain ⟨h1, h2, h3⟩ := result_34_4_2 R
    show {t | (t.1, t.2.1) ∈ P12 (Jrec R) ∧ (t.1, t.2.2) ∈ P13 (Jrec R) ∧
      (t.2.1, t.2.2) ∈ P23 (Jrec R)} = Jrec R
    rw [h1, h2, h3]; rfl

/-- Result 34.5.1. A ternary relation is a conjunction of three fixed binary conditions on its
pairs of variables exactly when `R = J(R)`. -/
theorem result_34_5_1 (R : Set (A × B × C)) :
    (∃ (Q12 : A → B → Prop) (Q13 : A → C → Prop) (Q23 : B → C → Prop),
      ∀ a b c, (a, b, c) ∈ R ↔ Q12 a b ∧ Q13 a c ∧ Q23 b c) ↔ R = Jrec R := by
  constructor
  · rintro ⟨Q12, Q13, Q23, hQ⟩
    refine (Set.Subset.antisymm (subset_Jrec R) ?_)
    rintro ⟨a, b, c⟩ ⟨⟨c', h1⟩, ⟨b', h2⟩, ⟨a', h3⟩⟩
    exact (hQ a b c).2 ⟨((hQ a b c').1 h1).1, ((hQ a b' c).1 h2).2.1, ((hQ a' b c).1 h3).2.2⟩
  · intro h
    refine ⟨fun a b => (a, b) ∈ P12 R, fun a c => (a, c) ∈ P13 R, fun b c => (b, c) ∈ P23 R, ?_⟩
    intro a b c
    conv_lhs => rw [h]
    rfl

/-- The examples under 34.4.3 and 34.5.1: parity `P = {000, 011, 101, 110}` reconstructs to
the whole cube, so it is not a conjunction of pair conditions; the all-equal relation
`{000, 111}` is recovered exactly. -/
theorem result_34_5_1_examples :
    let par : Set (Bool × Bool × Bool) := {t | (t.1 ^^ t.2.1 ^^ t.2.2) = false}
    let eq3 : Set (Bool × Bool × Bool) := {t | t.1 = t.2.1 ∧ t.2.1 = t.2.2}
    Jrec par = Set.univ ∧ par ≠ Jrec par ∧ eq3 = Jrec eq3 := by
  intro par eq3
  have hp : Jrec par = Set.univ := by
    ext ⟨a, b, c⟩
    simp only [Jrec, P12, P13, P23, par, Set.mem_setOf_eq, Set.mem_univ, iff_true]
    refine ⟨⟨a ^^ b, ?_⟩, ⟨a ^^ c, ?_⟩, ⟨b ^^ c, ?_⟩⟩ <;> cases a <;> cases b <;> cases c <;> rfl
  refine ⟨hp, ?_, ?_⟩
  · rw [hp]; intro h
    have : (true, true, true) ∈ par := h ▸ Set.mem_univ _
    simp [par] at this
  · ext ⟨a, b, c⟩
    simp only [Jrec, P12, P13, P23, eq3, Set.mem_setOf_eq]
    constructor
    · rintro ⟨rfl, rfl⟩; exact ⟨⟨a, rfl, rfl⟩, ⟨a, rfl, rfl⟩, ⟨a, rfl, rfl⟩⟩
    · rintro ⟨⟨c', h1, -⟩, -, ⟨a', -, h3'⟩⟩
      exact ⟨h1, h3'⟩

end AMTO
