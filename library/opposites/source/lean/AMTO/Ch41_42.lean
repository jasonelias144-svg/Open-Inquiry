/-
A Mathematical Theory of Opposites, Lean companion. Chapters 41 and 42: decoders, recovery of
properties, erased distinctions, relabeling, closed observables.
-/
import Mathlib
import AMTO.Ch25b

namespace AMTO

variable {X P P' Z : Type*}

/-- Result 41.2.1. A decoder `d` with `d(e(x)) = x` exists exactly when the encoding `e` is
injective (the subject carrier is nonempty, so `d` can be total). -/
theorem result_41_2_1 [Nonempty X] (e : X → P) :
    (∃ d : P → X, Function.LeftInverse d e) ↔ Function.Injective e :=
  ⟨fun ⟨d, hd⟩ => hd.injective, fun h => h.hasLeftInverse⟩

/-- Result 41.4.1. A property `q` is recoverable from reports (`q = q̂ ∘ e`) exactly when `q`
is constant on each encoding fiber (here `X` nonempty is not needed: off the image any value
will do, provided `Z` is nonempty). -/
theorem result_41_4_1 [Nonempty Z] (e : X → P) (q : X → Z) :
    (∃ qh : P → Z, q = qh ∘ e) ↔ ∀ x y, e x = e y → q x = q y := by
  classical
  constructor
  · rintro ⟨qh, rfl⟩ x y h; simp [h]
  · intro hc
    refine ⟨fun p => if h : ∃ x, e x = p then q h.choose else Classical.arbitrary Z, ?_⟩
    funext x
    have hx : ∃ x', e x' = e x := ⟨x, rfl⟩
    simp only [Function.comp, dif_pos hx]
    exact (hc _ _ hx.choose_spec).symm

/-- The example under 41.4.1: weight (the number of 1s) does not recover the first line;
111000 and 000111 have the same weight and different first lines. -/
theorem result_41_4_1_example :
    let w1 : Word := ![true, true, true, false, false, false]
    let w2 : Word := ![false, false, false, true, true, true]
    (Finset.univ.filter (fun i => w1 i = true)).card = (Finset.univ.filter (fun i => w2 i = true)).card
      ∧ w1 0 ≠ w2 0 := by
  decide

/-- Result 41.4.2. Later deterministic processing cannot restore a distinction erased by `e`. -/
theorem result_41_4_2 (e : X → P) (j : P → Z) (x y : X) (h : e x = e y) : j (e x) = j (e y) := by
  rw [h]

/-- Result 41.10.1. A bijective relabeling `b` of reports, with `e' = b ∘ e` and
`d' = d ∘ b⁻¹`, gives `d' ∘ e' = d ∘ e`: the recovery guarantee is preserved. -/
theorem result_41_10_1 (e : X → P) (d : P → X) (b : P ≃ P') :
    (d ∘ b.symm) ∘ (b ∘ e) = d ∘ e := by
  funext x; simp

/-- Result 42.7.1. A rule `G` on reports with `o(F(x)) = G(o(x))` exists exactly when
`o(F x)` agrees for every pair of states with the same report. -/
theorem result_42_7_1 {Y : Type*} [Nonempty Y] (o : X → Y) (F : X → X) :
    (∃ G : Y → Y, ∀ x, o (F x) = G (o x)) ↔ ∀ x x', o x = o x' → o (F x) = o (F x') := by
  have := result_41_4_1 (Z := Y) o (o ∘ F)
  constructor
  · rintro ⟨G, hG⟩ x x' h; rw [hG, hG, h]
  · intro hc
    obtain ⟨G, hG⟩ := this.2 hc
    exact ⟨G, fun x => congrFun hG x⟩

/-- The example under 42.7.1: on the circle `z(t) = z₀ e^{iωt}`, the states `z₀ = i r` and
`z₀ = -i r` have the same position `Re z₀ = 0` but opposite position derivatives
`Re(iω z₀) = -ω r` and `+ω r`; position alone is not closed. -/
theorem result_42_7_1_example (r ω : ℝ) :
    (Complex.I * r).re = (-(Complex.I * r)).re ∧
    (Complex.I * ω * (Complex.I * r)).re = -(ω * r) ∧
    (Complex.I * ω * (-(Complex.I * r))).re = ω * r := by
  simp [Complex.mul_re, Complex.mul_im]

end AMTO
