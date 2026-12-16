/-
A Mathematical Theory of Opposites, Lean companion. Chapters 53 and 54: two periodic
components, and the locking of two coupled phases.
-/
import Mathlib
import AMTO.PhaseLine

namespace AMTO

open Real Filter Topology Set

/-- Result 53.12.1. For the uncoupled torus model `θ₁' = ω₁`, `θ₂' = ω₂` with `ω₁, ω₂ > 0`,
a full-state period `T > 0` (both `ω₁T` and `ω₂T` positive integer multiples of `2π`) exists
exactly when the frequency ratio is rational. -/
theorem result_53_12_1 {ω₁ ω₂ : ℝ} (h1 : 0 < ω₁) (h2 : 0 < ω₂) :
    (∃ T > 0, ∃ m n : ℕ, 0 < m ∧ 0 < n ∧ ω₁ * T = 2 * π * m ∧ ω₂ * T = 2 * π * n) ↔
    ∃ q : ℚ, ω₁ / ω₂ = q := by
  constructor
  · rintro ⟨T, hT, m, n, -, hn, hm1, hn2⟩
    refine ⟨(m : ℚ) / n, ?_⟩
    push_cast
    have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
    rw [div_eq_div_iff h2.ne' hn']
    have : ω₁ * T * n = ω₂ * T * m := by rw [hm1, hn2]; ring
    have hT' : T ≠ 0 := hT.ne'
    field_simp
    nlinarith [this]
  · rintro ⟨q, hq⟩
    have hqpos : (0 : ℝ) < q := hq ▸ div_pos h1 h2
    have hqpos' : 0 < q := by exact_mod_cast hqpos
    have hnum : 0 < q.num := Rat.num_pos.2 hqpos'
    refine ⟨2 * π * q.den / ω₂, by positivity, q.num.toNat, q.den,
      by omega, q.den_pos, ?_, ?_⟩
    · have hcast : ((q.num.toNat : ℕ) : ℝ) = (q.num : ℝ) := by
        exact_mod_cast Int.toNat_of_nonneg hnum.le
      rw [hcast]
      have hq' : (q : ℝ) = q.num / q.den := by exact_mod_cast (Rat.num_div_den q).symm
      have hden : (q.den : ℝ) ≠ 0 := by exact_mod_cast q.den_pos.ne'
      have : ω₁ = q * ω₂ := by rw [← hq]; field_simp
      rw [this, hq']
      field_simp
    · field_simp

/-- The relative phase of Section 54.2 obeys `Δ' = δ - 2K sin Δ`. -/
noncomputable def adler (δ K y : ℝ) : ℝ := δ - 2 * K * sin y

lemma adler_lip {δ K e : ℝ} (hK : 0 ≤ K) (he : adler δ K e = 0) :
    ∀ y, |adler δ K y| ≤ 2 * K * |y - e| := by
  intro y
  have h : adler δ K y = 2 * K * (sin e - sin y) := by
    have := he; simp only [adler] at this ⊢; linarith
  rw [h, abs_mul, abs_of_nonneg (by positivity : (0:ℝ) ≤ 2 * K)]
  exact mul_le_mul_of_nonneg_left ((abs_sin_sub_sin_le e y).trans (abs_sub_comm e y).le)
    (by positivity)

lemma adler_periodic (δ K y : ℝ) (m : ℤ) : adler δ K (y - m * (2 * π)) = adler δ K y := by
  simp only [adler, sin_sub_int_mul_two_pi]

/-- Result 54.4.1, the fixed phases. With `0 < K` and `|δ| < 2K`, the fixed relative phases
are exactly `Δ_s + 2πm` and `Δ_u + 2πm`, where `Δ_s = arcsin(δ/(2K))` lies in `(-π/2, π/2)`
and `Δ_u = π - Δ_s`; the two are distinct modulo `2π`. -/
theorem result_54_4_1_fixed {δ K : ℝ} (hK : 0 < K) (hδ : |δ| < 2 * K) :
    (-(π / 2) < arcsin (δ / (2 * K)) ∧ arcsin (δ / (2 * K)) < π / 2) ∧
    (∀ y, adler δ K y = 0 ↔ ∃ m : ℤ, y = arcsin (δ / (2 * K)) + 2 * π * m ∨
        y = (π - arcsin (δ / (2 * K))) + 2 * π * m) ∧
    (∀ m : ℤ, arcsin (δ / (2 * K)) ≠ (π - arcsin (δ / (2 * K))) + 2 * π * m) := by
  have h2K : 0 < 2 * K := by linarith
  have hz : |δ / (2 * K)| < 1 := by
    rw [abs_div, abs_of_pos h2K, div_lt_one h2K]; exact hδ
  have hz1 : -1 < δ / (2 * K) := (abs_lt.1 hz).1
  have hz2 : δ / (2 * K) < 1 := (abs_lt.1 hz).2
  set s := arcsin (δ / (2 * K)) with hs
  have hs1 : -(π / 2) < s := neg_pi_div_two_lt_arcsin.2 hz1
  have hs2 : s < π / 2 := arcsin_lt_pi_div_two.2 hz2
  refine ⟨⟨hs1, hs2⟩, ?_, ?_⟩
  · intro y
    have hsin : sin s = δ / (2 * K) := sin_arcsin hz1.le hz2.le
    have e1 : adler δ K y = 0 ↔ sin s = sin y := by
      simp only [adler, hsin]
      constructor
      · intro h; field_simp; linarith
      · intro h; field_simp at h; linarith
    rw [e1, sin_eq_sin_iff]
    constructor
    · rintro ⟨k, hk | hk⟩
      · exact ⟨k, Or.inl (by rw [hk]; ring)⟩
      · exact ⟨k, Or.inr (by rw [hk]; ring)⟩
    · rintro ⟨k, hk | hk⟩
      · exact ⟨k, Or.inl (by rw [hk]; ring)⟩
      · exact ⟨k, Or.inr (by rw [hk]; ring)⟩
  · intro m hm
    have hpi := pi_pos
    have h1 : (m : ℝ) < 0 := by nlinarith
    have h2 : (-1 : ℝ) < m := by nlinarith
    have h1' : m < 0 := by exact_mod_cast h1
    have h2' : -1 < m := by exact_mod_cast h2
    omega

/-- Result 54.4.1, the local rates. The slope `-2K cos Δ` of the right side is negative at
`Δ_s` and positive at `Δ_u`, and the local relaxation rate is
`κ = 2K cos Δ_s = √(4K² - δ²) > 0`. -/
theorem result_54_4_1_rates {δ K : ℝ} (hK : 0 < K) (hδ : |δ| < 2 * K) :
    (∀ y, HasDerivAt (adler δ K) (-2 * K * cos y) y) ∧
    -2 * K * cos (arcsin (δ / (2 * K))) < 0 ∧
    0 < -2 * K * cos (π - arcsin (δ / (2 * K))) ∧
    2 * K * cos (arcsin (δ / (2 * K))) = √(4 * K ^ 2 - δ ^ 2) ∧
    0 < √(4 * K ^ 2 - δ ^ 2) := by
  have h2K : 0 < 2 * K := by linarith
  have hz : |δ / (2 * K)| < 1 := by
    rw [abs_div, abs_of_pos h2K, div_lt_one h2K]; exact hδ
  have hz1 : -1 < δ / (2 * K) := (abs_lt.1 hz).1
  have hz2 : δ / (2 * K) < 1 := (abs_lt.1 hz).2
  have hcos : 0 < cos (arcsin (δ / (2 * K))) :=
    cos_pos_of_mem_Ioo ⟨neg_pi_div_two_lt_arcsin.2 hz1, arcsin_lt_pi_div_two.2 hz2⟩
  have hδ2 : δ ^ 2 < 4 * K ^ 2 := by
    have := sq_lt_sq' (abs_lt.1 hδ).1 (abs_lt.1 hδ).2; nlinarith
  refine ⟨fun y => ?_, by nlinarith, by rw [cos_pi_sub]; nlinarith, ?_,
    Real.sqrt_pos.2 (by linarith)⟩
  · have := ((hasDerivAt_sin y).const_mul (2 * K)).const_sub δ
    show HasDerivAt (fun y => δ - 2 * K * sin y) _ y
    convert this using 1; ring
  · rw [cos_arcsin]
    have h1 : 0 ≤ 1 - (δ / (2 * K)) ^ 2 := by
      have := sq_lt_one_iff_abs_lt_one (δ / (2 * K)) |>.2 hz; linarith
    rw [eq_comm, Real.sqrt_eq_iff_mul_self_eq (by linarith) (by positivity)]
    calc 4 * K ^ 2 - δ ^ 2 = 4 * K ^ 2 * (1 - (δ / (2 * K)) ^ 2) := by field_simp; ring
      _ = 4 * K ^ 2 * (√(1 - (δ / (2 * K)) ^ 2) * √(1 - (δ / (2 * K)) ^ 2)) := by
          rw [Real.mul_self_sqrt h1]
      _ = _ := by ring

/-- Result 54.4.1, the recovery time. As `|δ|` approaches `2K` from below, the local recovery
time `1/κ` grows without bound. -/
theorem result_54_4_1_time {K : ℝ} (hK : 0 < K) :
    Tendsto (fun δ => 1 / √(4 * K ^ 2 - δ ^ 2)) (𝓝[<] (2 * K)) atTop := by
  have h1 : Tendsto (fun δ => 4 * K ^ 2 - δ ^ 2) (𝓝[<] (2 * K)) (𝓝[>] 0) := by
    rw [tendsto_nhdsWithin_iff]
    constructor
    · have : Tendsto (fun δ : ℝ => 4 * K ^ 2 - δ ^ 2) (𝓝 (2 * K)) (𝓝 (4 * K ^ 2 - (2 * K) ^ 2)) :=
        ((continuous_const.sub (continuous_pow 2)).tendsto _)
      rw [show 4 * K ^ 2 - (2 * K) ^ 2 = 0 by ring] at this
      exact this.mono_left nhdsWithin_le_nhds
    · have : ∀ᶠ δ in 𝓝[<] (2 * K), 0 < δ := by
        have : Ioo 0 (2 * K) ∈ 𝓝[<] (2 * K) := Ioo_mem_nhdsLT (by linarith)
        filter_upwards [this] with δ hδ using hδ.1
      filter_upwards [this, self_mem_nhdsWithin] with δ hδ hδ'
      simp only [mem_Ioi]
      have : δ < 2 * K := hδ'
      nlinarith
  have h2 : Tendsto (fun δ => √(4 * K ^ 2 - δ ^ 2)) (𝓝[<] (2 * K)) (𝓝[>] 0) := by
    rw [tendsto_nhdsWithin_iff]
    constructor
    · have := (h1.mono_right nhdsWithin_le_nhds).sqrt
      simpa using this
    · filter_upwards [h1.eventually self_mem_nhdsWithin] with δ hδ
      exact Real.sqrt_pos.2 hδ
  refine (tendsto_inv_nhdsGT_zero.comp h2).congr (fun δ => ?_)
  simp [one_div]

/-- Result 54.4.1, the global claim. With `0 < K` and `|δ| < 2K`, every solution of
`Δ' = δ - 2K sin Δ` whose initial phase is not `Δ_u` modulo `2π` converges to `Δ_s` modulo
`2π`. -/
theorem result_54_4_1_global {δ K : ℝ} (hK : 0 < K) (hδ : |δ| < 2 * K) {x : ℝ → ℝ}
    (hx : ∀ t, HasDerivAt x (adler δ K (x t)) t)
    (hu : ∀ m : ℤ, x 0 ≠ (π - arcsin (δ / (2 * K))) + 2 * π * m) :
    ∃ m : ℤ, Tendsto x atTop (𝓝 (arcsin (δ / (2 * K)) + 2 * π * m)) := by
  obtain ⟨⟨hs1, hs2⟩, hroots, -⟩ := result_54_4_1_fixed hK hδ
  set s := arcsin (δ / (2 * K)) with hs
  set u := π - s with hudef
  have hpi := pi_pos
  have h2K : 0 < 2 * K := by linarith
  have hz : |δ / (2 * K)| < 1 := by
    rw [abs_div, abs_of_pos h2K, div_lt_one h2K]; exact hδ
  have hsin : sin s = δ / (2 * K) := sin_arcsin (abs_lt.1 hz).1.le (abs_lt.1 hz).2.le
  -- signs of the right side between the fixed phases
  have hpos : ∀ y, u - 2 * π < y → y < s → 0 < adler δ K y := by
    intro y h1 h2
    have hlt : sin y < sin s := by
      have := sin_sub_sin y s
      have ha : sin ((y - s) / 2) < 0 :=
        sin_neg_of_neg_of_neg_pi_lt (by linarith) (by rw [hudef] at h1; linarith)
      have hb : 0 < cos ((y + s) / 2) :=
        cos_pos_of_mem_Ioo ⟨by rw [hudef] at h1; linarith, by linarith⟩
      nlinarith
    simp only [adler]
    rw [hsin] at hlt
    have : 2 * K * sin y < δ := by
      have := (lt_div_iff₀ h2K).1 hlt; linarith
    linarith
  have hneg : ∀ y, s < y → y < u → adler δ K y < 0 := by
    intro y h1 h2
    have hlt : sin s < sin y := by
      have := sin_sub_sin y s
      have ha : 0 < sin ((y - s) / 2) :=
        sin_pos_of_pos_of_lt_pi (by linarith) (by rw [hudef] at h2; linarith)
      have hb : 0 < cos ((y + s) / 2) :=
        cos_pos_of_mem_Ioo ⟨by linarith, by rw [hudef] at h2; linarith⟩
      nlinarith
    simp only [adler]
    rw [hsin] at hlt
    have : δ < 2 * K * sin y := by
      have := (div_lt_iff₀ h2K).1 hlt; linarith
    linarith
  have hroot_s : adler δ K s = 0 := (hroots s).2 ⟨0, Or.inl (by simp)⟩
  have hroot_u : adler δ K u = 0 := (hroots u).2 ⟨0, Or.inr (by simp [hudef])⟩
  have hroot_u2 : adler δ K (u - 2 * π) = 0 := (hroots _).2 ⟨-1, Or.inr (by simp [hudef]; ring)⟩
  have hcont : Continuous (adler δ K) := by unfold adler; fun_prop
  -- shift the initial phase into (u - 2π, u)
  set r := (x 0 - u) / (2 * π) with hr
  set m := ⌈r⌉ with hm
  have hm1 : r ≤ m := Int.le_ceil r
  have hm2 : (m : ℝ) < r + 1 := Int.ceil_lt_add_one r
  have hne : (m : ℝ) ≠ r := by
    intro h
    apply hu m
    rw [hr] at h
    field_simp at h
    linarith
  have hm1' : r < m := lt_of_le_of_ne hm1 (Ne.symm hne)
  set y : ℝ → ℝ := fun t => x t - m * (2 * π) with hydef
  have hy : ∀ t, HasDerivAt y (adler δ K (y t)) t := by
    intro t
    have := (hx t).sub_const (m * (2 * π))
    simpa [hydef, adler_periodic] using this
  have hy0b : y 0 < u := by
    simp only [hydef]
    have : (x 0 - u) / (2 * π) < m := hm1'
    rw [div_lt_iff₀ (by positivity)] at this
    linarith
  have hy0a : u - 2 * π < y 0 := by
    simp only [hydef]
    have : (m : ℝ) < (x 0 - u) / (2 * π) + 1 := hm2
    rw [div_add_one (by positivity), lt_div_iff₀ (by positivity)] at this
    linarith
  have hlipu2 := adler_lip hK.le hroot_u2
  have hlipu := adler_lip hK.le hroot_u
  have hlips := adler_lip hK.le hroot_s
  refine ⟨m, ?_⟩
  have hyx : x = fun t => y t + m * (2 * π) := by funext t; simp [hydef]
  have key : Tendsto y atTop (𝓝 s) := by
    rcases lt_trichotomy (y 0) s with h | h | h
    · apply tendsto_up hcont hy (a := u - 2 * π)
      · intro t ht
        exact ⟨stays_above hlipu2 hy hy0a t ht, stays_below hlips hy h t ht⟩
      · exact hpos
    · have := stays_at hlips hy h
      exact tendsto_const_nhds.congr' (by
        filter_upwards [eventually_ge_atTop 0] with t ht using (this t ht).symm)
    · apply tendsto_down hcont hy (e := u)
      · intro t ht
        exact ⟨stays_above hlips hy h t ht, stays_below hlipu hy hy0b t ht⟩
      · exact hneg
  rw [hyx]
  have := key.add_const (m * (2 * π))
  convert this using 2
  ring

/-- Section 54.5, the worked numbers: with `ω₁ = 1.6`, `ω₂ = 1.0`, `K = 0.5`, the mismatch is
`δ = 0.6`, `δ/(2K) = 0.6`, the local rate is `κ = 0.8`, `K sin Δ* = 0.3`, and both locked rates
equal `1.3`. -/
theorem section_54_5_numbers :
    (1.6 : ℝ) - 1.0 = 0.6 ∧ (0.6 : ℝ) / (2 * 0.5) = 0.6 ∧
    √(4 * (0.5 : ℝ) ^ 2 - 0.6 ^ 2) = 0.8 ∧ (0.5 : ℝ) * 0.6 = 0.3 ∧
    (1.6 : ℝ) - 0.3 = 1.3 ∧ (1.0 : ℝ) + 0.3 = 1.3 ∧ ((1.6 : ℝ) + 1.0) / 2 = 1.3 := by
  refine ⟨by norm_num, by norm_num, ?_, by norm_num, by norm_num, by norm_num, by norm_num⟩
  rw [show 4 * (0.5 : ℝ) ^ 2 - 0.6 ^ 2 = 0.8 ^ 2 by norm_num]
  exact Real.sqrt_sq (by norm_num)

end AMTO
