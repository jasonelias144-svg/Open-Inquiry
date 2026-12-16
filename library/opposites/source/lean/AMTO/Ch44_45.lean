/-
A Mathematical Theory of Opposites, Lean companion. Chapters 44 and 45: coarse labels,
recoverable properties, exact coarse updates, lifts, successor sets.
-/
import Mathlib
import AMTO.Ch20

namespace AMTO

variable {X Y : Type*}

/-- Result 44.2.2. For surjective `h`, the classes of "same label" correspond bijectively to
the coarse labels, by `[x] ↦ h x`. -/
theorem result_44_2_2 (h : X → Y) (hs : Function.Surjective h) :
    ∃ e : Quotient (Setoid.ker h) ≃ Y, ∀ x, e (Quotient.mk _ x) = h x :=
  ⟨Setoid.quotientKerEquivOfSurjective h hs, fun _ => rfl⟩

/-- Result 44.4.1. A fine target `G` is recoverable from `h` exactly when it has one truth
value on each fiber, exactly when `G = h⁻¹[D]` for some coarse `D`; for surjective `h`, `D` is
unique. -/
theorem result_44_4_1 (h : X → Y) (G : Set X) :
    ((∀ x x', h x = h x' → (x ∈ G ↔ x' ∈ G)) ↔ ∃ D : Set Y, G = h ⁻¹' D) ∧
    (Function.Surjective h → ∀ D D' : Set Y, G = h ⁻¹' D → G = h ⁻¹' D' → D = D') := by
  refine ⟨⟨fun hc => ⟨h '' G, ?_⟩, ?_⟩, ?_⟩
  · ext x; constructor
    · intro hx; exact ⟨x, hx, rfl⟩
    · rintro ⟨x', hx', he⟩; exact (hc x' x he).1 hx'
  · rintro ⟨D, rfl⟩ x x' he; simp [Set.mem_preimage, he]
  · intro hs D D' h1 h2
    ext y; obtain ⟨x, rfl⟩ := hs y
    have := congrArg (fun S => x ∈ S) (h1.symm.trans h2)
    simpa using this

/-- The sign examples under 44.4.1: `x > 0` descends through `sign`; `|x| ≤ 1` does not,
since `1/2` and `2` have the same sign. -/
theorem result_44_4_1_sign :
    ({x : ℝ | 0 < x} = (fun x : ℝ => SignType.sign x) ⁻¹' {1}) ∧
    SignType.sign (1/2 : ℝ) = SignType.sign (2 : ℝ) ∧ |(1/2 : ℝ)| ≤ 1 ∧ ¬ |(2 : ℝ)| ≤ 1 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · ext x; simp [sign_eq_one_iff]
  · rw [sign_pos (by norm_num), sign_pos (by norm_num)]
  · norm_num [abs_of_pos]
  · norm_num [abs_of_pos]

/-- Result 45.2.1 (G08). For surjective `h`, an exact total coarse update `T` (with
`h ∘ F = T ∘ h`) exists exactly when the fiber condition holds (the existence half of
Result 20.5.3). -/
theorem result_45_2_1 (h : X → Y) (F : X → X) (hs : Function.Surjective h) :
    (∃ T : Y → Y, h ∘ F = T ∘ h) ↔ FiberCondition h F := by
  rw [← result_20_5_3 h F hs]
  exact ⟨fun ⟨T, hT⟩ => ⟨T, hT, fun T' hT' => funext fun y => by
    obtain ⟨x, rfl⟩ := hs y
    exact ((congrFun hT x).symm.trans (congrFun hT' x)).symm⟩, fun ⟨T, hT, _⟩ => ⟨T, hT⟩⟩

/-- Result 45.5.1. With an exact `T`, every coarse trajectory lifts from every compatible fine
initial state: `h(Fⁿ x₀) = Tⁿ(h x₀)`; and compatible initial states exist by surjectivity. -/
theorem result_45_5_1 (h : X → Y) (F : X → X) (T : Y → Y) (hT : h ∘ F = T ∘ h)
    (hs : Function.Surjective h) (y0 : Y) :
    ∃ x0, h x0 = y0 ∧ ∀ x0', h x0' = y0 → ∀ n, h (F^[n] x0') = T^[n] y0 := by
  obtain ⟨x0, hx0⟩ := hs y0
  refine ⟨x0, hx0, fun x0' hx' n => ?_⟩
  rw [result_20_5_4 h F T hT n x0', hx']

/-- The possible-successor set `Γ(y) = {h(F x) | h x = y}` (Definition 45.9.1). -/
def Gamma (h : X → Y) (F : X → X) (y : Y) : Set Y := {z | ∃ x, h x = y ∧ h (F x) = z}

/-- Result 45.9.2. For surjective `h`, every `Γ(y)` is nonempty, and an exact `T` exists
exactly when every `Γ(y)` is a singleton. -/
theorem result_45_9_2 (h : X → Y) (F : X → X) (hs : Function.Surjective h) :
    (∀ y, (Gamma h F y).Nonempty) ∧
    ((∃ T : Y → Y, h ∘ F = T ∘ h) ↔ ∀ y, ∃ z, Gamma h F y = {z}) := by
  refine ⟨fun y => ?_, ?_⟩
  · obtain ⟨x, rfl⟩ := hs y; exact ⟨h (F x), x, rfl, rfl⟩
  · rw [result_45_2_1 h F hs]
    constructor
    · intro hf y
      obtain ⟨x, rfl⟩ := hs y
      refine ⟨h (F x), Set.eq_singleton_iff_unique_mem.2 ⟨⟨x, rfl, rfl⟩, ?_⟩⟩
      rintro z ⟨x', hx', rfl⟩
      exact hf x' x hx'
    · intro hsing x x' hx
      obtain ⟨z, hz⟩ := hsing (h x)
      have h1 : h (F x) ∈ Gamma h F (h x) := ⟨x, rfl, rfl⟩
      have h2 : h (F x') ∈ Gamma h F (h x) := ⟨x', hx.symm, rfl⟩
      rw [hz] at h1 h2
      rw [h1, h2]

end AMTO
