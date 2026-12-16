/-
A Mathematical Theory of Opposites, Lean companion. Result 69.8.1: from a Turing machine to
a circuit. The construction rests on three facts proved here for any machine whose head moves
at most one cell per step: the head stays within `T` cells of its start for `T` steps; cells it
never reaches keep their symbols; and the next label of every cell is a fixed function of the
present labels of that cell and its two neighbours.
-/
import Mathlib

namespace AMTO

namespace TMCircuit

/-- A Turing machine: a partial rule table; `none` means no rule (halted). Moves are
`-1`, `0`, `1`. -/
structure TM (Q Γ : Type*) where
  δ : Q → Γ → Option (Q × Γ × ℤ)
  hmove : ∀ q a q' b d, δ q a = some (q', b, d) → d = -1 ∨ d = 0 ∨ d = 1

structure Config (Q Γ : Type*) where
  q : Q
  tape : ℤ → Γ
  h : ℤ

variable {Q Γ : Type*} (M : TM Q Γ)

/-- One step; a halted configuration is padded by `F̄(c) = c`. -/
def step (c : Config Q Γ) : Config Q Γ :=
  match M.δ c.q (c.tape c.h) with
  | none => c
  | some (q', b, d) => ⟨q', Function.update c.tape c.h b, c.h + d⟩

lemma step_h (c : Config Q Γ) : |(step M c).h - c.h| ≤ 1 := by
  unfold step
  split
  · simp
  · rename_i q' b d hδ
    simp only
    rcases M.hmove _ _ _ _ _ hδ with rfl | rfl | rfl <;> simp

lemma step_tape (c : Config Q Γ) (i : ℤ) (hi : i ≠ c.h) : (step M c).tape i = c.tape i := by
  unfold step
  split
  · rfl
  · simp [Function.update_of_ne hi]

/-- Result 69.8.1. In `T` moves the head cannot escape `[h₀ - T, h₀ + T]`. -/
theorem head_bound (c : Config Q Γ) : ∀ t : ℕ, |((step M)^[t] c).h - c.h| ≤ t := by
  intro t
  induction t with
  | zero => simp
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    have := step_h M ((step M)^[t] c)
    push_cast
    calc |(step M ((step M)^[t] c)).h - c.h|
        = |((step M ((step M)^[t] c)).h - ((step M)^[t] c).h) + (((step M)^[t] c).h - c.h)| := by
          ring_nf
      _ ≤ _ := abs_add_le _ _
      _ ≤ 1 + t := add_le_add this ih
      _ = t + 1 := by ring

/-- Result 69.8.1. A cell farther than `t` from the starting head position keeps its symbol for
the first `t` steps (so guard cells beyond the window stay blank). -/
theorem far_cells (c : Config Q Γ) (i : ℤ) :
    ∀ t : ℕ, (t : ℤ) < |i - c.h| → ((step M)^[t] c).tape i = c.tape i := by
  intro t
  induction t with
  | zero => intro _; rfl
  | succ t ih =>
    intro ht
    rw [Function.iterate_succ_apply']
    have hb := head_bound M c t
    have hne : i ≠ ((step M)^[t] c).h := by
      intro h
      rw [← h] at hb
      push_cast at ht
      linarith
    rw [step_tape M _ i hne, ih (by push_cast at ht ⊢; linarith)]

/-- The label of a cell: its symbol, and the control state if the head is there. -/
def label (c : Config Q Γ) (i : ℤ) : Γ × Option Q :=
  (c.tape i, if c.h = i then some c.q else none)

/-- The fixed local rule: the next label of a cell from the labels of the cell to its left,
itself, and the cell to its right. -/
def loc (l m r : Γ × Option Q) : Γ × Option Q :=
  let sym : Γ := match m.2 with
    | some q => match M.δ q m.1 with
      | none => m.1
      | some (_, b, _) => b
    | none => m.1
  let fromHere : Option Q := match m.2 with
    | some q => match M.δ q m.1 with
      | none => some q
      | some (q', _, d) => if d = 0 then some q' else none
    | none => none
  let fromLeft : Option Q := match l.2 with
    | some q => match M.δ q l.1 with
      | some (q', _, d) => if d = 1 then some q' else none
      | none => none
    | none => none
  let fromRight : Option Q := match r.2 with
    | some q => match M.δ q r.1 with
      | some (q', _, d) => if d = -1 then some q' else none
      | none => none
    | none => none
  (sym, fromHere <|> fromLeft <|> fromRight)

/-- Result 69.8.1, locality. For every configuration and every cell `i`, the next label at `i`
is `loc` of the present labels at `i - 1`, `i`, `i + 1`. -/
theorem locality (c : Config Q Γ) (i : ℤ) :
    label (step M c) i = loc M (label c (i - 1)) (label c i) (label c (i + 1)) := by
  obtain ⟨q, τ, h⟩ := c
  unfold label loc step
  simp only
  rcases hδ : M.δ q (τ h) with _ | ⟨q', b, d⟩
  · -- halted: nothing changes
    by_cases hi : h = i
    · subst hi; simp [hδ]
    · have h1 : ¬ h = i := hi
      by_cases hl : h = i - 1
      · subst hl
        have h2 : ¬ i - 1 = i + 1 := by omega
        simp [hδ, h1, h2]
      · by_cases hr : h = i + 1
        · subst hr
          have h2 : ¬ i + 1 = i - 1 := by omega
          simp [hδ, h1, h2]
        · simp [h1, hl, hr]
  · have hm := M.hmove _ _ _ _ _ hδ
    by_cases hi : h = i
    · subst hi
      have hl : ¬ h = h - 1 := by omega
      have hr : ¬ h = h + 1 := by omega
      rcases hm with rfl | rfl | rfl <;> simp [hδ, hl, hr]
    · by_cases hl : h = i - 1
      · subst hl
        have hr : ¬ i - 1 = i + 1 := by omega
        rcases hm with rfl | rfl | rfl <;> simp [hδ, hi, hr, Function.update_of_ne (Ne.symm hi)] <;>
          omega
      · by_cases hr : h = i + 1
        · subst hr
          rcases hm with rfl | rfl | rfl <;> simp [hδ, hi, hl, Function.update_of_ne (Ne.symm hi)] <;>
            omega
        · have hd : ¬ h + d = i := by rcases hm with rfl | rfl | rfl <;> omega
          simp [hi, hl, hr, hd, Function.update_of_ne (Ne.symm hi)]

/-- Result 69.8.1, the window. Starting with the head at cell `0` on an input of length `n`,
for `t ≤ T` (and a nonempty input, `n ≥ 1`) the cells `-T-1` and `n+T` keep their initial labels (no head can reach them),
and every interior cell of the window `[-T-1, n+T]` is updated by `loc` from its neighbours
inside the window. Replicating `loc` over the `n + 2T + 2` window cells through `T` layers
therefore reproduces the time-`T` configuration on the window: `(n + 2T + 2) T` local updates,
in `T` layers. -/
theorem window (c : Config Q Γ) (hc : c.h = 0) (n T : ℕ) (hn : 0 < n) :
    (∀ t ≤ T, label ((step M)^[t] c) (-(T : ℤ) - 1) = (c.tape (-(T : ℤ) - 1), none) ∧
      label ((step M)^[t] c) ((n : ℤ) + T) = (c.tape ((n : ℤ) + T), none)) ∧
    (∀ t i, label ((step M)^[t + 1] c) i
      = loc M (label ((step M)^[t] c) (i - 1)) (label ((step M)^[t] c) i)
          (label ((step M)^[t] c) (i + 1))) ∧
    (n + 2 * T + 2) * T ≤ 5 * (max n T + 1) ^ 2 := by
  refine ⟨?_, fun t i => by rw [Function.iterate_succ_apply']; exact locality M _ i, ?_⟩
  · intro t ht
    have hb := head_bound M c t
    rw [hc, sub_zero] at hb
    constructor
    · unfold label
      have hfar : (t : ℤ) < |(-(T : ℤ) - 1) - c.h| := by
        rw [hc, sub_zero, abs_of_neg (by omega)]; omega
      rw [far_cells M c _ t hfar]
      congr 1
      rw [if_neg]
      intro h
      rw [h, abs_le] at hb
      omega
    · unfold label
      have hfar : (t : ℤ) < |((n : ℤ) + T) - c.h| := by
        rw [hc, sub_zero, abs_of_nonneg (by omega)]; omega
      rw [far_cells M c _ t hfar]
      congr 1
      rw [if_neg]
      intro h
      rw [h, abs_le] at hb
      omega
  · have h1 : n ≤ max n T := le_max_left _ _
    have h2 : T ≤ max n T := le_max_right _ _
    nlinarith

end TMCircuit

end AMTO
