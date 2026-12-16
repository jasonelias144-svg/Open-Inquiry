/-
A Mathematical Theory of Opposites, Lean companion. Chapters 68 to 70: no signalling,
uniform circuit families, reversible evaluation, and the accumulation of gate errors.
-/
import Mathlib

namespace AMTO

open Matrix
open scoped Kronecker

/-- Result 68.9.1. A local operation on `A` with Kraus operators `K_k`
(`Σ K_k† K_k = I_A`), with no selected outcome, leaves every expectation of an effect `F_B` on
`B` unchanged: `tr[ρ' (I ⊗ F_B)] = tr[ρ (I ⊗ F_B)]`. -/
theorem result_68_9_1 {a b ι : Type*} [Fintype a] [Fintype b] [DecidableEq a] [DecidableEq b]
    [Fintype ι] (ρ : Matrix (a × b) (a × b) ℂ) (K : ι → Matrix a a ℂ)
    (hK : ∑ k, (K k)ᴴ * K k = 1) (F : Matrix b b ℂ) :
    trace ((∑ k, (K k ⊗ₖ (1 : Matrix b b ℂ)) * ρ * ((K k)ᴴ ⊗ₖ (1 : Matrix b b ℂ)))
        * ((1 : Matrix a a ℂ) ⊗ₖ F))
      = trace (ρ * ((1 : Matrix a a ℂ) ⊗ₖ F)) := by
  classical
  have hterm : ∀ k, trace ((K k ⊗ₖ (1 : Matrix b b ℂ)) * ρ * ((K k)ᴴ ⊗ₖ (1 : Matrix b b ℂ))
      * ((1 : Matrix a a ℂ) ⊗ₖ F)) = trace (ρ * (((K k)ᴴ * K k) ⊗ₖ F)) := by
    intro k
    rw [Matrix.mul_assoc, Matrix.mul_assoc, trace_mul_comm, Matrix.mul_assoc, Matrix.mul_assoc,
      ← Matrix.mul_assoc ((K k)ᴴ ⊗ₖ 1), ← mul_kronecker_mul, ← mul_kronecker_mul, Matrix.mul_one,
      Matrix.one_mul, Matrix.mul_one]
  have hsum : ∀ s : Finset ι, ∑ k ∈ s, ((K k)ᴴ * K k) ⊗ₖ F = (∑ k ∈ s, (K k)ᴴ * K k) ⊗ₖ F := by
    intro s
    induction s using Finset.induction_on with
    | empty => simp
    | insert x s hx ih => rw [Finset.sum_insert hx, Finset.sum_insert hx, ih, add_kronecker]
  rw [Finset.sum_mul, trace_sum]
  simp_rw [hterm]
  rw [← trace_sum, ← Finset.mul_sum, hsum, hK]

open Classical in
/-- Result 69.10.2. Uniformity prevents a hidden source of answers. For any subset `A`, the
circuits `C_n` that ignore their inputs and output `[n ∈ A]` exist individually; if a
terminating generator produced them (so that `n ↦ C_n` were computable), `A` would be
decidable. Undecidable subsets exist (the halting problem), so existence of all circuits does
not supply an algorithm. -/
theorem result_69_10_2 :
    (∀ A : Set ℕ, ∀ C : ℕ → (List Bool → Bool), (∀ n x, C n x = decide (n ∈ A)) →
      Computable (fun n => C n []) → ComputablePred (· ∈ A)) ∧
    ∃ (p : Nat.Partrec.Code → Prop), ¬ ComputablePred p := by
  refine ⟨fun A C hC hcomp => ?_, ⟨_, ComputablePred.halting_problem 0⟩⟩
  refine ⟨inferInstance, ?_⟩
  have : (fun n => C n []) = fun n => decide (n ∈ A) := funext fun n => hC n []
  rw [this] at hcomp
  convert hcomp

/-- Result 70.5.1. The reversible evaluation `U_f |x⟩|y⟩ = |x⟩|y + f(x)⟩`, extended linearly
(on amplitudes, `(U_f ψ)(x, y) = ψ(x, y - f(x))`), maps `Σ αₓ |x⟩|0⟩` to `Σ αₓ |x⟩|f(x)⟩`; it is
inverted by `y ↦ y - f(x)`. -/
def Uf {X Y : Type*} [AddGroup Y] (f : X → Y) (ψ : X × Y → ℂ) : X × Y → ℂ :=
  fun p => ψ (p.1, p.2 - f p.1)

