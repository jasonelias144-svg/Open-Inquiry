/-
A Mathematical Theory of Opposites, Lean companion. Chapter 23 (first part): involutions,
their blocks, counts and parity.
-/
import Mathlib

namespace AMTO

variable {X : Type*}

/-- Result 23.1.2. Every involution is bijective and is its own inverse; conversely a
bijective self-map equal to its own inverse is an involution. -/
theorem result_23_1_2 (f : X → X) :
    (Function.Involutive f → Function.Bijective f ∧ f ∘ f = id) ∧
    (∀ g : X → X, Function.Bijective f → g ∘ f = id → f ∘ g = id → g = f →
      Function.Involutive f) := by
  refine ⟨fun h => ⟨h.bijective, funext h⟩, ?_⟩
  rintro g - hgf - rfl x
  exact congrFun hgf x

/-- The block of `x` under `f`: `B_x = {x, f x}` (Section 23.2). -/
def block [DecidableEq X] (f : X → X) (x : X) : Finset X := {x, f x}

/-- Result 23.2.1, first direction. For an involution the blocks `B_x = {x, f x}` contain
their own element, have at most two elements (one exactly at a fixed point), are carried to
themselves by `f`, and any two blocks that share an element are equal: they form a partition
into singleton and two-element blocks. -/
theorem result_23_2_1_blocks [DecidableEq X] (f : X → X) (hf : Function.Involutive f) (x : X) :
    x ∈ block f x ∧ (block f x).card ≤ 2 ∧ ((block f x).card = 1 ↔ f x = x) ∧
    (∀ z ∈ block f x, f z ∈ block f x) ∧
    (∀ y z, z ∈ block f x → z ∈ block f y → block f x = block f y) := by
  refine ⟨by simp [block], Finset.card_le_two, ?_, ?_, ?_⟩
  · simp only [block]
    constructor
    · intro h
      by_contra hne
      rw [Finset.card_pair (Ne.symm hne)] at h
      exact absurd h (by norm_num)
    · intro h; rw [h]; simp
  · intro z hz
    simp only [block, Finset.mem_insert, Finset.mem_singleton] at hz ⊢
    rcases hz with h | h
    · right; rw [h]
    · left; rw [h, hf x]
  · intro y z hx hy
    have key : ∀ w, z ∈ block f w → block f w = block f z := by
      intro w hw
      simp only [block, Finset.mem_insert, Finset.mem_singleton] at hw
      rcases hw with rfl | rfl
      · rfl
      · simp only [block, hf w]; exact Finset.pair_comm _ _
    rw [key x hx, key y hy]

/-- Result 23.2.1, converse direction. A partition of a finite carrier into blocks of one or
two elements (a setoid whose classes have at most two members) determines an involution:
fix each singleton and exchange the two members of each pair. Its blocks are the classes. -/
theorem result_23_2_1_partition [Fintype X] [DecidableEq X] (s : Setoid X) [DecidableRel s.r]
    (hc : ∀ x, (Finset.univ.filter (fun y => s.r x y)).card ≤ 2) :
    ∃ f : X → X, Function.Involutive f ∧
      ∀ x, block f x = Finset.univ.filter (fun y => s.r x y) := by
  classical
  let cls : X → Finset X := fun x => Finset.univ.filter (fun y => s.r x y)
  have mem_cls : ∀ x y, y ∈ cls x ↔ s.r x y := by intro x y; simp [cls]
  have cls_eq : ∀ x y, s.r x y → cls x = cls y := by
    intro x y hxy; ext z; simp only [mem_cls]
    exact ⟨fun h => s.iseqv.trans (s.iseqv.symm hxy) h, fun h => s.iseqv.trans hxy h⟩
  let f : X → X := fun x => if h : ((cls x).erase x).Nonempty then h.choose else x
  have hfx : ∀ x, s.r x (f x) ∧ (f x ≠ x → cls x = {x, f x}) ∧ (f x = x → cls x = {x}) := by
    intro x
    have hx : x ∈ cls x := (mem_cls x x).2 (s.iseqv.refl x)
    by_cases h : ((cls x).erase x).Nonempty
    · have hfeq : f x = h.choose := dif_pos h
      have hm := h.choose_spec
      rw [← hfeq] at hm
      have hne : f x ≠ x := (Finset.mem_erase.1 hm).1
      have hin : f x ∈ cls x := (Finset.mem_erase.1 hm).2
      refine ⟨(mem_cls _ _).1 hin, fun _ => ?_, fun h' => absurd h' hne⟩
      have hsub : ({x, f x} : Finset X) ⊆ cls x := by
        intro z hz; simp at hz; rcases hz with rfl | rfl; exacts [hx, hin]
      exact (Finset.eq_of_subset_of_card_le hsub (by
        rw [Finset.card_pair (Ne.symm hne)]; exact hc x)).symm
    · have hfeq : f x = x := dif_neg h
      refine ⟨by (rw [hfeq]; try exact s.iseqv.refl x), fun h' => absurd hfeq h', fun _ => ?_⟩
      rw [Finset.not_nonempty_iff_eq_empty] at h
      ext z; constructor
      · intro hz
        by_contra hzx
        have : z ∈ (cls x).erase x := Finset.mem_erase.2 ⟨by simpa using hzx, hz⟩
        rw [h] at this; exact absurd this (Finset.notMem_empty z)
      · intro hz; simp at hz; rw [hz]; exact hx
  have invol : Function.Involutive f := by
    intro x
    obtain ⟨hr, h2, h1⟩ := hfx x
    by_cases hne : f x = x
    · rw [hne, hne]
    · have hcx := h2 hne
      have hcy : cls (f x) = cls x := (cls_eq x (f x) hr).symm
      obtain ⟨hr', h2', h1'⟩ := hfx (f x)
      have hin : f (f x) ∈ cls x := by rw [← hcy]; exact (mem_cls _ _).2 hr'
      rw [hcx] at hin
      simp only [Finset.mem_insert, Finset.mem_singleton] at hin
      rcases hin with h | h
      · exact h
      · -- f (f x) = f x: then cls (f x) = {f x}, contradicting x ∈ cls (f x)
        have := h1' h
        rw [hcy, hcx] at this
        have hxmem : x ∈ ({f x} : Finset X) := by rw [← this]; simp
        simp at hxmem; exact absurd hxmem.symm hne
  refine ⟨f, invol, fun x => ?_⟩
  obtain ⟨-, h2, h1⟩ := hfx x
  by_cases hne : f x = x
  · show ({x, f x} : Finset X) = cls x
    rw [hne, Finset.insert_eq_of_mem (Finset.mem_singleton_self x)]; exact (h1 hne).symm
  · exact (h2 hne).symm

