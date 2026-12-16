/-
A Mathematical Theory of Opposites, Lean companion. Chapters 62 to 64: binary arithmetic,
Boolean operations and characteristic functions, and fuzzy membership with its cuts.

A word of width `n` is read from a bit function `ℕ → Bool` through its positions `0, ..., n-1`
(position 0 on the right); positions at or beyond `n` play no part.
-/
import Mathlib

namespace AMTO

open Finset

/-- Definition 62.1.1: `U_n(w) = Σ_{i<n} b_i 2^i`. -/
def Uval (n : ℕ) (w : ℕ → Bool) : ℕ := ∑ i ∈ range n, (w i).toNat * 2 ^ i

lemma Uval_succ (n : ℕ) (w : ℕ → Bool) : Uval (n + 1) w = Uval n w + (w n).toNat * 2 ^ n := by
  simp [Uval, sum_range_succ]

lemma Uval_lt (n : ℕ) (w : ℕ → Bool) : Uval n w < 2 ^ n := by
  induction n with
  | zero => simp [Uval]
  | succ n ih =>
    rw [Uval_succ, pow_succ]
    have : (w n).toNat ≤ 1 := Bool.toNat_le _
    nlinarith [Nat.one_le_two_pow (n := n)]

lemma Uval_congr (n : ℕ) (w v : ℕ → Bool) (h : ∀ i < n, w i = v i) : Uval n w = Uval n v :=
  sum_congr rfl fun i hi => by rw [h i (mem_range.1 hi)]