theorem result_70_5_1_superposition {X Y : Type*} [AddGroup Y] [DecidableEq Y] (f : X → Y)
    (α : X → ℂ) :
    Uf f (fun p => if p.2 = 0 then α p.1 else 0) = fun p => if p.2 = f p.1 then α p.1 else 0 := by
  funext p
  simp [Uf, sub_eq_zero]

theorem result_70_5_1_reversible {X Y : Type*} [AddGroup Y] (f : X → Y) (ψ : X × Y → ℂ) :
    Uf (fun x => -f x) (Uf f ψ) = ψ ∧ Uf f (Uf (fun x => -f x) ψ) = ψ := by
  constructor <;> funext p <;> simp [Uf]

/-- Result 70.5.1. For an `L`-gate schedule `U = U_L ⋯ U_1` in a group, the inverse applies the
inverses in reversed order; and two involutions can compose to a map that is not an involution
(two transpositions of three items compose to a three-cycle). -/
theorem result_70_5_1_inverse {G : Type*} [Group G] (l : List G) :
    l.prod⁻¹ = (l.map fun x => x⁻¹).reverse.prod :=
  List.prod_inv_reverse l

theorem result_70_5_1_involutions :
    let s : Equiv.Perm (Fin 3) := Equiv.swap 0 1
    let t : Equiv.Perm (Fin 3) := Equiv.swap 1 2
    s * s = 1 ∧ t * t = 1 ∧ (s * t) * (s * t) ≠ 1 := by
  decide

/-- Result 70.11.1. In a normed ring with `‖1‖ = 1`, if every ideal gate `U_j` and implemented gate
`V_j` has norm at most `1`, then `‖U_L ⋯ U_1 - V_L ⋯ V_1‖ ≤ Σ ‖U_j - V_j‖`. -/
theorem result_70_11_1 {R : Type*} [NormedRing R] [NormOneClass R] :
    ∀ l : List (R × R), (∀ p ∈ l, ‖p.1‖ ≤ 1 ∧ ‖p.2‖ ≤ 1) →
      ‖(l.map Prod.fst).prod - (l.map Prod.snd).prod‖ ≤ (l.map fun p => ‖p.1 - p.2‖).sum := by
  have hprod : ∀ l : List R, (∀ x ∈ l, ‖x‖ ≤ 1) → ‖l.prod‖ ≤ 1 := by
    intro l
    induction l with
    | nil => intro _; simp
    | cons x l ih =>
      intro h
      rw [List.prod_cons]
      calc ‖x * l.prod‖ ≤ ‖x‖ * ‖l.prod‖ := norm_mul_le _ _
        _ ≤ 1 * 1 := mul_le_mul (h x List.mem_cons_self)
            (ih fun y hy => h y (List.mem_cons_of_mem _ hy)) (norm_nonneg _) zero_le_one
        _ = 1 := one_mul 1
  intro l
  induction l with
  | nil => intro _; simp
  | cons p l ih =>
    intro h
    simp only [List.map_cons, List.prod_cons, List.sum_cons]
    have hp := h p List.mem_cons_self
    have hl : ∀ q ∈ l, ‖q.1‖ ≤ 1 ∧ ‖q.2‖ ≤ 1 := fun q hq => h q (List.mem_cons_of_mem _ hq)
    have hQ : ‖(l.map Prod.snd).prod‖ ≤ 1 :=
      hprod _ (fun y hy => by
        obtain ⟨q, hq, rfl⟩ := List.mem_map.1 hy; exact (hl q hq).2)
    have e : p.1 * (l.map Prod.fst).prod - p.2 * (l.map Prod.snd).prod
        = p.1 * ((l.map Prod.fst).prod - (l.map Prod.snd).prod)
          + (p.1 - p.2) * (l.map Prod.snd).prod := by noncomm_ring
    rw [e]
    calc _ ≤ ‖p.1 * ((l.map Prod.fst).prod - (l.map Prod.snd).prod)‖
            + ‖(p.1 - p.2) * (l.map Prod.snd).prod‖ := norm_add_le _ _
      _ ≤ ‖p.1‖ * ‖(l.map Prod.fst).prod - (l.map Prod.snd).prod‖
            + ‖p.1 - p.2‖ * ‖(l.map Prod.snd).prod‖ := add_le_add (norm_mul_le _ _) (norm_mul_le _ _)
      _ ≤ 1 * (l.map fun p => ‖p.1 - p.2‖).sum + ‖p.1 - p.2‖ * 1 := by
          apply add_le_add
          · exact mul_le_mul hp.1 (ih hl) (norm_nonneg _) zero_le_one
          · exact mul_le_mul_of_nonneg_left hQ (norm_nonneg _)
      _ = ‖p.1 - p.2‖ + (l.map fun p => ‖p.1 - p.2‖).sum := by ring

