/-
A Mathematical Theory of Opposites, Lean companion. Chapter 21: inverses and converses.
-/
import Mathlib

namespace AMTO

variable {X Y : Type*}

/-- Result 21.4.2. A total function has a two-sided inverse exactly when it is bijective,
and that inverse is unique. -/
theorem result_21_4_2 (f : X → Y) :
    ((∃ g : Y → X, g ∘ f = id ∧ f ∘ g = id) ↔ Function.Bijective f) ∧
    (∀ g h : Y → X, (g ∘ f = id ∧ f ∘ g = id) → (h ∘ f = id ∧ f ∘ h = id) → g = h) := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · rintro ⟨g, hgf, hfg⟩
    exact ⟨Function.LeftInverse.injective (congrFun hgf),
      Function.RightInverse.surjective (congrFun hfg)⟩
  · intro hf
    obtain ⟨g, hg1, hg2⟩ := Function.bijective_iff_has_inverse.1 hf
    exact ⟨g, funext hg1, funext hg2⟩
  · rintro g h ⟨hgf, -⟩ ⟨-, hfh⟩
    funext y
    have := congrFun hgf (h y)
    simp only [Function.comp, id] at this
    rw [← this]
    have := congrFun hfh y
    simp only [Function.comp, id] at this
    rw [this]

/-- The graph of `f`, as a relation `X → Y → Prop`. -/
def graph (f : X → Y) : X → Y → Prop := fun x y => f x = y

/-- Result 21.4.3. The converse of the graph of `f` is the graph of a total function
`Y → X` exactly when `f` is bijective. -/
theorem result_21_4_3 (f : X → Y) :
    (∃ g : Y → X, ∀ y x, graph f x y ↔ graph g y x) ↔ Function.Bijective f := by
  constructor
  · rintro ⟨g, hg⟩
    refine ⟨fun x₁ x₂ h => ?_, fun y => ⟨g y, (hg y (g y)).2 rfl⟩⟩
    have h1 : g (f x₁) = x₁ := (hg (f x₁) x₁).1 rfl
    have h2 : g (f x₂) = x₂ := (hg (f x₂) x₂).1 rfl
    rw [← h1, ← h2, h]
  · intro hf
    obtain ⟨g, hg1, hg2⟩ := Function.bijective_iff_has_inverse.1 hf
    refine ⟨g, fun y x => ⟨fun h => ?_, fun h => ?_⟩⟩
    · simp only [graph] at *; rw [← h, hg1]
    · simp only [graph] at *; rw [← h, hg2]

/-- Result 21.5.2. A left inverse and a right inverse of the same map coincide. -/
theorem result_21_5_2 (f : X → Y) (l s : Y → X) (hl : l ∘ f = id) (hs : f ∘ s = id) :
    l = s := by
  funext y
  have := congrFun hl (s y)
  simp only [Function.comp, id] at this
  have h2 := congrFun hs y
  simp only [Function.comp, id] at h2
  rw [← this, h2]

/-- The example in 21.5: on `ℕ₀`, `l(n) = max(n-1, 0)` is a left inverse of `j(n) = n+1`,
but `j` has no right inverse, since it never reaches 0. -/
theorem result_21_5_example :
    (∀ n : ℕ, (n + 1) - 1 = n) ∧ (0 - 1 + 1 : ℕ) = 1 ∧
    ¬ ∃ s : ℕ → ℕ, ∀ n, s n + 1 = n := by
  refine ⟨fun n => by omega, rfl, ?_⟩
  rintro ⟨s, hs⟩
  have := hs 0
  omega

end AMTO
