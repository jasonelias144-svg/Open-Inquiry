/-
A Mathematical Theory of Opposites, Lean companion. Chapter 25 (first part): group actions,
orbits, stabilizers, orbit-stabilizer.
-/
import Mathlib

namespace AMTO

variable {G X : Type*} [Group G] [MulAction G X]

/-- Result 25.3.2. Each group element acts by a permutation: acting by `g⁻¹` undoes `g`. -/
theorem result_25_3_2 (g : G) :
    (∀ x : X, g⁻¹ • g • x = x) ∧ (∀ x : X, g • g⁻¹ • x = x) ∧
    Function.Bijective (fun x : X => g • x) :=
  ⟨fun x => inv_smul_smul g x, fun x => smul_inv_smul g x, (MulAction.toPerm g : Equiv.Perm X).bijective⟩

/-- Result 25.5.2. Orbits partition `X`: two orbits that meet are equal, and every state
lies in its own orbit. -/
theorem result_25_5_2 (x y : X) :
    x ∈ MulAction.orbit G x ∧
    ((MulAction.orbit G x ∩ MulAction.orbit G y).Nonempty → MulAction.orbit G x = MulAction.orbit G y) := by
  refine ⟨MulAction.mem_orbit_self x, ?_⟩
  rintro ⟨z, hzx, hzy⟩
  rw [← MulAction.orbit_eq_iff.2 hzx, ← MulAction.orbit_eq_iff.2 hzy]

/-- Result 25.5.4. The stabilizer of `x` is a subgroup, and `x ∈ Fix(g) ↔ g ∈ G_x`. -/
theorem result_25_5_4 (x : X) (g : G) :
    (1 : G) ∈ MulAction.stabilizer G x ∧
    (∀ a b, a ∈ MulAction.stabilizer G x → b ∈ MulAction.stabilizer G x →
      a * b ∈ MulAction.stabilizer G x) ∧
    (∀ a, a ∈ MulAction.stabilizer G x → a⁻¹ ∈ MulAction.stabilizer G x) ∧
    (g • x = x ↔ g ∈ MulAction.stabilizer G x) :=
  ⟨Subgroup.one_mem _, fun _ _ => Subgroup.mul_mem _, fun _ => Subgroup.inv_mem _,
    MulAction.mem_stabilizer_iff.symm⟩

/-- Result 25.6.1. For finite `G`: `|Orb(x)| · |G_x| = |G|`. -/
theorem result_25_6_1 [Fintype G] [DecidableEq X] (x : X)
    [Fintype (MulAction.orbit G x)] [Fintype (MulAction.stabilizer G x)] :
    Fintype.card (MulAction.orbit G x) * Fintype.card (MulAction.stabilizer G x) = Fintype.card G :=
  MulAction.card_orbit_mul_card_stabilizer_eq_card_group G x

/-- The period argument under Result 25.6.1: if `T^6 x = x` and `d` is the least positive
`d` with `T^d x = x`, then `d ∣ 6`. -/
theorem result_25_6_1_period {Y : Type*} (T : Y → Y) (x : Y) (d : ℕ) (hd : 0 < d)
    (hTd : T^[d] x = x) (hmin : ∀ e, 0 < e → e < d → T^[e] x ≠ x) (h6 : T^[6] x = x) :
    d ∣ 6 := by
  have hmul : ∀ q, T^[d * q] x = x := by
    intro q; induction q with
    | zero => rfl
    | succ q ih => rw [Nat.mul_succ, Function.iterate_add_apply, hTd, ih]
  have hr : T^[6 % d] x = x := by
    have e : T^[6] x = T^[6 % d] (T^[d * (6 / d)] x) := by
      rw [← Function.iterate_add_apply, Nat.mod_add_div]
    rw [hmul, h6] at e
    exact e.symm
  by_contra hnd
  have hpos : 0 < 6 % d := Nat.pos_of_ne_zero (fun h => hnd (Nat.dvd_of_mod_eq_zero h))
  exact hmin _ hpos (Nat.mod_lt _ hd) hr

end AMTO
