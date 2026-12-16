/-
A Mathematical Theory of Opposites, Lean companion. Chapter 20: exact coarse updates,
finite counterexamples.
-/
import Mathlib

namespace AMTO

variable {X Y : Type*}

/-- The fiber condition of Definition 20.5.2. -/
def FiberCondition (h : X → Y) (F : X → X) : Prop :=
  ∀ x x', h x = h x' → h (F x) = h (F x')

/-- Result 20.5.3 (G08). For a surjective `h : X → Y` and a total `F : X → X`, there is a
unique total `T : Y → Y` with `h ∘ F = T ∘ h` if and only if the fiber condition holds. -/
theorem result_20_5_3 (h : X → Y) (F : X → X) (hs : Function.Surjective h) :
    (∃! T : Y → Y, h ∘ F = T ∘ h) ↔ FiberCondition h F := by
  constructor
  · rintro ⟨T, hT, -⟩ x x' hx
    have e1 := congrFun hT x
    have e2 := congrFun hT x'
    simp only [Function.comp] at e1 e2
    rw [e1, e2, hx]
  · intro hf
    choose g hg using hs
    refine ⟨fun y => h (F (g y)), ?_, ?_⟩
    · funext x
      simp only [Function.comp]
      exact hf _ _ (hg (h x)).symm
    · intro T' hT'
      funext y
      have := congrFun hT' (g y)
      simp only [Function.comp, hg] at this
      exact this.symm

/-- Result 20.5.4. An exact coarse map commutes with every iterate: `h ∘ Fⁿ = Tⁿ ∘ h`. -/
theorem result_20_5_4 (h : X → Y) (F : X → X) (T : Y → Y) (hT : h ∘ F = T ∘ h) (n : ℕ) :
    ∀ x, h (F^[n] x) = T^[n] (h x) := by
  induction n with
  | zero => intro x; rfl
  | succ n ih =>
    intro x
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ← ih x]
    exact congrFun hT _

/-- The example under Result 20.5.4: with `h = sign` on `ℝ` and `F_a(x) = -a x` (`a > 0`),
the sign rule `T(s) = -s` is exact, whatever `a` is. -/
theorem result_20_5_4_example (a : ℝ) (ha : 0 < a) (x : ℝ) :
    SignType.sign (-a * x) = - SignType.sign x := by
  rw [neg_mul, Left.sign_neg, sign_mul, sign_pos ha, one_mul]

/-- The EX05 construction of Section 20.6: `X = {a,b,c,d}` (0,1,2,3), `Y = {0,1,2}`. -/
def h5 : Fin 4 → Fin 3 := ![0, 1, 1, 2]
def F5 : Fin 4 → Fin 4 := ![1, 1, 3, 3]

/-- The existential quotient: an edge `y → z` when some state over `y` updates into `z`. -/
def edge5 (y z : Fin 3) : Prop := ∃ x, h5 x = y ∧ h5 (F5 x) = z

/-- Result 20.6.1. In EX05 the fiber condition fails; the quotient admits the edges
`0 → 1` and `1 → 2`; yet the path `0 → 1 → 2` has no fine lift. -/
theorem result_20_6_1 :
    ¬ FiberCondition h5 F5 ∧ edge5 0 1 ∧ edge5 1 2 ∧
    ¬ ∃ x, h5 x = 0 ∧ h5 (F5 x) = 1 ∧ h5 (F5 (F5 x)) = 2 := by
  refine ⟨?_, ⟨0, by decide⟩, ⟨2, by decide⟩, ?_⟩
  · intro hf
    have := hf 1 2 (by decide)
    exact absurd this (by decide)
  · decide

end AMTO