/-- Result 70.11.1. The same bound holds for the outputs on a normalized input. -/
theorem result_70_11_1_output {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    (U V : E →L[ℂ] E) (ψ : E) (hψ : ‖ψ‖ = 1) : ‖U ψ - V ψ‖ ≤ ‖U - V‖ := by
  have := (U - V).le_opNorm ψ
  rw [hψ, mul_one] at this
  simpa using this

/-- Result 70.11.1. For computational-basis readout of normalized amplitude vectors `a` and `b`,
the total variation distance `(1/2) Σ | |aₓ|² - |bₓ|² |` is at most the vector distance
`(Σ |aₓ - bₓ|²)^{1/2}`. -/
theorem result_70_11_1_readout {ι : Type*} [Fintype ι] (a b : ι → ℂ)
    (ha : ∑ x, ‖a x‖ ^ 2 = 1) (hb : ∑ x, ‖b x‖ ^ 2 = 1) :
    (1 / 2) * ∑ x, |‖a x‖ ^ 2 - ‖b x‖ ^ 2| ≤ Real.sqrt (∑ x, ‖a x - b x‖ ^ 2) := by
  have hpt : ∀ x, |‖a x‖ ^ 2 - ‖b x‖ ^ 2| ≤ ‖a x - b x‖ * (‖a x‖ + ‖b x‖) := by
    intro x
    rw [show ‖a x‖ ^ 2 - ‖b x‖ ^ 2 = (‖a x‖ - ‖b x‖) * (‖a x‖ + ‖b x‖) by ring, abs_mul,
      abs_of_nonneg (by positivity : 0 ≤ ‖a x‖ + ‖b x‖)]
    exact mul_le_mul_of_nonneg_right (abs_norm_sub_norm_le _ _) (by positivity)
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun x => ‖a x - b x‖)
    (fun x => ‖a x‖ + ‖b x‖)
  have h2 : ∑ x, (‖a x‖ + ‖b x‖) ^ 2 ≤ 4 := by
    have : ∀ x, (‖a x‖ + ‖b x‖) ^ 2 ≤ 2 * (‖a x‖ ^ 2 + ‖b x‖ ^ 2) := fun x => by
      nlinarith [sq_nonneg (‖a x‖ - ‖b x‖)]
    calc ∑ x, (‖a x‖ + ‖b x‖) ^ 2 ≤ ∑ x, 2 * (‖a x‖ ^ 2 + ‖b x‖ ^ 2) :=
          Finset.sum_le_sum fun x _ => this x
      _ = 4 := by rw [← Finset.mul_sum, Finset.sum_add_distrib, ha, hb]; norm_num
  set S := ∑ x, ‖a x - b x‖ * (‖a x‖ + ‖b x‖) with hS
  set D := ∑ x, ‖a x - b x‖ ^ 2 with hD
  have hD0 : 0 ≤ D := Finset.sum_nonneg fun x _ => sq_nonneg _
  have hS0 : 0 ≤ S := Finset.sum_nonneg fun x _ => by positivity
  have hS2 : S ^ 2 ≤ 4 * D := by
    calc S ^ 2 ≤ D * ∑ x, (‖a x‖ + ‖b x‖) ^ 2 := hcs
      _ ≤ D * 4 := mul_le_mul_of_nonneg_left h2 hD0
      _ = 4 * D := by ring
  have hSle : S ≤ 2 * Real.sqrt D := by
    have : S ≤ Real.sqrt (4 * D) := Real.le_sqrt_of_sq_le hS2
    rwa [Real.sqrt_mul (by norm_num), show Real.sqrt 4 = 2 by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num]; exact Real.sqrt_sq (by norm_num)] at this
  have hsum : ∑ x, |‖a x‖ ^ 2 - ‖b x‖ ^ 2| ≤ S := Finset.sum_le_sum fun x _ => hpt x
  linarith

end AMTO
