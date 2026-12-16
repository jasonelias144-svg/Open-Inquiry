/-
A Mathematical Theory of Opposites, Lean companion. Chapters 75 to 77: the Coulomb kernel
and its zeros, momentum and angular momentum balance, couples, and the Lagrangian identities.
-/
import Mathlib

namespace AMTO

open Real

section Coulomb

local notation "V3" => EuclideanSpace ℝ (Fin 3)

/-- The Coulomb vector kernel `K(v) = v/|v|³`. -/
noncomputable def Kc (v : V3) : V3 := (‖v‖ ^ 3)⁻¹ • v

lemma norm_Kc (v : V3) (hv : v ≠ 0) : ‖Kc v‖ = (‖v‖ ^ 2)⁻¹ := by
  have hn : 0 < ‖v‖ := norm_pos_iff.2 hv
  rw [Kc, norm_smul, norm_inv, norm_pow, norm_norm]
  field_simp

/-- Result 75.5.1. The Coulomb kernel is injective on nonzero vectors. -/
theorem Kc_injective {u v : V3} (hu : u ≠ 0) (hv : v ≠ 0) (h : Kc u = Kc v) : u = v := by
  have hnu : 0 < ‖u‖ := norm_pos_iff.2 hu
  have hnv : 0 < ‖v‖ := norm_pos_iff.2 hv
  have hn : ‖u‖ = ‖v‖ := by
    have := congrArg norm h
    rw [norm_Kc u hu, norm_Kc v hv] at this
    have h2 : ‖u‖ ^ 2 = ‖v‖ ^ 2 := by
      have := congrArg (·⁻¹) this; simpa using this
    exact (pow_left_inj₀ (norm_nonneg u) (norm_nonneg v) two_ne_zero).1 h2
  have := congrArg (fun w => (‖v‖ ^ 3) • w) h
  simp only [Kc, smul_smul, hn] at this
  rwa [mul_inv_cancel₀ (by positivity), one_smul, one_smul] at this

lemma Kc_neg (v : V3) : Kc (-v) = -Kc v := by simp [Kc, norm_neg, smul_neg]

