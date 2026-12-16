/-
A Mathematical Theory of Opposites, Lean companion. Chapter 43: finite entropy, the chain
identity, mutual information. Natural logarithms (bits differ by the factor `ln 2`).
A joint law is `r : α → β → ℝ`, nonnegative, summing to 1.
-/
import Mathlib

namespace AMTO

open Real Finset

variable {α β : Type*} [Fintype α] [Fintype β]

/-- Marginals. -/
def pX (r : α → β → ℝ) (a : α) : ℝ := ∑ b, r a b
def pY (r : α → β → ℝ) (b : β) : ℝ := ∑ a, r a b

/-- `-t log t`, with value 0 at 0 (Mathlib's `negMulLog`). -/
noncomputable def ent (t : ℝ) : ℝ := negMulLog t

noncomputable def Hjoint (r : α → β → ℝ) : ℝ := ∑ a, ∑ b, ent (r a b)
noncomputable def HY (r : α → β → ℝ) : ℝ := ∑ b, ent (pY r b)
noncomputable def HX (r : α → β → ℝ) : ℝ := ∑ a, ent (pX r a)
/-- Conditional entropy `H(X|Y) = -Σ r log (r / p_Y)`. -/
noncomputable def HXgY (r : α → β → ℝ) : ℝ := ∑ a, ∑ b, -(r a b * log (r a b / pY r b))
/-- Mutual information `I(X;Y) = Σ r log (r / (p_X p_Y))`. -/
noncomputable def MI (r : α → β → ℝ) : ℝ := ∑ a, ∑ b, r a b * log (r a b / (pX r a * pY r b))

lemma le_pY (r : α → β → ℝ) (hr : ∀ a b, 0 ≤ r a b) (a : α) (b : β) : r a b ≤ pY r b :=
  single_le_sum (f := fun a => r a b) (fun a _ => hr a b) (mem_univ a)

lemma le_pX (r : α → β → ℝ) (hr : ∀ a b, 0 ≤ r a b) (a : α) (b : β) : r a b ≤ pX r a :=
  single_le_sum (f := fun b => r a b) (fun b _ => hr a b) (mem_univ b)

/-- Result 43.4.2. The chain identity `H(X,Y) = H(Y) + H(X|Y)`. -/
theorem result_43_4_2 (r : α → β → ℝ) (hr : ∀ a b, 0 ≤ r a b) :
    Hjoint r = HY r + HXgY r := by
  have hcell : ∀ a b, ent (r a b) = -(r a b * log (pY r b)) + -(r a b * log (r a b / pY r b)) := by
    intro a b
    rcases (hr a b).eq_or_lt with h | h
    · rw [← h]; simp [ent]
    · have hp : 0 < pY r b := lt_of_lt_of_le h (le_pY r hr a b)
      rw [log_div h.ne' hp.ne', ent, negMulLog]; ring
  have hY : HY r = ∑ a, ∑ b, -(r a b * log (pY r b)) := by
    rw [HY, sum_comm]
    refine sum_congr rfl fun b _ => ?_
    rw [ent, negMulLog, pY, neg_mul, sum_mul, ← sum_neg_distrib]
  rw [Hjoint, hY, HXgY, ← sum_add_distrib]
  refine sum_congr rfl fun a _ => ?_
  rw [← sum_add_distrib]
  exact sum_congr rfl fun b _ => hcell a b

/-- Result 43.4.4. For a finite joint law, mutual information is symmetric and nonnegative,
and it is zero exactly when the joint law is the product of its marginals. -/
theorem result_43_4_4 (r : α → β → ℝ) (hr : ∀ a b, 0 ≤ r a b) (h1 : ∑ a, ∑ b, r a b = 1) :
    MI r = MI (fun b a => r a b) ∧ 0 ≤ MI r ∧ (MI r = 0 ↔ ∀ a b, r a b = pX r a * pY r b) := by
  set s : α → β → ℝ := fun a b => pX r a * pY r b with hs
  have hs0 : ∀ a b, 0 ≤ s a b := fun a b =>
    mul_nonneg (sum_nonneg fun _ _ => hr _ _) (sum_nonneg fun _ _ => hr _ _)
  have hs1 : ∑ a, ∑ b, s a b = 1 := by
    simp only [hs, ← mul_sum, ← sum_mul]
    have e1 : ∑ a, pX r a = 1 := h1
    have e2 : ∑ b, pY r b = 1 := by simp only [pY]; rw [sum_comm]; exact h1
    rw [e1, e2, one_mul]
  have hpos : ∀ a b, 0 < r a b → 0 < s a b := fun a b h =>
    mul_pos (lt_of_lt_of_le h (le_pX r hr a b)) (lt_of_lt_of_le h (le_pY r hr a b))
  -- the cell gap g = r log(r/s) - (r - s) is nonnegative, and zero only where r = s
  let g : α → β → ℝ := fun a b => r a b * log (r a b / s a b) - (r a b - s a b)
  have g0 : ∀ a b, 0 ≤ g a b := by
    intro a b
    rcases (hr a b).eq_or_lt with h | h
    · simp only [g, ← h]; simp [hs0 a b]
    · have hsp := hpos a b h
      have hl := log_le_sub_one_of_pos (div_pos hsp h)
      rw [log_div hsp.ne' h.ne'] at hl
      simp only [g]
      rw [log_div h.ne' hsp.ne']
      have e : r a b * (s a b / r a b - 1) = s a b - r a b := by field_simp
      nlinarith [mul_le_mul_of_nonneg_left hl h.le]
  have gzero : ∀ a b, g a b = 0 → r a b = s a b := by
    intro a b hg
    rcases (hr a b).eq_or_lt with h | h
    · simp only [g, ← h] at hg; simp at hg; rw [← h, hg]
    · have hsp := hpos a b h
      by_contra hne
      have hne' : s a b / r a b ≠ 1 := by
        intro h'; rw [div_eq_one_iff_eq h.ne'] at h'; exact hne h'.symm
      have hl := log_lt_sub_one_of_pos (div_pos hsp h) hne'
      rw [log_div hsp.ne' h.ne'] at hl
      simp only [g] at hg
      rw [log_div h.ne' hsp.ne'] at hg
      have e : r a b * (s a b / r a b - 1) = s a b - r a b := by field_simp
      nlinarith [mul_lt_mul_of_pos_left hl h]
  have hMI : MI r = ∑ a, ∑ b, g a b := by
    have e : ∑ a, ∑ b, g a b = (∑ a, ∑ b, r a b * log (r a b / s a b)) -
        ((∑ a, ∑ b, r a b) - ∑ a, ∑ b, s a b) := by
      simp only [g, sum_sub_distrib]
    rw [e, h1, hs1, sub_self, sub_zero]; rfl
  have hsym : MI r = MI (fun b a => r a b) := by
    simp only [MI, pX, pY]; rw [sum_comm]
    refine sum_congr rfl fun b _ => sum_congr rfl fun a _ => ?_
    rw [mul_comm (∑ b, r a b)]
  refine ⟨hsym, ?_, ⟨fun h0 => ?_, fun hind => ?_⟩⟩
  · rw [hMI]; exact sum_nonneg fun a _ => sum_nonneg fun b _ => g0 a b
  · rw [hMI] at h0
    have hrow := (sum_eq_zero_iff_of_nonneg fun a _ => sum_nonneg fun b _ => g0 a b).1 h0
    intro a b
    have hcell := (sum_eq_zero_iff_of_nonneg fun b _ => g0 a b).1 (hrow a (mem_univ a)) b (mem_univ b)
    exact gzero a b hcell
  · rw [hMI]
    refine sum_eq_zero fun a _ => sum_eq_zero fun b _ => ?_
    simp only [g]
    have : r a b = s a b := hind a b
    rcases (hr a b).eq_or_lt with h | h
    · rw [← this, ← h]; simp
    · rw [this, div_self (hpos a b h).ne', log_one]; ring

/-- Result 43.5.1. Conditioning reduces entropy on average: `H(X|Y) ≤ H(X)`, since
`H(X) - H(X|Y) = I(X;Y) ≥ 0`. -/
theorem result_43_5_1 (r : α → β → ℝ) (hr : ∀ a b, 0 ≤ r a b) (h1 : ∑ a, ∑ b, r a b = 1) :
    HX r - HXgY r = MI r ∧ HXgY r ≤ HX r := by
  have key : HX r - HXgY r = MI r := by
    have hcell : ∀ a b, -(r a b * log (pX r a)) + r a b * log (r a b / pY r b)
        = r a b * log (r a b / (pX r a * pY r b)) := by
      intro a b
      rcases (hr a b).eq_or_lt with h | h
      · rw [← h]; simp
      · have hx : 0 < pX r a := lt_of_lt_of_le h (le_pX r hr a b)
        have hy : 0 < pY r b := lt_of_lt_of_le h (le_pY r hr a b)
        rw [log_div h.ne' hy.ne', log_div h.ne' (mul_pos hx hy).ne', log_mul hx.ne' hy.ne']; ring
    have hXs : HX r = ∑ a, ∑ b, -(r a b * log (pX r a)) := by
      refine sum_congr rfl fun a _ => ?_
      rw [ent, negMulLog, pX, neg_mul, sum_mul, ← sum_neg_distrib]
    rw [hXs, HXgY, MI, ← sum_sub_distrib]
    refine sum_congr rfl fun a _ => ?_
    rw [← sum_sub_distrib]
    refine sum_congr rfl fun b _ => ?_
    rw [← hcell]; ring
  exact ⟨key, by linarith [(result_43_4_4 r hr h1).2.1]⟩

end AMTO
