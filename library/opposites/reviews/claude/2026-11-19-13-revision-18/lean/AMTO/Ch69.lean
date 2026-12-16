/-
A Mathematical Theory of Opposites, Lean companion. Chapter 69: the six-rule incrementer.
-/
import Mathlib

namespace AMTO

namespace Incrementer

/-- Tape symbols `0`, `1` and blank. -/
inductive Sym | zero | one | blank
  deriving DecidableEq

/-- Control states. -/
inductive St | seek | carry | halt
  deriving DecidableEq

/-- A configuration: control state, tape, head position. -/
structure Cfg where
  q : St
  tape : ℤ → Sym
  h : ℤ

/-- The six rules of Section 69.3; a halted configuration stays as it is. -/
def step (c : Cfg) : Cfg :=
  match c.q, c.tape c.h with
  | .seek, .zero => ⟨.seek, c.tape, c.h + 1⟩
  | .seek, .one => ⟨.seek, c.tape, c.h + 1⟩
  | .seek, .blank => ⟨.carry, c.tape, c.h - 1⟩
  | .carry, .one => ⟨.carry, Function.update c.tape c.h .zero, c.h - 1⟩
  | .carry, .zero => ⟨.halt, Function.update c.tape c.h .one, c.h⟩
  | .carry, .blank => ⟨.halt, Function.update c.tape c.h .one, c.h⟩
  | .halt, _ => c

def digit (b : Bool) : Sym := if b then .one else .zero

/-- The input tape: the word `bit 0 … bit (n-1)` (most significant bit at cell 0) on cells
`0, …, n-1`, blank elsewhere. -/
def inputTape (n : ℕ) (bit : ℕ → Bool) (i : ℤ) : Sym :=
  if 0 ≤ i ∧ i < n then digit (bit i.toNat) else .blank

/-- The unsigned value of the word on cells `0, …, n-1`: cell `i` has weight `2^(n-1-i)`. -/
def val (n : ℕ) (bit : ℕ → Bool) : ℕ := ∑ i ∈ Finset.range n, (bit i).toNat * 2 ^ (n - 1 - i)

lemma step_halt (c : Cfg) (h : c.q = .halt) : step c = c := by
  obtain ⟨q, τ, p⟩ := c
  simp only at h
  subst h
  simp only [step]

lemma iterate_halt (c : Cfg) (h : c.q = .halt) (t : ℕ) : step^[t] c = c := by
  induction t with
  | zero => rfl
  | succ t ih => rw [Function.iterate_succ_apply, step_halt c h, ih]

/-- The tape after `j` carry transitions: cells `n-j, …, n-1` set to `0`. -/
def carryTape (n : ℕ) (bit : ℕ → Bool) (j : ℕ) (i : ℤ) : Sym :=
  if (n : ℤ) - j ≤ i ∧ i < n then .zero else inputTape n bit i

section Run

variable (n : ℕ) (bit : ℕ → Bool) (k : ℕ)

