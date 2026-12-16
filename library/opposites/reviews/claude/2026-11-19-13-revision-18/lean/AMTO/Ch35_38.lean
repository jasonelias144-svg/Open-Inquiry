/-
A Mathematical Theory of Opposites, Lean companion. Chapters 35, 37 and 38: the sharp bound
for three antiphase ideals, the counterweight resource case, compatible histories.
-/
import Mathlib
import AMTO.Ch20

namespace AMTO

open Real

/-- The equal-weight objective of Section 35.4. -/
noncomputable def Qobj (a b c : ℝ) : ℝ :=
  (1 + cos (a - b)) + (1 + cos (a - c)) + (1 + cos (b - c))

/-- Result 35.5.1 (G20). With `S = Σ e^{iθ_j}`, `Q = (3 + |S|²)/2 ≥ 3/2`; the bound is
attained at `(0, 2π/3, 4π/3)`; and `Q(0,π,0) = 2`, `Q(0,0,0) = 6`. -/
theorem result_35_5_1 (a b c : ℝ) :
    Qobj a b c = (3 + ((cos a + cos b + cos c) ^ 2 + (sin a + sin b + sin c) ^ 2)) / 2 ∧
    3 / 2 ≤ Qobj a b c := by
  have e : Qobj a b c = (3 + ((cos a + cos b + cos c) ^ 2 + (sin a + sin b + sin c) ^ 2)) / 2 := by
    simp only [Qobj, cos_sub]
    nlinarith [sin_sq_add_cos_sq a, sin_sq_add_cos_sq b, sin_sq_add_cos_sq c]
  refine ⟨e, ?_⟩
  rw [e]
  nlinarith [sq_nonneg (cos a + cos b + cos c), sq_nonneg (sin a + sin b + sin c)]

theorem result_35_5_1_values :
    Qobj 0 (2 * π / 3) (4 * π / 3) = 3 / 2 ∧ Qobj 0 π 0 = 2 ∧ Qobj 0 0 0 = 6 := by
  have h1 : cos (2 * π / 3) = -1 / 2 := by
    rw [show 2 * π / 3 = π - π / 3 by ring, cos_pi_sub, cos_pi_div_three]; ring
  have h2 : cos (4 * π / 3) = -1 / 2 := by
    rw [show 4 * π / 3 = π / 3 + π by ring, cos_add_pi, cos_pi_div_three]; ring
  refine ⟨?_, ?_, ?_⟩
  · simp only [Qobj, zero_sub, cos_neg, h1, h2]
    rw [show 2 * π / 3 - 4 * π / 3 = -(2 * π / 3) by ring, cos_neg, h1]; norm_num
  · simp [Qobj]; norm_num
  · simp [Qobj]; norm_num

/-- The budget and target sets of Section 37.3. -/
def BR (R : ℝ) : Set (ℝ × ℝ) := {p | 1 ≤ p.1 ∧ 1 ≤ p.2 ∧ p.1 + p.2 ≤ R}
def FR (R : ℝ) : Set (ℝ × ℝ) := {p | p ∈ BR R ∧ p.1 ≤ 2 * p.2}

/-- Result 37.3.1 (G11). For `R ≥ 0`: the target set is nonempty exactly when `R ≥ 2`; the
start `(3,1)` meets the budget exactly when `R ≥ 4` and never meets the target ratio; a
target with `a = 3` exists exactly when `R ≥ 9/2`; at `R = 5`, `(3, 3/2)` is a target; at
`R = 4`, `(2, 1)` is a target. -/
theorem result_37_3_1 (R : ℝ) :
    ((FR R).Nonempty ↔ 2 ≤ R) ∧ ((3, 1) ∈ BR R ↔ 4 ≤ R) ∧ (3, 1) ∉ FR R ∧
    ((∃ b, (3, b) ∈ FR R) ↔ 9 / 2 ≤ R) ∧ ((3, 3 / 2) ∈ FR 5) ∧ ((2, 1) ∈ FR 4) := by
  simp only [FR, BR, Set.mem_setOf_eq, Set.Nonempty, Prod.exists]
  refine ⟨⟨?_, fun h => ⟨1, 1, ⟨le_refl _, le_refl _, by linarith⟩, by norm_num⟩⟩,
    ⟨fun h => by linarith [h.2.2], fun h => ⟨by norm_num, le_refl _, by linarith⟩⟩,
    fun h => by linarith [h.2], ⟨?_, fun h => ⟨3 / 2, ⟨by norm_num, by norm_num, by linarith⟩,
    by norm_num⟩⟩, ⟨⟨by norm_num, by norm_num, by norm_num⟩, by norm_num⟩,
    ⟨⟨by norm_num, by norm_num, by norm_num⟩, by norm_num⟩⟩
  · rintro ⟨a, b, ⟨ha, hb, hab⟩, -⟩; linarith
  · rintro ⟨b, ⟨-, -, hab⟩, h2⟩; linarith

