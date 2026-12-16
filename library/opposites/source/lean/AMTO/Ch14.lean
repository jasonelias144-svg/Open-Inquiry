/-
A Mathematical Theory of Opposites, Lean companion. Chapter 14: the four classes of a pair.
-/
import AMTO.Part1

namespace AMTO

variable {X : Type*}

open Classical in
/-- Result 14.2.1. Each fixed pair falls in exactly one of the four classes given by the
answers to exclusion and coverage. -/
theorem result_14_2_1 (A B : Set X) :
    ∃! c : Bool × Bool, c = (decide (Exclusion A B), decide (Coverage A B)) :=
  ⟨_, rfl, fun _ h => h⟩

/-- The remark under Result 14.2.1: on a carrier with at most one case, overlap with a gap
(neither exclusion nor coverage) cannot occur. -/
theorem result_14_2_1_one_case [Subsingleton X] (A B : Set X) :
    ¬ (¬ Exclusion A B ∧ ¬ Coverage A B) := by
  rintro ⟨hE, hC⟩
  simp only [Exclusion, Coverage, ← Set.nonempty_iff_ne_empty, Set.eq_univ_iff_forall] at hE hC
  push Not at hC
  obtain ⟨x, hxA, hxB⟩ := hE
  obtain ⟨y, hy⟩ := hC
  rw [Subsingleton.elim y x] at hy
  exact hy (Or.inl hxA)

theorem exclusion_coe [DecidableEq X] (A B : Finset X) :
    Exclusion (A : Set X) (B : Set X) ↔ A ∩ B = ∅ := by
  rw [Exclusion, ← Finset.coe_inter, Finset.coe_eq_empty]

theorem coverage_coe [DecidableEq X] [Fintype X] (A B : Finset X) :
    Coverage (A : Set X) (B : Set X) ↔ A ∪ B = Finset.univ := by
  rw [Coverage, ← Finset.coe_union, ← Finset.coe_univ, Finset.coe_inj]

/-- Result 14.3.1. On the one carrier `{a,b,c,d}` (here `Fin 4`, with a,b,c,d = 0,1,2,3)
the four assignments of Section 14.3 realize the four classes, each with distinct,
nonempty poles. -/
theorem result_14_3_1 :
    let A₁ : Finset (Fin 4) := {0, 1}; let B₁ : Finset (Fin 4) := {2, 3}
    let A₂ : Finset (Fin 4) := {0};    let B₂ : Finset (Fin 4) := {1}
    let A₃ : Finset (Fin 4) := {0, 1, 2}; let B₃ : Finset (Fin 4) := {1, 2, 3}
    let A₄ : Finset (Fin 4) := {0, 1}; let B₄ : Finset (Fin 4) := {1, 2}
    (Exclusion (A₁ : Set (Fin 4)) B₁ ∧ Coverage (A₁ : Set (Fin 4)) B₁) ∧
    (Exclusion (A₂ : Set (Fin 4)) B₂ ∧ ¬ Coverage (A₂ : Set (Fin 4)) B₂) ∧
    (¬ Exclusion (A₃ : Set (Fin 4)) B₃ ∧ Coverage (A₃ : Set (Fin 4)) B₃) ∧
    (¬ Exclusion (A₄ : Set (Fin 4)) B₄ ∧ ¬ Coverage (A₄ : Set (Fin 4)) B₄) ∧
    (A₁ ≠ B₁ ∧ A₂ ≠ B₂ ∧ A₃ ≠ B₃ ∧ A₄ ≠ B₄) ∧
    (A₁.Nonempty ∧ B₁.Nonempty ∧ A₂.Nonempty ∧ B₂.Nonempty ∧
     A₃.Nonempty ∧ B₃.Nonempty ∧ A₄.Nonempty ∧ B₄.Nonempty) := by
  intro A₁ B₁ A₂ B₂ A₃ B₃ A₄ B₄
  simp only [exclusion_coe, coverage_coe]
  decide

/-- The four classes, as conditions on a profile (a set of labels). A label is
(membership in A, membership in B); `11` is (true, true), `00` is (false, false). -/
def classOfProfile (S : Finset (Bool × Bool)) : Fin 4 :=
  if (true, true) ∉ S ∧ (false, false) ∉ S then 0        -- complementary
  else if (true, true) ∉ S then 1                         -- contrary (00 present)
  else if (false, false) ∉ S then 2                       -- subcontrary (11 present)
  else 3                                                  -- neither exclusive nor exhaustive

/-- Result 14.5.1. The fifteen nonempty profiles divide among the four classes as
`15 = 3 + 4 + 4 + 4`. -/
theorem result_14_5_1 :
    ((Finset.univ.filter (fun S : Finset (Bool × Bool) => S.Nonempty ∧ classOfProfile S = 0)).card,
     (Finset.univ.filter (fun S : Finset (Bool × Bool) => S.Nonempty ∧ classOfProfile S = 1)).card,
     (Finset.univ.filter (fun S : Finset (Bool × Bool) => S.Nonempty ∧ classOfProfile S = 2)).card,
     (Finset.univ.filter (fun S : Finset (Bool × Bool) => S.Nonempty ∧ classOfProfile S = 3)).card)
    = (3, 4, 4, 4) := by
  decide

open Classical in
/-- The class of a profile is the class of the pair: exclusion holds exactly when
the label 11 does not occur, and coverage exactly when 00 does not occur. -/
theorem exclusion_iff_no_11 (A B : Set X) : Exclusion A B ↔ (true, true) ∉ profile A B := by
  simp [Exclusion, profile, label, Set.eq_empty_iff_forall_notMem]

open Classical in
theorem coverage_iff_no_00 (A B : Set X) : Coverage A B ↔ (false, false) ∉ profile A B := by
  rw [Coverage, Set.eq_univ_iff_forall]
  constructor
  · rintro h ⟨x, hx⟩
    simp only [label, Prod.mk.injEq, decide_eq_false_iff_not] at hx
    rcases h x with h | h
    · exact hx.1 h
    · exact hx.2 h
  · intro h x
    by_contra hx
    simp only [Set.mem_union, not_or] at hx
    exact h ⟨x, by simp [label, hx.1, hx.2]⟩

/-- Result 14.6.1 (G02). Exclusion and coverage together are equivalent to relative
complementation: `A ∩ B = ∅ ∧ A ∪ B = X ↔ B = X \ A`. -/
theorem result_14_6_1 (A B : Set X) : Complementary A B ↔ B = Aᶜ := by
  constructor
  · rintro ⟨hE, hC⟩
    ext x; constructor
    · intro hb ha
      have : x ∈ A ∩ B := ⟨ha, hb⟩
      rw [Exclusion] at hE; rw [hE] at this; exact this
    · intro ha
      have : x ∈ A ∪ B := hC ▸ Set.mem_univ x
      rcases this with h | h
      · exact absurd h ha
      · exact h
  · rintro rfl
    refine ⟨?_, ?_⟩
    · simp [Exclusion]
    · simp [Coverage]

end AMTO
