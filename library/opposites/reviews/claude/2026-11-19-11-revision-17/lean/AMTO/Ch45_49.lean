/-
A Mathematical Theory of Opposites, Lean companion. Chapters 45-49: the unliftable quotient
path, composing exact descriptions, compatible sets as information states, decoding bounds.
-/
import Mathlib
import AMTO.Ch20
import AMTO.Ch35_38

namespace AMTO

variable {X Y Z : Type*}

/-- Result 45.9.3 (G09). In EX05 the path `0 → 1 → 2` is permitted edge by edge but has no
fine lift (the same construction as Result 20.6.1). -/
theorem result_45_9_3 :
    edge5 0 1 ∧ edge5 1 2 ∧ ¬ ∃ x, h5 x = 0 ∧ h5 (F5 x) = 1 ∧ h5 (F5 (F5 x)) = 2 :=
  ⟨result_20_6_1.2.1, result_20_6_1.2.2.1, result_20_6_1.2.2.2⟩

/-- Result 45.11.1. Exact surjective descriptions compose: if `h ∘ F = T ∘ h` and
`k ∘ T = U ∘ k`, then `(k ∘ h) ∘ F = U ∘ (k ∘ h)`, and `k ∘ h` is surjective. -/
theorem result_45_11_1 (h : X → Y) (k : Y → Z) (F : X → X) (T : Y → Y) (U : Z → Z)
    (hs : Function.Surjective h) (ks : Function.Surjective k)
    (hT : h ∘ F = T ∘ h) (kU : k ∘ T = U ∘ k) :
    (k ∘ h) ∘ F = U ∘ (k ∘ h) ∧ Function.Surjective (k ∘ h) := by
  refine ⟨?_, ks.comp hs⟩
  rw [Function.comp_assoc, hT, ← Function.comp_assoc, kU, Function.comp_assoc]

/-- The future report sequences possible from a compatible set `I`. -/
def futures (h : X → Y) (F : X → X) (I : Set X) : Set (ℕ → Y) :=
  {f | ∃ x ∈ I, ∀ n, f n = h (F^[n + 1] x)}

/-- Result 46.4.1. Two histories with the same compatible set have the same possible future
report sequences; on a finite carrier with `N` states there are at most `2^N` such sets.
Example (EX05): the records 0,1 and 1,1 both give `{b}`. -/
theorem result_46_4_1 (h : X → Y) (F : X → X) (y y' : ℕ → Y) (t t' : ℕ)
    (he : Irec h F y t = Irec h F y' t') :
    futures h F (Irec h F y t) = futures h F (Irec h F y' t') := by rw [he]

theorem result_46_4_1_count [Fintype X] [DecidableEq X] :
    Fintype.card (Finset X) = 2 ^ Fintype.card X := Fintype.card_finset

theorem result_46_4_1_example :
    let y : ℕ → Fin 3 := fun n => if n = 0 then 0 else 1
    let y' : ℕ → Fin 3 := fun _ => 1
    Irec h5 F5 y 1 = {1} ∧ Irec h5 F5 y' 1 = {1} := by
  intro y y'
  constructor
  · ext x; simp only [Irec, Set.mem_setOf_eq, Set.mem_singleton_iff]
    fin_cases x <;> decide
  · ext x; simp only [Irec, Set.mem_setOf_eq, Set.mem_singleton_iff]
    fin_cases x <;> decide

/-- Result 48.2.1. If a decoder `D` gives the required answer `q` from the code `e`, then
situations with the same code have the same answer, and `|q(X)| ≤ |e(X)| ≤ |H| ≤ 64` for
six-line codes `H ⊆ {0,1}^6`. -/
theorem result_48_2_1 [Fintype X] [DecidableEq (Fin 6 → Bool)] {V : Type*} [DecidableEq V]
    (H : Finset (Fin 6 → Bool)) (e : X → (Fin 6 → Bool)) (he : ∀ x, e x ∈ H)
    (q : X → V) (D : (Fin 6 → Bool) → V) (hD : ∀ x, D (e x) = q x) :
    (∀ x x', e x = e x' → q x = q x') ∧
    (Finset.univ.image q).card ≤ (Finset.univ.image e).card ∧
    (Finset.univ.image e).card ≤ H.card ∧ H.card ≤ 64 := by
  refine ⟨fun x x' h => by rw [← hD, ← hD, h], ?_, ?_, ?_⟩
  · have : Finset.univ.image q = (Finset.univ.image e).image D := by
      rw [Finset.image_image]; congr 1; funext x; exact (hD x).symm
    rw [this]; exact Finset.card_image_le
  · exact Finset.card_le_card (fun c hc => by
      obtain ⟨x, -, rfl⟩ := Finset.mem_image.1 hc; exact he x)
  · calc H.card ≤ (Finset.univ : Finset (Fin 6 → Bool)).card := Finset.card_le_univ H
      _ = 64 := by simp

/-- Result 49.4.1. If two states in one fiber have target values more than `2ε` apart, no
common answer is within `ε` of both; at the boundary, values `0` and `2ε` are both within `ε`
of the answer `ε`. -/
theorem result_49_4_1 (g1 g2 ε : ℝ) (h : 2 * ε < |g1 - g2|) :
    ¬ ∃ a, |g1 - a| ≤ ε ∧ |g2 - a| ≤ ε := by
  rintro ⟨a, h1, h2⟩
  have : |g1 - g2| ≤ |g1 - a| + |g2 - a| := by
    calc |g1 - g2| = |(g1 - a) - (g2 - a)| := by ring_nf
      _ ≤ |g1 - a| + |g2 - a| := abs_sub _ _
  linarith

theorem result_49_4_1_boundary (ε : ℝ) (hε : 0 ≤ ε) :
    |0 - ε| ≤ ε ∧ |2 * ε - ε| ≤ ε := by
  constructor
  · rw [zero_sub, abs_neg, abs_of_nonneg hε]
  · rw [show 2 * ε - ε = ε by ring, abs_of_nonneg hε]

end AMTO
