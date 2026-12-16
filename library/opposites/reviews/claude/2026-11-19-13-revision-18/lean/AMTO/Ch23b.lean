/-
A Mathematical Theory of Opposites, Lean companion. Chapter 23 (second part): complement,
restriction, inversion of maps.
-/
import Mathlib

namespace AMTO

variable {U X : Type*}

/-- Result 23.4.1 (G04). On the subsets of a nonempty carrier `U`, complement
`N_U(A) = U \ A` is an involution, and no subset is its own complement. -/
theorem result_23_4_1 [Nonempty U] :
    Function.Involutive (fun A : Set U => Aᶜ) ∧ ∀ A : Set U, A ≠ Aᶜ := by
  refine ⟨fun A => compl_compl A, fun A h => ?_⟩
  obtain ⟨u⟩ := ‹Nonempty U›
  by_cases hu : u ∈ A
  · have : u ∈ Aᶜ := h ▸ hu
    exact this hu
  · have : u ∈ A := by rw [h]; exact hu
    exact hu this

/-- Result 23.6.1. A restriction of an involution `f` to `Y` is an involution of `Y` exactly
when `f` maps `Y` into `Y`; its fixed points are then `Fix f ∩ Y`. -/
theorem result_23_6_1 (f : X → X) (hf : Function.Involutive f) (Y : Set X) :
    (Set.MapsTo f Y Y ↔ ∃ g : Y → Y, Function.Involutive g ∧ ∀ y : Y, (g y : X) = f y) ∧
    (∀ h : Set.MapsTo f Y Y, ∀ y : Y, (Set.MapsTo.restrict f Y Y h y = y ↔ f y = y)) := by
  refine ⟨⟨fun h => ⟨Set.MapsTo.restrict f Y Y h, fun y => ?_, fun y => rfl⟩, ?_⟩, ?_⟩
  · ext; simp only [Set.MapsTo.restrict]; exact hf y
  · rintro ⟨g, -, hg⟩ y hy
    rw [← hg ⟨y, hy⟩]; exact (g ⟨y, hy⟩).2
  · intro h y
    simp only [Set.MapsTo.restrict, Subtype.ext_iff]
    exact Iff.rfl

/-- The example in 23.6: `R(x) = 16/x` (a = 2, b = 8) fixes only 4 on `(0, ∞)`, maps
`(0,∞) \ {4}` into itself, and has no fixed point there. -/
theorem result_23_6_1_example :
    (∀ x : ℝ, 0 < x → (16 / x = x ↔ x = 4)) ∧
    (∀ x : ℝ, 0 < x → x ≠ 4 → 0 < 16 / x ∧ 16 / x ≠ 4) := by
  constructor
  · intro x hx
    constructor
    · intro h
      have h2 : x ^ 2 = 16 := by field_simp at h; nlinarith
      nlinarith [sq_nonneg (x - 4), sq_nonneg (x + 4)]
    · rintro rfl; norm_num
  · intro x hx hne
    refine ⟨by positivity, fun h => hne ?_⟩
    field_simp at h; linarith

/-- Result 23.8.2 (G12). Inversion of maps `f ↦ f⁻¹` on the bijections of `X` is an
involution, whether or not `f` itself is one. -/
theorem result_23_8_2 : Function.Involutive (fun f : Equiv.Perm X => f⁻¹) := fun f => inv_inv f

/-- Result 23.9.1. The fixed points of map inversion are exactly the involutions on `X`. -/
theorem result_23_9_1 (f : Equiv.Perm X) : f⁻¹ = f ↔ Function.Involutive f := by
  constructor
  · intro h x
    have := congrArg (fun g : Equiv.Perm X => g (f x)) h
    simp only [Equiv.Perm.inv_def, Equiv.symm_apply_apply] at this
    exact this.symm
  · intro h
    ext x
    rw [Equiv.Perm.inv_eq_iff_eq, h x]

/-- The remarks under 23.9.1, on six-line words `H = Fin 6 → Bool`: the complement `C` fixes
no word; line reversal fixes exactly eight words. -/
theorem result_23_9_1_words :
    (∀ w : Fin 6 → Bool, (fun i => !(w i)) ≠ w) ∧
    (Finset.univ.filter (fun w : Fin 6 → Bool => (fun i => w (Fin.rev i)) = w)).card = 8 := by
  constructor
  · intro w h
    have := congrFun h 0
    cases hw : w 0 <;> simp [hw] at this
  · decide

end AMTO
