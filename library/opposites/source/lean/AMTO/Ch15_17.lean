/-
A Mathematical Theory of Opposites, Lean companion. Chapters 15 and 17:
relations, relation kinds, projections, joint constraints.
-/
import Mathlib

namespace AMTO

/-- The converse of a binary relation `R ⊆ X × Y` (Definition 15.4.1). -/
def converse {X Y : Type*} (R : Set (X × Y)) : Set (Y × X) := {p | (p.2, p.1) ∈ R}

/-- Result 15.4.2. Taking the converse twice returns the relation. -/
theorem result_15_4_2 {X Y : Type*} (R : Set (X × Y)) : converse (converse R) = R := by
  ext ⟨x, y⟩; simp [converse]

/-- Result 15.6.1 (G06). When one ordered pair stands in two different kinds of relation,
no function assigning one kind to each pair can record both; a function assigning a set of
kinds can. (`P` is the set of ordered person-pairs, `R k` the pairs related by kind `k`.) -/
theorem result_15_6_1 {P K : Type*} (R : K → Set P) (x : P) (k₁ k₂ : K)
    (hk : k₁ ≠ k₂) (h₁ : x ∈ R k₁) (h₂ : x ∈ R k₂) :
    (¬ ∃ f : P → K, ∀ y k, y ∈ R k ↔ f y = k) ∧
    (∃ g : P → Set K, ∀ y k, y ∈ R k ↔ k ∈ g y) := by
  constructor
  · rintro ⟨f, hf⟩
    exact hk (((hf x k₁).1 h₁).symm.trans ((hf x k₂).1 h₂))
  · exact ⟨fun y => {k | y ∈ R k}, fun y k => Iff.rfl⟩

/-- The even-parity relation of Section 15.7: `J = {000, 011, 101, 110}`. -/
def J : Finset (Bool × Bool × Bool) :=
  {(false, false, false), (false, true, true), (true, false, true), (true, true, false)}

def proj12 (S : Finset (Bool × Bool × Bool)) : Finset (Bool × Bool) := S.image fun t => (t.1, t.2.1)
def proj13 (S : Finset (Bool × Bool × Bool)) : Finset (Bool × Bool) := S.image fun t => (t.1, t.2.2)
def proj23 (S : Finset (Bool × Bool × Bool)) : Finset (Bool × Bool) := S.image fun t => (t.2.1, t.2.2)

/-- Result 15.8.1 (G07). Pairwise projections do not determine a joint relation:
`J` and the full cube `B³` have the same three projections (all of `B²`), yet differ;
so no rule receiving only the projections can recover both. -/
theorem result_15_8_1 :
    proj12 J = Finset.univ ∧ proj13 J = Finset.univ ∧ proj23 J = Finset.univ ∧
    proj12 Finset.univ = Finset.univ ∧ proj13 Finset.univ = Finset.univ ∧
    proj23 Finset.univ = Finset.univ ∧ J ≠ Finset.univ ∧
    ¬ ∃ rec : Finset (Bool × Bool) × Finset (Bool × Bool) × Finset (Bool × Bool) →
        Finset (Bool × Bool × Bool),
      ∀ S, rec (proj12 S, proj13 S, proj23 S) = S := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by decide, by decide, ?_⟩
  rintro ⟨rec, h⟩
  have h1 := h J
  have h2 := h Finset.univ
  have e12 : proj12 J = proj12 Finset.univ := by decide
  have e13 : proj13 J = proj13 Finset.univ := by decide
  have e23 : proj23 J = proj23 Finset.univ := by decide
  rw [e12, e13, e23, h2] at h1
  exact absurd h1.symm (by decide)

/-- Section 17.4: each person picks idle, speak or listen; one speaking slot. -/
inductive Task | idle | speak | listen
  deriving DecidableEq

def admitted (p : Task × Task) : Bool := !(p.1 == Task.speak && p.2 == Task.speak)

/-- Result 17.4.1 (G17). Individual availability does not establish joint compatibility:
each person can speak in some admitted profile, but the profile in which both speak is
excluded by the shared slot. -/
theorem result_17_4_1 :
    admitted (Task.speak, Task.listen) = true ∧ admitted (Task.speak, Task.idle) = true ∧
    admitted (Task.idle, Task.speak) = true ∧ admitted (Task.speak, Task.speak) = false := by
  decide

end AMTO