lemma seek_phase : ∀ j ≤ n, step^[j] ⟨.seek, inputTape n bit, 0⟩ = ⟨.seek, inputTape n bit, j⟩ := by
  intro j hj
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [Function.iterate_succ_apply', ih (by omega)]
    have hcell : inputTape n bit j = digit (bit j) := by
      simp [inputTape, show (j : ℤ) < n by omega]
    simp only [step, hcell]
    cases bit j <;> simp [digit]

lemma boundary : step^[n + 1] ⟨.seek, inputTape n bit, 0⟩ = ⟨.carry, inputTape n bit, (n : ℤ) - 1⟩ := by
  rw [Function.iterate_succ_apply', seek_phase n bit n le_rfl]
  have : inputTape n bit n = .blank := by simp [inputTape]
  simp only [step, this]

lemma carry_phase (hk : k ≤ n) (hones : ∀ j < k, bit (n - 1 - j) = true) :
    ∀ j ≤ k, step^[n + 1 + j] ⟨.seek, inputTape n bit, 0⟩
      = ⟨.carry, carryTape n bit j, (n : ℤ) - 1 - j⟩ := by
  intro j hj
  induction j with
  | zero =>
    rw [Nat.add_zero, boundary]
    congr 1
    · funext i; simp only [carryTape, Nat.cast_zero, sub_zero]; split_ifs with h <;> [omega; rfl]
    · simp
  | succ j ih =>
    rw [show n + 1 + (j + 1) = (n + 1 + j) + 1 by ring, Function.iterate_succ_apply',
      ih (by omega)]
    have hpos : (0 : ℤ) ≤ (n : ℤ) - 1 - j := by omega
    have hcell : carryTape n bit j ((n : ℤ) - 1 - j) = .one := by
      have htn : ((n : ℤ) - 1 - j).toNat = n - 1 - j := by omega
      simp only [carryTape, inputTape, htn]
      rw [if_neg (by omega), if_pos ⟨hpos, by omega⟩, hones j (by omega)]
      rfl
    simp only [step, hcell]
    congr 1
    · funext i
      by_cases hi : i = (n : ℤ) - 1 - j
      · subst hi
        simp only [Function.update_self, carryTape]
        rw [if_pos (by push_cast; omega)]
      · rw [Function.update_of_ne hi]
        simp only [carryTape]
        by_cases h1 : (n : ℤ) - j ≤ i ∧ i < n
        · rw [if_pos h1, if_pos (by push_cast; omega)]
        · rw [if_neg h1, if_neg (by push_cast; omega)]
    · push_cast; ring

/-- Halting is final: once halted at time `T`, the configuration stays. -/
lemma stays (c0 : Cfg) (T : ℕ) (hT : (step^[T] c0).q = .halt) :
    ∀ t ≥ T, step^[t] c0 = step^[T] c0 := by
  intro t ht
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le ht
  rw [add_comm, Function.iterate_add_apply, iterate_halt _ hT]

/-- The weights of `k` trailing positions add up to `2^k - 1`. -/
lemma tail_weights (n : ℕ) : ∀ k ≤ n, (∑ i ∈ Finset.Ico (n - k) n, 2 ^ (n - 1 - i)) + 1 = 2 ^ k := by
  intro k hk
  induction k with
  | zero => simp
  | succ k ih =>
    have hsplit : Finset.Ico (n - (k + 1)) n = insert (n - (k + 1)) (Finset.Ico (n - k) n) := by
      ext i; simp only [Finset.mem_Ico, Finset.mem_insert]; omega
    rw [hsplit, Finset.sum_insert (by simp; omega), show n - 1 - (n - (k + 1)) = k by omega,
      add_assoc, ih (by omega), pow_succ]
    ring

/-- Result 69.5.1, the case `k < n`. With `k` trailing ones followed (to the left) by a zero,
the machine halts after exactly `n + k + 2` transitions, never before, with the zero at cell
`n-1-k` turned into one and the `k` trailing ones into zeros; the represented value has
increased by one, and every head position lies in `[0, n]`. -/
theorem result_69_5_1_no_overflow (hk : k < n) (hones : ∀ j < k, bit (n - 1 - j) = true)
    (hzero : bit (n - 1 - k) = false) :
    let c0 : Cfg := ⟨.seek, inputTape n bit, 0⟩
    let out : ℕ → Bool := fun i => if i < n - 1 - k then bit i else if i = n - 1 - k then true
      else false
    (∀ t < n + k + 2, (step^[t] c0).q ≠ .halt) ∧
    step^[n + k + 2] c0 = ⟨.halt, inputTape n out, (n : ℤ) - 1 - k⟩ ∧
    (∀ t ≥ n + k + 2, step^[t] c0 = step^[n + k + 2] c0) ∧
    val n out = val n bit + 1 ∧
    (∀ t, 0 ≤ (step^[t] c0).h ∧ (step^[t] c0).h ≤ n) := by
  intro c0 out
  have hseek := seek_phase n bit
  have hcarry := carry_phase n bit k hk.le hones
  have hpos : (0 : ℤ) ≤ (n : ℤ) - 1 - k := by omega
  have htn : ((n : ℤ) - 1 - k).toNat = n - 1 - k := by omega
  have hfinal : step^[n + k + 2] c0 = ⟨.halt, inputTape n out, (n : ℤ) - 1 - k⟩ := by
    rw [show n + k + 2 = (n + 1 + k) + 1 by ring, Function.iterate_succ_apply', hcarry k le_rfl]
    have hcell : carryTape n bit k ((n : ℤ) - 1 - k) = .zero := by
      simp only [carryTape, inputTape, htn]
      rw [if_neg (by omega), if_pos ⟨hpos, by omega⟩, hzero]; rfl
    simp only [step, hcell]
    congr 1
    funext i
    by_cases hi : i = (n : ℤ) - 1 - k
    · subst hi
      simp only [Function.update_self, inputTape, htn, out]
      rw [if_pos ⟨hpos, by omega⟩]; simp [digit]
    · rw [Function.update_of_ne hi]
      simp only [carryTape, inputTape, out]
      by_cases h1 : (n : ℤ) - k ≤ i ∧ i < n
      · rw [if_pos h1, if_pos ⟨by omega, h1.2⟩, if_neg (by omega), if_neg (by omega)]; rfl
      · rw [if_neg h1]
        by_cases h2 : 0 ≤ i ∧ i < n
        · rw [if_pos h2, if_pos h2, if_pos (by omega)]
        · rw [if_neg h2, if_neg h2]
  refine ⟨?_, hfinal, stays c0 _ (by rw [hfinal]), ?_, ?_⟩
  · intro t ht
    rcases Nat.lt_or_ge t (n + 1) with h | h
    · rw [hseek t (by omega)]; simp
    · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
      rw [hcarry j (by omega)]; simp
  · -- the value increases by one
    have hm : n - 1 - k < n := by omega
    have hsplit : ∀ w : ℕ → Bool, val n w = (∑ i ∈ Finset.range (n - 1 - k), (w i).toNat * 2 ^ (n - 1 - i))
        + (w (n - 1 - k)).toNat * 2 ^ k
        + ∑ i ∈ Finset.Ico (n - k) n, (w i).toNat * 2 ^ (n - 1 - i) := by
      intro w
      have hmk : n - k = (n - 1 - k) + 1 := by omega
      have h1 := Finset.sum_range_add_sum_Ico (fun i => (w i).toNat * 2 ^ (n - 1 - i))
        (show (n - 1 - k) + 1 ≤ n by omega)
      rw [Finset.sum_range_succ] at h1
      rw [val, ← h1, hmk, show n - 1 - (n - 1 - k) = k by omega]
    rw [hsplit out, hsplit bit]
    have hlow : ∑ i ∈ Finset.range (n - 1 - k), (out i).toNat * 2 ^ (n - 1 - i)
        = ∑ i ∈ Finset.range (n - 1 - k), (bit i).toNat * 2 ^ (n - 1 - i) :=
      Finset.sum_congr rfl fun i hi => by
        simp only [out, if_pos (Finset.mem_range.1 hi)]
    have hhigh_out : ∑ i ∈ Finset.Ico (n - k) n, (out i).toNat * 2 ^ (n - 1 - i) = 0 :=
      Finset.sum_eq_zero fun i hi => by
        have := Finset.mem_Ico.1 hi
        simp only [out, if_neg (show ¬ i < n - 1 - k by omega),
          if_neg (show ¬ i = n - 1 - k by omega)]; simp
    have hhigh_bit : ∑ i ∈ Finset.Ico (n - k) n, (bit i).toNat * 2 ^ (n - 1 - i)
        = ∑ i ∈ Finset.Ico (n - k) n, 2 ^ (n - 1 - i) :=
      Finset.sum_congr rfl fun i hi => by
        have := Finset.mem_Ico.1 hi
        have hb : bit i = true := by
          have := hones (n - 1 - i) (by omega)
          rwa [show n - 1 - (n - 1 - i) = i by omega] at this
        simp [hb]
    have htw := tail_weights n k hk.le
    rw [hlow, hhigh_out, hhigh_bit, hzero]
    simp [out]
    omega
  · intro t
    rcases Nat.lt_or_ge t (n + 1) with h | h
    · rw [hseek t (by omega)]; simp; omega
    · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
      rcases Nat.lt_or_ge j (k + 1) with hj | hj
      · rw [hcarry j (by omega)]; simp; omega
      · rw [stays c0 (n + k + 2) (by rw [hfinal]) _ (by omega), hfinal]; simp; omega

/-- Result 69.5.1, the case `k = n` (all ones). The machine halts after exactly `2n + 2`
transitions, never before, with cells `0, …, n-1` set to zero and a new leading one at cell
`-1`; read from cell `-1`, the output word `1 0ⁿ` has value `2ⁿ = U(1ⁿ) + 1`, and every head
position lies in `[-1, n]`. -/
theorem result_69_5_1_overflow (hn : 0 < n) (hones : ∀ j < n, bit (n - 1 - j) = true) :
    let c0 : Cfg := ⟨.seek, inputTape n bit, 0⟩
    (∀ t < n + n + 2, (step^[t] c0).q ≠ .halt) ∧
    step^[n + n + 2] c0 = ⟨.halt, fun i => inputTape (n + 1) (fun j => decide (j = 0)) (i + 1), -1⟩ ∧
    (∀ t ≥ n + n + 2, step^[t] c0 = step^[n + n + 2] c0) ∧
    val (n + 1) (fun j => decide (j = 0)) = val n bit + 1 ∧
    (∀ t, -1 ≤ (step^[t] c0).h ∧ (step^[t] c0).h ≤ n) := by
  intro c0
  have hseek := seek_phase n bit
  have hcarry := carry_phase n bit n le_rfl hones
  have hfinal : step^[n + n + 2] c0
      = ⟨.halt, fun i => inputTape (n + 1) (fun j => decide (j = 0)) (i + 1), -1⟩ := by
    rw [show n + n + 2 = (n + 1 + n) + 1 by ring, Function.iterate_succ_apply', hcarry n le_rfl]
    have hcell : carryTape n bit n ((n : ℤ) - 1 - n) = .blank := by
      simp only [carryTape, inputTape]
      rw [if_neg (by omega), if_neg (by omega)]
    simp only [step, hcell]
    congr 1
    · funext i
      by_cases hi : i = (n : ℤ) - 1 - n
      · subst hi
        simp only [Function.update_self, inputTape]
        rw [if_pos ⟨by omega, by omega⟩, show ((n : ℤ) - 1 - n + 1).toNat = 0 by omega]; rfl
      · rw [Function.update_of_ne hi]
        simp only [carryTape, inputTape]
        by_cases h1 : (n : ℤ) - n ≤ i ∧ i < n
        · rw [if_pos h1, if_pos ⟨by omega, by push_cast; omega⟩]
          simp only [digit, decide_eq_true_eq]
          rw [if_neg (by omega)]
        · rw [if_neg h1, if_neg (by omega), if_neg (by push_cast; omega)]
    · ring
  refine ⟨?_, hfinal, stays c0 _ (by rw [hfinal]), ?_, ?_⟩
  · intro t ht
    rcases Nat.lt_or_ge t (n + 1) with h | h
    · rw [hseek t (by omega)]; simp
    · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
      rw [hcarry j (by omega)]; simp
  · have h1 : val (n + 1) (fun j => decide (j = 0)) = 2 ^ n := by
      rw [val, Finset.sum_range_succ']
      simp only [decide_eq_true_eq, Nat.add_one_ne_zero, decide_false, Bool.toNat_false, zero_mul,
        Finset.sum_const_zero, zero_add, decide_true, Bool.toNat_true, one_mul]
      congr 1
    have h2 : val n bit + 1 = 2 ^ n := by
      have htw := tail_weights n n le_rfl
      rw [Nat.sub_self] at htw
      rw [← htw, val, Finset.range_eq_Ico]
      congr 1
      refine Finset.sum_congr rfl fun i hi => ?_
      have := Finset.mem_Ico.1 hi
      have hb : bit i = true := by
        have := hones (n - 1 - i) (by omega)
        rwa [show n - 1 - (n - 1 - i) = i by omega] at this
      simp [hb]
    omega
  · intro t
    rcases Nat.lt_or_ge t (n + 1) with h | h
    · rw [hseek t (by omega)]; simp; omega
    · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
      rcases Nat.lt_or_ge j (n + 1) with hj | hj
      · rw [hcarry j (by omega)]; simp; omega
      · rw [stays c0 (n + n + 2) (by rw [hfinal]) _ (by omega), hfinal]; simp

/-- Result 69.5.1, the step count: `t(w) = n + k + 2` with `0 ≤ k ≤ n`, so
`n + 2 ≤ t(w) ≤ 2n + 2`. -/
theorem result_69_5_1_time (hk : k ≤ n) : n + 2 ≤ n + k + 2 ∧ n + k + 2 ≤ 2 * n + 2 := by
  omega

end Run

end Incrementer

end AMTO
