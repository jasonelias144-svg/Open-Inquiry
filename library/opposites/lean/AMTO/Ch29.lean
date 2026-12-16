/-
A Mathematical Theory of Opposites, Lean companion. Chapter 29: preservation, reflection,
isomorphism, factoring through a map.
-/
import Mathlib

namespace AMTO

variable {X Y Z : Type*}

/-- Result 29.2.2. For unary predicates, preservation and reflection both hold exactly when
`P_X = h⁻¹[P_Y]`; neither direction supplies the other (the two examples of 29.2). -/
theorem result_29_2_2 (h : X → Y) (PX : Set X) (PY : Set Y) :
    ((∀ x, x ∈ PX → h x ∈ PY) ∧ (∀ x, h x ∈ PY → x ∈ PX)) ↔ PX = h ⁻¹' PY := by
  constructor
  · rintro ⟨hp, hr⟩; ext x; exact ⟨hp x, hr x⟩
  · rintro rfl; exact ⟨fun _ hx => hx, fun _ hx => hx⟩

theorem result_29_2_2_examples :
    let h : Fin 2 → Fin 2 := id   -- a ↦ 0, b ↦ 1
    ((∀ x, x ∈ ({0} : Set (Fin 2)) → h x ∈ (Set.univ : Set (Fin 2))) ∧
      ¬ (∀ x, h x ∈ (Set.univ : Set (Fin 2)) → x ∈ ({0} : Set (Fin 2)))) ∧
    ((∀ x, h x ∈ ({0} : Set (Fin 2)) → x ∈ (Set.univ : Set (Fin 2))) ∧
      ¬ (∀ x, x ∈ (Set.univ : Set (Fin 2)) → h x ∈ ({0} : Set (Fin 2)))) := by
  intro h
  refine ⟨⟨fun _ _ => trivial, fun H => ?_⟩, ⟨fun _ _ => trivial, fun H => ?_⟩⟩
  · have := H 1 trivial; simp at this
  · have := H 1 trivial; simp [h] at this

/-- Result 29.3.2 (G10). A bijective relation-preserving map need not be an isomorphism:
the identity from `{0,1}` with the discrete order to `{0,1}` with the chain order `0 ≤ 1`
preserves every comparison, but does not reflect `0 ≤ 1`. -/
theorem result_29_3_2 :
    let RX : Fin 2 → Fin 2 → Prop := fun x x' => x = x'
    let RY : Fin 2 → Fin 2 → Prop := fun y y' => y ≤ y'
    Function.Bijective (id : Fin 2 → Fin 2) ∧ (∀ x x', RX x x' → RY (id x) (id x')) ∧
    ¬ (∀ x x', RY (id x) (id x') → RX x x') := by
  intro RX RY
  refine ⟨Function.bijective_id, fun x x' h => by simp [RX, RY] at *; rw [h], fun H => ?_⟩
  have := H 0 1 (by simp [RY])
  simp [RX] at this

/-- Result 29.3.3. For a structure with a total binary operation, a bijective
operation-preserving map has an operation-preserving inverse. -/
theorem result_29_3_3 (opX : X → X → X) (opY : Y → Y → Y) (h : X ≃ Y)
    (hp : ∀ x x', h (opX x x') = opY (h x) (h x')) :
    ∀ y y', h.symm (opY y y') = opX (h.symm y) (h.symm y') := by
  intro y y'
  apply h.injective
  rw [hp, Equiv.apply_symm_apply, Equiv.apply_symm_apply, Equiv.apply_symm_apply]

/-- Result 29.5.1. For surjective `h : X → Y`, an observable `g : X → Z` factors as
`g = ḡ ∘ h` exactly when `g` is constant on every fiber of `h`; the factor is then unique. -/
theorem result_29_5_1 (h : X → Y) (hs : Function.Surjective h) (g : X → Z) :
    ((∃ gb : Y → Z, g = gb ∘ h) ↔ ∀ x x', h x = h x' → g x = g x') ∧
    (∀ gb gb' : Y → Z, g = gb ∘ h → g = gb' ∘ h → gb = gb') := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · rintro ⟨gb, rfl⟩ x x' hx; simp [hx]
  · intro hc
    choose s hs' using hs
    refine ⟨fun y => g (s y), funext fun x => ?_⟩
    exact hc _ _ (hs' (h x)).symm
  · intro gb gb' h1 h2
    funext y
    obtain ⟨x, rfl⟩ := hs y
    have := congrFun (h1.symm.trans h2) x
    simpa using this

end AMTO
