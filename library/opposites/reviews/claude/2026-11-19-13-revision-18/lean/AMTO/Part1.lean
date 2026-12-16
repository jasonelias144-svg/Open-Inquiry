/-
A Mathematical Theory of Opposites, Lean companion.
Chapters 3, 10, 12 and 13: complementary pairs, the four regions, restriction.
A carrier is a type `X`; an extension is a set `A : Set X`.
Theorem names follow the book's labels: `result_12_3_1` is Result 12.3.1.
-/
import Mathlib

namespace AMTO

open Classical

variable {X : Type*}

/-- Exclusion: no case lies in both extensions. -/
def Exclusion (A B : Set X) : Prop := A ∩ B = ∅
/-- Coverage: every case lies in at least one extension. -/
def Coverage (A B : Set X) : Prop := A ∪ B = Set.univ
/-- A classical complementary pair: exclusion and coverage. -/
def Complementary (A B : Set X) : Prop := Exclusion A B ∧ Coverage A B

/-- The four regions of a predicate pair (Chapter 12). -/
def R10 (A B : Set X) : Set X := A \ B
def R01 (A B : Set X) : Set X := B \ A
def R11 (A B : Set X) : Set X := A ∩ B
def R00 (A B : Set X) : Set X := (A ∪ B)ᶜ

/-- Result 3.6.1 (G03). Restriction to any `U` preserves relative complement:
`(X \ A) ∩ U = U \ (A ∩ U)`, and the restricted pair is complementary within `U`. -/
theorem result_3_6_1 (A U : Set X) :
    Aᶜ ∩ U = U \ (A ∩ U) ∧ (A ∩ U) ∩ (Aᶜ ∩ U) = ∅ ∧ (A ∩ U) ∪ (Aᶜ ∩ U) = U := by
  refine ⟨?_, ?_, ?_⟩
  · ext x; simp [and_comm]
  · ext x; simp; tauto
  · ext x; simp; tauto

/-- Result 10.3.1. On a nonempty carrier no extension is its own classical complement. -/
theorem result_10_3_1 [Nonempty X] (A : Set X) : ¬ Complementary A A := by
  rintro ⟨hE, hC⟩
  obtain ⟨x⟩ := ‹Nonempty X›
  have h1 : x ∈ A ∪ A := hC ▸ Set.mem_univ x
  have hx : x ∈ A := by simpa using h1
  have h2 : x ∈ A ∩ A := ⟨hx, hx⟩
  rw [Exclusion] at hE
  rw [hE] at h2
  exact h2

/-- Result 12.2.1. The four regions cover the carrier. -/
theorem result_12_2_1 (A B : Set X) :
    R10 A B ∪ R01 A B ∪ R11 A B ∪ R00 A B = Set.univ := by
  ext x; simp [R10, R01, R11, R00]; tauto

/-- The region of a case, by its two memberships. -/
noncomputable def regionOf (A B : Set X) (x : X) : Fin 4 :=
  if x ∈ A then (if x ∈ B then 2 else 0) else (if x ∈ B then 1 else 3)

def region (A B : Set X) : Fin 4 → Set X
  | 0 => R10 A B | 1 => R01 A B | 2 => R11 A B | 3 => R00 A B

/-- Result 12.3.1 (G01). Every case belongs to exactly one of the four regions. -/
theorem result_12_3_1 (A B : Set X) (x : X) : ∃! i : Fin 4, x ∈ region A B i := by
  refine ⟨regionOf A B x, ?_, ?_⟩
  · unfold regionOf; split_ifs <;> simp_all [region, R10, R01, R11, R00]
  · intro j hj
    unfold regionOf
    fin_cases j <;> simp_all [region, R10, R01, R11, R00]

/-- Result 12.4.1. If all four regions are populated, the carrier has at least four cases;
and a four-case carrier realizes all four. -/
theorem result_12_4_1 [Fintype X] (A B : Set X)
    (h : ∀ i, (region A B i).Nonempty) : 4 ≤ Fintype.card X := by
  classical
  choose f hf using h
  have hinj : Function.Injective f := by
    intro i j hij
    obtain ⟨k, -, hk⟩ := result_12_3_1 A B (f i)
    have hi := hk i (hf i)
    have hj := hk j (by rw [hij]; exact hf j)
    rw [hi, hj]
  simpa using Fintype.card_le_of_injective f hinj

theorem result_12_4_1_attained :
    ∃ (A B : Set (Fin 4)), ∀ i, (region A B i).Nonempty := by
  refine ⟨{0, 2}, {1, 2}, ?_⟩
  intro i
  fin_cases i
  · exact ⟨0, by simp [region, R10]⟩
  · exact ⟨1, by simp [region, R01]⟩
  · exact ⟨2, by simp [region, R11]⟩
  · exact ⟨3, by simp [region, R00]⟩

/-- Result 12.5.1. For finite extensions, `|A ∪ B| = |A| + |B| - |A ∩ B|`. -/
theorem result_12_5_1 [DecidableEq X] (A B : Finset X) :
    (A ∪ B).card = A.card + B.card - (A ∩ B).card := by
  have := Finset.card_union_add_card_inter A B
  omega

/-- The membership label of a case: its two memberships (Definition 12.6.1). -/
noncomputable def label (A B : Set X) (x : X) : Bool × Bool := (decide (x ∈ A), decide (x ∈ B))

/-- The realized profile: the labels that occur (Definition 12.6.2). -/
noncomputable def profile (A B : Set X) : Set (Bool × Bool) := Set.range (label A B)

