/-
A Mathematical Theory of Opposites, Lean companion. Chapters 25-26: six-line words under
rotation, reversal and complement; orbit counts; the average-fixed-point formula.
-/
import Mathlib

namespace AMTO

/-- Six-line words `H = {0,1}^6`. -/
abbrev Word := Fin 6 → Bool

/-- Cyclic rotation of the six positions, line reversal, and complement. -/
def rot (w : Word) : Word := fun i => w (finRotate 6 i)
def rev (w : Word) : Word := fun i => w (Fin.rev i)
def cpl (w : Word) : Word := fun i => !(w i)

/-- The least period of a word under rotation (1, 2, 3 or 6). -/
def period (w : Word) : ℕ :=
  if rot w = w then 1 else if rot^[2] w = w then 2 else if rot^[3] w = w then 3 else 6

/-- Result 25.8.1 (G13). Under rotation the 64 words fall into two orbits of length one,
one of length two, two of length three and nine of length six: 2, 2, 6 and 54 words have
periods 1, 2, 3 and 6, and `2·1 + 1·2 + 2·3 + 9·6 = 64`. -/
theorem result_25_8_1 :
    (Finset.univ.filter (fun w : Word => period w = 1)).card = 2 * 1 ∧
    (Finset.univ.filter (fun w : Word => period w = 2)).card = 1 * 2 ∧
    (Finset.univ.filter (fun w : Word => period w = 3)).card = 2 * 3 ∧
    (Finset.univ.filter (fun w : Word => period w = 6)).card = 9 * 6 ∧
    rot^[6] = id := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  funext w i
  simp only [Function.iterate_succ, Function.comp, rot, id]
  congr 1
  fin_cases i <;> rfl

/-- Result 25.9.1. For a finite group acting on a finite carrier, the number of orbits is
the average number of fixed points (Mathlib's form of the average-fixed-point formula). -/
theorem result_25_9_1 (G X : Type*) [Group G] [MulAction G X] [Fintype G] [Fintype X]
    [DecidableEq X] [∀ g : G, Fintype (MulAction.fixedBy X g)]
    [Fintype (Quotient (MulAction.orbitRel G X))] :
    ∑ g : G, Fintype.card (MulAction.fixedBy X g)
      = Fintype.card (Quotient (MulAction.orbitRel G X)) * Fintype.card G :=
  MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group G X

def nfix (f : Word → Word) : ℕ := (Finset.univ.filter (fun w : Word => f w = w)).card

/-- Result 26.8.1, the table of Section 26.8: fixed points of `T^k`, `T^k R`, `C T^k`,
`C T^k R` for `k = 0..5`, the column totals 84, 72, 12, 24, and the total 192 = 8·24. -/
theorem result_26_8_1_table :
    (List.range 6).map (fun k => nfix (rot^[k])) = [64, 2, 4, 8, 4, 2] ∧
    (List.range 6).map (fun k => nfix (rot^[k] ∘ rev)) = [8, 16, 8, 16, 8, 16] ∧
    (List.range 6).map (fun k => nfix (cpl ∘ rot^[k])) = [0, 2, 0, 8, 0, 2] ∧
    (List.range 6).map (fun k => nfix (cpl ∘ rot^[k] ∘ rev)) = [8, 0, 8, 0, 8, 0] ∧
    64 + 2 + 4 + 8 + 4 + 2 + (8 + 16 + 8 + 16 + 8 + 16) + (0 + 2 + 0 + 8 + 0 + 2)
      + (8 + 0 + 8 + 0 + 8 + 0) = 8 * 24 := by
  refine ⟨by decide, by decide, by decide, by decide, by norm_num⟩

/-- A word as a number 0..63, to pick one representative per orbit. -/
def code (w : Word) : ℕ := ∑ i : Fin 6, if w i then 2 ^ (i : ℕ) else 0

/-- The 24 operations of the combined action. -/
def ops : List (Word → Word) :=
  (List.range 6).flatMap (fun k => [rot^[k], rot^[k] ∘ rev, cpl ∘ rot^[k], cpl ∘ rot^[k] ∘ rev])

/-- The orbit count under 26.8.1, checked directly: exactly 8 words are the smallest
(by code) among their 24 images, so the combined action has 8 orbits on `H`. -/
theorem result_26_8_1_orbits :
    (Finset.univ.filter (fun w : Word => ops.all (fun f => code w ≤ code (f w)))).card = 8 := by
  decide

end AMTO
