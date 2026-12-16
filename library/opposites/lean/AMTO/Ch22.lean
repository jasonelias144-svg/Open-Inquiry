/-
A Mathematical Theory of Opposites, Lean companion. Chapter 22: composition, identity,
partial operations.
-/
import Mathlib

namespace AMTO

variable {X Y Z W : Type*}

/-- Result 22.2.2. The identity laws `id_Y ∘ f = f` and `f ∘ id_X = f`. -/
theorem result_22_2_2 (f : X → Y) : id ∘ f = f ∧ f ∘ id = f := ⟨rfl, rfl⟩

/-- The remark under 22.2.2: the constant map `k(x) = 0` on `ℝ` is not the identity. -/
theorem result_22_2_2_remark : (fun _ : ℝ => (0 : ℝ)) ≠ id := by
  intro h; have := congrFun h 1; simp at this

/-- Result 22.3.1. Composition is associative; exchanging steps is a different operation:
on `ℝ`, doubling then incrementing differs from incrementing then doubling at every input. -/
theorem result_22_3_1 (f : X → Y) (g : Y → Z) (h : Z → W) :
    h ∘ (g ∘ f) = (h ∘ g) ∘ f := rfl

theorem result_22_3_1_order :
    (∀ x : ℝ, (2 * x) + 1 ≠ 2 * (x + 1)) ∧ (2 * (3:ℝ)) + 1 = 7 ∧ 2 * ((3:ℝ) + 1) = 8 := by
  refine ⟨fun x => by intro h; linarith, by norm_num, by norm_num⟩

/-- A partial operation `X ⇀ Y`, admitted where it returns `some`. Its composite admits `x`
when `f` admits `x` and `g` admits `f(x)` (Definition 22.5.2). -/
def pcomp (g : Y → Option Z) (f : X → Option Y) : X → Option Z := fun x => (f x).bind g

/-- Result 22.5.3. Associativity holds for partial maps; both groupings admit exactly the
`x` with `x ∈ D_f`, `f(x) ∈ D_g`, `g(f(x)) ∈ D_h`, and return `h(g(f(x)))` there. -/
theorem result_22_5_3 (f : X → Option Y) (g : Y → Option Z) (h : Z → Option W) :
    pcomp h (pcomp g f) = pcomp (pcomp h g) f ∧
    ∀ x w, pcomp h (pcomp g f) x = some w ↔
      ∃ y z, f x = some y ∧ g y = some z ∧ h z = some w := by
  refine ⟨?_, ?_⟩
  · funext x; simp only [pcomp, Option.bind_assoc]; rfl
  · intro x w
    simp only [pcomp]
    cases hf : f x with
    | none => simp
    | some y =>
      cases hg : g y with
      | none => simp [hg]
      | some z => simp [hg]

/-- The example in 22.5: `q ∘ p` with `p(x) = x - 1`, `q(x) = 1/x` (admitted off 0)
admits 0 but not 1; `p ∘ q` admits 1 but not 0. -/
noncomputable def pp : ℝ → Option ℝ := fun x => some (x - 1)
noncomputable def qq : ℝ → Option ℝ := fun x => if x = 0 then none else some (1 / x)

theorem result_22_5_example :
    (pcomp qq pp 0).isSome ∧ ¬ (pcomp qq pp 1).isSome ∧
    (pcomp pp qq 1).isSome ∧ ¬ (pcomp pp qq 0).isSome := by
  simp [pcomp, pp, qq]

end AMTO