/-- Result 62.1.2. At a fixed width, two words have the same unsigned value exactly when they
agree at every position. -/
theorem result_62_1_2_injective (n : ℕ) (w v : ℕ → Bool) :
    Uval n w = Uval n v ↔ ∀ i < n, w i = v i := by
  constructor
  · induction n with
    | zero => intro _ i hi; omega
    | succ n ih =>
      intro h
      rw [Uval_succ, Uval_succ] at h
      have hw := Uval_lt n w
      have hv := Uval_lt n v
      have htop : w n = v n := by
        cases hwn : w n <;> cases hvn : v n <;> simp [hwn, hvn] at h ⊢ <;> omega
      rw [htop] at h
      have hlow := ih (by omega)
      intro i hi
      rcases Nat.lt_succ_iff_lt_or_eq.1 hi with h' | h'
      · exact hlow i h'
      · rw [h']; exact htop
  · exact Uval_congr n w v

/-- Result 62.1.2. The words of width `n` represent exactly the integers `0, ..., 2^n - 1`. -/
theorem result_62_1_2_range (n : ℕ) : ∀ m, m < 2 ^ n ↔ ∃ w, Uval n w = m := by
  intro m
  constructor
  · induction n generalizing m with
    | zero => intro hm; exact ⟨fun _ => false, by simp [Uval]; omega⟩
    | succ n ih =>
      intro hm
      obtain ⟨w, hw⟩ := ih (m % 2 ^ n) (Nat.mod_lt _ (by positivity))
      refine ⟨Function.update w n (decide (2 ^ n ≤ m)), ?_⟩
      rw [Uval_succ, Uval_congr n _ w (fun i hi => by simp [Function.update, Nat.ne_of_lt hi]), hw]
      simp only [Function.update_self]
      have hdiv := Nat.div_add_mod m (2 ^ n)
      rw [pow_succ] at hm
      by_cases h : 2 ^ n ≤ m
      · have : m / 2 ^ n = 1 := by
          apply le_antisymm
          · exact Nat.lt_succ_iff.1 ((Nat.div_lt_iff_lt_mul (by positivity)).2 (by linarith))
          · exact (Nat.le_div_iff_mul_le (by positivity)).2 (by linarith)
        simp [h]; rw [this] at hdiv; linarith
      · push Not at h
        have : m / 2 ^ n = 0 := Nat.div_eq_of_lt h
        simp [not_le.2 h]; rw [this] at hdiv; linarith
  · rintro ⟨w, rfl⟩; exact Uval_lt n w

/-- Result 62.1.2. Across widths, leading zeros preserve value: `U₃(011) = U₂(11) = 3`. -/
theorem result_62_1_2_leading_zero :
    Uval 3 (fun i => decide (i < 2)) = 3 ∧ Uval 2 (fun i => decide (i < 2)) = 3 := by
  decide

/-- The ripple-carry adder: `c₀` given, `c_{i+1} = (aᵢ ∧ bᵢ) ∨ (aᵢ ∧ cᵢ) ∨ (bᵢ ∧ cᵢ)`, and
`sᵢ = aᵢ ⊕ bᵢ ⊕ cᵢ` (Section 62.3). -/
def carry (a b : ℕ → Bool) (c₀ : Bool) : ℕ → Bool
  | 0 => c₀
  | i + 1 => (a i && b i) || (a i && carry a b c₀ i) || (b i && carry a b c₀ i)

def sumBit (a b : ℕ → Bool) (c₀ : Bool) (i : ℕ) : Bool :=
  xor (xor (a i) (b i)) (carry a b c₀ i)

/-- The column identity `aᵢ + bᵢ + cᵢ = sᵢ + 2 c_{i+1}`, checked on all eight rows. -/
lemma column (x y c : Bool) :
    x.toNat + y.toNat + c.toNat
      = (xor (xor x y) c).toNat + 2 * ((x && y) || (x && c) || (y && c)).toNat := by
  cases x <;> cases y <;> cases c <;> rfl

/-- Result 62.4.1. The adder is correct: `U_n(a) + U_n(b) + c₀ = U_n(s) + 2^n c_n`. -/
theorem result_62_4_1 (a b : ℕ → Bool) (c₀ : Bool) (n : ℕ) :
    Uval n a + Uval n b + c₀.toNat = Uval n (sumBit a b c₀) + 2 ^ n * (carry a b c₀ n).toNat := by
  induction n with
  | zero => simp [Uval, carry]
  | succ n ih =>
    rw [Uval_succ, Uval_succ, Uval_succ]
    have hcol := column (a n) (b n) (carry a b c₀ n)
    simp only [sumBit, carry] at hcol ⊢
    have hcolP := congrArg (fun z => z * 2 ^ n) hcol
    rw [pow_succ]
    linarith [hcolP, ih]

/-- Result 62.6.1. Keeping only `n` output bits is arithmetic modulo `2^n`. -/
theorem result_62_6_1_mod (a b : ℕ → Bool) (c₀ : Bool) (n : ℕ) :
    Uval n (sumBit a b c₀) ≡ Uval n a + Uval n b + c₀.toNat [MOD 2 ^ n] := by
  rw [result_62_4_1]
  exact (Nat.modEq_iff_dvd' (by omega)).2 ⟨(carry a b c₀ n).toNat, by omega⟩

/-- The signed (two's complement) value `S_n(w) = U_n(w) - b_{n-1} 2^n`. -/
def Sval (n : ℕ) (w : ℕ → Bool) : ℤ := Uval n w - (w (n - 1)).toNat * 2 ^ n

/-- A word given by its digits from the right. -/
def wordOf (l : List Bool) : ℕ → Bool := fun i => l.getD i false

/-- Result 62.6.1, the examples. Three-bit `111 + 001`: complete result `1000`, retained low
word `000` with final carry one. Width four, `0111 + 0001`: low word `1000`, final carry zero;
unsigned `7 + 1 = 8` fits, while the signed reading of `1000` is `-8`, so signed `+7 + 1` does
not. Width four, `1111 + 0001`: low word `0000`, final carry one; signed `-1 + 1 = 0` fits,
unsigned `15 + 1 = 16` does not. -/
theorem result_62_6_1_examples :
    (Uval 3 (sumBit (wordOf [true, true, true]) (wordOf [true]) false) = 0 ∧
      carry (wordOf [true, true, true]) (wordOf [true]) false 3 = true) ∧
    (Uval 4 (sumBit (wordOf [true, true, true, false]) (wordOf [true]) false) = 8 ∧
      carry (wordOf [true, true, true, false]) (wordOf [true]) false 4 = false ∧
      Sval 4 (sumBit (wordOf [true, true, true, false]) (wordOf [true]) false) = -8 ∧
      Sval 4 (wordOf [true, true, true, false]) = 7) ∧
    (Uval 4 (sumBit (wordOf [true, true, true, true]) (wordOf [true]) false) = 0 ∧
      carry (wordOf [true, true, true, true]) (wordOf [true]) false 4 = true ∧
      Sval 4 (wordOf [true, true, true, true]) = -1 ∧
      Uval 4 (wordOf [true, true, true, true]) = 15) := by
  decide

/-- Result 63.3.1. The laws of the Boolean operations, for every assignment of the inputs. -/
theorem result_63_3_1 :
    (∀ p q : Bool, !(p && q) = (!p || !q)) ∧ (∀ p q : Bool, !(p || q) = (!p && !q)) ∧
    (∀ p q : Bool, (p && q) = (q && p) ∧ (p || q) = (q || p)) ∧
    (∀ p q r : Bool, ((p && q) && r) = (p && (q && r)) ∧ ((p || q) || r) = (p || (q || r))) ∧
    (∀ p : Bool, (p && true) = p ∧ (p || false) = p ∧ (p && false) = false ∧ (p || true) = true) ∧
    (∀ p : Bool, (p && p) = p ∧ (p || p) = p) ∧
    (∀ p q r : Bool, (p && (q || r)) = ((p && q) || (p && r)) ∧
      (p || (q && r)) = ((p || q) && (p || r))) ∧
    (∀ p q : Bool, (p && (p || q)) = p ∧ (p || (p && q)) = p) ∧
    (∀ p : Bool, xor p p = false ∧ xor p false = p) := by
  decide

section Characteristic

open Classical

variable {X : Type*}

/-- The characteristic function of a subset. -/
noncomputable def chi (A : Set X) (x : X) : Bool := decide (x ∈ A)

/-- Result 63.5.1. For every entity `x`: `χ_{X∖A} = ¬χ_A`, `χ_{A∩B} = χ_A ∧ χ_B`,
`χ_{A∪B} = χ_A ∨ χ_B`, `χ_{A△B} = χ_A ⊕ χ_B`. -/
theorem result_63_5_1 (A B : Set X) (x : X) :
    chi Aᶜ x = !chi A x ∧ chi (A ∩ B) x = (chi A x && chi B x) ∧
    chi (A ∪ B) x = (chi A x || chi B x) ∧ chi (symmDiff A B) x = xor (chi A x) (chi B x) := by
  simp only [chi]
  refine ⟨by simp, by simp, by simp, ?_⟩
  by_cases ha : x ∈ A <;> by_cases hb : x ∈ B <;> simp [Set.mem_symmDiff, ha, hb]

/-- Result 63.5.2. Every function `X → 𝔹` is the characteristic function of exactly one subset,
so subsets and such functions correspond bijectively, for any carrier, finite or not. -/
noncomputable def result_63_5_2 : Set X ≃ (X → Bool) where
  toFun := chi
  invFun f := {x | f x = true}
  left_inv A := by ext x; simp [chi]
  right_inv f := by funext x; simp [chi]

theorem result_63_5_2_unique (f : X → Bool) (A : Set X) : chi A = f ↔ A = {x | f x = true} := by
  constructor
  · rintro rfl; ext x; simp [chi]
  · rintro rfl; funext x; simp [chi]

end Characteristic

section Fuzzy

open Set

/-- Definition 64.7: the cut `F_α = {x : μ(x) ≥ α}`. -/
def cut {X : Type*} (μ : X → ℝ) (α : ℝ) : Set X := {x | α ≤ μ x}

/-- Result 64.8.1. A grade in `[0, 1]` is recovered from the whole family of positive cuts:
`μ(x) = sup ({0} ∪ {α ∈ (0, 1] : x ∈ F_α})`. -/
theorem result_64_8_1 {X : Type*} (μ : X → ℝ) (h0 : ∀ x, 0 ≤ μ x) (h1 : ∀ x, μ x ≤ 1) (x : X) :
    μ x = sSup ({0} ∪ {α | α ∈ Set.Ioc 0 1 ∧ x ∈ cut μ α}) := by
  symm
  apply IsGreatest.csSup_eq
  constructor
  · rcases eq_or_lt_of_le (h0 x) with h | h
    · left; exact h.symm
    · right; exact ⟨⟨h, h1 x⟩, by simp [cut]⟩
  · rintro y (hy | ⟨-, hy⟩)
    · rw [mem_singleton_iff.1 hy]; exact h0 x
    · exact hy

/-- Result 64.8.1, the order. Squaring the grades keeps their order but changes interior
values, and the new `α`-cut is the old `√α`-cut. -/
theorem result_64_8_1_square {X : Type*} (μ : X → ℝ) (h0 : ∀ x, 0 ≤ μ x) :
    (∀ x y, μ x ≤ μ y ↔ μ x ^ 2 ≤ μ y ^ 2) ∧
    (∀ α, 0 ≤ α → cut (fun x => μ x ^ 2) α = cut μ (Real.sqrt α)) ∧
    ((1 / 2 : ℝ) ^ 2 ≠ 1 / 2) := by
  refine ⟨fun x y => (pow_le_pow_iff_left₀ (h0 x) (h0 y) two_ne_zero).symm, ?_, by norm_num⟩
  intro α hα
  ext x
  simp only [cut, Set.mem_ofPred_eq]
  constructor
  · intro h
    calc Real.sqrt α ≤ Real.sqrt (μ x ^ 2) := Real.sqrt_le_sqrt h
      _ = μ x := Real.sqrt_sq (h0 x)
  · intro h
    calc α = Real.sqrt α ^ 2 := (Real.sq_sqrt hα).symm
      _ ≤ μ x ^ 2 := pow_le_pow_left₀ (Real.sqrt_nonneg α) h 2

/-- Result 64.10.1. Thresholding `min` and `max` at a common level preserves intersection and
union. -/
theorem result_64_10_1 (u v α : ℝ) :
    (α ≤ min u v ↔ α ≤ u ∧ α ≤ v) ∧ (α ≤ max u v ↔ α ≤ u ∨ α ≤ v) :=
  ⟨le_min_iff, le_max_iff⟩

/-- Result 64.10.1, negation. Thresholding does not automatically preserve negation: with
`N(F)` graded by `1 - μ`, at `α = 1/2` the middle grade `1/2` passes both `F` and `N(F)`, so the
cut of `N(F)` is not the complement of the cut of `F`. -/
theorem result_64_10_1_negation :
    (1 / 2 : ℝ) ≤ 1 / 2 ∧ (1 / 2 : ℝ) ≤ 1 - 1 / 2 := by norm_num

/-- Section 64.10, the table. For the ramp `μ(g) = min(1, max(0, 2g - 1/2))` on tones in
`[0, 1]`: `F_α = [0.25 + 0.5α, 1]` for `0 < α ≤ 1`, and `N(F)_α = {μ ≤ 1 - α} = [0, 0.75 - 0.5α]`
for `0 < α ≤ 1`; so the thresholds `0.3, 0.5, 0.7` give `[0.4, 1]`, `[0.5, 1]`, `[0.6, 1]` and
`[0, 0.6]`, `[0, 0.5]`, `[0, 0.4]`. -/
noncomputable def ramp (g : ℝ) : ℝ := min 1 (max 0 (2 * g - 1 / 2))

theorem section_64_10_cuts (α g : ℝ) :
    (0 < α → α ≤ 1 → (α ≤ ramp g ↔ 1 / 4 + α / 2 ≤ g)) ∧
    (0 < α → α ≤ 1 → (ramp g ≤ 1 - α ↔ g ≤ 3 / 4 - α / 2)) := by
  simp only [ramp]
  constructor
  · intro ha0 ha1
    constructor
    · intro h
      have := le_min_iff.1 h
      rcases le_max_iff.1 this.2 with h' | h' <;> linarith
    · intro h
      exact le_min ha1 (le_max_of_le_right (by linarith))
  · intro ha0 ha1
    constructor
    · intro h
      rcases min_le_iff.1 h with h' | h'
      · linarith
      · have := (max_le_iff.1 h').2; linarith
    · intro h
      exact min_le_of_right_le (max_le (by linarith) (by linarith))

end Fuzzy

end AMTO
