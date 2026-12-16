/-
A Mathematical Theory of Opposites, Lean companion. Lemmas for scalar evolution
equations `x' = f(x)`, used by the dynamics chapters:

* a solution that starts strictly below (above) an equilibrium stays below (above) it;
* a solution that starts at an equilibrium stays there;
* a solution trapped between two points, where `f` has one sign, converges to the far one;
* a continuous function with nonnegative derivative off a finite set does not decrease.
-/
import Mathlib

namespace AMTO

open Filter Topology Set

/-- A solution of `x' = f(x)` that starts strictly below an equilibrium `e` stays strictly
below it for all later times, when `|f y| ≤ L |y - e|`. -/
theorem stays_below {f : ℝ → ℝ} {L e : ℝ} (hfe : ∀ y, |f y| ≤ L * |y - e|)
    {x : ℝ → ℝ} (hx : ∀ t, HasDerivAt x (f (x t)) t) (h0 : x 0 < e) :
    ∀ t, 0 ≤ t → x t < e := by
  intro T hT
  set c := (e - x 0) / 2 with hc
  have hcpos : 0 < c := by rw [hc]; linarith
  have hg : ∀ t, HasDerivAt (fun s => c * Real.exp (-(L + 1) * s))
      (-(L + 1) * (c * Real.exp (-(L + 1) * t))) t := by
    intro t
    have h := ((hasDerivAt_id t).const_mul (-(L + 1))).exp.const_mul c
    simp only [id, mul_one] at h
    convert h using 1; ring
  have hu : ∀ t, HasDerivAt (fun s => e - x s) (-f (x t)) t := fun t => by
    simpa using (hx t).const_sub e
  have key := image_le_of_deriv_right_lt_deriv_boundary'
    (f := fun s => c * Real.exp (-(L + 1) * s))
    (f' := fun t => -(L + 1) * (c * Real.exp (-(L + 1) * t))) (a := 0) (b := T)
    (B := fun s => e - x s) (B' := fun t => -f (x t))
    (fun t _ => (hg t).continuousAt.continuousWithinAt)
    (fun t _ => (hg t).hasDerivWithinAt)
    (by simp only [mul_zero, Real.exp_zero, mul_one, hc]; linarith)
    (fun t _ => (hu t).continuousAt.continuousWithinAt)
    (fun t _ => (hu t).hasDerivWithinAt)
    (by
      intro t _ hgt
      have hgpos : 0 < c * Real.exp (-(L + 1) * t) := by positivity
      have hxt : x t < e := by linarith
      have hb := hfe (x t)
      rw [abs_of_neg (by linarith : x t - e < 0)] at hb
      have hf1 : f (x t) ≤ L * (e - x t) := by
        have := le_abs_self (f (x t)); nlinarith
      rw [hgt]
      nlinarith)
  have hT' := key ⟨hT, le_rfl⟩
  have : 0 < c * Real.exp (-(L + 1) * T) := by positivity
  linarith

/-- The mirror image of `stays_below`: a solution that starts strictly above an equilibrium
stays strictly above it. -/
theorem stays_above {f : ℝ → ℝ} {L e : ℝ} (hfe : ∀ y, |f y| ≤ L * |y - e|)
    {x : ℝ → ℝ} (hx : ∀ t, HasDerivAt x (f (x t)) t) (h0 : e < x 0) :
    ∀ t, 0 ≤ t → e < x t := by
  have hfe' : ∀ y, |(fun z => -f (-z)) y| ≤ L * |y - (-e)| := by
    intro y
    simp only [abs_neg]
    have := hfe (-y)
    rwa [show -y - e = -(y - -e) by ring, abs_neg] at this
  have hx' : ∀ t, HasDerivAt (fun s => -x s) ((fun z => -f (-z)) ((fun s => -x s) t)) t := by
    intro t; show HasDerivAt (fun s => -x s) (-f (- -x t)) t
    rw [neg_neg]; exact (hx t).neg
  have := stays_below hfe' hx' (by simpa using h0)
  intro t ht
  have := this t ht
  linarith

/-- A solution that starts at an equilibrium stays there for all later times, when
`|f y| ≤ L |y - e|`. -/
theorem stays_at {f : ℝ → ℝ} {L e : ℝ} (hfe : ∀ y, |f y| ≤ L * |y - e|)
    {x : ℝ → ℝ} (hx : ∀ t, HasDerivAt x (f (x t)) t) (h0 : x 0 = e) :
    ∀ t, 0 ≤ t → x t = e := by
  set w : ℝ → ℝ := fun t => (x t - e) ^ 2 * Real.exp (-(2 * L) * t) with hwdef
  have hw : ∀ t, HasDerivAt w
      ((2 * (x t - e) * f (x t)) * Real.exp (-(2 * L) * t)
        + (x t - e) ^ 2 * (-(2 * L) * Real.exp (-(2 * L) * t))) t := by
    intro t
    have h1 : HasDerivAt (fun s => (x s - e) ^ 2) (2 * (x t - e) * f (x t)) t := by
      have := ((hx t).sub_const e).pow 2
      convert this using 1; push_cast; ring
    have h2 : HasDerivAt (fun s => Real.exp (-(2 * L) * s)) (-(2 * L) * Real.exp (-(2 * L) * t)) t := by
      have := ((hasDerivAt_id t).const_mul (-(2 * L))).exp
      simp only [id, mul_one] at this
      convert this using 1; ring
    exact h1.mul h2
  have hanti : Antitone w := by
    apply antitone_of_deriv_nonpos (fun t => (hw t).differentiableAt)
    intro t
    rw [(hw t).deriv]
    have hE : 0 < Real.exp (-(2 * L) * t) := Real.exp_pos _
    have hb : (x t - e) * f (x t) ≤ L * (x t - e) ^ 2 := by
      calc (x t - e) * f (x t) ≤ |(x t - e) * f (x t)| := le_abs_self _
        _ = |x t - e| * |f (x t)| := abs_mul _ _
        _ ≤ |x t - e| * (L * |x t - e|) := by gcongr; exact hfe _
        _ = L * (x t - e) ^ 2 := by rw [← sq_abs (x t - e)]; ring
    have : (2 * (x t - e) * f (x t) + (x t - e) ^ 2 * (-(2 * L))) * Real.exp (-(2 * L) * t) ≤ 0 :=
      mul_nonpos_of_nonpos_of_nonneg (by nlinarith) hE.le
    nlinarith
  intro t ht
  have h1 : w t ≤ w 0 := hanti ht
  have h2 : w 0 = 0 := by simp [hwdef, h0]
  have h3 : 0 ≤ w t := by simp only [hwdef]; positivity
  have h4 : w t = 0 := by linarith
  simp only [hwdef, mul_eq_zero, Real.exp_ne_zero, or_false, pow_eq_zero_iff two_ne_zero,
    sub_eq_zero] at h4
  exact h4

/-- A solution trapped in `(a, e)` for all later times, where `f > 0` on `(a, e)`, increases
to `e`. -/
theorem tendsto_up {f : ℝ → ℝ} (hf : Continuous f) {a e : ℝ} {x : ℝ → ℝ}
    (hx : ∀ t, HasDerivAt x (f (x t)) t)
    (hin : ∀ t, 0 ≤ t → a < x t ∧ x t < e) (hpos : ∀ y, a < y → y < e → 0 < f y) :
    Tendsto x atTop (𝓝 e) := by
  have hcont : Continuous x := continuous_iff_continuousAt.2 fun t => (hx t).continuousAt
  have hmono : MonotoneOn x (Ici 0) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0) hcont.continuousOn
      (fun t _ => (hx t).differentiableAt.differentiableWithinAt)
    intro t ht
    rw [interior_Ici] at ht
    rw [(hx t).deriv]
    exact (hpos _ (hin t (le_of_lt ht)).1 (hin t (le_of_lt ht)).2).le
  set z : ℝ → ℝ := fun t => x (max t 0) with hzdef
  have hzmono : Monotone z := fun s t hst =>
    hmono (le_max_right s 0) (le_max_right t 0) (max_le_max hst le_rfl)
  have hzbdd : BddAbove (range z) := ⟨e, by
    rintro _ ⟨t, rfl⟩; exact (hin _ (le_max_right t 0)).2.le⟩
  have hzt := tendsto_atTop_ciSup hzmono hzbdd
  set S := ⨆ t, z t with hS
  have hxz : z =ᶠ[atTop] x := by
    filter_upwards [eventually_ge_atTop 0] with t ht
    simp [hzdef, max_eq_left ht]
  have hxt : Tendsto x atTop (𝓝 S) := hzt.congr' hxz
  have hSe : S ≤ e := ciSup_le fun t => (hin _ (le_max_right t 0)).2.le
  have hle : ∀ t, 0 ≤ t → x t ≤ S := fun t ht => by
    have := le_ciSup hzbdd t
    simpa [hzdef, max_eq_left ht] using this
  have h0S : x 0 ≤ S := hle 0 le_rfl
  rcases eq_or_lt_of_le hSe with h | h
  · rwa [h] at hxt
  exfalso
  have hpos' : ∀ y ∈ Icc (x 0) S, 0 < f y := fun y hy =>
    hpos y (lt_of_lt_of_le (hin 0 le_rfl).1 hy.1) (lt_of_le_of_lt hy.2 h)
  obtain ⟨y0, hy0, hmin⟩ := isCompact_Icc.exists_isMinOn (nonempty_Icc.2 h0S) hf.continuousOn
  set c := f y0 with hcdef
  have hc : 0 < c := hpos' y0 hy0
  have hd : ∀ t, HasDerivAt (fun s => x s - c * s) (f (x t) - c * 1) t := fun t =>
    (hx t).sub ((hasDerivAt_id' t).const_mul c)
  have hmono2 : MonotoneOn (fun t => x t - c * t) (Ici 0) := by
    apply monotoneOn_of_deriv_nonneg (f := fun t => x t - c * t) (convex_Ici 0)
      (fun t _ => (hd t).continuousAt.continuousWithinAt)
      (fun t _ => (hd t).differentiableAt.differentiableWithinAt)
    intro t ht
    rw [interior_Ici] at ht
    rw [(hd t).deriv]
    have ht0 : (0:ℝ) ≤ t := le_of_lt (mem_Ioi.1 ht)
    have := hmin ⟨hmono (mem_Ici.2 (le_refl (0:ℝ))) (mem_Ici.2 ht0) ht0, hle t ht0⟩
    simp only [mul_one, sub_nonneg]
    exact this
  set t1 := (S - x 0) / c + 1 with ht1
  have ht1pos : 0 ≤ t1 := by
    rw [ht1]; have : 0 ≤ (S - x 0) / c := div_nonneg (by linarith) hc.le
    linarith
  have hm := hmono2 (le_refl (0:ℝ)) ht1pos ht1pos
  simp only [mul_zero, sub_zero] at hm
  have hct : c * t1 = S - x 0 + c := by rw [ht1]; field_simp
  have := hle t1 ht1pos
  linarith

/-- The mirror image of `tendsto_up`: a solution trapped in `(a, e)`, where `f < 0` on
`(a, e)`, decreases to `a`. -/
theorem tendsto_down {f : ℝ → ℝ} (hf : Continuous f) {a e : ℝ} {x : ℝ → ℝ}
    (hx : ∀ t, HasDerivAt x (f (x t)) t)
    (hin : ∀ t, 0 ≤ t → a < x t ∧ x t < e) (hneg : ∀ y, a < y → y < e → f y < 0) :
    Tendsto x atTop (𝓝 a) := by
  have hx' : ∀ t, HasDerivAt (fun s => -x s) ((fun z => -f (-z)) ((fun s => -x s) t)) t := by
    intro t; show HasDerivAt (fun s => -x s) (-f (- -x t)) t
    rw [neg_neg]; exact (hx t).neg
  have h := tendsto_up (f := fun z => -f (-z)) (by fun_prop) (a := -e) (e := -a) hx'
    (fun t ht => ⟨by linarith [(hin t ht).2], by linarith [(hin t ht).1]⟩)
    (fun y h1 h2 => by have := hneg (-y) (by linarith) (by linarith); linarith)
  simpa using h.neg

/-- A function continuous on `[a, b]` whose derivative is nonnegative at every point of
`(a, b)` outside a finite set satisfies `g a ≤ g b`. -/
theorem le_of_deriv_nonneg_off_finset {g g' : ℝ → ℝ} :
    ∀ (S : Finset ℝ) {a b : ℝ}, a ≤ b → ContinuousOn g (Icc a b) →
    (∀ t ∈ Ioo a b, t ∉ S → HasDerivAt g (g' t) t ∧ 0 ≤ g' t) → g a ≤ g b := by
  intro S
  induction S using Finset.strongInduction with
  | H S ih =>
    intro a b hab hc hd
    by_cases hS : ∃ s ∈ S, s ∈ Ioo a b
    · obtain ⟨s, hsS, hs⟩ := hS
      have h1 := ih (S.erase s) (Finset.erase_ssubset hsS) hs.1.le
        (hc.mono (Icc_subset_Icc le_rfl hs.2.le))
        (fun t ht htS => hd t ⟨ht.1, ht.2.trans hs.2⟩ (fun h => htS (Finset.mem_erase.2
          ⟨ne_of_lt ht.2, h⟩)))
      have h2 := ih (S.erase s) (Finset.erase_ssubset hsS) hs.2.le
        (hc.mono (Icc_subset_Icc hs.1.le le_rfl))
        (fun t ht htS => hd t ⟨hs.1.trans ht.1, ht.2⟩ (fun h => htS (Finset.mem_erase.2
          ⟨ne_of_gt ht.1, h⟩)))
      exact h1.trans h2
    · push Not at hS
      have hdiff : ∀ t ∈ Ioo a b, HasDerivAt g (g' t) t ∧ 0 ≤ g' t := fun t ht =>
        hd t ht (fun h => hS t h ht)
      have hm := monotoneOn_of_deriv_nonneg (convex_Icc a b) hc
        (by
          rw [interior_Icc]
          exact fun t ht => (hdiff t ht).1.differentiableAt.differentiableWithinAt)
        (by
          rw [interior_Icc]
          intro t ht
          rw [(hdiff t ht).1.deriv]; exact (hdiff t ht).2)
      exact hm (left_mem_Icc.2 hab) (right_mem_Icc.2 hab) hab

end AMTO