/-- Result 23.3.1. On a finite carrier with `N` elements, an involution with `k` fixed
points moves an even number of elements; with `p` exchanged pairs, `N = k + 2p`, the number
of orbits is `k + p = (N + k)/2`, `N` and `k` have the same parity, an involution on an odd
carrier fixes a point, and a fixed-point-free involution needs an even carrier. -/
theorem result_23_3_1 [Fintype X] [DecidableEq X] (f : X → X) (hf : Function.Involutive f) :
    let N := Fintype.card X
    let k := (Finset.univ.filter (fun x => f x = x)).card
    let p := (Finset.univ.filter (fun x => ¬ f x = x)).card / 2
    N = k + 2 * p ∧ k + p = (N + k) / 2 ∧ N % 2 = k % 2 ∧
    (N % 2 = 1 → 0 < k) ∧ (k = 0 → N % 2 = 0) := by
  intro N k p
  let σ : Equiv.Perm X := hf.toPerm
  have hσ : σ ^ (2 ^ 1) = 1 := by
    ext x; simp [σ, sq, Function.Involutive.coe_toPerm, hf x]
  have hmod := Equiv.Perm.card_compl_support_modEq (p := 2) (n := 1) hσ
  have hsupp : σ.support = Finset.univ.filter (fun x => f x ≠ x) := by
    ext x; simp [σ, Equiv.Perm.mem_support]
  have hcompl : σ.supportᶜ = Finset.univ.filter (fun x => f x = x) := by
    ext x; simp [σ, Equiv.Perm.mem_support]
  have hsplit : N = k + (Finset.univ.filter (fun x => ¬ f x = x)).card := by
    have := Finset.card_filter_add_card_filter_not (s := (Finset.univ : Finset X)) (fun x => f x = x)
    simp only [Finset.card_univ] at this
    omega
  rw [hcompl] at hmod
  have hk : k % 2 = N % 2 := hmod
  have heven : (Finset.univ.filter (fun x => ¬ f x = x)).card % 2 = 0 := by omega
  refine ⟨by omega, by omega, by omega, by omega, by omega⟩

/-- Result 23.3.2. On a labeled carrier of size `2m`, the number of pair partitions
(fixed-point-free involutions: permutations whose cycle type is `m` two-cycles)
is `(2m)! / (2^m m!)`. -/
theorem result_23_3_2 (m : ℕ) :
    (Finset.univ.filter (fun g : Equiv.Perm (Fin (2 * m)) =>
      g.cycleType = Multiset.replicate m 2)).card = (2 * m).factorial / (2 ^ m * m.factorial) := by
  rw [Equiv.Perm.card_of_cycleType]
  simp only [Fintype.card_fin, Multiset.sum_replicate, smul_eq_mul, Multiset.prod_replicate]
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · simp
  · rw [if_pos ⟨by rw [mul_comm], fun a ha => by rw [Multiset.eq_of_mem_replicate ha]⟩]
    rw [Multiset.toFinset_replicate, if_neg hm.ne', Finset.prod_singleton,
      Multiset.count_replicate_self, mul_comm m 2, Nat.sub_self, Nat.factorial_zero, one_mul]

end AMTO