/-- Compatible-history records (Section 38.9): `I 0 = {x | h x = y 0}`,
`I (t+1) = F[I t] ∩ h⁻¹{y (t+1)}`. -/
def Irec {X Y : Type*} (h : X → Y) (F : X → X) (y : ℕ → Y) : ℕ → Set X
  | 0 => {x | h x = y 0}
  | t + 1 => {x | (∃ x' ∈ Irec h F y t, F x' = x) ∧ h x = y (t + 1)}

/-- Result 38.9.2. `I t` contains exactly the fine states reachable after the reported prefix
`y 0, …, y t`; so `I n` is nonempty exactly when some initial fine state realizes the whole
sequence. -/
theorem result_38_9_2 {X Y : Type*} (h : X → Y) (F : X → X) (y : ℕ → Y) (t : ℕ) :
    Irec h F y t = {x | ∃ x0, (∀ s ≤ t, h (F^[s] x0) = y s) ∧ F^[t] x0 = x} ∧
    ((Irec h F y t).Nonempty ↔ ∃ x0, ∀ s ≤ t, h (F^[s] x0) = y s) := by
  have key : Irec h F y t = {x | ∃ x0, (∀ s ≤ t, h (F^[s] x0) = y s) ∧ F^[t] x0 = x} := by
    induction t with
    | zero =>
      ext x; simp only [Irec, Set.mem_setOf_eq, Nat.le_zero, forall_eq, Function.iterate_zero, id]
      exact ⟨fun hx => ⟨x, hx, rfl⟩, fun ⟨x0, h0, e⟩ => e ▸ h0⟩
    | succ t ih =>
      ext x; simp only [Irec, ih, Set.mem_setOf_eq]
      constructor
      · rintro ⟨⟨x', ⟨x0, hs, rfl⟩, rfl⟩, hx⟩
        refine ⟨x0, fun s hs' => ?_, by rw [Function.iterate_succ_apply']⟩
        rcases Nat.lt_or_eq_of_le hs' with hlt | rfl
        · exact hs s (Nat.lt_succ_iff.1 hlt)
        · rw [Function.iterate_succ_apply']; exact hx
      · rintro ⟨x0, hs, rfl⟩
        refine ⟨⟨F^[t] x0, ⟨x0, fun s h' => hs s (Nat.le_succ_of_le h'), rfl⟩,
          (Function.iterate_succ_apply' F t x0).symm⟩, ?_⟩
        exact hs (t + 1) le_rfl
  refine ⟨key, ?_⟩
  rw [key]
  constructor
  · rintro ⟨x, x0, hs, -⟩; exact ⟨x0, hs⟩
  · rintro ⟨x0, hs⟩; exact ⟨_, x0, hs, rfl⟩

/-- The example under 38.9.2, in EX05 (Section 20.6): for the reports 0, 1, 2 the retained
sets are `{a}`, `{b}`, and the empty set. -/
theorem result_38_9_2_example :
    let y : ℕ → Fin 3 := fun n => if n = 0 then 0 else if n = 1 then 1 else 2
    Irec h5 F5 y 0 = {0} ∧ Irec h5 F5 y 1 = {1} ∧ Irec h5 F5 y 2 = ∅ := by
  intro y
  have h0 : Irec h5 F5 y 0 = {0} := by
    ext x; simp only [Irec, Set.mem_setOf_eq, Set.mem_singleton_iff]; fin_cases x <;> decide
  have h1 : Irec h5 F5 y 1 = {1} := by
    ext x; simp only [Irec, h0, Set.mem_setOf_eq, Set.mem_singleton_iff, exists_eq_left]
    fin_cases x <;> decide
  refine ⟨h0, h1, ?_⟩
  ext x; simp only [Irec, h1, Set.mem_setOf_eq, Set.mem_singleton_iff, exists_eq_left,
    Set.mem_empty_iff_false, iff_false]
  fin_cases x <;> decide

end AMTO