/-- Result 12.6.3 (G05), first part: there are fifteen nonempty sets of labels. -/
theorem result_12_6_3_count :
    (Finset.univ.filter (fun S : Finset (Bool × Bool) => S.Nonempty)).card = 15 := by
  decide

/-- Result 12.6.3 (G05), second part: every nonempty set of labels is the profile
of some carrier and pair of extensions (the carrier is the set of labels itself). -/
theorem result_12_6_3_realized (S : Set (Bool × Bool)) (_hS : S.Nonempty) :
    ∃ (A B : Set S), profile A B = S := by
  refine ⟨{l | l.1.1 = true}, {l | l.1.2 = true}, ?_⟩
  ext ⟨a, b⟩
  constructor
  · rintro ⟨⟨⟨c, d⟩, hcd⟩, h⟩
    simp [label] at h
    obtain ⟨rfl, rfl⟩ := h
    simpa using hcd
  · intro h
    refine ⟨⟨(a, b), h⟩, ?_⟩
    simp [label]

/-- A partial record of the two memberships of one case: `none` is unknown. -/
def compatible (k : Option Bool × Option Bool) : Set (Bool × Bool) :=
  {l | (k.1 = none ∨ k.1 = some l.1) ∧ (k.2 = none ∨ k.2 = some l.2)}

/-- Result 12.8.1 (G16). Unknown and neither require different evidence:
a record of "neither" leaves exactly the label 00, while a record with an unknown
membership leaves at least two labels open (two when one membership is known,
all four when none is). -/
theorem result_12_8_1 :
    compatible (some false, some false) = {(false, false)} ∧
    compatible (some true, none) = {(true, false), (true, true)} ∧
    compatible (some false, none) = {(false, true), (false, false)} ∧
    compatible (none, none) = Set.univ ∧
    (∀ k : Option Bool × Option Bool, (k.1 = none ∨ k.2 = none) →
      ∃ l₁ l₂, l₁ ≠ l₂ ∧ l₁ ∈ compatible k ∧ l₂ ∈ compatible k) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · ext ⟨a, b⟩; cases a <;> cases b <;> simp [compatible]
  · ext ⟨a, b⟩; cases a <;> cases b <;> simp [compatible]
  · ext ⟨a, b⟩; cases a <;> cases b <;> simp [compatible]
  · ext ⟨a, b⟩; simp [compatible]
  · rintro ⟨k1, k2⟩ h
    rcases h with h | h
    · simp at h; subst h
      cases k2 with
      | none => exact ⟨(true, true), (false, true), by simp, by simp [compatible], by simp [compatible]⟩
      | some b => exact ⟨(true, b), (false, b), by simp, by simp [compatible], by simp [compatible]⟩
    · simp at h; subst h
      cases k1 with
      | none => exact ⟨(true, true), (true, false), by simp, by simp [compatible], by simp [compatible]⟩
      | some a => exact ⟨(a, true), (a, false), by simp, by simp [compatible], by simp [compatible]⟩

/-- Result 13.8.1. Restriction to any `V` preserves established exclusion and coverage
(coverage of the restricted carrier `V`). -/
theorem result_13_8_1 (A B V : Set X) :
    (A ∩ B = ∅ → (A ∩ V) ∩ (B ∩ V) = ∅) ∧
    (A ∪ B = Set.univ → (A ∩ V) ∪ (B ∩ V) = V) := by
  constructor
  · intro h; ext x; constructor
    · rintro ⟨⟨ha, -⟩, hb, -⟩
      have : x ∈ A ∩ B := ⟨ha, hb⟩
      rw [h] at this; exact this
    · intro hx; exact absurd hx (Set.notMem_empty x)
  · intro h; ext x; constructor
    · rintro (⟨-, hv⟩ | ⟨-, hv⟩) <;> exact hv
    · intro hv
      have : x ∈ A ∪ B := h ▸ Set.mem_univ x
      rcases this with ha | hb
      · exact Or.inl ⟨ha, hv⟩
      · exact Or.inr ⟨hb, hv⟩

/-- Result 13.8.2. Enlarging the carrier while preserving memberships keeps every
established "both" and "neither" witness. The old carrier is `V ⊆ Y`; the new
extensions `A' B'` agree with the old ones `A B ⊆ V` on `V`. -/
theorem result_13_8_2 {Y : Type*} (V A B A' B' : Set Y)
    (hA : A' ∩ V = A) (hB : B' ∩ V = B) (x : Y) (hx : x ∈ V) :
    (x ∈ A ∩ B → x ∈ A' ∩ B') ∧ (x ∉ A ∧ x ∉ B → x ∉ A' ∧ x ∉ B') := by
  constructor
  · rintro ⟨ha, hb⟩
    rw [← hA] at ha; rw [← hB] at hb
    exact ⟨ha.1, hb.1⟩
  · rintro ⟨ha, hb⟩
    refine ⟨fun h => ha ?_, fun h => hb ?_⟩
    · rw [← hA]; exact ⟨h, hx⟩
    · rw [← hB]; exact ⟨h, hx⟩

/-- Result 13.9.1. If `B₀ = X \ A₀`, consistent restriction to `V` keeps relative
complement: `B₀ ∩ V = V \ (A₀ ∩ V)`. -/
theorem result_13_9_1 (A₀ B₀ V : Set X) (h : B₀ = A₀ᶜ) :
    B₀ ∩ V = V \ (A₀ ∩ V) := by
  subst h; exact (result_3_6_1 A₀ V).1

end AMTO