/-- Result 75.5.1. The opposite pair (`+q` at `a e`, `-q` at `-a e`, `a e ≠ 0`) has no zero of
its field at any point outside its sources. -/
theorem opposite_no_zero (e r : V3) (ha : e ≠ 0) (h1 : r - e ≠ 0) (h2 : r + e ≠ 0) :
    Kc (r - e) - Kc (r + e) ≠ 0 := by
  intro h
  have := Kc_injective h1 h2 (sub_eq_zero.1 h)
  have : (2 : ℝ) • e = 0 := by
    have h' : r + e - (r - e) = 0 := by rw [← this]; simp
    rw [two_smul]; rw [← h']; abel
  exact ha (by simpa using this)

/-- Result 75.5.1. The like pair's field vanishes outside its sources exactly at the midpoint. -/
theorem like_zero_iff (e r : V3) (h1 : r - e ≠ 0) (h2 : r + e ≠ 0) :
    Kc (r - e) + Kc (r + e) = 0 ↔ r = 0 := by
  constructor
  · intro h
    have h' : Kc (r - e) = Kc (-(r + e)) := by
      rw [Kc_neg]; exact eq_neg_of_add_eq_zero_left h
    have := Kc_injective h1 (neg_ne_zero.2 h2) h'
    have h3 : (2 : ℝ) • r = 0 := by
      rw [two_smul]
      have : r - e - -(r + e) = 0 := by rw [this]; simp
      rw [← this]; abel
    simpa using h3
  · rintro rfl
    rw [zero_sub, zero_add, Kc_neg, neg_add_cancel]

/-- Result 75.5.1. On the perpendicular axis the like pair's field is
`2 y / (a² + y²)^{3/2}` along `e_y` (per unit `k_e q`). -/
theorem like_axis (a y : ℝ) :
    let ex : V3 := EuclideanSpace.single 0 1
    let ey : V3 := EuclideanSpace.single 1 1
    Kc (y • ey - a • ex) + Kc (y • ey + a • ex) = (2 * y / (a ^ 2 + y ^ 2) ^ ((3 : ℝ) / 2)) • ey := by
  intro ex ey
  have hn : ∀ s : ℝ, ‖y • ey + s • ex‖ = Real.sqrt (a ^ 2 + y ^ 2) ∨ s ^ 2 ≠ a ^ 2 := by
    intro s
    by_cases hs : s ^ 2 = a ^ 2
    · left
      rw [EuclideanSpace.norm_eq, Fin.sum_univ_three]
      simp [ex, ey, Pi.single_apply, hs]
      try ring_nf
    · right; exact hs
  have hm : ‖y • ey - a • ex‖ = Real.sqrt (a ^ 2 + y ^ 2) := by
    rw [sub_eq_add_neg, ← neg_smul]
    rcases hn (-a) with h | h
    · exact h
    · exact absurd (by ring) h
  have hp : ‖y • ey + a • ex‖ = Real.sqrt (a ^ 2 + y ^ 2) := by
    rcases hn a with h | h
    · exact h
    · exact absurd rfl h
  have hpow : Real.sqrt (a ^ 2 + y ^ 2) ^ 3 = (a ^ 2 + y ^ 2) ^ ((3 : ℝ) / 2) := by
    rw [Real.sqrt_eq_rpow, ← Real.rpow_natCast, ← Real.rpow_mul (by positivity)]
    norm_num
  simp only [Kc, hm, hp, hpow, smul_sub, smul_add]
  rw [show ((a ^ 2 + y ^ 2) ^ ((3 : ℝ) / 2))⁻¹ • y • ey - ((a ^ 2 + y ^ 2) ^ ((3 : ℝ) / 2))⁻¹ • a • ex
      + (((a ^ 2 + y ^ 2) ^ ((3 : ℝ) / 2))⁻¹ • y • ey + ((a ^ 2 + y ^ 2) ^ ((3 : ℝ) / 2))⁻¹ • a • ex)
      = (2 * ((a ^ 2 + y ^ 2) ^ ((3 : ℝ) / 2))⁻¹ * y) • ey by module]
  congr 1
  ring

/-- Result 75.5.1. For `y > 0` that axial field points farther in the positive `y` direction
(outward), so a positive probe slightly displaced along the axis is pushed away. -/
theorem like_axis_outward (a y : ℝ) (hy : 0 < y) : 0 < 2 * y / (a ^ 2 + y ^ 2) ^ ((3 : ℝ) / 2) := by
  have : 0 < a ^ 2 + y ^ 2 := by positivity
  positivity

end Coulomb

section Balance

variable {ι : Type*} [Fintype ι]

/-- Result 76.2.2. If the pair forces obey `F_{i←j} = -F_{j←i}`, the internal forces cancel in
the total: `Σ_i Σ_j F_{i←j} = 0`; hence `dP/dt = F_ext`, and `P` is constant on any interval
where the external resultant vanishes. -/
theorem result_76_2_2_cancel {E : Type*} [AddCommGroup E] [Module ℝ E] (F : ι → ι → E)
    (hF : ∀ i j, F i j = -F j i) : ∑ i, ∑ j, F i j = 0 := by
  set S := ∑ i, ∑ j, F i j with hS
  have h : S = -S := by
    calc S = ∑ j, ∑ i, F i j := Finset.sum_comm
      _ = ∑ j, ∑ i, -F j i :=
          Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => hF i j
      _ = -S := by simp only [Finset.sum_neg_distrib, hS]
  have h2 : (2 : ℝ) • S = 0 := by
    rw [two_smul]; nth_rewrite 2 [h]; exact add_neg_cancel S
  exact (smul_eq_zero.1 h2).resolve_left two_ne_zero

theorem result_76_2_2_constant {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (P Fext : ℝ → E) (hP : ∀ t, HasDerivAt P (Fext t) t) (h0 : ∀ t, Fext t = 0) (s t : ℝ) :
    P s = P t := by
  have := is_const_of_deriv_eq_zero (f := P) (fun t => (hP t).differentiableAt)
    (fun t => by rw [(hP t).deriv, h0])
  exact this s t

open Matrix in
/-- Result 76.5.2. For central pair forces (`F_{i←j} ∥ r_i - r_j`) that are equal and opposite,
the internal moments cancel: `Σ_i Σ_j r_i × F_{i←j} = 0`. -/
theorem result_76_5_2 (r : ι → Fin 3 → ℝ) (lam : ι → ι → ℝ) (hlam : ∀ i j, lam i j = lam j i) :
    ∑ i, ∑ j, crossProduct (r i) (lam i j • (r i - r j)) = 0 := by
  have : ∀ i j, crossProduct (r i) (lam i j • (r i - r j)) = -(lam i j • crossProduct (r i) (r j)) := by
    intro i j
    rw [map_smul, map_sub, cross_self, zero_sub, smul_neg]
  simp only [this]
  have hanti : ∀ i j, -(lam i j • crossProduct (r i) (r j)) = -(-(lam j i • crossProduct (r j) (r i))) := by
    intro i j
    rw [neg_neg, hlam, ← cross_anticomm, smul_neg, neg_neg]
  exact result_76_2_2_cancel _ hanti

open Matrix in
/-- Result 76.6.1. Shifting the origin by `b` changes the moment by `-b × F_net`; a couple
(forces `F` at `p` and `-F` at `q`) has zero resultant and the origin-independent moment
`(p - q) × F`, which vanishes when the two forces share a line of action. -/
theorem result_76_6_1 (b p q F : Fin 3 → ℝ) :
    (crossProduct (p - b) F + crossProduct (q - b) (-F)
        = crossProduct p F + crossProduct q (-F) - crossProduct b (F + -F)) ∧
    F + -F = 0 ∧
    crossProduct (p - b) F + crossProduct (q - b) (-F) = crossProduct (p - q) F ∧
    (∀ c : ℝ, p - q = c • F → crossProduct (p - q) F = 0) := by
  refine ⟨?_, by simp, ?_, ?_⟩
  · simp only [map_sub, LinearMap.sub_apply, map_neg, map_add]; abel
  · simp only [map_sub, LinearMap.sub_apply, map_neg]; abel
  · intro c h
    rw [h, LinearMap.map_smul_of_tower, LinearMap.smul_apply, cross_self, smul_zero]

end Balance

section Lagrange

/-- Result 77.3.1. For `L = (1/2) m v² - U(q)` the Euler–Lagrange equation `d/dt (∂L/∂v) = ∂L/∂q`
is `m q̈ = -U'(q)`: with `∂L/∂v = m v` and `∂L/∂q = -U'(q)`. -/
theorem result_77_3_1 (m : ℝ) (U U' : ℝ → ℝ) (hU : ∀ x, HasDerivAt U (U' x) x) (q v : ℝ) :
    HasDerivAt (fun w => (1 / 2) * m * w ^ 2 - U q) (m * v) v ∧
    HasDerivAt (fun x => (1 / 2) * m * v ^ 2 - U x) (-U' q) q := by
  constructor
  · have := ((hasDerivAt_pow 2 v).const_mul ((1 / 2) * m)).sub_const (U q)
    convert this using 1; push_cast; ring
  · have := (hU q).const_sub ((1 / 2) * m * v ^ 2)
    simpa using this

/-- Result 77.7.3. Along an Euler–Lagrange solution (`ṗ = ∂L/∂q` with `p = ∂L/∂v`), the energy
function `E_L = v p - L` satisfies `dE_L/dt = -∂L/∂t`; so an autonomous Lagrangian conserves it.
The chain rule for `t ↦ L(q t, v t, t)` is the hypothesis `hL`. -/
theorem result_77_7_3 (q v a p Lq Lv Lt : ℝ → ℝ) (Lpath : ℝ → ℝ) (t : ℝ)
    (hq : HasDerivAt q (v t) t) (hv : HasDerivAt v (a t) t) (hp : p = Lv)
    (hEL : HasDerivAt p (Lq t) t)
    (hL : HasDerivAt Lpath (Lq t * v t + Lv t * a t + Lt t) t) :
    HasDerivAt (fun s => v s * p s - Lpath s) (-Lt t) t := by
  have := (hv.mul hEL).sub hL
  convert this using 1
  rw [hp]; ring

/-- Result 77.7.3. For the oscillator and the fixed-pivot pendulum (`L = (1/2) m v² - U(q)`),
`E_L = v (m v) - L = (1/2) m v² + U(q) = K + U`. -/
theorem result_77_7_3_energy (m v Uq : ℝ) :
    v * (m * v) - ((1 / 2) * m * v ^ 2 - Uq) = (1 / 2) * m * v ^ 2 + Uq := by ring

/-- Result 77.8.1. Adding a total derivative `df/dt` to the Lagrangian changes the action by
`f(q_B, t₁) - f(q_A, t₀)`, the same for every path with the given endpoints; so stationarity and
the equations of motion are unchanged. Adding a constant `C` to `U` lowers `S` by
`C (t₁ - t₀)`. -/
theorem result_77_8_1 (L g : ℝ → ℝ) (t₀ t₁ : ℝ) (hL : IntervalIntegrable L MeasureTheory.volume t₀ t₁)
    (g' : ℝ → ℝ) (hg : ∀ t ∈ Set.uIcc t₀ t₁, HasDerivAt g (g' t) t)
    (hg' : IntervalIntegrable g' MeasureTheory.volume t₀ t₁) :
    ∫ t in t₀..t₁, (L t + g' t) = (∫ t in t₀..t₁, L t) + (g t₁ - g t₀) := by
  rw [intervalIntegral.integral_add hL hg', intervalIntegral.integral_eq_sub_of_hasDerivAt hg hg']

theorem result_77_8_1_constant (L : ℝ → ℝ) (C t₀ t₁ : ℝ)
    (hL : IntervalIntegrable L MeasureTheory.volume t₀ t₁) :
    ∫ t in t₀..t₁, (L t - C) = (∫ t in t₀..t₁, L t) - C * (t₁ - t₀) := by
  rw [intervalIntegral.integral_sub hL intervalIntegrable_const, intervalIntegral.integral_const,
    smul_eq_mul]
  ring

end Lagrange

end AMTO
